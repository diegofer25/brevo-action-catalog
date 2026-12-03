"""Assemble the catalog: merge every surface, fold in verification results, write the index and stats.

    python3 -I tools/build_catalog.py            # merged view + stats; source files untouched
    python3 -I tools/build_catalog.py --final    # also write final statuses back into the source files

Inputs : catalog/{public,mcp,private,inferred}/*.json   action records (see tools/brevo.ts, interface Action)
         verification/*.jsonl                           fresh-agent results; a later attempt overrides an earlier one
         discovery/coverage/map-*.json                  feature-map action id -> catalog action ids (optional)
         recon/feature-map.json                         what users can do, from the help center + public API
Outputs: catalog/catalog.json  (single file, every action, final status)
         catalog/INDEX.md      (one line per action, grouped by area: what an agent greps first)
         catalog/STATS.json    (counts by surface, status, kind, area; coverage against the feature map)
The per-surface files stay the source of truth; bin/brevo reads them directly. Verification moves a
status: pass -> verified; fail -> a private action drops back to captured (the capture is still real,
the template is not proven). Inferred actions that duplicate a stronger record are dropped.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT / "catalog"
LADDER = ["inferred", "documented", "captured", "replayed", "verified"]
AREA_ALIAS = {"Account & settings": "Account and settings"}
# a real mailbox (the account owner's, typed by an agent as an example) never ships: same rule as tools/leakcheck.sh
MAILBOX = re.compile(r"[A-Za-z0-9._%+-]+@(gmail|googlemail|hotmail|outlook|live|yahoo|icloud|proton|protonmail)\.[a-z.]+")

# other personal values an account answers with: phone numbers, IP addresses (same rule as tools/leakcheck.sh)
PERSONAL = [(re.compile(r"\+\d{10,14}\b"), "+10000000000"),
            (re.compile(r"\b(?:[0-9a-fA-F]{1,4}:){4,7}[0-9a-fA-F]{1,4}\b"), "2001:db8::1"),
            (re.compile(r"\b(?!(?:127|10|192\.168|203\.0\.113|192\.0\.2|198\.51\.100|0\.0)\.)(?:\d{1,3}\.){3}\d{1,3}\b"), "203.0.113.1"),
            # capability links of the test account's own objects: public form URLs and template share links
            (re.compile(r"(sibforms\.com/serve/)[A-Za-z0-9_%=\-]+"), r"\1<form-token>"),
            (re.compile(r"MUIFA[A-Za-z0-9_%=\-]{20,}"), "<form-token>"),
            (re.compile(r"\b[0-9a-z]{8}(\.sibforms\.com)"), r"<account>\1"),
            (re.compile(r"(templates/(?:email/)?import/)[A-Za-z0-9_\-]{16,}"), r"\1<share-token>")]


def impersonal(text):
    text = MAILBOX.sub("account-owner@example.com", text)
    for rx, to in PERSONAL:
        text = rx.sub(to, text)
    return text


def scrub(text):
    """impersonal() plus the local patterns of the git-ignored .auth/scrub.tsv (the owner's name, machine
    paths, ids and tokens of the test account): one "regex<TAB>replacement" per line"""
    f = ROOT / ".auth/scrub.tsv"
    text = impersonal(text)
    for line in f.read_text().splitlines() if f.exists() else []:
        if "\t" in line:
            pattern, to = line.split("\t", 1)
            text = re.sub(pattern, to, text)
    return text


def shape(v, depth=0):
    """keys and types of a JSON value, no values"""
    if isinstance(v, dict):
        return "{" + ", ".join(f"{k}: {shape(x, depth + 1)}" if depth < 1 else str(k) for k, x in list(v.items())[:25]) + "}"
    if isinstance(v, list):
        return f"[{len(v)} x {shape(v[0], depth + 1)}]" if v else "[]"
    return "null" if v is None else type(v).__name__


def no_payloads(text):
    """A verifier's note may quote what the account answered. Keep that it answered, drop the values:
    every JSON object or array embedded in the text becomes its key skeleton."""
    out, i, dec = [], 0, json.JSONDecoder()
    while i < len(text):
        if text[i] in "{[":
            try:
                v, j = dec.raw_decode(text, i)
                if isinstance(v, (dict, list)) and v:
                    out.append(shape(v))
                    i = j
                    continue
            except json.JSONDecodeError:
                pass
        out.append(text[i])
        i += 1
    text = "".join(out)
    cut = re.search(r'[\[{]\s*[\[{]?\s*"', text)  # a quoted payload that was cut short does not parse: drop it whole
    return text[:cut.start()].rstrip(" :,") + " (values omitted)" if cut else text


def load_actions():
    actions = {}
    for sub in ["public", "mcp", "private", "inferred"]:
        for f in sorted((CAT / sub).glob("*.json")) if (CAT / sub).exists() else []:
            for a in json.loads(f.read_text()):
                if not a.get("id") or a["id"].startswith("_probe") or "request" not in a:
                    continue
                a["_file"] = str(f.relative_to(ROOT))
                a["area"] = AREA_ALIAS.get(a.get("area"), a.get("area", "Other"))
                a.setdefault("kind", "unknown")  # the lint below reports it; the build must not die on one bad record
                a.setdefault("status", "inferred")
                a.setdefault("name", a["id"])
                actions[a["id"]] = a
    # an endpoint read from the bundles that an explorer's record already covers is not a separate action
    weak = lambda a: a["_file"].startswith("catalog/inferred/")
    strong = [(a["request"].get("method"), url_re(a)) for a in actions.values() if not weak(a) and a.get("status") != "inferred" and a["request"].get("url", "").startswith("http")]
    dup = [aid for aid, a in actions.items() if weak(a) and a["request"].get("url")
           and any(m == a["request"].get("method") and rx.match(re.sub(r"\{\w+\}", "x", a["request"]["url"].split("?")[0])) for m, rx in strong)]
    for aid in dup:
        del actions[aid]
    return actions


def problems(a):
    """Structural lint: a record that fails here cannot be executed from the catalog alone."""
    r, out = a["request"], []
    if r.get("transport") not in ("public_api", "browser_session", "mcp"):
        out.append(f"unknown transport {r.get('transport')!r}")
    elif r["transport"] == "mcp":
        if not r.get("tool"):
            out.append("mcp action without request.tool")
    elif not r.get("method") or not r.get("url"):
        out.append("missing request.method or request.url")
    elif r["transport"] == "browser_session" and not r["url"].startswith(("https://", "wss://")):
        out.append("private url is not absolute")
    if a.get("status") not in LADDER:
        out.append(f"status {a.get('status')!r} is not on the evidence ladder")
    if a.get("kind") not in ("read", "write", "destructive", "sends_messages", "billing", "account_security", "integration"):
        out.append(f"unknown kind {a.get('kind')!r}")
    blob = json.dumps(r, ensure_ascii=False)
    if "\u00ab" in blob:
        out.append("request template still holds a redaction placeholder")
    declared = set((a.get("inputs") or {}).get("properties") or {})
    used = set(re.findall(r"\{\{(\w+)\}\}", blob)) | set(re.findall(r"(?<!\{)\{(\w+)\}(?!\})", r.get("url") or ""))
    if used - declared:
        out.append(f"placeholders without an input: {sorted(used - declared)}")
    return out


def url_re(a):
    """request.url as a regex; each {name} placeholder matches one path segment"""
    return re.compile("^" + re.sub(r"\\\{\w+\\\}", "[^/]+", re.escape(a["request"]["url"].split("?")[0])) + "/?$")


def load_verification():
    """latest result per action; file order: <area>.jsonl, then <area>.attempt2.jsonl, ..."""
    results, clean = {}, defaultdict(list)
    files = sorted((ROOT / "verification").glob("*.jsonl"), key=lambda p: (p.name.split(".")[0], p.name.count("attempt"), p.name))
    for f in files:
        for line in f.read_text().splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            for k in ("test", "confirmed_by", "error", "diagnosis"):  # free text written by an agent: values out
                if isinstance(r.get(k), str):
                    r[k] = impersonal(no_payloads(r[k]))
            clean[f].append(r)
            if r.get("action") and not (r.get("result") == "skipped" and results.get(r["action"], {}).get("result") == "pass"):
                results[r["action"]] = {**r, "file": str(f.relative_to(ROOT))}  # a later skip never erases a pass
    if "--final" in sys.argv:  # the published files carry the same value-free text
        for f, rows in clean.items():
            f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    return results


def main():
    actions = load_actions()
    ver = load_verification()
    for aid, a in actions.items():
        v = ver.get(aid)
        if not v:
            continue
        a["verification"] = {k: v.get(k) for k in ("result", "status", "test", "confirmed_by", "error", "diagnosis", "ts", "file") if v.get(k) is not None}
        if v.get("result") == "pass":
            a["status"] = "verified"
        elif v.get("result") == "fail" and a["status"] in ("replayed", "verified"):
            a["status"] = "captured"
    unknown_ver = sorted(set(ver) - set(actions))
    lint = {aid: p for aid, a in actions.items() if (p := problems(a))}

    by_area = defaultdict(list)
    for a in actions.values():
        by_area[a.get("area", "Other")].append(a)

    surface = lambda a: {"public_api": "public", "browser_session": "private", "mcp": "mcp"}.get(a["request"].get("transport"), "private")
    stats = {
        "actions": len(actions),
        "by_surface": Counter(surface(a) for a in actions.values()),
        "by_status": Counter(a["status"] for a in actions.values()),
        "by_surface_status": Counter(f"{surface(a)}:{a['status']}" for a in actions.values()),
        "by_kind": Counter(a["kind"] for a in actions.values()),
        "lint_problems": lint,
        "verification": {
            "tested": sum(1 for v in ver.values() if v.get("result") in ("pass", "fail")),
            "passed": sum(1 for v in ver.values() if v.get("result") == "pass"),
            "failed": sum(1 for v in ver.values() if v.get("result") == "fail"),
            "skipped": sum(1 for v in ver.values() if v.get("result") == "skipped"),
            "results_for_unknown_ids": unknown_ver,
        },
        "by_area": {area: {
            "actions": len(xs),
            **Counter(f"{surface(a)}:{a['status']}" for a in xs),
        } for area, xs in sorted(by_area.items())},
    }

    # coverage against the feature map (what users can do according to the help center + API)
    fm_path = ROOT / "recon/feature-map.json"
    if fm_path.exists():
        fm = json.loads(fm_path.read_text())
        feats = [act for area in fm["areas"] for cap in area["capabilities"] for act in cap["actions"]]
        cov = defaultdict(list)  # feature id -> catalog ids, as mapped by the coverage agents (tools/coverage_todo.py)
        maps = sorted((ROOT / "discovery/coverage").glob("map-*.json"))
        for m in maps:
            for k, v in json.loads(m.read_text()).items():
                cov[k] += v if isinstance(v, list) else []
        op_to_action = {a["public_equivalent"]: a["id"] for a in actions.values() if surface(a) == "public" and a.get("public_equivalent")}
        # features matched only through a generic action (one trigger type of "add a trigger"): counted apart,
        # because the action was executed with another variant than the one the feature names
        variant = {x for v in (ROOT / "discovery/coverage").glob("variant-*.json") for x in json.loads(v.read_text())}
        best = Counter()
        rows = []
        for f in feats:
            ids = set(cov.get(f["id"], [])) | {op_to_action[o] for o in f.get("public_api", []) if o in op_to_action}
            ids = [i for i in ids if i in actions]
            top = max((LADDER.index(actions[i]["status"]) for i in ids), default=-1)
            level = LADDER[top] if top >= 0 else "missing"
            if f["id"] in variant and level != "missing" and not f.get("public_api"):
                level = "variant"
            best[level] += 1
            rows.append({"feature": f["id"], "name": f["name"], "priority": f.get("priority"), "plan_gated": f.get("plan_gated"), "level": level, "actions": ids})
        n = len(feats)
        p0 = [r for r in rows if r["priority"] == "P0"]
        stats["coverage"] = {
            "feature_map_actions": n,
            "covered_any": n - best["missing"],
            "by_best_status": dict(best),
            "p0_actions": len(p0),
            "p0_covered": sum(1 for r in p0 if r["level"] != "missing"),
            "p0_executed": sum(1 for r in p0 if r["level"] in ("replayed", "verified")),
            "mapping_files": len(maps),
        }
        (ROOT / "discovery/coverage-detail.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))

    if "--final" in sys.argv:  # source files become the final catalog, so bin/brevo and catalog.json agree
        by_file = defaultdict(list)
        for a in actions.values():
            by_file[a["_file"]].append({k: v for k, v in a.items() if k != "_file"})
        for sub in ["public", "mcp", "private", "inferred"]:
            for f in (CAT / sub).glob("*.json"):
                f.write_text(json.dumps(by_file.get(str(f.relative_to(ROOT)), []), indent=1, ensure_ascii=False))
        # what identifies the account owner never ships (see scrub)
        for f in [*CAT.glob("*/*.json"), *(ROOT / "verification").glob("*.jsonl"), *(ROOT / "discovery/explorers").glob("*.md"),
                  *(ROOT / "discovery").glob("*.jsonl"), *(ROOT / "tools/recon").glob("*.sh")]:
            f.write_text(scrub(f.read_text()))
    out = sorted(({k: v for k, v in a.items() if k != "_file"} for a in actions.values()), key=lambda a: (a.get("area", ""), a["id"]))
    (CAT / "catalog.json").write_text(scrub(json.dumps(out, indent=1, ensure_ascii=False)))
    (CAT / "STATS.json").write_text(json.dumps(stats, indent=1, ensure_ascii=False))

    lines = ["# Brevo action catalog: index", "",
             f"{len(actions)} actions. Columns: id, surface (public = REST API key, private = web-app session, mcp = official MCP server), kind, status (verified > replayed > captured > documented > inferred), name.",
             "Details for any action: `bin/brevo describe <id>`. Search: `bin/brevo search <words>`.", ""]
    for area in sorted(by_area):
        xs = sorted(by_area[area], key=lambda a: (surface(a) != "private", a["id"]))
        lines += [f"## {area} ({len(xs)})", "", "| id | surface | kind | status | name |", "|---|---|---|---|---|"]
        lines += [f"| `{a['id']}` | {surface(a)} | {a['kind']} | {a['status']} | {re.sub(r'[|]', '/', a['name'])} |" for a in xs]
        lines.append("")
    (CAT / "INDEX.md").write_text("\n".join(lines))

    # reliability report: what was executed, by whom, and what failed
    cols = ["private:verified", "private:replayed", "private:captured", "private:inferred", "public:verified", "public:documented", "mcp:verified", "mcp:documented"]
    rel = ["# Reliability: what was captured, replayed and verified", "",
           "Generated by `tools/build_catalog.py` from the catalog and `verification/*.jsonl`. Status ladder:",
           "`inferred` (endpoint read in the app's code, never run) < `documented` (public spec, not run here) < `captured` (observed in the web app's own traffic) < `replayed` (re-executed with new inputs through `bin/brevo` after discovery) < `verified` (a fresh agent, given only the catalog and `SKILL.md`, executed it and confirmed the effect).", "",
           "| area | " + " | ".join(cols) + " | total |", "|---|" + "---:|" * (len(cols) + 1)]
    tot = Counter()
    for area, xs in sorted(by_area.items()):
        c = Counter(f"{surface(a)}:{a['status']}" for a in xs)
        tot.update(c)
        rel.append(f"| {area} | " + " | ".join(str(c.get(k, "")) for k in cols) + f" | {len(xs)} |")
    rel.append("| **all** | " + " | ".join(f"**{tot.get(k, 0)}**" for k in cols) + f" | **{len(actions)}** |")
    other = {k: v for k, v in tot.items() if k not in cols}
    if other:
        rel += ["", f"Not in the table: {dict(other)}"]
    v = stats["verification"]
    rel += ["", "## Fresh-agent verification", "",
            f"{v['tested']} actions were attempted by agents that never saw the discovery session: {v['passed']} passed, {v['failed']} failed, {v['skipped']} were skipped (plan gate, missing precondition, or a guardrail).", ""]
    for title, want in (("Failed", "fail"), ("Skipped", "skipped")):
        rows = [(aid, x) for aid, x in sorted(ver.items()) if x.get("result") == want and aid in actions]
        if rows:
            rel += [f"### {title} ({len(rows)})", "", "| action | http | why |", "|---|---|---|"]
            rel += [f"| `{aid}` | {x.get('status') or ''} | {re.sub(r'[|\n]', ' ', str(x.get('diagnosis') or x.get('error') or x.get('test') or ''))[:260]} |" for aid, x in rows]
            rel.append("")
    (CAT / "RELIABILITY.md").write_text("\n".join(rel))
    # the headline numbers of README.md are generated, never typed
    readme = ROOT / "README.md"
    if readme.exists() and "<!-- NUMBERS:START -->" in readme.read_text():
        ss = stats["by_surface_status"]
        row = lambda label, sf: f"| {label} | {stats['by_surface'].get(sf, 0)} | " + " | ".join(str(ss.get(f"{sf}:{st}", "")) for st in reversed(LADDER)) + " |"
        block = ["| surface | actions | verified by a fresh agent | replayed | captured | documented | inferred |", "|---|---:|---:|---:|---:|---:|---:|",
                 row("private: the web app's own endpoints, run inside the signed-in browser", "private"),
                 row("public: REST API with the account's API key", "public"),
                 row("mcp: only what Brevo's MCP server offers beyond the REST API", "mcp"),
                 f"| **total** | **{len(actions)}** | " + " | ".join(f"**{stats['by_status'].get(st, 0)}**" for st in reversed(LADDER)) + " |", ""]
        if "coverage" in stats:
            c = stats["coverage"]
            b = c["by_best_status"]
            ran = b.get("verified", 0) + b.get("replayed", 0)
            block += [f"Coverage is measured against a feature map of {c['feature_map_actions']:,} things a user can do in Brevo (built from 715 help-center articles and the API spec, all plans included): "
                      f"**{c['covered_any']:,}** have at least one catalog action; for **{ran:,}** of them that action was executed here (replayed or verified), "
                      f"{b.get('variant', 0):,} more go through a generic action that was executed with another variant (one trigger type of \"add a trigger\"), "
                      f"{b.get('captured', 0):,} were captured in live traffic, {b.get('documented', 0):,} rest on the public spec and {b.get('inferred', 0):,} on code reading alone. "
                      f"The mapping was made by one set of agents and pruned by a second, skeptical one (`discovery/coverage/`). "
                      f"Of the {c['p0_actions']:,} core (P0) actions, {c['p0_covered']:,} are covered and {c['p0_executed']:,} executed.", ""]
        text = readme.read_text()
        readme.write_text(re.sub(r"<!-- NUMBERS:START -->.*<!-- NUMBERS:END -->", lambda m: "<!-- NUMBERS:START -->\n" + "\n".join(block) + "<!-- NUMBERS:END -->", text, flags=re.S))
    print(json.dumps({k: stats[k] for k in ("actions", "by_surface", "by_status", "verification")}, default=dict))
    if "coverage" in stats:
        print(json.dumps(stats["coverage"]))
    for aid, p in lint.items():
        print(f"LINT {aid} ({actions[aid]['_file']}): {'; '.join(p)}")


if __name__ == "__main__":
    main()
