# Plan and current status

The single place for "where are we and what's next". Update it in the same pull request as the work it describes.

Last updated: 2026-12-18 (Priority 2 done).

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
| CI | `.github/workflows/ci.yml`: Maths, Build and Browser tests, then Deploy website (only on `main`). Build makes `dist/` once; Browser tests check that build; Deploy publishes it. |
| Branch rule on `main` | **On.** A pull request is required, and Maths, Build and Browser tests must pass with the branch up to date. The admin can bypass for pull requests only. |
| Android | The `Build APK` workflow builds the site and the offline copy, then the debug APK. Not yet tested on a real phone. |
| Supabase | Project **`matqalqon`** in the owner's "daromadchi org" (free plan), region Central EU (Frankfurt). URL: `https://zjykkrzcqdcxmgnocsfv.supabase.co`. `supabase/schema.sql` has been run there successfully (tables, roles, RLS). Auth settings, SMTP and `settings/config.js` are **not done yet** (see Priority 3). |
| claude.ai copy | The old artifact (`docs/DEPLOYMENT.md`) is unchanged. |

## Priorities

### Priority 1: CI pipeline. **DONE**
- [x] `ci.yml`, a strict gate, maths checkers that fail properly, and CODEOWNERS. Merged in PR #1.
- [x] The `main` ruleset (`docs/CI.md`): PR required; `Maths`, `Build` and `Browser tests` required; branches up to date; admin bypass for pull requests only.

### Priority 2: Clean structure and documentation. **DONE in this PR** (branch `claude/elegant-cerf-i8g672`; the owner merges it)
Goal: the layout and the docs answer every "why?" before anyone asks it. Nothing about what students see changes.

What was done:

| Before | Now |
|---|---|
| `src/` held browser JS, Python content and build scripts together | `app/` (browser), `content/` (the textbook), `build/` (scripts) |
| `src/topics1-3.py` → `more1-4.py`, a chain split by size | `content/topics/_base.py` + `ch1.py` … `ch7.py`; each topic's `T(...)` next to its `M(...)`. Split with Python's `ast`, so every call is copied exactly; a script compared old and new data and re-ran all 160 checks before the old files were removed. |
| `src/legacy/` with `content.py`, `content2.py`, `tr1.py`, `tr2a.py`, `tr2b.py` | `content/quiz/lessons.py`, `lessons_extra.py`, `translations_sem1.py`, `translations_sem2a.py`, `translations_sem2b.py`; `app/quiz/template.html`. `i18n_ui.js` was deleted: an outdated copy of the I18N table inside `template.html` that nothing read. |
| Three maths checkers (`topics3.py`, `more4.py`, `legacy/verify.py`) | `tests/check_maths.py` |
| `tests/t3.py` … `t12.py`, `ci_check.py` | `tests/check_site.py`, `check_accounts.py`, `check_maths.py`, `helpers.py`; diagnostics in `tests/tools/` with descriptive names |
| `dist/` and `android/.../www/` committed | Generated, in `.gitignore`. CI's Build job builds once; Browser tests check that build; Deploy publishes it. `Build APK` builds `www/` before Gradle. `build_android.py` copies KaTeX from `node_modules`, now pinned to exactly 0.16.9 (the website's version; npm had installed 0.16.47, so tests ran on a different KaTeX than students). |
| `config.js`, `locks.json` at the root | `settings/` with a README |
| Code names never explained | Glossary in `docs/ARCHITECTURE.md`, rewritten with a build diagram |
| No "why" document | `docs/DECISIONS.md` |
| — | A README in every top-level folder. Removed: `tools/icon/icon/` (an exact duplicate of `tools/icon/`) and a line in the build that never ran. |

**Proof that nothing changed:** built on `main` and on this branch, then compared. `dist/` and the Android `www/` are byte-for-byte identical, except four code comments that named old paths (`src/account.js`, `build3d.py`, `locks.json` in `config.js`). The minified Android pages are identical.

**What the owner does after merging:** nothing in the settings. To change open topics or Supabase keys, edit `settings/locks.json` or `settings/config.js` (they moved from the root).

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
- [ ] Put the Project URL and the **publishable** key into `settings/config.js`, through a PR.
- [ ] Update `docs/ACCOUNTS.md`: it currently says to turn confirmation off; change it to ON plus SMTP.
- [ ] The owner signs up on the live site; then run in the SQL Editor: `update public.profiles set role = 'admin' where email = '<owner email>';`
- [ ] End-to-end test on the live site: sign-up email arrives, the link signs in, the admin panel lists the student, opening a topic reaches the student live.
- [ ] To test from a Claude session, the session's network must allow `zjykkrzcqdcxmgnocsfv.supabase.co` (environment settings).

### Priority 4: Later
- **Problem generator** (the teacher's top request): 10–20 new, randomised, SymPy-verified practice problems per topic, mixing multiple choice and typed answers. Includes all 10 rows of the integral table (`docs/ROADMAP.md`).
- Test the APK on a real phone: voice dialog, read-aloud, camera/gallery picker.
- The teacher checks the history texts (`M(...)` in `content/topics/ch*.py`) against the textbook.
- Optional: a Telegram message on deploy success or failure (Daromadchi does this).

## Notes for whoever continues (human or Claude)

- **Local setup:** `npm ci`, `pip install -r requirements.txt`. In a Claude cloud session, Playwright's Chromium is pre-installed for a specific version, so pin the Python package to match (for example `pip install "playwright==1.63.0"` with `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`) instead of running `playwright install`.
- **The scripts in `tests/tools/` only print.** `drag_handles.py` / `typed_values_layers.py` also stall on topics that are locked by default. The real gates are `tests/check_maths.py`, `tests/check_site.py` and `tests/check_accounts.py`.
- **Each check is reproducible locally:**
  ```bash
  python3 tests/check_maths.py
  python3 build/build_site.py && python3 build/build_android.py
  python3 tests/check_site.py && python3 tests/check_accounts.py
  ```
- **What a Claude session can't do here:** create repos, change repo settings (Pages, rulesets), or re-run workflows. Ask the owner, with exact clicks.
- **Code review:** a Codex review bot comments on PRs. Treat its findings as input and verify them.
