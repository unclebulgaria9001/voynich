# Round 51: the two halves of the book are a little alike, and we cannot tell why

*Run once on each typed copy on 29 December 2026, after the plans were public: [first copy](ROUND51-PLAN.md), [second copy](ROUND51-SECOND-COPY-PLAN.md). No word is given a meaning. AI wrote this, and no person has checked it.*

> **Corrected the same day, after [an outside review](ROUND51-REVIEW.md): the 0.14 may have nothing to do with word order.** The book has two writing styles, and some words are common in one and rare in the other. We mixed both styles when we worked out chance. We tried that on made-up text with no word order at all, and it scored 0.06 to 0.32. One style alone scored 0.02 or less. The verdict stays "cannot tell". See "The correction" below.

## The answer

**Cannot tell.** We cannot rule out a word code, sign groups or a list with this test. It is **not** a sign of a message either.

## The scores

We made a word map of each half of the book: which common words stand side by side more than chance. Then we asked how alike the two maps are. 0 is not at all, 1 is the same.

| Pairs of words in each half | First typed copy | Second typed copy | Mark |
|---|---|---|---|
| 400 | 0.054 | 0.041 | 0.023 |
| 700 | 0.072 | 0.072 | 0.036 |
| 1000 | 0.106 | 0.094 | 0.065 |
| **1500 (the one that counts)** | **0.136** | **0.137** | **0.068** |

Under the mark on both copies would have been "nothing". Both are over it, so the rule says "cannot tell".

## Where the book stands

This was looked at after the run, so it is a description and not a test. All books are shown at 1,500 pairs.

| Made-up books | Books | Lowest | Highest |
|---|---|---|---|
| No message, 6 kinds of writer | 38 | -0.02 | 0.08 |
| No message, the "fitting writer" | 3 | 0.10 | 0.37 |
| **The manuscript** | | **0.14** | **0.14** |
| Many signs for a letter, with a copying clerk | 9 | 0.14 | 0.25 |
| Sign groups, spaces ignored | 8 | 0.15 | 0.26 |
| Word code, 300 words listed, four code words each, half misspelt | 3 | 0.08 | 0.45 |
| Word code, every word listed | 26 | 0.32 | 0.67 |

- **It is higher than nearly every kind of nonsense we made.** But none of those writers had two styles as different as the book may have, so this says little.
- **It is lower than all 26 strict word codes.** The score also depends on how many pairs of words there are, so it does not mean "less than half as alike".
- **One kind of nonsense scores like this too.** The "fitting writer" picks words that go well with the word before, from a table in his head, and means nothing.

## What could cause it, besides a message

1. A habit that ties more than one sign at the end of a word to the start of the next. We took out one sign only.
2. Places in the line. Some words like the start or the end of a line, so the words next to them come back too.
3. Favourite pairs of words, as in the fitting writer.
4. **The two writing styles, and kinds of pages.** This now looks like the first thing to check.
5. Words that come twice in a row, or crowd together on some pages.

Each can be tried on made-up books first. They are the next step.

## The correction

An AI reviewer (Claude Fable 5.2) read the plan, the code and the result, and made these points. We checked the first with our own scoring program: 24 made-up books of words drawn at random, 200 pages each.

| How different the two styles are | Both styles together | One style alone |
|---|---|---|
| Not at all | 0.00 to 0.02 | -0.01 to 0.02 |
| Mildly | 0.01 to 0.04 | -0.02 to 0.01 |
| Strongly | 0.06 to 0.17 | 0.00 to 0.01 |
| Very strongly | 0.16 to 0.32 | -0.01 to 0.01 |

- **Our "topic writer" should have caught this and could not.** None of its books had 1,000 pairs, and its commonest words are shared by all topics.
- **We said the pattern "stays the same through the book". That was not shown.** The halves are every other page, so it only shows that neighbouring pages are alike.
- **A word beside itself was counted.** Repeats can raise the score.
- We found no error in the figures, and the rule was applied as written.

[Round 52](ROUND52-RESULT.md) took these causes out one at a time. Nearly half of the score went with the styles, sections and topics.

## Limits

- The four limits of the plan stand: thin messages can score as low as nonsense, and a code that makes up new words was not tried.
- Few made-up books with no message had 1,500 pairs: 41 of the 240.
- The two copies are two typings of one book, not two pieces of evidence.
- The pages are not fresh.

## Files

Scores: `results/round51/first_copy.json`, `second_copy.json` and `result.json`. Program: `src/round51_run.py`. This adds 1 test on the book and 10 reported figures to the [ledger](TESTS-LEDGER.md).
