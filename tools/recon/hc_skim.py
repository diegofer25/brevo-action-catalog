"""Compact skim of Help Center bodies: headings + UI-step/plan lines, truncated.
Usage: python3 -I tools/recon/hc_skim.py <bodies_dir> <id> [<id> ...]
"""
import re
import sys

KEEP = re.compile(r"^#|[Cc]lick|[Gg]o to|[Ss]elect |[Ee]nable|[Aa]ctivate|[Dd]elete|[Ee]xport|[Ii]mport|toggle|[Pp]lan\b|plans|app\.brevo|account-app|[Ss]ave|>")
d = sys.argv[1]
for i in sys.argv[2:]:
    print(f"== {i}")
    for line in open(f"{d}/{i}.txt", encoding="utf-8"):
        s = line.strip()
        if s.startswith("[image:") or not KEEP.search(s):
            continue
        s = re.sub(r"\(https://help\.(brevo|sendinblue)\.com[^)]*\)|\(#[^)]*\)", "", s)
        print(s[:180])
