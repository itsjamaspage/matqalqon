# CLAUDE.md — MatQalqon

Read this first. It tells Claude Code what this project is, how it is built, and the rules for changing it.

**Then read `docs/PLAN.md`:** where the project stands, the owner's working rules, and the current priority. Work on that priority only, and update `docs/PLAN.md` in the same pull request.

## What this is

MatQalqon is an interactive 3D calculus explorer for first-year cybersecurity students at a university in Tashkent. It follows the Uzbek textbook *Hisob (Calculus)* by Sadaddinova et al. (32 sections, 7 chapters). The teacher projects it in class, and students use it on their phones.

- **Languages:** Uzbek (Latin, default), Russian, English. Every visible string must exist in all three.
- **Owner / teacher account:** Jamshid Khakimjonov ("Jama"), GitHub `itsjamaspage`.
- **Live today:** as a public Claude artifact, https://claude.ai/artifact/7dcYYpm7DRX2BmoeR3VCv8 (slug `35b3832d-7eae-4462-a691-e26e83ecc855`).
- **Website:** https://itsjamaspage.github.io/matqalqon/ (GitHub Pages, deployed by CI). Accounts run on Supabase once `config.js` is filled in (`docs/ACCOUNTS.md`).

## Each topic has

- a 3D scene (three.js) you can rotate, with sliders, number inputs (type `0,8`, `1/3`, `pi/2`), draggable handles and curve layers you can focus, hide or drag aside;
- live readouts, each with a "?" that explains the symbol (`src/glossary.js`);
- four "missions": **why** (summary, history, 4 real-life uses), **theory**, **5 worked examples** (every answer verified with SymPy), **practice** (old quiz lessons and AI-generated problems);
- an AI helper (Claude inside claude.ai, deep links to ChatGPT, Gemini, Perplexity, DeepSeek and Grok elsewhere), photo/screenshot solving, voice questions and read-aloud;
- teacher locks: the teacher opens topics class by class (`docs/LOCKS.md`).

The website copy also has accounts (Supabase): sign up and sign in at `login.html`, an admin panel at `admin.html`, roles student / teacher / admin / blocked, progress synced per user, and live locks. See `docs/ACCOUNTS.md`.

## Commands

```bash
npm install                                  # three, katex, esbuild, fonts (for the offline/Android build and tests)
pip install -r requirements.txt && playwright install chromium
python3 src/more4.py                         # verify all 160 worked examples with SymPy (must print "0 failed")
python3 src/legacy/verify.py                 # verify the 225 quiz questions of the old lesson engine
python3 src/build3d.py                       # -> dist/index.html (the website, single file)
python3 src/build_apk.py                     # -> android/app/src/main/assets/www/index.html (offline copy)
python3 tests/t3.py                          # open all 32 scenes, report JS errors
python3 tests/t6.py                          # drag every handle in every scene with the mouse
python3 tests/t7.py                          # typed values, curve layers, translation audit (RU/EN)
python3 tests/t10.py                         # glossary, why sheet, 5 examples, voice (mocked), screenshot paste
python3 tests/t11.py                         # teacher locks: student and teacher flows (mocked database)
python3 tests/t12.py                         # accounts: sign up/in, gate, progress sync, admin panel, live locks (fake Supabase)
python3 tests/ci_check.py                    # the CI gate: strict checks of all scenes, handles, sheets x 3 languages, locks (exits 1 on failure)
```

Tests run headless Chromium with SwiftShader WebGL. They route CDN requests to `node_modules`, so they need no network. Two console lines about fonts (`ERR_FAILED`) are expected.

## Layout

