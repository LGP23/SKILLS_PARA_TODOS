# -*- coding: utf-8 -*-
"""Diagnóstico y fusión del PR dado: muestra el estado real del PR y del repo."""
import json
import subprocess
import sys
import urllib.request
import urllib.error

NUM = int(sys.argv[1]) if len(sys.argv) > 1 else 3

cred = subprocess.run(["git", "credential", "fill"],
                      input="protocol=https\nhost=github.com\n\n",
                      capture_output=True, text=True).stdout
token = [l for l in cred.splitlines() if l.startswith("password=")][0][9:]
BASE = "https://api.github.com/repos/LGP23/SKILLS_PARA_TODOS"


def api(metodo, ruta, cuerpo=None):
    req = urllib.request.Request(BASE + ruta, method=metodo,
                                 data=json.dumps(cuerpo).encode() if cuerpo else None)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    try:
        with urllib.request.urlopen(req) as r:
            data = r.read()
            return json.loads(data) if data else {}
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "_detalle": e.read().decode("utf-8", errors="replace")}


pr = api("GET", f"/pulls/{NUM}")
print("estado:", pr.get("state"), "| mergeable:", pr.get("mergeable"),
      "| mergeable_state:", pr.get("mergeable_state"))
print("base:", pr.get("base", {}).get("sha", "")[:8], "head:", pr.get("head", {}).get("sha", "")[:8])
if "_error" in pr:
    print("ERROR al leer:", pr["_detalle"])

r = api("PUT", f"/pulls/{NUM}/merge", {"merge_method": "squash"})
if "_error" in r:
    print("FALLO fusión:", r["_error"], r["_detalle"][:400])
else:
    print("FUSIONADO:", r.get("sha", "")[:8])
