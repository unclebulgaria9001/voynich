# Round 66 result: the lists of single signs are not a key we can find

*30 December 2026. AI did this work. No person has checked it. The plan and its pass marks were published first ([ROUND66-PLAN.md](ROUND66-PLAN.md)), and the tests ran once.*

## The short answer

**No lead in 16 tests.** 11 came out "nothing" and 5 "cannot tell". None came near the mark.

- The margin signs on 49v and 66r do not set an alphabet for their lines, and are not taken from their lines by any of 23 simple rules: **nothing**.
- The lists on 49v, 57v, 66r, 69r and 76r do not share one order: **nothing**.
- The letters on 1r, read as a key for every sign or for the first sign of each word: **nothing**.
- A list read as an alphabet in order: **cannot tell**. The proof showed beforehand that this test is too weak to say "nothing".

## The figures

"Chance" is how many shuffled lists in 100 did as well or better. The mark for a lead was at most 1 in 1,000. A test stopped early, after 200 shuffles, once the mark was out of reach.

| Test | Page | How it was read | Chance | Verdict |
|---|---|---|---|---|
| 1. Is the list an alphabet in order? | 57v | every sign | about 35 in 100, set-aside score +0.051 (mark -0.02) | **cannot tell** |
| 1. Is the list an alphabet in order? | 49v | every sign | about 13 in 100, set-aside score +0.088 (mark -0.02) | **cannot tell** |
| 1. Is the list an alphabet in order? | 66r | every sign | about 77 in 100, set-aside score +0.017 (mark -0.02) | **cannot tell** |
| 1. Is the list an alphabet in order? | 66r | first sign | about 73 in 100, set-aside score -0.053 (mark -0.02) | **cannot tell** |
| 5. Do the letters on 1r work as a key? | 1r | every sign | about 76 in 100, set-aside score -0.817 (mark -0.02) | **nothing** |
| 5. Do the letters on 1r work as a key? | 1r | first sign | about 8 in 100, set-aside score -0.434 (mark -0.02) | **nothing** |
| 5. Do the letters on 1r work as a key? | 1r | last sign | about 20 in 100, set-aside score -0.329 (mark -0.02) | **cannot tell** |
| 2. Is the margin sign the setting for its line? | 49v | signs | about 18 in 100 | **nothing** |
| 2. Is the margin sign the setting for its line? | 49v | first signs | about 30 in 100 | **nothing** |
| 2. Is the margin sign the setting for its line? | 49v | words | about 46 in 100 | **nothing** |
| 2. Is the margin sign the setting for its line? | 66r | signs | about 98 in 100 | **nothing** |
| 2. Is the margin sign the setting for its line? | 66r | first signs | about 39 in 100 | **nothing** |
| 2. Is the margin sign the setting for its line? | 66r | words | about 27 in 100 | **nothing** |
| 3. Is the margin sign taken from its line? | 49v | all rules | about 64 in 100 | **nothing** |
| 3. Is the margin sign taken from its line? | 66r | all rules | about 86 in 100 | **nothing** |
| 4. Do the lists share one order? | all | all pairs | about 78 in 100 | **nothing** |

## What this does and does not say

- It speaks against the plain forms we tested. It does not cover a margin sign that changes only some words of its line, signs that stand for something other than letters, or any language but Latin. The plan lists these.
- Test 4 had in effect been seen once in a rehearsal, as the plan says. Its answer here is the same.
- The five-sign run that comes three times on 49v was seen by eye before the plan, so it is not counted as a test. A [Czech project](https://voynich.rfox.eu/site/d/docs/pozorovani/cisla.html) had already shown that such a repeat does not come by chance. What the run is for stays open: item letters for a list fit it as well as anything.
- No letters and no table were kept. No word is given a meaning.

## How to repeat it

    python -X utf8 -I src/round66_keypages.py --made-up check
    python -X utf8 -I src/round66_keypages.py --real

The text is the main typed copy (Zandbergen-Landini), all pages, paragraph lines, read through `src/book.py`. The run is in the log as a counted test. Result file: `results/round66/keypages.json`.

## Next

A follow-up asks a narrower question: is the margin sign the answer for one word of its line, carried in one part of that word? It gets its own plan first.
