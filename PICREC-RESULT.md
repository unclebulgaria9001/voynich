# Picture counts and the recipe text: the result

Run once on 27 December 2026 (UTC, Coordinated Universal Time; 00:16 on 27 December in US Eastern
time), by the plan in [PICREC-PLAN.md](PICREC-PLAN.md). The plan was published first, in commit 1c76cdc at 05:05:54
UTC, and was confirmed live on both public copies at 05:06:12 and 05:06:13 UTC. The run started at 05:16:14 UTC, about
ten minutes later.

## The answer

Nothing. On the open recipe pages, a row with more drawings does not get a longer passage beside it, as far as a
strong link goes. The other two questions were fixed at "cannot tell" before the run, because there was too little to
test. No word of the manuscript is given a meaning, whatever the result.

- Q1, does the amount of text beside a row follow the number of drawings in that row: nothing.
- Q2, which drawings get a label: cannot tell (fixed by the plan).
- Q3, does the label change with the kind of drawing: cannot tell (fixed by the plan).

One test was run, as planned, and that is the whole count.

**This rules out only a strong link.** A medium or weak one could still be there.

## The one test

The test used 17 rows on 6 open recipe pages (f88r, f88v, f89r1, f89r2, f89v2, f100r). For each row it took the number
of words in the typed passage beside that row, and the number of drawings in the row as counted by each of two
separate picture counters.

The number measured: on each page, how well "more drawings" goes with "more words" (a correlation, from -1 to 1),
times the page's number of rows, added over the pages. 0 means no link. A perfect link on every page would give 17
(14 for counter two, whose counts on f88v are the same for all three rows).

The chance value (p value) is how often a re-arrangement of the passages among the rows of the same page did at least
as well. Every one of the 15,552 possible re-arrangements was counted, so it is exact. Small means the real pages did
unusually well.

| Question | What was measured | Counter one: value, p | Counter two: value, p | Verdict |
|---|---|---|---|---|
| Q1: more drawings in a row, longer passage? | Words in the passage against drawings in the row, inside each page | 0.19, p 0.49 | 5.22, p 0.14 | nothing |
| Page position check (not a counted test) | The same, with "higher on the page" in place of drawings | -6.21, p 0.88 (one value, the same for both counters) | | not needed |
| Q2: which drawings get a label? | Not worked out | | | cannot tell (fixed by the plan) |
| Q3: label against kind of drawing? | Not worked out | | | cannot tell (fixed by the plan) |

The pass mark was 0.05, and both counters had to pass. Counter one's value is close to zero and its p is 0.49, so the
test fails on counter one alone. Counter two leans a little towards a link but is far from the mark (0.14).

The page position check would only have mattered if both counters had passed. For the record, its value is below zero:
on these pages the top passage is, if anything, a little shorter than the ones below it.

## Checks made before publishing

- Same code and data as the plan. The SHA-256 fingerprints (a fingerprint changes if even one character of a file
  changes) of `src/picrec_real.py`, `src/picrec_core.py`, `src/loader.py`, `results/picrec_planted.json` and the two
  counts (`results/blindcount/counter_one.json`, `counter_two.json`) were worked out again after the run, in the
  private working copy and in the public copy. All six still equal the fingerprints printed in the plan (`2ca7e27e...`,
  `b3e11243...`, `a9f70aab...`, `63dd3972...`, `b9fbd64d...`, `909255a7...`).
- Run after the plan was live. The dated checks are in [results/picrec_plan_live.txt](results/picrec_plan_live.txt):
  the plan was seen live on both public copies at 05:06:12 and 05:06:13 UTC, with the served run script matching the
  local fingerprint, and again on both at 05:16:13 and 05:16:14 UTC. The go file
  ([results/picrec_go.txt](results/picrec_go.txt)) holds 2026-12-27T05:16:14Z, in the same second as the last check.
  The result file was written within the next second.
- Run once. The run script refuses to start if its result file already exists. It was not run again.
- The statistic and both p values were worked out again from the numbers saved in the result file, with separate,
  simpler code (every re-arrangement listed by hand, no shared code). They came out the same: 0.1903 and 0.48663,
  5.2237 and 0.13812, and the position check -6.2059 and 0.88194, all out of 15,552 re-arrangements. The passage word
  counts themselves were not counted again, because that would mean reading the real pages a second time.
- Verdict worked out again by the plan's rules. The power bar: the planted power at the strong link is 0.7595 in the
  proof file, above the 0.6 bar, so Q1 could give a real answer. Both counters must be at or below 0.05: counter one
  is 0.49, so the answer is "nothing", and the position check is not reached. Q2 and Q3 are "cannot tell" by rule.
  That is the same as the result file.

No mismatch was found.

## What "nothing" means, and what it does not

The rates below are from the plan's proof on fake pages that keep the real rows and the counters' real drawing counts.

- A strong link (inside a page, more drawings nearly always going with a longer passage, a correlation of about 0.8)
  would have been found about 97 times in 100 when the true drawing counts are known, and 76 times in 100 when they
  are unsure in the way the two counters disagree.
- A medium link (about 0.5) would have been found under half the time: 44 in 100, or 30 if the counts are unsure.
- A weak link (about 0.3) would have been found rarely: 17 in 100, or 13.

