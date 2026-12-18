# settings/ — the teacher's settings

Two small files you may edit directly on github.com (pencil icon). The build copies them next to the pages.

- `locks.json` which topics are open on the website when accounts are off, e.g. `{"open": ["1.1", "2.1", "3.6"]}`. See `docs/LOCKS.md`.
- `config.js` the Supabase Project URL and **publishable (anon)** key. Empty means the website runs without accounts. See `docs/ACCOUNTS.md`. Never put a service-role or secret key here.

A change here goes live after CI passes on `main`, like any other change.
