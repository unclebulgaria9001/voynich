# The row-label test: the result

Run once on 27 December 2026 (UTC, Coordinated Universal Time; still 26 December in US Eastern time), by the plan in
[ROWLAB-PLAN.md](ROWLAB-PLAN.md). The plan was published first, in commit 5b5a695 at 04:27:06 UTC, and was confirmed
live on both public copies at 04:27:23 and 04:27:24 UTC. The run started at 04:37:26 UTC, about ten minutes later.

## The answer

All three questions gave "nothing". None of the 9 tests passed the pass mark. No word of the manuscript is given a
meaning, whatever the result.

- Row question, do labels in the same row look more alike than labels in other rows of the same page: nothing.
- Page question, do labels on the same page (in different rows) look more alike than labels on other pages: nothing.
- Neighbour question, do labels typed next to each other look more alike than labels further apart in the same row:
  nothing.

Nine tests were run, as planned, and that is the whole count. None passed. Not one was even under 0.05 before the
correction for running several tests.

## The nine tests

"Labels" here are the 124 small words beside the plant-part drawings on nine of the ten open recipe pages (f101r has
none). Jar words are left out, as the plan says.

A "chance value" (p value) is how often a shuffle did at least as well as the real pages; small means the real pages
did unusually well. "Value by chance" is the average over 10,000 shuffles. The three measures are: same beginning
(the two labels start with the same two signs), same ending (they end with the same two signs), and spelling
closeness (0 means nothing alike, 1 means the same word). For the neighbour tests the number is a difference:
neighbours minus other pairs in the same row, so 0 means no difference.

| Test (plain name) | What was measured | The book's value | Value by chance | Chance value (p) | Passed the pass mark? |
|---|---|---|---|---|---|
| Same beginning in a row (R_first) | Share of label pairs in the same row with the same first two signs | 0.087 | 0.095 | 0.60 | no |
| Same ending in a row (R_last) | Share of label pairs in the same row with the same last two signs | 0.038 | 0.052 | 0.78 | no |
| Spelling closeness in a row (R_spell) | Average spelling closeness of label pairs in the same row | 0.207 | 0.214 | 0.72 | no |
| Same beginning on a page (P_first) | Share of label pairs on the same page, different rows, with the same first two signs | 0.097 | 0.069 | 0.059 | no |
| Same ending on a page (P_last) | The same with the last two signs | 0.047 | 0.059 | 0.79 | no |
| Spelling closeness on a page (P_spell) | Average spelling closeness of label pairs on the same page, different rows | 0.208 | 0.211 | 0.61 | no |
| Same beginning, next-door labels (N_first) | Same first two signs: neighbours minus other pairs in the row | 0.013 | 0.001 | 0.44 | no |
| Same ending, next-door labels (N_last) | Same last two signs: neighbours minus other pairs in the row | 0.031 | 0.000 | 0.14 | no |
| Spelling closeness, next-door labels (N_spell) | Spelling closeness: neighbours minus other pairs in the row | 0.011 | 0.000 | 0.36 | no |

In each average, every row (or page) counts once, whatever its size. The row and page questions use the 7 pages with
two or more rows (20 rows, 92 labels); the neighbour question uses the 22 rows with three or more labels.

The pass mark was the Holm method (a correction for running several tests) across all nine, with an overall
false-alarm limit of 0.05. Sorted from smallest up, the first p value must be at most 0.05 ÷ 9 = 0.0056. The smallest
here is 0.059, so it fails, and by the Holm rule all the others fail with it.

One number came nearer than the rest: same beginning on a page, 0.059 before any correction. It is not a pass. It is
more than ten times the first Holm mark, and it is not even under 0.05. It is reported here as a number only; no
meaning is drawn from it.

## Checks made before publishing

- Same code as the plan. The SHA-256 fingerprints (a fingerprint changes if even one character of a file changes) of
  `src/rowlab_real.py`, `src/rowlab_core.py` and `src/loader.py`, and of the planted proof the run reads
  (`results/rowlab_planted.json`), were worked out again after the run, in the private working copy and in the public
  copy. All four still equal the fingerprints printed in the plan (`6a1313ea...`, `46a7e7eb...`, `a9f70aab...`,
  `eb432000...`).
- Run after the plan was live. The plan was committed at 04:27:06 UTC. The dated checks are in
  [results/rowlab_plan_live.txt](results/rowlab_plan_live.txt): the plan was seen live on both public copies at
  04:27:23 and 04:27:24 UTC, with the served run script matching the local fingerprint, and again on both at 04:37:25
  UTC. The go file ([results/rowlab_go.txt](results/rowlab_go.txt)) holds 2026-12-27T04:37:26Z, one second after the
  second check. The result files were written at 04:37:27 UTC.
- Two extra checks made by mistake. The same file also has two live checks at 04:41:29 UTC, after the run. They were
  made because the background job was reported stopped for low memory, before it was known that the run had already
  finished. They only re-read the published plan and run script; they did not run anything. The file says so in a
  note.
- Run once. The run script refuses to start if its result file already exists. It was not run again.
- Verdicts worked out again by hand from the result file, using the plan's rules: no test passes Holm (above); a
  question gives "lead" only if one of its own three tests passes, otherwise "nothing"; every question had planted
  power of 1.0 (100%) at the strong effect, above the 0.6 bar, so none is "cannot tell" by rule. That gives row
  nothing, page nothing, neighbour nothing, the same as the result file.
