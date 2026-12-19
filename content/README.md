# content/ — the textbook

- `topics/` the 32 sections of *Hisob (Calculus)*, one file per chapter: `ch1.py` … `ch7.py`. Each topic is a `T(...)` (title, why, theory, 3 worked examples) followed by an `M(...)` (history, 4 real-life uses, 2 more worked examples). `_base.py` holds the SymPy symbols, the chapter names and these two functions. `plan.py` holds each topic's plan (reja): its numbered subsections and textbook pages, copied from the book's table of contents. `sections.py` holds full lessons, one subsection at a time (1.1 so far: an 80-minute class), with `SECTION_CHECKS` for every number they quote. 1.1 has 21 worked examples, each tagged with its subsection (`sec`).
- `quiz/` the 25 quiz lessons of the first version, used by the Practice mission: `lessons.py`, `lessons_extra.py`, and RU/EN in `translations_*.py`.

**Why Python:** every answer has a SymPy check right next to it (`chk=lambda: ...`), see `docs/DECISIONS.md`.

**Rules:** text is a `(uz, ru, en)` tuple; Uzbek in Latin script with `'` (oʻ, gʻ); decimal comma (`0{,}5` in LaTeX). How to edit: `docs/CONTENT.md`.

After any change, run `python3 tests/check_maths.py` (must print `0 failed` and `FAILS: 0`) and rebuild.

**Does not belong here:** code that runs in the browser (→ `app/`).
