#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validador de skills del repositorio SKILLS_PARA_TODOS.

[ES] Comprueba la forma y el idioma de cada SKILL.md según NORMA_IDIOMA.md.
     Errores bloquean (CI rojo); avisos no bloquean hasta Fase 2 (migración).
     También puede regenerar registry.json.

[EN] Validates form and language of every SKILL.md per NORMA_IDIOMA.md.
     Errors block (red CI); warnings do not block until Phase 2 migration.
     Can also regenerate registry.json.

Uso:
    python tests/validar_skills.py                      # validar
    python tests/validar_skills.py --generar-registry   # validar + regenerar registry.json
    python tests/validar_skills.py --solo-errors        # solo mostrar errores
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_SKILLS = RAIZ / "skills"
# Los pipelines viven dentro de la skill orquestador (viajan con ella al instalarse)
DIR_PIPELINES = RAIZ / "skills" / "meta" / "orquestador" / "pipelines"
REGISTRY = RAIZ / "registry.json"

CATEGORIAS_VALIDAS = {
    "tradingview",
    "desarrollo",
    "marketing",
    "github",
    "herramientas",
    "meta",
    "replica",
    "toolkits",
    "_archivo",
}
ESTADOS_VALIDOS = {"beta", "estable", "deprecada"}


def parsear_frontmatter(texto: str) -> tuple[dict, str | None]:
    """Devuelve (campos, error). Frontmatter simple 'clave: valor' (multilínea con |)."""
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", texto, re.DOTALL)
    if not match:
        return {}, "sin frontmatter YAML (debe empezar con --- y acabar con ---)"
    campos: dict[str, str] = {}
    clave_actual = None
    for linea in match.group(1).splitlines():
        if re.match(r"^\s+#", linea) or not linea.strip():
            continue
        if re.match(r"^  .+: \|", linea) or (clave_actual and linea.startswith("  ")):
            if clave_actual:
                campos[clave_actual] += "\n" + linea.strip()
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", linea)
        if m:
            clave, valor = m.group(1), m.group(2).strip()
            if valor == "|":
                campos[clave] = ""
                clave_actual = clave
            else:
                campos[clave] = valor.strip("\"'")
                clave_actual = None
    return campos, None


def validar_skill(md: Path, errores: list[str], avisos: list[str]) -> dict | None:
    texto = md.read_text(encoding="utf-8", errors="replace")
    campos, err = parsear_frontmatter(texto)
    if err:
        errores.append(f"{md}: {err}")
        return None

    name = campos.get("name", "")
    if not name:
        errores.append(f"{md}: falta campo obligatorio 'name'")
    descripcion = campos.get("description", "")
    if not descripcion:
        errores.append(f"{md}: falta campo obligatorio 'description'")

    # Campos del nuevo formato: aviso hasta Fase 2 (migración completa)
    if "version" not in campos:
        avisos.append(f"{md}: sin 'version' (se migra en Fase 2)")
    if "estado" not in campos:
        avisos.append(f"{md}: sin 'estado' (se migra en Fase 2)")
    elif campos["estado"].lower() not in ESTADOS_VALIDOS:
        errores.append(f"{md}: estado inválido '{campos['estado']}' (usa {sorted(ESTADOS_VALIDOS)})")

    if "[ES]" not in descripcion:
        avisos.append(f"{md}: description sin sección [ES] (se migra en Fase 2)")
    if "[EN]" not in descripcion:
        avisos.append(f"{md}: description sin sección [EN] (se migra en Fase 2)")
    if re.search(r"disparadores|triggers", descripcion, re.IGNORECASE):
        pass
    else:
        avisos.append(f"{md}: description sin disparadores (se migra en Fase 2)")

    # Categoría según ruta
    try:
        categoria = md.parent.parent.name
        if categoria not in CATEGORIAS_VALIDAS:
            errores.append(
                f"{md}: categoría '{categoria}' no válida "
                f"(usa una de {sorted(CATEGORIAS_VALIDAS)})"
            )
    except IndexError:
        errores.append(f"{md}: ruta sin categoría (debe estar en skills/<categoría>/<nombre>/)")

    # Regenerable: ficha para registry.json
    ficha = None
    if name:
        ficha = {
            "name": name,
            "ruta": md.parent.relative_to(RAIZ).as_posix(),
            "categoria": categoria,
            "version": campos.get("version", "0.0.0"),
            "estado": campos.get("estado", "beta"),
            "description": descripcion.replace("\n", " ").strip()[:200],
        }
    return ficha


