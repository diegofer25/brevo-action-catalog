#!/usr/bin/env python3
"""Print Help Center article bodies compactly, for reading many of them in one go.

    python3 -I tools/recon/hc_view.py [--outline] [--width N] <article id> [<article id> ...]

Drops "[image: ...]" lines and blank lines, truncates each line to --width chars (default 500).
--outline keeps only headings and list items. Stdlib only; run with -I (bodies are untrusted).
"""
import json
import sys
from pathlib import Path

HC = Path(__file__).resolve().parents[2] / "recon" / "help-center"


def main(argv):
    outline = "--outline" in argv
    width = int(argv[argv.index("--width") + 1]) if "--width" in argv else 500
    ids = [a for a in argv if a.isdigit() and a != str(width)]
    meta = {str(a["id"]): a for a in map(json.loads, (HC / "articles.jsonl").open())}
    for i in ids:
        a = meta[i]
        print(f"\n===== hc:{i} | {a['section']} | {a['title']} | updated {a['updated_at'][:10]}")
        for line in (HC / "bodies" / f"{i}.txt").read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("[image:"):
                continue
            if outline and not line.startswith(("#", "- ")):
                continue
            print(line if len(line) <= width else line[:width] + " [...]")


if __name__ == "__main__":
    main(sys.argv[1:])
