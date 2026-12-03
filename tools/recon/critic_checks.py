"""Critic cross-checks over recon/feature-map.json. Read-only; prints reports.
Usage: python3 -I tools/recon/critic_checks.py dups|routes|sample
"""
import collections, json, os, random, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = lambda *p: os.path.join(ROOT, "recon", *p)
STOP = {"a", "an", "the", "to", "of", "for", "in", "on", "your", "or", "and", "with", "from", "by", "as", "its", "it", "into", "at", "brevo"}


def toks(s):
    s = re.sub(r"\(.*?\)", " ", s.lower())
    return {t[:-1] if len(t) > 3 and t.endswith("s") else t for t in re.sub(r"[^a-z0-9]+", " ", s).split() if t not in STOP}


def actions():
    fm = json.load(open(R("feature-map.json"), encoding="utf-8"))
    for ar in fm["areas"]:
        for c in ar["capabilities"]:
            for a in c["actions"]:
                yield ar["area"], c["capability"], a


def dups():
    acts = [(ar, c, a, toks(a["name"])) for ar, c, a in actions()]
    for i, (ar1, c1, a1, t1) in enumerate(acts):
        for ar2, c2, a2, t2 in acts[i + 1:]:
            if not t1 or not t2 or a1["sources"][0].startswith("oas:") or a2["sources"][0].startswith("oas:"):
                continue
            j = len(t1 & t2) / len(t1 | t2)
            if j >= 0.75:
                print(f"{j:.2f} | {ar1} > {c1} | {a1['name']}  <=>  {ar2} > {c2} | {a2['name']}")


def routes():
    """Every app-links.tsv URL: is its host/first path segment mentioned in some action ui_hint or the worklist?"""
    hints = " ".join(a["ui_hint"].lower() for _, _, a in actions())
    wl = open(R("DISCOVERY_WORKLIST.md"), encoding="utf-8").read().lower()
    fams = collections.Counter()
    for line in list(open(R("help-center", "app-links.tsv"), encoding="utf-8"))[1:]:
        host, path, n = line.rstrip("\n").split("\t")[:3]
        fams[(host, path)] += int(n)
    for (host, path), n in sorted(fams.items()):
        seg = "/" + path.strip("/").split("/")[0].lower()
        hit = (host + path).lower() in hints or (host.lower() in wl and (seg in wl or seg in hints))
        print(("ok  " if hit else "MISS"), n, host + path)


def sample(k=5):
    """k articles per section (seeded) with body headings and the actions citing them."""
    cites = collections.defaultdict(list)
    for ar, c, a in actions():
        for s in a["sources"]:
            if s.startswith("hc:"):
                cites[int(s[3:])].append(f"{ar} > {a['name']}")
    sec = collections.defaultdict(list)
    for l in open(R("help-center", "articles.jsonl"), encoding="utf-8"):
        art = json.loads(l)
        sec[art["section"]].append(art)
    rnd = random.Random(11)
    for s, arts in sorted(sec.items()):
        for art in rnd.sample(arts, min(k, len(arts))):
            body = open(R("help-center", "bodies", f"{art['id']}.txt"), encoding="utf-8").read()
            heads = [h.strip("# ").strip()[:90] for h in body.splitlines() if h.startswith("#")]
            print(f"== [{s}] {art['id']} {art['title']}")
            print("   H:", " | ".join(heads)[:600])
            print("   A:", " | ".join(cites.get(art["id"], ["(none)"]))[:700])


if __name__ == "__main__":
    {"dups": dups, "routes": routes, "sample": sample}[sys.argv[1]]()
