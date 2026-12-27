# The plants come twice: the result

Run once on 27 December 2026 at 05:56:52 UTC (Coordinated Universal Time; 00:56 on 27 December in US Eastern time),
by the plan in [TWICE-PLAN.md](TWICE-PLAN.md). The plan was published first, in commit 6bac6e2 at 05:46:36 UTC, and
was confirmed live on both public copies at 05:46:50 UTC. The run started about ten minutes later.

## The answer

A lead, and only a lead. In their word beginnings and endings, the two late plant sheets lean towards the recipe
pages more than 229 of the 231 possible pairs of plant sheets do (p 0.0087, pass mark 0.05). The nearness check did
not block it.

**A "lead" is not a finding.** It means "look closer". It does not mean the late plant pages are about the same thing
as the recipe pages, and no word of the manuscript is given a meaning here.

In short:

- The question: is the text of the late plant pages (folio 87 on) closer to the recipe text than the early plant
  pages' text is, in word beginnings and endings? Verdict: lead.
- The other question, "do the late plant pages read differently from the early ones?", was fixed at "cannot tell"
  before the run, because no version of it was strong enough on fake pages. Nothing was worked out for it.
- Only word beginnings and endings (the first two and last two signs of each word) were tested. Whole words and word
  length were not.
- It rests on two late sheets and two recipe sheets, all by one scribe and in one writing style.
- Of those two late sheets, one does most of the work. And one early plant sheet, far from the recipe pages, leans
  towards the recipe text about as much.
- The plainest explanation has not been ruled out: these pages sit close together in the book and may simply have
  been written at the same time, with the same spelling habits. Part of the signal may also be one habit already
  known, the recipe pages' lower use of the tall sign `t`.
- 1 counted test, plus 3 nearness checks that could only block a lead. The tests count rises by 1, to at least about
  5,474.

## The one test

