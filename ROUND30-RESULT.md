# Round 30, far word pairs: the result

*28 December 2026. Run once at 15:52 UTC, after the [plan](ROUND30-PLAN.md) was public. No word is given a meaning.*

## The answer

**Cannot tell.** The same two words do come back together far away in the book more often than chance. But the score lands between the two pass marks.

| | The book | Mark for "nothing" | Mark for "lead" |
|---|---|---|---|
| First score | **7.8** | 5.3 or less | 12.4 or more |
| Harder score | **3.8** | - | 4.0 or more |

The score says how far the real count is above shuffled copies of the same pages. There were 4,174 uses of far pairs, against about 3,702 in the shuffled copies.

## Where the book sits

This part is a description made after the run. It is not a verdict.

```
 score   0        5.3    7.8       12.4              23 to 112
         |---------|------*---------|-----------------|------->
         fair no-message      THE BOOK                plain real books
         books: -2.4 to 5.1                           (spelling shifts by sheet: 12.0 and up)
```

- **None of our 215 fair no-message books scored this high.** The highest was 5.1. One earlier line maker reached 5.3.
- **None of our 29 real books at full length scored this low**, in any of the three versions we made of each. The lowest was 12.0, for a book whose spelling changes from sheet to sheet.

These kinds of book did score close to it (6.3 to 9.3):

| Kind of book | How many landed near the manuscript's score | Message inside? |
|---|---|---|
| Copier that also copies short runs from far back, 2% of places | 14 of 20 | no |
| Skribe book with far runs laid over it, 0.5% | 12 of 20 | no |
| The same, 1% | 9 of 20 | no |
| Writer who fits each word's letters to the last word | 8 of 20 | no |
| Real book with half its words filler | 6 of 29 | yes |
| Letter cipher with 3 sign groups for each letter | 4 of 29 | yes |
| Real book with a quarter filler | 1 of 29 | yes |
| Shorthand, always shortened the same way | 1 of 29 | yes |

So both sides have books that land here. That is what "cannot tell" means.

## What this means

- Plain makers of near copies, as built so far, don't reach the book's score. They need an extra habit: copying from far back, or fitting each word to the one before.
- A plain language written word for word scored far higher in all 29 books, and so did a word code in all 58. The book scored below them all. As the plan's mark for "nothing" was not met, we do not count this against those ideas.
- The likeliest harmless reason is one we already knew: the end of one word goes with the start of the next ([TIE.md](TIE.md)). The harder score was made to hold more of that still, and there the book just missed the mark.

## What changed in the map

As the plan said, "cannot tell" changes no row for any idea. The finding is F89, and it takes the place of F82.

## Limits

- One typed copy, and one way of splitting words.
- The marks were set on made-up and ordinary books of the same size, but a related figure for the book was already public, so this was not a fresh start.
- The pages had been studied before. This adds 1 test on the manuscript.

## Files

- Plan, pass marks, the trial on 909 books: [ROUND30-PLAN.md](ROUND30-PLAN.md), [books.jsonl](results/round30/books.jsonl)
- Programs: [round30_run.py](src/round30_run.py), [round30_core.py](src/round30_core.py), [round30_books.py](src/round30_books.py)
- Result: [round30_results.json](results/round30_results.json)

AI wrote and ran this, and no person has checked it.
