# Round 50: three hiding places are ruled out, and two measures gave a lead

*29 December 2026. The plans were published first ([one](ROUND50-PLAN.md), [two](ROUND50-SECOND-COPY-PLAN.md)), and the finder was run once on each typed copy. AI did this, and no person has checked it. No word is given a meaning.*

## The answer

| Path | First copy | Second copy | Mark | Verdict |
|---|---|---|---|---|
| Every other word | 0.003 | 0.013 | 0.054 | **nothing** |
| Down the columns | 0.006 | -0.004 | 0.054 | **nothing** |
| First word of each line | 0.001 | 0.012 | 0.043 | **nothing** |
| Choice of `k` or `t` | 0.0087 | 0.0094 | 0.0019 | **lead** |
| Bursts: ordinary word order, where it is strongest | 0.110 | 0.105 | 0.085 | **lead** |

**Ruled out:** a word code in every other word, down the columns, or in the first word of each line. The manuscript scores like our books with no message on all three. None of the 300 made-up books with such a message scored as low as either copy's figure.

**"Ruled out" is narrow.** It means one code word for each word, along that path, through the whole book, hidden the way our books hide it. Looser hiding can slip past, as the plan says.

**A lead is not a message.** It means more order than in any of our 440 books with no message.

## The `k` or `t` lead has a plain explanation

After the run we took ten new books with no message, and let the writer now and then repeat the `k` or `t` of the word before.

| How often he repeats it | Middle score |
|---|---|
| Never | 0.0002 |
| 1 time in 20 | 0.0033 |
| **1 time in 10** | **0.0096** |
| 1 time in 5 | 0.031 |

The manuscript's 0.0087 and 0.0094 are what 1 time in 10 gives. So a small habit is enough, and no message is needed. This does not prove that the habit is the cause.

## The "bursts" lead has a plain explanation too

**Corrected later the same day.** This page first said that word order in this book "comes in clumps", and that nothing explained it. The score can't tell clumps from order spread evenly, so that was wrong. In [Round 58](ROUND58-RESULT.md), made-up writers with no message who often reuse two or three words from earlier in the book got the same score. The figures and the verdict stay as they were.

- **For a message in part of the book:** word codes in half or a quarter of a made-up book gave from about 0.04 to 0.28, so the manuscript fits among them too.
- **Favourite pairs did not do it.** We gave each part of ten books its own favourite pairs. The highest score was 0.025.

## The plain kinds of message

By the plan's rule, the eight plain kinds are "still open" here, because the bursts lead could come from one of them. That does not undo [Round 55](ROUND55-RESULT.md), where such messages leave far more word order than this book has.

## Still open

A message in half, a quarter or a tenth of the book; a whole word for each letter; the loosest word codes; small languages of 300 words; rare words only; the order of signs with the spaces ignored; and looser forms of the three paths above.

## Limits

- The two copies are two typings of one book, not two pieces of evidence.
- The limits of [the plan](ROUND50-PLAN.md) stand.
- The books made after the run were not planned before it. They help to explain, and are not a test.

## Next

Done the same day: [Round 58](ROUND58-RESULT.md) looked for a plain cause of the "bursts" lead, and found one.

## Files

`results/round50/`: `first_copy.json`, `second_copy.json`, `result.json`, the trial (`marks.json`, `check.json`, `books.json`, and `first_check.json`, the check that failed), and `after_run.json`. Programs: `src/round50_paths.py`, `src/round50_trial.py`, `src/round50_run.py`, `src/round50_after.py`. This adds 5 tests on the book and 22 reported figures to the [ledger](TESTS-LEDGER.md).
