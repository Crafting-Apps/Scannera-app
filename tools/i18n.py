#!/usr/bin/env python3
"""Localise scannera.in into the languages in LANGS.

The English pages in docs/ stay the source of truth. This script reads them,
finds every piece of visible text (plus alt text, meta descriptions and the
JSON-LD), and writes a translated copy of each page to docs/<lang>/... using
the dictionaries in i18n/<lang>.json. It also keeps the language switcher and
the hreflang links up to date on every page, English included.

    python3 tools/i18n.py extract   # write i18n/strings.json, list what is untranslated
    python3 tools/i18n.py build     # (re)generate docs/<lang>/ and update switchers, sitemap

After changing English text on a translated page: run `extract`, add the new or
changed strings to each i18n/<lang>.json, then run `build`. A string with no
translation falls back to English and is reported, so nothing breaks.
There is still no build step for the site itself: the generated pages are
committed like every other page.
"""
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
I18N = ROOT / "i18n"
SITE = "https://scannera.in"

# Pages that get translated copies. Everything else (blog, privacy) stays
# English and its switcher links go to each language's home page.
PAGES = [
    "/",
    "/compare/",
    "/pdf-scanner-android/",
    "/ocr-scanner-android/",
    "/private-document-scanner/",
    "/offline-document-scanner-android/",
]

# code (URL folder), native name, hreflang / html lang, og:locale, Noto font family
LANGS = [
    ("en", "English", "en", "en_US", None),
    ("ja", "日本語", "ja", "ja_JP", "Noto Sans JP"),
    ("ko", "한국어", "ko", "ko_KR", "Noto Sans KR"),
    ("zh", "简体中文", "zh-Hans", "zh_CN", "Noto Sans SC"),
    ("es", "Español", "es", "es_ES", None),
    ("it", "Italiano", "it", "it_IT", None),
    ("de", "Deutsch", "de", "de_DE", None),
    ("fr", "Français", "fr", "fr_FR", None),
]
LANG = {l[0]: l for l in LANGS}

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
PHRASING = {"a", "em", "strong", "b", "i", "code", "br", "small", "abbr", "sup", "sub", "span",
            "img", "time", "mark", "kbd", "s", "u", "q", "cite"}
SKIP = {"script", "style", "svg"}
TEXT_ATTRS = ("alt", "aria-label", "title", "placeholder")
META_KEYS = {"description", "og:title", "og:description", "og:image:alt",
             "twitter:title", "twitter:description", "twitter:image:alt"}
LETTER = re.compile(r"[^\W\d_]")

# ---------------------------------------------------------------- parsing


class Node:
    def __init__(self, tag, start=0, start_end=0, attrs=None):
        self.tag, self.start, self.start_end = tag, start, start_end
        self.attrs = dict(attrs or [])
        self.end_start = self.end = None
        self.children = []


class Text:
    tag = "#text"

    def __init__(self, start, end):
        self.start, self.end = start, end


