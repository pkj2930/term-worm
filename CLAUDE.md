# Term Worm

Single-file browser game (`index.html`): a medical-terms learning game with a digging worm. Hosted on GitHub Pages (`main` branch, root).

- Edit `index.html` directly; there is no build. Keep it working on phones and in Safari.
- Real-world terms (`REAL` in the script) must stay medically accurate. Built terms are generated from `ROOTS` x `SUFFIX` and are tagged "Built term".

## How to update
- Edit `dev/term-worm.artifact.html` (the version without `<html>`/`<head>` tags, as used for the claude.ai artifact).
- Rebuild the site page: `python dev/build_site.py dev/term-worm.artifact.html index.html "<meta description>"`, then commit and push. Pages updates in about a minute.
