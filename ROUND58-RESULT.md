# Round 58: reusing word pairs from nearby gives the same lead, with no message

*29 December 2026. Made-up books only. It read nothing from the manuscript. AI did this, and no person has checked it.*

## The answer

[Round 50](ROUND50-RESULT.md) gave a lead: more word order than in any of our books with no message. **A plain habit gives the same score.** The writer often takes two words together from something he wrote a little earlier, in the last 1,500 words or so.

So this lead needs no message. It does not show that there is none: people who write real words repeat themselves nearby too.

## Corrected later the same day

This page first said that the words could come "from somewhere earlier in the book". **That was wrong.** We had not checked one known figure: how often a pair of words comes back far away ([Round 30](ROUND30-RESULT.md)). Writers who reuse words from anywhere fail it badly. None of 36 such books fits.

Then we tried writers who reuse words from nearby, on 20 fresh books each:

| Writer | Word order (Round 50) | Runs of three that come back | Far pairs | Far pairs, harder | Round 52's last score | Fits all five |
|---|---|---|---|---|---|---|
| **The manuscript** | 0.110, 0.105 | 0.001 to 0.003 | 7.8 | 3.8 | 0.068 | |
| Almost never reuses | 0.045 | 0.001 | 4.5 | 2.0 | 0.051 | 0 of 20 |
| 2 words, from anywhere | 0.101 | 0.001 | **19.0** | **13.9** | 0.066 | 0 of 20 |
| 2 words, from the last 800 | 0.101 | 0.002 | 5.5 | 1.9 | 0.071 | 5 of 20 |
| **2 words, from the last 1,500** | 0.098 | 0.002 | 8.2 | 3.9 | 0.064 | **5 of 20** |
| 2 or 3 words, from the last 1,500 | 0.097 | **0.006** | 7.8 | 3.9 | 0.064 | 2 of 20 |

The figures for writers are the middle of 20 books. In bold: what does not fit. With two words from the last 1,500, every middle figure is close to the manuscript's.

The writers were chosen on other books. But we knew all these figures when we chose them, so this is a good fit and not a blind test.

## A mistake of ours

We called that lead "word order in clumps". **That name was wrong.** The score also goes up when the reuse is spread evenly through the book. We took the score apart on made-up books:

| Writer | Round 50's score | Part from clumps |
|---|---|---|
| Reuses pairs of words, evenly | 0.114 | 0.008 |
| Reuses two or three words, evenly | 0.098 | 0.013 |
| The manuscript | 0.110 and 0.105 | not measured |

We do not know if the manuscript's order is in clumps or spread out.

## The first check, which was too easy

*These writers reuse words from anywhere, so they fail the far pairs above. We keep the table because we published it.*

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
- **Our no-message writer reuses too few pairs.** The better one, with pairs from nearby, goes into the next made-up books.

## Limits

- We knew the manuscript's figures when we chose the writers. The fresh books check that the fit was not luck, but this was not blind.
- Each figure moves a lot from book to book, so "fits" is a loose word here.
- A message in half of the book can also give this score: 4 of 40 books in Round 50 were in the same band.
- That a writer copies from his own earlier text is not a new idea. It is the main idea of [Timm](https://arxiv.org/abs/1407.6639).

## Files

`src/round58_clumps.py` (the writers and the split score), `src/round58_check.py` (the bands and the check), `results/round58/check.json`. For the correction: `src/round46_make4.py` (the writer), `src/round58_far.py`, `src/round58_near.py`, `results/round58/far.json` and `near.json`. It adds no test on the book.
