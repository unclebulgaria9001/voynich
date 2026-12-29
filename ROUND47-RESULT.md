# Round 47, the first signs of the lines: the result

*Run once on 28 December 2026 (29 December, UTC), after the [plan](ROUND47-PLAN.md) was public. No word is given a meaning. AI wrote this, and no person has checked it.*

## The answer

**Nothing.** The first signs of the lines do not behave like a message of the kinds this test covers. They behave like a writer with a habit: look at the line above, start this one differently.

| What was measured | The book | Mark for a lead |
|---|---|---|
| OVER: is the last line of a paragraph linked to the next paragraph? | **0.3** | 3.7 |
| ALL: links two lines up, three lines up and over the gap, together | **1.6** | 5.5 |
| PAIR: do two lines make one letter? | **-0.8** | 3.3 |
| PAIR+: the same, counting paragraph starts | **1.4** | 3.5 |

The figures say how far the book stands above writers with only the habit, in spreads. 3,259 lines were read, with 722 gaps between paragraphs. Of the two parts of ALL not shown above, the link two lines up is 2.3 and three lines up is 0.2. The 2.3 is not in the rule by itself. Made-up writers whose pages differ a lot give figures like it.

## What it rules out, and what it does not

In the trial, 419 of 420 made-up messages of the covered kinds were found:
- each letter has its own sign, or one sign stands for several letters
- two lines together make one letter, also when each letter has three such pairs.

**It does not rule out** a cipher with several signs for each letter, a message with much filler or many mistakes, or a message on only some pages. In the trial those were mostly missed.

## The habit can set off the finder of Round 38

> **Corrected on 28 December 2026**, after an [outside review](ROUND44-REVIEW.md). This part first said the habit "explains the alarm". It explains why the finder rings, but not how loud it rang.

[Round 38](ROUND38-RESULT.md) ran our message finder on the book. It rang at the first sign of each line, with 9.7 and 11.1 on the two typed copies. We asked afterwards if the habit alone can do that. We put it into 24 made-up books with no message:

| Strength of the habit | Books where the finder rings | Middle score | Range |
|---|---|---|---|
| None | 0 of 24 | -9.1 | -11.6 to -4.5 |
| 1.25 | 20 of 24 | 3.8 | 0.1 to 7.9 |
| 1.5 | 23 of 24 | 7.9 | 1.5 to 10.0 |
| 2 | 24 of 24 | 14.1 | 10.0 to 16.8 |

The strength in the book is matched at about 1.25 to 1.5, judged by the counts [published on 24 December](LINESTARTS.md). So **the habit alone is enough to make the finder ring.** But it seldom rings as loudly as it did on the book. At strength 1.5, 3 of 24 books reached 9.7 and none reached 11.1. At 1.25 none reached either.

This was a check on made-up books after the run, and not a planned test. The verdict of Round 38 stays "cannot tell". The habit is a likely part of the reason for the alarm. It may not be all of it. On the second copy the first sign of each word was over the mark too, and that has not been looked into.

## One wrong label in the plan

The plan calls one of its made-up writers "the habit as published". It is weaker than that. Only the 24 strongest pairs of signs were published, so some of the habit was lost. The book lies between that writer and "the habit twice as strong", which was also in the trial. The marks held for both (0 and 3 false leads in 200), so the verdict does not change.

## What comes next

This is **not** the same as "no message". The finder misses thin messages, and it keeps only its highest score, so at the time we did not know what the running text scored ([Round 48](ROUND48-RESULT.md) found out). The [outside review](ROUND44-REVIEW.md) of the road has these two results in hand. See [NEXT-ROUNDS.md](NEXT-ROUNDS.md).

## Files

`results/round47/result.json` (figures), `marks.json`, `proof.json` and the two book lists in the same folder (the trial), `finder_check.json` (the check on Round 38, made by `src/round47_finder_check.py`). The run is on record in `runs/`.
