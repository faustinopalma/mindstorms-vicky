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
import subprocess
import sys
from pathlib import Path

import markdown
import segno

sys.path.insert(0, str(Path(__file__).parent))
from content import (EXT_URL, GUIDE_MD, HTML_LANG, LANG_NAMES, LANGS, PORT_NAMES, PREFIX,  # noqa: E402
                     PROJECT_IMAGE, PROJECT_TITLES, REPO_URL, SITE_URL, T)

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
        return f'<a{cls} href="{href}">{t[key]}</a>'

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
    <p class="hero-buttons"><a class="button primary" href="#start">{t['start_h']}</a><a class="button" href="#projects">{t['projects_h']}</a></p>
  </div>
  <img class="hero-img" src="{rel(path, 'assets/img/kit-overview.png')}" alt="">
</div>
</section>
{section_box(lang, path)}
{section_how(lang)}
{section_ports(lang)}
{section_try(lang)}
{section_start(lang)}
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
<div class="code-head"><h2>{t['code_h']} · {p['file']}</h2>
<button class="button copy" data-copied="{t['copied']}">{t['copy']}</button>
<a class="button" href="{BLOB}examples/{p['file']}">{t['github']}</a></div>
<pre class="code"><code>{html.escape(p['code'])}</code></pre>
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

    def card(p):
        tab = p["table"][lang]
        chips = "".join(f'<span class="chip">{x}</span>' for x in ports_list(tab["ports"]))
        return f"""<div class="pcard"><div class="pcard-text"><div class="card-head"><span class="num">{p['num']}</span><h3>{PROJECT_TITLES[lang][p['num']]}</h3>{stars(tab['level'])}</div>
<p>{inline(tab['summary'])}</p><div class="chips"><span class="chips-label">{t['ports_label']}</span>{chips}</div></div>
{qr_svg(SITE_URL + project_path(lang, p), 'qr qr-small')}</div>"""

    first = "".join(card(p) for p in projects if p["num"] <= "07")
    more = "".join(card(p) for p in projects if p["num"] > "07")
    css = (SITE / "print.css").resolve().as_uri()
    doc = f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}"><head><meta charset="utf-8"><title>{t['site_title']}</title>
<link rel="stylesheet" href="{css}"></head>
<body class="lang-{lang}">
<section class="sheet cover">
  <p class="cover-sub">{t['subtitle']}</p>
  <h1>{t['site_title']}</h1>
  <img class="cover-img" src="{img('kit-overview')}" alt="">
  <p class="cover-intro">{inline(t['intro'])}</p>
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
<section class="sheet">
  <h2>{t['projects_h']}</h2>
  <p>{inline(t['print_projects_note'])}</p>
  <h3 class="group">{t['first_h']}</h3>
  <p>{inline(t['first_intro'])}</p>
  <div class="pcards">{first}</div>
</section>
<section class="sheet">
  <h3 class="group">{t['more_h']}</h3>
  <p>{inline(t['more_intro'])}</p>
  <div class="pcards">{more}</div>
</section>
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
    for sub in ["assets", "projects", "en", "it", "guide.html", "index.html"]:
        target = OUT / sub
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
    (OUT / "assets/img").mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "guide/images").glob("*.png"):
        shutil.copy2(f, OUT / "assets/img" / f.name)
    shutil.copy2(SITE / "style.css", OUT / "assets/style.css")
    shutil.copy2(SITE / "site.js", OUT / "assets/site.js")
    write(".nojekyll", "")

    for lang in LANGS:
        build_home(lang, projects)
        build_guide(lang, projects)
        for i in range(len(projects)):
            build_project(lang, projects, i)
        booklet = build_print(lang, projects)
        if "--pdf" in sys.argv:
            print_pdf(booklet, lang)
    print("site written to", OUT)


if __name__ == "__main__":
    main()
