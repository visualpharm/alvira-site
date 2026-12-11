# alvira-site

Company page of ALVIRA S.A.S. (es-AR): projects, company details, contacts. https://alvira.com.ar

- `board.json`: projects by group, company details (CUIT), contacts. Edit it, run `python3 scripts/build.py`, push to `main`, run `scripts/deploy.sh`.
- `scripts/shots.py`: refreshes the project screenshots in `site/shots/` (Playwright + Pillow).
- `site/`: static page (nginx in Docker, `Dockerfile`).
- Hosting: Coolify on Hetzner (coolify.brieflysites.com), app `alvira-site`.
- DNS: Hetzner DNS zone `alvira.com.ar` (A @, www → 159.69.191.160). Domain registered at NIC.ar to Ivan Boyko, to be moved to the SAS.
- Mail: `hola@alvira.com.ar` is forwarded by Forward Email (free plan, DNS only: MX `mx1/mx2.forwardemail.net`, encrypted `forward-email=` TXT, SPF). To change the destination, encrypt a new `forward-email=hola:<mailbox>` value at forwardemail.net/encrypt and replace the TXT record.
- WhatsApp: the Argentine line of the WhatsApp Cloud API account (the one Bruno answers on).