class Tree(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.lines = [0]
        for m in re.finditer("\n", src):
            self.lines.append(m.end())
        self.root = Node("#root")
        self.stack = [self.root]
        self.feed(src)
        self.close()

    def off(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        s = self.off()
        n = Node(tag, s, s + len(self.get_starttag_text()), attrs)
        self.stack[-1].children.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        s = self.off()
        n = Node(tag, s, s + len(self.get_starttag_text()), attrs)
        self.stack[-1].children.append(n)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        s = self.off()
        e = self.src.index(">", s) + 1
        while len(self.stack) > 1:
            n = self.stack.pop()
            if n.tag == tag:
                n.end_start, n.end = s, e
                return
            raise ValueError(f"unbalanced </{tag}> at {s}, open <{n.tag}>")

    def _text(self, length):
        s = self.off()
        self.stack[-1].children.append(Text(s, s + length))

    def handle_data(self, data):
        self._text(len(data))

    def handle_entityref(self, name):
        s = self.off()
        m = re.match(r"&[A-Za-z0-9]+;?", self.src[s:])
        self._text(len(m.group(0)))

    def handle_charref(self, name):
        s = self.off()
        m = re.match(r"&#[xX]?[0-9A-Fa-f]+;?", self.src[s:])
        self._text(len(m.group(0)))

    def handle_comment(self, data):
        self.stack[-1].children.append(Node("#comment"))


def phrasing_only(n):
    for c in n.children:
        if isinstance(c, Text):
            continue
        if c.tag not in PHRASING or not phrasing_only(c):
            return False
    return True


LEAD = re.compile(r"^(?:\s|<span[^>]*></span>|<img[^>]*>)+")


def find_units(src):
    """Return [(start, end, kind)] for every translatable range in src.
    kind is 'html' (text content), 'attr' (attribute value) or 'jsonld'."""
    masked = re.sub(r"<!--lang-switch-->.*?<!--/lang-switch-->",
                    lambda m: " " * len(m.group(0)), src, flags=re.S)
    src = masked
    tree = Tree(src)
    units = []

    def add_text(s, e):
        chunk = src[s:e]
        lead = LEAD.match(chunk)
        s2 = s + (lead.end() if lead else 0)
        e2 = s + len(chunk.rstrip())
        if s2 < e2 and LETTER.search(re.sub(r"<[^>]+>|&[#\w]+;", "", src[s2:e2])):
            units.append((s2, e2, "html"))

    def add_attrs(n):
        if n.tag == "#comment":
            return
        tag = src[n.start:n.start_end]
        names = list(TEXT_ATTRS)
        if n.tag == "meta" and (n.attrs.get("name") in META_KEYS or n.attrs.get("property") in META_KEYS):
            names.append("content")
        for name in names:
            m = re.search(r'\s%s="([^"]*)"' % re.escape(name), tag)
            if m and LETTER.search(m.group(1)):
                units.append((n.start + m.start(1), n.start + m.end(1), "attr"))

    def walk(n):
        if n.tag == "script":
            if n.attrs.get("type") == "application/ld+json":
                units.append((n.start_end, n.end_start, "jsonld"))
            return
        if n.tag in SKIP or n.tag == "#comment":
            return
        if n.tag != "#root":
            add_attrs(n)
        direct = any(isinstance(c, Text) and LETTER.search(src[c.start:c.end]) for c in n.children)
        if n.tag != "#root" and n.end_start is not None and direct and phrasing_only(n):
            add_text(n.start_end, n.end_start)
            # attributes on inline children (img alt inside a link, say)
            stack = [c for c in n.children if isinstance(c, Node)]
            while stack:
                c = stack.pop()
                add_attrs(c)
                stack.extend(x for x in c.children if isinstance(x, Node))
            return
        for c in n.children:
            if isinstance(c, Text):
                add_text(c.start, c.end)
            else:
                walk(c)

    walk(tree.root)
    units.sort()
    return units


EN_ONLY = re.compile(r"\n?[ \t]*<!--[^>]*English only[^>]*-->\s*<section\b[^>]*\bdata-en-only\b.*?</section>\n?|\n?[ \t]*<section\b[^>]*\bdata-en-only\b.*?</section>\n?", re.S)


def strip_en_only(src):
    """Drop sections marked data-en-only (links to English-only pages such as the blog)."""
    return EN_ONLY.sub("", src)


# Translated pages first went live on this date: their lastmod is never earlier.
TRANSLATED_SINCE = "2026-12-13"


# ---------------------------------------------------------------- JSON-LD

JSONLD_TEXT_KEYS = {"text", "description", "slogan", "caption", "headline", "alternateName"}
JSONLD_NAME_TYPES = {"Question", "ListItem", "WebPage", "Offer", "HowToStep"}
KEEP_IDS = {"#app", "#org", "#website"}


def jsonld_strings(obj, out, parent_type=None, key=None):
    """Yield every translatable string in a JSON-LD object, as escaped HTML."""
    if isinstance(obj, dict):
        t = obj.get("@type")
        t = t if isinstance(t, str) else None
        for k, v in obj.items():
            if isinstance(v, str):
                if k in JSONLD_TEXT_KEYS or (k == "name" and t in JSONLD_NAME_TYPES):
                    out.append(html.escape(v, quote=False))
            elif k == "featureList":
                out.extend(html.escape(x, quote=False) for x in v)
            else:
                jsonld_strings(v, out, t, k)
    elif isinstance(obj, list):
        for x in obj:
            jsonld_strings(x, out, parent_type, key)
    return out


def localise_jsonld(obj, tr, lang):
    code, _, hreflang, _, _ = LANG[lang]

    def url(v):
        if not v.startswith(SITE + "/"):
            return v
        path, _, frag = v[len(SITE):].partition("#")
        if frag and "#" + frag in KEEP_IDS and path == "/":
            return v
        return SITE + localise_path(path, lang) + ("#" + frag if frag else "")

    def types(o):
        t = o.get("@type")
        return set(t if isinstance(t, list) else [t])

    def go(o):
        if isinstance(o, list):
            return [go(x) for x in o]
        if not isinstance(o, dict):
            return o
        ts = types(o)
        shared = ts & {"Organization", "WebSite", "SoftwareApplication"}
        res = {}
        for k, v in o.items():
            if k == "@type":
                res[k] = v
            elif isinstance(v, str):
                if k in JSONLD_TEXT_KEYS or (k == "name" and ts & JSONLD_NAME_TYPES):
                    v = html.unescape(tr(html.escape(v, quote=False)))
                elif k == "inLanguage":
                    v = hreflang
                elif k in ("@id", "url", "item") and not shared:
                    v = url(v)
                res[k] = v
            elif k == "featureList":
                res[k] = [html.unescape(tr(html.escape(x, quote=False))) for x in v]
            else:
                res[k] = go(v)
        return res

    return go(obj)


# ---------------------------------------------------------------- helpers


def page_file(path, lang="en"):
    base = DOCS if lang == "en" else DOCS / lang
    return base / path.strip("/") / "index.html"


def localise_path(path, lang):
    """/pdf-scanner-android/ -> /ja/pdf-scanner-android/ for translated pages only."""
    if lang == "en":
        return path
    p, _, frag = path.partition("#")
    if p in PAGES:
        return "/" + lang + p + ("#" + frag if frag else "")
    return path


def page_strings(src):
    out = []
    for s, e, kind in find_units(src):
        if kind == "jsonld":
            jsonld_strings(json.loads(src[s:e]), out)
        else:
            out.append(src[s:e])
    return out


def load_dict(lang):
    f = I18N / f"{lang}.json"
    return json.loads(f.read_text()) if f.exists() else {}


# ---------------------------------------------------------------- switcher / hreflang

GLOBE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
         '<path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z"/></svg>')
LANG_LABEL = {"en": "Language", "ja": "言語", "ko": "언어", "zh": "语言", "es": "Idioma",
              "it": "Lingua", "de": "Sprache", "fr": "Langue"}


def switcher(path, lang):
    """The globe menu. A <details> element, so it opens without script too."""
    translated = path in PAGES
    items = []
    for code, name, hreflang, _, _ in LANGS:
        href = localise_path(path, code) if translated else ("/" if code == "en" else f"/{code}/")
        cur = ' aria-current="true"' if code == lang else ""
        items.append(f'<li><a href="{href}" hreflang="{hreflang}" lang="{hreflang}"{cur}>{name}</a></li>')
    label = LANG_LABEL[lang]
    return ('<!--lang-switch--><details class="lang-switch">'
            f'<summary aria-label="{label}: {LANG[lang][1]}" title="{label}">{GLOBE}'
            f'<span class="lang-code">{lang.upper()}</span></summary>'
            f'<ul>{"".join(items)}</ul></details><!--/lang-switch-->')


def hreflang_block(path):
    lines = [f'<link rel="alternate" hreflang="{h}" href="{SITE}{localise_path(path, c)}">'
             for c, _, h, _, _ in LANGS]
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{path}">')
    return "<!--hreflang-->\n" + "\n".join(lines) + "\n<!--/hreflang-->"


def fonts_block(lang):
    fam = LANG[lang][4]
    if not fam:
        return ""
    q = fam.replace(" ", "+")
    return (f'<!--cjk-font--><link href="https://fonts.googleapis.com/css2?family={q}:wght@400;500;600;700;800'
            f'&display=swap" rel="stylesheet"><!--/cjk-font-->')


def put_switcher(src, path, lang):
    src = re.sub(r"<!--lang-switch-->.*?<!--/lang-switch-->\s*", "", src, flags=re.S)
    m = re.search(r'(\n?[ \t]*)(<a class="btn sm")', src)
    if not m:
        return src
    return src[:m.start(2)] + switcher(path, lang) + m.group(1) + src[m.start(2):]


def put_head(src, path, lang):
    src = re.sub(r"<!--hreflang-->.*?<!--/hreflang-->\n?", "", src, flags=re.S)
    src = re.sub(r"<!--cjk-font-->.*?<!--/cjk-font-->\n?", "", src, flags=re.S)
    if path in PAGES:
        src = re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + hreflang_block(path) + "\n", src, count=1)
    fb = fonts_block(lang)
    if fb:
        src = re.sub(r'(<link href="https://fonts.googleapis.com/css2[^>]*>\n)', lambda m: m.group(1) + fb + "\n", src, count=1)
    return src


