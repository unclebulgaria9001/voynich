# Round 32, real ciphers and the line habit: the result

*28 December 2026. Run once at 15:42 UTC, after the [plan](ROUND32-PLAN.md) was public. No page of the manuscript was read. No word is given a meaning.*

## The answer

**None of the ciphers has the line habit by itself. The verdict is "cannot tell".** In the real book, a line tends not to start with the same sign as the line above (0.55, where 1 means no habit).

**When we add a rule for it, the cipher has the habit in 5 of 5 books, and it can still be read back.** That is the same kind of pass the no-message program had in [Round 29](ROUND29-RESULT.md). So on this habit, a cipher with a rule and a fake with a rule come out the same.

## The numbers

Each kind has 5 books, made from 3 Latin and 2 Italian texts.

| Cipher | Can it be read back? | Line habit (real book: 0.55) | Link between words inside a line | Link over the line break |
|---|---|---|---|---|
| Lexxx-Pro, starts again each line | yes | 0.97 to 1.01, not there | 0.23 to 0.26 | about 0 |
| Lexxx-Pro, no new start | yes | 0.91 to 1.00, not there | 0.23 to 0.26 | 0.21 to 0.26 |
| coforfe with filler, starts again each line | **no** (67 to 75% of letters) | 1.51 to 1.63, the opposite | 0.14 to 0.19 | about 0 |
| coforfe with filler, no new start | **no** (70 to 79%) | 1.55 to 1.64, the opposite | 0.13 to 0.19 | 0.11 to 0.14 |
| coforfe without filler, starts again each line | yes | 0.96 to 1.03, not there | 0.35 to 0.49 | about 0 |
| coforfe without filler, no new start | yes | 0.96 to 1.10, not there | 0.36 to 0.50 | 0.35 to 0.49 |
| Ordinary Naibbe cipher | yes | 0.97 to 1.07, not there | about 0 | not worked out |
| coforfe without filler, **with the rule added** | yes | **0.57 to 0.70, shown in 5 of 5** | 0.34 to 0.48 | about 0 |

Page spelling was asked only of the two kinds with filler. None of the 10 books had it (0.2 to 5.0; the real book has 21.1).

## What this means

- **Starting again on each line does not make the line habit.** Books with and without the new start came out alike.
- **Starting again does cut the link between words at the line end.** This had no pass rule, so it is a description and not a test result. In the real book the same link is about 0.25 in one writing style and 0.13 in the other, and it nearly stops at the line end ([TIE.md](TIE.md)). A cipher that starts again on each line can do that and still be read. A writer making text up one line at a time can do it too.
- **The filler hurts the reading.** Copying filler words makes the text look more like the manuscript, but our reader could then get back only 67 to 79% of the letters. A cleverer reader might do better.
- **It counts only against these ciphers as they are built.** It does not count against ciphers in general.

## Rounds 29 and 32 together

| | Has the habit by itself? | Has it when a rule is added? |
|---|---|---|
| No message | our line maker and the copying program: no | yes (the skribe) |
| A message in cipher | no | yes (coforfe's cipher with the rule) |

So the line habit does not separate a message from no message. It says something else: **whoever wrote the lines could see the line above and was avoiding it.** Neither a plain cipher nor a plain nonsense maker does that by accident in our tests.

## What changed in the map

As the plan said, no row about ciphers in general changes. Notes were added to the two cipher ideas concerned in [new_ideas_needed.csv](model/new_ideas_needed.csv), and the finding is F88.

## Limits

- All these ciphers use one set of tables, made to look like the manuscript.
- The ciphers know nothing about paragraphs. We dealt their lines over the real ones.
- We chose how often the added rule is used (half the time), because the real book avoids about half of the repeats. We expected it to pass, and said so before.
- The kinds share the same 5 plain texts.

## Files

- Plan, pass marks and fingerprints: [ROUND32-PLAN.md](ROUND32-PLAN.md)
- Programs: [round32_make.py](src/round32_make.py), [round32_score.py](src/round32_score.py)
- Raw results: [round32_results.json](results/round32_results.json), [round32_proof.json](results/round32_proof.json)
- 50 answers on made-up books, counted apart from the tests on the manuscript, which do not go up.

Thank you to the makers: [Lexxx-Pro](https://github.com/Lexxx-Pro/voynich-boundary-analysis), [coforfe](https://github.com/coforfe/voynich-decipherment-tests) and [Michael A. Greshko](https://github.com/greshko/naibbe-cipher).

AI wrote and ran this, and no person has checked it.
