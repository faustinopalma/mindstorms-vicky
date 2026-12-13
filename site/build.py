"""Builds the GitHub Pages site (docs/) and the printable booklets (docs/print/*.pdf).

Usage (from the repository root):
    .venv\\Scripts\\python.exe site\\build.py          # site + booklet HTML
    .venv\\Scripts\\python.exe site\\build.py --pdf    # also prints the PDFs with Microsoft Edge
"""

import html
import os
import posixpath
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

import markdown
import segno

sys.path.insert(0, str(Path(__file__).parent))
from content import (EXT_URL, GUIDE_MD, HTML_LANG, LANG_NAMES, LANGS, PORT_NAMES, PREFIX,  # noqa: E402
                     PROJECT_IMAGE, PROJECT_TITLES, REPO_URL, SITE_URL, T)
from lessons import (BLOCKS, CAT_ORDER, CATS, DEV, DEVICES, LESSON0, LESSONS, LT, PROJECT_FLOWS,  # noqa: E402
                     PROJECT_LESSONS, ZH_GLOSS, ZH_HELP, lesson_projects)

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "docs"
PRINT_BUILD = SITE / "_print"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BLOB = REPO_URL + "/blob/main/"


# ---------------------------------------------------------------- helpers

def inline(text):
    """**bold** and `code` to HTML, everything else escaped."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    return out


def rel(from_page, to_path):
    """Relative URL from one output page to another output path (both relative to docs/)."""
    start = posixpath.dirname(from_page) or "."
    return posixpath.relpath(to_path, start)


def github_slug(text, separator="-"):
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", separator)


def qr_svg(url, css_class="qr"):
    svg = segno.make(url, error="m").svg_inline(border=0, dark="#1a1a1a", omitsize=True)
    return svg.replace("<svg ", f'<svg class="{css_class}" role="img" aria-label="QR code: {html.escape(url)}" ', 1)


def write(path, text):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- projects

def parse_tables():
    """Summary, level and ports of every example from the README tables."""
    data = {lang: {} for lang in LANGS}
    zh = (ROOT / "examples/README.md").read_text(encoding="utf-8")
    eni = (ROOT / "english-italiano/README.md").read_text(encoding="utf-8")
    en, it = eni.split("\n## Italiano", 1)
    for lang, text in (("zh", zh), ("en", en), ("it", it)):
        for line in text.splitlines():
            m = re.match(r"\|\s*\[(\d\d)-[^\]]+\.ts\]\([^)]*\)\s*\|(.*)\|\s*$", line)
            if not m:
                continue
            num, cells = m.group(1), [c.strip() for c in m.group(2).split("|")]
            summary = cells[0]
            level = cells[1] if len(cells) == 3 else ""
            ports = cells[-1]
            title = PROJECT_TITLES[lang][num]
            for sep in ("：", ": "):
                if summary.startswith(title + sep):
                    summary = summary[len(title) + len(sep):]
            summary = summary[:1].upper() + summary[1:]
            summary = summary[:1].upper() + summary[1:]
            data[lang][num] = {"summary": summary, "level": level, "ports": ports}
    return data


def parse_header(code):
    """Per-language description from the comment block at the top of an example."""
    desc = {"en": [], "zh": [], "it": []}
    current = None
    for line in code.splitlines():
        if not line.startswith("//"):
            break
        body = line[2:].strip()
        if body.startswith("EN:"):
            current, body = "en", body[3:]
        elif body.startswith("中文："):
            current, body = "zh", body[3:]
        elif body.startswith("IT:"):
            current, body = "it", body[3:]
        elif body.startswith("Ports") or body == "":
            current = None
            continue
        if current:
            desc[current].append(body.strip())
    result = {}
    for lang, parts in desc.items():
        joiner = "" if lang == "zh" else " "
        result[lang] = joiner.join(parts)
    return result


def load_projects():
    tables = parse_tables()
    projects = []
    for f in sorted((ROOT / "examples").glob("[0-9][0-9]-*.ts")):
        num = f.name[:2]
        code = f.read_text(encoding="utf-8")
        projects.append({
            "num": num,
            "file": f.name,
            "slug": f.stem,
            "code": code,
            "desc": parse_header(code),
            "table": {lang: tables[lang][num] for lang in LANGS},
            "image": PROJECT_IMAGE[num],
        })
    return projects


def project_path(lang, p):
    return f"{PREFIX[lang]}projects/{p['slug']}.html"


def ports_list(ports_text):
    return re.findall(r"\b([A-D1-4])\b", ports_text.replace("（", " ").replace("(", " "))


# ---------------------------------------------------------------- page frame

def page(lang, path, title, body, active=""):
    t = T[lang]
    css = rel(path, "assets/style.css")
    js = rel(path, "assets/site.js")
    home = rel(path, PREFIX[lang] + "index.html")
    guide = rel(path, PREFIX[lang] + "guide.html")
    projects = home + "#projects"
    printable = home + "#print"
    # Same page in the other languages
    tail = path[len(PREFIX[lang]):]
    switch = []
    for other in LANGS:
        cls = ' class="current"' if other == lang else ""
        switch.append(f'<a{cls} href="{rel(path, PREFIX[other] + tail)}" lang="{HTML_LANG[other]}">{LANG_NAMES[other]}</a>')

    def nav(key, href, name):
        cls = ' class="active"' if active == name else ""
        label = LT[lang][key] if key in LT[lang] else t[key]
        return f'<a{cls} href="{href}">{label}</a>'

    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{css}">
<link rel="icon" href="{rel(path, 'assets/img/ev3-brick.png')}">
</head>
<body class="lang-{lang}">
<header class="top">
  <div class="wrap top-inner">
    <a class="brand" href="{home}"><img src="{rel(path, 'assets/img/ev3-brick.png')}" alt=""><span>{t['site_title']}</span></a>
    <nav class="menu">
      {nav('nav_home', home, 'home')}
      {nav('nav_learn', rel(path, PREFIX[lang] + 'learn/index.html'), 'learn')}
      {nav('nav_guide', guide, 'guide')}
      {nav('nav_projects', projects, 'projects')}
      {nav('nav_print', printable, 'print')}
    </nav>
    <nav class="langs">{''.join(switch)}</nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="bottom">
  <div class="wrap">
    <p>{inline(t['footer'])}</p>
    <p><a href="{REPO_URL}">{REPO_URL.replace('https://', '')}</a></p>
  </div>
</footer>
<script src="{js}"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- shared sections

def section_box(lang, path):
    t = T[lang]
    cards = []
    for img, name, text in t["items"]:
        cards.append(f"""<div class="item"><img src="{rel(path, 'assets/img/' + img + '.png')}" alt=""><div><h3>{name}</h3><p>{inline(text)}</p></div></div>""")
    need = "".join(f"<li>{inline(n)}</li>" for n in t["need"])
    return f"""<section id="box" class="wrap">
