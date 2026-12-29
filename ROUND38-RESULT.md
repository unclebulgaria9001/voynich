# Round 38, the message finder on the manuscript: the result

*Run once on each typed copy on 28 December 2026 (29 December, UTC), after the plans were public: [first copy](ROUND38-PLAN.md), [second copy, second try](ROUND38-SECOND-COPY-AGAIN-PLAN.md). No word is given a meaning. AI wrote this, and no person has checked it.*

## The answer

**Cannot tell.** The finder said "message" on both typed copies. But its score came from one place, the first sign of each line, and we already knew that place has a pattern of its own.

| | First copy (Zandbergen and Landini) | Second copy (Takahashi) |
|---|---|---|
| What the finder says | message | message |
| Score ("message" starts at 2.5) | 9.7 | 11.1 |
| Where the score comes from | a hidden channel | a hidden channel |
| Which channel | **first sign of each line** | **first sign of each line** |
| The next best channel | first sign of each word, 2.4 | first sign of each word, 5.6 |
| Unlike the books it learned from? | yes | yes |
| Words read | 34,063 | 33,510 |

> **Added later on 28 December 2026:** [Round 47](ROUND47-RESULT.md) found no message in the first signs of the lines, of the kinds it covers. It also showed that the known habit alone can make this finder ring, though seldom this loudly. The verdict here stays "cannot tell".
>
> **Corrected the same day**, after an [outside review](ROUND44-REVIEW.md): this page said "because of one place only". That is true of the highest score. But on the second copy the next place in the table, the first sign of each word, was also over the alarm mark (5.6 against 2.5). On the first copy it was just under (2.4).

## Why this is not a lead

The rule was fixed before the run. A "message" that rests only on a hidden channel does not count when the book is unlike the books the finder learned from. This book is unlike them in three habits: near copies of the last ten words, look-alikes earlier on the page, and **lines that avoid the first sign of the line above**.

That third habit is about the very place where the finder rang. So the likely reason is a writing habit, and not a message. We have not shown that yet.

- We saw this before. Read down the page, the first signs of lines follow an order ([TRIED.csv](TRIED.csv), rows 179, 180 and 195). The finder leaves out pairs of the same sign, and some order remained after that in rows 179 and 180 too.
- In those earlier tests **the order reached one line down and no further.** There was no link two or three lines apart.
- A made-up book with no message can have the line habit, and so can a cipher ([Round 32](ROUND32-RESULT.md)).

## What speaks the other way

- The score is high. In the trial, the highest score any book with no message got from a hidden channel was 5.0.
- In the trial, both copies rang on the same hidden channel in 17 books, and all 17 held a message. We looked at this after the run, so it is not part of the test.
- But no trial book had a line habit quite like the manuscript's, so the trial cannot say what such a habit alone would score. And no trial book hid its message in the first sign of each line.

## What we do not know

- **What the running text scored.** The finder keeps only its highest score. The running text scored lower than the line starts, and we cannot say more. We will not run it again to find out. *Changed on 28 December 2026:* after an outside review we decided to find out after all, with a rule fixed first. It scored -1.2 and 1.0, like a book with no message: [ROUND48-RESULT.md](ROUND48-RESULT.md).
- Whether the answer would be the same with small changes. The score is jumpy: one page left out moved it by 0.6 in the middle case and 4.1 in the worst, on made-up books.
- The two copies are two typings of one book, so two alarms are not two pieces of evidence.

## What went wrong on the way

The first try at the second copy stopped with an error before any word reached the finder. It had two faults of ours, told in [the new plan](ROUND38-SECOND-COPY-AGAIN-PLAN.md). The first copy's answer stayed unread until both were done. The rule for the verdict did not change.

## What comes next

**Round 47: do the first signs of the lines hold a message, or only a habit?** It is a short stream, a few thousand signs, so a key search is possible there. First we need made-up books of both kinds: a message written down the line starts, and a writer with only the habit. If the two cannot be told apart, we say so and do not run it.

## Files

`results/round38/result.json` (verdict), `first_copy.json` and `second_copy.json` in the same folder, `proof.json` (the trial), `without_page.json` (the check of the second try). The runs are on record in `runs/`, the stopped one too.
