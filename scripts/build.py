"""Build site/index.html from board.json. Edit board.json, run this, push, scripts/deploy.sh."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
b = json.loads((ROOT / "board.json").read_text())
e = html.escape


def card(c):
    name = f'<a href="{e(c["url"])}">{e(c["name"])}</a>' if c.get("url") else e(c["name"])
    return f'      <li class="card"><h3>{name}</h3><p>{e(c["text"])}</p></li>'


cols = "\n".join(
    f'  <section class="col">\n    <h2>{e(c["name"])}</h2>\n    <ul>\n' + "\n".join(card(x) for x in c["cards"]) + "\n    </ul>\n  </section>"
    for c in b["columns"]
)
page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(b["title"])} — current projects</title>
<meta name="description" content="{e(b["lead"])}">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="top">
  <h1>{e(b["title"])}</h1>
  <p class="lead">{e(b["lead"])}</p>
</header>
<main class="board">
{cols}
</main>
<footer><p>Alvira · Buenos Aires, Argentina</p></footer>
</body>
</html>
"""
(ROOT / "site" / "index.html").write_text(page)
print("built", ROOT / "site" / "index.html")
