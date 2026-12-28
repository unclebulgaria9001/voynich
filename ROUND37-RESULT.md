# Round 37, labels and body text: the result

*28 December 2026. Run once at 18:59 UTC, after the [plan](ROUND37-PLAN.md) was public. No word is given a meaning.*

## The answer

**Nothing, on all three questions.** We found no tie between the words beside the drawings and the running text. So labels are not the way in we hoped for, unless they are written in a cipher with several spellings for each sign, which this test cannot see.

| Question | Test | Cases | Size | Needed for a lead | Chance value | Verdict |
|---|---|---|---|---|---|---|
| A. Do labels that come back in the text behave like names? | They gather on few pages | 240 | -0.03 | 0.31 | 0.70 | nothing |
| | Their surroundings are alike | 240 | -0.09 | 0.12 | 1.00 | nothing |
| B. Does the same label stand by the same kind of drawing? | The same kind on both pages | 57 | -0.06 | 0.17 | 0.97 | nothing |
| C. Is a label hidden in the text beside it, in a changed form? | In the passage of its own row | 194 | -0.03 | 0.11 | 0.80 | nothing |
| | On its own page | 47 pages | 0.01 | 0.12 | 0.41 | nothing |

There were enough cases for every test. For question B we had expected too few.

## Hidden labels, form by form

How many labels were found in the passage of their own row, and how many the other rows of the page give.

| Form looked for | Own row | Other rows |
|---|---|---|
| As it stands | 0 | 5.0 |
| One sign away | 23 | 24.0 |
| First two signs | 6 | 8.0 |
| First three signs | 3 | 4.5 |
| First and last sign | 11 | 10.8 |
| Inside a longer word | 1 | 3.3 |
| Split over two words | 0 | 0.5 |
| Front two signs off | 1 | 3.3 |
| Last two signs off | 3 | 2.5 |

These are figures, not tests. Lines within 25 words of the label were left out, as planned.

## What it rules out, and what it does not

- **Ruled out:** a strong tie, where on 8 pages in 10 the labels are names that also stand in the text, plainly, as a code word, shortened, split or inside longer words. The trial saw such a tie every time in four of the five tests, and 87 times in 100 in the fifth (same label, same drawing).
- **Not ruled out:** a tie on only a few pages. On 2 pages in 10 the trial mostly missed it.
- **Not ruled out at all:** a cipher with several spellings for each sign. The trial never saw one.
- **Not ruled out:** labels that are names, in a text that never uses those names.

## Two things we noticed, not results

We did not plan these, so they count for nothing until a new plan tests them.

- The 31 small-plant labels that come back did gather on few pages (size 0.76). All 240 labels together did not.
  *Added later the same day: this is most likely luck. One word made nearly all of it, because our score is unfair to
  rare words. Without it the other 30 give 0.12. See [the word cube](cube/README.md). The answers above do not change.*
- No label stood as it is in its own row's passage, where other rows gave 5.

No jar word came back in the text often enough to be counted in question A.

## What it changes

- **Trying plant names on labels that come back (Round 41) moves down the list.** That was the rule in [NEXT-ROUNDS.md](NEXT-ROUNDS.md).
- **Labels are not used as starting points for the key search**, except for ciphers with several spellings.
- The idea that labels name the things drawn gets weaker. It is not dead.
- The jar words as keys (Round 42) stay. A key would not be in the text.

This adds 5 tests on the book and 18 reported figures. These pages were used before.

Numbers: `results/round37/result.json`. No links file for the key search was filled, because no test gave a lead.

Sources are in the [plan](ROUND37-PLAN.md): the typed copy by [Zandbergen and Landini](https://www.voynich.nu/transcr.html), the [skribe](https://github.com/quimqu/voynich-scribe) by Quim Quadrada for the made-up books, and earlier work on labels by Marco Ponzi, Zhang and Sheng, and the Evidence Ledger.

AI wrote this page and ran the test, and no person has checked it.
