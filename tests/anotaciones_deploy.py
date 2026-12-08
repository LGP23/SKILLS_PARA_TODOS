# -*- coding: utf-8 -*-
"""Lee las anotaciones de check-runs del último commit (motivo del fallo de deploy)."""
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

runs = json.loads(urllib.request.urlopen(urllib.request.Request(
    BASE + "/actions/workflows/publicar-web.yml/runs?per_page=1",
    headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"})).read())
sha = runs["workflow_runs"][0]["head_sha"]
print("commit:", sha[:8])

checks = json.loads(urllib.request.urlopen(urllib.request.Request(
    BASE + f"/commits/{sha}/check-runs",
    headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"})).read())
for c in checks["check_runs"]:
    print("check:", c["name"], "->", c["conclusion"])
    r = urllib.request.urlopen(urllib.request.Request(
        BASE + f"/check-runs/{c['id']}/annotations",
        headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"})).read()
    for a in json.loads(r):
        print("   anotacion:", a.get("annotation_level"), "-", a.get("message"))
