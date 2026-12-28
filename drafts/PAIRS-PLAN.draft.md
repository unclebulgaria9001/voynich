# Pairs plan: do the same two words stand side by side again far away? (DRAFT, NOT RUN)

*Written 28 December 2026 (UTC). DRAFT, NOT RUN. Nothing on this page was measured on the manuscript's text. The
manuscript was used only for its layout (how many pages, words on each page, which pages share a folded sheet,
section and Currier language of each page) and for a plain word-count list used to build made-up texts. No word is
given a meaning.*

## The answer first

**Recommendation: DO NOT RUN, in any sample, in this form.**

- The fixed figure (every use of a word pair that comes back far away, against a same-page shuffle) now separates
  every real book we hold from every page-bound no-message maker at whole-book size and in Currier B, on both
  halves. The Spanish book that failed the first try now scores 34 spreads above the shuffle.
- But a copier that now and then copies two to four neighbouring words from far back in the text passes for a
  real book. At whole-book size it needs only about 1 word in 20 to sit in such a copied run. A gentle version of
  it also matches the manuscript's published counts of repeated two-word and three-word runs. So a "lead" could not
  tell a message from that kind of copying.
- "Nothing" is never available: books with half their words replaced by filler were found only 2 to 6 times in 10.
- By the rule written before the proof, the whole book and Currier B would be allowed to run and Currier A and the
  plant pages would not. The brief counts the run copier as a fair opponent, and it overlaps the real books, so the
  overall answer is "do not run" until a way to tell far run-copying from language has been found and proved.

## The question

A real language joins words by what they are. So the same two words stand side by side, in the same order, again
and again, also many pages apart ("of the", "rose water", "take the root"). Text made by copying and changing joins
words by where they sat on the page. Once the line it copied from is out of sight, it has no memory of which word
stood next to which. This is the test asked for in section 1 of the second outside review ("Beat copy-and-change").
It follows the returns test ([RETURNS-PLAN.draft.md](RETURNS-PLAN.draft.md)), which failed because copy-and-change
text scored like a real book.

```
  pages of the book, in order  ->        page 12                       page 87 (other folded sheet)

  [1] a language                         ... take | the root ...          ... take | the root ...
                                               \_______/                        \_______/
                                         the same two words, same order, 75 pages apart:
                                         "take" and "root" are joined by what they mean

  [2] copying from the line above        ... qokeedy | chedy ...          ... okeedy | shedy ...
                                               \______/                         \______/
                                         each word is a changed copy of a word nearby;
                                         far away, the pair is not kept

  [3] copying short runs from far back   ... qokeedy | chedy ...  - - - copied - - ->  ... qokeedy | chedy ...
                                         the pair IS kept far away. This copier can fake the test
                                         (see "The copier that copies runs")
```

## Why the first try failed on the Spanish book, and the fix

The reviewer's first figure counted how many different word pairs came back far apart. The Spanish medical book
(`spanish_1545_medicine_sevillana-medicina.txt`) scored -0.7 spreads at full size. `src/pairs_spanish.py` looked at
why (results in `results/pairs/spanish_diagnosis.json`):

- **It was not that the shuffle keeps too much.** The shuffle froze about half the words (0.50 of them could not
  move to a different word), but so it did in the German herbal, which passed (0.54).
- **The count was swamped by pairs of very common words.** In this book "y" is nearly 1 word in 10, and "de",
  "que", "la" and "en" are 3 to 5 in 100 each. Of the 2,161 different pairs that came back far apart, 1,984 used
  one of the 50 commonest words. Such pairs come back far apart in any order of words, so the shuffle makes just as many.
- **The real book uses its pairs more often, not more of them.** The real text had 754 far pairs the shuffle lacked;
  one shuffle had 780 the real text lacked. But the real far pairs were used 7.0 times each on average, against 5.9
  in the shuffle ("de la" 189 times, "de moler" 94 against 66). Counting different pairs throws that away.

**The fix: count every use, not every different pair.** Under that figure ("tokens") the Spanish book scores 34
spreads above the shuffle at full size and 23 in the Currier B size. A second fix, counting only pairs of less
common words ("rare"), also works (18 and 14).

## The statistic, exactly

All of it is in `src/pairs_core.py`. The text is laid on the manuscript's pages in book order (paragraph lines
only; labels, rings and radii left out).

1. **Pairs.** Every two neighbouring words on a page, in order. Pairs of the same word, or of two words one sign
   apart, are left out (copying makes those on its own).
