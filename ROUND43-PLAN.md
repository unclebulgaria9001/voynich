# Round 43: is a row of plants a recipe for its jar?

Status: published
Plan id: ROUND43
Seed: 20261243

*Written 28 December 2026, after a trial on made-up books. Nothing has been run on the manuscript. The program will not start before this page is published. AI wrote this, and no person has checked it.*

## The answer first

**One run is worth doing.** The recipe pages have rows of drawings: a jar, then some plant parts, then a passage of text. If a row is a recipe, it should show in at least one of six ways. A clear rule that half of the rows follow would be seen about 9 times in 10 for the main two questions.

This aims at reading the book. If a jar's word is built from its plants by a rule, that rule is a way in.

```
   [ jar ]   [ plant 1 ]  [ plant 2 ]  [ plant 3 ]
    word  =    word    +    word    +    word  ?          SHARE, BUILD, COUNT

   the passage: "1 plant, 3 plant and 2 plant make jar" ?  RECIPE, JOIN, AMOUNT
```

The ideas come from a reader, 28 December 2026.

## The six tests

| Test | Question | Compared with |
|---|---|---|
| **SHARE** | Do the jar word and its row's plant words hold the same pieces: runs of two or three signs, the first sign, the last sign? Rare pieces count more | The jar words of a page dealt again among its rows |
| **BUILD** | Can the jar word be put together from its row's plant words? Four ways: first signs in order, last signs in order, first two signs in order, the front of one and the back of another | The same |
| **COUNT** | More plants in the row, a longer jar word? | The same |
| **RECIPE** | Does the passage name nearly all plants of its row and the jar, plainly or in one of nine forms (the forms of [Round 37](ROUND37-PLAN.md))? A few full rows count for more than many rows with one find | The rows dealt again to the passages of their page |
| **JOIN** | Does one small word, or one word beginning or ending, come more often where there are more plants, as "and" would? About 60 candidates are tried, and chance gets the same choice | The numbers of plants dealt again inside the page |
| **AMOUNT** | As in "1 root, 3 leaves": does one of the 12 commonest words stand just before a rare word more often where there are more plants? | The same |

- JOIN and AMOUNT need no name to be recognised. They could show a list even if the names are in code.
- Everything is compared inside one page only. So the habits of a page or a sheet cannot make a lead.
- Rows are counted, never single words: 29 rows with a jar and a plant for the first three tests, about 30 rows for the others.

## What was asked before

| Question | Before |
|---|---|
| A label in the passage beside it | [RECIPE](RECIPE-RESULT.md) and [Round 37](ROUND37-RESULT.md): nothing. RECIPE here is partly a repeat. New: it asks for the whole row at once, with the jar |
| Are labels in a row alike? | [ROWLAB](ROWLAB-RESULT.md): nothing, with the jar words left out. New: the jar against its plants |
| The number of drawings and the length of the passage | [PICREC](PICREC-RESULT.md): nothing. Left out here |

I know of nobody else who tested whether the jar word is built from the plant words. I have not searched every forum.

## The marks, fixed now

| Test | Fewest rows | Least size for a lead |
|---|---|---|
| the jar word and its row's plant words share pieces (SHARE) | 20 | 0.16 |
| the jar word can be built from its row's plant words (BUILD) | 20 | 0.71 |
| more plant words in the row, a longer jar word (COUNT) | 20 | 0.35 |
| the passage holds nearly all words of its row (RECIPE) | 20 | 0.49 |
| a joining word grows with the number of plants (JOIN) | 20 | 0.26 |
| a common word before a rare word, once for each plant (AMOUNT) | 20 | 0.48 |

| Verdict | Rule |
|---|---|
| lead | Enough rows, a chance value of 0.05 or less after correction for six tests (the Holm rule), and the least size |
| nothing | Enough rows, and a chance value above 0.05 before correction |
| cannot tell | Anything else |

The sizes were set on half of 1,500 made-up books with no rule in them: 99 in 100 stay under them, for the worst habit of the writer. They were checked on the other half.

## The trial

5,200 made-up books in the manuscript's page shape, with text from [skribe books](https://github.com/quimqu/voynich-scribe).

**False leads, no rule in the book:** 11 of 750 books (1 in 100 or so). By habit of the writer: none 1, skribe 0, pet words 3, copying from nearby 2, both 5, of 150 each.

**How often a real rule is seen**, in 100 books (50 made for each):

