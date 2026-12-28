# TIE2 plan (DRAFT): is the `y` then `q` tie made by picking words or by changing them?

**DRAFT. Not run on the manuscript. Not yet published, so the pass marks below are not yet frozen in public.**
The test figure has been worked out on made-up texts only. It has never been worked out on the manuscript.

*Written 28 December 2026, before any run on the manuscript.*

## The question

In Currier B, a word ending in `y` is followed by a word starting with `q` far more often than chance (1,219
times against 725 in the second half, [TIE.md](TIE.md)). There are two ways this could come about.

- Picked: a word that already starts with `q` is picked more often after a `y` word. The pull belongs to the pair
  of signs, not to any one word. It works like a habit or a preference.
- Changed: the word is chosen first, without looking back. Then, after a `y` word, its front is changed: a `q` is
  put in front of a word starting with `o`. The word before works like a setting for the next.

TIE.md section 4 leaned to "picked", a little over 6 in 10, but could not settle it. Its test used the mix of `q`
words, and words starting `qo` and words starting `o` have nearly the same bodies, so the two causes looked alike.

No word is given a meaning in this test, and nothing is read.

## The idea being tested, exactly

Take every "family": a body that occurs both on its own, starting with `o`, and with `q` in front (for example
`okeedy` and `qokeedy`). Look only at pairs of neighbouring words, in the same line, across a sure space, where
the second word belongs to a family. Sort each pair by its setting: does the first word end in `y` or not?

The two causes make different predictions about these counts:

1. Picked. The `q` form gets the same push after `y` for every body. So the odds of the `q` form go up by the
   same factor for every family, and families whose `q` form is common get more frequent after `y`.
2. Changed. The body is chosen first, so how often a family turns up after `y` does not change at all; only its
   form changes. The share of the bare `o` form drops by the same factor for every family. Where the rule always
   applies, the bare form vanishes after `y` while its `q` twin takes its place, body by body.

When some families usually take the `q` and others rarely do, these two patterns differ. The old "5.7 times"
figure cannot tell them apart, because it pools all families together.

## The statistic

For the family counts, fit both patterns by the method of best fit (maximum likelihood). Each pattern has the
same number of free numbers (two per family, plus two shared). The figure is:

> the difference in how well they fit: the changed pattern's log-likelihood minus the picked pattern's.

Above zero leans to changed. Below zero leans to picked. "Log-likelihood" is a standard score of how well a model
explains the counts; higher is better.

The figure is made of two parts, and both are reported: how well each pattern explains the family totals after
each setting, and how well it explains the choice of form inside each family.

Code: `src/tie2_core.py`. Only families whose body starts with `o` are used, since nearly every `q` word starts
`qo`. A family needs at least 4 pairs.

**Line place.** Four versions were built. One splits the pairs by place in the line (is the first word first in
its line, is the second word last in its line) and fits each group apart. One uses the middles of lines only. One
leaves out pairs after `n`, `l` and `r`, which have published pulls of their own on `q` and `o` words. One pools
everything. Which one becomes the main figure was fixed by a rule written into the proof script before it ran:
the version that finds the most made-up changed texts on the calibration half. That rule picked the pooled version.

## The proof on made-up texts

Code: `src/tie2_gen.py` (the texts) and `src/tie2_proof.py` (the proof). Results: `results/tie2_proof.json`.

Every made-up text has the manuscript's shape and nothing more. Its lines have the lengths of the open Currier B
paragraph lines, in order (2,002 lines, 18,714 words). Its words are drawn from the open pages' Currier B word
counts, kept apart for the first word of a line, the last word and the rest, so the line habits are copied
too. Every text also has two background habits copied from TIE.md: after `n`, `o` words are 1.4 times as likely;
after `n`, `l` or `r`, `q` words are 0.6 times as likely. No pair of manuscript words was counted to build them.

Each kind's one setting was tuned on two spare texts so that `y` then `q` is 1.66 to 1.69 times chance, close to
the published 1.68.

