# -*- coding: utf-8 -*-
"""Lee el log del último run de publicar-web y muestra las líneas de error."""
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


def api(ruta):
    req = urllib.request.Request(BASE + ruta)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())


runs = api("/actions/workflows/publicar-web.yml/runs?per_page=1")
run_id = runs["workflow_runs"][0]["id"]
jobs = api(f"/actions/runs/{run_id}/jobs")
for job in jobs["jobs"]:
    for paso in job["steps"]:
        if paso["conclusion"] == "failure":
            print("paso fallido:", paso["name"])
try:
    job_id = jobs["jobs"][0]["id"]
    req = urllib.request.Request(f"{BASE}/actions/jobs/{job_id}/logs")
    req.add_header("Authorization", "Bearer " + token)
    log = urllib.request.urlopen(req).read().decode("utf-8", errors="replace")
    lineas = log.splitlines()
    ultimas = [l for l in lineas if any(p in l.lower() for p in ("error", "fail", "##["))][-25:]
    print("\n".join(ultimas))
except Exception as e:
    print("no pude leer el log:", e)
