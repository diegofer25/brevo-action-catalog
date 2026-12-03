#!/usr/bin/env python3
"""Build recon/help-center/features/bucket-1.json from compact hand-written notes, and check it.

    python3 -I tools/recon/hc_features_bucket1.py <out.json> <notes.txt> [<notes.txt> ...]

Notes format (one action per line, written while reading the Help Center bodies):
    !sections <section id>,<section id>,...        the slice (used to count articles with no action)
    @ <Area> :: <Capability>                       applies to the action lines that follow
    <Name> | <kind> | <operationId,...> | <ui_hint> | <plan_gated> | <article id,...>
    # comment
The same Area/Capability/Name on several lines is one action: sources and public_api are merged.
id = slug(area).slug(capability).slug(name without a/an/the/your/my).
The run fails (assert) on an unknown kind, operationId or article id, a source outside the slice, or a duplicate id.
Stdlib only; run with -I (articles.jsonl / operations.jsonl are downloaded data).
"""
import json
import re
import sys
from pathlib import Path

RECON = Path(__file__).resolve().parents[2] / "recon"
KINDS = {"read", "write", "destructive", "sends_messages", "billing", "account_security", "integration"}
STOP = {"a", "an", "the", "your", "my"}


def slug(text, drop_stopwords=False):
    words = re.sub(r"[^a-z0-9]+", " ", text.lower().replace("&", " and ")).split()
    if drop_stopwords:
        words = [w for w in words if w not in STOP]
    return "_".join(words)


def csv(field):
    return [x.strip() for x in field.split(",") if x.strip()]


def main(out_path, note_paths):
    ops = {json.loads(line)["operationId"] for line in (RECON / "public-api" / "operations.jsonl").open()}
    articles = {str(a["id"]): a for a in map(json.loads, (RECON / "help-center" / "articles.jsonl").open())}
    sections, areas, by_id = set(), {}, {}
    for path in note_paths:
        area = cap = None
        for n, line in enumerate(Path(path).read_text().splitlines(), 1):
            line, where = line.strip(), f"{path}:{n}"
            if not line or line.startswith("#"):
                continue
            if line.startswith("!sections"):
                sections |= set(csv(line.split(None, 1)[1]))
                continue
            if line.startswith("@"):
                area, cap = (x.strip() for x in line[1:].split("::"))
                continue
            f = [x.strip() for x in line.split("|")]
            assert len(f) == 6, f"{where}: expected 6 fields, got {len(f)}"
            name, kind, api, hint, plan, src = f[0], f[1], csv(f[2]), f[3], f[4], csv(f[5])
            assert area and name and plan and src, f"{where}: missing area/name/plan/sources"
            assert kind in KINDS, f"{where}: bad kind {kind!r}"
            for op in api:
                assert op in ops, f"{where}: unknown operationId {op!r}"
            for s in src:
                assert s in articles, f"{where}: unknown article {s!r}"
            aid = f"{slug(area)}.{slug(cap)}.{slug(name, True)}"
            act = areas.setdefault(area, {}).setdefault(cap, {}).get(name)
            if act is None:
                assert aid not in by_id, f"{where}: duplicate id {aid}"
                act = by_id[aid] = areas[area][cap][name] = {
                    "id": aid, "name": name, "kind": kind, "public_api": [], "ui_hint": hint,
                    "plan_gated": plan, "sources": []}
            elif (act["kind"], act["plan_gated"]) != (kind, plan):
                print(f"WARN {where}: {aid} repeats with another kind/plan; first one kept")
            act["ui_hint"] = act["ui_hint"] or hint
            act["public_api"] += [op for op in api if op not in act["public_api"]]
            act["sources"] += [f"hc:{s}" for s in src if f"hc:{s}" not in act["sources"]]
    assert sections, "no !sections line"
    slice_ids = {i for i, a in articles.items() if str(a["section_id"]) in sections}
    cited = {s[3:] for a in by_id.values() for s in a["sources"]}
    assert cited <= slice_ids, f"sources outside the slice: {sorted(cited - slice_ids)}"
    result = [{"area": area, "capabilities": [{"capability": cap, "actions": list(actions.values())}
                                              for cap, actions in caps.items()]}
              for area, caps in areas.items()]
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n")
    json.loads(Path(out_path).read_text())  # the file parses
    skipped = sorted(slice_ids - cited, key=lambda i: (articles[i]["section"], articles[i]["title"]))
    print(json.dumps({
        "file": str(out_path), "actionCount": len(by_id), "sliceArticles": len(slice_ids),
        "skippedArticles": len(skipped),
        "areas": [{"area": r["area"], "capabilities": len(r["capabilities"]),
                   "actions": sum(len(c["actions"]) for c in r["capabilities"])} for r in result],
        "kinds": {k: sum(a["kind"] == k for a in by_id.values()) for k in sorted(KINDS)},
        "withPublicApi": sum(bool(a["public_api"]) for a in by_id.values()),
    }, indent=1))
    for i in skipped:
        print(f"SKIPPED hc:{i} | {articles[i]['section']} | {articles[i]['title']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
