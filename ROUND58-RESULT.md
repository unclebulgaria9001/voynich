# Round 58: reusing short phrases gives the same lead, with no message

*29 December 2026. Made-up books only. It read nothing from the manuscript. AI did this, and no person has checked it.*

## The answer

[Round 50](ROUND50-RESULT.md) gave a lead: more word order than in any of our books with no message. **A plain habit gives the same score.** The writer often takes two or three words together from somewhere earlier in the book.

So this lead needs no message. It does not show that there is none: people who write real words reuse phrases too.

## A mistake of ours

We called that lead "word order in clumps". **That name was wrong.** The score also goes up when the reuse is spread evenly through the book. We took the score apart on made-up books:

| Writer | Round 50's score | Part from clumps |
|---|---|---|
| Reuses pairs of words, evenly | 0.114 | 0.008 |
| Reuses two or three words, evenly | 0.098 | 0.013 |
| The manuscript | 0.110 and 0.105 | not measured |

We do not know if the manuscript's order is in clumps or spread out.

## The check on fresh books

A good explanation must also fit what we already knew. We fixed four bands from published figures, and then made new books, 24 for each writer.

| Writer | Fits Round 50's score | Fits all four |
|---|---|---|
| No phrases reused | 0 of 24 | **0 of 24** |
| Pairs reused, about 3 words in 10 | 19 of 24 | **6 of 24** |
| Two or three words reused, about 2 words in 10 | 19 of 24 | **10 of 24** |
| Two to five words reused, about 1 or 2 words in 10 | 16 of 24 | **5 of 24** |

The four are: Round 50's score, the two scores of [Round 53](ROUND53-RESULT.md), and how often a run of three words comes back ([RECIPES.md](RECIPES.md): almost never in this book). The shares count all reused words, also those that the copying step changes afterwards.

**Habits that did not do it:** favourite pairs, everywhere (up to 0.024) or in each part of the book (up to 0.025), and copying single words more on some pages (up to 0.032).

In a first try, reusing phrases more on some pages, or reusing a fixed stock of 30 phrases, also reached the score. We did not check those on fresh books.

## What it means

- **There is no reason to run a new test on the book for this lead.** The plan was to stop if a plain habit gives the same score, and one does.
- **Both leads of Round 50 now have a plain explanation.** Neither is proven to be the cause.
- **Our no-message writer reuses too few phrases.** The better one goes into the next made-up books.

## Limits

- We knew the manuscript's figures when we chose the writers. The fresh books check that the fit was not luck, but this was not blind.
- Each figure moves a lot from book to book, so "fits" is a loose word here.
- A message in half of the book can also give this score: 4 of 40 books in Round 50 were in the same band.
- That a writer copies from his own earlier text is not a new idea. It is the main idea of [Timm](https://arxiv.org/abs/1407.6639).

## Files

`src/round58_clumps.py` (the writers and the split score), `src/round58_check.py` (the bands and the check), `results/round58/check.json`. It adds no test on the book.
