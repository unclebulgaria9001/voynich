# Round 53: pairs that also stand joined make most of what was left

*Run once on each typed copy on 29 December 2026, after the plans were public: [first copy](ROUND53-PLAN.md), [second copy](ROUND53-SECOND-COPY-PLAN.md). No word is given a meaning. AI wrote this, and no person has checked it.*

## The answer

**Lead**, by the rule we fixed before the run. Most of the likeness that [Round 52](ROUND52-RESULT.md) could not explain sits in pairs of words that also stand in the book joined, as one word.

| | First typed copy | Second typed copy | Rule |
|---|---|---|---|
| All pairs | 0.066 | 0.062 | 0.045 to 0.11 |
| Without the joined pairs | **0.029** | **0.034** | under 0.035 |
| Without as many other pairs, picked by chance | 0.055 | 0.057 | 0.035 or more |

It is a pattern to follow up. It is not a reading, and it says nothing for or against a message.

**Corrected later the same day.** This page first said that unsteady spaces make most of the rest, and that the rest needs no word order. That was too strong. Split words give this result, and so can a few strong favourite pairs: in made-up books with such pairs and no split words, 2 of the 10 that scored like the manuscript also got "lead" ([Round 56](ROUND56-RESULT.md)). Our rule cannot tell the two apart. The figures and the verdict stay as they were.

## In plain words

Say a book has `ab`, `cd` and `abcd`. If the writer sometimes leaves a gap in `abcd`, then `ab` and `cd` stand side by side more often than chance. That looks like word order, and it is only spacing.

In both typed copies such pairs stand together about a tenth more often than chance expects (1.10 and 1.12 times). None of 15 sets of other pairs, picked by chance, did that.

## How firm is it?

- **The second copy is close to the mark:** 0.034, where the mark is 0.035. Luck in the draw moves this score by about 0.005. We measured that after the run, on made-up books. Another draw could have given "cannot tell".
- **The drop itself is clear.** Leaving out the joined pairs halves the score. Leaving out as many other pairs takes away about a tenth.
- **Other habits of shape did not fake it.** After the run we made 80 more books with no split words: short words after long ones, liked endings, shunned openings, and copied pairs. 28 of them had a score like the manuscript's. None got "lead".
- About 0.03 is still left. Made-up books with no message and no split words mostly score 0.02 or so, with some up to 0.046, so there may be nothing more to explain.

## What it means

- **What is left is 0.03 to 0.07,** depending on whether the joined pairs are split words or real pairs. Either way it is far under a plain word code (0.17 or more in Round 55).
- **The spaces of this book may well be unsteady**, by the writer or by the people who typed it. A code that works by whole words has to live with that.
- **A person writing real words can do this too**, as in "to day" and "today". So it is no proof that there is no message.

## Limits

- The two typed copies are of one book, so a mistake that both typists made would be in both.
- In this script many words are built from the same parts. A joined pair may be a word by accident, or because of a rule for building words that we do not know. We can't tell those from a gap in a word.
- Books with split words and a little true word order got "lead" in 3 of 76 cases. So a little true order could still hide here.
- The limits of the plan stand.

## Next

Look at the gaps themselves on the photographs: are the spaces inside these pairs narrower than other spaces? That needs its own plan.

## Files

`results/round53/first_copy.json`, `second_copy.json` and `result.json`. The books made after the run: `results/round53/after_run.json`. Programs: `src/round53_run.py` and `src/round53_joined.py`. This adds 1 test on the book and 16 reported figures to the [ledger](TESTS-LEDGER.md).
