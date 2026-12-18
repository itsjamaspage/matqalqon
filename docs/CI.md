# CI: checks before anything goes live

Every push and every pull request runs `.github/workflows/ci.yml`:

| Job | What it checks |
|---|---|
| **Maths** | All 160 worked examples with SymPy (`src/topics3.py`, `src/more4.py`) and the 225 quiz questions (`src/legacy/verify.py`). |
| **Build** | Builds the website and the Android copy, then fails if the committed `dist/` or `android/.../www/` differ from what the source builds. This catches someone forgetting to rebuild. |
| **Browser tests** | `tests/ci_check.py` opens the built site in headless Chromium. It checks that every one of the 32 scenes loads and that every drag handle changes its value. It also tests typed values (`0,25`, `1/3`, `pi/10`, nonsense rejected) and the readouts. Every mission sheet is opened in uz/ru/en and must have 5 examples and no `undefined`/`NaN`. The glossary popovers and the teacher locks are tested too, and any JavaScript error fails the job. `tests/t12.py` runs the account pages, the admin panel and live locks against a fake Supabase. |
| **Deploy website** | Only on `main`, and only after the three jobs above pass. It publishes `dist/` (plus `locks.json` and `config.js`) to GitHub Pages. |

A red job shows the reason in *Actions*. Browser test screenshots are attached as the `shots` artifact.

`Build APK` (`build-apk.yml`) runs separately when `android/` changes. `Keep Supabase awake` runs twice a week.

## The branch rule (set once, by the owner)

This makes the checks binding: nobody, Claude included, can put a change on `main` unless the checks pass.

Repository → *Settings* → *Rules* → *Rulesets* → *New ruleset* → *New branch ruleset*:

1. **Ruleset name:** `main`. **Enforcement status:** *Active*.
2. **Bypass list:** *Add bypass* → *Repository admin* (you). Choose **"For pull requests only"** to be strict, or **"Always"** if you still want to edit `locks.json` or `config.js` directly on github.com.
3. **Target branches:** *Add target* → *Include default branch*.
4. Tick:
   - **Restrict deletions** and **Block force pushes**.
   - **Require a pull request before merging.** Set *Required approvals* to `0`, so you can merge Claude's pull requests yourself without a second person. Tick *Require review from Code Owners* if pipeline and database changes should need your approval.
   - **Require status checks to pass.**
     - Tick *Require branches to be up to date before merging*.
     - *Add checks*: `Maths`, `Build` and `Browser tests`. They appear in the search after the workflow has run once.
5. *Create*.

## Working with it

- New work goes on a branch, for example `claude/<topic>`, and becomes a pull request to `main`.
- CI runs on the pull request.
- If anything fails, fix it on the same branch: the pull request updates and CI runs again.
- *Merge* only turns green when all checks pass. After the merge, the `main` run checks everything again and deploys the site, about 10 minutes in all.
- To check locally before pushing:
  ```bash
  python3 src/topics3.py && python3 src/more4.py && python3 src/legacy/verify.py
  python3 src/build3d.py && python3 src/build_apk.py
  python3 tests/ci_check.py && python3 tests/t12.py
  ```
