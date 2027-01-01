#!/usr/bin/env python3
"""Build docs/llms-full.txt and check docs/llms.txt against the sitemap.

    python3 tools/llms.py build   # regenerate docs/llms-full.txt from the English pages
    python3 tools/llms.py check   # fail if llms.txt misses an English page in sitemap.xml

llms-full.txt is the plain-text version of every English page in the sitemap,
in sitemap order, so an AI tool can read the whole site in one request. It is
generated, never edited by hand: run `build` after changing any English page
or publishing a post, then commit the result with the page.
"""
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://scannera.in"
LANG_DIRS = ("ja", "ko", "zh", "es", "it", "de", "fr", "hi")

# Elements whose content never belongs in the text version.
DROP_TAGS = {"script", "style", "svg", "header", "footer", "nav", "noscript", "template", "picture", "img", "button"}
# Class names of page furniture: breadcrumbs, calls to action, guide cards, banners.
DROP_CLASSES = {"crumbs", "final", "guides", "cta", "lang-switch", "post-banner", "post-cta", "hero-shot", "phone", "pill", "back-link", "yt", "yt-note"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "summary", "caption", "blockquote", "figcaption", "dt", "dd"}
INLINE = {"a", "b", "strong", "em", "i", "span", "code", "small", "time", "br", "sup", "sub"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node("#root", [], None)

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def dropped(n):
    if n.tag in DROP_TAGS:
        return True
    if n.attrs.get("aria-hidden") == "true":
        return True
    return bool(DROP_CLASSES & set((n.attrs.get("class") or "").split()))


def url(href):
    if href.startswith("/"):
        return SITE + href
    return href


def inline(n):
    """Text of an inline run, with links and bold kept as Markdown."""
    out = []
    for k in n.kids:
        if isinstance(k, str):
            out.append(k)
        elif dropped(k):
            continue
        elif k.tag == "br":
            out.append(" ")
        elif k.tag == "a":
            t = inline(k).strip()
            h = k.attrs.get("href", "")
            if t and h and not h.startswith(("#", "mailto:")) and h != "/":
                out.append(f"[{t}]({url(h)})")
            elif h.startswith("mailto:"):
                out.append(t)
            else:
                out.append(t)
        elif k.tag in ("strong", "b"):
            t = inline(k).strip()
            out.append(f"**{t}**" if t else "")
        elif k.tag == "span" and k.parent.tag == "a":
            out.append(" – " + inline(k).strip())
        else:
            out.append(inline(k))
    return re.sub(r"\s+", " ", "".join(out))


def table(n):
    rows = []

    def walk(x):
        for k in x.kids:
            if isinstance(k, Node):
                if k.tag == "tr":
                    rows.append([inline(c).strip().replace("|", "/") for c in k.kids if isinstance(c, Node) and c.tag in ("th", "td")])
                elif k.tag != "caption":
                    walk(k)
    walk(n)
    if not rows:
        return []
    w = max(len(r) for r in rows)
    rows = [r + [""] * (w - len(r)) for r in rows]
    lines = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * w]
    lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    cap = next((k for k in n.kids if isinstance(k, Node) and k.tag == "caption"), None)
    if cap:
        lines.append("")
        lines.append(inline(cap).strip())
    return lines


