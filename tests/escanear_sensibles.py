# -*- coding: utf-8 -*-
"""Escáner de información sensible del repositorio.

Una sola definición de "sensible" (tests/patrones_sensibles.json) que alimenta:
el hook pre-commit, el CI, la auditoría del histórico y el escáner de la web.

Modos:
  (sin modo)      escanea los ficheros versionados tal como están en el árbol de trabajo
  --staged        escanea solo lo que va a entrar en el próximo commit (hook pre-commit)
  --dist RUTA     escanea los ficheros generados de una carpeta (web/dist)
  --historico     escanea TODO el histórico de git (blobs de cada commit)
  --solo-errors   suprime avisos, igual que el validador de skills

Salida: hallazgos por fichero:línea con categoría y extracto.
Código de salida 1 si hay hallazgos de gravedad alta (bloquea commit/CI/despliegue).
[EN] Sensitive-information scanner for the repo: one pattern definition feeding
the pre-commit hook, CI, history audit and the web scanner. Exit 1 on high
severity findings.
"""

import argparse
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PATRONES = RAIZ / "tests" / "patrones_sensibles.json"

# Decodificación tolerante: el repo mezcla ficheros UTF-8 con restos de cp1252.
def leer_texto(ruta_bytes: bytes) -> str:
    for cod in ("utf-8", "cp1252", "latin-1"):
        try:
            return ruta_bytes.decode(cod)
        except UnicodeDecodeError:
            continue
    return ruta_bytes.decode("utf-8", errors="replace")


class Escaner:
    def __init__(self):
        cfg = json.loads(PATRONES.read_text(encoding="utf-8"))
        self.alta = [(p["id"], p["nombre"], re.compile(p["regex"])) for p in cfg["gravedad_alta"]]
        self.media = [(p["id"], p["nombre"], re.compile(p["regex"])) for p in cfg["gravedad_media"]]
        self.permisos = cfg.get("permisos", {})
        self.excluir = cfg.get("excluir_rutas", {}).get("patrones", [])
        self.prohibidas = cfg.get("rutas_prohibidas", {}).get("patrones", [])

    def ruta_excluida(self, ruta: str) -> bool:
        r = ruta.replace("\\", "/").lstrip("./")
        return any(fnmatch.fnmatch(r, pat) or r.startswith(pat) for pat in self.excluir)

    def _permitido(self, patron_id: str, fragmento: str) -> bool:
        lista = self.permisos.get(patron_id if patron_id in self.permisos else patron_id, [])
        # Asignaciones y emails comparten la lógica: permiso si contiene una cadena permitida
        return any(p.lower() in fragmento.lower() for p in lista)

    def escanear_texto(self, texto: str, etiqueta: str):
        """Devuelve la lista de hallazgos (alta primero). Un hallazgo = dict."""
        hallazgos = []
        lineas = texto.splitlines()
        for linea_idx, linea in enumerate(lineas, 1):
            for gravedad, grupo in (("alta", self.alta), ("media", self.media)):
                for pid, nombre, rx in grupo:
                    for m in rx.finditer(linea):
                        fragmento = m.group(0)
                        if self._permitido(pid, fragmento):
                            continue
                        hallazgos.append({
                            "gravedad": gravedad,
                            "id": pid,
                            "nombre": nombre,
                            "donde": f"{etiqueta}:{linea_idx}",
                            "fragmento": fragmento[:80],
                        })
        return hallazgos

    def escanear_path(self, ruta: Path, etiqueta: str | None = None):
        etiqueta = etiqueta or str(ruta.relative_to(RAIZ)).replace("\\", "/")
        if self.ruta_excluida(etiqueta):
            return []
        for patron in self.prohibidas:
            if fnmatch.fnmatch(etiqueta, patron) or etiqueta.startswith(patron):
                return [{
                    "gravedad": "alta",
                    "id": "ruta-prohibida",
                    "nombre": "Carpeta interna con datos de cliente preparada para commit",
                    "donde": f"{etiqueta}",
                    "fragmento": patron,
                }]
        try:
            data = ruta.read_bytes()
        except OSError:
            return []
        return self.escanear_texto(leer_texto(data), etiqueta)


