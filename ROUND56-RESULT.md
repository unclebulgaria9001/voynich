# Round 56: two AI models looked for our mistakes

*29 December 2026. The reviewers were Claude Fable 5.2, which could run its own tests on made-up books, and the first Claude Fable 5, which only read. The second was not told what the first had found. Neither read the manuscript's text. They are AI models too, so this does not stand in for a person.*

## The answer

**They found faults that change what we can say.** Four are mended on our pages. The worst one is in Round 53.

## The faults that hold

| Fault | Who found it | How we checked | What we changed |
|---|---|---|---|
| **Round 53 cannot tell split words from a few strong favourite pairs.** So "unsteady spaces make most of the rest" was too strong | Both | We made 120 new books with favourite pairs and no split words. 10 had a score like the manuscript's, and 2 of those got "lead". The reviewer's own books gave 3 of 4 | [Round 53](ROUND53-RESULT.md) is reworded, and "the rest needs no word order" is taken back |
| **Two of Round 55's twelve kinds are close to the line.** If the writer sometimes runs two words together, they often fall under it | Fable 5.2 | Its own test: under the mark in 3 of 15 and 5 of 30 books. We did not repeat it | [Round 55](ROUND55-RESULT.md) now says ten would show and two are close |
| **"No message: 0 of 40" is true of one writer only.** With other habits turned up, 20 of 80 books reach the mark | Fable 5.2 | We counted it in our own file, `results/round53/after_run.json` | Added to Round 55, and such writers are now in every new check |
| **We did not say how many books were dropped:** 500 of the 1,325 fresh ones had too few pairs | Both | Counted. The reviewer scored 16 of them another way, and 15 still showed | Added to Round 55 |
| **"Leans to one word" in the word model** is also what a favourite pair looks like | Fable 5.2 | 35 of the 36 pairs have that sign | The [word model](weights/README.md) says so |
| **The "fresh" books use the same 27 old texts,** and the rule came out together with the result | Both | True | Said in Round 55. For a run on the manuscript the plan always comes first |

## What we do not agree with

- **"The books that were counted are the easy half"** (Fable 5). A fair worry, but 15 of 16 dropped books still showed when scored with fewer pairs. The very loosest codes stay "not tested".
- **"Message books get fewer split words, and that lifts their score"** (Fable 5). On 12 practice books with no message, each made with six rates of split words from none to 1 in 5, the score hardly moved: the middle stayed between 0.01 and 0.02. We did not try it on books with a message.

## What they said about the new finder

Before it runs on the manuscript, Fable 5 read the finder for the open hiding places ([Round 50](NEXT-ROUNDS.md)). One point was right: some of our no-message books had no split words, and the manuscript does. We stopped the trial, put them in, and began again.

## Places for a message that nobody has tested

1. **Only in the rare words,** with the common words as filler. All our scores use the 100 to 300 commonest words.
2. **In the order of signs, with the spaces meaning nothing** and several signs for one letter.
3. **In other small choices:** other pairs of like signs, or wide and narrow gaps.

## Their best next test

Fable 5.2 said: look for word order between words two apart, and down the columns. A gap in a word cannot make order there. We had begun on the same test by ourselves, so it goes first.

**The bet:** Fable 5 puts "no message" at about 80 in 100. That is an opinion and not a result.

## Files

Our repeat of the main test: `src/round56_pairs.py` and `results/round56/pairs.json`. Nothing was read from the manuscript, so no test is added to the count.
