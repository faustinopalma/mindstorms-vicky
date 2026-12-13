"""Renders the block pictures used by the learning path and the project pages.

Usage (from the repository root, global Python with Playwright and Microsoft Edge):
    python site\\render_blocks.py                 # every language, every picture
    python site\\render_blocks.py en --only l01,b-tank   # one language, ids starting with l01 or b-tank

For each language the script opens brickcode.org in Edge with a fresh profile, creates a project,
adds the extension of this repository, converts every snippet of lessons.RENDER from JavaScript to
blocks and saves the picture as site/blocks/<lang>/<id>.png. It also saves an annotated screenshot
of the editor (editor.png).
"""

import base64
import io
import shutil
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
from lessons import RENDER  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "blocks"
WORK = ROOT / "site" / "_render"
# BrickCode has no Italian locale; the Italian pages reuse the English pictures.
URL_LANG = {"zh": "zh-CN", "en": "en"}
EXTENSION = "https://github.com/faustinopalma/mindstorms-vicky"

EXPORT_JS = """async ({mode, index, find, density}) => {
  const Blockly = pxt.blocks.requireBlockly();
  const PB = pxt.blocks.requirePxtBlockly();
  const ws = Blockly.getMainWorkspace();
  const tops = ws.getTopBlocks(true);
  const onStart = tops.find(b => b.type == 'pxt-on-start');
  const disposeAllBut = keep => ws.getTopBlocks(false).forEach(b => { if (b !== keep) b.dispose(false); });
  if (find) {
    const target = ws.getAllBlocks(false).find(b => b.type == find);
    if (!target) return 'ERROR ' + ws.getAllBlocks(true).map(b => b.type).join(',');
    target.unplug(true);
    disposeAllBut(target);
  } else if (mode == 'stmt' || mode == 'value') {
    let stmt = onStart && onStart.getInputTargetBlock('HANDLER');
    for (let i = 0; i < index && stmt; i++) stmt = stmt.getNextBlock();
    let target = stmt;
    if (mode == 'value' && stmt) target = stmt.getChildren(true).find(c => !c.isShadow() && c.outputConnection);
    if (!target) return 'ERROR ' + ws.getAllBlocks(true).map(b => b.type).join(',');
    target.unplug(true);
    disposeAllBut(target);
  } else if (mode == 'hat') {
    if (onStart) onStart.dispose(false);
  } else if (mode == 'onstart') {
    const first = onStart.getInputTargetBlock('HANDLER');
    if (first) first.dispose(false);
    disposeAllBut(onStart);
  }
  // Scripts in reading order: on start first, then rows no wider than maxRow
  const blocks = ws.getTopBlocks(true).sort((a, b) => (b.type == 'pxt-on-start') - (a.type == 'pxt-on-start'));
  const maxRow = 760, gap = 40;
  let x = 0, y = 0, rowH = 0;
  for (const b of blocks) {
    const size = b.getHeightWidth();
    if (x > 0 && x + size.width > maxRow) { x = 0; y += rowH + gap; rowH = 0; }
    const xy = b.getRelativeToSurfaceXY();
    b.moveBy(x - xy.x, y - xy.y);
    x += size.width + gap;
    rowH = Math.max(rowH, size.height);
  }
  if (!ws.getTopBlocks(false).length) return 'ERROR no blocks left';
  const png = await PB.toPngAsync(ws, density);
  ws.clear();
  return png;
}"""


def on_white(png):
    img = Image.open(io.BytesIO(png)).convert("RGBA")
    bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
    bg.alpha_composite(img)
    buf = io.BytesIO()
    bg.convert("RGB").quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(buf, "PNG", optimize=True)
    return buf.getvalue()


def strip_comments(code):
    return "\n".join(l for l in code.splitlines() if not l.strip().startswith("//")).strip() + "\n"


def wait_editor(page):
    page.wait_for_selector(".blocklyTreeRow", timeout=120000)
    time.sleep(2)


