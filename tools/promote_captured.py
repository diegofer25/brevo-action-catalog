"""Hypotheses that live traffic confirmed: an `inferred` action (read from the bundles) whose method and
URL template match an exchange the recorder saw with a 2xx answer becomes `captured`, citing that capture.

    python3 -I tools/promote_captured.py            # report
    python3 -I tools/promote_captured.py --write    # update catalog/inferred/*.json
    python3 -I tools/promote_captured.py --replay   # also re-run the matched GETs through bin/brevo with the
                                                    # captured parameters; 2xx -> `replayed`
"""
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl

ROOT = Path(__file__).resolve().parent.parent


def url_re(u):
    return re.compile("^" + re.sub(r"\\\{(\w+)\\\}", r"(?P<\1>[^/]+)", re.escape(u.split("?")[0])) + "/?$")


def main():
    seen = {}  # (method, url without query) -> (capture id, full url), first 2xx only
    with (ROOT / "captures/log.jsonl").open() as log:
        for line in log:
            if '"type":"http"' not in line:
                continue
            r = json.loads(line)
            if 200 <= (r.get("status") or 0) < 300:
                seen.setdefault((r["method"], r["url"].split("?")[0]), (r["id"], r["url"]))
    by_method = {}
    for (m, u), v in seen.items():
        by_method.setdefault(m, []).append((u, v))
    # endpoints an explorer already recorded: the build drops their bundle twin, so leave those alone
    strong = [(a["request"].get("method"), url_re(a["request"]["url"])) for f in (ROOT / "catalog/private").glob("*.json")
              for a in json.loads(f.read_text()) if a.get("status") != "inferred" and str(a.get("request", {}).get("url", "")).startswith("http")]
    n = ran = ok = 0
    for f in sorted((ROOT / "catalog/inferred").glob("*.json")):
        acts = json.loads(f.read_text())
        for a in acts:
            r = a["request"]
            again = a["status"] == "captured" and (a.get("evidence") or {}).get("captured_note")  # promoted by an earlier run
            if not (a["status"] == "inferred" or again) or r.get("transport") != "browser_session" or not str(r.get("url", "")).startswith("https://"):
                continue
            if any(m == r["method"] and x.match(re.sub(r"\{\w+\}", "x", r["url"].split("?")[0])) for m, x in strong):
                continue
            rx = url_re(r["url"])
            # a path value with no digit ("config", "count") is more likely a sibling endpoint than an id: no match
            hit = next(((u, v, m) for u, v in by_method.get(r["method"].upper(), [])
                        if (m := rx.match(u)) and all(re.search(r"\d", x) for x in m.groupdict().values())), None)
            if not hit:
                continue
            _, (cid, full), m = hit
            n += 1
            a["status"] = "captured"
            a.setdefault("evidence", {})["captures"] = [cid]
            a["evidence"]["captured_note"] = "request template read from the bundle; the same method and path were then seen in live traffic with a 2xx answer"
            if "--replay" in sys.argv and r["method"].upper() == "GET" and a.get("kind") == "read":
                q = dict(parse_qsl(urlsplit(full).query, keep_blank_values=True))
                inputs = dict(m.groupdict())
                for k, t in (r.get("query") or {}).items():  # {"limit": "{{limit}}"}: feed the captured value
                    name = re.fullmatch(r"\{\{(\w+)\}\}", str(t))
                    if name and k in q:
                        inputs[name[1]] = q[k]
                ran += 1
                p = subprocess.run([str(ROOT / "bin/brevo"), "run", a["id"], json.dumps(inputs)], capture_output=True, text=True, timeout=120)
                try:
                    res = json.loads(p.stdout)
                except json.JSONDecodeError:
                    res = {}
                if res.get("ok"):
                    ok += 1
                    a["status"] = "replayed"
                    a["evidence"]["replay"] = f"re-run through bin/brevo with the parameters of capture {cid}: HTTP {res.get('status')}"
                print(a["id"], res.get("status"), res.get("error", ""), flush=True)
        if "--write" in sys.argv or "--replay" in sys.argv:
            f.write_text(json.dumps(acts, indent=1, ensure_ascii=False))
    print(f"{n} inferred actions matched live 2xx traffic; replayed {ok}/{ran}")


if __name__ == "__main__":
    assert url_re("https://h/a/{id}/b").match("https://h/a/12/b")["id"] == "12" and not url_re("https://h/a/{id}").match("https://h/a/1/2")
    main()