<h2>{t['box_h']}</h2>
<div class="items">{''.join(cards)}</div>
<p class="note">{inline(t['cables'])}</p>
<div class="callout"><h3>{t['need_h']}</h3><ul>{need}</ul></div>
</section>"""


def section_how(lang):
    t = T[lang]
    steps = []
    for i, (verb, who, text) in enumerate(t["how"]):
        steps.append(f"""<div class="how-step s{i}"><div class="how-verb">{verb}</div><div class="how-who">{who}</div><p>{inline(text)}</p></div>""")
    return f"""<section id="how" class="wrap">
<h2>{t['how_h']}</h2>
<p class="lead">{inline(t['how_intro'])}</p>
<div class="how">{'<div class="how-arrow">→</div>'.join(steps)}</div>
<p class="example">{inline(t['how_example'])}</p>
</section>"""


def ports_table(lang):
    t = T[lang]
    names = PORT_NAMES[lang]
    rows = "".join(f"<tr><td class='port'>{k}</td><td>{names[k]}</td><td class='port'>{s}</td><td>{names[s]}</td></tr>"
                   for k, s in zip("ABCD", "1234"))
    return f"""<table class="ports"><thead><tr><th>{t['port_col']}</th><th>{t['device_col']}</th><th>{t['port_col']}</th><th>{t['device_col']}</th></tr></thead><tbody>{rows}</tbody></table>"""


def section_ports(lang):
    t = T[lang]
    brick = "".join(f"<li>{inline(b)}</li>" for b in t["brick"])
    return f"""<section id="wiring" class="wrap two">
<div><h2>{t['ports_h']}</h2><p>{inline(t['ports_intro'])}</p>{ports_table(lang)}</div>
<div><h2>{t['brick_h']}</h2><ul class="plain">{brick}</ul></div>
</section>"""


def section_try(lang):
    t = T[lang]
    paras = "".join(f"<p>{inline(x)}</p>" for x in t["try"])
    return f"""<section id="try" class="wrap"><h2>{t['try_h']}</h2>{paras}</section>"""


def section_start(lang):
    t = T[lang]
    steps = "".join(f"<li>{inline(s)}</li>" for s in t["start"])
    return f"""<section id="start" class="wrap">
<h2>{t['start_h']}</h2>
<ol class="steps">{steps}</ol>
<p class="tip">{inline(t['big_text'])}</p>
<p class="tip">{inline(t['use_example'])}</p>
</section>"""


def stars(level):
    return f'<span class="stars" title="{level}">{level}</span>' if level else ""


def project_card(lang, path, p, with_qr=False):
    t = T[lang]
    tab = p["table"][lang]
    chips = "".join(f'<span class="chip">{x}</span>' for x in ports_list(tab["ports"]))
    href = rel(path, project_path(lang, p))
    qr = ""
    if with_qr:
        qr = qr_svg(SITE_URL + project_path(lang, p), "qr qr-small")
    return f"""<a class="card" href="{href}">
<img src="{rel(path, 'assets/img/' + p['image'] + '.png')}" alt="">
<div class="card-body"><div class="card-head"><span class="num">{p['num']}</span><h3>{PROJECT_TITLES[lang][p['num']]}</h3>{stars(tab['level'])}</div>
<p>{inline(tab['summary'])}</p>
<div class="chips"><span class="chips-label">{t['ports_label']}</span>{chips}</div></div>{qr}
</a>"""


def section_projects(lang, path, projects):
    t = T[lang]
    first = "".join(project_card(lang, path, p) for p in projects if p["num"] <= "07")
    more = "".join(project_card(lang, path, p) for p in projects if p["num"] > "07")
    return f"""<section id="projects" class="wrap">
<h2>{t['projects_h']}</h2>
<h3 class="group">{t['first_h']}</h3><p>{inline(t['first_intro'])}</p>
<div class="cards">{first}</div>
<h3 class="group">{t['more_h']}</h3><p>{inline(t['more_intro'])}</p>
<div class="cards">{more}</div>
</section>"""


# ---------------------------------------------------------------- pages

def build_home(lang, projects):
    t = T[lang]
    path = PREFIX[lang] + "index.html"
    pdfs = "".join(f'<a class="button{" primary" if o == lang else ""}" href="{rel(path, "print/vicky-robot-kit-" + o + ".pdf")}">PDF · {LANG_NAMES[o]}</a>' for o in LANGS)
    body = f"""<section class="hero">
<div class="wrap hero-inner">
  <div class="hero-text">
    <h1>{t['site_title']}</h1>
    <p class="subtitle">{t['subtitle']}</p>
    <p>{inline(t['intro'])}</p>
    <p class="hero-buttons"><a class="button primary" href="#start">{t['start_h']}</a><a class="button" href="#learn">{LT[lang]['nav_learn']}</a><a class="button" href="#projects">{t['projects_h']}</a></p>
  </div>
  <img class="hero-img" src="{rel(path, 'assets/img/kit-overview.png')}" alt="">
</div>
</section>
{section_box(lang, path)}
{section_how(lang)}
{section_ports(lang)}
{section_try(lang)}
{section_start(lang)}
{section_learn(lang, path)}
{section_projects(lang, path, projects)}
<section id="more" class="wrap two">
<div class="panel"><h2>{t['guide_h']}</h2><p>{inline(t['guide_text'])}</p><p><a class="button primary" href="{rel(path, PREFIX[lang] + 'guide.html')}">{t['guide_btn']}</a></p></div>
<div class="panel" id="print"><h2>{t['print_h']}</h2><p>{inline(t['print_text'])}</p><p class="buttons">{pdfs}</p></div>
</section>"""
    write(path, page(lang, path, t["site_title"], body, "home"))


def build_project(lang, projects, i):
    t = T[lang]
    p = projects[i]
    path = project_path(lang, p)
    tab = p["table"][lang]
    title = PROJECT_TITLES[lang][p["num"]]
    names = PORT_NAMES[lang]
    port_rows = "".join(f"<li><span class='chip'>{x}</span> {names[x]}</li>" for x in ports_list(tab["ports"]))
    howto = "".join(f"<li>{inline(s)}</li>" for s in t["howto"])
    prev_link = next_link = "<span></span>"
    if i > 0:
        q = projects[i - 1]
        prev_link = f'<a href="{rel(path, project_path(lang, q))}">← {q["num"]} {PROJECT_TITLES[lang][q["num"]]}</a>'
    if i < len(projects) - 1:
        q = projects[i + 1]
        next_link = f'<a href="{rel(path, project_path(lang, q))}">{q["num"]} {PROJECT_TITLES[lang][q["num"]]} →</a>'
    body = f"""<article class="wrap project">
