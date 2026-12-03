#!/usr/bin/env python3
"""Brevo Help Center (Zendesk Guide, en-us): download the public JSON API, then index it.

    python3 -I tools/recon/helpcenter.py fetch   # plain GETs -> recon/help-center/raw/
    python3 -I tools/recon/helpcenter.py index   # raw/ -> articles.jsonl, bodies/<id>.txt, app-links.tsv

Stdlib only. Run with -I: it parses downloaded (untrusted) files.

app-links.tsv rules: a URL is any href/src attribute or any http(s) URL written in visible text
(text inside a link is not counted again). Kept: hosts ending in .brevo.com / .sendinblue.com
whose subdomain is not in NOT_APP. So asset, status and docs-like hosts stay in; label them
downstream. path: query and fragment dropped, numeric/uuid segments -> {id}, duplicate and
trailing slashes dropped. count = occurrences over all article bodies, not distinct articles.
"""
import csv
import json
import re
import sys
import time
import urllib.request
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

OUT = Path(__file__).resolve().parents[2] / "recon" / "help-center"
RAW = OUT / "raw"
SITE = "https://help.brevo.com"
API = SITE + "/api/v2/help_center/en-us"
UA = "Mozilla/5.0 (compatible; api-research)"
KINDS = ("categories", "sections", "articles")

NOT_APP = {"help", "www", "developers"}  # help center, marketing site, developer docs
ID_SEGMENT = re.compile(r"\d+|[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", re.I)  # numeric or uuid
URL_IN_TEXT = re.compile(r"https?://[^\s<>\"']+")
HEADINGS = {f"h{n}": "#" * n + " " for n in range(1, 7)}
PARAGRAPH = {"p", "div", "ul", "ol", "table", "figure", "blockquote", "center",
             "section", "article", "header", "zd-callout"}


# ---------------------------------------------------------------- fetch

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
    time.sleep(0.6)  # sequential, under 2 requests/second
    return body


def fetch():
    RAW.mkdir(parents=True, exist_ok=True)
    for old in RAW.glob("*-p*.json"):  # a shorter re-run must not leave stale pages behind
        old.unlink()
    for kind in KINDS:
        page = 1
        while True:
            # Page URLs are built here; the server-supplied next_page is only read as a flag.
            body = get(f"{API}/{kind}.json?per_page=100&page={page}")
            doc = json.loads(body)  # a challenge/HTML page is not JSON: stop loudly, write nothing
            (RAW / f"{kind}-p{page}.json").write_bytes(body)
            print(f"{kind} page {page}/{doc['page_count']}: {len(doc[kind])} items (count={doc['count']})")
            if not doc["next_page"]:
                break
            page += 1
    # Independent list of every public Help Center URL; index() cross-checks the API against it.
    sitemap = get(SITE + "/hc/sitemap.xml")
    (RAW / "sitemap.xml").write_bytes(sitemap)
    print(f"sitemap.xml: {len(sitemap)} bytes")


# ---------------------------------------------------------------- html -> text

