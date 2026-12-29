# Which words stand beside which: a graph of the whole book

**See the book's own graph: [the word model](https://unclebulgaria9001.github.io/voynich/weights/)** ([how it was made](weights/README.md)).

**It has been run on the manuscript in [Round 51](ROUND51-RESULT.md), [Round 52](ROUND52-RESULT.md) and [Round 53](ROUND53-RESULT.md).** There is a lead that many of its links are loose spaces. It has not shown a message or ruled one out. The rest of this page is about books we can read or made up. 29 December 2026. AI wrote and ran this, and no person has checked it.

## The idea

A reader suggested it. Give every word weights for how it behaves. Then draw a line between every two words, as strong as their habit of standing side by side. That makes each book one big graph. Books can then be compared by their graphs, without knowing a language or a code.

## What we found so far

**1. A word's job shows in its behaviour, for small words only.** We hid the words of six old books on plants and medicine, and asked which of about 1,000 words does each job.

| Job | Right word in the first 10 | Right word in the first 50 | Tries |
|---|---|---|---|
| and | 9 | 14 | 17 |
| or | 9 | 16 | 17 |
| but | 12 | 17 | 17 |
| plant | 1 | 3 | 16 |
| pot | 0 | 0 | 8 |

**2. A hidden part of a book can be matched to another part of the same book.** With the 100 commonest words, 41 to 85 words found themselves. Shuffled text gave 1 to 5. But with *another* book in the same language only 12 of 61 did. So this cannot read an unknown book yet.

**3. The two halves of one book have like graphs if its words carry sentences.** This needs no second book. It is the start of Round 51. "Alike" is 1 for the same graph twice and about 0 for luck.

| Made-up book | Books so far | Alike |
|---|---|---|
| Every word has its own code word | 6 | 0.36 to 0.74 |
| 1,000 words, 4 names for each, wrongly spelt 1 time in 4 | 5 | 0.22 to 0.60 |
| 300 words, 4 names for each, wrongly spelt half the time | 5 | 0.14 to 0.48 |
| No message (2 of the 8 kinds of writer) | 12 | -0.01 to 0.08 |

**4. The old finder could not see these.** We put six real books into a small language with natural sentences. In 28 of the books made that way the number of different words came near the manuscript's (7,000 to 9,000). Of those, 10 scored as low as the manuscript.

## What spoiled it, and what we did

- **Found after the run:** two writing styles with different word rates make the halves alike with no word order at all ([ROUND51-REVIEW.md](ROUND51-REVIEW.md)). Round 52 worked out chance inside each page and took other habits out too. Then little is left: "nothing" ([ROUND52-RESULT.md](ROUND52-RESULT.md)).
- All eight kinds of writer with no message were tried. Seven stay low. The "fitting writer", who has favourite pairs of words, does not.
- In the manuscript the end of one word goes with the start of the next. That alone made the halves of a made-up book alike (0.42). It is now taken out first, and then such a book scores 0.00.
- A book with few word pairs scores low by noise alone. All books are now cut to the same number of pairs.
- The marks were published before the run ([ROUND51-PLAN.md](ROUND51-PLAN.md)).

Programs: `src/word_weights.py`, `src/word_roles.py`, `src/word_match.py`, `src/small_language.py`, `src/round51_proof.py`. Scores: `results/word_roles`, `results/word_match`, `results/small_language`, `results/round51`. The matching follows the FAQ method of [Vogelstein and others, 2015](https://doi.org/10.1371/journal.pone.0121002).
