"""Publishable evidence: the shape of what was captured and replayed, with every value removed.

    python3 -I tools/export_evidence.py

captures/ never leaves the machine (redacted, but it still holds account data). This writes, for
every capture a catalog action cites and every executor run, only what proves the exchange happened:
    evidence/captures.jsonl   id, time, method, URL (query values dropped), status, request/response key skeleton
    evidence/runs.jsonl       time, action id, transport, method, URL, status, ok   (bin/brevo executions)
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_catalog import scrub  # noqa: E402  same rules as the catalog: no mailbox, phone, IP, account token
OUT = ROOT / "evidence"
EMAIL = re.compile(r"[^/@\s]+(@|%40)[^/@\s]+\.[a-z]{2,}", re.I)


def shape(v, depth=0):
    """type skeleton: keys and types survive, values do not"""
    if isinstance(v, dict):
        return {EMAIL.sub("{email}", k): shape(x, depth + 1) for k, x in list(v.items())[:40]} if depth < 4 else "object"
    if isinstance(v, list):
        return [shape(v[0], depth + 1)] if v else []
    return "null" if v is None else type(v).__name__


def url(u):
    s = urlsplit(u)
    keys = sorted({k for k, _ in parse_qsl(s.query, keep_blank_values=True)})
    return f"{s.scheme}://{s.netloc}{EMAIL.sub('{email}', s.path)}" + ("?" + "&".join(f"{k}=…" for k in keys) if keys else "")


def main():
    cited = {}
    for f in (ROOT / "catalog").glob("*/*.json"):
        for a in json.loads(f.read_text()):
            for cid in (a.get("evidence") or {}).get("captures") or []:
                cited.setdefault(cid, []).append(a["id"])
    OUT.mkdir(exist_ok=True)
    n = 0
    with (ROOT / "captures/log.jsonl").open() as log, (OUT / "captures.jsonl").open("w") as out:
        for line in log:
            if line[7:14] not in cited:  # {"id":"c012345": cheap pre-filter before parsing
                continue
            r = json.loads(line)
            if r.get("type") != "http":
                continue
            row = {"id": r["id"], "ts": r["ts"], "actions": cited[r["id"]], "method": r["method"], "url": url(r["url"]), "status": r.get("status")}
            if "req_body" in r:
                row["request_shape"] = shape(r["req_body"])
            if "res_body" in r:
                row["response_shape"] = shape(r["res_body"])
            out.write(scrub(json.dumps(row, ensure_ascii=False)) + "\n")
            n += 1
    runs = [json.loads(x) for x in (ROOT / "captures/runs.jsonl").read_text().splitlines() if x.strip()]
    keep = ("ts", "action", "transport", "method", "status", "ok")
    (OUT / "runs.jsonl").write_text("".join(scrub(json.dumps({**{k: r.get(k) for k in keep}, "url": url(r["url"]) if r.get("url") else None})) + "\n" for r in runs))
    print(f"{n}/{len(cited)} cited captures and {len(runs)} executor runs -> evidence/")


if __name__ == "__main__":
    assert shape({"a@b.co": [{"x": 1, "y": None}], "s": "secret"}) == {"{email}": [{"x": "int", "y": "null"}], "s": "str"}
    assert url("https://h.brevo.com/c/a%40b.co/x?email=a@b.co&p=1") == "https://h.brevo.com/c/{email}/x?email=…&p=…"
    main()
