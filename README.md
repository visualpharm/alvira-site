# alvira-site

Kanban board of Alvira's current projects — https://alvira.com.ar

- `board.json` — the board (columns, cards). Edit it, run `python3 scripts/build.py`, push to `main`, run `scripts/deploy.sh`.
- `site/` — static page (nginx in Docker, `Dockerfile`).
- Hosting: Coolify on Hetzner (coolify.brieflysites.com), app `alvira-site`.
- DNS: Hetzner DNS zone `alvira.com.ar` (A @, www → 159.69.191.160). Domain registered at NIC.ar to Ivan Boyko until the SAS has its own CUIT.
