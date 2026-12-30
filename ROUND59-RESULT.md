# Round 59: not a plain letter cipher, however we cut the signs

*29 December 2026. Run once on each typed copy, by [a plan](ROUND59-PLAN.md) published first. AI did this work, and no person has checked it. No word is given a meaning.*

## The answer

**None of the five ways of cutting the signs makes the manuscript look like a text with one sign for each letter.** All five verdicts are "nothing", on both typed copies.

For Latin, four of the five also hold if signs change shape at the start or end of a word. The fifth is close to the mark.

## The figures

"Left" is the part of the guessing that is still left when we know the sign before. Old books with one sign for each letter have 0.81 or more. The mark was 0.788.

| How the signs are cut | Left, both copies | Left at its place | Verdict | For Latin |
|---|---|---|---|---|
| every typed letter | 0.588, 0.591 | 0.522, 0.527 | nothing | nothing |
| benches (`ch`, `sh`, `cth`...) whole | 0.630, 0.633 | 0.552, 0.556 | nothing | nothing |
| benches and runs of `i` and `e` whole | 0.667, 0.670 | 0.626, 0.629 | nothing, if signs keep their shape | nothing |
| and common pairs whole | **0.773, 0.775** | 0.740, 0.744 | nothing, if signs keep their shape | the same |
| tall signs taken out of benches | 0.667, 0.671 | 0.625, 0.628 | nothing, if signs keep their shape | nothing |

The marks for "left at its place" were 0.613, and 0.661 for Latin.

**Real clerks' Latin goes the wrong way.** Two texts with every shortening sign kept have 0.875 and 0.881. Shortening makes the next sign harder to guess, not easier. Another group found the same with other manuscripts (item R152 in [our notes on their ledger](community/evidence-ledger-findings.md)).

## The most useful line is the fourth

When we glue the common pairs, the figure climbs to 0.77, just under the mark. So **if there are letters here, they are more likely groups of signs than single signs.** But gluing common pairs lifts any text, and our no-message writer gets there too (0.77 to 0.84). So this is no sign of a message. It says where [Round 63](NEXT-ROUNDS.md) should look.

## The no-message writer missed his forecast

He said beforehand what we would see. He was right in one of five.

| Cutting | He said | The manuscript |
|---|---|---|
| every typed letter | 0.61 to 0.67 | 0.59 |
| benches whole | 0.69 to 0.74 | 0.63 |
| benches and runs whole | 0.71 to 0.77 | 0.67 |
| and common pairs whole | 0.77 to 0.84 | 0.77 (first copy) and 0.78 |
| tall signs taken out | 0.71 to 0.77 | 0.67 |

The real signs follow each other **more strictly** than his do. So he is not yet a full copy of the book, and he needs mending before he can stand for "no message". It is not evidence for a message: a stricter habit can belong to either.

## What it does not say

- "Nothing" is about eight plain ways of writing, on ordinary running text.
- It says nothing about two or three alphabets in turn, an empty sign after every letter, very heavy shortening, litanies, or Latin mixed with another language. [The plan](ROUND59-PLAN.md) has the full list.
- Other cuttings are possible.
- That the signs are too easy to guess for a plain cipher has long been known. New here are the other cuttings, the real clerks' Latin, and marks set beforehand.

## Counted

10 tests and 20 planned figures. The result files also hold the parts they are made of, 110 numbers in all. Files: `results/round59/`, `src/round59_letters.py`, `src/round59_run.py`, `tests/test_round59.py`.