class Text(HTMLParser):
    """HTML -> plain text. Links become "text (url)". Every URL seen is collected in self.urls."""

    # ponytail: no numbering for <ol>, no nested-list indent, <pre> indentation flattened.
    # Good enough to read and grep; the exact HTML stays in raw/.

    def __init__(self, base):
        super().__init__()
        self.base = base    # article URL, resolves relative hrefs
        self.out = []
        self.urls = []
        self.nl = 0         # newlines owed before the next text
        self.prefix = ""    # "- " or "## " owed before the next text
        self.skip = False   # inside <script>/<style>
        self.pre = False
        self.cell = False   # inside <td>/<th>: blocks collapse so a table row stays on one line
        self.link = None    # (href, index in self.out where the link text starts)

    def absolute(self, value):
        try:
            return urljoin(self.base, value.strip())
        except ValueError:  # malformed URL in untrusted HTML: keep it as written
            return value.strip()

    def brk(self, n):
        if self.cell:
            self.out.append(" ")
        else:
            self.nl = max(self.nl, n)

    def put(self, s):
        self.out += ["\n" * self.nl, self.prefix, s]
        self.nl, self.prefix = 0, ""

    def end_link(self):
        if self.link:
            href, start = self.link
            text = " ".join("".join(self.out[start:]).split())
            self.out[start:] = [href if text == href else f"{text} ({href})"]
            self.link = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.urls += [self.absolute(a[k]) for k in ("href", "src") if a.get(k)]
        if tag in ("script", "style"):
            self.skip = True
        elif tag == "a":
            self.end_link()
            if a.get("href"):
                self.put("")  # flush owed newlines so they stay outside the link text
                href = a["href"].strip()
                self.link = (href if href.startswith("#") else self.absolute(href), len(self.out))
        elif tag == "img" and a.get("alt"):
            self.put(f"[image: {a['alt'].strip()}]")
        elif tag == "iframe" and a.get("src"):
            self.put(f"[iframe: {self.absolute(a['src'])}]")
        elif tag == "span" and "tabs-link" in (a.get("class") or ""):
            self.put(" | ")  # this theme's tab labels sit back to back with no whitespace
        elif tag in HEADINGS:
            self.brk(2)
            self.prefix = HEADINGS[tag]
        elif tag == "li":
            self.brk(1)
            self.prefix = "- "
        elif tag in ("td", "th"):
            self.cell = True
        elif tag == "tr":
            self.cell = False  # also recovers from a <td> that was never closed
            self.brk(1)
        elif tag == "br":
            self.brk(1)
        elif tag == "pre":
            self.pre = True
            self.brk(2)
        elif tag in PARAGRAPH:
            self.brk(2)

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = False
        elif tag == "a":
            self.end_link()
        elif tag in ("td", "th"):
            self.cell = False
            self.put(" | ")
        elif tag in ("tr", "li"):
            self.cell = False
            self.brk(1)
        elif tag == "pre":
            self.pre = False
            self.brk(2)
        elif tag in HEADINGS or tag in PARAGRAPH:
            if tag == "table":
                self.cell = False
            self.brk(2)

    def handle_data(self, data):
        if self.skip:
            return
        if not self.link:
            # ponytail: a URL split by inline tags (https://x/<b>y</b>) is cut at the tag.
            self.urls += [u.rstrip(".,;:!?)]}") for u in URL_IN_TEXT.findall(data)]
        if not self.pre:
            data = re.sub(r"\s+", " ", data)
            if data == " " and (self.nl or self.prefix):
                return  # whitespace between blocks
        self.put(data)

    def text(self):
        self.close()
        self.end_link()
        lines = (re.sub(r"[ \t\xa0]+", " ", line).strip() for line in "".join(self.out).split("\n"))
        return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"


def to_text(html, base):
    p = Text(base)
    p.feed(html)
    return p.text(), p.urls


def host_of(url):
    try:
        return (urlsplit(url).hostname or "").lower()
    except ValueError:  # malformed URL in untrusted HTML
        return ""


def app_link(url):
    """(host, normalised path) for a Brevo/Sendinblue host outside NOT_APP, else None."""
    host = host_of(url)
    m = re.fullmatch(r"(.+)\.(brevo|sendinblue)\.com", host)
    if not m or m.group(1) in NOT_APP or urlsplit(url).scheme not in ("http", "https"):
        return None
    path = re.sub(r"(%20|\s)+$", "", urlsplit(url).path)  # some hrefs carry a stray trailing space
    return host, "/" + "/".join("{id}" if ID_SEGMENT.fullmatch(s) else s for s in path.split("/") if s)


def check():
    text, urls = to_text(
        '<h2>Go</h2><p>Open <a href="https://app.brevo.com/contact/list/id/12?x=1#top"><strong>Contacts</strong>\n'
        ' list</a>.</p><ul><li><p>one</p></li><li>two <a href="#a">here</a></li></ul>'
        '<table><tr><td><p>a</p></td><td>b</td></tr></table><script>x("https://app.brevo.com/no")</script>'
        '<div><span class="tabs-link is-active">Email</span><span class="tabs-link">SMS</span></div>'
        '<p><img src="/i.png" alt="pen.png"> see https://mcp.brevo.com/v1/brevo/mcp.</p>',
        "https://help.brevo.com/hc/en-us/articles/1")
    assert text == ("## Go\n\nOpen Contacts list (https://app.brevo.com/contact/list/id/12?x=1#top).\n\n"
                    "- one\n\n- two here (#a)\n\na | b |\n\n| Email | SMS\n\n"
                    "[image: pen.png] see https://mcp.brevo.com/v1/brevo/mcp.\n"), repr(text)
    assert [app_link(u) for u in urls] == [("app.brevo.com", "/contact/list/id/{id}"), None, None,
                                           ("mcp.brevo.com", "/v1/brevo/mcp")], urls
    assert app_link("https://app.brevo.com/loyalty/F20D2124-d466-46ca-a373-1172c8a13740/dashboard/?s=1") == (
        "app.brevo.com", "/loyalty/{id}/dashboard")
    assert app_link("https://login.brevo.com") == ("login.brevo.com", "/")
    assert app_link("https://account-app.brevo.com//account/zendesk-support%20") == (
        "account-app.brevo.com", "/account/zendesk-support")
    for not_app in ("https://www.brevo.com/pricing", "https://brevo.com/x", "https://brevo.com.evil.example/x",
                    "https://notbrevo.com/x", "mailto:a@app.brevo.com", "http://[bad"):
        assert app_link(not_app) is None, not_app