<p class="crumbs"><a href="{rel(path, PREFIX[lang] + 'index.html')}#projects">← {t['all_projects']}</a></p>
<div class="project-head">
  <img src="{rel(path, 'assets/img/' + p['image'] + '.png')}" alt="">
  <div><h1><span class="num">{p['num']}</span> {title}</h1>{stars(tab['level'])}<p class="lead">{inline(tab['summary'])}</p></div>
</div>
<div class="two">
  <div><h2>{t['about_h']}</h2><p>{inline(p['desc'][lang])}</p></div>
  <div><h2>{t['ports_label']}</h2><ul class="plain portlist">{port_rows}</ul></div>
</div>
<h2>{t['howto_h']}</h2>
<ol class="steps">{howto}</ol>
<h2>{LT[lang]['proj_lessons_h']}</h2>
<p class="chip-links">{lesson_links(lang, path, PROJECT_LESSONS[p['num']])}</p>
<h2>{LT[lang]['proj_flow_h']}</h2>
<div class="flow-wrap">{flow_svg(PROJECT_FLOWS[p['num']], lang)}</div>
<h2>{LT[lang]['proj_blocks_h']}</h2>
<div class="blocks-wrap">{block_img(lang, 'p' + p['num'], lambda u: rel(path, u), density=1.5, cls='blk blk-big', link=True)}</div>
<details class="code-block"><summary>{LT[lang]['show_js']}</summary>
<div class="code-head"><h2>{t['code_h']} · {p['file']}</h2>
<button class="button copy" data-copied="{t['copied']}">{t['copy']}</button>
<a class="button" href="{BLOB}examples/{p['file']}">{t['github']}</a></div>
<pre class="code"><code>{html.escape(p['code'])}</code></pre>
</details>
<nav class="pager">{prev_link}{next_link}</nav>
</article>"""
    write(path, page(lang, path, f"{p['num']} {title} – {t['site_title']}", body, "projects"))


MD_PAGES = {
    "README.md": "index.html",
    "english-italiano/README.md": "en/index.html",
    "guide/EV3-NXT-指南.md": "guide.html",
    "english-italiano/EV3-NXT-Guide.md": "en/guide.html",
    "english-italiano/Guida-EV3-NXT.md": "it/guide.html",
    "examples/README.md": "index.html#projects",
}


def rewrite_links(html_text, md_rel, lang, path, projects):
    md_dir = posixpath.dirname(md_rel)
    slugs = {p["file"]: p for p in projects}

    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#)", url):
            return m.group(0)
        target, _, frag = url.partition("#")
        resolved = posixpath.normpath(posixpath.join(md_dir, target)) if target else md_rel
        name = posixpath.basename(resolved)
        if attr == "src" and "/images/" in "/" + resolved:
            new = rel(path, "assets/img/" + name)
        elif resolved.startswith("examples/") and name in slugs:
            new = rel(path, project_path(lang, slugs[name]))
        elif resolved in ("examples", "examples/README.md") or (resolved.endswith("README.md") and frag in ("examples", "esempi")):
            new = rel(path, PREFIX[lang] + "index.html") + "#projects"
            frag = ""
        elif resolved in MD_PAGES:
            new = rel(path, MD_PAGES[resolved].split("#")[0])
        else:
            new = BLOB + resolved
        if frag:
            new += "#" + frag
        return f'{attr}="{html.escape(new)}"'

    return re.sub(r'(href|src)="([^"]+)"', fix, html_text)


def build_guide(lang, projects):
    t = T[lang]
    md_rel = GUIDE_MD[lang]
    path = PREFIX[lang] + "guide.html"
    text = (ROOT / md_rel).read_text(encoding="utf-8")
    # The language links at the top of the markdown guides are replaced by the site switcher
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"],
                           extension_configs={"toc": {"slugify": github_slug}})
    body_html = md.convert(text)
    body_html = rewrite_links(body_html, md_rel, lang, path, projects)
    body_html = body_html.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    body = f'<article class="wrap guide">{body_html}</article>'
    write(path, page(lang, path, f"{t['guide_page_title']} – {t['site_title']}", body, "guide"))


# ---------------------------------------------------------------- flowcharts

CJK = "\u2e80-\u9fff\u3000-\u303f\uff00-\uffef"
NO_LINE_START = "，。、？！：；）》"
FLOW_FONT = '"Segoe UI", "Microsoft YaHei", "PingFang SC", "Noto Sans SC", sans-serif'
LINE_H = 17
GAP = 22
STROKE = "#5a6573"
YES_COL, NO_COL = "#00852b", "#d01012"
_flow_ids = [0]
# display sizes: the web pages use the defaults, the booklet shrinks flowcharts and block pictures
VIEW = {"flow_scale": 1.3, "density": 1.0}


def text_w(s, size=13):
    w = 0.0
    for ch in s:
        if re.match(f"[{CJK}]", ch):
            w += 13.5
        elif ch in "mwMW":
            w += 10.5
        elif ch.isupper() or ch.isdigit():
            w += 8.2
        elif ch in "il.,:;!|' ()":
            w += 4.0
        else:
            w += 7.0
    return w * size / 13


def wrap(s, maxw):
    tokens = re.findall(f"[{CJK}]|[^\\s{CJK}]+\\s*|\\s+", s)
    lines, cur = [], ""
    for tok in tokens:
        if cur.strip() and tok not in NO_LINE_START and text_w((cur + tok).rstrip()) > maxw:
            lines.append(cur.rstrip())
            cur = tok.lstrip()
        else:
            cur += tok
    if cur.strip():
        lines.append(cur.rstrip())
    return lines or [""]


def ink_on(col):
    r, g, b = (int(col[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return "#1d2733" if 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.55 else "#fff"


class Box:
    """Laid-out flowchart element: extent left/right of its centre line, height, and a draw function."""

    def __init__(self, lw, rw, h, draw):
        self.lw, self.rw, self.h, self.draw = lw, rw, h, draw


def _text(out, cx, top, lines, color, size=13, weight="normal", anchor="middle"):
    for i, line in enumerate(lines):
        out.append(f'<text x="{cx:.1f}" y="{top + size + i * LINE_H:.1f}" fill="{color}" font-size="{size}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{html.escape(line)}</text>')


def _line(out, pts, ctx, arrow=True):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    marker = f' marker-end="url(#{ctx["marker"]})"' if arrow else ""
    out.append(f'<polyline points="{d}" fill="none" stroke="{STROKE}" stroke-width="2" stroke-linejoin="round"{marker}/>')


def _lay(node, lang, ctx):
    kind = node[0]
    if kind == "do":
        _, cat, label = node
        lines = wrap(label[lang], 170)
        w = max(70, max(text_w(x) for x in lines) + 24)
        h = len(lines) * LINE_H + 14
        col = CATS[cat][0]

        def draw(out, cx, y):
            out.append(f'<rect x="{cx - w / 2:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="8" fill="{col}"/>')
            _text(out, cx, y + 7, lines, ink_on(col))
        return Box(w / 2, w / 2, h, draw)

    if kind == "if":
        _, cat, label, yes, no = node
        lines = wrap(label[lang], 150)
        slant = 14
        hw = max(80, max(text_w(x) for x in lines) + 2 * slant + 16)
        hh = len(lines) * LINE_H + 16
        col = CATS[cat][0]
        Y, N = _seq(yes, lang, ctx), _seq(no, lang, ctx)
        yes_t, no_t = LT[lang]["yes"], LT[lang]["no"]
        g = 30
        yx = -max(g / 2 + Y.rw, hw / 2 + 16)
        nx = max(g / 2 + N.lw, hw / 2 + 16)
        top = hh + 22
        bottom = top + max(Y.h, N.h)
        merge = bottom + 14
        lw = max(-yx + Y.lw, -yx + 4, hw / 2 + text_w(yes_t, 11) + 8)
        rw = max(nx + N.rw, nx + 4, hw / 2 + text_w(no_t, 11) + 8)

        def draw(out, cx, y):
            mid = y + hh / 2
            pts = [(cx - hw / 2, mid), (cx - hw / 2 + slant, y), (cx + hw / 2 - slant, y),
                   (cx + hw / 2, mid), (cx + hw / 2 - slant, y + hh), (cx - hw / 2 + slant, y + hh)]
            for bx, B, txt, tcol, anchor, side in ((cx + yx, Y, yes_t, YES_COL, "end", -1), (cx + nx, N, no_t, NO_COL, "start", 1)):
                vertex = cx + side * hw / 2
                if B.h:
                    _line(out, [(vertex, mid), (bx, mid), (bx, y + top)], ctx)
                    B.draw(out, bx, y + top)
                    _line(out, [(bx, y + top + B.h), (bx, y + merge), (cx, y + merge)], ctx, arrow=False)
                else:
                    _line(out, [(vertex, mid), (bx, mid), (bx, y + merge), (cx, y + merge)], ctx, arrow=False)
                _text(out, vertex + side * 4, mid - 16, [txt], tcol, 11, "bold", anchor)
            out.append(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{col}"/>')
            _text(out, cx, y + 8, lines, ink_on(col))
        return Box(lw, rw, merge, draw)

    if kind == "loop":
        _, cat, label, body = node
        lines = wrap(label[lang], 170)
        w = max(70, max(text_w(x) for x in lines) + 24)
        h0 = len(lines) * LINE_H + 14
        col = CATS[cat][0]
        B = _seq(body, lang, ctx)
        again, done = LT[lang]["again"], LT[lang]["done"]
        L_ = max(w / 2, B.lw) + 16
        R_ = max(w / 2, B.rw) + 16
        yb = h0 + GAP + B.h
        total = yb + 34

        def draw(out, cx, y):
            mid = y + h0 / 2
            out.append(f'<rect x="{cx - w / 2:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h0}" rx="8" fill="{col}"/>')
            _text(out, cx, y + 7, lines, ink_on(col))
            _line(out, [(cx, y + h0), (cx, y + h0 + GAP)], ctx)
            B.draw(out, cx, y + h0 + GAP)
            _line(out, [(cx, y + yb), (cx, y + yb + 14), (cx - L_, y + yb + 14), (cx - L_, mid), (cx - w / 2, mid)], ctx)
            _text(out, cx - L_ - 5, (mid + y + yb + 14) / 2 - 8, [again], YES_COL, 11, "bold", "end")
            _line(out, [(cx + w / 2, mid), (cx + R_, mid), (cx + R_, y + total), (cx, y + total)], ctx, arrow=False)
            _text(out, cx + R_ + 5, (mid + y + total) / 2 - 8, [done], STROKE, 11, "bold", "start")
        return Box(L_ + text_w(again, 11) + 8, R_ + text_w(done, 11) + 8, total, draw)
    raise ValueError(kind)


def _seq(nodes, lang, ctx):
    items = [_lay(n, lang, ctx) for n in nodes]
    if not items:
        return Box(0, 0, 0, lambda out, cx, y: None)
    h = sum(i.h for i in items) + GAP * (len(items) - 1)

    def draw(out, cx, y):
        for k, it in enumerate(items):
            if k:
                _line(out, [(cx, y - GAP), (cx, y)], ctx)
            it.draw(out, cx, y)
            y += it.h + GAP
    return Box(max(i.lw for i in items), max(i.rw for i in items), h, draw)


def _script(script, lang, ctx):
    kind, cat, label, nodes = script
    lines = wrap(label[lang], 180)
    w = max(90, max(text_w(x, 14) for x in lines) + 36)
    ph = len(lines) * LINE_H + 16
    col = CATS[cat][0]
    B = _seq(nodes, lang, ctx)
    yb = ph + (GAP + B.h if B.h else 0)
    end = LT[lang]["end"]
    ew = text_w(end, 12) + 28
    lw, rw = max(w / 2, B.lw), max(w / 2, B.rw)
    if kind == "forever":
        back = max(w / 2, B.lw) + 18
        lw = back + 4
        total = yb + 16
    else:
        total = yb + GAP + 24

    def draw(out, cx, y):
        out.append(f'<rect x="{cx - w / 2:.1f}" y="{y:.1f}" width="{w:.1f}" height="{ph}" rx="{min(ph / 2, 18):.1f}" '
                   f'fill="{col}" stroke="#1d2733" stroke-opacity="0.25" stroke-width="2"/>')
        _text(out, cx, y + 8, lines, ink_on(col), 14, "bold")
        if B.h:
            _line(out, [(cx, y + ph), (cx, y + ph + GAP)], ctx)
            B.draw(out, cx, y + ph + GAP)
        if kind == "forever":
            _line(out, [(cx, y + yb), (cx, y + yb + 16), (cx - back, y + yb + 16), (cx - back, y + ph + GAP / 2),
                        (cx - 3, y + ph + GAP / 2)], ctx)
        else:
            _line(out, [(cx, y + yb), (cx, y + yb + GAP)], ctx)
            out.append(f'<rect x="{cx - ew / 2:.1f}" y="{y + yb + GAP:.1f}" width="{ew:.1f}" height="24" rx="12" '
                       f'fill="#fff" stroke="{STROKE}" stroke-width="2"/>')
            _text(out, cx, y + yb + GAP + 4, [end], STROKE, 12, "bold")
    return Box(lw, rw, total, draw)


def flow_svg(scripts, lang):
    """Flowchart of a program (lessons.py flow language) as inline SVG."""
    _flow_ids[0] += 1
    ctx = {"marker": f"ah{_flow_ids[0]}"}
    boxes = [_script(s, lang, ctx) for s in scripts]
    pad, sgap = 12, 44
    out, x = [], pad
    for b in boxes:
        cx = x + b.lw
        b.draw(out, cx, pad)
        x = cx + b.rw + sgap
    W = x - sgap + pad
    H = max(b.h for b in boxes) + 2 * pad
    return (f'<svg class="flow" viewBox="0 0 {W:.0f} {H:.0f}" width="{W * VIEW["flow_scale"]:.0f}" height="{H * VIEW["flow_scale"]:.0f}" role="img" '
            f'style="font-family:{html.escape(FLOW_FONT)}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><marker id="{ctx["marker"]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{STROKE}"/></marker></defs>'
            + "".join(out) + "</svg>")


# ---------------------------------------------------------------- learning path

BLOCK_IMAGES = SITE / "blocks"
# BrickCode has no Italian locale, so the Italian pages show the English blocks.
BLOCK_LANG = {"zh": "zh", "en": "en", "it": "en"}


def png_size(f):
    with open(f, "rb") as fh:
        head = fh.read(24)
    return struct.unpack(">II", head[16:24])


def block_img(lang, bid, src, density=2, cls="blk", link=False):
    """<img> of a rendered block picture; src(relative_path) gives the URL to use."""
    lang = BLOCK_LANG[lang]
    f = BLOCK_IMAGES / lang / f"{bid}.png"
    if not f.exists():
        print("missing block picture", lang, bid)
        return ""
    w, h = png_size(f)
    density *= VIEW["density"]
    url = src(f"assets/blocks/{lang}/{bid}.png")
    tag = f'<img class="{cls}" src="{url}" width="{w / density:.0f}" height="{h / density:.0f}" alt="" loading="lazy">'
    return f'<a class="blk-link" href="{url}">{tag}</a>' if link else tag


def cat_chip(lang, cat):
    col = CATS[cat][0]
    return f'<span class="cat" style="background:{col};color:{ink_on(col)}">{html.escape(CATS[cat][1][lang])}</span>'


def lesson_path(lang, lesson):
    return f"{PREFIX[lang]}learn/{lesson['slug']}.html"


def all_lessons():
    return [dict(LESSON0, num=0)] + LESSONS


def lesson_name(lang, lesson):
    return f"{LT[lang]['lesson'].format(n=lesson['num'])} · {lesson['title'][lang]}"


def badge(lang, lesson):
    if lesson["num"] == 0:
        return ""
    if lesson["sim"]:
        return f'<span class="badge sim">{LT[lang]["sim_ok"]}</span>'
    return f'<span class="badge robot">{LT[lang]["robot_needed"]}</span>'


def gloss_html(lang, key):
    """For Chinese readers: meaning of a block whose text stays English in the zh-CN editor."""
    if lang != "zh" or key not in ZH_GLOSS:
        return ""
    en, zh = ZH_GLOSS[key]
    return (f'<p class="gloss"><span class="gloss-label">{ZH_HELP["gloss_label"]}</span> '
            f'<code>{html.escape(en)}</code> → {html.escape(zh)}</p>')


def block_card(lang, key, src):
    b = BLOCKS[key]
    return (f'<div class="newblock"><div class="newblock-img">{block_img(lang, "b-" + key, src)}</div>'
            f'<div><p class="newblock-cat">{cat_chip(lang, b["cat"])}</p><p>{inline(b["desc"][lang])}</p>{gloss_html(lang, key)}</div></div>')


def new_blocks_html(lang, lesson, src):
    lt = LT[lang]
    cards = [block_card(lang, key, src) for key in lesson["new"]]
    return f'<div class="keep"><h2>{lt["new_h"]}</h2><div class="newblocks">{"".join(cards)}</div></div>' if cards else ""


def zh_shot(name, src, cls="zh-shot", density=1):
    f = BLOCK_IMAGES / "zh" / f"{name}.png"
    if not f.exists():
        print("missing block picture zh", name)
        return ""
    w, h = png_size(f)
    return (f'<img class="{cls}" src="{src(f"assets/blocks/zh/{name}.png")}" width="{w / density:.0f}" '
            f'height="{h / density:.0f}" alt="" loading="lazy">')


def zh_help_html(src):
    """Section of lesson 0 for Chinese readers: switching BrickCode to Chinese and reading the English blocks."""
    z = ZH_HELP
    switch = "".join(f"<li>{inline(x)}</li>" for x in z["switch"])
    words = z["words"]
    half = (len(words) + 1) // 2
    rows = []
    for i in range(half):
        cells = []
        for en, zh in (words[i], words[i + half] if i + half < len(words) else ("", "")):
            cells.append(f"<td><code>{html.escape(en)}</code></td><td>{html.escape(zh)}</td>" if en else "<td></td><td></td>")
        rows.append(f"<tr>{''.join(cells)}</tr>")
    examples = []
    for ex in z["examples"]:
        lines = "".join(f"<tr><td><code>{html.escape(a)}</code></td><td>{html.escape(b)}</td></tr>" for a, b in ex["lines"])
        examples.append(f"""<div class="zh-example"><div class="keep"><h3>{html.escape(ex['title'])}</h3>{zh_shot(ex['img'], src, density=2)}</div>
