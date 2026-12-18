# MatQalqon — Hisob (Calculus) 3D

An interactive 3D calculus explorer in Uzbek, Russian and English, made for first-year cybersecurity students. It covers all 32 sections of the textbook *Hisob (Calculus)*.

Each topic has:
- a rotatable 3D scene with draggable points, sliders and typed values;
- why it matters (history and real-life uses);
- theory;
- 5 worked examples, checked with SymPy;
- quiz practice;
- an AI helper with photo solving and voice.

The teacher can lock and unlock topics class by class.

The website has accounts: students sign up and sign in, and their progress follows them across devices. An admin panel lists every student's progress and opens topics live (Supabase, free; see `docs/ACCOUNTS.md`).

- **Live (claude.ai):** https://claude.ai/artifact/7dcYYpm7DRX2BmoeR3VCv8
- **Website:** GitHub Pages, `https://itsjamaspage.github.io/matqalqon/` (see `docs/DEPLOYMENT.md`)
- **Sign in / sign up:** `login.html`; **admin panel:** `admin.html` (setup: `docs/ACCOUNTS.md`)
- **Android:** GitHub Actions → *Build APK*

## Quick start

```bash
npm install
pip install -r requirements.txt && playwright install chromium
python3 src/more4.py      # verify the maths
python3 src/build3d.py    # build dist/index.html
python3 tests/t3.py       # smoke test all scenes
python3 tests/t12.py      # accounts: sign up, sign in, admin panel (fake Supabase)
```
Open `dist/index.html` in a browser. Use a local server (`python3 -m http.server -d dist`) so `locks.json`, `config.js` and the import map load.

## Docs

- `docs/PLAN.md`: current status, priorities and the working rules (start here)
- `CLAUDE.md`: guide for Claude Code
- `docs/CI.md`: the checks every change must pass before it goes live, and the `main` branch rule
- `docs/ACCOUNTS.md` (sign-up, sign-in, admin panel, Supabase setup), `docs/ARCHITECTURE.md`, `docs/DEPLOYMENT.md`, `docs/LOCKS.md`, `docs/CONTENT.md`, `docs/AI_AND_VOICE.md`, `docs/ANDROID.md`, `docs/ROADMAP.md`

Author: Jamshid Khakimjonov (`itsjamaspage`).
