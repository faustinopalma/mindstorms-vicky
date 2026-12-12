"""Renders the block pictures used by the learning path and the project pages.

Usage (from the repository root, global Python with Playwright and Microsoft Edge):
    python site\\render_blocks.py                 # every language, every picture
    python site\\render_blocks.py en --only L01   # one language, ids starting with L01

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
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arialbd.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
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
    for n, cx, cy in spots:
        r = 17
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(230, 40, 60), outline="white", width=3)
        draw.text((cx, cy), str(n), fill="white", font=font, anchor="mm")
    img.save(path)


def render_lang(pw, lang, only):
    profile = WORK / f"profile-{lang}"
    shutil.rmtree(profile, ignore_errors=True)
    ctx = pw.chromium.launch_persistent_context(str(profile), channel="msedge", headless=False,
                                                viewport={"width": 1400, "height": 860})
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
        if not only or "editor".startswith(only) or only.startswith("editor"):
            annotate_editor(page, lang, out / "editor.png")
            print(lang, "editor.png")
        for item in RENDER:
            if only and not item["id"].startswith(only):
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
    only = ""
    if "--only" in args:
        i = args.index("--only")
        only = args[i + 1]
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