<table class="read-table">{lines}</table></div>""")
    return f"""<div class="zh-help">
<div class="keep"><h2>{z['h']}</h2>
<p>{inline(z['intro'])}</p>
<h3>{z['switch_h']}</h3>
<ol class="steps">{switch}</ol>
<div class="zh-switch">{zh_shot('zh-language-1', src, 'zh-shot zh-menu', density=2)}{zh_shot('zh-language-2', src, 'zh-shot zh-dialog', density=2)}</div></div>
<div class="keep"><h3>{z['words_h']}</h3>
<table class="gloss-table">{''.join(rows)}</table></div>
<div class="keep"><h3>{z['ex_h']}</h3><p>{inline(z['ex_intro'])}</p></div>
{''.join(examples)}
</div>"""


def devices_path(lang):
    return f"{PREFIX[lang]}learn/devices.html"


def devices_body(lang, src, photo):
    """Reference chapter: every device, how it works and its blocks (shared by the web page and the booklet)."""
    d = DEV
    ways = "".join(f'<div class="way"><h3>{name[lang]}</h3><p>{inline(text[lang])}</p></div>' for name, text in d["ways"])
    parts = [f"""<p class="lead">{inline(d['intro'][lang])}</p>
<div class="keep"><h2>{d['ways_h'][lang]}</h2><div class="ways">{ways}</div>
<p class="note">{inline(d['ports_note'][lang])}</p></div>"""]
    for dev in DEVICES:
        ports = ""
        if dev["ports"]:
            chips = "".join(f'<span class="chip">{p}</span>' for p in dev["ports"])
            ports = f'<span class="chips"><span class="chips-label">{d["port_label"][lang]}</span>{chips}</span>'
        how = "".join(f"<li>{inline(x[lang])}</li>" for x in dev["how"])
        cards = [block_card(lang, k, src) for k in dev["blocks"]]
        parts.append(f"""<section class="device" id="{dev['id']}">