So this rules out only a strong link, on 17 rows of 6 pages.

It does not rule out:

- a medium or weak link;
- a link with lines rather than words, or with the labels rather than the passage;
- a link hidden by the layout. If the scribe filled the space beside each jar, passages would be about the same size
  even if they did discuss the drawings. "Nothing" cannot tell "no link" from "the space set the length";
- a link on the pages left out (f100v, f101r and f101v, which have one passage area for the whole page, and f89v1,
  which only one counter described) or on the held-back pages.

## Why Q2 and Q3 are "cannot tell"

Both were fixed at "cannot tell" in the plan, before the run, and nothing was worked out for them.

- Q2 (which drawings get a label). The drawings with no word beside them come as whole rows or a whole page: all of
  f101r, the bottom row of f101v, and one margin drawing on f88r. Inside the rows that have labels, the two counters do
  not agree that any single drawing lacks one. A test that compares drawings inside a row has nothing to work with.
- Q3 (label against kind of drawing). Only 14 labels could be matched one to one to drawings, and both counters call
  every one of those drawings a whole plant. There is no other kind to compare with.

## A caution on every label test so far

Joining the picture counts to the typed text showed two things.

- The passages are paired well. The typed paragraph line counts matched the counters' line counts in 33 of 42
  comparisons, and were one line off in the other 9. None was off by more.
- The labels are not. The number of typed labels in a row equals the number of drawings with a word beside them in
  only 6 of 22 groups (counter one; 6 of 20 for counter two). Often there are more typed labels than drawings with a
  word, and some drawings seem to carry two or three words.

This matters for every label test so far, including the recipe-label and row-label tests: the typed rows of labels do
not line up drawing by drawing with the pictures. A label's "row" is reasonably sure; which drawing it belongs to
mostly is not.

## A slip before the run: not fully blind

The plan records this, and it is repeated here plainly. Before the run, while checking that the code worked on
stand-in pages, the plan's author built the stand-in passages line by line, so they followed the real line counts.
That gave a rough, line-based look at the real comparison. It showed no positive link (p about 0.87 for counter one
and 0.59 for counter two).

Nothing was changed after that. The fingerprints were taken before it, and they still match. But the run was
therefore not fully blind, and a reader should weigh the "nothing" with that in mind.

## Other limits

- The counters could see the writing. They were told not to read it, but it was not covered.
- Counts of drawings are judgements where plants are joined by thin lines. One counter notes a row that could be 5 or
  7.
- The counters are two AI models (Claude Opus and Claude Sonnet), not people, and may share blind spots.
- Six recipe pages are held back and were not used: the two leaves f99 and f102 (pages f99r, f99v, f102r1, f102r2,
  f102v2 and f102v1). They were never loaded or counted.
- No meaning was read into any word. The run saved word counts, drawing counts and p values only, never a word.
- The passage words come from one typed copy (Zandbergen-Landini). Uncertain spaces are taken as word breaks.

## Beside the earlier results

Put together with the recipe-label test ([RECIPE-RESULT.md](RECIPE-RESULT.md)) and the row-label test
([ROWLAB-RESULT.md](ROWLAB-RESULT.md)): labels are rare words; they are not reused in the passage beside them; labels
in the same row do not share beginnings or endings; and now, passages do not grow with the number of drawings, as far
as a strong link goes. This test was prompted by a public video which said that the passages keep their size while
the number of drawings changes. This result is consistent with that, and does not prove it.

## Changes from the plan

None found. The code that ran has the plan's fingerprints. The run used the 17 rows on 6 pages, both counters' drawing
counts, the exact re-arrangement test, the position check and the pass mark of 0.05, as listed in the plan.

## What the test count becomes

1 test on the real book, as the plan said. The tests ledger floor rises to at least about 5,473
([TESTS-LEDGER.md](TESTS-LEDGER.md)), and the run is one new row in [TRIED.csv](TRIED.csv).

## Files

- Result: [results/picrec_real.json](results/picrec_real.json) (each row's word count and drawing counts, the two p
  values, the position check and the verdicts). It holds only numbers, page names and settings.
- Console log: [results/picrec_real.out](results/picrec_real.out).
- Timing: [results/picrec_plan_live.txt](results/picrec_plan_live.txt) (the dated checks) and
  [results/picrec_go.txt](results/picrec_go.txt) (the start time in UTC).
- Code, counts and proof (published with the plan): `src/picrec_real.py`, `src/picrec_core.py`, `src/loader.py`,
  [results/blindcount/](results/blindcount/), [results/picrec_planted.json](results/picrec_planted.json),
  [results/picrec_join.json](results/picrec_join.json).
- Plan and proof on fake pages: [PICREC-PLAN.md](PICREC-PLAN.md).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Page photographs the counters used: Beinecke MS 408 scans, https://collections.library.yale.edu/catalog/2002046 .
- Holm correction (over one test it leaves the mark at 0.05): S. Holm, "A simple sequentially rejective multiple test
  procedure", Scandinavian Journal of Statistics, 1979, https://www.jstor.org/stable/4615733 .

AI wrote and ran this, and no person has checked it.
