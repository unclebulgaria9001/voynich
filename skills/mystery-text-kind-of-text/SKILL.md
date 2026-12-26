---
name: mystery-text-kind-of-text
description: Test what kind of text a mystery text could be by building texts of each kind in its own page and line shape and scoring them on measures they were not fitted to - numbers or data, lists, glossaries and inventories, recipes, verse, shortened (abbreviated) writing, word symbols, fillers, memory ciphers, and many-spellings ciphers. Use after mystery-text-structure, choosing and ordering the kinds by what the structure showed.
---

# Mystery text: kind of text

## Purpose

Ask "could it be a list? numbers? recipes? verse?" with a fair test: make real texts of that kind (or a cipher of
them), pour them into the mystery text's own lines, and see whether they land where it does on measures that were
not used to build them.

## What you need

- The structure findings (they decide the order: a text whose lines are units makes lists and verse the first
  candidates; strong slot order makes numbers and word-symbol codes worth trying).
- Example texts of each kind, public domain or openly licensed, recorded in `SOURCES.md`.
- The explore half for building and claims; the check half, once, for confirming.

## Steps

1. **Order the kinds** by how likely the structure makes them, times how cheap they are. Write the order and why.
2. **For each kind:**
   - Build or collect at least three texts of the kind, plus the same texts in a simple cipher.
   - Pour them into the mystery text's own line lengths (`controls.pour(words, shape)`), and also set them one entry
     a line on pages as full as the text's.
   - Measure them with the frozen measures and the kind's own direct tests (a list is sorted or has unique first
     words; recipes repeat set phrases and opening words; numbers rise and fall along a line).
   - Score with a distance in units of each measure's spread over the shelf (template: `Yardstick` in
     `src/ideas_common.py`).
3. **Templates** (Voynich-specific; change the loading and the sign splitting): numbers `src/numbers_make.py`,
   `src/numbers_run.py`; recipes `src/recipes_make.py`, `src/recipes_run.py`; lists `src/lists_make.py`,
   `src/lists_run.py`, `src/lists_book.py`; shortened Latin, word symbols, fillers, pen strokes, reading order
   `src/ideas_*.py`; many-spellings cipher and number code `src/verbose_make.py`, `src/verbose_run.py`.
4. **Write claims for the check half** (which kinds miss, on which measures), then run the check half once.

## Pass marks and stop conditions

- A kind is **ruled out** when every built text of it misses the mystery text on measures it was not fitted to, in
  both halves. Say "ruled out as built", and name what was not built.
- **STOP with a verdict** if one kind lands inside the range on all hard measures in both halves:
  "behaves like a <kind>". Then confirm once on the held-back part (`mystery-text-maker` rules) before reporting.
- Give every kind the same number of tries. Nonsense makers get the same effort as ciphers.

## What to write down

A row in `TRIED.csv` per text and setting; one results page per kind; the order you chose and why.

## Common mistakes

- Testing a kind only in its own lines, or only poured into the text's lines: do both.
- One example text per kind: a result that rests on one book is weak.
- Building the kind from the mystery text's own counts, then "finding" it matches.

## Ethics and safety

Only freely shareable example texts. Keep the held-back part closed. Report every kind that failed. No meanings,
never say "solved".
