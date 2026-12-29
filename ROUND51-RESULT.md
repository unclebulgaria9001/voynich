# Round 51: the two halves of the book are a little alike, and we cannot tell why

*Run once on each typed copy on 29 December 2026, after the plans were public: [first copy](ROUND51-PLAN.md), [second copy](ROUND51-SECOND-COPY-PLAN.md). No word is given a meaning. AI wrote this, and no person has checked it.*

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
| Sign groups, spaces ignored | 8 | 0.15 | 0.26 |
| Word code, 300 words listed, four code words each, half misspelt | 3 | 0.08 | 0.45 |
| Word code, every word listed | 26 | 0.32 | 0.67 |

- **It is higher than nearly every kind of nonsense we made.** Something about which words stand together stays the same through the book, and it is more than the last sign going with the next first sign.
- **It is lower than all 26 strict word codes.** If the book were one, its words would have to be used much more loosely than in any of the 26 texts.
- **One kind of nonsense scores like this too.** The "fitting writer" picks words that go well with the word before, from a table in his head, and means nothing.

## What could cause it, besides a message

1. A habit that ties more than one sign at the end of a word to the start of the next. We took out one sign only.
2. Places in the line. Some words like the start or the end of a line, so the words next to them come back too.
3. Favourite pairs of words, as in the fitting writer.
4. Kinds of pages. A plant page and a star page may each have their own common pairs.

Each can be tried on made-up books first. They are the next step.

## Limits

- The four limits of the plan stand: thin messages can score as low as nonsense, and a code that makes up new words was not tried.
- Few made-up books with no message had 1,500 pairs: 41 of the 240.
- The two copies are two typings of one book, not two pieces of evidence.
- The pages are not fresh.

## Files

Scores: `results/round51/first_copy.json`, `second_copy.json` and `result.json`. Program: `src/round51_run.py`. This adds 1 test on the book and 10 reported figures to the [ledger](TESTS-LEDGER.md).