```
src/
  kit.js         three.js stage: camera, auto-fit, helpers (tube, surf, arrow, label...), drag handles, curve layers, focus
  scenes.js      the 32 scenes (SC.<key> = {params, play, init, update, read})
  interact.js    adds handles and layers to every scene (ext('<key>', {...}))
  glossary.js    symbol names and meanings (regex → {uz,ru,en})
  app.js         the explorer UI: topic list, panels, number inputs, missions, teacher locks
  voice.js       voice questions (Web Speech API / Android bridge), read-aloud, screenshot paste/drop
  account.js     website accounts (Supabase): account chip, sign-in gate, teacher mode by role, live locks, progress sync
  web/           login.html (sign up / sign in / profile), admin.html (students, topics, settings), common.js
  shell.html     layout and CSS of the 3-column explorer (inserted into the legacy template)
  topics1-3.py   32 topics: title, subtitle, why, theory, 3 examples (+ SymPy checks)
  more1-4.py     history, real-life uses, 2 more examples per topic (+ checks)
  build3d.py     builds dist/index.html from legacy/template.html + shell + all JS
  build_apk.py   offline copy: local fonts and KaTeX, three.js bundled with esbuild into one classic script
  legacy/        the first version (Duolingo-style quiz game): lesson player, AI sheet, I18N, 25 lessons, translations
dist/            the built website: index.html, login.html, admin.html (commit it, so Pages can serve it without a build step)
supabase/        schema.sql: tables, roles, row-level security (run once in the Supabase SQL editor)
config.js        Supabase URL + publishable/anon key for the website (empty = no accounts)
android/         Android Studio project (WebView wrapper, voice + clipboard bridge)
tests/           Playwright test scripts
docs/            architecture, deployment, locks, content, AI/voice, Android, roadmap
locks.json       which topics are open on the website copy
```

## Rules

1. **Math must be correct.** Every new or changed worked example gets a `chk=lambda: ...` SymPy check. Run `python3 src/more4.py` and keep `0 failed`. Never invent historical facts; mark anything uncertain for the teacher to check.
2. **Three languages, always.** Text is `(uz, ru, en)` tuples in Python, or `W(uz, ru, en)` / `{uz, ru, en}` in JS. Formula-only strings may be plain. Decimal comma in UZ/RU, dot in EN: write `0{,}5` inside LaTeX and `0,5` in labels; the build converts them for EN (`en_dec`, `fixDec`).
3. **Uzbek uses Latin script with `'` for oʻ/gʻ** (as in the rest of the app), not Cyrillic.
4. **Do not break the single-file build.** `dist/index.html` must stay one self-contained file. It loads only KaTeX (cdnjs), three.js and supabase-js (jsdelivr import map; supabase-js only when `config.js` is filled in), `config.js` and Google Fonts.
5. **The Android copy cannot use ES modules** (WebView on `file://`). `build_apk.py` bundles everything with esbuild. Keep it that way, or switch the app to `WebViewAssetLoader` first.
6. **Accounts are optional.** With `config.js` empty, or inside claude.ai, the app must work as before. Permissions live in `supabase/schema.sql` (row-level security), never only in the page. Never commit a Supabase service-role or secret key.
7. **`window.claude.use(...)` exists only inside claude.ai.** It provides `sample` (Claude), `db` (shared + per-user storage) and `user`. Every use must handle `null` (website, APK, signed-out visitors). See `docs/AI_AND_VOICE.md` and `docs/LOCKS.md`.
8. **Values from AI, the database or files are never markup.** Use `textContent` or `B.esc()`.
9. **After any UI change, run t3 + t6 + t7 (and t12 for account pages).** For new scenes, check them visually: `tests/t5.py` writes contact sheets of all 32 scenes to `.shots/`.
10. **Changes reach `main` only through a pull request with green CI** (`docs/CI.md`). Work on a `claude/<topic>` branch, open a PR, fix it until Maths, Build and Browser tests pass. The website deploys only from a green `main`. Never disable or weaken a check to get green; fix the cause.
11. **Keep commits small and named by feature.** Never commit `node_modules`, `.build`, `.shots`.

## Known gaps / next work

See `docs/ROADMAP.md`. The most important:
- **Problem generator:** the teacher wants 10–20 *generated* practice problems per topic (randomised, verified), for students aiming at grades 4–5.
- **Accounts / live locks on the website:** done with Supabase (`docs/ACCOUNTS.md`); it needs the one-time setup there before it switches on.
- **t3–t11 only print results:** they never fail. The CI gate is `tests/ci_check.py` (it covers what t3, t6, t7 and t11 check, strictly) and `tests/t12.py`.
- **APK:** never built in CI yet. Run the `Build APK` workflow and test voice on a real phone.
- **History texts (`more*.py`):** written from general knowledge; the teacher should check them against the textbook.