# ---------------------------------------------------------------- build


def translate_page(src, path, lang, d, missing):
    def tr(key):
        v = d.get(key)
        if v is None:
            missing.setdefault(key, set()).add(path)
            return key
        return v

    out, last = [], 0
    for s, e, kind in find_units(src):
        out.append(src[last:s])
        chunk = src[s:e]
        if kind == "jsonld":
            obj = localise_jsonld(json.loads(chunk), tr, lang)
            body = json.dumps(obj, indent=2, ensure_ascii=False)
            out.append("\n" + body.replace("</", "<\\/") + "\n")
        elif kind == "attr":
            out.append(tr(chunk).replace('"', "&quot;"))
        else:
            out.append(tr(chunk))
        last = e
    out.append(src[last:])
    src = "".join(out)

    code, _, hreflang, locale, _ = LANG[lang]
    src = re.sub(r'<html lang="[^"]*"', f'<html lang="{hreflang}"', src, count=1)
    src = re.sub(r'(<link rel="canonical" href=")[^"]*"', lambda m: f'{m.group(1)}{SITE}{localise_path(path, lang)}"', src, count=1)
    src = re.sub(r'(<meta property="og:url" content=")[^"]*"', lambda m: f'{m.group(1)}{SITE}{localise_path(path, lang)}"', src, count=1)
    src = re.sub(r'(<meta property="og:locale" content=")[^"]*"', lambda m: m.group(1) + locale + '"', src, count=1)
    # internal links to translated pages stay in this language
    src = re.sub(r'href="(/[^"]*)"', lambda m: f'href="{localise_path(m.group(1), lang)}"', src)
    return src


