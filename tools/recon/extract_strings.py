#!/usr/bin/env python3
"""Pull URL / route-like string literals out of the downloaded bundles. Text only: nothing is executed.

Run:   python3 -I tools/recon/extract_strings.py
Check: python3 -I tools/recon/extract_strings.py --selftest
Out:   recon/app-surface/endpoint-strings.tsv   (string <TAB> bundle_file <TAB> kind: api|route|asset|other)

kind is a GUESS from the string's shape (plus three call-site rules), not a verified fact.
Rows of kind "other" also carry (d): feature-flag / plan-gating / nav-permission identifiers.
Most rows are literals copied from the bundle. Three kinds of "api" rows are JOINED by this script (base URL +
path, an INFERRED join): "".concat(base, path), axios paths under the bundle's single baseURL, and
wrapper(<config value>, "<path>") calls resolved through the production config. A `${...}` left inside a row is
a JS template variable this scan cannot resolve.
ponytail: regex literal scan, no JS parser, so strings built by concatenation ("a"+b+"/c") come out in
pieces or not at all. Upgrade path: a real tokenizer (esprima/acorn) if those gaps start to matter.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, "recon", "app-surface", "raw")
OUT = os.path.join(ROOT, "recon", "app-surface", "endpoint-strings.tsv")

_Q = [r'"(?:[^"\\\n]|\\.)*"', r"'(?:[^'\\\n]|\\.)*'", r'`(?:[^`\\]|\\.)*`']
# One combined pass plus one pass per quote type: a lone quote inside a regex literal desyncs any single
# pass (it swallowed 86 KB of one bundle); the union recovers those strings and path_like() drops the junk.
LITERALS = [re.compile("|".join(_Q))] + [re.compile(q) for q in _Q]
URL = re.compile(r'(?:https?|wss?)://[^\s"\'`<>\\),;]+')
JSON_BLOB = re.compile(r"JSON\.parse\('((?:[^'\\]|\\.)*)'\)")
ASSET_EXT = re.compile(r'\.(?:m?js|css|svg|png|jpe?g|gif|ico|webp|woff2?|ttf|eot|map|json|txt|pdf|mp4)(?:[?#].*)?$', re.I)
API_HINT = re.compile(r'(?:^|[/.\-_}])(?:apis?|backend|bff|feApi|graphql|rest|websocket|v[1-9])(?:$|[/.\-_?$])', re.I)
API_HOST = re.compile(r'(?:^|[.\-])(?:apis?|backend|bff|http|engine|service|auth)(?:[.\-]|$)', re.I)
# third-party doc/licence links that say nothing about Brevo
NOISE = re.compile(r'//(?:www\.)?(?:w3\.org|github\.com|fb\.me|reactjs\.org|react\.dev|formatjs\.io|nextjs\.org|'
                   r'developer\.mozilla\.org|momentjs\.com|lodash\.com|npms\.io|feross\.org|jquery\.(?:com|org)|'
                   r'openjsf\.org|underscorejs\.org|mths\.be|git\.io|bit\.ly)')
ABS_PATH = re.compile(r'/[A-Za-z0-9_\-./:?=&{}$%+#~@,*()\[\]|!]*')
REL_PATH = re.compile(r'[A-Za-z][A-Za-z0-9_\-]*(?:/[A-Za-z0-9_\-.:{}$?=&%+~@,!]+)+/?')
MIME = ("application/", "text/", "image/", "audio/", "video/", "font/", "multipart/", "model/", "message/")
# (d) identifiers that gate features by plan / role / flag; only the ones actually present are emitted
GATE = re.compile(r'\b(featureToggles|isLocked|shouldUpgradeStrictly|upgradeType|lockType|appLock|formsLock|'
                  r'unAuthorizedInvitedUser|talk_to_sales|isMFEsupported|planStatus|planName|pricingVersion|'
                  r'pricingSubVersion|isEligibleForNewPricing|oldPricingEnabled|newPricingEnabled|isChargebeeUser|'
                  r'pauseReason|plan_[a-z]+(?:_[a-z]+)*|brevo_[a-z0-9]+(?:_[a-z0-9]+)*|rbac-[a-z\-]+)\b')
FLAG_NEAR = re.compile(r'\(\[((?:"[a-z0-9][a-z0-9\-_]*",?)+)\]\)')
CONCAT = re.compile(r'""\.concat\("(https?://[^"]+)","(/[^"]*)"\)')
AXIOS = re.compile(r'\.(?:get|post|put|patch|delete)\(\s*(["\'`])(/?[A-Za-z][^"\'`\s]{2,150})\1')
BASE_URL = re.compile(r'baseURL:"(https?://[^"]+)"')
# fetch-wrapper call sites: wrapper(<base>, "<path>") where <base> is a config value. The shell's wrapper does
# fetch(`${base}/${path}`, {credentials:"include"}), so base + "/" + path is the URL the browser would request.
PROD_CFG = re.compile(r'\bproduction:\{([^{}]*)\}')
CFG_PAIR = re.compile(r'([A-Z][A-Z0-9_]*):"([^"]*)"')
WRAP_CALL = re.compile(r'\((?:\(0,[\w$]+\.[\w$]+\)\([\w$]+\)\.([A-Z][A-Z0-9_]+)|([A-Za-z_$][\w$]{0,2})),\s*'
                       r'(?:[\w$]{1,3}\?)?(["`])([A-Za-z$][^"`\s]{1,150})\3')  # optional `cond?` before the first literal


def prod_config(text):
    """KEY -> URL from the `production:{KEY:"https://...brevo.com",...}` config objects of one bundle."""
    cfg = {}
    for m in PROD_CFG.finditer(text):
        pairs = dict(CFG_PAIR.findall(m.group(1)))
        if len(pairs) >= 8 and "sendinblue.com" not in pairs.get("API_URL", ""):  # skip the old-brand copy
            cfg.update(pairs)
    return cfg


def wrapper_calls(text, cfg):
    """Yield (joined_url, path) for wrapper(<base>, "<path>") calls whose <base> resolves to a known URL."""
    for m in WRAP_CALL.finditer(text):
        key, var, path = m.group(1), m.group(2), m.group(4)
        base = cfg.get(key or "")
        if var:  # nearest earlier `{KEY:var}` destructuring, else the file's only `var="https://..."` constant
            keys = re.findall(r'\b([A-Z][A-Z0-9_]{3,}):' + re.escape(var) + r'\b', text[max(0, m.start() - 400):m.start()])
            consts = set(re.findall(r'[,;{ ]' + re.escape(var) + r'="(https://[^"]+)"', text))
            base = cfg.get(keys[-1]) if keys else (consts.pop() if len(consts) == 1 else None)
        flat = re.sub(r'\$\{[^}]*\}', "X", path)
        if base and base.startswith("http") and re.fullmatch(r'[\w\-./]+(?:\?[\w\-.=&%]*)?', flat):
            yield base.rstrip("/") + "/" + path, path


def kind_of(s):
    """Guess api|route|asset|other for a URL or path-like string."""
    m = re.match(r'(?:https?|wss?)://([^/?#]*)(.*)', s)
    if m:
        host, rest = m.group(1), m.group(2)
        if ASSET_EXT.search(rest.split("?")[0]):
            return "asset"
        if s.startswith("ws") or API_HINT.search(rest) or API_HOST.search(host):
            return "api"
        if rest.strip("/") and re.match(r'(?:app|my|account-app|login|onboarding|app-smtp|app-sms)[.\-]', host):
            return "route"
        return "other"
    if ASSET_EXT.search(s.split("?")[0]) or s.startswith(("/_next", "static/")):
        return "asset"
    if s.startswith(("articles/", "/hc/")):
        return "other"  # help-center article paths
    if API_HINT.search(s):
        return "api"
    if s.startswith("/") or s.startswith("${"):
        return "route"
    return "api"  # bare relative path ("banner-info/closed-date"): most likely an argument to a fetch wrapper


def path_like(s, lenient=False):
    """True when s looks like a URL path. lenient: strings from a JSON route table (regex-ish routes allowed)."""
    if not (2 <= len(s) <= 200) or re.search(r'\s|[<>]', s) or s.startswith("//"):
        return False
    if not re.search(r'[A-Za-z]{2}', s):
        return False
    if s.startswith("/"):
        return lenient or bool(ABS_PATH.fullmatch(s)) and not s.startswith(("/*", "/>"))
    if "${" in s and "/" in s:  # template literal that builds a URL
        flat = re.sub(r'\$\{[^}]*\}', "X", s)
        return "/" in flat and not flat.startswith(("./", "../")) and not re.search(r'[;()\[\]"\'{}=,]', flat.split("?")[0])
    if s.startswith(MIME) or s.startswith(("./", "../", "@", "next/")) or re.search(r'MM|DD|YYYY|HH', s):
        return False
    if re.fullmatch(r'[A-Z][a-z]+/[A-Za-z_]+', s):  # time zones (Europe/Paris)
        return False
    return len(s) >= 6 and bool(REL_PATH.fullmatch(s)) and bool(re.search(r'[A-Za-z]{3}', s))


def strings_in(text):
    """Yield (string, lenient) candidates from one bundle."""
    for rx in LITERALS:
        for m in rx.finditer(text):
            if len(m.group(0)) <= 202:
                yield m.group(0)[1:-1], False
    for m in JSON_BLOB.finditer(text):  # (c) route tables shipped as JSON.parse('...')
        try:
            data = json.loads(m.group(1).replace("\\'", "'").replace("\\\\", "\\"))
        except ValueError:
            continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                stack.extend(x.keys())
                stack.extend(x.values())
            elif isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, str):
                yield x, True


def rows_for(text, cfg=None):
    """Set of (string, kind) for one bundle. cfg: production config (KEY -> URL) used to join wrapper calls."""
    out = set()
    for u in URL.findall(text):  # URLs are self-delimiting, so scan the whole text, not only the literals
        if u.count("${") > u.count("}"):
            u = u[:u.rindex("${")]
        u = u.rstrip(".'")
        host = re.sub(r'^\w+://', "", u).split("/")[0]
        if len(u) > 10 and not NOISE.search(u) and ("." in host or "localhost" in host or "${" in host):
            out.add((u, kind_of(u)))
    # call sites that show a path is sent to a backend: emitted joined (INFERRED join) and as the bare literal
    for m in CONCAT.finditer(text):  # "".concat("<base url>","<path>")
        out.add((m.group(1) + m.group(2), "api"))
        if len(m.group(2)) > 1:
            out.add((m.group(2), "api"))
    bases = set(BASE_URL.findall(text))
    for m in AXIOS.finditer(text):  # x.get(`/path`), joined when the bundle has exactly one axios baseURL
        if "/" in m.group(2):
            out.add((m.group(2), "api"))
            if len(bases) == 1:
                out.add((list(bases)[0].rstrip("/") + "/" + m.group(2).lstrip("/"), "api"))
    for joined, path in wrapper_calls(text, cfg or {}):
        out.update({(joined, "api"), (path, "api")})
    for s, lenient in strings_in(text):
        if "://" not in s and path_like(s, lenient) and (s, "api") not in out:
            out.add((s, kind_of(s)))
    for m in re.finditer(r'\bpath:\s*`([^`\n]{2,120})`', text):  # react-router paths built from a basepath variable
        out.add((m.group(1), "route"))
    for m in GATE.finditer(text):
        out.add((m.group(1), "other"))
    for m in re.finditer(r'featureToggles', text):  # flag names requested next to the toggles store
        for grp in FLAG_NEAR.findall(text[max(0, m.start() - 400):m.start() + 400]):
            for flag in re.findall(r'"([^"]+)"', grp):
                out.add((flag, "other"))
    return out


def selftest():
    assert kind_of("https://contacts-api.brevo.com/contact/backend") == "api"
    assert kind_of("https://contacts.brevo.com/remoteEntryContainer.js") == "asset"
    assert kind_of("https://app.brevo.com/crm") == "route"
    assert kind_of("/settings/keys/smtp") == "route"
    assert kind_of("${s.rx}/v4/${n}/listing") == "api"
    assert kind_of("banner-info/closed-date") == "api"
    assert path_like("/contact/forms") and path_like("request/${e}/verify") and path_like("sidebar/api")
    assert not path_like("application/json") and not path_like("MM/DD/YYYY") and not path_like("./en.js")
    assert not path_like("/[^/]+/rule") and path_like("/[^/]+/rule", lenient=True)
    assert not path_like("Europe/Paris") and not path_like("Y/u/U/r")
    assert not path_like('${Math.floor(e/60)}:${String(e%60)}')
    js = ("a.fetch(\"https://x-api.brevo.com/v1/things\",{credentials:\"include\"});"
          "e.exports=JSON.parse('[{\"path\":\"/contact\",\"url\":\"https://contacts.brevo.com/remoteEntryContainer.js\"}]');"
          "K.dispatch((0,d.Ds)([\"deliv-center-fe\"])).then(()=>K.getState().P.featureToggles)")
    got = rows_for(js)
    for want in [("https://x-api.brevo.com/v1/things", "api"), ("/contact", "route"),
                 ("https://contacts.brevo.com/remoteEntryContainer.js", "asset"), ("deliv-center-fe", "other")]:
        assert want in got, (want, got)
    # a lone quote inside a regex literal must not hide the strings after it
    assert ("banner-info/closed-date", "api") in rows_for("var r=/[']/,u=Sa(a,\"banner-info/closed-date\",{method:\"POST\"})")
    got = rows_for("fetch(\"\".concat(\"https://account-app.brevo.com/account/api\",\"/login\"));t.j.get(`/login/new-device/${s}/${e}`)")
    assert ("https://account-app.brevo.com/account/api/login", "api") in got, got
    assert ("/login/new-device/${s}/${e}", "api") in got, got
    assert ("/login", "api") in got and ("/login", "route") not in got, got
    # wrapper(<base>, "<path>") joined through the production config, a unique URL constant, or an axios baseURL
    cfg = prod_config('x={production:{API_URL:"https://header.brevo.com",A_URL:"https://a.brevo.com/api",B:"1",C:"2",'
                      'D:"3",E:"4",F:"5",G:"6"}}')
    assert cfg["A_URL"] == "https://a.brevo.com/api", cfg
    got = rows_for('const l=(t,e)=>{let{A_URL:a}=(0,r.E)(t);return s(a,"header/info",{env:t})};'
                   'T="https://step.brevo.com";(0,r.uE)(T,`request/${e}/verify`,{method:"POST"});'
                   '(0,o.uE)((0,r.E)(e).A_URL,"metaInfo");q.replace(z,"not/joined")', cfg)
    for want in ["https://a.brevo.com/api/header/info", "https://step.brevo.com/request/${e}/verify",
                 "https://a.brevo.com/api/metaInfo", "metaInfo"]:
        assert (want, "api") in got, (want, got)
    assert not [s for s, _ in got if s.endswith("/not/joined")], got
    got = rows_for('c=t.A.create({baseURL:"https://acc.brevo.com/api/2fa"});t.j.get(`/login/new-device/${s}/${e}`)')
    assert ("https://acc.brevo.com/api/2fa/login/new-device/${s}/${e}", "api") in got, got
    print("selftest ok")


def main():
    files = sorted(glob.glob(os.path.join(RAW, "*.js")))
    texts = {}
    for f in files:
        with open(f, encoding="utf-8", errors="replace") as fh:
            texts[f] = fh.read()
    cfg = {}
    for c in sorted((prod_config(texts[f]) for f in files), key=len):  # union; the largest (newest) copy wins
        cfg.update(c)
    rows = []
    for f in files:
        rows += [(s, os.path.basename(f), k) for s, k in rows_for(texts[f], cfg)]
    rows.sort(key=lambda r: (r[2], r[0], r[1]))
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("string\tbundle_file\tkind\n")
        for s, f, k in rows:
            fh.write("%s\t%s\t%s\n" % (s.replace("\t", " ").replace("\n", " "), f, k))
    by = {}
    for _, _, k in rows:
        by[k] = by.get(k, 0) + 1
    print("%d bundles, %d rows, %d distinct strings, by kind: %s" % (len(files), len(rows), len({r[0] for r in rows}), by))


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