def set_code(page, src, slow=0):
    page.evaluate("() => document.querySelector('.javascript-menuitem').click()")
    page.wait_for_function("() => window.monaco && monaco.editor.getModels().some(m => m.uri.path.endsWith('main.ts'))",
                           timeout=60000)
    page.evaluate("src => monaco.editor.getModels().find(m => m.uri.path.endsWith('main.ts')).setValue(src)", src)
    time.sleep(1.5 + 2 * slow)
    page.evaluate("() => document.querySelector('.blocks-menuitem').click()")
    time.sleep(0.5)
    deadline = time.time() + 30
    while time.time() < deadline:
        state = page.evaluate("""() => {
            if (Array.from(document.querySelectorAll('[role=dialog]')).some(d => d.offsetParent && /JavaScript/.test(d.innerText)
                && d.querySelector('button'))) return 'error';
            const ws = pxt.blocks.requireBlockly().getMainWorkspace();
            return document.querySelector('.blocks-menuitem.active') && ws && ws.getTopBlocks(false).length ? 'ok' : 'wait';
        }""")
        if state != "wait":
            break
        time.sleep(0.3)
    time.sleep(slow * 2)
    if state == "error":
        # Leave the dialog: go back to the blocks of the previous snippet
        page.evaluate("""() => { const d = Array.from(document.querySelectorAll('[role=dialog]')).find(d => d.offsetParent);
            d.querySelector('button').click(); }""")
        time.sleep(2)
        return False
    time.sleep(1.5)
    return True


def setup(page, lang):
    page.goto(f"https://brickcode.org/?lang={URL_LANG[lang]}", wait_until="domcontentloaded")
    page.wait_for_selector(".newprojectcard", timeout=120000)
    time.sleep(2)
    page.click(".newprojectcard")
    page.fill("#projectNameInput", "vicky")
    page.click("[role=dialog] button.approve")
    wait_editor(page)
    page.evaluate("() => document.querySelector('.blocklyTreeRow[data-ns=addpackage]').click()")
    search = page.locator("[role=dialog] input").first
    search.wait_for(timeout=60000)
    search.fill(EXTENSION)
    search.press("Enter")
    page.wait_for_function("""() => Array.from(document.querySelectorAll('[role=dialog] *')).some(e =>
        e.children.length == 0 && e.textContent.trim() == 'nxt-ultrasonic' && e.getBoundingClientRect().width > 0)""", timeout=60000)
    time.sleep(1)
    box = page.evaluate("""() => { const e = Array.from(document.querySelectorAll('[role=dialog] *')).find(e =>
        e.children.length == 0 && e.textContent.trim() == 'nxt-ultrasonic' && e.getBoundingClientRect().width > 0);
        const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; }""")
    page.mouse.click(box[0], box[1] + 40)
    page.wait_for_function("() => Array.from(document.querySelectorAll('.blocklyTreeRow')).some(r => r.innerText.trim().endsWith('NXT'))",
                           timeout=120000)
    time.sleep(2)


def scale_of(page):
    return page.evaluate("() => window.devicePixelRatio")


def numbered(img, spots, s):
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arialbd.ttf", int(22 * s))
    except OSError:
        font = ImageFont.load_default()
    r = 17 * s
    for n, cx, cy in spots:
        cx, cy = cx * s, cy * s
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(230, 40, 60), outline="white", width=int(3 * s))
        draw.text((cx, cy), str(n), fill="white", font=font, anchor="mm")


def frame(img, box, s):
    x0, y0, x1, y1 = (v * s for v in box)
    ImageDraw.Draw(img).rounded_rectangle([x0, y0, x1, y1], radius=int(6 * s), outline=(230, 40, 60), width=int(3 * s))