| Kind | What was put in |
|---|---|
| No link | Words drawn on their own, background habits only (`y` then `q` 1.2 times chance) |
| Picked | After `y`, `q` words picked 4.6 times as often |
| Hard picked | As picked, but every `q` word has its own pull, varying by a factor of about 2 (spread 0.7 on a log scale) |
| Changed 100%, 75%, 50%, 30%, 20%, 10% | After `y`, an `o` word gets `q` put in front this share of the time. To keep the link at its published size, the words underneath first had part of their `q` forms moved to the bare form (12% at 100%, up to 93% at 10%) |
| Mixture 50% | Half the extra `y` then `q` pairs come from changing, half from picking |
| Mixture 25% and 75% | The share coming from changing |

There were 40 texts of each main kind. Seeds 1 to 20 were the calibration half, used to fix the pass marks.
Seeds 21 to 40 were the test half, untouched until the marks were fixed. The sweep kinds (10%, 30%, 75%, mixtures
25% and 75%) used the test seeds only.

**Main figure (pooled version), test half.** Each row is 20 texts. The verdict columns use the marks below.

| Kind | Average figure | Lowest to highest | Lead | Cannot tell | Nothing |
|---|---|---|---|---|---|
| No link | -19 | -39 to -8 | 0 | 20 | 0 |
| Picked | -236 | -271 to -199 | 0 | 0 | 20 |
| Hard picked | -396 | -565 to -270 | 0 | 0 | 20 |
| Changed 100% | +103 | +70 to +144 | 20 | 0 | 0 |
| Changed 75% | +69 | +30 to +94 | 20 | 0 | 0 |
| Changed 50% | +34 | +7 to +53 | 20 | 0 | 0 |
| Changed 30% | +19 | +5 to +31 | 20 | 0 | 0 |
| Changed 20% | +9 | -5 to +24 | 20 | 0 | 0 |
| Changed 10% | 0 | -10 to +8 | 17 | 3 | 0 |
| Mixture, 75% from changing | -39 | -95 to +16 | 1 | 19 | 0 |
| Mixture, 50% from changing | -135 | -186 to -103 | 0 | 18 | 2 |
| Mixture, 25% from changing | -189 | -234 to -138 | 0 | 7 | 13 |

The other three versions, same test half:

- Middle of lines only: no false lead (none of 60 texts without change). Pure change found 20 of 20 at 50% and
  up, 14 of 20 at 20%, 6 of 20 at 10%.
- Split by line place: no false lead on picked texts, 1 of 20 on no-link texts. It found only 5 of 20 at 50%,
  because splitting into four groups leaves too few pairs in the small groups.
- Leaving out pairs after `n`, `l`, `r`: no power. It never said "lead", even at 100%.

## Pass marks, fixed from the calibration half

How the marks were set: "lead" is above the highest figure of any calibration text with no change in it; "nothing"
is below the lowest figure of any calibration text with a change in it (changed 100%, 50%, 20% and mixture 50%).

For the main (pooled) figure:

- **Lead: changed** if the figure is above **-5.1**.
- **Nothing: looks picked** if the figure is below **-175.9**.
- **Cannot tell** in between.

Error rates on the untouched test half (140 texts of the main kinds):

| Mistake | Count |
|---|---|
| "Lead" on a text with no change (no link, picked, hard picked) | 0 of 60 |
| "Nothing" on a text with pure change (100%, 50%, 20%) | 0 of 60 |
| "Nothing" on the 50% mixture | 2 of 20 |
| Picked texts correctly called "nothing" | 40 of 40 |

**Smallest strength the test can see**, at the manuscript's size: a pure change rule is seen when it applies 20%
of the time (20 of 20) and mostly at 10% (17 of 20). But with picking mixed in, the picking part sets the figure.
At 75% from changing it mostly says "cannot tell"; at 25% it often says "nothing". So "lead" means "the change rule
is all or nearly all of the tie", and the test cannot see change that makes up half or less of it.

**The hard case against weak change.** The hard picked texts and the changed 20% texts did not overlap at all
(highest hard picked -270, lowest changed 20% -5). So this kind of "hard" case was not hard for this figure. See
the limits for a case that would be.

## What will be run on the manuscript

`src/tie2_ms.py`, once, after this plan is published. It is written and has not been run. It reads the text only
through `src/loader.py`'s `load()`, open pages only, Currier B paragraph lines, pairs across sure spaces only.
It works out the main figure and gives the verdict by the marks above. It also prints the other three versions;
these do not enter the verdict.

