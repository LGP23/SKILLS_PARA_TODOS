#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inserta el catálogo de skills propias en el README, generado desde registry.json."""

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
    "Para regenerar: `python tests/validar_skills.py --generar-registry`.\n\n"
)

readme = (RAIZ / "README.md").read_text(encoding="utf-8")
marcador = "## Replica Skill — clona cualquier app con IA (MIT)"
if marcador not in readme:
    raise SystemExit("marcador no encontrado")
readme = readme.replace(marcador, tabla + marcador, 1)
(RAIZ / "README.md").write_text(readme, encoding="utf-8")
print(f"Catálogo insertado: {len(filas)} skills")
