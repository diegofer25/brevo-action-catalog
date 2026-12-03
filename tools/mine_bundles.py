"""Mine the web app's JavaScript bundles for API endpoints nobody clicked yet.

    python3 -I tools/mine_bundles.py            # download new bundles, then extract
    python3 -I tools/mine_bundles.py --extract  # extract only
    python3 -I tools/mine_bundles.py --remotes  # first add the chunks of screens nobody opened, then the above

Bundle URLs come from what the recorder saw the app load (discovery/bundle-urls.txt). --remotes adds
the code of screens no one visited (plan-gated ones included): every micro-frontend named in the app
shell's route table (discovery/mfe-hosts.txt) publishes a webpack remote entry that lists each chunk
it can load. Bundles are public static assets; they are downloaded once (gitignored), slowly, and
never executed. Output:
discovery/bundle-endpoints.tsv : path template, hosts named nearby, method guess, bundles, and a short
code snippet per endpoint so an agent can read what the call sends.
"""
import hashlib
import re
import sys
import time
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URLS = ROOT / "discovery/bundle-urls.txt"
MFE = ROOT / "discovery/mfe-hosts.txt"
RAW = ROOT / "discovery/bundles/raw"
OUT = ROOT / "discovery/bundle-endpoints.tsv"
UA = "Mozilla/5.0 (compatible; api-research)"

HOST = re.compile(r"https://([a-z0-9-]+(?:\.[a-z0-9-]+)*\.brevo\.com)")
# quoted or template-literal path segments that look like API routes
PATH = re.compile(r"""["'`]((?:https://[a-z0-9.-]+\.brevo\.com)?/(?:[a-zA-Z0-9_.-]+|\$\{[^}`]{1,40}\})(?:/(?:[a-zA-Z0-9_.:-]+|\$\{[^}`]{1,40}\}))+/?)(?:\?[^"'`]{0,80})?["'`]""")
APIISH = re.compile(r"(^|/)(api|v\d+|backend|crm|feApi|graphql|public|internal|marketing|sidebar|account|contacts?|lists?|campaigns?|automation|templates?|webhooks?|senders?|domains?)(/|$)", re.I)
STATIC = re.compile(r"\.(js|css|png|svg|jpe?g|gif|woff2?|ttf|ico|json|map|html|webp|mp4)$|/static/|/assets?/|/images?/|/fonts?/|/locales?/|/i18n/", re.I)
METHOD = re.compile(r"\b(get|post|put|patch|delete)\b|method\s*:\s*[\"'](GET|POST|PUT|PATCH|DELETE)[\"']", re.I)


ASSET = re.compile(r"\.(svg|png|jpe?g|gif|webp|css|less)$|(^|[-_/])(locale|lang|i18n|translations?|tests?|__tests?__)([-_/]|$)|^icon\d*$", re.I)


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
        return r.read()


def remotes(small=150):
    """Add chunk URLs from each micro-frontend's remote entry: `.u = e => (names[e] || e) + "." + hashes[e] + ".js"`.
    ponytail: named chunks (screens, modals) always, numbered shared chunks only for apps with <= `small`
    chunks, to stay polite to the CDN; raise `small` to fetch everything (about 21k files for Brevo)."""
    urls = set(URLS.read_text().split())
    before = len(urls)
    for host in MFE.read_text().split():
        try:
            src = fetch(f"https://{host}/remoteEntryContainer.js").decode(errors="ignore")
        except Exception as e:
            print("skip", host, e)
            continue
        i = src.find(".u=")
        j = src.find('.js"', i)
        seg = src[i:j + 4] if i >= 0 and j >= 0 else ""
        objs = re.findall(r"\{([^{}]*)\}", seg)
        if not objs:
            continue
        kv = lambda o: {str(int(float(k))): v for k, v in re.findall(r'([\de]+):"([^"]*)"', o)}
        hashes, names = kv(objs[-1]), kv(objs[-2]) if len(objs) > 1 else {}
        prefix = (re.search(r'=>\(?\(?"([^"]*)"\+', seg) or [None, ""])[1]
        suffix = (re.search(r'\[\w\]\+"([^"]*\.js)"$', seg) or [None, ".js"])[1]
        for k, h in hashes.items():
            n = names.get(k)
            if (n and not ASSET.search(n)) or (not n and len(hashes) <= small):
                urls.add(f"https://{host}/{prefix}{n or k}.{h}{suffix}")
        time.sleep(0.3)
    URLS.write_text("\n".join(sorted(urls)) + "\n")
    print(f"{len(urls) - before} chunk URLs added from {MFE.name}")


def download(workers=3):
    """ponytail: 3 polite workers with a pause each (about 4 files/s); the CDN never pushed back at that rate."""
    RAW.mkdir(parents=True, exist_ok=True)
    urls = [u.strip() for u in URLS.read_text().splitlines() if u.strip().endswith(".js")]

    def one(u):
        f = RAW / (hashlib.sha256(u.encode()).hexdigest()[:16] + ".js")
        if f.exists():
            return 0
        try:
            f.write_bytes(fetch(u))
            (RAW / (f.stem + ".url")).write_text(u)
            time.sleep(0.2)
            return 1
        except Exception as e:  # a missing chunk is not fatal
            print("skip", u, e)
            return 0

    with ThreadPoolExecutor(workers) as pool:
        new = sum(pool.map(one, urls))
    print(f"downloaded {new} new bundles ({len(list(RAW.glob('*.js')))} total)")


def templ(p):
    p = re.sub(r"\$\{[^}]*\}", "{x}", p)
    p = re.sub(r"/\d+(?=/|$)", "/{id}", p)
    return p.split("?")[0]


def extract():
    found = defaultdict(lambda: {"hosts": set(), "methods": set(), "bundles": set(), "snippet": ""})
    for f in sorted(RAW.glob("*.js")):
        src = f.read_text(errors="ignore")
        bundle = (RAW / (f.stem + ".url")).read_text().split("/")[2] if (RAW / (f.stem + ".url")).exists() else f.stem
        for m in PATH.finditer(src):
            raw = m.group(1)
            host_m = HOST.match(raw)
            path = raw[host_m.end():] if host_m else raw
            if STATIC.search(path) or not APIISH.search(path) or len(path) < 5:
                continue
            key = templ(path)
            e = found[key]
            ctx = src[max(0, m.start() - 160): m.end() + 160]
            if host_m:
                e["hosts"].add(host_m.group(1))
            e["hosts"].update(h for h in HOST.findall(ctx) if "api" in h or "backend" in h)
            e["methods"].update((g1 or g2).upper() for g1, g2 in METHOD.findall(ctx))
            e["bundles"].add(bundle)
            if not e["snippet"]:
                e["snippet"] = re.sub(r"\s+", " ", ctx).replace("\t", " ")[:320]
    rows = ["path\thosts\tmethods\tbundles\tsnippet"]
    for k in sorted(found):
        e = found[k]
        rows.append("\t".join([k, ",".join(sorted(e["hosts"])), ",".join(sorted(e["methods"])), ",".join(sorted(e["bundles"])), e["snippet"]]))
    OUT.write_text("\n".join(rows) + "\n")
    print(f"{len(found)} candidate endpoint paths -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    if "--remotes" in sys.argv:
        remotes()
    if "--extract" not in sys.argv:
        download()
    extract()
