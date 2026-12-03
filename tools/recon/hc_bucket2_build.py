#!/usr/bin/env python3
"""Build recon/help-center/features/bucket-2.json from compact notes files, and validate it.

    python3 -I tools/recon/hc_bucket2_build.py <out.json> <notes.txt> [<notes.txt> ...]

Notes format (one action per line, fields separated by " | "):
    @area <Area name>
    @cap <Capability name> | <capability_slug>
    <verb_object> | <Name> | <kind> | <opId,opId or -> | <ui_hint or -> | <plan_gated> | <article id,article id>
Lines starting with "#" and blank lines are ignored. The same @area/@cap may appear again later: actions are merged.
Fails (exit 1) on: bad field count, unknown kind, operationId not in operations.jsonl, source article outside
the bucket's sections, duplicate id. Stdlib only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SECTIONS = {6066427982994, 202171449, 28562100064530, 9756681375634, 6112702938258, 6380159782418,
            4411988280338, 12710617773714, 6380107742482, 7503362627090, 10430262620050, 202195089,
            12170672459666, 202250125, 202160729, 37188582435986}
KINDS = {"read", "write", "destructive", "sends_messages", "billing", "account_security", "integration"}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def main(out, notes):
    ops = {json.loads(l)["operationId"] for l in (ROOT / "recon/public-api/operations.jsonl").open()}
    arts = [json.loads(l) for l in (ROOT / "recon/help-center/articles.jsonl").open()]
    mine = {str(a["id"]): a for a in arts if a["section_id"] in SECTIONS}
    areas, ids, cited, errors = {}, {}, set(), []
    area = cap = cap_slug = None
    for path in notes:
        for n, raw in enumerate(Path(path).read_text().splitlines(), 1):
            line = raw.strip()
            where = f"{Path(path).name}:{n}"
            if not line or line.startswith("#"):
                continue
            if line.startswith("@area "):
                area, cap = line[6:].strip(), None
                continue
            if line.startswith("@cap "):
                cap, cap_slug = [x.strip() for x in line[5:].split(" | ")]
                continue
            f = [x.strip() for x in line.split(" | ")]
            if len(f) != 7 or not area or not cap:
                errors.append(f"{where}: expected 7 fields under @area/@cap, got {len(f)}: {line[:80]}")
                continue
            vo, name, kind, api, hint, plan, src = f
            api = [] if api == "-" else [x.strip() for x in api.split(",")]
            src = [x.strip() for x in src.split(",")]
            aid = f"{slug(area)}.{cap_slug}.{vo}"
            if vo != slug(vo):
                errors.append(f"{where}: verb_object not snake_case: {vo}")
            if kind not in KINDS:
                errors.append(f"{where}: bad kind {kind}")
            errors += [f"{where}: unknown operationId {o}" for o in api if o not in ops]
            errors += [f"{where}: article {s} not in this bucket" for s in src if s not in mine]
            if not plan:
                errors.append(f"{where}: empty plan_gated")
            if aid in ids:
                errors.append(f"{where}: duplicate id {aid} (first at {ids[aid]})")
            ids[aid] = where
            cited.update(src)
            areas.setdefault(area, {}).setdefault(cap, []).append({
                "id": aid, "name": name, "kind": kind, "public_api": api,
                "ui_hint": "" if hint == "-" else hint, "plan_gated": plan,
                "sources": [f"hc:{s}" for s in src]})
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    doc = [{"area": a, "capabilities": [{"capability": c, "actions": acts} for c, acts in caps.items()]}
           for a, caps in areas.items()]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    back = json.loads(Path(out).read_text())  # the check: the file parses and round-trips
    assert back == doc
    total = sum(len(c["actions"]) for a in back for c in a["capabilities"])
    for a in back:
        print(f'{sum(len(c["actions"]) for c in a["capabilities"]):4d} actions {len(a["capabilities"]):3d} caps  {a["area"]}')
    uncited = sorted(set(mine) - cited)
    print(f"TOTAL actions={total} areas={len(back)} articles={len(mine)} cited={len(cited)} uncited={len(uncited)}")
    for i in uncited:
        print(f"  uncited hc:{i} | {mine[i]['section']} | {mine[i]['title']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
