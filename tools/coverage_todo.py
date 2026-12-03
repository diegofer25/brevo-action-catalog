"""Work-lists for the coverage-mapping agents: which catalog actions perform each feature-map action?

    python3 -I tools/coverage_todo.py [chunks=10]

Writes discovery/coverage/todo-<n>.tsv (feature id, name, UI hint, public operations already linked)
and discovery/coverage/index-observed.tsv / index-inferred.tsv (private and MCP actions: id, status, kind, name, request).
The agents answer in discovery/coverage/map-<n>.json; tools/build_catalog.py folds those in.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "discovery/coverage"

def main(chunks=10):
    OUT.mkdir(exist_ok=True)
    acts = [a for a in json.loads((ROOT / "catalog/catalog.json").read_text()) if not a["id"].startswith("api.")]
    line = lambda a: f"{a['id']}\t{a['status']}\t{a['kind']}\t{a['name']}\t{a['request'].get('method') or 'MCP'} {a['request'].get('url') or a['request'].get('tool')}\n"
    (OUT / "index-observed.tsv").write_text("".join(line(a) for a in acts if a["status"] != "inferred"))  # small: read whole
    (OUT / "index-inferred.tsv").write_text("".join(line(a) for a in acts if a["status"] == "inferred"))  # large: grep
    fm = json.loads((ROOT / "recon/feature-map.json").read_text())
    feats = [(area["area"], f) for area in fm["areas"] for cap in area["capabilities"] for f in cap["actions"]]
    size = -(-len(feats) // chunks)
    for n in range(chunks):
        (OUT / f"todo-{n}.tsv").write_text("".join(
            f"{f['id']}\t{f['name']}\t{f.get('ui_hint') or ''}\t{','.join(f.get('public_api') or [])}\n" for _, f in feats[n * size:(n + 1) * size]))
    print(f"{len(feats)} features in {chunks} chunks, {len(acts)} private/mcp actions -> {OUT.relative_to(ROOT)}/")

if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:2]))
