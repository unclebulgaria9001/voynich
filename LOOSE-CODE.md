# A sloppy word code can hide from our finder

**A loose word code can hide from the finder.** Corrected 29 December 2026: so can a strict one, if it lists every word. The strict codes below spelt rare words out in parts, which made them easy to see ([Round 48](ROUND48-RESULT.md)).

A quick trial on made-up books, 28 December 2026. The manuscript was not read, so there is no verdict. AI wrote and ran this, and no person has checked it.

## The idea

It came from a reader. Every real word gets a made-up word: cat = asdfg, turkey = ehdh. No letter matches a letter. But the writer is loose about it. A word may have several code words, or the writer forgets the old one and makes up a new one.

## What we did

We took the 14 word-code books of Round 48's trial and loosened them step by step. Then we added as much copying of nearby words as the manuscript has, and scored each book with the same frozen finder. The manuscript's higher score is 1.0.

| How the code is used | Lowest score | Middle | Highest | Scored no higher than the manuscript | Different words in the book |
|---|---|---|---|---|---|
| Strict, rare words in parts | 8.4 | 13.3 | 19.8 | 0 of 14 | 7,930 |
| 2 code words each | 2.0 | 4.6 | 10.2 | 0 of 14 | 9,996 |
| 4 code words each | -0.6 | 1.2 | 3.5 | 6 of 14 | 12,459 |
| 8 code words each | -1.9 | -0.1 | 2.4 | 10 of 14 | 15,307 |
| Forgets 25 in 100 | 1.9 | 5.9 | 10.6 | 0 of 14 | 13,276 |
| Forgets 50 in 100 | -0.3 | 2.1 | 3.8 | 4 of 14 | 18,351 |
| Forgets 75 in 100 | -2.0 | -0.1 | 2.0 | 11 of 14 | 23,070 |

## What it means

*Added 29 December 2026: these codes hide from the first finder, but not from the newer measure of word order. With four code words each, or a new one made up half the time, all the made-up books we could count would show ([Round 55](ROUND55-RESULT.md)).*

- **A loose word code is still possible.** With 4 code words for each word, or a new one made up half the time, some books score as low as the manuscript.
- **The number of different words is a limit.** The manuscript has about 8,000. Loose codes swell that number, to 12,000 and more here. So a loose code fits only if the plain text used far fewer different words than our Latin and Italian books do. We have not tried such a text yet.
- **A second idea from the same reader fits that:** a small private language, spoken and learned by heart, as some twins make up. It would have few words, no written key, and spelling that wanders. A first made-up copy of that kind was easy for the finder to see ([replica/](replica/README.md)).

## Limits

14 books, typed once each. New code words were made by changing half of the signs of the old one. A real writer might do it in another way.

## Next

Both go into the better made-up books for the second finder: a loose code, and a small private language ([BACKLOG.md](BACKLOG.md)).

Program: [src/loose_code.py](src/loose_code.py). Scores: `results/loose_code/scores.json`.
