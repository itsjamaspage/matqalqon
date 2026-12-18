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

- **Live (claude.ai):** https://claude.ai/artifact/7dcYYpm7DRX2BmoeR3VCv8
- **Website:** see `docs/DEPLOYMENT.md` (GitHub Pages)
- **Android:** GitHub Actions → *Build APK*

## Quick start

```bash
npm install
pip install -r requirements.txt && playwright install chromium
python3 src/more4.py      # verify the maths
python3 src/build3d.py    # build dist/index.html
python3 tests/t3.py       # smoke test all scenes
```
Open `dist/index.html` in a browser. Use a local server (`python3 -m http.server -d dist`) so `locks.json` and the import map load.

## Docs

- `CLAUDE.md`: guide for Claude Code
- `docs/ARCHITECTURE.md`, `docs/DEPLOYMENT.md`, `docs/LOCKS.md`, `docs/CONTENT.md`, `docs/AI_AND_VOICE.md`, `docs/ANDROID.md`, `docs/ROADMAP.md`

Author: Jamshid Khakimjonov (`itsjamaspage`).
