"""Print help-center article bodies compactly (no image lines / blank lines).
Usage: python3 -I show_bodies.py <bodies_dir> <id> [<id> ...]
"""
import sys, re
d = sys.argv[1]
for i in sys.argv[2:]:
    print(f"\n=================== {i} ===================")
    try:
        t = open(f"{d}/{i}.txt", encoding="utf-8").read()
    except OSError as e:
        print("MISSING", e); continue
    for line in t.splitlines():
        s = line.strip()
        if not s or re.fullmatch(r"\[image: [^\]]*\]", s) or s == "|":
            continue
        print(s)
