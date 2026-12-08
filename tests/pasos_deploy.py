# -*- coding: utf-8 -*-
"""Lista pasos del job y artefactos del último run de publicar-web."""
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
H = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"}


def api(ruta):
    return json.loads(urllib.request.urlopen(urllib.request.Request(BASE + ruta, headers=H)).read())


runs = api("/actions/workflows/publicar-web.yml/runs?per_page=2")
for run in runs["workflow_runs"]:
    print("run:", run["id"], run["status"], run["conclusion"], run["created_at"])
    jobs = api(f"/actions/runs/{run['id']}/jobs")
    for job in jobs["jobs"]:
        for paso in job["steps"]:
            print(f"   paso: {paso['name']} -> {paso['conclusion']}")
    arts = api(f"/actions/runs/{run['id']}/artifacts")
    print("   artefactos:", [(a["name"], a["size_in_bytes"]) for a in arts["artifacts"]])
    print()
