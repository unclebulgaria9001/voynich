---
name: mystery-text-structure
description: Describe how a mystery text is built, with no fitting - word shape and slots, the line as a unit, line starts and ends, the link between neighbouring words and whether it crosses a line break, place in the line, near copies, page and section settings, scribe and sheet where known - each against a shuffle null. Use after the quick exits and cipher tests have not ended the run; every later step is chosen from what this finds.
---

# Mystery text: structure

## Purpose

Find out how the text was put on the page before testing what kind of text it is. These tests are cheap (no
built texts, no fitting) and they decide which later tests are worth running. In the Voynich project they gave
the most solid findings: the line is a unit, a word's place changes its spelling, and pages have settings.

## What you need

The explore half of the text (`any_loader.load(file, "explore")`), its page labels if any (section, scribe,
sheet), and the shelf texts wrapped into lines the same way as positive controls.

## Steps

Each test is: a number on the text, the same number on a shuffle that keeps what it should keep, the same number on
a shelf text wrapped into lines. Write the claim and the mark in the plan before running.

1. **Word shape.** Which signs sit first, middle and last in a word; are words built from slots (a front part, a
   middle and an ending)? Template: `src/ideas_common.py` (the "ends", "starts", "place" numbers).
2. **The tie between neighbouring words.** How much the last sign of a word tells about the first sign of the next
   (M3 in the frozen measures), and how much the whole word adds beyond its last sign. Templates: `src/tie.py`,
   `src/grid_run.py`.
3. **Does the tie cross a line break?** In wrapped prose a line break is only where the page ran out, so the link
   carries across in full. If each line was built on its own, it stops. Null: shuffle line order inside a page.
   Positive control: shelf prose wrapped into the same line lengths. Template: `src/linebreak_run.py`.
4. **Line starts and ends.** Do line-first and line-last words differ from the rest (extra signs, special endings)?
   Does a line avoid starting with the same sign as the line above? Templates: `src/linestarts_kill.py`,
   `src/linestarts_describe.py`, `src/opener_run.py`, `src/swap_run.py`.
5. **Place in the line.** Do spellings drift from left to right? Compare matched words only. Template:
   `src/place_run.py`.
6. **Near copies.** Share of words one sign away from one of the last few words (M10), and where the source sits
   (the line above, the same place in the line?). Templates: `src/nearcopy_run.py`, `src/geometry_run.py`,
   `src/under_run.py`, `src/stacking_run.py`.
7. **Page and section settings.** Does a page lean to one spelling of a pair across unrelated words? Find candidate
   pairs (two endings or two signs that swap in otherwise equal words) on the explore half. Then, if labels exist:
   do the settings follow the scribe, the section, the place in the book, the folded sheet? Templates:
   `src/pagetail_run.py`, `src/hands_run.py`, `src/sheets_run.py`.
8. **Is it the book or the transcriber?** For the two or three findings everything else rests on, check them against
   the page images (counting strokes or widths by program), or against a second transcription. Templates:
   `src/strokes_run.py`, `src/width_run.py`. Only with images you have the right to use.

## Pass marks and stop conditions

- A habit is **real** only if it beats its shuffle null in the explore half and again in the check half (claims
  written down before the check half is loaded), and is said with how many tests were run.
- **STOP with "behaves like a natural language in an unread script"** if the text sits inside the shelf languages'
  range on at least 8 of the 10 frozen measures (shelf texts cut to the same shape) and the tie carries across line
  breaks like prose. Statistics cannot read an unknown language: the next step is cribs or bilingual sources
  (`mystery-text-cribs`), not more rounds.
- Otherwise hand on a short list of the habits found, with sizes, to choose the kind-of-text tests.

## What to write down

One results page per test (see `mystery-text-write-up`), the JSON outputs, a row per test in `TRIED.csv`.

## Common mistakes

- A shuffle that moves words away from line ends when the measure is about line ends (it fakes a signal).
- Mixing two writing styles or scribes: run them apart first.
- Calling a habit new without searching what others found (the Voynich line-start habit and the left-right drift
  were both found by others first).
- Page drift: a page-level difference can fake a word-level one; test inside pages.

## Ethics and safety

Respect each source's licence (images especially), keep the held-back part closed, report failures, no meanings,
never say "solved".
