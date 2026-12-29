# Round 52: with the known habits taken out, the two halves are hardly alike

*Run once on each typed copy on 29 December 2026, after the plans were public: [first copy](ROUND52-PLAN.md), [second copy](ROUND52-SECOND-COPY-PLAN.md). No word is given a meaning. AI wrote this, and no person has checked it.*

## The answer

**Nothing**, by the rule we fixed before the run. Both typed copies are under the mark.

| | Last score | Mark |
|---|---|---|
| First typed copy | **0.072** | 0.075 |
| Second typed copy | **0.063** | 0.075 |

**How firm is it? That depends on the kind of message.**

| Kind of message | Lowest made-up book | How firm |
|---|---|---|
| Word code, one code word for each word, every word listed | 0.27 | Firm. The book is at a quarter of that |
| Word code, 1,000 words, one or four code words each | 0.20 | Firm |
| Sign groups with real spaces, a list | 0.27 and 0.44 | Fairly firm, but only 3 books and 1 book |
| Sign groups where spaces mean nothing, many signs with a copying clerk | 0.13 | Fairly firm |
| A very loose word code: 300 words, four code words each, half of them misspelt | 0.09 | **Weak.** The book is just under the mark, and luck in the draw can move a score by about 0.01 |

Syllables and a book full of message were on our list of covered kinds, but no such book had enough pairs of words. So this round says nothing about them.

## What each step took away

| Step | First copy | Second copy |
|---|---|---|
| As in Round 51 | 0.160 | 0.145 |
| Chance inside each page: styles, sections and topics out | 0.093 | 0.076 |
| A word beside itself left out | 0.089 | 0.074 |
| Places in the line | 0.087 | 0.072 |
| The tie between two signs and two signs | 0.081 | 0.068 |
| Look-alike pairs left out | **0.072** | **0.063** |

- **Nearly half went in one step:** the two writing styles, the sections and the topics. This is what the [review](ROUND51-REVIEW.md) said would happen.
- The first row is a new draw of pairs, so it differs a little from Round 51 (0.136 and 0.137).

## What is left

This was worked out after the run, so it is a description and not a test.

- **A little is left.** Of 191 made-up books with no message, 2 scored as high as the first copy and 4 as high as the second.
- So the book is at the top edge of the nonsense, not in the middle of it. A small habit we do not know, a thin message, or a clerk with a few favourite pairs could each do that.
- **It is not a lead.** The rule did not allow one, and the mark was not reached.
- **Added later the same day:** we scored 60 new books by the no-message writer we are building for Round 46. He copies 46 of 57 published habits of the manuscript. In the 56 books with enough pairs the last score was -0.01 to 0.06, with a middle of 0.02. None reached 0.063. So the habits he has do not explain the rest. He is not finished: his common words also stand side by side less often (about 1,800 pairs in a half, where the book has about 3,300), so this does not settle it.
- **A second version of that writer** copies 72 of 76 published habits and does reach the rest: 0.07 in the middle of 12 books. But he does it by leaving a gap after the front of a word, so that `qo` stands alone about 550 times. We then counted the manuscript: 48 times in the first typed copy and 26 in the second (`results/round46/fronts.json`). So he gets there by a habit the book does not have, and the rest is still not explained. Without that step he scores 0.02.
- **[Round 53](ROUND53-RESULT.md) then found a plain cause for most of the rest:** pairs of words that also stand joined, as one word.

## What it means

- **Goal two moves forward.** With [Round 48](ROUND48-RESULT.md), two different tests now speak against a plain word code. Round 48 could not speak about a code that lists every word. This round can: its verdict is "nothing".
- **It is not "there is no message".** Thin messages, a choice of spelling and set places can score this low.
- A code that makes up new words as it goes was not tried ([LOOSE-CODE.md](LOOSE-CODE.md)).

## Limits

- The limits of the plan stand. Above all, the writer with every habit was not fitted to the book.
- We measured the luck of the draw after the run, on eight made-up books: about 0.01 either way. On another draw the first copy could have come out over the mark, and then the verdict would have been "cannot tell". We do not run it again to see.
- The two copies are two typings of one book, not two pieces of evidence. The pages are not fresh.

## Files

Scores: `results/round52/first_copy.json`, `second_copy.json` and `result.json`. Programs: `src/round52_run.py` and `src/round52_strips.py`. This adds 1 test on the book and 14 reported figures to the [ledger](TESTS-LEDGER.md).