def blocks(n, out, depth=0):
    for k in n.kids:
        if isinstance(k, str):
            t = re.sub(r"\s+", " ", k).strip()
            if t:
                out.append(t)
            continue
        if dropped(k):
            continue
        tag = k.tag
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            t = inline(k).strip()
            if t:
                out.append("")
                out.append("#" * min(6, int(tag[1]) + 1) + " " + t)
                out.append("")
        elif tag == "table":
            out.append("")
            out.extend(table(k))
            out.append("")
        elif tag in ("ul", "ol"):
            out.append("")
            i = 0
            for li in k.kids:
                if isinstance(li, Node) and li.tag == "li" and not dropped(li):
                    i += 1
                    mark = f"{i}." if tag == "ol" else "-"
                    sub = [x for x in li.kids if isinstance(x, Node) and x.tag in ("ul", "ol")]
                    text = inline_without(li, sub) if sub else inline(li)
                    out.append("  " * depth + f"{mark} {text.strip()}")
                    for s in sub:
                        blocks(wrap(s), out, depth + 1)
            out.append("")
        elif tag == "details":
            summ = next((x for x in k.kids if isinstance(x, Node) and x.tag == "summary"), None)
            if summ:
                out.append("")
                out.append("### " + inline(summ).strip())
                out.append("")
            rest = Node("div", [], None)
            rest.kids = [x for x in k.kids if x is not summ]
            blocks(rest, out, depth)
        elif tag in ("div", "span") and k.kids and all(isinstance(x, str) or x.tag in INLINE for x in k.kids):
            if any(isinstance(x, str) and x.strip() for x in k.kids):
                t = inline(k).strip()  # ordinary inline text
            else:  # tiles such as <b>100%</b><span>On-device processing</span>
                t = " – ".join(x for x in (inline(wrap(x)).strip() for x in k.kids) if x)
            if t:
                out.append("")
                out.append(t)
                out.append("")
        elif tag in BLOCK:
            t = inline(k).strip()
            if t:
                out.append("")
                out.append(("> " if tag == "blockquote" else "") + t)
                out.append("")
        else:
            blocks(k, out, depth)


def wrap(n):
    w = Node("#wrap", [], None)
    w.kids = [n]
    return w


def inline_without(li, sub):
    tmp = Node("li", [], None)
    tmp.kids = [x for x in li.kids if x not in sub]
    return inline(tmp)


def page_text(path):
    f = DOCS / path.lstrip("/") / "index.html" if path.endswith("/") else DOCS / path.lstrip("/")
    src = f.read_text()
    title = html.unescape(re.search(r"<title>(.*?)</title>", src, re.S).group(1)).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', src)
    t = Tree()
    t.feed(src)
    body = t.root
    for finder in ("main", "body"):
        found = find(t.root, finder)
        if found:
            body = found
            break
    out = []
    blocks(body, out)
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    head = [f"# {title}", "", f"URL: {SITE}{path}"]
    if desc:
        head.append("")
        head.append("> " + html.unescape(desc.group(1)))
    # Page headings are shifted down one level, under the page's title.
    return "\n".join(head) + "\n\n" + text + "\n"


def find(n, tag):
    for k in n.kids:
        if isinstance(k, Node):
            if k.tag == tag:
                return k
            r = find(k, tag)
            if r:
                return r
    return None


def english_paths():
    xml = (DOCS / "sitemap.xml").read_text()
    paths = []
    for loc in re.findall(r"<loc>([^<]+)</loc>", xml):
        p = loc[len(SITE):]
        if p.split("/")[1] in LANG_DIRS:
            continue
        paths.append(p)
    return paths


def cmd_build():
    paths = english_paths()
    intro = [
        "# Scannera: full text",
        "",
        "> The text of every English page on scannera.in, generated from the site. For a short index with one line per page, see https://scannera.in/llms.txt",
        "",
        f"Pages: {len(paths)}. The home page and the five main pages are also published in Japanese, Korean, Simplified Chinese, Spanish, Italian, German and French; this file has the English versions only.",
        "",
    ]
    parts = [page_text(p) for p in paths]
    out = "\n".join(intro) + "\n" + "\n---\n\n".join(parts)
    (DOCS / "llms-full.txt").write_text(out)
    print(f"llms-full.txt: {len(paths)} pages, {len(out.encode()) // 1024} KB")


def cmd_check():
    llms = (DOCS / "llms.txt").read_text()
    missing = [p for p in english_paths() if f"({SITE}{p})" not in llms]
    for p in missing:
        print("missing from llms.txt:", SITE + p)
    if missing:
        sys.exit(1)
    print("llms.txt lists every English page in the sitemap")


if __name__ == "__main__":
    {"build": cmd_build, "check": cmd_check}[sys.argv[1] if len(sys.argv) > 1 else "build"]()
