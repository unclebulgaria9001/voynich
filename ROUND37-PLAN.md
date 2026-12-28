# Round 37: can the words beside the drawings be tied to the text?

Status: published
Plan id: ROUND37
Seed: 20261237

*Written 28 December 2026, after a trial on made-up books. Nothing has been run on the manuscript. The program will not start before this page is published.*

## The answer first

**One run is worth doing, for two of the three questions.** The third most likely has too few cases.

| Question | Enough cases? | What the trial says |
|---|---|---|
| A. Do labels that come back in the text behave like names? | Yes, by published counts | A strong tie is seen every time |
| B. Does the same label stand by the same kind of drawing? | Probably not. It needs 20 words, and I expect 10 to 15 | Likely "cannot tell" |
| C. Is a label hidden in the text beside it, in a changed form? | Yes: 186 labels on the recipe pages | A tie on 8 pages in 10 is seen every time |

- With no tie in the book, the run gave a false "lead" in 11 of 500 made-up books (2 in 100).
- A cipher with several spellings for each sign hides every tie from this test. "Nothing" would not touch it.
- No word gets a meaning, whatever comes out.

A **label** is a word written beside a drawing. **Body text** is the running text in paragraphs. The **recipe pages** have jars, small plants and short passages.

## Why ask

A key search needs a starting point: a word whose place we can guess. If a label is a name, and the text beside it uses the same name, those two places belong together. That is such a starting point.

```
   [ jar ]  [ plant ]  [ plant ]        <- a row of drawings
    label    label      label
        \      |       /
   the passage written under the row    <- is a label in here, perhaps shortened, split or inside a longer word?
```

## What was already asked

