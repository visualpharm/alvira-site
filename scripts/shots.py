"""Capture live screenshots of the projects in board.json into site/shots/<slug>.webp."""
import io
import json
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "shots"


def main():
    cards = [c for g in json.loads((ROOT / "board.json").read_text())["groups"] for c in g["cards"] if c.get("shot")]
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for c in cards:
            ctx = b.new_context(locale="es-AR", viewport={"width": 1280, "height": 800}, device_scale_factor=1)
            pg = ctx.new_page()
            pg.goto(c.get("shot_url") or c["url"], wait_until="load", timeout=60000)
            pg.wait_for_timeout(4000)
            f = OUT / f'{c["shot"]}.webp'
            Image.open(io.BytesIO(pg.screenshot())).convert("RGB").resize((960, 600), Image.LANCZOS).save(f, "WEBP", quality=80)
            print(f)
            ctx.close()
        b.close()


if __name__ == "__main__":
    sys.exit(main())