<div class="keep"><div class="device-head"><img class="device-photo" src="{photo(dev['img'])}" alt="">
<div><h2>{html.escape(dev['name'][lang])} {ports}</h2><p class="lead">{inline(dev['what'][lang])}</p></div></div>
<h3>{d['how_h'][lang]}</h3><ul class="plain">{how}</ul></div>
<div class="keep"><h3>{d['blocks_h'][lang]}</h3><div class="newblocks">{cards[0]}{''.join(cards[1:2])}</div></div>
<div class="newblocks">{''.join(cards[2:])}</div>
<p class="tip"><strong>{d['tip_h'][lang]}:</strong> {inline(dev['tip'][lang])}</p>
</section>""")
    return "\n".join(parts)


def build_devices(lang):
    path = devices_path(lang)
    src = lambda p: rel(path, p)  # noqa: E731
    photo = lambda n: rel(path, f"assets/img/{n}.png")  # noqa: E731
    body = f"""<article class="wrap lesson devices">
<p class="crumbs"><a href="{rel(path, PREFIX[lang] + 'learn/index.html')}">← {LT[lang]['all_lessons']}</a></p>
<h1>{html.escape(DEV['title'][lang])}</h1>
{devices_body(lang, src, photo)}
</article>"""
    write(path, page(lang, path, f"{DEV['title'][lang]} – {T[lang]['site_title']}", body, "learn"))


def program_html(lang, prog, src, with_code=True, head=""):
    """Flowchart next to the block picture; `head` is kept on the same page as the flowchart."""
    lt = LT[lang]
    code = ""
    if with_code:
        code = (f'<details class="code-block"><summary>{lt["show_js"]}</summary>'
                f'<div class="code-head"><button class="button copy" data-copied="{T[lang]["copied"]}">{T[lang]["copy"]}</button></div>'
                f'<pre class="code"><code>{html.escape(prog["code"])}</code></pre></details>')
    flow = flow_svg(prog['flow'], lang)
    flow = f"<div class=\"program-flow\"><h3>{lt['flow_h']}</h3>{flow}</div>"
    blocks = f"<div class=\"program-blocks\"><h3>{lt['program_h']}</h3>{block_img(lang, prog['id'], src, link=with_code)}</div>"
    if float(re.search(r'viewBox="0 0 ([\d.]+)', flow).group(1)) > 380:
        # stacked: in print the blocks may move to the next page, the heading stays with the flowchart
        return f'<div class="program wide"><div class="keep">{head}{flow}</div>{blocks}</div>{code}'
    return f'<div class="keep">{head}<div class="program">{flow}{blocks}</div></div>{code}'


def lesson_body(lang, lesson, src, with_code=True):
    """Main content of lessons 1–11 (shared by the web page and the booklet)."""
    lt = LT[lang]
    setup = ""
    if lesson.get("setup"):
        setup = f'<div class="callout"><h3>{lt["setup_h"]}</h3><p>{inline(lesson["setup"][lang])}</p></div>'
    progs = [program_html(lang, p, src, with_code, head=f"<h2>{lt['program_h']}</h2>" if i == 0 else "")
             for i, p in enumerate(lesson["programs"])]
    explain = "".join(f"<li>{inline(x[lang])}</li>" for x in lesson["explain"])
    tries = "".join(f"<li>{inline(x[lang])}</li>" for x in lesson["try"])
    return f"""<p class="lead"><strong>{lt['goal_h']}:</strong> {inline(lesson['goal'][lang])}</p>
{setup}
{new_blocks_html(lang, lesson, src)}
{''.join(progs)}
<div class="keep"><h2>{lt['explain_h']}</h2>
<ul class="plain explain">{explain}</ul></div>
<div class="keep"><h2>{lt['try_h']}</h2>
<ol class="steps">{tries}</ol></div>
<div class="challenge"><h3>{lt['challenge_h']}</h3><p>{inline(lesson['challenge'][lang])}</p></div>"""


def lesson0_body(lang, src, editor_src):
    lt = LT[lang]
    z = LESSON0
    editor = "".join(f"<li>{inline(x[lang])}</li>" for x in z["editor"])
    shapes = []
    for keys, name, text in z["shapes"]:
        imgs = "".join(block_img(lang, "b-" + k, src) for k in keys)
        shapes.append(f'<div class="shape"><div class="shape-imgs">{imgs}</div><div><h3>{name[lang]}</h3><p>{inline(text[lang])}</p></div></div>')
    rules = "".join(f"<li>{inline(x[lang])}</li>" for x in z["rules"])
    field_imgs = "".join(block_img(lang, "b-" + k, src) for k in z["fields_blocks"])
    fields = "".join(f"<li>{inline(x[lang])}</li>" for x in z["fields"])
    cats = "".join(f'<li>{cat_chip(lang, c)} {html.escape(CATS[c][2][lang])}</li>' for c in CAT_ORDER)
    flow_items = "".join(f"<li>{inline(x[lang])}</li>" for x in z["flow_items"])
    editor_img = ""
    f = BLOCK_IMAGES / BLOCK_LANG[lang] / "editor.png"
    if f.exists():
        editor_img = f'<img class="editor-shot" src="{editor_src}" alt="">'
    return f"""<p class="lead"><strong>{lt['goal_h']}:</strong> {inline(z['goal'][lang])}</p>
