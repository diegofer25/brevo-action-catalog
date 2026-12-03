#!/usr/bin/env python3
"""Rebuild the generated appendices (A to F) of recon/app-surface/hosts.md from recon/app-surface/raw/.

Run:   python3 -I tools/recon/hosts_table.py           rewrites everything below the marker line in hosts.md
       python3 -I tools/recon/hosts_table.py --json    same, and prints the appendix A/B/C host list as JSON
Check: python3 -I tools/recon/hosts_table.py --selftest
Text only: the downloaded bundles are read with regexes and json.loads, never executed.
ponytail: regex scan, no JS parser. The "kind" column of appendix B is a guess from names and is labelled
INFERRED in the output; upgrade path is a real JS tokenizer if a config object ever stops being flat.
"""
import collections
import glob
import json
import os
import re
import sys

# -I drops the script directory from sys.path; this directory holds only our own tools, never downloads.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_strings import JSON_BLOB, RAW, ROOT, prod_config  # noqa: E402

HOSTS_MD = os.path.join(ROOT, "recon", "app-surface", "hosts.md")
MARKER = "<!-- GENERATED BELOW by tools/recon/hosts_table.py : do not edit by hand -->"
URL_HOST = re.compile(r'(?:https?|wss?)://([A-Za-z0-9.\-]+\.[a-z]{2,})')
OWNED = ("brevo.com", "51b.tech", "sibautomation.com", "mailinblue.com")  # production domains used by Brevo
OTHER_ENV = [  # (label, test) for hosts that belong to another environment or the old brand
    ("staging `*.51b.dev`", lambda h: h.endswith(".51b.dev")),
    ("staging `*.brevo.dev`", lambda h: h.endswith(".brevo.dev")),
    ("staging `*-st-gke` / `*-st-rke` names", lambda h: "-st-gke" in h or "-st-rke" in h),
    ("old brand `*.sendinblue.com`", lambda h: h.endswith(".sendinblue.com")),
    ("PushOwl `*.pushowl.io` / `*.pushowl.com`", lambda h: "pushowl" in h),
    ("local development", lambda h: h.startswith("local") or h.endswith((".localhost", ".local"))),
]
NOTES_C = {  # hand-written INFERRED notes for the few hosts that appendix C finds
    "step-up-auth.brevo.com": "Step-up verification API used before sensitive actions (strings `verify`, "
                              "`request/<method>`, `request/<method>/verify` in the same file)",
    "metrics.brevo.com": "First-party tag-manager loader (`/dt.js?id=...`), i.e. analytics, not product data",
    "fe-conversations-dashboard.brevo.com": "Static bundle host of the Conversations dashboard",
    "conversations-widget.brevo.com": "Visitor-side chat widget",
    "conversations-email-sync-api.51b.tech": "Email-sync backend of Conversations",
    "img.mailinblue.com": "Image / file hosting domain (CSP of conversations-app, section 2)",
    "external-feeds-api.51b.tech": "Value of `EXTERNAL_FEEDS_API_URL` in the old-brand config copy; the current "
                                   "production value is external-feeds-api.brevo.com",
}


def raw(name):
    with open(os.path.join(RAW, name), encoding="utf-8", errors="replace") as fh:
        return fh.read()


def names(pattern):
    return sorted(os.path.basename(p) for p in glob.glob(os.path.join(RAW, pattern)))


def host_of(url):
    m = re.match(r'(?:https?|wss?)://([^/?#]+)', url)
    return m.group(1).lower() if m else ""


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return out + ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]


def route_table(text):
    """The shell's micro-frontend table: the JSON.parse('[...]') list whose items carry url + path."""
    for m in JSON_BLOB.finditer(text):
        try:
            data = json.loads(m.group(1).replace("\\'", "'").replace("\\\\", "\\"))
        except ValueError:
            continue
        if isinstance(data, list) and data and all(isinstance(e, dict) and "url" in e and "path" in e for e in data):
            return data
    return []