def annotate_editor(page, lang, path):
    """Screenshot of the editor with numbered markers on its main parts."""
    set_code(page, "brick.showLargeString(\"Hello\", 1)\nmusic.playTone(Note.C, music.beat(BeatFraction.Whole))\n")
    page.mouse.click(5, 300)
    try:
        page.frame_locator("#simulators iframe").first.locator("svg").first.wait_for(timeout=30000)
    except Exception:
        pass
    time.sleep(6)
    boxes = page.evaluate("""() => {
        const r = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect();
                         return [b.x, b.y, b.width, b.height]; };
        return [r('#simulator .simframe, #boardview, .simPanel'), r('.blocklyToolbox, .blocklyToolboxDiv'),
                r('.blocklyMainBackground'), r('.download-button'), r('.blocks-menuitem')];
    }""")
    page.screenshot(path=str(path))
    img = Image.open(path).convert("RGB")
    spots = []
    for i, b in enumerate(boxes):
        if not b:
            continue
        x, y, w, h = b
        if i == 0:      # simulator: upper middle
            cx, cy = x + w / 2, y + 40
        elif i == 1:    # toolbox: next to the first categories
            cx, cy = x + w - 24, y + 150
        elif i == 2:    # workspace: in the empty area right of the program
            tb = boxes[1] or [380, 65, 165, 0]
            cx, cy = tb[0] + tb[2] + 430, tb[1] + 60
        elif i == 3:    # download button: right end
            cx, cy = x + w - 20, y + h / 2
        else:           # Blocks / JavaScript switch
            cx, cy = x + w + 4, y + h / 2
        spots.append((i + 1, cx, cy))
    numbered(img, spots, scale_of(page))
    img.save(path)


GEAR = "Array.from(document.querySelectorAll('i.icon')).find(i => /setting/.test(i.className) && i.offsetParent).closest('button, .item')"
ZH_LEAF = ("Array.from(document.querySelectorAll('*')).find(e => e.children.length == 0 "
           "&& /^(中文\\s*[(（]简体[)）]|Chinese \\(Simplified\\))$/.test(e.textContent.trim()) && e.getBoundingClientRect().width > 0)")
RECT = "const r = e => { const b = e.getBoundingClientRect(); return [b.x, b.y, b.right, b.bottom]; };"