- Every p value equals (1 + shuffles at or above) ÷ 10,001, as the plan's formula says (for example 0.059 is
  595 ÷ 10,001).
- The pages, rows and label lengths in the result file are the same as those printed in the plan (124 labels on 9
  pages; 210 same-row pairs, 395 same-page different-row pairs, 102 neighbour pairs).

No mismatch was found.

## What "nothing" means for each question, and what it does not

The rates below are from the plan's proof on fake pages with the real layout.

### Row question: nothing

What this rules out: a two-sign beginning or ending shared inside each row, and different between rows, carried by
about half of a row's labels or more. When 8 in 10 of a row's labels carried it (the strong effect), the test found
it every time (100%). When half did (the medium effect), it found it 86% of the time for a beginning and 93% for an
ending. So a strong or medium shared beginning or ending inside a row would very likely have been found, and was not.

What it does not rule out:

- a weak one: when about 3 labels in 10 carried it, the test found it only about 1 time in 4 (27% for a beginning, 26%
  for an ending). So a weak shared part would be missed about three times in four;
- rows that are not what we guessed. The rows come from the order in which the transcriber typed the lines, not from
  the pictures. If each row edge is off by one label, power at the medium effect falls from 86% to 33%;
- a shared part of one sign, a part in the middle of a word, or a part spelled differently from label to label;
- a part that is the same on every row (such as one word used for the same kind of plant part on every page). That is
  not a row effect, and this test, by design, cannot see it;
- labels that carry meaning in some way other than spelling.

### Page question: nothing

What this rules out: a page habit, a two-sign beginning or ending carried by about half of a page's labels or more
(found 96% of the time at that strength, 100% at 8 in 10). It does not rule out a weaker habit (found 38% of the time
at 3 in 10).

### Neighbour question: nothing

What this rules out: a label partly copied from the one just before (one sign changed) in about 3 labels in 10 or
more. The test found such copying every time at 6 in 10 (100%) and 96% of the time at 3 in 10. So neighbours copying
each other at strong or medium rates would have been found. Rarer copying, about 15 labels in 100, was found only 46%
of the time.

## Beside the earlier recipe result

The recipe-label test ([RECIPE-RESULT.md](RECIPE-RESULT.md)) looked at the same pages. Putting the two together:

- label words are rare in the book's running text (that test's one "lead");
- they are not reused in the paragraph beside their own row, or on their own page, more than chance;
- and now, labels in the same row do not share beginnings or endings, or spelling, more than labels in other rows of
  the same page.

So nothing found so far shows the labels of one row forming a set, in the way "root of X, leaf of X, flower of X"
would share a part. This does not show that they don't: a weak shared part, rows grouped differently from typing
order, or a set marked in some other way would all be missed.

## Limits, carried over from the plan

- Ten open recipe pages only, with 124 plant-part labels. The row question had only 20 rows on 7 pages.
- Six recipe pages are held back and were not used: the two leaves f99 and f102 (pages f99r, f99v, f102r1, f102r2,
  f102v2 and f102v1). They were never loaded or counted.
- The rows come from typing order and have not been checked against the pictures. On f100r, f100v and f101v there
  are no jar words, so a "row" there is a whole block of labels.
- No meaning was read into any word. The run saved counts, averages and p values only, never a word.
- The fake pages used to measure power were built from real label words elsewhere in the book, placed at random.
  Real recipe labels may share more or less by habit than these fakes do.

## What could come next

Two independent counts of the same pages, made from the pictures, now exist in the private working copy. They are not published here; checking and publishing them is a
separate job. A later test, planned and published in advance like this one, could use rows taken from the pictures
instead of typing order. That would answer the biggest open weakness above. Nothing of that kind has been run.

## Changes from the plan

None found. The code that ran has the plan's fingerprints. The run used 10,000 shuffles a test, seed 20261231, Holm
at 0.05 across the 9 tests, and the open pages, rows and counts listed in the plan.

## What the test count becomes

9 tests on the real book, as the plan said. The tests ledger floor rises to at least about 5,472
([TESTS-LEDGER.md](TESTS-LEDGER.md)), and the run is one new row in [TRIED.csv](TRIED.csv). The plain count of jar
words (`src/recipe_jar_describe.py`) has no chance test and is not counted.

## Files

- Result: [results/rowlab_real.json](results/rowlab_real.json) (every test, the Holm outcome and the verdicts). It holds
  only numbers, page names and settings.
- Console log: [results/rowlab_real.out](results/rowlab_real.out).
- Timing: [results/rowlab_plan_live.txt](results/rowlab_plan_live.txt) (the dated checks, with the note on the two made
  after the run) and [results/rowlab_go.txt](results/rowlab_go.txt) (the start time in UTC).
- Code: `src/rowlab_real.py`, `src/rowlab_core.py`, `src/loader.py` (published with the plan).
- Plan and proof on fake pages: [ROWLAB-PLAN.md](ROWLAB-PLAN.md).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- Edit distance: V. I. Levenshtein, "Binary codes capable of correcting deletions, insertions, and reversals", Soviet
  Physics Doklady, 1966 (a standard method; no outside code was used).
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .

AI wrote and ran this, and no person has checked it.