def chunk_map(text):
    """(names, hashes) of a webpack runtime's chunk-filename function: `.u=e=>(names[e]||e)+"."+hashes[e]+".js"`."""
    i = text.find(".u=")
    if i < 0:
        return {}, {}
    seg = text[i:]
    seg = seg[:seg.find('.js"') if '.js"' in seg else 0]
    found_names, hashes = {}, {}
    for obj in re.findall(r'\{([^{}]*)\}', seg):
        pairs = re.findall(r'(\d+):"([^"]*)"', obj)
        if pairs and all(re.fullmatch(r'[0-9a-f]{16,}', v) for _, v in pairs):
            hashes.update(pairs)
        else:
            found_names.update(pairs)
    return found_names, hashes


def hops(name):
    """[(url, status, {header: [values]})] parsed from one <name>.hops.txt written by get.sh."""
    out = []
    for line in raw(name).splitlines():
        m = re.match(r'### HOP \d+ GET (\S+) -> (\S+)', line)
        if m:
            out.append((m.group(1), m.group(2), collections.defaultdict(list)))
        elif out and ":" in line and not line.startswith(("###", "HTTP/")):
            k, v = line.split(":", 1)
            out[-1][2][k.strip().lower()].append(v.strip())
    return out


def kind_b(host, keys, fetched, mfe_hosts):
    """INFERRED kind of a production-config host, from its name and its config key names only."""
    if host in fetched:
        return "fetched, see section 1"
    if not host.endswith(OWNED):
        return "third party"
    if host in mfe_hosts or host.startswith("fe-") or "common-apps" in host or "ui-library" in host:
        return "front-end assets"
    if host.split(".")[0] in ("www", "help", "developers", "status"):
        return "public site"
    if re.search(r'(^|[-.])(apis?|backend|bff|engine|http|service|be)([-.]|$)', host) or \
            any("API" in k or "BACKEND" in k for k in keys):
        return "backend API"
    return "unclear"


def other_env(host):
    for label, test in OTHER_ENV:
        if test(host):
            return label
    return ""


def collect():
    """Everything the appendices need, read once."""
    manifest = [l.split("\t") for l in raw("_manifest.tsv").splitlines()[1:] if l.strip()]
    src = {r[0]: r[1] for r in manifest}  # bundle file -> source URL
    texts = {f: raw(f) for f in names("*.js")}
    shell = next((f for f in texts if route_table(texts[f])), "")
    routes = route_table(texts.get(shell, ""))
    cfgs = {f: c for f, c in ((f, prod_config(t)) for f, t in texts.items()) if c}
    hop_data = {f[:-len(".hops.txt")]: hops(f) for f in names("*.hops.txt")}
    fetched = {host_of(u) for hs in hop_data.values() for u, _, _ in hs} | {host_of(u) for u in src.values()}
    seen = collections.defaultdict(set)  # host -> raw files that contain it as a URL literal
    for f in names("*.js") + names("*.body") + names("*.hops.txt"):
        for h in URL_HOST.findall(texts.get(f) or raw(f)):
            seen[h.lower().strip(".")].add(f)
    return {"manifest": manifest, "src": src, "texts": texts, "shell": shell, "routes": routes, "cfgs": cfgs,
            "hops": hop_data, "fetched": fetched, "seen": seen}


def appendix_a(d):
    by = collections.OrderedDict()
    for e in d["routes"]:
        g = by.setdefault(host_of(e["url"]), {"path": [], "scope": [], "module": [], "file": []})
        for k, v in (("path", e["path"]), ("scope", e.get("scope")), ("module", e.get("module")),
                     ("file", e["url"].rsplit("/", 1)[-1])):
            if v and v not in g[k]:
                g[k].append(v)
    rows = [("`%s`" % h, ", ".join("`%s`" % p for p in g["path"]), ", ".join(g["scope"]), ", ".join(g["module"]),
             ", ".join(g["file"]), "yes" if h in d["fetched"] else "no") for h, g in sorted(by.items())]
    return by, rows


def appendix_b(d, mfe_hosts):
    by = collections.defaultdict(lambda: collections.defaultdict(set))  # host -> "KEY=path" -> bundles
    plain = []
    for f, cfg in sorted(d["cfgs"].items()):
        for k, v in cfg.items():
            h = host_of(v)
            if h:
                by[h][k + ("=" + v.split(h, 1)[1] if v.split(h, 1)[1] else "")].add(f)
            elif (k, v) not in plain:
                plain.append((k, v))
    rows = []
    for h in sorted(by):
        keys = sorted(by[h])
        files = sorted({f for k in keys for f in by[h][k]})
        shown = ["`%s`" % k + ("" if len(by[h][k]) == len(files) else " (only %s)" % ", ".join(label(f) for f in sorted(by[h][k])))
                 for k in keys]
        rows.append(("`%s`" % h, ", ".join(shown), kind_b(h, keys, d["fetched"], mfe_hosts),
                     ", ".join(label(f) for f in files)))
    return by, rows, plain