That is **1 test** on the manuscript.

## What each verdict would and would not rule out

- **Lead: changed.** The family counts look like a rule that puts `q` in front of `o` words after `y`, and do not
  look like a habit of picking `q` words. It would not say what the rule is for, or that the words have meaning.
- **Nothing: looks picked.** The counts look like picking, and not like a pure change rule applying 20% of the
  time or more. It would not rule out a change rule that works alongside picking and makes up half or less of the
  tie. It would not rule out a picker that copies the change pattern word by word (see limits).
- **Cannot tell.** Most likely a mixture of both, or a cause neither model describes.

## Gap widths: could they be joined in a later version?

Yes. What it would need:

- The data is `results/gaps_table.csv`: one width for each gap, in small-letter heights, measured from traced ink
  ([GAPS.md](GAPS.md)). It has 17,353 sure spaces over all open pages, 12,135 of them on Currier B pages. That count
  covers every line type on those pages, not only paragraph text. The map lacks about one word in six, and a missing
  word loses the gaps on both its sides.
- The key is the word id, `page.line.wN`. Here the line number is the loader's own, and N counts the words of that
  line from 1, read with unsure spaces joined (`load(commas="join")`). Turning these into the split words used here
  is done as in `src/gaps.py` (`lines_of`): a sure space lies between the last piece of map word `wN` and the
  first piece of `wN+1`.
- How the test would use it: split the pairs at each page's middle sure-space width into narrow and wide halves.
  Work out the figure in each half. Also ask whether the pull of the `y` setting is the same at narrow and wide
  spaces. A rule set by the word before should not care how wide the space is. A habit of the hand and eye could
  fade with distance.
- Before that run, the proof would have to be redone at half size, since each half has about half the pairs. The
  whole tie is already known to weaken at wide spaces (GAPS.md), so the made-up texts would need that built in
  too.

## Limits

- **A picker can copy the change pattern exactly.** If every `q` word has its own pull, set to just the right
  size for its body, picking gives the same counts as changing. No test on pairs of words can tell those two
  apart. What this test separates is changing from a pull that belongs to the signs `y` and `q`, which is what
  "a habit" means here.
- The pass marks depend on what the made-up texts contain. The "lead" mark is below zero (-5.1), because the
  background habits after `n`, `l` and `r` push the figure towards "picked". A text with weaker background habits
  and no change at all could sit near zero and be called "lead". The manuscript does have the link, but how strong
  its background habits are has only been measured in TIE.md as pair sizes. I'm not sure the copied habits are
  close enough.
- The figure leans towards "picked" when counts are sparse. The no-link texts average -19, not 0. The marks allow
  for this at the manuscript's size only. They do not carry over to another size.
- The made-up texts copy only single-word frequencies by place in the line. Any word-order habit in the real text
  beyond that, and beyond the two background habits, is not in them.
- The manuscript run leaves out unsure spaces, about 1 in 13; the made-up texts have none. That makes its counts
  a little smaller.
- Changing at low strengths needed most `q` forms moved to the bare form underneath, so those texts have fewer
  `q` words than the manuscript. The texts were matched on the size of the link, not on the number of `q` words.
- Only the `qo` / `o` families and the `y` setting are tested. Pairs whose first sign differs in other ways (`ch`
  and `sh`, for example), and settings other than `y`, are not.
- The main version was picked by a rule fixed before the proof ran. The version that handles line place most
  carefully (split by line place) turned out too weak to use. The pooled version gave no false lead on texts
  that copy the manuscript's line habits, but those copies are of word frequencies only.

## Files

| File | What it is |
|---|---|
| `src/tie2_core.py` | The figure: families, the two fits, the four versions |
| `src/tie2_gen.py` | The made-up texts, built from the manuscript's shape only |
| `src/tie2_proof.py` | The proof: tuning, calibration and test halves, pass marks, sweep |
| `src/tie2_ms.py` | The one manuscript run. Written, not run |
| `results/tie2_proof.json` | Every number of the proof |

AI wrote this plan, and no person has checked it.