<p>{inline(z['intro'][lang])}</p>
<h2>{z['editor_h'][lang]}</h2>
{editor_img}
<ol class="steps">{editor}</ol>
{zh_help_html(src) if lang == "zh" else ""}
<h2>{z['shapes_h'][lang]}</h2>
<p>{inline(z['shapes_intro'][lang])}</p>
<div class="shapes">{''.join(shapes)}</div>
<h2>{z['rules_h'][lang]}</h2>
<ul class="plain">{rules}</ul>
<h2>{z['fields_h'][lang]}</h2>
<div class="field-imgs">{field_imgs}</div>
<ul class="plain">{fields}</ul>
<h2>{z['colours_h'][lang]}</h2>
<p>{inline(z['colours_intro'][lang])}</p>
<ul class="cats">{cats}</ul>
<h2>{z['flow_h'][lang]}</h2>
<p>{inline(z['flow_intro'][lang])}</p>
<div class="flow-legend"><div>{flow_svg(z['flow_example'], lang)}</div><ul class="plain">{flow_items}</ul></div>
<div class="keep"><h2>{z['test_h'][lang]}</h2>
<p class="tip">{inline(z['test'][lang])}</p></div>"""


def lesson_links(lang, path, nums):
    by_num = {x["num"]: x for x in all_lessons()}
    return "".join(f'<a class="lesson-chip" href="{rel(path, lesson_path(lang, by_num[n]))}">{html.escape(lesson_name(lang, by_num[n]))}</a>'
                   for n in nums)


def build_learn_index(lang):
    lt = LT[lang]
    path = PREFIX[lang] + "learn/index.html"
    cards = []
    for x in all_lessons():
        chips = "".join(cat_chip(lang, c) for c in dict.fromkeys(BLOCKS[k]["cat"] for k in x.get("new", [])))
        cards.append(f"""<a class="lesson-card" href="{rel(path, lesson_path(lang, x))}">
