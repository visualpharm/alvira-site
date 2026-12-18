"""Refresh the project screenshots in site/shots/<slug>.webp from board.json.

Every card with "shot" takes its frame from one of two sources, both on invented data:
- "shot_file": a product screen the product's own repo already publishes (path relative to ~/projects);
- "shot_url": a public demo/sample page, captured at the 16in laptop window (1025x640 CSS px) at 2x,
  optionally after clicking the link "shot_click" (a demo that is entered from a menu), with "shot_hide" CSS selectors (floating widgets) hidden in the page before capture.
The frame is cropped from the top to 16:10 and saved as 1280x800 WebP. Provenance goes to site/shots/screenshots.json.

    uv run --with playwright --with pillow python scripts/shots.py
"""
import datetime
import io
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "shots"
PROJECTS = Path.home() / "projects"
WINDOW = (1025, 640)
SIZE = (1280, 800)


def fit(img):
    """Crop from the top to 16:10, then scale to SIZE."""
    img = img.convert("RGB")
    w, h = img.size
    if w / h > 1.6:
        nw = round(h * 1.6)
        img = img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        img = img.crop((0, 0, w, round(w / 1.6)))
    return img.resize(SIZE, Image.LANCZOS)


def capture(page, c):
    page.goto(c["shot_url"], wait_until="networkidle", timeout=90000)
    if c.get("shot_click"):
        page.get_by_text(c["shot_click"]).first.click()
        page.wait_for_load_state("networkidle")
    hide = c.get("shot_hide")
    if hide:
        page.add_style_tag(content=f'{", ".join(hide)} {{ display: none !important; }}')
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(4000)
    return Image.open(io.BytesIO(page.screenshot()))


def main():
    cards = [c for g in json.loads((ROOT / "board.json").read_text())["groups"] for c in g["cards"] if c.get("shot")]
    OUT.mkdir(parents=True, exist_ok=True)
    manifest, today = {}, datetime.date.today().isoformat()
    browser = page = None
    for c in cards:
        name = f'{c["shot"]}.webp'
        if c.get("shot_file"):
            img = Image.open(PROJECTS / c["shot_file"])
            manifest[name] = {"source": f'~/projects/{c["shot_file"]}', "size": f"{img.width}x{img.height}"}
        else:
            if page is None:
                from playwright.sync_api import sync_playwright
                pw = sync_playwright().start()
                browser = pw.chromium.launch()
                page = browser.new_context(
                    locale="es-AR", viewport=dict(zip(("width", "height"), WINDOW)),
                    device_scale_factor=2, reduced_motion="reduce",
                ).new_page()
            img = capture(page, c)
            manifest[name] = {"source": c["shot_url"], "window": "16in, %dx%d CSS px @2x" % WINDOW}
            if c.get("shot_click"):
                manifest[name]["clicked"] = c["shot_click"]
            if c.get("shot_hide"):
                manifest[name]["hidden"] = c["shot_hide"]
        fit(img).save(OUT / name, "WEBP", quality=84, method=6)
        manifest[name]["captured"] = today
        print(OUT / name)
    if browser:
        browser.close()
        pw.stop()
    (OUT / "screenshots.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    sys.exit(main())
