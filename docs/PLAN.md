# Plan and current status

The single place for "where are we and what's next". Update it in the same pull request as the work it describes.

Last updated: 2026-12-18.

## How we work (the owner's rules)

1. **One priority at a time.** Finish the current item before starting the next. Don't run several workstreams at once.
2. **Structure and the "why" come first.**
   - A new developer must not have to ask "why is this here?" or "why is it done this way?"
   - Every tool, library, service and plugin is documented: what it is, why we use it, the alternatives, and the expected result.
   - Docs are updated in the same change as the code.
3. **Every change goes through a pull request with green CI** (`docs/CI.md`). The website deploys only from a green `main`. Never weaken a check to get green.
4. **Explain each step simply.** When the owner has to click something (GitHub, Supabase), give exact click paths, one step at a time.

## Where things are today

| Thing | State |
|---|---|
| Repository | `itsjamaspage/matqalqon` (public). `main` holds everything merged so far. |
| Website | Live at https://itsjamaspage.github.io/matqalqon/ on GitHub Pages. The `CI` workflow deploys it after all checks pass. Accounts are **not on yet**: `config.js` is still empty, so the site runs without them and reads locks from `locks.json`. |
| CI | `.github/workflows/ci.yml`: Maths, Build and Browser tests, then Deploy website (only on `main`). Merged in PR #1. |
| Branch rule on `main` | **Not set up yet.** This is the owner's job; the steps are in `docs/CI.md`. Until it is on, the checks report problems but cannot block a merge. |
| Android | The `Build APK` workflow is green (debug APK artifact). Not yet tested on a real phone. |
| Supabase | Project **`matqalqon`** in the owner's "daromadchi org" (free plan), region Central EU (Frankfurt). URL: `https://zjykkrzcqdcxmgnocsfv.supabase.co`. `supabase/schema.sql` has been run there successfully (tables, roles, RLS). Auth settings, SMTP and `config.js` are **not done yet** (see Priority 3). |
| claude.ai copy | The old artifact (`docs/DEPLOYMENT.md`) is unchanged. |

## Priorities

### Priority 1: CI pipeline. **DONE**, except the branch rule
- [x] `ci.yml`, a strict gate (`tests/ci_check.py`), maths checkers that fail properly, and CODEOWNERS. Merged in PR #1.
- [ ] **Owner:** create the `main` ruleset (`docs/CI.md`): require a PR, and require the checks `Maths`, `Build` and `Browser tests`. Admin bypass should be "For pull requests only".

### Priority 2: Clean structure and documentation. **NEXT**
Goal: the layout and the docs answer every "why?" before anyone asks it. Nothing about what students see may change.

What is confusing today, and the fix:

| Today | Problem | Plan |
|---|---|---|
| `src/` holds browser JS, Python content and build scripts together | Three unrelated things in one folder | Split them: `app/` (runs in the browser), `content/` (the textbook) and `build/` (scripts) |
| `src/topics1.py → topics2 → topics3 → more1 → … → more4` | A chain of imports split by size, not meaning; you can't tell where chapter 5 is, and `more4.py` is also the checker | `content/topics/`: a `_base.py` (SymPy symbols, `CH`, `T()`, `M()`) and one file per chapter, `ch1.py` … `ch7.py`, holding each topic's `T(...)` and its `M(...)` together. The checker moves to `tests/check_maths.py`. |
| `src/legacy/` (quiz engine) | Its names (`content.py`, `content2.py`, `tr1.py`, `tr2a.py`, `tr2b.py`) say nothing | `content/quiz/` with descriptive names; `app/quiz/` for `template.html` and `i18n_ui.js` |
| `tests/t3.py` … `t12.py` | The numbers mean nothing, and most only print and never fail; `t3.py` is also a shared helper | `tests/check_site.py` (was `ci_check.py`), `check_accounts.py` (was `t12.py`), `check_maths.py`, plus `tests/helpers.py`. Diagnostic scripts go to `tests/tools/` with names that say what they do. |
| `dist/` and `android/.../assets/www/` are committed | Generated files show every change twice, and CI must check they match | Stop committing them (add to `.gitignore`). CI builds them: Pages deploys from the CI build, and `Build APK` builds `www/` first. `build_android` must also copy KaTeX (today `www/katex/` exists only because it was committed). |
| `config.js` and `locks.json` loose at the root | Unclear that these are the teacher's settings | `settings/config.js` and `settings/locks.json`, with a README |
| Code names `MQB`, `MQ3`, `SC`, `K`, "legacy" | Never explained | A glossary in `docs/ARCHITECTURE.md` |
| No "why" document | — | `docs/DECISIONS.md`: three.js, KaTeX, SymPy, Playwright, esbuild, Supabase (+ RLS), GitHub Pages, the WebView APK, the single-file build, Python for content, no framework. Each gets what / why / alternatives / expected result. |