def validar_pipelines(nombres_skills: set[str], errores: list[str], avisos: list[str]) -> None:
    """Valida pipelines/*.json: esquema y eslabones que existan en el registro."""
    if not DIR_PIPELINES.is_dir():
        return
    for pj in sorted(DIR_PIPELINES.glob("*.json")):
        try:
            datos = json.loads(pj.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errores.append(f"{pj}: JSON inválido ({e})")
            continue
        for clave in ("schema", "nombre", "descripcion", "disparadores", "eslabones"):
            if clave not in datos:
                errores.append(f"{pj}: falta la clave '{clave}'")
        eslabones = datos.get("eslabones", [])
        if not isinstance(eslabones, list) or not eslabones:
            errores.append(f"{pj}: 'eslabones' debe ser una lista no vacía")
            continue
        pasos = [e.get("paso") for e in eslabones]
        if pasos != list(range(1, len(eslabones) + 1)):
            errores.append(f"{pj}: los pasos deben ser consecutivos empezando en 1")
        for e in eslabones:
            skill = e.get("skill", "")
            if skill not in nombres_skills:
                errores.append(f"{pj}: eslabón {e.get('paso')} usa la skill '{skill}' que no está en registry.json")
            for clave in ("entrada", "salida"):
                if not e.get(clave):
                    errores.append(f"{pj}: eslabón {e.get('paso')} sin '{clave}'")
            if "opcional" not in e:
                avisos.append(f"{pj}: eslabón {e.get('paso')} sin 'opcional' (se asume obligatorio)")


def recolectar_skills() -> list[Path]:
    if not DIR_SKILLS.is_dir():
        return []
    return sorted(DIR_SKILLS.glob("*/*/SKILL.md"))


def generar_registry(fichas: list[dict]) -> None:
    skills = sorted(fichas, key=lambda f: (f["categoria"], f["name"]))
    registry = {
        "schema": 1,
        "nota": "Generado por tests/validar_skills.py --generar-registry. No editar a mano.",
        "total": len(skills),
        "skills": skills,
    }
    REGISTRY.write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"registry.json regenerado: {len(skills)} skills")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validador de skills")
    parser.add_argument("--generar-registry", action="store_true")
    parser.add_argument("--solo-errors", action="store_true")
    args = parser.parse_args()

    errores: list[str] = []
    avisos: list[str] = []
    fichas: list[dict] = []

    skills_md = recolectar_skills()
    if not skills_md:
        errores.append(f"No se encontró ninguna SKILL.md bajo {DIR_SKILLS}")

    for md in skills_md:
        ficha = validar_skill(md, errores, avisos)
        if ficha:
            fichas.append(ficha)

    validar_pipelines({f["name"] for f in fichas}, errores, avisos)

    if args.generar_registry and not errores:
        generar_registry(fichas)

    if not args.solo_errors:
        for a in avisos:
            print(f"AVISO: {a}")
    for e in errores:
        print(f"ERROR: {e}")

    print(f"\nResumen: {len(skills_md)} skills · {len(errores)} errores · {len(avisos)} avisos")
    if errores:
        print("CI: ROJO — corrige los errores antes de publicar")
        return 1
    print("CI: VERDE — forma correcta (avisos = trabajo pendiente de Fase 2)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