The groups, as fixed in the plan. All three are Currier A (one of the book's two writing styles) and scribe 1, by the
tags in the typed text. Open pages only; no held-back leaf was loaded.

| Group | Pages | Folded sheets | Running words |
|---|---|---|---|
| Early plant pages | 61 pages, f1v to f56v | 20 | 4,891 |
| Late plant pages | f87r, f87v, f90r1, f90r2, f90v2, f90v1 (one sheet); f93r, f93v, f96r, f96v (the other) | 2 | 852 |
| Recipe pages | f88r to f89v1 (one sheet); f100r to f101v (the other) | 2 | 1,490 |

A folded sheet is one sheet of parchment folded into two leaves. Pages on one sheet are not independent of each
other, so the sheet is the unit.

What was measured. Each word gives two features: its first two signs and its last two signs. For each page, every
feature gets a "recipe lean": how much more common it is in a sample of recipe text than in a sample of early plant
text (on a log scale). The page's lean is the average over its words. No page is ever compared with text from within
5 leaves of it, so f87 and f90, which wrap round the recipe leaves f88 and f89, are compared only with f100 and f101.
A sheet's lean is the average of its pages.

The number measured is the late sheets' average lean minus the early sheets' average lean. The chance test gives the
"late" label to every possible pair of the 22 plant sheets, each pair once: 231 pairs. The p value is the share of
pairs that do at least as well as the real late pair.

| Question | What was measured | Value | Pairs as good or better | p | Verdict |
|---|---|---|---|---|---|
| Closer to the recipe text, in word beginnings and endings | Late sheets' lean minus early sheets' lean | 0.272 | 2 of 231 (the real pair and one other) | 0.0087 | lead |
| Reads differently from the early plant pages | Not worked out | | | | cannot tell (fixed by the plan) |

With one counted test, the Holm correction (a standard way to allow for running several tests) leaves the pass mark
at 0.05. The real pair had to be in the top 11 of 231. It came second.

## Which pair did better, and what it means

The one pair that beat the real late pair is a late sheet with an early one: the sheet holding f87 and f90, together
with the early sheet holding f54 (pages f54r and f54v; the other leaf of that sheet is not among the open pages
used here).

The sheet leans from the run, highest first:

| Sheet | Pages in the test | Group | Recipe lean |
|---|---|---|---|
| f87 with f90 | f87r to f90v1 | late | 0.128 |
| f54 | f54r, f54v | early | 0.119 |
| f93 with f96 | f93r to f96v | late | 0.006 |
| f23 | f23r, f23v | early | -0.004 |
| (the other 18 early sheets) | | early | -0.020 down to -0.418 |

So the result comes from both late sheets being in the top three of 22. The sheet holding f87 and f90 leans clearly
towards the recipe text. The sheet holding f93 and f96 only just sits above most early sheets.

And the sheet with the second-highest lean, f54, is an early plant sheet more than 30 leaves from any recipe page. That
is a reminder that a single sheet can lean towards the recipe text for reasons of its own. Two sheets are two units.

## What the nearness checks did

The plan has three nearness checks, one for each way of comparing text (whole words, word beginnings and endings,
word length). Each asks: among the early plant pages, are pages 6 to 14 leaves apart more alike than pages 30 or more
leaves apart? If so, spelling habits may carry over further than the 5-leaf gap the test leaves out. The chance test
shuffles the order of the first seven gatherings (groups of folded sheets), all 5,040 orders.

The rule: if a check's p is 0.05 or less, that way of comparing text can give no "lead", only "cannot tell". Only the
word beginnings and endings check governs the counted test.

| Check | Near pairs minus far pairs (alikeness) | Shuffled average | p | Tripped? | Governs the counted test? |
|---|---|---|---|---|---|
| Word beginnings and endings | 0.0176 | 0.0047 | 0.17 | no | yes |
| Whole words | 0.0274 | 0.0016 | 0.087 | no | no |
| Word length | -0.0006 | 0.0003 | 0.56 | no | no |

How the check could have blocked the lead: if the word beginnings and endings check had come out at 0.05 or less, the
verdict would have been "cannot tell". It came out at 0.17, so it did not block.

The whole-words check at 0.087 is not far from 0.05. Under the plan's rule it changes nothing: it is not the counted
test's check, and it did not reach the mark anyway. In plain words, though, it says this: early plant pages a few
leaves apart share whole words a little more than pages far apart, and a gap that large turns up in about 1 in 12
shuffled orders. That is a weak hint, no more, that nearness reaches past 5 leaves. The word beginnings and endings
check also leans the same way without passing; the word length check does not. This fits the plain explanation below, and is one more reason to treat the lead with care.

## The plain explanation to rule out first

The late plant leaves and the recipe leaves sit close together in the book. The sheet holding f87 and f90 is folded
round the recipe sheet holding f88 and f89, in the same gathering. The sheet holding f93 and f96 is in a later
gathering, a few leaves before the recipe sheet holding f100 and f101. All of them fall between leaves 87 and 101.

If the scribe wrote these sheets at about the same time, they would share the spelling habits of that time, whatever
the pages show. "Written at the same time" is the plain explanation, and it has to be ruled out before any other.
This test cannot do that. The 5-leaf gap removes the nearest pages, but the late pages are still only 7 to 14 leaves
from the recipe pages they were compared with, while the early pages are 31 or more away.

The plan's own proof on fake pages showed how much this matters:

- When fake books were given habits shared over a long stretch of pages, the test gave a false "lead" 6.5 times in
  100, and the nearness check caught it only about half the time (47 in 100).
- When the late pages simply differed from the early ones, in a way unrelated to the recipe pages, it gave a false
  "lead" 9 times in 100.

## A known habit that overlaps

Earlier work found that the recipe pages use the first tall sign `t` less than plant pages do, and `k` more:
[HANDS2.md](HANDS2.md) (row 16: scribe 1's plant pages against scribe 1's recipe pages), [CURRIER-A.md](CURRIER-A.md)
(the `k` or `t` lean goes with the section) and [PLACE.md](PLACE.md) (`t` in 36 to 54 in 100 in Currier A plant pages,
against 22 in 100 in recipe pages). Those tests lumped the early and late plant pages together.

`t` and `k` sit in the first two signs of many words, so the word beginnings measured here partly see this same habit.
Part of the signal, or all of it, may be that one known habit turning up in the late plant pages. The plan declared
this overlap before the run. If that is what this is, it is a lead about one spelling habit, not about content.

## A separate note made during the wait, not independent evidence

While the ten-minute wait before the run was going on, a relay reader in a separate piece of work (round 15, pass 5;
see [ROUND15.md](ROUND15.md)) noticed by eye, and then checked with a quick count, that words containing `eo` make up
about 26 in 100 words on the late Currier A plant pages and 25 in 100 on the recipe pages, against 4.7 in 100 on the
early plant pages. It listed this as its lead 37.

This is recorded for honesty, with three cautions:

- The plan was frozen and public before that note existed, so the note did not shape the test.
- The note used a measure chosen after looking at the pages, with no chance test and no pass mark. It is an
  observation, not a test, and it is not counted.
- The two are not independent evidence. They look at the same pages, and `eo` sits inside words that the word
  beginnings and endings may also catch. They should not be added together as if they were two results.

## What was and was not tested

Tested:

- Word beginnings and endings (first two and last two signs) only, on running text, open pages only.
- The 10 late Currier A plant pages on 2 sheets, against 61 early plant pages on 20 sheets, with the recipe pages as
  the reference.

Not tested:

- "Do the late plant pages read differently from the early ones?" Fixed at "cannot tell" by the plan.
- Whole words and word length. Both missed the plan's power bar on fake pages and were not run.
- The late Currier B plant pages (f94r to f95v1), which are by another scribe in the other writing style. They were
  left out because no recipe page is Currier B and no early plant page is by that scribe.
- Labels, pictures, or anything about meaning.

## Checks made before publishing

- Same code and data as the plan. The SHA-256 fingerprints (a fingerprint changes if even one character of a file
  changes) of `src/twice_real.py`, `src/twice_core.py`, `src/loader.py` and `results/twice_planted.json` were worked
  out again after the run, in the private working copy and in the public copy. All four still equal the plan's
  (`a51d0513...`, `e380e4c3...`, `a9f70aab...`, `af742728...`).
- Run after the plan was live. The dated checks are in [results/twice_plan_live.txt](results/twice_plan_live.txt):
  the plan was seen live on both public copies at 05:46:50 UTC, with the served run script matching the local
  fingerprint, and again at 05:56:51 and 05:56:52 UTC. The go file ([results/twice_go.txt](results/twice_go.txt))
  holds 2026-12-27T05:56:52Z, the same second as the last check. The result file was written within the next second.
- Run once. The run script refuses to start if its result file already exists. It was not run again.
- Recounted with separate code. A second program, written from the plan's text and not from the test's code, loaded
  the open pages through the loader, rebuilt the groups (61, 10 and 10 pages; 4,891, 852 and 1,490 words; reference
  samples of 579 words) and worked out the lean, the 231-pair chance test and the three nearness checks.
  - The three nearness checks came out exactly the same: 0.0865, 0.1748 and 0.5593. They involve no random draws.
  - The lean uses random samples of reference text, so a different program with different random draws gives
    slightly different numbers. Over five sets of 20 draws, the value was 0.261 to 0.271 (the run: 0.272), and the
    real pair had 3 to 5 pairs at or above it out of 231 (p 0.013 to 0.022), against 2 in the run (p 0.0087). With
    200 draws: 0.2685, 3 of 231 (p 0.013). Every recount passes the 0.05 mark by a wide margin (the limit is 11
    pairs).
  - In every recount the same pair beat the real one: f54 with f87 and f90. The pair of f54 with f93 and f96 also
    edged just ahead in every recount, which it did not in the run (0.268 against 0.272). The two are very close, so
    which side of the line it falls depends on the random draws.
  - So the exact p of 0.0087 is a little on the lucky side of what the test gives with other draws. The verdict does
    not depend on it: it is "lead" in every recount.
- Reproduced with the frozen code. To name the one pair that beat the real pair in the run itself, the test's own
  scoring code was run again with the frozen random seed, writing nothing to the project. It gave the run's numbers
  exactly (0.27212, 2 of 231), and named the pair as f54 with f87 and f90.
- Verdict worked out again by the plan's rules. The counted test has planted power 0.965 at the strong setting, above
  the bar of 0.6, so it may give a real answer. p 0.0087 is at most 0.05, so it passes Holm. Its nearness check (word
  beginnings and endings) has p 0.17, above 0.05, so it did not trip. The rules then say "lead". The other question
  has no counted test, so "cannot tell". Both match the result file.

No mismatch in the verdict was found. The only difference is the one described above: the p value moves a little
with the random reference draws, from 2 to 5 pairs out of 231.

The recount and the reproduction check the same test; they are not new tests and are not counted.

## What "lead" would need next

The fair next step is a test that separates "written at the same time" from "about the same subject". For example, by
position within the gathering: do plant sheets folded round or next to recipe sheets lean towards the recipe text
more than plant sheets in gatherings with no recipe sheet? A second part would ask whether the lead survives with the
tall signs `t` and `k` set aside, to see whether it is more than the known habit. Both would need their own plan, fake
page proof and pass mark, published before any run. This is in [BACKLOG.md](BACKLOG.md).

## Changes from the plan

None found. The code that ran has the plan's fingerprints. The run used the plan's groups, its one counted test, its
231-pair chance test, its three nearness checks and its reading rules.

## What the test count becomes

1 counted test on the book, as the plan said. The 3 nearness checks are recorded but not counted: they are not
corrected for several tests and could only block a lead, never make one. The tests ledger floor rises to at least
about 5,474 ([TESTS-LEDGER.md](TESTS-LEDGER.md)), and the run is one new row (345) in [TRIED.csv](TRIED.csv).

## Files

- Result: [results/twice_real.json](results/twice_real.json) (groups, word counts, sheets, the statistic, p values,
  the nearness checks and the verdicts). It holds only numbers, page and sheet names and settings, never a word.
- Console log: [results/twice_real.out](results/twice_real.out).
- Timing: [results/twice_plan_live.txt](results/twice_plan_live.txt) (the dated checks) and
  [results/twice_go.txt](results/twice_go.txt) (the start time in UTC).
- Code and proof (published with the plan): `src/twice_real.py`, `src/twice_core.py`, `src/loader.py`,
  [results/twice_planted.json](results/twice_planted.json), [results/twice_plan.json](results/twice_plan.json),
  [results/twice_structure.json](results/twice_structure.json).
- Plan and proof on fake pages: [TWICE-PLAN.md](TWICE-PLAN.md).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Hand of each page: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich
  Manuscript", Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Holm correction (over one test it leaves the mark at 0.05): S. Holm, "A simple sequentially rejective multiple test
  procedure", Scandinavian Journal of Statistics, 1979, https://www.jstor.org/stable/4615733 .

AI wrote and ran this, and no person has checked it.
