"""Build site/index.html from board.json. Edit board.json, run this, push, scripts/deploy.sh."""
import hashlib
import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
b = json.loads((ROOT / "board.json").read_text())
e = html.escape
co, ct = b["company"], b["contact"]


def shot_version(slug):
    return hashlib.sha1((ROOT / "site" / "shots" / f"{slug}.webp").read_bytes()).hexdigest()[:8]


def card(c):
    name = e(c["name"])
    if not c.get("url"):
        return f'      <li class="card card-text"><h3>{name}</h3><p>{e(c["text"])}</p></li>'
    shot = (
        f'<img src="/shots/{e(c["shot"])}.webp?v={shot_version(c["shot"])}" width="1280" height="800" loading="lazy" alt="Pantalla de {name}">'
        if c.get("shot") else ""
    )
    return (
        f'      <li class="card"><a href="{e(c["url"])}">{shot}'
        f'<h3>{name}</h3><p>{e(c["text"])}</p></a></li>'
    )


groups = "\n".join(
    f'  <section class="group">\n    <h2>{e(g["name"])}</h2>\n    <ul class="cards">\n'
    + "\n".join(card(x) for x in g["cards"])
    + "\n    </ul>\n  </section>"
    for g in b["groups"]
)
wa = f'https://wa.me/{ct["whatsapp"]}?text={quote(ct["whatsapp_text"])}'
page = f"""<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(b["page_title"])}</title>
<meta name="description" content="{e(b["lead"])}">
<link rel="canonical" href="https://alvira.com.ar/">
<link rel="preload" href="/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="top">
  <div class="rail">
    <h1>{e(b["title"])}</h1>
    <p class="lead">{e(b["lead"])}</p>
  </div>
</header>
<main class="rail">
{groups}
  <section class="about">
    <div class="company">
      <h2>La empresa</h2>
      <p><strong>{e(co["name"])}</strong> es una sociedad argentina inscripta en la {e(co["registry"])}.</p>
      <dl>
        <div><dt>CUIT</dt><dd>{e(co["cuit"])}</dd></div>
        <div><dt>Domicilio</dt><dd>{e(co["city"])}</dd></div>
      </dl>
    </div>
    <div class="contact">
      <h2>Contacto</h2>
      <p><a class="btn" href="{e(wa)}">WhatsApp {e(ct["whatsapp_display"])}</a></p>
      <p><a class="mail" href="mailto:{e(ct["email"])}">{e(ct["email"])}</a></p>
    </div>
  </section>
</main>
<footer class="rail"><p>© 2026 {e(b["title"])}</p></footer>
</body>
</html>
"""
(ROOT / "site" / "index.html").write_text(page)
print("built", ROOT / "site" / "index.html")
