# Round 48: the running text holds no message of the plainest kinds

*Run once on each typed copy on 28 December 2026 (29 December, UTC), after the plans were public: [first copy](ROUND48-PLAN.md), [second copy](ROUND48-SECOND-COPY-PLAN.md). No word is given a meaning. AI wrote this, and no person has checked it.*

> **Corrected 29 December 2026: the word code result is narrower than we said.** Our made-up word codes listed only the common words and spelt the rare ones out in parts. A code that lists every word was not tried. When we tried it on 26 old texts, 8 scored under the mark of 5.0. So for that kind of word code the answer is **cannot tell**. See "The correction" below.

## The answer

| Kind of message | Verdict |
|---|---|
| A word code that lists the common words and spells the rest in parts | **nothing** |
| A word code that lists every word (added 29 December) | **cannot tell** here; [Round 52](ROUND52-RESULT.md) says **nothing** |
| Each letter written as a group of signs, with real spaces | **nothing** |
| A list spread over lines | **nothing** |
| A book full of message, in the ways our books hid it | **nothing** |
| The other covered kinds: half message and half filler, shortened words or syllables, groups with spaces that mean nothing, many signs for a letter | **cannot tell** |
| Thin messages, set places, odd order, a choice of spelling | not covered |

If the manuscript were one of the first four, the order of its words should have shown it. It did not.

## The scores

| Text | Score of the running text |
|---|---|
| The manuscript, first typed copy | **-1.2** |
| The manuscript, second typed copy | **1.0** |
| Made-up books, the four plain kinds (56 books, 168 scores) | 5.7 to 55.9 |
| Made-up books with no message (160 books, 480 scores) | -2.0 to 2.7 |

The rule used the higher copy, 1.0. That is under the mark of 5.0, so "nothing" for the four plain kinds. It is not under 0.53, so "cannot tell" for the rest. Both scores lie among the books with no message.

## What it means

- **It moves the second goal forward: to show there is no message.** Four plain ways to hide a text are now unlikely, even with a clerk who copies nearby words and spoils 1 word in 10.
- **It is not "there is no message".** Some kinds with a message also score this low, above all thin ones.
- **It agrees with Round 47.** The finder rang in [Round 38](ROUND38-RESULT.md) because of its hiding places. The running text, which is most of the book, did not ring at all.

## Limits

- "Nothing" speaks only of messages made in the ways we made them. A real clerk may have done something we did not think of.
- **The two copies differ by 2.2.** In the trial, books with a score under 3 differed that much between two typings in 35 of 232 cases, so it is not strange. It does show that this score cannot be read finely.
- The manuscript has habits, such as those at line starts, that the trial books lack. We do not know which way they move the score.
- An earlier count, [Round 30](ROUND30-RESULT.md), found far pairs of words a little above every fair empty book. That is one reason "cannot tell" stays for the other kinds.
- **The word code was a strict one:** the same code word every time. A looser one can score as low as the manuscript ([LOOSE-CODE.md](LOOSE-CODE.md), added later the same day).
- The pages are not fresh. The two copies are two typings of one book, not two pieces of evidence.

## The correction

The same stretch of each text was written both ways, with the same page shape, copying and typists. The manuscript's higher score is 1.0.

| Word code | Texts | Lowest | Highest | Under the mark of 5.0 |
|---|---|---|---|---|
| Rare words spelt in parts, as in this round | 26 | 4.8 | 26.1 | 1 |
| Every word listed | 26 | 1.1 | 28.7 | 8 |

- **The 8 low ones are texts with many different words** (about 6,000 to 9,000): five in Latin, and one each in Italian, Greek and Hebrew. The manuscript has about 8,000.
- None of the 26 scored as low as the manuscript's 1.0, but the lowest came close. That is why it is "cannot tell" and not "nothing".
- A reader's idea led to it: cat = asdfg, turkey = ehdh, one made-up word for each word.
- The run on the book is not changed and was not repeated. What was wrong is how far we stretched its meaning.

Program: `src/full_wordcode.py`. Scores: `results/small_language/full_wordcode.jsonl`.

## What comes next

Round 46: a method that writes a book with no message and all the known habits. Then Round 50: a second finder, tested on those better books. See [NEXT-ROUNDS.md](NEXT-ROUNDS.md).

Results: `results/round48/`. Program: `src/round48_run.py`. Self-checks: `tests/test_round48.py`.
