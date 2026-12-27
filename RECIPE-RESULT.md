# The recipe-label test: the result

Run once on 27 December 2026 (UTC, Coordinated Universal Time; still 26 December in US Eastern time), by the plan in
[RECIPE-PLAN.md](RECIPE-PLAN.md). The plan was published first, in commit 1225073 at 03:33:32 UTC, and was confirmed
live on both public copies at 03:33:52 UTC. The run started at 03:45:00 UTC, about 11 minutes later.

## The answer

Three claims gave "nothing" and one gave a "lead". No word of the manuscript is given a meaning, whatever the result.

- Claim A, labels turn up in the paragraph beside their own row: nothing. Labels turn up in their own row's paragraph,
  and on their own page, no more often than chance.
- Claim B, labels are rare words: lead. Label words are much rarer in the book's running text than paragraph words of
  the same length. This was close to what was already known (see below), and it is the claim the plan itself called
  the least informative. A lead is not a finding.
- Claim C, jar words look like each other across pages: nothing.
- Claim D, recipe labels turn up in the first lines of the plant (herbal) pages: nothing. If anything they turn up
  there less often than chance, but that direction was not planned, so it is only an observation.

Seven tests were run, as planned, and that is the whole count. Two passed the pass mark (both for claim B) and five did
not.

## The seven tests

A "chance value" (p value) is how often a shuffle did at least as well as the real pages; small means the real pages
did unusually well. "Value by chance" is the average over 10,000 shuffles. A p value of 0.0001 is the smallest the
test can give: no shuffle out of 10,000 did as well.

| Test (plain name) | What was measured | The book's value | Value by chance | Chance value (p) | Passed the pass mark? |
|---|---|---|---|---|---|
| Label in its own row's paragraph (A_row) | Share of label words found in the paragraph paired with their row | 0.029 (3 of 105) | 0.028 | 0.62 | no |
| Label on its own page (A_page) | Share of label words found in their own page's paragraphs | 0.049 (7 of 143) | 0.056 | 0.76 | no |
| Label never seen in running text (B_unseen) | Share of label words that never occur in the running text | 0.671 (96 of 143) | 0.443 | 0.0001 | yes |
| Label seen at most once (B_atmost1) | Share of label words that occur at most once in the running text | 0.783 (112 of 143) | 0.563 | 0.0001 | yes |
| Jar words the same or one sign apart (C_same) | How often two jar words on different pages are the same or one sign apart, minus the same for two plant labels | -0.003 | -0.003 | 0.50 | no |
| Jar words with the same start or end (C_startend) | The same, counting pairs that share their first two or last two signs | 0.008 | 0.006 | 0.45 | no |
| Label in a plant page's first line (D_herbal) | Share of label words found in the first paragraph line of any open herbal page | 0.119 (17 of 143) | 0.262 | 1.00 | no |

"Running text" is all paragraph text of the open Currier A pages outside the recipe section: 6,720 words (Currier A is
one of the book's two writing styles; all ten open recipe pages are in it).

The pass mark was the Holm method (a correction for running several tests) across all seven, with an overall
false-alarm limit of 0.05. Sorted from smallest up, the first p value must be at most 0.05 ÷ 7 = 0.0071, the next at
most 0.05 ÷ 6 = 0.0083, the next at most 0.05 ÷ 5 = 0.01, and so on, stopping at the first that fails. The two
claim B values (0.0001 and 0.0001) pass the first two marks. The third smallest, 0.45, misses 0.01, so the rest fail.

## Checks made before publishing

- Same code as the plan. The SHA-256 fingerprints (a fingerprint changes if even one character of a file changes) of
  `src/recipe_real.py`, `src/recipe_core.py` and `src/loader.py` were worked out again after the run, in the private
  working copy and in the public copy. All three still equal the fingerprints printed in the plan
  (`b01f89d1...`, `15a6a173...`, `a9f70aab...`). The planted proof the run reads (`results/recipe_planted.json`) also
  still matches the plan's record (`096a3ad1...`).
- Run after the plan was live. The plan was committed at 03:33:32 UTC. Three dated checks are in
  [results/recipe_plan_live.txt](results/recipe_plan_live.txt): the publisher saw it live on both public copies at
  03:33:52 UTC; the runner re-checked the plan page and the served run script at 03:34:50 UTC; and at 03:45:00 UTC
  the run script as served online had the same fingerprint as the local one. The go file
  ([results/recipe_go.txt](results/recipe_go.txt)) holds 2026-12-27T03:45:00Z. So the run started 11 minutes after
  the plan was confirmed live. The result files were written at 03:45:02 UTC.
- Run once. The run script refuses to start if its result file already exists. It was not run again.
- Verdicts worked out again by hand from the result file, using the plan's rules: Holm as above (only the two claim B
  tests pass); claim A gives "lead" only if the row-level test passes, and its page-level test alone can give no more
  than "cannot tell" (neither passed, so "nothing"); claims B, C and D give "lead" if any of their tests passes. All
  four claims had planted power of at least 0.6 at the strong effect (100%, 100%, 99.5% and 96%), so none is
  "cannot tell" by rule. That gives A nothing, B lead, C nothing, D nothing, the same as the result file.
