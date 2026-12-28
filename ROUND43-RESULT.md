# Round 43, is a row of plants a recipe for its jar? The result

*28 December 2026. Run once at 21:44 UTC, after the [plan](ROUND43-PLAN.md) was public. No word is given a meaning. AI wrote this, and no person has checked it.*

## The answer

**Nothing on five questions, and "cannot tell" on the sixth.** The jar's word is not built from its plants' words by any of the rules we tried, and the passages do not name their whole row.

The sixth asked for a list like "1 sunflower, 3 roots, 2 daisies". It came closer than the others, but not over the mark.

| Test | Question | Rows | Size | Needed for a lead | Chance value | After correction for six tests | Verdict |
|---|---|---|---|---|---|---|---|
| SHARE | Do the jar word and its plant words share pieces? | 27 | -0.03 | 0.16 | 0.84 | 1.00 | nothing |
| BUILD | Can the jar word be built from its plant words? | 27 | 0.00 | 0.71 | 0.51 | 1.00 | nothing |
| COUNT | More plants, a longer jar word? | 27 | -0.10 | 0.35 | 0.79 | 1.00 | nothing |
| RECIPE | Does the passage name its whole row? | 33 | 0.01 | 0.49 | 0.42 | 1.00 | nothing |
| JOIN | One small word, like "and", more often where there are more plants? | 30 | -0.13 | 0.26 | 0.92 | 1.00 | nothing |
| **AMOUNT** | **A common word just before a rare one, more often where there are more plants?** | 30 | **0.50** | 0.48 | **0.012** | **0.073** | **cannot tell** |

## The one that came close

- By luck alone, a figure this strong turns up about 1 time in 80 for one test. We ran six, so about 1 time in 14. The mark was 1 in 20.
- By the plan's rule that is "cannot tell". It is **not** a sign that the book holds lists of amounts.
- We cannot check it on fresh pages. All the recipe pages have now been used.
- The rule asks only for "very common, then rare". Other habits of the writer could make the same pattern.

## What it does not rule out

A reader pointed this out while the run was starting: **a recipe may say "put all of these in the jar" and never name the plants**, except when one needs its own instructions.

- RECIPE cannot see that. It only asks whether the plants are named.
- It would fit one thing we know: labels hardly ever stand in their own page's text (59 of 669), and no jar word does.
- That kind of recipe should repeat its instruction from row to row. An earlier test found almost no set phrases in the book: 1 to 3 in 1,000, against about 200 in 1,000 in a cookery book of the 1300s ([RECIPES.md](RECIPES.md)). A cipher that writes the same words in different ways would hide them.
- A test of its own is on the [backlog](BACKLOG.md).

Also not ruled out: a cipher with several spellings for each sign, a rule on only 1 row in 4, and plain lists on fewer than nearly all rows.

## One page, with everything marked

![Page 88r with its jars, plants and labels boxed and its repeated words marked](docs/page88r-boxes.jpg)

- Pink: a jar and its word. Blue, dashed: a plant and its label.
- The same letter is the same word. White boxes: words that are in all three passages of the page. There are three such words, on 15 places.
- Yellow "N?": one of the 12 commonest words, just before a rare word. This is what AMOUNT counts. It does not mean "number".
- One plant label on this page is also in its own row's text (plant 2.3, thick yellow line).
- There is no mark that looks like a comma in the typed copy, so none could be flagged.
- The flags follow counting rules (`src/round43_page.py`). The drawings and labels were boxed by eye. On this page alone, rows 1 and 2 both have 5 plants, but 2 and 7 "N?" places. So one page shows nothing by itself.

Photo: [Beinecke MS 408, Yale University](https://collections.library.yale.edu/catalog/2002046). Word positions: Ryan Allen, [Voynich glyph map](https://ryanallen.com/voynich/) (CC BY 4.0), with boxes from the Voynichese project.

## Files

`results/round43/result.json` (figures), `results/round43/proof.json` (the trial), `results/round43/page88r.json` (the flags, by place). The run is on record in `runs/`.