def label(f):
    """Short bundle label: fe-common-apps__571.e79379....js -> fe-common-apps 571."""
    m = re.match(r'([a-z\-]+)__(?:spa-mfe\.)?([A-Za-z0-9()_\-]+?)[.\-][0-9a-f]{12,}\.js$', f)
    return "%s %s" % (m.group(1), m.group(2)) if m else f


def appendix_c(d, a_hosts, b_hosts):
    rows, env = [], collections.defaultdict(list)
    for h in sorted(d["seen"]):
        if other_env(h):
            env[other_env(h)].append(h)
        elif h.endswith(OWNED) and h not in a_hosts and h not in b_hosts and h not in d["fetched"]:
            rows.append(("`%s`" % h, ", ".join("`%s`" % f for f in sorted(d["seen"][h])[:6]) +
                         (" (+%d more)" % (len(d["seen"][h]) - 6) if len(d["seen"][h]) > 6 else ""),
                         NOTES_C.get(h, "")))
    return rows, env


def appendix_e(d, a_hosts):
    got_urls = set(d["src"].values())
    rows = [(r[0], r[1], r[3]) for r in d["manifest"]]
    chunk_rows = []
    for f, text in sorted(d["texts"].items()):
        cnames, hashes = chunk_map(text)
        if not hashes:
            continue
        have = {cid for cid, hsh in hashes.items() if any(hsh in u for u in got_urls)}
        skipped_named = sorted(n for cid, n in cnames.items() if cid in hashes and cid not in have)
        shown = ", ".join("`%s`" % n for n in skipped_named[:45]) + (" (+%d more)" % (len(skipped_named) - 45)
                                                                      if len(skipped_named) > 45 else "")
        unnamed = sorted((c for c in hashes if c not in have and c not in cnames), key=int)
        if unnamed and len(unnamed) <= 8:
            shown += ("; " if shown else "") + "ids " + ", ".join("%s (`.%s.js`)" % (c, hashes[c]) for c in unnamed)
        chunk_rows.append((host_of(d["src"][f]), "`%s`" % f, len(hashes), len(have), len(hashes) - len(have), shown))
    page_rows = []
    for b in names("*.body"):
        page = (d["hops"].get(b[:-len(".body")]) or [("", "", {})])[-1][0]
        base = re.match(r'https?://[^/]+', page)
        seen_here = []
        for s in re.findall(r'<script[^>]+src="([^"]+)"', raw(b)):
            u = s if s.startswith("http") else (base.group(0) + ("" if s.startswith("/") else "/") + s if base else s)
            if u not in got_urls and u not in seen_here and "cloudflareinsights" not in u:
                seen_here.append(u)
        if seen_here:
            page_rows.append((page, len(seen_here), ", ".join("`%s`" % u for u in seen_here[:10]) + (
                " (+%d more, see `raw/%s`)" % (len(seen_here) - 10, b) if len(seen_here) > 10 else "")))
    dedup, kept = set(), []
    for r in page_rows:  # several raw names hold the same shell HTML: list each script set once
        if r[2] not in dedup:
            dedup.add(r[2])
            kept.append(r)
    not_fetched_remotes = sorted(h for h in a_hosts if h not in {host_of(u) for u in got_urls})
    return rows, chunk_rows, kept, not_fetched_remotes


def appendix_f(d):
    rows = []
    for name, hs in sorted(d["hops"].items()):
        for i, (url, status, hdr) in enumerate(hs, 1):
            cookies = sorted({re.match(r'[^=;]+', c).group(0).strip() for c in hdr.get("set-cookie", [])})
            csp = hdr.get("content-security-policy", [])
            rows.append(("`%s`" % name, i, url, status, ", ".join(hdr.get("server", [])) or "-",
                         "yes" if hdr.get("cf-ray") else "no",
                         ("header, %d chars" % len(csp[0])) if csp else "none",
                         ", ".join(hdr.get("x-frame-options", [])) or "none",
                         ", ".join("`%s`" % c for c in cookies) or "none", ", ".join(hdr.get("location", [])) or "-"))
    return rows


