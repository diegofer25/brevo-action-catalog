#!/usr/bin/env python3
"""List Help Center articles for a set of section ids (id, body size, title).

    python3 -I tools/recon/hc_slice.py <section id> [<section id> ...]

Stdlib only; run with -I (articles.jsonl is derived from untrusted downloads).
"""
import json
import sys
from pathlib import Path

HC = Path(__file__).resolve().parents[2] / "recon" / "help-center"


def main(section_ids):
    arts = [json.loads(line) for line in (HC / "articles.jsonl").open()]
    total = 0
    for sid in section_ids:
        sel = [a for a in arts if str(a["section_id"]) == sid]
        name = sel[0]["section"] if sel else "?"
        print("\n## %s | %s | %d articles" % (sid, name, len(sel)))
        for a in sel:
            body = HC / "bodies" / ("%s.txt" % a["id"])
            size = body.stat().st_size if body.exists() else -1
            total += 1
            print("  %s\t%d\t%s" % (a["id"], size, a["title"]))
    print("\nTOTAL %d" % total)


if __name__ == "__main__":
    main(sys.argv[1:])