# ---------------------------------------------------------------- index

def load(kind):
    """Every item of one kind from raw/, keyed by id (offset paging can repeat an item)."""
    items, count = {}, None
    for f in RAW.glob(f"{kind}-p*.json"):
        doc = json.loads(f.read_text(encoding="utf-8"))
        count = doc["count"]
        items.update((it["id"], it) for it in doc[kind])
    assert len(items) == count, f"{kind}: {len(items)} unique in raw/ but the API count is {count}; re-run fetch"
    return items


def index():
    check()
    cats, secs, arts = (load(k) for k in KINDS)

    def name(item):
        return " ".join(item["name"].split())  # one section name carries trailing tabs

    def section_path(sid):  # sections nest, and leaf names repeat ("Advanced features")
        s = secs[sid]
        return (section_path(s["parent_section_id"]) + " > " if s["parent_section_id"] else "") + name(s)

    rows = sorted(({
        "id": a["id"],
        "title": " ".join(a["title"].split()),
        "category": name(cats[secs[a["section_id"]]["category_id"]]),
        "section": section_path(a["section_id"]),
        "section_id": a["section_id"],
        "url": a["html_url"],
        "updated_at": a["updated_at"],
        "labels": a["label_names"],
    } for a in arts.values()), key=lambda r: (r["category"], r["section"], r["title"], r["id"]))

    bodies = OUT / "bodies"
    bodies.mkdir(exist_ok=True)
    for old in bodies.glob("*.txt"):
        old.unlink()
    links, example, dropped = Counter(), {}, Counter()
    with open(OUT / "articles.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            text, urls = to_text(arts[r["id"]]["body"] or "", r["url"])
            (bodies / f"{r['id']}.txt").write_text(text, encoding="utf-8")
            for url in urls:
                key = app_link(url)
                if key:
                    links[key] += 1
                    example.setdefault(key, r["id"])
                else:
                    dropped[host_of(url)] += 1
    with open(OUT / "app-links.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["host", "path", "count", "example_article_id"])
        for (host, path), n in sorted(links.items(), key=lambda kv: (kv[0][0], -kv[1], kv[0][1])):
            w.writerow([host, path, n, example[host, path]])

    hosts = Counter()
    for (host, _), n in links.items():
        hosts[host] += n
    print(f"{len(rows)} articles, {len(secs)} sections, {len(cats)} categories")
    print(f"app-links.tsv: {len(links)} rows, {sum(hosts.values())} link occurrences, {len(hosts)} hosts")
    for host, n in sorted(hosts.items(), key=lambda kv: -kv[1]):
        print(f"  {n:5d}  {host}")
    print("excluded Brevo/Sendinblue hosts:",
          {h: n for h, n in dropped.most_common() if re.search(r"(^|\.)(brevo|sendinblue)\.com$", h)})
    sitemap = RAW / "sitemap.xml"
    if sitemap.exists():
        listed = {int(i) for i in re.findall(r"<loc>" + re.escape(SITE) + r"/hc/en-us/articles/(\d+)",
                                             sitemap.read_text(encoding="utf-8"))}
        print(f"sitemap cross-check: {len(listed)} en-us articles listed; "
              f"only in sitemap {sorted(listed - set(arts))}; only in API {sorted(set(arts) - listed)}")


if __name__ == "__main__":
    cmd = {"fetch": fetch, "index": index}.get(sys.argv[1] if len(sys.argv) > 1 else "")
    if not cmd:
        sys.exit(__doc__)
    cmd()
