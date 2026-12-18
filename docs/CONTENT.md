# Editing content

All topics are in `content/topics/`, one file per chapter (`ch1.py` … `ch7.py`). In each file, a topic's `T(...)` is followed by its `M(...)`. Each topic's plan (subsection numbers, titles, textbook pages) is in `content/topics/plan.py`; keep it in step with the book.

## A topic's text: `T(...)`

```python
T(id='2.5', ch=2, pg=57, les=[], sc='deriv', col='#1aa58b',
  t=(uz, ru, en), sub=(uz, ru, en), why=(uz, ru, en),
  th=[(uz, ru, en) × 4],
  ex=[dict(q=..., s=[...], a=..., chk=lambda: <SymPy boolean>) × 3])
```
- `q`, `s[i]` and `a` may be one string when they are formulas only, or a `(uz, ru, en)` tuple when they contain words. Never mix languages inside one string like "ham shunday / тоже / same".
- LaTeX goes inside `$...$`. Use raw strings `r"..."`. In non-raw strings, double every backslash (`\\varepsilon`): `\v` and `\d` are escape traps.

## History, uses and examples 4–5: `M(...)`

```python
M('2.5', hist=(uz, ru, en), uses=[(uz, ru, en) × 4], ex=[2 examples with chk])
```

## Verification

`python3 tests/check_maths.py` runs every `chk` (160 examples) and must print `0 failed`; it also checks the 225 quiz questions. Use exact numbers (`Rational`), real or positive symbols where needed, and a complex symbol (`symbols('w')`) for complex roots.

## Glossary (`app/glossary.js`)

Entries are `[regex, topics|null, name{uz,ru,en}, meaning{uz,ru,en}]`.
- Order matters: longer patterns come first.
- Single letters need topic lists, because `n` means different things in different topics.
- A label gets a "?" only if at least one entry matches.

## Quiz lessons (`content/quiz/`)

- Content is in `lessons.py` / `lessons_extra.py`, with RU/EN in `translations_sem1.py`, `translations_sem2a.py` and `translations_sem2b.py`. Keys look like `"S1-A12|c0|cap"`; `python3 build/extract_quiz_strings.py` lists them all.
- After editing, run `python3 tests/check_maths.py` and rebuild.

## New scene

1. Add `SC.myKey` in `app/scenes.js` (see the contract in ARCHITECTURE.md).
2. Add handles and layers in `app/interact.js` (`ext('myKey', {...})`).
3. Set `sc='myKey'` on the topic.
4. Rebuild, run `tests/check_site.py` (every handle must drag) and `tests/tools/contact_sheets.py` (look at the contact sheet).
