#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenera el catálogo de skills propias en el README desde registry.json.

Idempotente: si el catálogo ya existe, lo reemplaza; no duplica secciones.
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
reg = json.loads((RAIZ / "registry.json").read_text(encoding="utf-8"))

filas = []
for s in reg["skills"]:
    d = s["description"]
    es = d.split("[ES] ", 1)[-1].split("[EN]", 1)[0]
    es = re.split(r"\s*Disparadores:", es)[0].strip().rstrip(".")
    primera = es.split(". ")[0] if len(es) > 90 else es
    filas.append(f"| {s['name']} | {s['categoria']} | {s['version']} | {s['estado']} | {primera} |")

tabla = (
    f"## Catálogo de skills propias ({reg['total']})\n\n"
    "| Skill | Categoría | Versión | Estado | Qué hace |\n"
    "|---|---|---|---|---|\n" + "\n".join(filas) + "\n\n"
    "> Catálogo derivado de `registry.json` (generado por el validador). "
    "Para regenerar: `python tests/generar_catalogo_readme.py`.\n\n"
)

readme = (RAIZ / "README.md").read_text(encoding="utf-8")
patron = re.compile(r"## Catálogo de skills propias \(\d+\)\n\n.*?(?=\n## )", re.DOTALL)
readme, eliminadas = patron.subn("", readme)
if eliminadas == 0:
    marcador = "## Replica Skill — clona cualquier app con IA (MIT)"
    if marcador not in readme:
        raise SystemExit("marcador no encontrado")
    readme = readme.replace(marcador, tabla + marcador, 1)
else:
    marcador = "## Replica Skill — clona cualquier app con IA (MIT)"
    readme = readme.replace(marcador, tabla + marcador, 1)

(RAIZ / "README.md").write_text(readme, encoding="utf-8")
n = len(patron.findall(readme))
print(f"Catálogo regenerado: {reg['total']} skills · secciones de catálogo en README: {n}")
