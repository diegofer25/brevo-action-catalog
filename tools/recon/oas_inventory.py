#!/usr/bin/env python3
"""Flatten the Brevo OpenAPI spec into operations.jsonl, one JSON object per operation.

Run from anywhere (the spec is untrusted downloaded data, hence -I; PyYAML is only
needed because the primary spec is YAML):

    uv run --with pyyaml python -I tools/recon/oas_inventory.py [SPEC [OUT]]

Fields written per line:
  operationId        the spec's value. When the spec has none, backfilled from the docs-site
                     per-API specs next to it (raw/openapi/*.json: same method + path, their
                     "<tag>_" prefix dropped). null when neither source names the operation.
  operationIdSource  "spec" | "docs-openapi" | null  -- provenance of operationId
  method, path, tags, summary, deprecated            -- verbatim from the spec
  pathParams, queryParams   parameter names (path-item level + operation level)
  hasBody            the operation declares a requestBody
  bodyRequired       top-level required fields of the body schema (application/json preferred):
                     own `required` + allOf parts + fields required by EVERY oneOf/anyOf variant
  successStatus      lowest declared 2xx status code (int), or null
"""
import collections
import json
import re
import sys
from pathlib import Path

PUB = Path(__file__).resolve().parents[2] / "recon" / "public-api"
METHODS = ("get", "put", "post", "delete", "patch", "options", "head", "trace")


def load(path):
    if path.suffix == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    import yaml  # only YAML specs need it

    return yaml.safe_load(path.read_text(encoding="utf-8"))


def deref(node, root):
    # ponytail: local "#/a/b" refs only (all these specs use); add ~0/~1 unescaping
    # and external files if a spec ever needs them.
    seen = set()
    while isinstance(node, dict) and "$ref" in node and node["$ref"] not in seen:
        seen.add(node["$ref"])
        target = root
        for key in node["$ref"].removeprefix("#/").split("/"):
            target = target[key]
        node = target
    return node


def required(schema, root, depth=0):
    schema = deref(schema, root)
    if not isinstance(schema, dict) or depth > 20:  # depth guard for recursive schemas
        return set()
    req = set(schema.get("required") or [])
    for part in schema.get("allOf") or []:
        req |= required(part, root, depth + 1)
    for key in ("oneOf", "anyOf"):
        if schema.get(key):
            req |= set.intersection(*(required(v, root, depth + 1) for v in schema[key]))
    return req


def operations(spec):
    for path, item in spec["paths"].items():
        item = deref(item, spec)
        for method in METHODS:
            if method not in item:
                continue
            op = item[method]
            params = {}  # (in, name) -> param; operation level overrides path-item level
            for p in (item.get("parameters") or []) + (op.get("parameters") or []):
                p = deref(p, spec)
                params[p["in"], p["name"]] = p
            content = deref(op.get("requestBody") or {}, spec).get("content") or {}
            media = content.get("application/json") or next(iter(content.values()), {})
            ok = sorted(int(c) for c in map(str, op.get("responses") or {}) if re.fullmatch(r"2\d\d", c))
            yield {
                "operationId": op.get("operationId"),
                "operationIdSource": "spec" if op.get("operationId") else None,
                "method": method.upper(),
                "path": path,
                "tags": op.get("tags") or [],
                "summary": op.get("summary"),
                "deprecated": bool(op.get("deprecated")),
                "pathParams": sorted((n for w, n in params if w == "path"), key=lambda n: path.find("{%s}" % n)),
                "queryParams": [n for w, n in params if w == "query"],
                "hasBody": "requestBody" in op,
                "bodyRequired": sorted(required(media.get("schema") or {}, spec)),
                "successStatus": ok[0] if ok else None,
            }


def docs_ids(folder):
    """(METHOD, path) -> operationId from the docs-site per-API specs, minus their '<tag>_' prefix."""
    return {
        (row["method"], row["path"]): row["operationId"].split("_", 1)[-1]
        for f in sorted(folder.glob("*.json"))
        for row in operations(load(f))
        if row["operationId"]
    }


def main():
    spec_path = Path(sys.argv[1]) if len(sys.argv) > 1 else PUB / "raw" / "swagger_definition_v3.yml"
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else PUB / "operations.jsonl"
    spec = load(spec_path)
    rows = list(operations(spec))

    fallback = docs_ids(spec_path.parent / "openapi")
    for row in rows:
        key = row["method"], row["path"]
        if row["operationId"]:
            # the backfill rule must agree with the spec wherever both sources name the operation
            assert fallback.get(key, row["operationId"]) == row["operationId"], key
        elif key in fallback:
            row["operationId"], row["operationIdSource"] = fallback[key], "docs-openapi"

    # self-check: fails loudly if the flattening or the backfill ever goes wrong
    ids = [r["operationId"] for r in rows if r["operationId"]]
    assert len(ids) == len(set(ids)), "duplicate operationId"
    assert len({(r["method"], r["path"]) for r in rows}) == len(rows), "duplicate method+path"
    for r in rows:
        assert sorted(r["pathParams"]) == sorted(re.findall(r"\{([^}]+)\}", r["path"])), r["path"]

    out_path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")

    count = collections.Counter
    print(f"{len(rows)} operations over {len(spec['paths'])} paths -> {out_path}")
    print("methods:", dict(count(r["method"] for r in rows).most_common()))
    print("operationIdSource:", dict(count(str(r["operationIdSource"]) for r in rows)))
    print("deprecated:", [f'{r["method"]} {r["path"]}' for r in rows if r["deprecated"]])
    print("hasBody:", sum(r["hasBody"] for r in rows), "| no declared 2xx:", sum(r["successStatus"] is None for r in rows))
    print("multi-tag operations:", sum(len(r["tags"]) > 1 for r in rows))
    for tag, n in sorted(count(t for r in rows for t in r["tags"]).items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {n:4d}  {tag}")


if __name__ == "__main__":
    main()