- Every p value equals (1 + shuffles at or above) ÷ 10,001, as the plan's formula says (0.0001 is 1 ÷ 10,001).
- Claim B's two book values were counted again by a separate short script that does not use the test's own code
  (`src/recipe_b_recount.py`, output [results/recipe_b_recount.json](results/recipe_b_recount.json)). It loads the open
  pages through the page loader, takes every word on a label line of the ten open recipe pages, and counts how many
  never occur, or occur at most once, in the running text defined above. It got 96 of 143 (0.6713) and 112 of 143
  (0.7832), the same as the result file. This is a recount of a published number, not a new test: it works out no
  chance value and no shuffle, and it adds nothing to the test count.

No mismatch was found.

## What each verdict means, and what it does not

### Claim A: nothing

Label words do not turn up in the paragraph paired with their row more than chance (3 of 105, against about 3 by
chance). Nor do they turn up on their own page more than chance (7 of 143, against about 8).

What this rules out, from the plan's proof on fake pages: labels copied letter for letter into their own row's
paragraph at about 3 in 10 labels or more. When each label was copied with a chance of 6 in 10 (the strong effect),
the test found it every time (100%); with a chance of 3 in 10 (the medium effect), 99% of the time. So a strong or
medium exact-word link between a label and its row's paragraph is ruled out on these pages.

What it does not rule out:

- labels written in the text with a changed ending, or spelled differently. The test is blind to that: with every
  copy's last sign changed, it found the link 0.5% of the time (1 in 200);
- weak links: with each label copied with a chance of about 1 in 7 (0.15), the test found it only 57% of the time;
- a wrong pairing. Which paragraph goes with which row of jars is a guess from the order in which the transcriber
  typed the lines, not from the pictures. If the pairing is wrong for some rows, a real link could be missed (with
  the one wrong pairing the proof tried, power at the medium effect fell from 99% to 79%);
- labels that are something other than words of the text: numbers, part names, or marks.

The page-level result also does not repeat the small same-page lift found across the whole book in
[LABELREF.md](LABELREF.md) (1.11 times chance). On these ten recipe pages alone, labels are not found on their own page
more than chance.

### Claim B: lead

First, this was close to what was already known. Earlier work cited in this project had already shown that label
words differ from running-text words:

- lit1337's Evidence Ledger (a public audit by a Reddit user, extracted in
  [community/evidence-ledger-findings.md](community/evidence-ledger-findings.md)) found that label words have their
  own spelling style (a "label register": many start with `o`, few with `qo`), and graded that "label words are a
  distinct register";
- Zhang and Sheng (2026, draft, cited in [IMAGES.md](IMAGES.md)) found labels in their own page's text only 14.4% of
  the time, and Marco Ponzi (2017, same page) found about 4 close matches of jar labels in over 200 in the text
  beside them. Both mean that most labels are not found nearby.

I did not find a page in this project, or in the outside work it cites, that states the exact count made here (what
share of labels never occur in the running text). I'm not sure whether the wider Voynich literature has published that
count. So this result is best read as a confirmation, with a pass mark fixed in advance, of a pattern close to what was
known, and not as a discovery.

What was found: label words are rarer in running text than paragraph words of the same length taken from the same
pages. About two thirds of label words (96 of 143) never occur in the 6,720 words of running text, against about 44 in
100 expected by chance. About four in five (112 of 143) occur at most once, against about 56 in 100.