def zh_example_shots(page, out):
    """Two lesson programs in the Chinese editor, with the toolbox."""
    from lessons import LESSONS
    progs = {p["id"]: p for x in LESSONS for p in x["programs"]}
    for name, pid in [("zh-example-1", "l07"), ("zh-example-2", "l08")]:
        set_code(page, strip_comments(progs[pid]["code"]))
        page.evaluate("""() => { const ws = pxt.blocks.requireBlockly().getMainWorkspace();
            ws.getTopBlocks(true).forEach(b => { const xy = b.getRelativeToSurfaceXY(); b.moveBy(20 - xy.x, 20 - xy.y); });
            ws.scroll(0, 0); }""")
        page.mouse.click(5, 300)
        time.sleep(2)
        box = page.evaluate("""() => {
            const r = e => e.getBoundingClientRect();
            const tb = r(document.querySelector('.blocklyToolbox, .blocklyToolboxDiv'));
            const ws = r(document.querySelector('.blocklyMainBackground'));
            const bl = Array.from(document.querySelectorAll('.blocklyBlockCanvas > g')).map(r);
            const right = Math.max(...bl.map(b => b.right)), bottom = Math.max(...bl.map(b => b.bottom));
            return [tb.x, tb.y, Math.min(ws.right, right + 40), Math.min(ws.bottom, Math.max(bottom + 30, tb.y + 420))];
        }""")
        x0, y0, x1, y1 = box
        page.screenshot(path=str(out / f"{name}.png"), clip={"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0})
        print("zh", name)


def language_shots(page, out):
    """From the English editor: the settings menu with Language, then the language list with 简体中文."""
    s = scale_of(page)
    page.evaluate(f"() => {GEAR}.click()")
    time.sleep(1.5)
    info = page.evaluate(f"""() => {{ {RECT}
        const items = Array.from(document.querySelectorAll('.common-menu-dropdown-item')).filter(e => e.offsetParent);
        const lang = items.find(i => /^(Language|语言)$/.test(i.innerText.trim()));
        const boxes = items.map(r);
        return {{gear: r({GEAR}), lang: r(lang),
                 menu: [Math.min(...boxes.map(b => b[0])), Math.min(...boxes.map(b => b[1])),
                        Math.max(...boxes.map(b => b[2])), Math.max(...boxes.map(b => b[3]))]}}; }}""")
    f = out / "zh-language-1.png"
    page.screenshot(path=str(f))
    img = Image.open(f).convert("RGB")
    frame(img, info["gear"], s)
    frame(img, info["lang"], s)
    numbered(img, [(1, (info["gear"][0] + info["gear"][2]) / 2, info["gear"][3] + 22),
                   (2, info["lang"][0] - 22, (info["lang"][1] + info["lang"][3]) / 2)], s)
    m = info["menu"]
    img.crop((int((m[0] - 50) * s), 0, int(min(info["gear"][2] + 4, img.width / s) * s), int((m[3] + 10) * s))).save(f)
    print("zh zh-language-1")
    page.evaluate("() => Array.from(document.querySelectorAll('.common-menu-dropdown-item')).find(i => /^(Language|语言)$/.test(i.innerText.trim())).click()")
    page.wait_for_function(f"() => !!({ZH_LEAF})", timeout=30000)
    page.mouse.move(1395, 855)
    time.sleep(1.5)
    info = page.evaluate(f"""() => {{ {RECT}
        const zh = {ZH_LEAF};
        let card = zh; while (card.parentElement && card.getBoundingClientRect().width < 200) card = card.parentElement;
        while (card.parentElement && card.getBoundingClientRect().height < 60) card = card.parentElement;
        const dlg = zh.closest('.modal, [role=dialog]') || card.parentElement.parentElement;
        return {{zh: r(card), dlg: r(dlg)}}; }}""")
    f = out / "zh-language-2.png"
    page.screenshot(path=str(f))
    img = Image.open(f).convert("RGB")
    frame(img, [v + d for v, d in zip(info["zh"], (-3, -3, 3, 3))], s)
    numbered(img, [(3, info["zh"][0] - 4, info["zh"][1] - 4)], s)
    d = info["dlg"]
    img.crop((int(d[0] * s), int(d[1] * s), int(d[2] * s), int(d[3] * s))).save(f)
    print("zh zh-language-2")
    page.keyboard.press("Escape")
    time.sleep(1)


def render_lang(pw, lang, only):
    profile = WORK / f"profile-{lang}"
    shutil.rmtree(profile, ignore_errors=True)
    ctx = pw.chromium.launch_persistent_context(str(profile), channel="msedge", headless=False,
                                                viewport={"width": 1400, "height": 860}, device_scale_factor=2)
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    out = OUT / lang
    out.mkdir(parents=True, exist_ok=True)
    failed = []
    try:
        try:
            setup(page, lang)
        except Exception:
            page.screenshot(path=str(WORK / f"setup-failed-{lang}.png"))
            raise
        if not only or "editor" in only:
            annotate_editor(page, lang, out / "editor.png")
            print(lang, "editor.png")
        if not only or any(o.startswith("zh-") for o in only):
            if lang == "zh":
                zh_example_shots(page, out)
            else:
                language_shots(page, OUT / "zh")
        for item in RENDER:
            if only and not item["id"].startswith(tuple(only)):
                continue
            uri = "ERROR not converted"
            for attempt in range(3):
                if not set_code(page, strip_comments(item["code"]), slow=attempt):
                    continue
                uri = page.evaluate(EXPORT_JS, {"mode": item.get("mode", "program"), "index": item.get("index", 0),
                                                "find": item.get("find", ""), "density": item.get("density", 2)})
                if not uri.startswith("ERROR") and len(uri) > 400:
                    break
                uri = "ERROR " + (uri if uri.startswith("ERROR") else "empty image")
            if uri.startswith("ERROR"):
                failed.append(item["id"])
                print(lang, item["id"], uri)
                continue
            data = on_white(base64.b64decode(uri.split(",", 1)[1]))
            (out / f"{item['id']}.png").write_bytes(data)
            print(lang, item["id"], len(data))
    finally:
        ctx.close()
    return failed


def main():
    args = [a for a in sys.argv[1:]]
    only = []
    if "--only" in args:
        i = args.index("--only")
        only = args[i + 1].split(",")
        del args[i:i + 2]
    langs = args or ["zh", "en"]
    failed = {}
    with sync_playwright() as pw:
        for lang in langs:
            failed[lang] = render_lang(pw, lang, only)
    shutil.rmtree(WORK, ignore_errors=True)
    for lang, ids in failed.items():
        if ids:
            print("not converted to blocks:", lang, ", ".join(ids))


if __name__ == "__main__":
    main()