def all_html():
    # /hi/ holds hand-written Hindi posts, so the build leaves it alone
    langs = {c for c, *_ in LANGS if c != "en"} | {"hi"}
    for f in sorted(DOCS.rglob("*.html")):
        rel = f.relative_to(DOCS)
        if rel.parts[0] in langs:
            continue
        yield f


def file_path(f):
    rel = f.relative_to(DOCS).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    return "/" + rel


def sitemap():
    f = DOCS / "sitemap.xml"
    xml = f.read_text()
    xml = re.sub(r"\s*<url>\s*<loc>%s/(?:%s)/.*?</url>" % (re.escape(SITE), "|".join(c for c, *_ in LANGS[1:])), "", xml, flags=re.S)
    if 'xmlns:xhtml' not in xml:
        xml = xml.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
                          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">')
    alt_re = re.compile(r"\s*<xhtml:link [^>]*/>")
    xml = alt_re.sub("", xml)

    def alts(path):
        return "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{localise_path(path, c)}"/>'
                       for c, _, h, _, _ in LANGS) + \
            f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{path}"/>'

    new = []
    for path in PAGES:
        m = re.search(r"<url>\s*<loc>%s</loc>(.*?)</url>" % re.escape(SITE + path), xml, re.S)
        if not m:
            continue
        rest = m.group(1).rstrip()
        xml = xml.replace(m.group(0), f"<url>\n    <loc>{SITE}{path}</loc>{rest}{alts(path)}\n  </url>")
        for c, *_ in LANGS[1:]:
            pr = re.sub(r"<priority>([\d.]+)</priority>", lambda p: f"<priority>{max(0.5, float(p.group(1)) - 0.1):.1f}</priority>", rest)
            pr = re.sub(r"<lastmod>([\d-]+)</lastmod>", lambda d: f"<lastmod>{max(d.group(1), TRANSLATED_SINCE)}</lastmod>", pr)
            new.append(f"  <url>\n    <loc>{SITE}{localise_path(path, c)}</loc>{pr}{alts(path)}\n  </url>")
    xml = xml.replace("</urlset>", "\n".join(new) + "\n</urlset>")
    xml = re.sub(r"\n\s*\n", "\n", xml)
    f.write_text(xml)


def cmd_extract():
    seen, order = {}, []
    for path in PAGES:
        for s in page_strings(strip_en_only(page_file(path).read_text())):
            if s not in seen:
                seen[s] = []
                order.append(s)
            if path not in seen[s]:
                seen[s].append(path)
    I18N.mkdir(exist_ok=True)
    (I18N / "strings.json").write_text(json.dumps({s: seen[s] for s in order}, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(order)} strings, {sum(len(s) for s in order)} characters")
    for c, *_ in LANGS[1:]:
        d = load_dict(c)
        miss = [s for s in order if s not in d]
        print(f"  {c}: {len(order) - len(miss)} translated, {len(miss)} missing")


def cmd_build():
    report = {}
    for c, *_ in LANGS[1:]:
        d, missing = load_dict(c), {}
        for path in PAGES:
            src = strip_en_only(page_file(path).read_text())
            out = translate_page(src, path, c, d, missing)
            out = put_head(out, path, c)
            out = put_switcher(out, path, c)
            dest = page_file(path, c)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(out)
        report[c] = missing
    # English pages, blog and privacy: switcher everywhere, hreflang on translated pages
    for f in all_html():
        path = file_path(f)
        src = f.read_text()
        out = put_switcher(put_head(src, path, "en"), path, "en")
        if out != src:
            f.write_text(out)
    tpl = ROOT / "templates" / "blog-post.html"
    if tpl.exists():
        src = tpl.read_text()
        out = put_switcher(src, "/blog/", "en")
        if out != src:
            tpl.write_text(out)
    sitemap()
    for c, missing in report.items():
        print(f"{c}: {len(missing)} untranslated strings")
        for k in list(missing)[:5]:
            print("   ", k[:90])


if __name__ == "__main__":
    {"extract": cmd_extract, "build": cmd_build}[sys.argv[1] if len(sys.argv) > 1 else "build"]()
