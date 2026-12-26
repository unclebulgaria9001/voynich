---
name: mystery-text-intake
description: Get a new undeciphered or mystery text (a cipher, an unread script, a made-up script) into one plain format, record where it came from and its licence, set aside a held-back part before anything is looked at, and write the plan with predictions and pass marks first. Use at the very start of any study of a mystery text, before any counting.
---

# Mystery text: intake

## Purpose

Every later round depends on three things done here: a clean copy of the text in one format, a part of it locked away
for the last check, and a plan written before any result. Skipping this step is the most common way such studies fool
themselves.

## What you need

- The text as a transcription (typed signs), from a source you are allowed to use.
- Its source URL and licence (public domain, an open licence, or the user's own text).
- Optional labels: page or folio names, section, scribe (hand), writing style, which pages have pictures, which
  lines are labels next to pictures.
- Python 3.11 with numpy, and the project scripts (`src/any_loader.py`, `src/loader.py`). Commands below run from
  the project folder.

## Steps

1. **Check the right to use it.** Write down the exact URL, the licence and the date. If the licence does not allow
   copying, keep the text on this computer only and do not publish it or any long piece of it. Never publish page
   images unless their licence allows it. Downloaded files go in their own new folder under `data/`, and are read
   only with `python -I`.
2. **Convert it to the plain format** (UTF-8, one written line per text line):
   - Words split on spaces. A blank line or a `#page <name> section=... scribe=... style=... leaf=...` line starts
     a page. `#para` marks the next line as a paragraph start. `@label ...` marks a picture label. `##` is a comment.
   - Signs: one character each by default. For syllable transcriptions (`KU-RO`) use `--signs sep:-`. For signs
     written with several characters (`ch`, `sh`) give a sign list file: `--signs list:signs.txt`.
   - Keep unsure readings as one marked sign (for example `?`), never guessed.
   - Write down every choice you made (which transcription, how unsure spaces and damaged signs were handled).
     A second transcription, if one exists, is kept for a later robustness check.
3. **Check the size.** Count signs and words:
   `python -I src/any_loader.py describe <file>`
   | Size | What it allows |
   |---|---|
   | under 1,000 signs (Dorabella, a Zodiac cipher) | Quick exits and classical cipher tests only. No held-back part: use planted texts as the check instead. Say "too short to tell" when a test has no power |
   | 1,000 to 10,000 signs | Quick exits, cipher tests, a few structure tests. Hold back 20% |
   | over 10,000 signs (Voynich, Rohonc, Seraphinianus) | Everything. Hold back 20 to 25% |
4. **Set aside the held-back part, before reading it.** This picks whole pages (or whole leaves or sheets, if the
   page markers carry `leaf=` or `sheet=`) at random with a fixed seed, and splits the rest into an "explore" half
   and a "check" half:
   `python -I src/any_loader.py setaside <file> --share 0.2 --seed <a number you write down>`
   It writes `data/any/<name>.split.json` and refuses to run twice. If the file has no page breaks, add
   `--lines-per-page 30`. From now on load the text only with `any_loader.load()`, which leaves the held-back
   pages out. Never open the raw file by eye again.
5. **Write the plan first** (a `PLAN.md` beside the text), for each step you will run:
   - the question, the data (explore half, check half), the method;
   - what each possible answer would look like (plain language, cipher, made-up filler, "cannot tell");
   - the pass mark, as a number, and what would fool you;
   - your guess, with a chance for each outcome.
   Date it. **Never move a pass mark after seeing a number.** If a mark turns out wrong, leave it and add a dated note.
6. **Start the record of everything tried**: a `TRIED.csv` with one row per idea, setting or key, failures included.

## Pass marks and stop conditions

- Stop and ask the user if the licence is unclear or forbids the use.
- Stop if the text cannot be put into lines and words without guessing most of the spaces: say so, and treat the
  spaces as unknown (one long line per page) in every later step.

## What to write down

Source and licence (a `SOURCES.md` line), conversion choices, the split file, the plan, `TRIED.csv`.

## Common mistakes

- Looking at the whole text "just to get a feel" before setting the held-back part aside.
- Holding back single pages when a scribe may have copied from the facing side: hold back whole leaves.
- Treating someone's section or scribe labels as facts. They are other people's judgement; say whose.
- Mixing two transcriptions or two writing styles into one file without a label.

## Ethics and safety

Respect each source's licence. Do not publish other people's images or text without the right to. Keep the
held-back part closed until the final check. Report failures as clearly as successes. No meanings for any word,
and never say "solved".