def build(d):
    a_by, a_rows = appendix_a(d)
    b_by, b_rows, plain = appendix_b(d, set(a_by))
    c_rows, env = appendix_c(d, set(a_by), set(b_by))
    e_rows, chunk_rows, page_rows, not_fetched = appendix_e(d, set(a_by))
    f_rows = appendix_f(d)
    shell_url = d["src"].get(d["shell"], "?")
    cfg_urls = ", ".join("%s (%d keys)" % (d["src"][f], len(c)) for f, c in sorted(d["cfgs"].items()))
    diff = []
    for k in sorted({k for c in d["cfgs"].values() for k in c}):
        vals = {c[k] for c in d["cfgs"].values() if k in c}
        if len(vals) > 1:
            diff.append("`%s` = %s" % (k, " vs ".join("`%s`" % v for v in sorted(vals))))
    L = [MARKER, ""]
    L += ["## Appendix A. Micro-frontend route table (%d hosts, %d table entries)" % (len(a_by), len(d["routes"])), "",
          "OBSERVED: strings of the `JSON.parse('[...]')` table in %s . Each entry maps an app.brevo.com route" % shell_url,
          "prefix to a webpack Module Federation remote (`url`, `scope`, `module`). INFERRED: every one of these hosts is a",
          "static bundle host like the ones fetched in section 1. \"fetched\" = at least one URL on that host was requested.",
          "Deeper routes named in the same table (hiddenRoutes, settingsRoutes, ...) are rows of kind `route` in",
          "endpoint-strings.tsv.", ""]
    L += table(("host", "app route prefix(es)", "federation scope", "exposed module", "remote entry file", "fetched"), a_rows)
    L += ["", "## Appendix B. Hosts in the production config (%d hosts)" % len(b_by), "",
          "OBSERVED: `production:{KEY:\"https://...\"}` objects in " + cfg_urls + ".",
          "Cell format `KEY=/path` means the config value is `https://<host>/path`. INFERRED: the kind column (rule in",
          "`kind_b` of tools/recon/hosts_table.py, from host and key names only). Hosts of kind \"backend API\", \"unclear\" and",
          "\"third party\" were NOT requested. Other keys: " + ", ".join("`%s` = `%s`" % p for p in plain) + ".",
          ("Keys whose value differs between the copies: " + "; ".join(diff) + ".") if diff else "", ""]
    L += table(("host", "config keys", "kind (INFERRED)", "seen in bundle"), b_rows)
    L += ["", "## Appendix C. Other Brevo-owned production hosts seen only as string literals (%d hosts)" % len(c_rows), "",
          "OBSERVED: the host is a URL literal in the listed raw file(s) and is not in appendix A, appendix B or among the",
          "fetched hosts. NOT requested. Notes are INFERRED. Wildcard CSP entries are in section 2.", ""]
    L += table(("host", "seen in raw file", "note (INFERRED)"), c_rows)
    L += ["", "## Appendix D. Other environments shipped in the same bundles", "",
          "OBSERVED: the same config objects carry the environments " +
          ", ".join("`%s`" % e for e in sorted({m for t in d["texts"].values()
                                                for m in re.findall(r'\b(local|staging|production|pushowlStaging|pushowlProduction):\{(?=[A-Z_]+:")', t)})) +
          ". None of these hosts was requested (one exception: the old-brand aliases app.sendinblue.com and",
          "my.sendinblue.com in section 1). Full list: rows of endpoint-strings.tsv.", ""]
    L += table(("family", "hosts", "examples"),
               [(k, len(v), ", ".join("`%s`" % h for h in v[:8])) for k, v in sorted(env.items())])
    L += ["", "## Appendix E. Bundles downloaded (%d files, %d bytes) and what was skipped" % (
        len(e_rows), sum(int(r[2]) for r in e_rows)), "",
        "Cap of the task: 40 files or 60 MB. The file cap was reached. All files are in `recon/app-surface/raw/`.", ""]
    L += table(("file", "source URL", "bytes"), [("`%s`" % r[0], r[1], r[2]) for r in e_rows])
    L += ["", "Skipped, part 1: chunk files named in a downloaded webpack runtime (OBSERVED chunk maps). \"named chunks",
          "skipped\" are the human-readable chunk names from the same map.", ""]
    L += table(("host", "runtime file", "chunks in map", "downloaded", "skipped", "skipped chunk names / ids"), chunk_rows)
    L += ["", "Skipped, part 2: script files referenced by a fetched HTML page and not downloaded.", ""]
    L += table(("page", "scripts", "script URLs"), page_rows)
    L += ["", "Skipped, part 3: %d micro-frontend hosts of appendix A from which no file was downloaded: " % len(not_fetched) +
          ", ".join("`%s`" % h for h in not_fetched) + ".",
          "Also skipped: every CSS file, `https://assets.brevo.com/js/fingerprint-source.js`, `https://testbox.brevo.com/sdk.js`,",
          "`https://metrics.brevo.com/dt.js` and Google's reCAPTCHA script (third-party or non-app code)."]
    L += ["", "## Appendix F. Status and headers of every request recorded in `raw/*.hops.txt` (%d hops)" % len(f_rows), "",
          "OBSERVED. Cookie VALUES were never stored. \"CSP\" is the `content-security-policy` response header.", ""]
    L += table(("raw name", "hop", "GET", "status", "server", "cf-ray", "CSP", "x-frame-options", "set-cookie names",
                "location"), f_rows)
    summary = [{"host": h, "role": "micro-frontend bundle host for app route " + ", ".join(g["path"]) + " (INFERRED)",
                "evidence": "A"} for h, g in sorted(a_by.items()) if h not in d["fetched"]]
    summary += [{"host": h, "role": "%s (INFERRED), config key %s" % (
        kind_b(h, sorted(b_by[h]), d["fetched"], set(a_by)), ", ".join(sorted(b_by[h]))), "evidence": "B"}
        for h in sorted(b_by) if h not in a_by and h not in d["fetched"]]
    summary += [{"host": r[0].strip("`"), "role": (NOTES_C.get(r[0].strip("`")) or "seen as URL literal").replace("`", "")
                 + " (INFERRED)", "evidence": "C"} for r in c_rows]
    return "\n".join(l for l in L if l is not None) + "\n", summary


