"""Create labels and issues from issues.json with the GitHub CLI.

Usage: python issues/seed_issues.py OWNER/Clip
Requires: gh (authenticated). Run from the repo root.
"""
import json
import subprocess
import sys

repo = sys.argv[1]
issues = json.load(open("issues/issues.json"))
for label in sorted({l for i in issues for l in i["labels"]}):
    subprocess.run(["gh", "label", "create", label, "--repo", repo, "--force"], check=False)
for i in issues:
    cmd = ["gh", "issue", "create", "--repo", repo, "--title", i["title"], "--body", i["body"]]
    for label in i["labels"]:
        cmd += ["--label", label]
    subprocess.run(cmd, check=True)