2. **Far.** A pair comes back far away when it is on two pages at least 10 pages apart that are on different folded
   sheets.
3. **The figure ("tokens").** The number of uses of pairs, counting each use on a page that has a far partner.
4. **The reference.** The same count after shuffling the words inside each page, 20 times, where a word may only
   move to a slot whose old word had the same first and last sign. So the sign-to-sign link between neighbours is
   kept, and page or sheet habits are kept too, because nothing leaves its page.
5. **The score.** How many spreads (standard deviations) the figure sits above the shuffle average.

No spelling merge is used. Page and sheet spelling habits can only lower the score: they make the same pair look
different on far-apart sheets. The proof checks this (sheet habits planted lowered real books but never lifted a
no-message text).

## Choosing the figure

Five figures were tried: different pairs ("types", the reviewer's), every use ("tokens"), pairs of less common
words only ("rare"), words two apart ("skip"), and order-keeping (of word pairs that meet far apart in either order,
the share that meet in the same order). The rule for choosing was written down before the proof ran
(`results/pairs/selection_rule.txt`): on the fix half only, keep the figure whose smallest share of real books above
every fair no-message text, over the four samples, is largest; ties go to the larger smallest gap.

| Figure | Share of real books above every fair no-message text (smallest over the 4 samples, fix half) | Smallest gap, in spreads |
|---|---|---|
| Different pairs (types) | 0.93 (the Spanish book fails at whole-book size) | -3.4 |
| Every use (tokens) | **1.00** | **5.3** |
| Less common words only (rare) | 1.00 | 2.1 |
| Words two apart (skip) | 0.80 | -1.1 |
| Order-keeping (order) | 0.75 | -1.7 |

"Tokens" was chosen. Order-keeping is weak because, at these sizes, few word pairs meet far apart in both orders.

## The texts used for the proof

Made by `src/pairs_texts.py` and `src/returns_texts.py`, scored by `src/pairs_proof.py`, read by
`src/pairs_decide.py`. Every text is cut to the size of the sample and poured onto the manuscript's own pages.

**Real books.** Every book in `data/compare/` long enough for the sample (`.train` copies and the plant catalogue
left out): 29 at whole-book size, 33 for Currier B, 39 for Currier A and the plant pages. Each was scored plain, with
sheet-by-sheet spelling habits planted (four common letters written in a variant form at a rate that belongs to the
sheet), and, for six books, with each letter swapped for another sign. The habits do nothing to the Arabic book,
which has no capital letters to use as the variant form.

**Thinned books.** Twelve herbals, medical and recipe books with 25%, 50%, 75%, 85% or 90% of their words, at random
places, replaced by filler drawn from the same stretch's word counts.

**Real lists.** The Linnaeus plant catalogue (`latin_1753_catalogue.txt`), and from `src/lists_make.py` an
Old English dictionary's headwords with a short gloss, and its bare headwords. Too short for the two big samples.

**No-message makers counted as fair:**

- The published copy-and-change sample, `data/timm_schinner/generated_text.txt` (10,900 words, so Currier A and
  plant pages only).
- A Timm-and-Schinner-like maker, `ts_like`. The authors' program code is not in this project, only their settings
  file and its notes (`conf.properties`, `PROPERTIES.md`). So this is an approximation from those settings, not the
  authors' generator: sources from the same page, the same place on the line above 28% of the time, swaps of similar
  signs, added or dropped front signs, joins of two words, "suggested" common words when word types run short.
- A fixed copy-and-change maker, `copier`. The project's old maker (`self_copy` in `src/controls.py`) lets its word
  stock drift away: 15,871 different words where the manuscript has 6,053, and its commonest word is 0.1 in 100
  words against 2.2. The fixed maker's changes land mostly on real word forms of the manuscript's word list that
  are one sign away, and now and then it draws a fresh word from the word counts. Its settings were matched on a
  seed the proof does not use (`src/pairs_calibrate.py`, `results/pairs/copier_match.json`):

  | Whole book | Different words | One-off words, share of all words | Commonest word, share |
  |---|---|---|---|
  | Manuscript word counts | 6,053 | 0.151 | 0.022 |
  | Fixed copier, proof seeds 1 and 2 | 6,657 and 7,782 | 0.145 and 0.170 | 0.022 and 0.021 |
  | Old project maker | 15,871 | 0.400 | 0.001 |

  Its one-off share of different words is lower than the manuscript's (0.60 against 0.69); Currier B's commonest
  word comes out about twice too common.
- The project's line maker, version 5 (`src/line5_make.py`); the two outside fakes
  (`data/outside/karolrybak_voynichese/corpus/`, Markov and wheel); a text drawn word by word from the word counts;
  and the `src/tie2_gen.py` "picked" texts, which carry the `y` then `q` link and nothing else.

Seeds: six for the copiers, four for the rest. **The run copier**, below, is reported on its own.

**Halves.** Books alternate by file name, makers by seed. Marks were fixed on the first half; error rates are on the
second.

## The proof: real books against no-message texts

Score of the chosen figure ("tokens"), spreads above the shuffle, lowest to highest over both halves.

| Text | Whole book (27,455 words) | Currier A (8,227) | Currier B (18,714) | Plant pages (8,376) |
|---|---|---|---|---|
| Real books, plain | 20.3 to 97.6 | 5.4 to 38.4 | 13.9 to 93.6 | 7.2 to 40.1 |
| Real books, sheet habits planted | 12.4 to 64.4 | 2.6 to 29.6 | 6.5 to 67.8 | 1.6 to 22.6 |
| Thinned, 25% filler | 8.9 to 34.4 | 1.3 to 13.6 | 5.2 to 25.2 | 2.7 to 17.7 |
| Thinned, 50% filler | 1.8 to 13.2 | -1.8 to 7.0 | 1.1 to 9.6 | -2.6 to 4.8 |
| Thinned, 75% filler | -0.6 to 3.1 | -2.1 to 1.2 | -1.4 to 3.2 | -1.9 to 1.5 |
| Fixed copier | -0.9 to 1.1 | -1.2 to 0.8 | -3.2 to 0.2 | -1.8 to 0.9 |
| Timm-and-Schinner-like | -1.3 to 2.4 | -1.4 to 1.4 | 1.1 to 3.3 | -0.3 to 1.9 |
| Published copy sample | too short | 1.9 | too short | 2.0 |
| Line maker | 3.4 to 5.3 | -0.1 to 2.9 | 2.6 to 3.1 | 0.8 to 2.6 |
| Markov fake | -0.3 to 1.4 | -1.4 to -0.4 | 0.0 to 2.1 | -0.8 to 0.2 |
| Wheel fake | -1.6 to 0.7 | -0.5 to 1.2 | -2.3 to 1.3 | -0.7 to 1.5 |
| Word-count text | -0.6 to 1.4 | -1.7 to 1.3 | -0.1 to 1.1 | -1.1 to 2.5 |
| "Picked" texts (sign link only) | 0.2 to 2.1 | -0.8 to 1.8 | 0.0 to 5.0 | -0.9 to 1.4 |
| Old project maker (not fair) | -1.3 to 1.4 | -0.6 to -0.2 | -0.8 to -0.2 | -0.5 to -0.3 |
| Real lists | too short | 0.0 to 23.8 | too short | 0.0 to 18.4 |

All five figures, every text kind and every run-copier setting are in `results/pairs/tables.md`.

- Every real book sits clear of every fair no-message text at whole-book size (lowest book 20.3, highest maker 5.3)
  and in Currier B (13.9 against 5.0).
- In the two small samples the gap is narrower (Currier A: 5.4 against 2.9).
- A letter-for-sign swap scores exactly as the plain book, as it should.
- The bare headword list scores 0. The plant catalogue (18 to 24) and the glossary (9 to 10) score like books,
  because their set phrases repeat ("foliis lanceolatis", "habitat in"). So a list with set phrases is seen; a bare
  list is not.

## The copier that copies runs

This is the opponent that matters. It is the fixed copier, plus one habit: at some rate, instead of one word, it
copies a run of 2 to 4 neighbouring words from earlier in the text, keeping each word (75% by default) or changing
it by one sign. "Near" copies from the last 60 words, "mid" from 300 to 3,000 words back (about 2 to 17 pages),
"far" from anywhere at least 300 words back, "both" half near and half far. Four seeds each.

Share of texts called "lead" against the marks below (both halves):

| Run rate (share of words in copied runs) | From | Whole book | Currier A | Currier B | Plant pages |
|---|---|---|---|---|---|
| 1% (about 3 in 100 words) | far | 0 of 4 | 3 of 4 | 0 of 4 | 4 of 4 |
| 2% (about 5 in 100) | far | 4 of 4 | 4 of 4 | 0 of 4 | 4 of 4 |
| 5% (about 13 in 100) | far | 4 of 4 | 4 of 4 | 4 of 4 | 4 of 4 |
| 5%, half the run words changed | far | 4 of 4 | 4 of 4 | 2 of 4 | 4 of 4 |
| 5%, three quarters changed | far | 0 of 4 | 2 of 4 | 0 of 4 | 3 of 4 |
| 5% | mid | 4 of 4 | 4 of 4 | 0 of 4 | 4 of 4 |
| 10% | mid | 4 of 4 | 4 of 4 | 3 of 4 | 4 of 4 |
| 5% | both | 4 of 4 | 4 of 4 | 2 of 4 | 4 of 4 |
| 5% to 40% | near | 0 of 16 | 0 of 16 | 0 of 16 | 0 of 16 |

- **Copying from nearby never fakes the test**, even at 40%. That is what the test was built for, and it works.
- **Copying runs from far back fakes it quickly**: from about 1 word in 20 at whole-book size, and less in the small
  samples. At 10% or more it reaches the middle of the real-book range.

**Would another known figure give this copier away?** The project has published how often runs of words come back
within the next 1,500 words, less shuffled text ([RECIPES.md](RECIPES.md), section 3): three-word runs 0.001 to
0.003 in the manuscript, two-word runs 0.02 to 0.05. The same count on the made-up texts (pages taken as the units,
where RECIPES.md used paragraphs, so the match is close but not exact):

| Text (whole book) | Two-word runs come back | Three-word runs come back | Called "lead" |
|---|---|---|---|
| Manuscript, published | 0.02 to 0.05 | 0.001 to 0.003 | (not computed) |
| Run copier 5% far, half the run words changed | 0.029 to 0.033 | 0.002 to 0.003 | 4 of 4 |
| Run copier 2% far | 0.037 to 0.043 | 0.003 to 0.004 | 4 of 4 |
| Run copier 5% near | 0.088 to 0.104 | 0.015 to 0.016 | 0 of 4 |
| Fixed copier, no runs | 0.040 to 0.070 | 0.002 to 0.006 | 0 of 6 |
| Real books | 0.019 to 0.226 | 0.002 to 0.133 | 29 of 29 |

**No.** The gentle far copier sits inside both published ranges and is still called "lead". Copying from nearby, by
contrast, would be given away by its repeated runs. Nothing else in the write-ups that we know of measures
far-apart word pairs, so we found no figure that catches this copier.

## Thinning: how much real content the test can see

The smallest share of real content seen 8 times in 10 (called "lead") is **about three quarters** (25% filler):
whole book 12 of 12, Currier B 12 of 12, plant pages 12 of 12, Currier A 11 of 12. With half the words filler, books
were found only 2 to 6 times in 10 (whole book 6 of 12, Currier A 4 of 12, Currier B 4 of 12, plant pages 7 of 12).
With three quarters filler, never.

## Pass marks, fixed on the fix half

| Sample | Highest fair no-message (the "lead" mark) | Lowest fair no-message | Lowest real book | Highest real book |
|---|---|---|---|---|
| Whole book | 5.35 | -1.28 | 21.4 | 76.3 |
| Currier A | 2.85 | -1.69 | 9.6 | 32.3 |
| Currier B | 5.03 | -2.32 | 13.9 | 50.7 |
| Plant pages | 1.96 | -1.84 | 7.2 | 28.9 |

- "Lead": above the mark and no more than 1.5 times the highest real book.
- "Nothing": between the lowest and highest fair no-message text, allowed only if books with half their words
  replaced were called "lead" 8 times in 10 on the fix half. That failed in every sample, so **"nothing" is not
  allowed anywhere**.
- "Cannot tell": anything else.

Error rates on the untouched check half:

| Sample | Real books called "lead" | Real books with sheet habits called "lead" | Fair no-message texts called "lead" | Rule's answer |
|---|---|---|---|---|
| Whole book | 14 of 14 | 1.00 | 0 of 16 | run |
| Currier A | 19 of 19 | 0.95 | 1 of 17 (a line-maker text) | do not run |
| Currier B | 15 of 16 (the Finnish verse scored above the 1.5 times cap) | 1.00 | 0 of 16 | run |
| Plant pages | 19 of 19 | 0.95 | 2 of 17 (a line-maker and a word-count text) | do not run |

Run copiers called "lead" on the check half: most settings from 2% far upward (see the table above).

## Recommendation: DO NOT RUN

The rule written before the proof would allow the whole book and Currier B. We recommend against running even
those, for two reasons:

1. **A copier that copies runs from far back passes for a book** at rates no known figure rules out. If the
   manuscript scored "lead", we could not say whether it holds a message or was made by a scribe who copied short
   runs from earlier pages. The test would have cost two of the project's tests on the book and told us only that
   the text is not made by copying from nearby alone, which the copier results already make plain is a narrow claim.
2. **"Nothing" is not available.** The only other answer the run could give is "cannot tell".

What would change this: a figure that tells far run-copying from language, proved on the same texts. One idea,
untested: in a language, a far-repeated pair turns up among new neighbours each time, and its two words also pair
with many other words; a copied run brings its old neighbours with it. A copier that copies only two-word runs
would beat the first part, so this needs its own proof.

## What would be run on the manuscript (if a later version passes its proof)

`src/pairs_ms.py`, once, written and NOT RUN. It refuses to start unless a published, non-draft `PAIRS-PLAN.md`
exists, it is given `--run-once`, and no earlier result file exists. It reads text only through `loader.load()`
(open pages, paragraph lines), checks the page list and word totals against the proof's layout, and scores only the
samples whose proof said "run" in `results/pairs/decision.json`: at most four (whole book, Currier A, Currier B,
plant pages), so at most four tests on the book. Under the present decision file it would score two (whole book
and Currier B); under this plan's recommendation, none.

## What each verdict would and would not show

- "Lead" would show that the same two words stand side by side again far apart more than any page-bound
  no-message maker can make. It would not show a message: a scribe copying short runs from earlier pages does the
  same. It would not show what any word means, which language, or what kind of cipher.
- "Nothing" is not allowed by this proof. If a later proof allowed it, it still could not see a message behind a
  cipher that respells words (a homophonic cipher, or spelling that changes sheet by sheet beyond what we planted),
  a bare list with no word order, or a text with under about three quarters real content.
- "Cannot tell" says the proof's marks do not reach that far.

## Limits

- The Timm-and-Schinner-like maker is our reading of their settings file, not their program, which is not in the
  project. The published sample (10,900 words) covers only the two small samples.
- The fixed copier matches the manuscript's number of words and one-off share only roughly (within about 10% to 30%
  on different words), and was matched on whole-sample counts, not page by page. The plant pages used the Currier A
  word list.