def selftest():
    assert host_of("wss://A.brevo.com/websocket") == "a.brevo.com" and host_of("/x") == ""
    js = "e.exports=JSON.parse('[{\"url\":\"https://crm.brevo.com/remoteEntryContainer.js\",\"path\":\"/crm\"}]')"
    assert route_table(js)[0]["path"] == "/crm" and route_table("JSON.parse('{\"a\":1}')") == []
    cn, ch = chunk_map('r.u=e=>(({7:"Page"}[e]||e)+"."+{7:"0123456789abcdef0123",9:"fedcba98765432100123"}[e]+".js")')
    assert cn == {"7": "Page"} and set(ch) == {"7", "9"}, (cn, ch)
    assert kind_b("contacts-api.brevo.com", ["X"], set(), set()) == "backend API"
    assert kind_b("header.brevo.com", ["API_URL"], set(), set()) == "backend API"
    assert kind_b("fe-editor-common.brevo.com", ["X"], set(), set()) == "front-end assets"
    assert kind_b("api.pushowl.com", ["X"], set(), set()) == "third party"
    assert kind_b("bo.brevo.com", ["BO_DOMAIN"], set(), set()) == "unclear"
    assert other_env("header.51b.dev") and other_env("app-st-gke.brevo.com") and not other_env("app.brevo.com")
    assert label("fe-common-apps__571.e79379fbe72793a318a0.js") == "fe-common-apps 571"
    assert label("mfe__spa-mfe.650.88e898e8acd1b26d74ce.js") == "mfe 650"
    assert cell("a|b") == "a\\|b"
    print("selftest ok")


def main():
    with open(HOSTS_MD, encoding="utf-8") as fh:
        head = fh.read()
    assert MARKER in head, "marker line missing in hosts.md"
    generated, summary = build(collect())
    with open(HOSTS_MD, "w", encoding="utf-8") as fh:
        fh.write(head[:head.index(MARKER)] + generated)
    if "--json" in sys.argv:
        print(json.dumps(summary, indent=0))
    else:
        print("hosts.md: %d generated lines, %d hosts in appendices A to C" % (generated.count("\n"), len(summary)))


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