Also: a short `README.md` in each top-level folder (what's here, why, what doesn't belong), and `docs/ARCHITECTURE.md` rewritten around the new layout with a diagram.

**Proof that nothing changed:**
1. Before moving anything, build on `main` and keep a copy of `dist/` and `android/app/src/main/assets/www/`.
2. After the restructure, build again; the output must be **byte-for-byte identical**. If a change is intended, explain it in the PR.
3. Then the PR passes CI.

**How to split the content files safely:**
- Use Python's `ast` module, not hand copy-paste.
- Every top-level statement in `src/topics*.py` and `src/more*.py` is a `T(...)` or `M(...)` call, except:
  - imports;
  - symbol definitions: `x, y, z, t, n, k` (real) and `I_ = I` in `topics1`, and `r_, th_, ph_` (positive) in both `topics3` and `more4`;
  - `CH`, `TOPICS`, `T()` and `MORE`, `M()` in `topics1` and `more1`;
  - the `if __name__ == '__main__'` checkers in `topics3` and `more4`.
- `ast.get_source_segment` copies each call exactly.
- `TOPICS` order must stay `1.1, 2.1 … 7.4`. `MORE` is looked up by id, so its order doesn't matter.

Do it as one PR (`claude/restructure`), CI green, and the owner merges it.

### Priority 3: Accounts go live
Already built and tested against a fake Supabase (`docs/ACCOUNTS.md`, `tests/t12.py`). What is left:
- [ ] **Owner decides: email sender.** The owner wants **email confirmation ON**. Supabase's built-in sender only emails members of the organization (about 2 per hour), so custom SMTP is required. Options:
  - **Resend**, with a verified domain such as `daromadchi.uz` (100 emails a day, 3,000 a month);
  - **Gmail**, with a Google *App password* (about 500 a day).
- [ ] Supabase → Authentication → Sign In / Providers → Email: **Confirm email ON**, minimum password length **8**.
- [ ] Supabase → Authentication → URL Configuration:
  - Site URL `https://itsjamaspage.github.io/matqalqon/`
  - Redirect URL `https://itsjamaspage.github.io/matqalqon/login.html`
- [ ] Supabase → Project Settings → Authentication → SMTP: enter the chosen sender. The password goes only into Supabase, never into chat or the repo.
- [ ] Optional: email templates (confirmation, reset) in uz/ru/en.
- [ ] Put the Project URL and the **publishable** key into `config.js` (or `settings/config.js` after Priority 2), through a PR.
- [ ] Update `docs/ACCOUNTS.md`: it currently says to turn confirmation off; change it to ON plus SMTP.
- [ ] The owner signs up on the live site; then run in the SQL Editor: `update public.profiles set role = 'admin' where email = '<owner email>';`
- [ ] End-to-end test on the live site: sign-up email arrives, the link signs in, the admin panel lists the student, opening a topic reaches the student live.
- [ ] To test from a Claude session, the session's network must allow `zjykkrzcqdcxmgnocsfv.supabase.co` (environment settings).

### Priority 4: Later
- **Problem generator** (the teacher's top request): 10–20 new, randomised, SymPy-verified practice problems per topic, mixing multiple choice and typed answers. Includes all 10 rows of the integral table (`docs/ROADMAP.md`).
- Test the APK on a real phone: voice dialog, read-aloud, camera/gallery picker.
- The teacher checks the history texts (`more*.py`, later `content/topics/ch*.py`) against the textbook.
- Optional: a Telegram message on deploy success or failure (Daromadchi does this).

## Notes for whoever continues (human or Claude)

- **Local setup:** `npm ci`, `pip install -r requirements.txt`. In a Claude cloud session, Playwright's Chromium is pre-installed for a specific version, so pin the Python package to match (for example `pip install "playwright==1.63.0"` with `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`) instead of running `playwright install`.
- **The old tests `t3`–`t11` only print.** `t6`/`t7` also stall on topics that are locked by default. The real gate is `tests/ci_check.py` + `tests/t12.py`.
- **Each check is reproducible locally:**
  ```bash
  python3 src/topics3.py && python3 src/more4.py && python3 src/legacy/verify.py
  python3 src/build3d.py && python3 src/build_apk.py && git diff --stat
  python3 tests/ci_check.py && python3 tests/t12.py
  ```
- **What a Claude session can't do here:** create repos, change repo settings (Pages, rulesets), or re-run workflows. Ask the owner, with exact clicks.
- **Code review:** a Codex review bot comments on PRs. Treat its findings as input and verify them.
