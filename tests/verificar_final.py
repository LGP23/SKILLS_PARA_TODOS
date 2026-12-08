# -*- coding: utf-8 -*-
"""Cierra el PR obsoleto con una nota, y verifica la web publicada al día."""
import json
import subprocess
import sys
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

cred = subprocess.run(["git", "credential", "fill"],
                      input="protocol=https\nhost=github.com\n\n",
                      capture_output=True, text=True).stdout
token = [l for l in cred.splitlines() if l.startswith("password=")][0][9:]
BASE = "https://api.github.com/repos/LGP23/SKILLS_PARA_TODOS"


def api(metodo, ruta, cuerpo=None):
    req = urllib.request.Request(BASE + ruta, method=metodo,
                                 data=json.dumps(cuerpo).encode("utf-8") if cuerpo else None)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    with urllib.request.urlopen(req) as r:
        data = r.read()
        return json.loads(data) if data else {}


# 1) cerrar PR #3 (sustituido por #4)
try:
    api("POST", "/issues/3/comments",
        {"body": "Cerrado: sustituido por #4 (rama recreada sobre main actualizado tras el conflicto detectado). El mismo contenido entró por #4."})
    api("PATCH", "/pulls/3", {"state": "closed"})
    print("PR #3 cerrado con nota")
except Exception as e:
    print("aviso al cerrar PR #3:", e)

# 2) verificación en vivo
BASE_WEB = "https://lgp23.github.io/SKILLS_PARA_TODOS/"
for ruta, nombre, chequeo in [
    ("", "portada", "80"),
    ("skills/browser-qa/", "ficha externa browser-qa", "Cómo invocarla"),
    ("skills/vibe-wise-learn/", "ficha vibe-wise-learn", "aprendizaje-vibewise"),
    ("pipelines.html", "pipelines", "eslabón"),
    ("estilos.css", "css", "objetivo"),
]:
    try:
        with urllib.request.urlopen(BASE_WEB + ruta, timeout=30) as r:
            cuerpo = r.read().decode("utf-8", errors="replace")
            ok = chequeo.lower() in cuerpo.lower() or chequeo in cuerpo
            print(f"OK {r.status} {nombre}: {len(cuerpo)} bytes | contiene '{chequeo}': {ok}")
    except Exception as e:
        print(f"FALLO {nombre}: {e}")

with urllib.request.urlopen(BASE_WEB, timeout=30) as r:
    cuerpo = r.read().decode("utf-8", errors="replace")
print("tarjetas en portada:", cuerpo.count('class="tarjeta"'))
print("objetivo-barras:", cuerpo.count("data-objetivo="))
