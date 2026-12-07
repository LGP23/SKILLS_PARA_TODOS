# -*- coding: utf-8 -*-
"""Crea y fusiona el PR de la rama indicada (credencial de git, sin imprimir secretos)."""
import json
import subprocess
import sys

RAMA = sys.argv[1] if len(sys.argv) > 1 else "mejora/buscador-objetivos"
TITULO = sys.argv[2] if len(sys.argv) > 2 else "mejora(web): búsqueda por palabras + barra de objetivos"
CUERPO = sys.argv[3] if len(sys.argv) > 3 else (
    "Fix del fallo reportado en la búsqueda (frases de varias palabras no encontraban nada). "
    "Añade la barra «¿Qué quieres conseguir?» con 10 objetivos, mensaje visible sin resultados "
    "y prueba de comportamiento en tests/probar_buscador.mjs. Validador y escáner en verde."
)

cred = subprocess.run(
    ["git", "credential", "fill"],
    input="protocol=https\nhost=github.com\n\n",
    capture_output=True, text=True,
).stdout
token = [l for l in cred.splitlines() if l.startswith("password=")][0][9:]

import urllib.request

BASE = "https://api.github.com/repos/LGP23/SKILLS_PARA_TODOS"


def api(metodo, ruta, cuerpo=None):
    req = urllib.request.Request(BASE + ruta, method=metodo, data=json.dumps(cuerpo).encode() if cuerpo else None)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    try:
        with urllib.request.urlopen(req) as r:
            data = r.read()
            return json.loads(data) if data else {}
    except urllib.error.HTTPError as e:
        detalle = e.read().decode("utf-8", errors="replace")
        raise SystemExit(f"ERROR {e.code} en {metodo} {ruta}: {detalle}")


try:
    pr = api("POST", "/pulls", {"title": TITULO, "head": RAMA, "base": "main", "body": CUERPO})
    print(f"PR #{pr['number']} creado: {pr['html_url']}")
except SystemExit as e:
    if "already exists" in str(e):
        lista = api("GET", "/pulls?state=open&head=LGP23:" + RAMA)
        pr = lista[0]
        print(f"PR existente #{pr['number']}: {pr['html_url']}")
    else:
        raise

import time
for metodo in ("squash", "rebase", "merge"):
    try:
        api("PUT", f"/pulls/{pr['number']}/merge", {"merge_method": metodo})
        print(f"PR #{pr['number']} fusionado ({metodo})")
        break
    except SystemExit as e:
        if "Merge commits are not allowed" in str(e) or "405" in str(e):
            print("probando otro método de fusión…")
            continue
        if intento_restantes := None:
            pass
        raise
