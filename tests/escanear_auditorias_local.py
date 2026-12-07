# -*- coding: utf-8 -*-
"""Escanea ficheros .md no versionados de auditorias/ con la definición única."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path("tests").resolve()))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from escanear_sensibles import Escaner, informar  # noqa: E402

esca = Escaner()
hallazgos = []
for ruta in sorted(Path("auditorias").glob("*.md")):
    hallazgos += esca.escanear_path(ruta.resolve())
sys.exit(informar(hallazgos))
