# Editing content

## A topic's text (`src/topics1-3.py`)

```python
T(id='2.5', ch=2, pg=57, les=[], sc='deriv', col='#1aa58b',
  t=(uz, ru, en), sub=(uz, ru, en), why=(uz, ru, en),
  th=[(uz, ru, en) × 4],
  ex=[dict(q=..., s=[...], a=..., chk=lambda: <SymPy boolean>) × 3])
```
- `q`, `s[i]` and `a` may be one string when they are formulas only, or a `(uz, ru, en)` tuple when they contain words. Never mix languages inside one string like "ham shunday / тоже / same".
- LaTeX goes inside `$...$`. Use raw strings `r"..."`. In non-raw strings, double every backslash (`\\varepsilon`): `\v` and `\d` are escape traps.

## History, uses and examples 4–5 (`src/more1-4.py`)

```python
M('2.5', hist=(uz, ru, en), uses=[(uz, ru, en) × 4], ex=[2 examples with chk])
```

## Verification

`python3 src/more4.py` runs every `chk` (160 examples) and must print `0 failed`. Use exact numbers (`Rational`), real or positive symbols where needed, and a complex symbol (`symbols('w')`) for complex roots.

## Glossary (`src/glossary.js`)

Entries are `[regex, topics|null, name{uz,ru,en}, meaning{uz,ru,en}]`.
- Order matters: longer patterns come first.
- Single letters need topic lists, because `n` means different things in different topics.
- A label gets a "?" only if at least one entry matches.

## Old quiz lessons (`src/legacy/`)

- Content is in `content.py` / `content2.py`, with RU/EN in `tr1.py`, `tr2a.py` and `tr2b.py`. Keys look like `"S1-A12|c0|cap"`.
- After editing, run `python3 src/legacy/verify.py` (225 questions) and rebuild.

## New scene

1. Add `SC.myKey` in `scenes.js` (see the contract in ARCHITECTURE.md).
2. Add handles and layers in `interact.js` (`ext('myKey', {...})`).
3. Set `sc='myKey'` on the topic.
4. Run `tests/t3.py`, `t6.py` (every handle must drag) and `t5.py` (look at the contact sheet).