| What was planted | Test | All rows | 3 in 4 | Half | 1 in 4 |
|---|---|---|---|---|---|
| First sign of each plant makes the jar | BUILD | 100 | 100 | 96 | 52 |
| Last sign of each plant | BUILD | 100 | 100 | 88 | 38 |
| First two signs of each | BUILD | 100 | 100 | 92 | 36 |
| Front of the first plant, back of the last | BUILD | 100 | 100 | 94 | 42 |
| First signs, order lost | BUILD | 92 | 72 | 34 | 12 |
| Pieces from anywhere in three plants | BUILD | 80 | 32 | 14 | 0 |
| First signs, 1 in 4 wrong | BUILD | 100 | 96 | 74 | 26 |
| The jar word is as long as the row has plants | COUNT | 100 | 70 | 24 | 6 |
| The passage names every plant and the jar, plainly | RECIPE | not tried | not tried | 98 | 36 |
| The same, one sign changed or shortened or split or inside | RECIPE | not tried | not tried | 88 to 98 | 26 to 44 |
| The same small word between the plants | JOIN | 100 | 40 | 8 | 0 |
| The same word beginning on each plant but the first | JOIN | 38 | 8 | 0 | 0 |
| A number word before each plant | AMOUNT | 96 | 28 | 0 | 0 |
| **Any of these in a cipher with 3 spellings for each sign** | BUILD, RECIPE | **0** | **0** | **0** | **0** |

## What each verdict would mean

- **BUILD "nothing"** rules out a clear rule that half of the rows follow. It does not rule out a rule on 1 row in 4, a loose mix of pieces, or a cipher with several spellings.
- **RECIPE "nothing"** rules out passages that name the whole row on half of the rows, in these nine forms.
- **JOIN and AMOUNT "nothing" say little.** They rule out one "and" or one set of number words only if nearly every passage is a plain list of its plants.
- **A lead is not a reading.** In made-up books, a writer who copies from nearby words often gives SHARE and BUILD a low chance value (74 and 53 books in 100) without any rule. The least size keeps most of those out. A lead there would still need that reason ruled out.

## Limits

- **These pages are not fresh.** Labels on them were tested before.
- Which passage and which jar go with which row comes from the typed order, not from the drawing.
- Lines that start within 25 words of the labels are left out of RECIPE, as in Round 37, because of copying from nearby. JOIN and AMOUNT use the whole passage.
- 29 rows is few. Weak rules cannot be seen.
- After Round 37 we counted how many labels of each page stand in that page's text as written (59 of 669, and 0 of 36 jar words). No test, mark or setting here was changed because of it.
- The 4 sealed leaves (8, 48, 49 and 51) are not asked for.

## The run

`python -I src/round43_run.py --run-round-43-once` reads the recipe pages of `ZL3b`, the first typed copy, once, through `src/book.py`. It uses 20,000 shuffles. It adds 6 tests and 5 reported figures to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round43.py`. The trial: `src/round43_proof.py`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round43_run.py` | `fef282a0424c9e8a103ea473d3e5cf7f502f966b91383c1e7c93d1bbd83eaef1` |
| `src/round43_core.py` | `14aa854b773ebdd5585507d16f63be53b696714106e38cca12f47f50a85f1b81` |
| `src/round43_proof.py` | `9abff66228b5a6a7f603edd675161d0549ddc515259b62934442420c4bd2ed26` |
| `src/round37_core.py` | `448139a521aa875d18fcd21342f1776bc6db03773be66488741e54f8f17f6583` |
| `src/round37_proof.py` | `a19ccf02dada4c1ec9fb5d1653c824fcb30b1fda00259fca27bbe1ab06fbb3af` |
| `src/recipe_core.py` | `15a6a17339850b182c6875622dc060933a7a9dc149186bc24f017983ff709cc0` |
| `src/round34_books.py` | `6ea475bb63b89c11a030399112f56de62dbdf9b5cdee3fdf6862638fb61f45e1` |
| `src/fakebooks_read.py` | `4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475` |
| `src/heldback_run.py` | `5a0065226abd64575e20d62fb128a68cb65a30cc35a864dc29c48b4e5607e703` |
| `src/heldback2_core.py` | `702f7e70f5540882295e699123cedd704410a16fbf9d5b08c6583a6174484b77` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `results/round43/books.jsonl` | `34e671231eb014bbb4764289c4a3c5be9b123b1cee2fe9d6b8f1f768ed13c4be` |
| `results/round43/proof.json` | `f6cb7061b408a3d7e5433d6067b1fb1dde72660b00ff04a8f2725dc932b3fafc` |
| `ZL3b-n.txt`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copy: [Zandbergen and Landini](https://www.voynich.nu/transcr.html).
- The skribe: [Quim Quadrada](https://github.com/quimqu/voynich-scribe) (MIT licence).
- The correction for many tests: [Holm, 1979](https://www.jstor.org/stable/4615733).
