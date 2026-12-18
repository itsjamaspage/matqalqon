# Deployment plan — making MatQalqon a public website

This is the plan to work through with Claude Code. Decisions that need Jama's answer are marked **DECIDE**.

## 1. Where things live

| What | Where | Why |
|---|---|---|
| Source code | GitHub repo `matqalqon/matqalqon.github.io` (in the `matqalqon` organization) | Free, history, CI, and the code can be shown on a CV |
| Website | GitHub Pages (start) → Cloudflare Pages (optional) | Free static hosting with HTTPS; the app is one HTML file |
| Android app | GitHub Actions builds the APK → GitHub Releases | Students download it from the Releases page |
| Accounts, admin panel, live locks (website) | Supabase free project (`supabase/schema.sql`, `settings/config.js`) | See `docs/ACCOUNTS.md`; without it the site falls back to `settings/locks.json` |
| claude.ai version | stays live at the artifact link | It keeps built-in Claude, voice answers and live locks for signed-in users |

**DECIDE:** should the repo be public or private? With GitHub Free, Pages works only on public repos. A public repo is fine here: there are no secrets in it, and the content is educational. If it must be private, use Cloudflare Pages, which deploys from a private repo for free.

## 2. Step by step (one step at a time)

1. **Create the repo.** On GitHub: *New repository* → `matqalqon`, no template. Locally, in this folder:
   ```bash
   git init && git add . && git commit -m "MatQalqon 3D: initial import"
   git branch -M main
   git remote add origin https://github.com/itsjamaspage/matqalqon.git
   git push -u origin main
   ```
2. **Turn on Pages.** Repo → *Settings* → *Pages* → *Source: GitHub Actions*. The `CI` workflow (`.github/workflows/ci.yml`) builds and publishes `dist/` (with `locks.json` and `config.js` copied from `settings/`) after every push to `main` that passes all checks (`docs/CI.md`). The site appears at `https://matqalqon.github.io/` (a repo named `<org>.github.io` is served at the root of that address).
3. **Check the website copy.** Open it on a laptop and a phone, then check:
   - all 32 scenes load;
   - language switch works;
   - progress survives a reload (it uses localStorage on the website);
   - the AI buttons open ChatGPT, Claude and the others with the question;
   - voice works in Chrome/Edge, with an Uzbek voice in Edge;
   - locked topics follow `locks.json`.
4. **Build the APK.** Repo → *Actions* → *Build APK* → *Run workflow*. Download the `MatQalqon-apk` artifact and install it on an Android phone. Test:
   - offline mode;
   - topic list;
   - photo button (camera and gallery);
   - voice question (Google dialog);
   - read-aloud (phone TTS).
   
   Then create a GitHub Release `v1.0` and attach `app-debug.apk`. For a Play Store release later, add a signing config (keystore kept outside git, in GitHub Secrets).
5. **Custom domain (optional). DECIDE:** for example `matqalqon.uz`.
   - Buy the domain from an accredited `.uz` registrar (see cctld.uz for the list).
   - Add a `CNAME` file containing the domain to `dist/`.
   - At the registrar's DNS, point the domain to GitHub Pages, as in GitHub's "Managing a custom domain" guide.
   - Enable *Enforce HTTPS*.
6. **Optional move to Cloudflare Pages:** connect the GitHub repo and set the output directory to `dist`, with no build command. This is worth it if the repo becomes private or if you want preview deploys per branch.
7. **Accounts and teacher locks for the website:** follow `docs/ACCOUNTS.md` (Supabase project, run `supabase/schema.sql`, fill in `settings/config.js`, make yourself admin). Until then, the site uses `locks.json`: edit it on github.com, commit, and the site updates once CI passes (about 10 minutes).
8. **Tell students one link.** Use the custom domain or the Pages URL, plus the Releases page for the APK. Keep the claude.ai link for the teacher's projector (built-in Claude, live locks).

## 3. What differs between the three copies

| Feature | claude.ai artifact | Website (Pages) | Android APK |
|---|---|---|---|
| 3D scenes, sliders, drag, typed values | ✓ | ✓ | ✓ (offline) |
| Built-in Claude (ask, explain, photo solve) | ✓ (signed in) | ✗, deep links to the student's own AI | ✗, deep links |
| Progress | account (db) + device | account (Supabase) + device | account (Supabase) + device |
| Teacher locks | live, teacher toggles in the app | live (Supabase admin panel / 🔑), else `locks.json` | live when online (Supabase), else baked in |
| Voice input | Chrome/Edge | Chrome/Edge | Google speech dialog |
| Read-aloud | browser voices (Uzbek in Edge) | same | phone TTS engine |

**DECIDE:** should the APK load the website (online, gets live `locks.json`) instead of local files (offline)? A hybrid is possible: try the website first and fall back to local files.

## 4. Keeping copies in sync

There is one source (`app/` + `content/`) and one build (`python3 build/build_site.py`), which produces `dist/index.html`.
- **Website:** CI builds `dist/` and deploys it after a green merge to `main`. `dist/` is not committed.
- **APK:** the `Build APK` workflow runs `build/build_site.py` and `build/build_android.py`, then Gradle.
- **claude.ai artifact:** republish `dist/index.html` through Claude (artifact tools). The artifact declares the capabilities `db` (rule: `config` readable by viewers, writable by the owner), `sample` (images) and `user`.

CI runs the maths checks, the build check and the browser tests on every push and pull request; see `docs/CI.md`.
