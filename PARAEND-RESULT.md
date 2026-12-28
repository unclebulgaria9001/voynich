# Paragraph ends: the result

*Correction, 28 December 2026 (third outside review, [REVIEW3-2026-12-28.md](REVIEW3-2026-12-28.md)): the count below treats every kind of last line alike. The typed copy marks some last lines as a title, a centred line, a right-hand line or a free-floating line, and 8 of the 11 one-word endings are of those kinds. Among ordinary last lines it is 3 of 601 (`src/paraend_kinds.py`, `results/paraend/kinds.json`; an unplanned re-count, not a new test). So the habit is stronger than the page says, and reading 3 below was wrong to say titles would drop out of the count: they are in it. Also, the ink check reads a word-position file kept outside this repository and outside the loader (open pages only, ink columns only); it cannot be repeated by others, and it does not check where paragraphs end.*

*Follow-up, 28 December 2026: real medieval scribes have now been counted the same way ([SCRIBES-RESULT.md](SCRIBES-RESULT.md)). Some avoid a lone last word and some do not, so the lone-word figure alone proves little; the scarce full last lines look like the more unusual part.*

*Measured once on 28 December 2026, 06:38 UTC, by the plan published first ([PARAEND-PLAN.md](PARAEND-PLAN.md); the
public copy was checked against it before the run). The verdict words are "lead", "nothing" and "cannot tell". A
lead means "look closer". No word was given a meaning, and this is not a solution.*

*Read this first: the main number had already been seen once, by an outside reviewer, on every leaf
([REVIEW2-2026-12-28.md](REVIEW2-2026-12-28.md)). So this is a careful re-measurement, not a fresh test.*

## The answer

**Lead, by the rule fixed beforehand. Paragraphs in the manuscript almost never end on a one-word line: 11 of 667
(3 of 601 among ordinary last lines), where a text that simply runs out gives about 72 of 667. None of 2,000 "runs out" trials came out that low.**

But the numbers also show something the plan's simple "avoiding" picture did not predict, and it matters for how
to read the lead. See "What does not fit" below.

```
  How full is the last line of a paragraph?  (share of the 667 paragraphs)

  last line is...        the manuscript      text that simply runs out
  [1] one word                1.6%                  10.8%
  [2] two words               6.1%                  11.9%
  [3] full, or nearly         7.5%                  17.5%
  [4] over-long               0.9%                   1.6%

  The manuscript's last lines bunch in the middle: two thirds of them are
  between 0.4 and 0.8 of a full line. Both the very short and the full are scarce.
```

## The numbers

Main typed copy (Zandbergen and Landini), paragraphs of 3 or more lines, every page:

| Pages | Paragraphs | One-word last line | Expected if text runs out | Trials as low (of 2,000) | Rule's call |
|---|---|---|---|---|---|
| All | 667 | 11 (1.6%) | 72 (10.8%) | 0 | avoid |
| Plant | 243 | 4 (1.6%) | 32 (13.2%) | 0 | avoid |
| Star | 239 | 1 (0.4%) | 18 (7.6%) | 0 | avoid |
| Bathing | 83 | 1 (1.2%) | 9 (11.2%) | 0 | avoid |

Only the first row decides the verdict. The others are reported.

| Check | Result |
|---|---|
| Second typed copy (Takahashi), 666 paragraphs | 13 one-word endings (2.0%) against 11.1% expected; none of 2,000 trials as low. Not an independent check of where paragraphs end (see the plan) |
| Ink widths, open pages, 347 paragraphs the glyph map covers | Last line under a fifth of a full line: 1.2%. Full or nearly: 8.1%. This needs no word count, so it does not depend on where the typist put spaces |
| Over-long last lines (the mark of a scribe squeezing a lone word in) | 0.9% against 1.6% expected. No excess, so squeezing is not the cause |
| The line above the last | As expected (-0.050 against -0.051) |
| The one real scribe measured (Copiale cipher, a fixed text) | 10 of 80 against 10.8 expected: that scribe did not avoid lone words |

## What does not fit

The plan's made-up "avoiding" writers left a mark: one who stops a word early leaves extra full last lines; one who
adds a word leaves extra two-word last lines. The manuscript shows neither. It has **fewer** two-word last lines
than expected (6.1% against 11.9%) and **fewer** full last lines (7.5% against 17.5%).

A shortage of full last lines is what the plan's made-up "typist marks paragraph ends by their short last line"
case looks like. The rule checked for "avoid" before it checked for that, so it said "avoid". Both things may be
true at once. Honest readings of the whole picture:

1. **The writer ends paragraphs part-way along a line, on purpose.** Not just "no lone words" but "stop somewhere in
   the middle". This fits text shaped while writing.
2. **Some paragraph ends after a full line are not marked in the typed copy**, because nothing on the page shows
   them (no short line, no gap). That alone would remove full last lines, but it cannot remove one-word ones.
3. **Short last lines were treated differently by the scribe**: centred, set to the right, or run on. The first
   review noticed such end pieces on several pages. If the typist recorded some of them as titles or labels, they
   would drop out of the count.

Reading 2 cannot explain the lead by itself; readings 1 and 3 can. Only the photographs can separate them.

## What this does and does not show

- It shows that paragraph ends in both typed copies, and in the ink widths, do not fall where a fixed text running
  out would put them, nor where the one real scribe we measured put them.
- It does **not** show there is no message. Medieval scribes of real texts may also have avoided lone last words.
  We have measured one scribe, from the 1700s, with 80 paragraphs. That is the main gap.
- It does not show who decided where a paragraph ends: the marks are the typist's reading of the page.
- By section the calls agree, but the plan said sections are too small to test, so they are reported only.

## What to do next

1. **Measure real medieval scribes.** Find manuscripts of herbals, recipes or medicine transcribed line by line with
   the scribe's own line ends, and run the same count. If they also avoid lone last words, this lead says nothing
   about a message. This is the check that decides what the lead is worth.
2. **Check a fixed random sample of paragraph ends against the photographs**, by a person, to settle readings 2
   and 3.
3. Look at what the last words of paragraphs are like (longer? a small set?), under a plan fixed first.

## How many tests this was

One counted test (the first row above) and 11 reported sets of figures (three sections, the second typed copy and
its sections, the ink version and its sections). Added to [TESTS-LEDGER.md](TESTS-LEDGER.md).

## How to check it

`src/paraend_ms.py` wrote `results/paraend/ms_result.json`; it refuses to run a second time. The expected rates,
the made-up cases and the marks are in `results/paraend/` and explained in the plan.

## Credit

The idea and first count are from the second outside review. The transliterations are by René Zandbergen and
Gabriel Landini, and by Takeshi Takahashi; the glyph map is by Ryan Allen (CC BY 4.0); the Copiale transcription and
solution are by Kevin Knight, Beáta Megyesi and Christiane Schaefer. Links are in [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.
