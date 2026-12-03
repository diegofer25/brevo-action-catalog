"""Print the visible text of a downloaded HTML page (stdlib only).
usage: python3 -I html_text.py <file.html>
ponytail: no readability heuristics; table cells are joined with ' | ', scripts/styles dropped.
"""
import re
import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "svg", "template"}
BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "section", "article", "ul", "ol", "table"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.out.append("\n")
        elif tag in ("td", "th"):
            self.out.append(" | ")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def to_text(markup):
    p = Text()
    p.feed(markup)
    text = "".join(p.out)
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n", text).strip()


if __name__ == "__main__":
    if len(sys.argv) == 1:  # self-check
        assert to_text("<p>a</p><script>x</script><table><tr><td>b</td><td>c</td></tr></table>") == "a\n | b | c"
        print("ok")
    else:
        print(to_text(open(sys.argv[1], encoding="utf-8", errors="replace").read()))