<span class="lesson-num">{x['num']}</span>
<div><h3>{html.escape(x['title'][lang])}</h3><p>{inline(x['goal'][lang])}</p><p class="lesson-meta">{chips}{badge(lang, x)}</p></div></a>""")
    cards.append(f"""<a class="lesson-card" href="{rel(path, devices_path(lang))}">
<span class="lesson-num dev-num">⚙</span>
<div><h3>{html.escape(DEV['title'][lang])}</h3><p>{inline(DEV['card_text'][lang])}</p></div></a>""")
    body = f"""<article class="wrap learn">
<h1>{lt['learn_h']}</h1>
<p class="lead">{inline(lt['learn_intro'])}</p>
<div class="lesson-list">{''.join(cards)}</div>
</article>"""
    write(path, page(lang, path, f"{lt['learn_h']} – {T[lang]['site_title']}", body, "learn"))


def build_lesson(lang, index, projects):
    lt = LT[lang]
    lessons = all_lessons()
    lesson = lessons[index]
    path = lesson_path(lang, lesson)
    src = lambda p: rel(path, p)  # noqa: E731
    if lesson["num"] == 0:
        content = lesson0_body(lang, src, src(f"assets/blocks/{BLOCK_LANG[lang]}/editor.png"))
        used = ""
    else:
        content = lesson_body(lang, lesson, src)
        by_num = {p["num"]: p for p in projects}
        links = "".join(f'<a class="lesson-chip" href="{rel(path, project_path(lang, by_num[n]))}">{n} {html.escape(PROJECT_TITLES[lang][n])}</a>'
                        for n in lesson_projects(lesson["num"]))
        used = f'<h2>{lt["used_in_h"]}</h2><p class="chip-links">{links}</p>' if links else ""
    prev_link = next_link = "<span></span>"
    if index > 0:
        q = lessons[index - 1]
        prev_link = f'<a href="{rel(path, lesson_path(lang, q))}">← {html.escape(lesson_name(lang, q))}</a>'
    if index < len(lessons) - 1:
        q = lessons[index + 1]
        next_link = f'<a href="{rel(path, lesson_path(lang, q))}">{html.escape(lesson_name(lang, q))} →</a>'
    body = f"""<article class="wrap lesson">
<p class="crumbs"><a href="{rel(path, PREFIX[lang] + 'learn/index.html')}">← {lt['all_lessons']}</a></p>
<h1><span class="lesson-num">{lesson['num']}</span> {html.escape(lesson['title'][lang])} {badge(lang, lesson)}</h1>
{content}
{used}
<nav class="pager">{prev_link}{next_link}</nav>
</article>"""
    write(path, page(lang, path, f"{lesson_name(lang, lesson)} – {T[lang]['site_title']}", body, "learn"))


def section_learn(lang, path):
    lt = LT[lang]
    links = lesson_links(lang, path, [x["num"] for x in all_lessons()])
    links += f'<a class="lesson-chip" href="{rel(path, devices_path(lang))}">⚙ {html.escape(DEV["title"][lang])}</a>'
    return f"""<section id="learn" class="wrap">