- Four to six seeds per maker and 29 to 39 books per sample. The marks are the highest of a handful of texts, so a
  fresh no-message text can land just over them (it happened 3 times in 66 on the check half).
- The 1.5 times cap on the "lead" range sent one very high real book (Finnish verse) to "cannot tell". The cap was set
  before the proof; it is too tight.
- Twenty shuffles per text; the spread is a little uncertain.
- The run copier's settings (run length 2 to 4, three quarters kept) are one choice. Shorter runs or more changes
  would need a higher rate to pass.
- The comparison with the published run counts is close, not exact (pages here, paragraphs there).
- Ten pages and different folded sheets were fixed before the proof and not tuned.

## Sources and credit

Real books: the `data/compare/` files, credited in [SOURCES.md](SOURCES.md). Lists: `src/lists_make.py` (J. R. Clark
Hall, A Concise Anglo-Saxon Dictionary, Project Gutenberg 31543) and `latin_1753_catalogue.txt`. Outside fakes:
`data/outside/karolrybak_voynichese/corpus/` (see [OUTSIDE-GENERATOR-REVIEW.md](OUTSIDE-GENERATOR-REVIEW.md)).
Copy-and-change: T. Timm and A. Schinner (2020), "A possible generating algorithm of the Voynich manuscript",
Cryptologia 44(1), their published sample and settings in `data/timm_schinner/`. The idea for the test and the first
script: the second outside review of 28 December 2026, section 1. Published run counts: [RECIPES.md](RECIPES.md).
Sheet table: `data/structure/bifolios.tsv` (from voynich.nu). Transliteration used only for layout and word counts:
Zandbergen and Landini, through `src/loader.py`.

## Files

`src/pairs_core.py` (the figures and the shuffle), `src/pairs_texts.py` (makers), `src/pairs_calibrate.py`
(copier settings), `src/pairs_spanish.py` (the Spanish diagnosis), `src/pairs_proof.py`, `src/pairs_decide.py`,
`src/pairs_ms.py` (NOT RUN). Results: `results/pairs/` (`selection_rule.txt`, `spanish_diagnosis.json`,
`copier_match.json`, `proof_*.jsonl`, `proof2_*.jsonl`, `decision.json`, `tables.md`).

AI wrote this plan and ran the proof, and no person has checked it.