| Part | Who asked it before | What we do |
|---|---|---|
| Labels as they stand, on their own page | [LABELREF](LABELREF.md) and [RESHEET](RESHEET-RESULT.md): a weak hint. [Zhang and Sheng, 2026](https://arxiv.org/html/2610.34499v1): no more than chance | The page test here is partly a repeat |
| Labels as they stand, in the passage beside them | [RECIPE](RECIPE-RESULT.md): 3 of 105, as luck gives, on ten pages | Partly a repeat. Six more pages and eight changed forms are new |
| Split labels and labels with a front part added | [Marco Ponzi, 2017](https://www.voynich.ninja/thread-2013.html): about 4 finds in over 200 recipe labels, by hand, no check against luck. [The same writer](https://www.voynich.ninja/printthread.php?tid=2014), bathing pages: 23 of 124 finds on the same leaf, about 10 in 100 expected | New: a check against luck, with the same number of tries |
| Pieces of labels on the page of the matching big plant | [Evidence Ledger](https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit), row R129: nothing | Left out |
| The same label by the same kind of drawing | Evidence Ledger, row R155: 10 repeated recipe labels, the drawings are not alike by eye. Row R137: labels are not shared between parts more than chance. Ponzi: one group of equal labels by alike bathers. [A Reddit reader](community/same-word-different-images.md) asked it for one word. RECIPE: jar words are not alike | New only in its method: line types instead of the eye |
| Do labels keep to pages with the same kind of drawing? | LABELREF: 0.99 times chance | **Left out.** It is a repeat. And the typed copy tells the kind of drawing on a text page only through the part of the book, so the two cannot be told apart |
| Do labels that come back gather, and in alike surroundings? | I found nobody who tested this. Gathering in general was used by [Montemurro and Zanette, 2013](https://doi.org/10.1371/journal.pone.0066344) to find keywords | New |

[Zandbergen](https://voynich.nu/extra/labels.html) also counts labels, and says many of them stand in the text. I could not open all forum replies, so an older test may exist.

## Jars and small plants

The typed copy does tell them apart. Its [format](https://www.voynich.nu/software/ivtt/IVTFF_format.pdf) (table 9) has a line type for each:

| Line type | Drawing | Words |
|---|---|---|
| Lc | jar | 40 |
| Lf | small plant | 210 |
| Lz | zodiac figure | 350 |
| Ln | bather | 65 |
| Lt | tube or tub | 56 |
| Ls | star | 86 |
| Lp | big plant | 5 |
| L0, La | no clear drawing | 352 |

These are counts of places, from `data/outside/fakebooks/layout.json`. Jars and small plants are reported apart in every test. 40 jar words are too few for a verdict of their own, so they get figures only.

## The five tests

| Test | Question | What is counted | Compared with |
|---|---|---|---|
| **Gathering** | A, main | For a label word used 2 to 15 times in one part of the book: how often two of its uses share a page | Ordinary words of the same part, used as often, about as long, and opening alike |
| **Surroundings** | A, second | How often two uses share the word before, the word after, the place in the line, and the first line of a paragraph | The same |
| **Same drawing** | B, main | For a word that is a label on two pages: is the kind of drawing the same? | The kinds of drawing on a page moved round, in the typed order |
| **Beside** | C, main | Recipe pages: is a label, in any of nine forms, in the passage of its own row? | The labels of a row moved as a group to the other passages of that page |
| **On its page** | C, second | The same for all labels, on the whole page and in ring text | The other pages of the same part, and ordinary words of the same page |

The nine forms: as it stands, one sign away, the first two signs, the first three, the first and last, inside a longer word, split over two neighbouring words, two signs off the front, two signs off the back.

- **The same number of tries.** Every label is looked for in all nine forms in every passage. Only the rarest form found counts, and a form that is found everywhere counts for little.
- **Labels move together:** a page's labels, or a row's labels, are never dealt out one by one.
- **Copying from close by.** A writer may copy words he has just written. That ties labels to the text next to them without any meaning. In a first trial it gave false leads in every book. So in both C tests, lines within 25 words of the label are left out.
- In A, uses on the label's own page are left out. That is question C.
- For question A there must be two chance values, one against ordinary words and one with each page's labels as a group. The worse one counts.

## The marks, fixed now

| Test | Fewest cases | Least size for a lead | May say "nothing"? |
|---|---|---|---|
| label words that come back gather on few pages (GATHER) | 45 | 0.31 | yes |
| their surroundings are alike (ALIKE) | 160 | 0.12 | yes |
| the same label word, the same kind of drawing (KIND) | 20 | 0.17 | yes |
| a label hides in the passage beside it (BESIDE) | 150 | 0.11 | yes |
| a label hides on its own page (PAGE) | 40 | 0.12 | yes |

| Verdict | Rule |
|---|---|
| lead | Enough cases, a chance value of 0.05 or less after correction for five tests (the Holm rule), and the least size |
| nothing | Enough cases, and a chance value above 0.05 before correction |
| cannot tell | Anything else |

A question takes the verdict of its main test. A second test has its own verdict and cannot make its question a lead.

- **What a case is:** a label word (tests 1 to 3), a label (test 4), a page (test 5).
- **What size means:** in tests 1 and 2, how many spreads (standard deviations) above ordinary words. In test 3, how much the share of equal kinds is above chance. In tests 4 and 5, the extra surprise per label, on a scale where a find that luck gives on 1 page in 10 counts 2.3.
- The sizes were set on half of the 1,000 books with no tie: 99 in 100 stay under them. They were checked on the other half.

## The trial

5,040 made-up books in the manuscript's own page shape. The text is from 20 [skribe books](https://github.com/quimqu/voynich-scribe), which are made without a message. As in the published count, about two labels in three never come back in the text.

**False alarms, no tie in the book** (100 books each):

| Habit of the writer | Books with any false lead |
|---|---|
| None, words shuffled | 3 |
| The skribe's own habits | 2 |
| Each page has pet words, 3 in 10 | 2 |
| 1 word in 5 copied from the 20 words before | 2 |
| Pet words and copying together | 2 |

**How often a real tie is seen**, in 100 books, at the hardest step of the correction (40 books each):

| What was planted | On 8 pages in 10 | On 4 in 10 | On 2 in 10 |
|---|---|---|---|
| Beside: plain name, or one code word for each name | 100 | 80, 78 | 38 |
| Beside: one sign changed | 100 | 80 | 28 |
| Beside: first three signs | 100 | 80 | 40 |
| Beside: first and last sign | 100 | 73 | 18 |
| Beside: inside a longer word | 100 | 75 | 35 |
| Beside: split over two words | 100 | 70 | 25 |
| Beside: front off, back off | 100 | 55, 73 | 15, 30 |
| **Beside: cipher with 3 or 5 spellings** | **0** | **0** | **0** |
| On its page: all forms but the ciphers | 100 | 65 to 90 | 5 to 20 |
| Gathering: names on two pages | 100 | 100 | 75 |
| Surroundings: names in set phrases | 100 | 73 | 18 |
| Gathering and surroundings, cipher | 0 | 0 | 0 |

- "On 8 pages in 10" means that on those pages the labels are names, and 8 in 10 of them stand once in the text.
- One code word for each name looks the same as a plain name to this test.

**How many cases are needed**, with a tie on 8 pages in 10 (test 3: 8 words in 10):

| Test | Cases and share seen |
|---|---|
| Gathering | 20: 50 in 100. 47: 98 in 100 |
| Surroundings | 46: 18. 89: 65. 163: 88 |
| Same drawing | 10: 15. 15: 66. 20: 87 |

So "nothing" rules out a tie on 8 pages in 10. **It does not rule out a tie on 2 pages in 10**, and for most forms not one on 4 in 10.

## How many cases will there be?

No word was asked for to answer this. Published figures say:

- **A:** 31 of 143 recipe labels come back twice or more in the text. At that rate the made-up books had about 137 cases. Enough for gathering. Surroundings needs 160, so it may end as "cannot tell".
- **B:** only pages with two kinds of drawing can tell: the jar pages and some bathing pages. The Evidence Ledger knows 10 repeated recipe labels, and Ponzi 5 groups of equal or nearly equal bathing labels. That is under 20.
- **C:** set by the page shape: 186 labels beside a passage, and 47 pages.

If there are fewer cases than the mark, the answer is "cannot tell". That rule is in the program.

## What a lead would give the key search

The run writes `results/round37/links.json`, only for tests that give a lead. It holds places, never words:

| Field | Example (made up) |
|---|---|
| label | f88r.3.w1 |
| page or place in the text | f88r, or f21v.5.w4 |
| form found | split over two words |
| weight | how rare that find is by luck |

- The search can then ask of every key: do these two places come out as the same thing more often than other pairs? It scores keys. It does not start from a meaning.
- Many links will be luck, also after a lead. They must be used as a group.
- The search must try its keys on made-up links as well.
- **A lead is not a reading.** Names are one reason. A writer who takes words from the labels while he writes the passage is another, and this test cannot fully shut that out.

## What each verdict changes

| Question | lead | nothing |
|---|---|---|
| A | The gathered words go to the key search as places | Labels are no better starting points than ordinary words |
| B | Equal labels are linked in the key search | Equal labels are not used as links |
| C | The links go to the key search | Labels are not used as starting points, unless the kind of message is a cipher with several spellings |

## Limits

- **These pages are not fresh.** Labels were tested on them before. New here are the changed forms, gathering, and six recipe pages for the beside test. A lead could only be checked on another copy or by eye.
- Which passage goes with which row comes from the typed order. In RECIPE's trial, wrong pairs cost about 20 in 100 of the power for a middling tie.
- Which drawing a label belongs to is often unsure ([PICREC](PICREC-RESULT.md)). Rows are safer than single drawings.
- Leaving out the lines close to the label loses names that stand only there.
- Two or three words on one label line are taken as separate labels.
- The strength of the habits in our made-up books is a guess. Stronger copying, or copying from further away, would give more false leads.
- We saw a few label words while reading other people's notes about earlier tests. Nothing was set from them.
- The 4 sealed leaves (8, 48, 49 and 51) are not asked for.

## The run

`python -I src/round37_run.py --run-round-37-once` reads `ZL3b`, the first typed copy, once, through `src/book.py`. It uses 10,000 shuffles. It adds 5 tests and 18 reported figures to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round37.py`. The trial: `src/round37_proof.py`.

**My advice: run it once, and expect "nothing" for C.** Exact labels were already at luck. B costs nothing extra, but should not be waited for.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round37_run.py` | `7b01217957f7a46ea35790b3eb6ce74c203fa74d76ef2f3cc360b9ef21096145` |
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
| `results/round37/books.jsonl` | `7a26a721eb736f164cac06b2c80c5c2401e4e2a93d57b4c2726dc6789bb5e3ca` |
| `results/round37/proof.json` | `c40a5c697f68e648c8091e63543e00b23d40717ddbc5724dc85a6ac3aee76594` |
| `ZL3b-n.txt`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copy: [Zandbergen and Landini](https://www.voynich.nu/transcr.html).
- The skribe: [Quim Quadrada](https://github.com/quimqu/voynich-scribe) (MIT licence).
- The correction for many tests: [Holm, 1979](https://www.jstor.org/stable/4615733).
- Earlier work on labels: linked in the table above.

AI wrote this, and no person has checked it.
