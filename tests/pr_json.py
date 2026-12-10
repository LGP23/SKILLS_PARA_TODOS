# -*- coding: utf-8 -*-
"""Crea y fusiona el PR con parámetros desde JSON (evita problemas de escapado)."""
import json
import sys
import urllib.error
import urllib.request

args = json.load(open(sys.argv[1], encoding="utf-8"))["args"]

cred = None
import subprocess
cred = subprocess.run(["git", "credential", "fill"],
                      input="protocol=https\nhost=github.com\n\n",
                      capture_output=True, text=True).stdout
token = [l for l in cred.splitlines() if l.startswith("password=")][0][9:]
BASE = "https://api.github.com/repos/LGP23/SKILLS_PARA_TODOS"
H = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"}


def api(metodo, ruta, cuerpo=None):
    req = urllib.request.Request(BASE + ruta, method=metodo,
                                 data=json.dumps(cuerpo).encode("utf-8") if cuerpo else None,
                                 headers=H)
    try:
        with urllib.request.urlopen(req) as r:
            data = r.read()
            return json.loads(data) if data else {}
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "_detalle": e.read().decode("utf-8", errors="replace")}


r = args["rama"]
pr = api("POST", "/pulls", {"title": args["titulo"], "head": r, "base": "main", "body": args["cuerpo"]})
if "_error" in pr:
    lista = api("GET", f"/pulls?state=open&head=LGP23:{r}")
    if lista:
        pr = lista[0]
        print("PR existente:", pr["number"])
    else:
        raise SystemExit("no pude crear el PR: " + pr["_detalle"])
else:
    print("PR creado:", pr["number"])

metodos = ("squash", "rebase", "merge")
for metodo in metodos:
    res = api("PUT", f"/pulls/{pr['number']}/merge", {"merge_method": metodo})
    if "_error" in res:
        print("fallo", metodo, ":", res["_detalle"][:150])
        continue
    print("FUSIONADO (", metodo, ")")
    break