<h2>{lt['learn_h']}</h2>
<p>{inline(lt['home_learn_text'])}</p>
<p class="chip-links">{links}</p>
<p><a class="button primary" href="{rel(path, PREFIX[lang] + 'learn/00-blocks.html')}">{lt['learn_btn']}</a></p>
</section>"""


# ---------------------------------------------------------------- printable booklet

def build_print(lang, projects):
    t = T[lang]
    path = f"print/booklet-{lang}.html"
    url = SITE_URL + PREFIX[lang]
    img = lambda n: (SITE / "../guide/images" / (n + ".png")).resolve().as_uri()
    items = "".join(f'<div class="item"><img src="{img(i)}" alt=""><div><h3>{n}</h3><p>{inline(x)}</p></div></div>' for i, n, x in t["items"])
    need = "".join(f"<li>{inline(n)}</li>" for n in t["need"])
    how = '<div class="how-arrow">→</div>'.join(
        f'<div class="how-step s{i}"><div class="how-verb">{v}</div><div class="how-who">{w}</div><p>{inline(x)}</p></div>'
        for i, (v, w, x) in enumerate(t["how"]))
    brick = "".join(f"<li>{inline(b)}</li>" for b in t["brick"])
    tries = "".join(f"<p>{inline(x)}</p>" for x in t["try"])
    start = "".join(f"<li>{inline(s)}</li>" for s in t["start"])
    tips = "".join(f"<li>{inline(x)}</li>" for x in t["tips"])

    lt = LT[lang]
    src = lambda u: (SITE / "blocks" / u.split("assets/blocks/", 1)[1]).resolve().as_uri()  # noqa: E731
    VIEW.update(flow_scale=0.85, density=1.3)
    learn = [f"""<section class="sheet lesson lesson0">
  <h2>{lt['learn_h']}</h2>
  <p class="lead">{inline(lt['learn_intro'])}</p>
  <p class="note">{inline(lt['print_learn_intro'])}</p>
  <div class="lesson-title"><h2><span class="lesson-num">0</span> {html.escape(LESSON0['title'][lang])}</h2>{qr_svg(SITE_URL + lesson_path(lang, all_lessons()[0]), 'qr qr-small')}</div>
  {lesson0_body(lang, src, src(f'assets/blocks/{BLOCK_LANG[lang]}/editor.png'))}
</section>"""]
    for x in LESSONS:
        learn.append(f"""<section class="sheet lesson">
  <div class="lesson-title"><h2><span class="lesson-num">{x['num']}</span> {html.escape(x['title'][lang])} {badge(lang, x)}</h2>{qr_svg(SITE_URL + lesson_path(lang, x), 'qr qr-small')}</div>
  {lesson_body(lang, x, src, with_code=False)}
</section>""")
    devices = f"""<section class="sheet devices">
  <div class="lesson-title"><h2>{html.escape(DEV['title'][lang])}</h2>{qr_svg(SITE_URL + devices_path(lang), 'qr qr-small')}</div>
  {devices_body(lang, src, img)}
</section>"""
    VIEW.update(flow_scale=1.3, density=1.0)
    learn = "\n".join(learn)
    css = (SITE / "print.css").resolve().as_uri()
    doc = f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}"><head><meta charset="utf-8"><title>{t['site_title']}</title>
<link rel="stylesheet" href="{css}"></head>
<body class="lang-{lang}">
<section class="sheet cover">
  <p class="cover-sub">{t['subtitle']}</p>
  <h1>{t['site_title']}</h1>
  <img class="cover-img" src="{img('kit-overview')}" alt="">
  <p class="cover-intro">{inline(t['print_intro'])}</p>
  <div class="cover-qr">{qr_svg(url)}<div><p class="qr-caption">{t['qr_caption']}</p><p class="url">{url}</p></div></div>
</section>
<section class="sheet">
  <h2>{t['box_h']}</h2>
  <div class="items">{items}</div>
  <p class="note">{inline(t['cables'])}</p>
  <div class="callout"><h3>{t['need_h']}</h3><ul>{need}</ul></div>
  <h2>{t['how_h']}</h2>
  <p class="lead">{inline(t['how_intro'])}</p>
  <div class="how">{how}</div>
  <p class="example">{inline(t['how_example'])}</p>
</section>
<section class="sheet">
  <h2>{t['ports_h']}</h2>
  <p>{inline(t['ports_intro'])}</p>
  {ports_table(lang)}
  <h2>{t['brick_h']}</h2>
  <ul class="plain">{brick}</ul>
  <h2>{t['try_h']}</h2>
  {tries}
</section>
<section class="sheet">
  <h2>{t['start_h']}</h2>
  <ol class="steps">{start}</ol>
  <p class="tip">{inline(t['big_text'])}</p>
  <p class="tip">{inline(t['use_example'])}</p>
  <h2>{t['tips_h']}</h2>
  <ul class="plain">{tips}</ul>
</section>
{learn}
{devices}
<section class="sheet back">
  <h2>{t['back_h']}</h2>
  <p>{inline(t['back_text'])}</p>
  <div class="back-qr">{qr_svg(url)}<p class="url">{url}</p></div>
  <p class="fine">{inline(t['footer'])}</p>
</section>
</body></html>
"""
    PRINT_BUILD.mkdir(parents=True, exist_ok=True)
    out = PRINT_BUILD / f"booklet-{lang}.html"
    out.write_text(doc, encoding="utf-8")
    return out


def print_pdf(html_file, lang):
    pdf = OUT / "print" / f"vicky-robot-kit-{lang}.pdf"
    pdf.parent.mkdir(parents=True, exist_ok=True)
    # Headless Edge occasionally hangs on exit; a fresh profile and one retry make it reliable
    for attempt in range(2):
        profile = PRINT_BUILD / f"edge-profile-{lang}-{attempt}"
        shutil.rmtree(profile, ignore_errors=True)
        try:
            subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={profile}",
                            "--no-pdf-header-footer", "--no-first-run", f"--print-to-pdf={pdf}",
                            html_file.as_uri()],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
            break
        except subprocess.TimeoutExpired:
            if pdf.exists() and pdf.stat().st_mtime > html_file.stat().st_mtime:
                break
            if attempt == 1:
                raise
    print("PDF", pdf.relative_to(ROOT), pdf.stat().st_size, "bytes")


# ---------------------------------------------------------------- main

def main():
    projects = load_projects()
    for sub in ["assets", "projects", "learn", "en", "it", "guide.html", "index.html"]:
        target = OUT / sub
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
    (OUT / "assets/img").mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "guide/images").glob("*.png"):
        shutil.copy2(f, OUT / "assets/img" / f.name)
    if BLOCK_IMAGES.exists():
        shutil.copytree(BLOCK_IMAGES, OUT / "assets/blocks")
    shutil.copy2(SITE / "style.css", OUT / "assets/style.css")
    shutil.copy2(SITE / "site.js", OUT / "assets/site.js")
    write(".nojekyll", "")

    for lang in LANGS:
        build_home(lang, projects)
        build_guide(lang, projects)
        build_learn_index(lang)
        build_devices(lang)
        for i in range(len(all_lessons())):
            build_lesson(lang, i, projects)
        for i in range(len(projects)):
            build_project(lang, projects, i)
        booklet = build_print(lang, projects)
        if "--pdf" in sys.argv:
            print_pdf(booklet, lang)
    print("site written to", OUT)


if __name__ == "__main__":
    main()
