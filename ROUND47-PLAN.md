# Round 47: do the first signs of the lines hold a message, or only a habit?

Status: published
Plan id: ROUND47
Seed: 20261247

*Written 28 December 2026, after a trial on made-up books. This test has not been run on the manuscript, and the program will not start before this page is published. AI wrote this, and no person has checked it.*

## Why this question

[Round 38](ROUND38-RESULT.md) ran our message finder on the book. It rang at one place only: the first sign of each line, read down the page. A writing habit was already known there, so the answer was "cannot tell". This round asks which it is.

It serves both goals. A message there would be a short stream to work on. If there is none of the kinds covered here, one more hiding place is closed.

## The idea

**The habit** ([LINESTARTS.md](LINESTARTS.md)): a line tends not to start with the same sign as the line above, and some signs like to follow others. It reaches one line down and stops at each paragraph.

**A message** spelt down the line starts would do more:

```
 habit:     line 1 -> line 2 -> line 3  |  new paragraph: starts again

 message:   line 1 -> line 2 -> line 3 ----> carries on into the next paragraph
               \________________/
               still linked, two lines apart
```

## What is measured

| Name | Question |
|---|---|
| TWO | Once the sign right above is known, does the sign two lines up still tell something? |
| THREE | Does the sign three lines up tell something? |
| OVER | Is the last line of a paragraph linked to the next free line, in the next paragraph? |
| ALL | TWO, THREE and OVER added up |
| PAIR | If two lines make one letter, odd and even lines are linked unequally. Are they? |
| PAIR+ | The same, counting the first lines of paragraphs as places too |

The first line of a paragraph is not read, because it nearly always starts with a tall sign. Each figure is compared with 200 made-up writers who have only the habit, fitted to the book's own pages. The figure is how far the book stands above them, in spreads (a spread is the usual size of a chance wobble).

## The rule, fixed now

| Verdict | Rule |
|---|---|
| **lead** | OVER is 3.69 or more **and** ALL is 5.46 or more; or PAIR is 3.34 or more; or PAIR+ is 3.49 or more |
| **nothing** | OVER, ALL, PAIR and PAIR+ are all under those marks |
| **cannot tell** | Anything else: OVER or ALL reaches its mark, but not both |

It is one test with one verdict. The marks were set so that 99.5 of 100 books by the worst kind of writer with no message stay under each of them.

## The trial

2,840 made-up books set the marks. 2,840 others, from other old texts, checked them. How often each sign starts a line, and what follows what, are the counts we [published on 24 December](results/linestarts_describe.json).

**Writers with no message, check books, 200 of each: 8 false leads in 1400.**

| Kind | lead | cannot tell | nothing |
|---|---|---|---|
| No habit | 0 | 0 | 200 |
| The habit as published | 0 | 0 | 200 |
| The habit twice as strong | 3 | 0 | 197 |
| Pages very different | 1 | 6 | 193 |
| Pages alike | 2 | 0 | 198 |
| Rates lean with the place in the paragraph | 2 | 0 | 198 |
| Rates wander inside the page | 0 | 4 | 196 |

**Writers made to fool the test, 60 of each:**

| Kind | lead | cannot tell | nothing |
|---|---|---|---|
| Also avoids the sign two lines up, a little | 2 | 0 | 58 |
| Also avoids the sign two lines up, strongly | 0 | 0 | 60 |
| Copies 1 start in 10 from 2 to 5 lines up | 0 | 0 | 60 |
| Copies 1 start in 4 from 2 to 5 lines up | 0 | 0 | 60 |

**Messages this test covers, 60 of each: 419 of 420 found.**

| Kind | lead | cannot tell | nothing |
|---|---|---|---|
| One sign a letter | 60 | 0 | 0 |
| Letters share signs | 59 | 1 | 0 |
| One sign a letter, clerk avoids the sign above | 60 | 0 | 0 |
| Two lines a letter | 60 | 0 | 0 |
| Two lines a letter, 3 ways each | 60 | 0 | 0 |
| Two lines a letter, through paragraph starts | 60 | 0 | 0 |
| Two lines a letter, 3 ways each, through paragraph starts | 60 | 0 | 0 |

"Letters share signs" means one sign can stand for several letters. "Two lines a letter, 3 ways each" means each letter can be written with three different pairs.

**Messages it does not cover, 60 of each:**

