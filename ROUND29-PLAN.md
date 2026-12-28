# Round 29: the fake book test

Status: published
Plan id: ROUND29

*Written 28 December 2026, before any outside maker's book was scored. The program will
not start before this page is published.*

## The question

We found some habits of the Voynich manuscript and confirmed them on pages we had not looked at before. Do they tell
us that the book holds a message?

Other people have written programs that make up Voynich-like books with no message in them. If those books have the
same habits, the habits cannot tell a message from no message.

This test reads no page of the manuscript. No word is given a meaning.

## What this run can and cannot settle

It can show that a book with no message has a habit. That would be a clear answer.

It **cannot** show that a habit is a sign of a message. For that we need a cipher (a secret writing that can be read
back) that writes its own lines and pages. Two such programs exist, but neither can run: both need a table file that
their makers did not include (see "Books we could not make").

## The books

| Name in our files | What it is | Books | Message inside? |
|---|---|---|---|
| `skribe_whole` | A program that writes the whole book, [made by Quim Quadrada](https://github.com/quimqu/voynich-scribe). It learned from the whole real book. | 5 | no |
| `skribe_odd` | The same program. It learned from the odd leaves and wrote only the even ones, so it is the fairer of the two. | 5 | no |
| `markelov` | A program that copies and changes words, [made by Andrey Markelov](https://doi.org/10.5281/zenodo.25258611). It writes only the plant pages in the first handwriting and style (Currier A, scribe 1). | 5 | no |
| `linemaker2` | Our own line maker, version 2 (`src/line_make2.py`) | 5 | no |
| `latin` | A Latin travel book printed in 1484 (`data/compare/latin_1484_travel.txt`) | 1 | yes, plain |
| `naibbe` | Pliny in Latin, written in the [Naibbe cipher of Michael A. Greshko](https://github.com/greshko/naibbe-cipher). It is the published text, as packed with the markelov program. The 5 books start at 5 places in the one text, so they are not independent. | 5 | yes, cipher |

`naibbe` came with the markelov download and was added before anything was scored.

The first two makers and our own put their words into the real page shape: the same pages, lines and number of
words. That is how they were built. (The skribe program counts an unsure space as no space, so its lines hold fewer
words than ours.)

**The pouring rule.** `latin` and `naibbe` have no pages. Their words are poured in order into the real paragraph
lines, as many words as each line holds. A poured text knows nothing about our lines, pages or sheets. If it misses a
habit, that says nothing about ciphers.

The 4 leaves we still keep sealed are left out of every book.

## The habits and the pass rules

The measuring programs are those of the two earlier plans, unchanged: `src/heldback_run.py` and
`src/heldback2_core.py`. Each made-up book is cut the same way as the real one: the same 21 leaves are tested, and the
rest of the same made-up book is the background. No real page is mixed in.

| Habit | On the real pages | A made-up book passes when |
|---|---|---|
| A line avoids the first sign of the line above (P3) | 0.55 of chance, range 0.35 to 0.75 | its value is between 0.3523 and 0.7533 |
| Pages have their own spelling settings (P4) | 21.1, range 19.2 to 23.1 | its value is between 19.18 and 23.10 |
| The two leaves of a folded sheet are alike (H1a) | the partner came first on 5 of 7 sheets, second on 2 | the partner comes first or second on at least 5 of 7 sheets |
| One word opening starts paragraphs (T7) | 7 of 88 paragraphs, 0.062 above chance | the chance test gives 0.05 or less, and the size is at least half: 0.031 |
| Late plant pages lean to the recipe pages (T8) | 0.45 | the chance test gives 0.05 or less, and the size is at least half: 0.225 |

The numbers come from `results/heldback_results.json` (the first two) and `results/heldback2_results.json` (the
rest). The second file holds no ranges. So for the last two habits we use "at least half the size", the mark that both
earlier plans used, instead of making up a range after the fact.

Two makers wrote only part of the book, `skribe_odd` and `markelov`. For lines and page spelling we use every page
they wrote. The page spelling number grows with the number of words, so for `skribe_odd` the rule is: the chance test
gives 0.05 or less, and the value is at least the "half size" that the earlier program works out for that many words.
`markelov` has 5 of the 7 sheets and needs 4.

Every answer is one of four:

- **shown**: it meets the pass rule
- **there**: it misses the pass rule, but the chance test gives 0.05 or less and the habit has at least half its real size
- **not there**
- **cannot be asked**

## Which question can be asked of which book

| Habit | `skribe_whole` | `skribe_odd` | `markelov` | `linemaker2` | `latin` | `naibbe` |
|---|---|---|---|---|---|---|
| Line above (P3) | free | built in | fair | fair | poured | poured |
| Page spelling (P4) | free | built in | no | free | no | poured |
| Folded sheets (H1a) | free | no | built in | fair | poured | poured |
| Paragraph opening (T7) | free | learned elsewhere | no | free | no | poured |
| Late plant pages (T8) | fair | fair | no | fair | poured | poured |

- **free**: the maker took the habit off the very pages it writes. A pass is written down but never counts.
- **built in**: the maker saw the habit in the real book and wrote a rule for it. A pass counts, but only as "a person
  with no message could have this habit". It does not show that the habit comes by itself.
- **learned elsewhere**: its paragraph openings were counted on real pages other than the ones it writes. It counts.
- **fair**: nothing in the maker aims at this habit.
- **poured**: the text was poured in, so a miss says nothing.
- **no**: the book lacks the signs, pages or sheets that the question needs.

**Labels and ring text cannot be asked at all.** No maker writes them. So four of our confirmed habits are not tested
here: how labels start, what they avoid, how rare they are, and how ring text starts (T2, T3, T4 and T5).

**Paragraph ends** (ordinary last lines with only one word) are counted but have no pass rule. Every book here copies
the real line lengths, so it copies this habit too.

## How the verdict is reached

A maker shows a habit when at least 4 of its 5 books are "shown". Each habit gets one verdict:

- **nothing**: at least one maker with no message shows the habit, and the pass was not free. The habit does not
  separate a message from no message.
- **lead**: the habit separates the two. No maker without a message has it, at least two of them were fairly asked,
  and a cipher that writes its own lines and pages does have it. **This cannot come out of this run**, because we have
  no such cipher.
- **cannot tell**: anything else.

If all five habits come out as "nothing", none of them may be used for or against a message. If no made-up book shows
any habit, that is not good news for a message: it may only mean that these programs are poor copies.

## What the answer would change in `model/evidence.csv`

- Line above is "nothing": F17 for text shaped on the page (NM.WR) goes from "fits" to "says nothing either way". If
  `markelov` shows it, F18 against copying programs (NM.CC) can no longer stand, because it says such programs lack
  the habit.
- Page spelling is "nothing": F49 for ciphers (CI) and for no message (NM) go from "fits" to "says nothing either
  way". The row for our line maker (NM.LM) stays "fits", as the habit is built into it.
- Folded sheets, paragraph opening or late plant pages are "nothing": F53, F58 and F59 already say "nothing either
  way". They stay, and the reason now names this test.
- "Cannot tell" changes no row.

## The proof on known books

The full numbers are in `results/round29_proof.json`, made by `src/fakebooks_proof.py`.

- The measuring programs gave the recorded values again on the earlier plans' own made-up sets: 18 of 18 the same.
- The Latin book gave its recorded line value again: 1.0338 when letters are counted one by one. The earlier plan's
  program counts "ch" and "sh" as one sign and gives 1.0414.
- Our line maker gave its recorded range again for the link between neighbouring words: 0.2663 to 0.2735.
- The page shape is right: 513 pairs of lines and the same 7 sheets, as in the real run. It has 89 paragraphs against
  88, and 832 recipe words against 828, because the real run dropped words with an unreadable sign.
- The count of ordinary last lines matches: 601 paragraphs, 3 with one word. The books hold 589 and 2, because the 4
  sealed leaves are left out.
- The checks can fail. With every word shuffled, both known books miss every habit they can be asked about.
- Our line maker had the page spelling habit, as it should: "shown" in 1 book and "there" in 4 (14.3 to 21.3). Of the
  other four habits, one book of the five passed one (the paragraph opening). The Latin book passed none.
- Random leaves would pass the sheet rule by luck in 7 of 100 books (10 of 100 with 5 sheets). That is why 4 of 5
  books must pass.

## Limits

- The skribe and markelov programs learned from the real book, and their makers knew its habits.
- The page spelling rule is narrow. Our line maker has that habit on purpose and still fell inside the range only
  once in 5 books. That is why "there" is written down too.
- The habits are not independent of each other. Five "nothing" verdicts are not five separate findings.
- We have one typed copy of the manuscript and one way of splitting words into signs.
- `skribe_odd` has 54 paragraphs to test for the opening, not 89.

## Books we could not make

Both cipher programs with their own lines need `naibbe_tables.csv`, from
[Greshko's own files](https://doi.org/10.5281/zenodo.16415087). It is not packed with either one, and we have
not downloaded it yet.

- A cipher that remembers its last table and starts again on each line, by
  [Lexxx-Pro](https://github.com/Lexxx-Pro/voynich-boundary-analysis) (free to use, MIT licence).
- A cipher with a new key for each line and padding by copying, by
  [coforfe](https://github.com/coforfe/voynich-decipherment-tests) (code MIT, text CC BY 4.0).

Even with the table, they write lines but no pages or sheets. Only the line habit could be asked of them.

## Counting the tests

These are tests on made-up books. They are counted apart from the tests on the manuscript, which do not go up.

The run gives 108 answers: 80 on the outside makers' books and 28 on our two known books. The 28 were already seen in
the proof.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/fakebooks_read.py` | `4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475` |
| `src/fakebooks_score.py` | `ae251341979f9f8d95fc7b2520a7dec5fc36f99ef0dcb6bcb6f4d6afc5712a9e` |
| `src/fakebooks_proof.py` | `a8c55eba674d26f458ff143b7a0c07c978498316dfdd89621d2f64bf00d412dc` |
| `src/line_make2.py` | `045bc1c657d9989661ce691362f81063f7665aa79d0fe37418fa40bc89dcdb06` |
| `src/heldback_run.py` | `5a0065226abd64575e20d62fb128a68cb65a30cc35a864dc29c48b4e5607e703` |
| `src/heldback2_core.py` | `702f7e70f5540882295e699123cedd704410a16fbf9d5b08c6583a6174484b77` |
| `data/outside/fakebooks/list.json` | `4dd20975ba5e3a75ef7e767a846f4b2524f06567512a39de4f95e9cd10684bc9` |
| `results/round29_proof.json` | `283aab1b31a86a5d7e3acaa0c6c238bf63c79d456fd2bd9b2f66ea35c67363cf` |
| `results/heldback_results.json` | `313302ebe984408a177cdfc1a34701ba8d57a19fefc41296b4196c1cfa99b895` |
| `results/heldback2_results.json` | `1ad03dc24881284e09dfc2828a84b8f1d68845e55842befac956494cad6ad4e6` |
| `data/compare/latin_1484_travel.txt` | `09c42139d06905f29be881906776840d9785edfc851ed1d03aa03628ad3fa306` |
| `data/outside/skribe/x/scribe/scribe.py` | `26154305eeb18b812228dfbca60f6c852be08f65436b09f5c9a3bc397430558c` |
| `data/outside/skribe/x/scribe/measures.py` | `bf65c36334569b9f953d7cd3496040f4e5e50470246beda9f3819df04f5d1c87` |
| `data/outside/markelov/voynich-v1.0.zip` | `302030ef31d2b37f9bec57b8e242ce8a072a0a3775c8d40c9c92846dee2bf26b` |
| `data/outside/markelov/code/amarcus-voynich-9cd78fb/voynich_scribe.py` | `a0fd617168417705ccf4132a0772a0363c15e1c8d9b2f45067a29f3998482657` |
| `data/outside/markelov/code/amarcus-voynich-9cd78fb/data/naibbe.txt` | `0a4d7a747733e983aab903a9bef9f5e2425b718bee5a1b99938b1ee6d106e710` |

`list.json` holds the fingerprint of the page shape and of each of the 26 books. The program checks them all before it
starts. It also checks the two earlier measuring programs and both results files.
