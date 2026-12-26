# Plan: which kinds of text repeat the word just before as the book does?

Written 26 December 2026, before any comparison text was made or measured. Only the book's own values were
computed, to set the targets and the tolerance. First ("explore") half of the open pages only, Currier B layout. The
second half and the held-back leaves are not used. No decoding, no meanings. The machine-readable copy is
`results\neighrep_plan.json` in this repository; if the two differ, the JSON file is the plan.

## The question

In Currier B a word repeats the word just before it 1.45 times as often as when each page's words are shuffled
(FAVOURITES.md). No real prose on our shelf does that. Which kinds of text can give, at the same time, the ratio
(about 1.45), the raw rate (about 1 repeat per 100 neighbouring pairs) and a similar rate of neighbours one sign
apart?

## The measures (copied from `src\favourites_run.py`)

- Raw rate: of all pairs of neighbouring words inside one line, the share where the second word is exactly the first.
- Shuffle: each page's words put in random order on that page's own places. The book uses 1,000 shuffles; each
  comparison sample uses 200, as FAVOURITES.md did for its comparison texts.
- Ratio: the raw rate divided by its average over the shuffles.
- Near-repeat rate: the share of neighbouring pairs inside a line whose two words are one sign apart (one sign
  changed, added or dropped). Signs are the transliteration's signs (EVA, the standard Voynich alphabet) for the book,
  the copy-and-change sample and the line-makers, and one character per sign for every other text.

## The book's targets (first half only)

| Measure | Book value | Range that counts as "matches" (95% of page resamples) |
|---|---|---|
| Ratio to the page shuffle | 1.45 | 1.14 to 1.74 |
| Raw repeat rate | 0.0096 (81 repeats in 8,404 pairs) | 0.0071 to 0.0122 |
| Near-repeat rate | 0.041 | 0.036 to 0.047 |

These reproduce FAVOURITES.md exactly. The range comes from resampling the book's 36 first-half pages with
replacement, 2,000 times (seed 20261226), and keeping the middle 95%.

## The rule

- A kind matches on a measure when the median of its samples falls inside the book's range.
- "Matches both" means the ratio and the raw rate. "Matches all three" adds the near-repeat rate.
- For each kind and measure a two-sided p-value against the page resamples is also given, with the count of
  "differs from the book" before and after the Holm correction (a standard way of allowing for many tests).
- Verdict words: "lead" if at least one kind matches all three (in at least 2 languages for kinds made from the four
  prose texts) and the planted checks pass; "nothing" if no kind matches both; "cannot tell" for anything else.
- A match only says this one feature does not rule the kind out. It is not evidence the book is that kind.

## The kinds to be tried (77 cells)

Each sample takes a seeded random start in a text (the same start for the same language and sample number in every
kind, so samples pair up), is changed as below, and is poured into the book's first-half page and line sizes
(36 pages, 9,416 words). Prose languages: Latin 1484, Italian 1350s, German 1464, Hebrew 1204.

| No. | Kind | Variants | Cells |
|---|---|---|---|
| 1 | Plain prose | 4 languages | 4 |
| 2 | Simple letter swap (planted check) | Latin | 1 |
| 3 | Verbose cipher: each letter a fixed group of 1 to 3 signs | word breaks every 1, 2 or 3 letters across plaintext word breaks (4 languages each), or at syllables (3 languages; Hebrew has no written vowels) | 15 |
| 4 | Code book | 300 commonest words each get a code word; or 100 commonest words share 10 code words | 8 |
| 5 | Heavy abbreviation | first 2 letters, first 3 letters (4 languages each); Latin with endings cut | 9 |
| 6 | List and recipes on disk | 1753 plant catalogue; recipe roll of about 1390 | 2 |
| 7 | Numbers in a made-up numeral system and tables | additive numerals; base 20 with one sign per digit; base 20 with sign groups; two star tables | 5 |
| 8 | Prose with words doubled at random (planted check) | rate 0.005 and 0.01, 4 languages | 8 |
| 9 | The project's text-makers (saved samples only) | copy-and-change sample; line-maker 2; line-maker 5 | 3 |
| 10 | Letter-chain gibberish | order 2, 3, 4; 4 languages | 12 |
| 11 | Word-shuffled prose (planted check) | 4 languages | 4 |
| 12 | Liturgical or poetic | all chant texts; chant texts with refrains (Kyries, psalms, responsories, varia); Finnish verse | 3 |
| 13 | Syllable chant | stock of 8, 16 or 32 syllables, Zipf law | 3 |

Samples: 10 per cell, except the two saved line-makers (3 saved seeds each; no generator is re-run). Some windows
overlap: the copy-and-change sample, the recipes and the catalogue are only a little bigger than the book's size.
Seed: 20261226.

## Test count

- 64 kinds-by-language cells judged against the book, 3 measures each: 192 tests.
- 13 planted-check cells, judged by the rules below, not against the book.

## Planted checks (the whole run is "method not trusted" if one fails)

- P1, letter swap: raw rate and near-repeat rate identical to plain Latin in every paired sample; ratio median within
  0.1 of plain Latin's.
- P2, doubling: for each language and rate r, the median rise in raw rate over the paired plain sample is between
  half of r and one and a half times r, and the ratio is higher than the paired plain sample's in at least 9 of 10.
- P3, word shuffle: median ratio between 0.8 and 1.2 in every language.

## Code

- `src\neighrep_common.py`: measures (copied), text makers.
- `src\neighrep_book.py`: the book's targets and the page resamples (already run; `results\neighrep_book.json`).
- `src\neighrep_run.py`: the cell list and the runs, in six short groups (`results\neighrep_<a to f>.json`).
- `src\neighrep_report.py`: the table, the checks and the Holm counts (`results\neighrep_summary.json`).

AI wrote and ran this, and no person has checked it.