| Kind | lead | cannot tell | nothing |
|---|---|---|---|
| Several signs a letter | 3 | 3 | 54 |
| Several signs a letter, clerk avoids the sign above | 0 | 7 | 53 |
| Letters share signs, clerk avoids the sign above | 57 | 3 | 0 |
| One sign a letter, through paragraph starts | 58 | 1 | 1 |
| Letters share signs, through paragraph starts | 23 | 19 | 18 |
| No vowels, letters share signs | 54 | 6 | 0 |
| No vowels, several signs a letter | 0 | 1 | 59 |
| Letters share signs, 1 in 5 wrong | 30 | 13 | 17 |
| Several signs a letter, 1 in 5 wrong | 1 | 0 | 59 |
| Letters share signs, 1 line in 4 is filler | 7 | 8 | 45 |
| Letters share signs, half the lines are filler | 0 | 0 | 60 |
| Several signs a letter, 1 line in 4 is filler | 0 | 0 | 60 |
| Several signs a letter, half the lines are filler | 0 | 0 | 60 |

The two measures for pairs and the "through paragraph starts" kinds were added during the building, after a first look showed that such messages would be missed. That was on made-up books only.

## What each verdict would mean

- **Nothing** would rule out a message down the line starts in the covered kinds, over the whole book. It would **not** rule out a cipher with several signs for each letter, a message with much filler, one with many mistakes, or a message on only some pages.
- **A lead** would not be a reading. It would mean the line starts are linked further than the habit reaches. Next would come a key search on that stream, and a check on the second typed copy.

## Limits

- **These pages are not fresh.** Earlier tests on part of the book found no link two or three lines apart ([TRIED.csv](TRIED.csv), rows 180 and 195). So "nothing" is the likely answer. New here: links over the paragraph gap, letters made of two lines, and a trial that says which messages would have shown.
- The marks come from our own made-up writers. A habit we did not think of could pass them.
- Only about eight signs start most lines. A letter for each sign needs more, so rare signs would have to carry many letters. A plain cipher there is unlikely from the start.
- One typed copy is read. The first signs of lines are easy to read, so typing should matter little, but we have not tested that.
- The 4 sealed leaves (8, 48, 49 and 51) are not asked for. Lines whose first sign cannot be read are left out.

## The run

`python -I src/round47_run.py --run-round-47-once` reads `ZL3b`, paragraph lines, once, through `src/book.py`. It adds 1 test and 6 reported figures to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round47.py`. The trial: `src/round47_proof.py`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round47_run.py` | `6dd46190c5e4ea85fdc18948599f224debc9f29b8ee813dac80c2c4a6bfd47f4` |
| `src/round47_core.py` | `f151131ed81845355d4fbcd988819326f80661bb20c8a65951483be10bc0d62a` |
| `src/round47_books.py` | `c7fe050b34596688d272eda44e4c7f6eea47177ca3e3b1b5278df881778a9de6` |
| `src/round47_proof.py` | `2e5de64b24813adad4a267cbcf798c208ab316375839d964b8beb7110b01d56d` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `results/linestarts_describe.json` | `1264e6210c72c7877f279c505a45b11aa1378255071488ea98a0dedf03645089` |
| `results/round47/books_try.jsonl` | `943fdfcd9853bd6b24c3e06bcedc125fbcd7e1cd09efcc6e8a39daa7dd5cb5fb` |
| `results/round47/books_check.jsonl` | `3f5f60608041792599484f11f468e34247ed2576ac2a0904110afdb969929037` |
| `results/round47/marks.json` | `98b43d1b8a9432de2fb4ebac83cd989953dd83a6f3d32429aaa5f89b947f2c86` |
| `results/round47/proof.json` | `7876151f7831f0ec4407378b4702d51a3c71d3590d5789202417869255bb0749` |
| `ZL3b-n.txt`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copy: [Zandbergen and Landini](https://www.voynich.nu/transcr.html).
- The habit was first described on the [Voynich Ninja forum, 8 August 2024](https://www.voynich.ninja/thread-4343.html). Others who measured it are listed in [LINESTARTS-SEARCH.md](LINESTARTS-SEARCH.md).
- A key read down the line starts was suggested by [Nick Pelling, 2010](https://ciphermysteries.com/2010/03/20/voynich-cipher-crib-thoughts).
- The old texts are listed in [SOURCES.md](SOURCES.md).