What it means: labels are a different kind of word from running text. Names would do that. But so would any separate
word list, numbers, abbreviations, one-off made-up words, or simply a different spelling habit for words written on
their own beside a drawing. The plan said this in advance: claim B is the least informative of the four, because a
"lead" here cannot tell names from any of these. It is a lead, not a finding, and it gives no word a meaning.

What would test it further (none of this has been done):

- the same count on the zodiac labels and the other label sets of the book, with a pass mark fixed first;
- a control with generated label-like words (words made by a rule, standing alone), to see whether any word written
  on its own comes out as rare as this;
- the test proven first on a readable book with labelled pictures, as planned in [BACKLOG.md](BACKLOG.md) ("Prove the
  test on a readable book first").

### Claim C: nothing

Jar words are not more alike across pages (the same, one sign apart, or sharing a start or an end) than plant-part
labels are. The test could see only strong effects: it found a planted shared jar set 99.5% of the time at the strong
effect, but only 66% at the medium effect and 16% at the weak one. So it rules out jar words drawn from a small shared
set on most jars, and not weaker patterns. Claim C also depends on the transcriber marking which labels are on jars;
any mistakes there weaken it.

### Claim D: nothing

Recipe label words do not turn up in the first lines of the plant pages more than chance. The test, too, could see
only strong effects: 96% at the strong effect (half of all labels repeated in plant-page first lines), 32% at the
medium effect and 3% at the weak one.

A note on direction. Label words turned up in herbal first lines less often (17 of 143, about 12 in 100) than
expected by chance (about 26 in 100, the rate the shuffles gave). The plan tested only the "more often" direction, so
this is an observation, not a result, and its size has not been tested. It may simply be the same thing claim B saw:
rare words are less likely to be found anywhere. It is listed in [BACKLOG.md](BACKLOG.md) as a possible planned test,
not as a finding.

## Limits, carried over from the plan

- Ten open recipe pages only, with 143 label words. The row-level test had only 19 rows and 105 label words.
- Six recipe pages are held back and were not used: the two leaves f99 and f102 (pages f99r, f99v, f102r1, f102r2,
  f102v2 and f102v1). They were never loaded or counted.
- The pairing of rows to paragraphs comes from typing order and has not been checked against the pictures.
- No meaning was read into any word. The run saved counts, shares and p values only, never a word.
- The fake pages used to measure power were built from real Currier A words placed at random. Real recipe pages
  repeat words in local ways the fakes only partly copy.
- Claim B compares words written alone beside drawings with words inside running text. A difference can come from
  that alone.

## Changes from the plan

None found. The code that ran has the plan's fingerprints. The run used 10,000 shuffles a test, seed 20261228, Holm at
0.05 across the 7 tests, and the open pages and counts listed in the plan.

## What the test count becomes

7 tests on the real book, as the plan said. The tests ledger floor rises to at least about 5,463
([TESTS-LEDGER.md](TESTS-LEDGER.md)), and the run is one new row in [TRIED.csv](TRIED.csv). The recount of claim B's
numbers is not a test and is not counted.

## Files

- Result: [results/recipe_real.json](results/recipe_real.json) (every test, the Holm outcome and the verdicts). It holds
  only numbers, page names and settings.
- Console log: [results/recipe_real.out](results/recipe_real.out).
- Timing: [results/recipe_plan_live.txt](results/recipe_plan_live.txt) (the three dated checks) and
  [results/recipe_go.txt](results/recipe_go.txt) (the start time in UTC).
- Recount of claim B's two shares: `src/recipe_b_recount.py` and
  [results/recipe_b_recount.json](results/recipe_b_recount.json).
- Code: `src/recipe_real.py`, `src/recipe_core.py`, `src/loader.py` (published with the plan).
- Plan and proof on fake pages: [RECIPE-PLAN.md](RECIPE-PLAN.md).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- Label spelling style: lit1337's Evidence Ledger, r/voynich, extracted in
  [community/evidence-ledger-findings.md](community/evidence-ledger-findings.md), workbook at
  https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit .
- Earlier outside work on labels, as cited in [IMAGES.md](IMAGES.md): Marco Ponzi, 2017,
  https://www.voynich.ninja/thread-2013.html ; Zhang and Sheng, 2026 (draft), https://arxiv.org/html/2610.34499v1 .
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .

AI wrote and ran this, and no person has checked it.
