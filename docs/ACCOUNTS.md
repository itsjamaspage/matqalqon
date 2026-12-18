# Accounts: sign up, sign in and the admin panel

The website copy has accounts, run on a free Supabase project. Hosting stays free: GitHub Pages serves the pages, and Supabase keeps the accounts and data.

| Page | What it does |
|---|---|
| `index.html` | The app. The 👤 button in the left panel opens sign-in, or your profile once you're signed in. Teachers and admins also get ⚙ **Admin**. |
| `login.html` | Sign in, sign up (full name, optional group, email, password of at least 8 characters), forgotten password, new password from the email link. When you're signed in, it shows your profile: change name, group or password, or sign out. |
| `admin.html` | Teachers and admins only. **Students:** every account with group, role, topics explored, quiz lessons done, XP, last visit and join date; search, filters, sorting, CSV download. **Topics:** open or lock each topic, a whole chapter, or the next one; students see it at once. **Settings:** "only signed-in users can use the site". |

Roles:
- **student:** the default for every new account;
- **teacher:** opens and locks topics, sees everyone's progress;
- **admin:** a teacher who can also change roles;
- **blocked:** keeps no progress, and is shut out while sign-in is required.

The database enforces all of this, not only the page (`supabase/schema.sql`, row-level security). A student cannot make themselves a teacher, even with the browser's developer tools.

Guests can still use every open topic unless you turn on "only signed-in users". A signed-in student's progress is merged across devices.

## One-time setup (about 15 minutes)

1. **Create the Supabase project.** Sign up at supabase.com (free plan), then *New project*. Pick any name (for example `matqalqon`), a strong database password you keep somewhere safe, and the region closest to Tashkent (for example Frankfurt).
2. **Create the tables.**
   - Open *SQL Editor* → *New query*.
   - Paste all of `supabase/schema.sql` and click *Run*. It should say "Success. No rows returned".
3. **Auth settings** (*Authentication*):
   - *Sign In / Providers* → *Email*: keep it on.
     - **Turn "Confirm email" off** for class use. The free built-in email sender allows only a few emails per hour, so 30 students signing up in one lesson would get stuck.
     - Set the minimum password length to 8 to match the page.
   - *URL Configuration*:
     - **Site URL:** `https://itsjamaspage.github.io/matqalqon/`
     - **Redirect URLs:** add `https://itsjamaspage.github.io/matqalqon/login.html`. Password-reset links come back to this page.
     - If you later use your own domain, add it here as well.
4. **Connect the website.**
   - In Supabase, open *Project Settings* → *API Keys*.
   - Copy the **Project URL** (also under *Data API*) and the **publishable** key. The older "anon public" key works too.
   - On github.com, open `settings/config.js` in the repository, click the pencil icon, paste both values between the quotes, and commit.
   - CI checks the change and republishes the site in about 10 minutes (`docs/CI.md`).
   - Both values are public by design. **Never** paste the `service_role` or secret key anywhere in the repository.
5. **Make yourself admin.**
   - Open `https://itsjamaspage.github.io/matqalqon/login.html` and sign up with your own email.
   - In Supabase *SQL Editor*, run this with your email:
     ```sql
     update public.profiles set role = 'admin' where email = 'you@example.com';
     ```
   - Reload: the ⚙ **Admin** button appears. Every later role change can be made in the admin panel.
6. **Tell students:** "open the site → 👤 Kirish → Ro'yxatdan o'tish". Watch them appear under *Admin → Students*.

## Keeping it online 24/7

- **GitHub Pages** is always on.
- A **free Supabase** project pauses after 7 days without any requests. The workflow `.github/workflows/keepalive.yml` reads one row every Monday and Thursday so this doesn't happen, even in holidays.
  - It starts working as soon as `config.js` is filled in.
  - GitHub stops scheduled workflows in a repository that has had no commits for 60 days. If that happens, GitHub emails you; open *Actions* → *Keep Supabase awake* → *Enable workflow*.
- If the project does pause, open it on supabase.com and click *Restore*. No data is lost.
- Free limits are far above one university course: 50,000 monthly active users and a 500 MB database.

## Everyday use

- **Open a topic before class:** go to *Admin → Topics* and click the topic, or "Open the next topic". You can also switch on 🔑 teacher mode in the app and tap the lock icons.
- **A student forgot their password:** they use "Forgot your password?" on the sign-in page.
  - The built-in sender is rate-limited. For reliable email, add your own SMTP under *Project Settings → Authentication → SMTP*; Resend's free plan works.
  - Alternatively, delete their account (below) and let them sign up again.
- **Delete an account:** go to Supabase → *Authentication* → *Users* → ⋯ → *Delete user*. Their profile and progress are deleted with it.
- **Block someone without deleting them:** set their role to **Blocked** in the admin panel.

## How it fits together

- `config.js` (`window.MQ_CONFIG`) is loaded by every page.
  - When it is empty, the website works exactly as before: no accounts, and locks come from `settings/locks.json`.
  - Inside claude.ai the artifact keeps using `claude.use('db')`, and accounts are skipped.
- `app/account.js` is built into `index.html`.
  - It loads `@supabase/supabase-js` (jsdelivr, pinned in `build/build_site.py`) only when `config.js` is filled in.
  - It reads `site_config`, signs the 🔑 button in by role, subscribes to live changes, and syncs `progress` (the same object the app keeps in localStorage).
- `app/web/login.html` and `app/web/admin.html`, plus `app/web/common.js`, are written to `dist/` by `python3 build/build_site.py`.
- **Database** (`supabase/schema.sql`):
  - Tables: `profiles` (one per account, made by a trigger at sign-up), `site_config` (one row: open topics and the sign-in requirement) and `progress` (one row per user).
  - Helper functions `my_role()`, `is_staff()` and `is_admin()` are used by the policies.
  - A trigger blocks role changes by anyone but an admin, and nobody can change their own role.
- `tests/check_accounts.py` runs the whole flow against a fake Supabase (`tests/supabase_mock.js`): sign-up, sign-in, the gate, progress sync, the admin panel and live locks.
- The schema was tested on PostgreSQL with each role. Run it again after editing: it is safe to run more than once.