def ficheros_versionados():
    out = subprocess.run(["git", "ls-files"], cwd=RAIZ, capture_output=True, check=True)
    return [line for line in out.stdout.decode("utf-8", errors="replace").splitlines() if line]


def modo_arbol(esca: Escaner):
    hallazgos = []
    for rel in ficheros_versionados():
        hallazgos += esca.escanear_path(RAIZ / rel, rel)
    return hallazgos


def modo_staged(esca: Escaner):
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        cwd=RAIZ, capture_output=True, check=True,
    )
    rutas = [line for line in out.stdout.decode("utf-8", errors="replace").splitlines() if line]
    hallazgos = []
    for rel in rutas:
        hallazgos += esca.escanear_path(RAIZ / rel, rel)
    return hallazgos


def modo_dist(esca: Escaner, dist: str):
    carpeta = Path(dist).resolve()
    hallazgos = []
    for ruta in sorted(carpeta.rglob("*")):
        if ruta.is_file() and ruta.suffix.lower() in {".html", ".css", ".js", ".json", ".txt", ".xml"}:
            rel = ruta.relative_to(carpeta)
            hallazgos += esca.escanear_texto(
                leer_texto(ruta.read_bytes()), f"web/dist/{rel.as_posix()}"
            )
    return hallazgos


def modo_historico(esca: Escaner):
    """Recorre cada commit y escanea el contenido de cada blob (auditoría integral)."""
    hashes = subprocess.run(
        ["git", "rev-list", "--all"], cwd=RAIZ, capture_output=True, check=True
    ).stdout.decode().split()
    hallazgos = []
    vistos = set()
    for h in hashes:
        ls = subprocess.run(
            ["git", "ls-tree", "-r", "--format=%(objectname) %(path)", h],
            cwd=RAIZ, capture_output=True, check=True,
        )
        for line in ls.stdout.decode("utf-8", errors="replace").splitlines():
            if not line.strip():
                continue
            sha, _, ruta = line.partition(" ")
            ruta = ruta.strip().replace("\\", "/")
            if (sha, ruta) in vistos or esca.ruta_excluida(ruta):
                continue
            vistos.add((sha, ruta))
            blob = subprocess.run(
                ["git", "cat-file", "blob", sha], cwd=RAIZ, capture_output=True, check=True
            ).stdout
            hallazgos += esca.escanear_texto(leer_texto(blob), f"[histórico {h[:8]}] {ruta}")
    return hallazgos


def informar(hallazgos, solo_errors=False):
    altas = [h for h in hallazgos if h["gravedad"] == "alta"]
    medias = [] if solo_errors else [h for h in hallazgos if h["gravedad"] == "media"]
    if medias:
        print("\n== AVISOS (revisar, no bloquean) ==")
        for h in medias:
            print(f"[{h['id']}] {h['nombre']}\n    {h['donde']}\n    …{h['fragmento'][:80]}…")
    if altas:
        print("\n== ERRORES: información sensible de gravedad alta ==")
        for h in altas:
            print(f"[{h['id']}] {h['nombre']}\n    {h['donde']}\n    …{h['fragmento'][:80]}…")
        print("\nQué hacer: quitar el dato, rotar la credencial expuesta y registrar el incidente.")
        return 1
    print(f"OK: sin información sensible ({len(medias)} avisos).")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Escáner de información sensible")
    ap.add_argument("--staged", action="store_true", help="escanear lo preparado para commit")
    ap.add_argument("--dist", metavar="RUTA", help="escanear ficheros generados de una carpeta")
    ap.add_argument("--historico", action="store_true", help="escanear todo el histórico de git")
    ap.add_argument("--solo-errors", action="store_true", help="solo errores, sin avisos")
    args = ap.parse_args()

    esca = Escaner()
    if args.historico:
        hallazgos = modo_historico(esca)
    elif args.dist:
        hallazgos = modo_dist(esca, args.dist)
    elif args.staged:
        hallazgos = modo_staged(esca)
    else:
        hallazgos = modo_arbol(esca)

    sys.exit(informar(hallazgos, args.solo_errors))


if __name__ == "__main__":
    main()
