# Text-maker version 5: first half only

26 December 2026. Currier B, first ("explore") half of the open pages only. No decoding was tried. The held-back
leaves were never loaded, and the second ("check") half was not touched.

## The answer

**Version 5 does not come closer to the book than versions 2 to 4 (first half only).** With all five additions on, it
is further away than version 2, its base: distance 0.53 against 0.24 (lower is closer), and 8.1 hits out of ten
against 9.4.

What the tests gave, one point at a time (all first half only):

- The never-repeat rule (b) alone helps a little: distance 0.23 against 0.24, and 9.7 hits against 9.4.
- The place-in-line slide of `sh` and `t` ([PLACE.md](PLACE.md)) is reproduced for the first time, at about 80 to 85%
  of the book's size. No earlier maker had it at all. It comes from one addition (d, the place slide) and costs
  nothing on the ten measures.
- Split words and near copies are still missed. Version 5 makes too many split words (0.179 against the book's
  0.126) and too few near copies (0.012 against 0.063).
- How often a word repeats the word just before it is not matched (0.0060 against the book's 0.0096).
- The other additions do not help on the ten measures. The page-family parent (a) loses near copies, the clean marks
  (e) push split words too high, and the page draw (c) changes nothing the measures can see.

How it was scored: with the ten measures from [CIPHERS2.md](CIPHERS2.md) and [NUMBERS.md](NUMBERS.md), not with
LINEMAKER.md's own scoring (its 7 "hard" and 17 total measures). The two scales are not the same.

Two kinds of row were added after seeing the first results: the variant with a counted family share (A), and the
rows that leave one addition out. They are follow-ups, not clean tests.

A maker that matched the book would not show that there is no message. It would show only that these measures can
be met without one ([BENCH-SCORE.md](BENCH-SCORE.md); see "An honest reading" below).

One more thing stands out. On these ten measures versions 2 to 4 already sit very close to the book: about 9.4 hits
out of ten, at distances of 0.24 to 0.29, where the published copy-and-change sample scores 1.51 (first half only).
The ten measures have almost no room left to tell a better maker from a worse one. The extra checks below say more.

## What was built

Program: `src/line5_make.py`. The base is version 2 (`src/line_make2.py`) with its own setting, fitted in
[LINEMAKER.md](LINEMAKER.md). It was picked because it had the lowest distance of versions 1 to 4 on the ten measures
(first half only; table below). With every addition off, version 5 makes exactly the same text as version 2. The 20
seeds give identical numbers, which checks the build.

Each addition can be turned on alone:

- a. Page family. A changed copy is made from a word already on this page, by one legal sign change (swap, add or
  drop one sign, keeping only steps seen in real words). Recent lines get more weight. Version 2 instead took the
  parent from the last three words of the line and dropped in a random sign.
- b. Never repeat. A word built by the sign chain or by a change may not exactly repeat a word already on the page.
  If it does, it is built again. A second version (b3) uses only this line and the three above. Separately, the next
  word repeats the word just before it, with a small chance of its own.
- c. Page draw. Each page draws its own rate for each of the four two-way choices once. The rates come from a spread
  measured on the first half. Earlier makers copied one real page's rates instead.
- d. Place slide. The chance of `sh` (against `ch`) falls across the line, and the chance of `t` (against `k`)
  rises. Both move by share of the line, on the log-odds scale (the logarithm of the odds).
- e. Clean marks. Version 3's word stock (words seen inside lines only) and its cleaner place marks.

No message is put in. Nothing is enciphered.

### How the new settings were counted (first half only, no search)

All in `results/line5_counts_B_explore.json`, made by `python -I src/line5_run.py count`.

| Setting | How it was counted | Value |
|---|---|---|
| a: weight by how many lines up | For each line distance, the share of word pairs that are one sign apart | 1.00 same line, 0.95 one up, 0.88 two up, about 0.83 further up |
| b: chance of repeating the word just before | The book's rate of a word repeating its neighbour, minus the rate when each page's words are shuffled | 0.0096 − 0.0066 = 0.0031 |
| c: page-to-page spread to draw | The spread of page rates, less what word-stem mix and chance give (stem shuffle, 200 times) | -ain/-aiin 0.22; one e/two e 0.09; k/t 0.09; ch/sh 0.09 |
| d: slide from left end to right end, in log-odds | From the share in the left and right thirds of lines of 5 or more words, ends left out | `sh` −1.14; `t` +1.11 |
| A (added later, see below): share of fresh words made as page-family changes | New words on a page with a one-sign look-alike earlier on the page (58%), minus the same with another page's words (45%) | 0.13 |

The weights for a are nearly flat. A word's look-alikes are only a little more common in the lines just above than
further up the page. That fits ROUND11.md's finding that a page's words look like one family, with no clear sign of
copying from what was just written. It also explains part of what went wrong with a (next section).

The slopes for d are a little smaller than PLACE.md's fitted ones (−1.37 and +1.13 on all open pages). That is
because thirds are a rough measure.

## Results: the ten measures (first half only)

Same ten measures (`src/measures.py`, unchanged) and the same distance as [CIPHERS2.md](CIPHERS2.md) and
[NUMBERS.md](NUMBERS.md). Each gap to the book is counted in spreads of the comparison pool in
`results/numbers_measures_explore.csv`. A hit is a gap of half a spread or less. Distance is the root mean square gap
(lower is closer). Currier B only, because the makers are Currier B makers. Each text was poured into the first half's
own page and line layout, with 20 seeds per maker.

### Versions 1 to 5

| Maker (first half only) | Distance, mean (range over 20 seeds) | Hits of 10, mean (range) |
|---|---|---|
| Published copy-and-change sample (one text) | 1.51 | 5 |
| Version 1 | 0.63 (0.19 to 0.84) | 9.0 (8 to 10) |
| Version 2 | 0.24 (0.15 to 0.33) | 9.4 (8 to 10) |
| Version 3 | 0.28 (0.14 to 0.50) | 9.5 (9 to 10) |
| Version 4 | 0.29 (0.17 to 0.50) | 9.4 (8 to 10) |
| Version 5, all of a to e (page-wide never-repeat) | 0.53 (0.29 to 1.04) | 8.1 (7 to 9) |
| Version 5, all of a to e (3-line never-repeat) | 0.55 (0.37 to 0.79) | 8.1 (7 to 9) |
| Version 5, all of a to e, with the counted family share A | 0.31 (0.17 to 0.52) | 9.2 (9 to 10) |

### Each addition, one at a time (first half only)

Added alone to the base (version 2):

| Variant | Distance | Hits of 10 | What moved |
|---|---|---|---|
| Base (= version 2) | 0.24 | 9.4 | |
| + a, page family | 0.29 | 8.8 | near copies (M10) fall from 0.043 to 0.012; the book has 0.063 |
| + a with counted share A | 0.28 | 9.5 | near copies 0.025, still low |
| + b, never repeat (page) | 0.23 | 9.7 | split words (M6) closer to the book |
| + b3, never repeat (3 lines) | 0.23 | 9.6 | about the same as b |
| + c, page draw | 0.29 | 9.4 | no clear change; the distance is noisier |
| + d, place slide | 0.25 | 9.4 | none on the ten; the drift appears (below) |
| + e, clean marks | 0.48 | 9.0 | split words too high (0.178 against 0.126); letters closer (M1 2.06 against 2.00) |

Stacked in order:

| Variant | Distance | Hits of 10 |
|---|---|---|
| a + b | 0.29 | 8.6 |
| a + b + c | 0.29 | 8.7 |
| a + b + c + d | 0.28 | 8.7 |
| a + b + c + d + e (version 5) | 0.53 | 8.1 |
| version 5 without a | 0.41 | 9.0 |
| version 5 without b | 0.54 | 8.4 |
| version 5 with A, without e | 0.33 | 9.2 |

The A variant was added after the first ladder. It came from reading the result, so it is not a clean test. Its share
(0.13) was still counted, not searched.

### What version 5 still misses (first half only, mean of 20 seeds)

| Measure | Book | Version 5 | Gap in spreads | Hit in how many seeds |
|---|---|---|---|---|
| M6 split words | 0.126 | 0.179 | +1.5 | 0 of 20 |
| M10 near copies (one sign away, within the ten words before) | 0.063 | 0.012 | −0.53 | 4 of 20 |
| M8 share of words seen once | 0.682 | 0.616 | −0.29 | 20 of 20 (inside, but lower) |
| M9 pairs come back | 0.082 | 0.025 | −0.24 | 18 of 20 |

- Split words: too many. Version 2's split rate was fitted with version 2's stock. The clean stock in e changes which
  words can be cut, and the old rate then overshoots. Without e (the A variant) the split share drops to 0.106,
  slightly under the book.
- Near copies within ten words: too few whenever a is on. The counted weights barely favour recent lines, so the
  parent is rarely among the last ten words. Version 2 got its near copies from copying the last three words, a rule
  the book's own counts do not support.
- The other six measures are hits in every seed.

## The extra checks (first half only; none was used for fitting)

| Check | Book | Version 2 | Version 5 | Version 5 with A |
|---|---|---|---|---|
| `sh` share, left / middle / right third | 43% / 32% / 26% | 33% / 34% / 33% | 41% / 34% / 27% | 40% / 33% / 27% |
| `sh` drift (r) | −0.154 | −0.002 | −0.126 | −0.114 |
| `t` share, left / middle / right third | 24% / 30% / 40% | 35% / 35% / 35% | 27% / 34% / 41% | 29% / 35% / 41% |
| `t` drift (r) | +0.147 | −0.001 | +0.123 | +0.107 |
| Word repeats the word just before | 0.0096 | 0.0069 | 0.0060 | 0.0054 |
| Same, if each page's words are shuffled | 0.0067 | 0.0028 | 0.0030 | 0.0024 |
| Share of words with a one-sign look-alike in the 3 lines above | 0.464 | 0.332 | 0.389 | 0.377 |
| Same, if each page's words are shuffled | 0.450 | 0.341 | 0.385 | 0.368 |

Page-to-page spread of the four two-way choices (how much page rates vary, and the share of that which stem mix and
chance alone give; lower share means a stronger page setting):

| Choice | Book | Version 2 | Version 5 |
|---|---|---|---|
| -ain / -aiin | 0.24; 16% | 0.19; 17% | 0.21; 14% |
| one e / two e | 0.13; 45% | 0.12; 27% | 0.09; 39% |
| k / t | 0.11; 37% | 0.11; 26% | 0.09; 29% |
| ch / sh | 0.11; 28% | 0.11; 31% | 0.10; 33% |

What the checks show (first half only):

- The place drift: reproduced, at about 80 to 85% of the book's size. No earlier maker had it at all (r near 0).
  It comes from d alone. The shortfall is expected: words copied or reused from elsewhere on the page keep their old
  form wherever they land.
- Page spread: roughly reproduced by every maker from version 1 on. Copying one real page's rates (versions 1 to
  4) already gives about the right spread. Drawing rates from the measured spread (c) gets -ain/-aiin a little closer
  and the other three a little lower. Neither way is clearly better.
- Repeats of the word just before: not reproduced in the right way. Every maker repeats less than the book in
  plain terms (0.005 to 0.008 against 0.0096). Yet compared with its own shuffle, every maker repeats too much (2 to
  3.5 times, against the book's 1.4). The reason is in the shuffled rate. The book's pages lean far harder on a few
  words of their own than the made pages do (0.0067 against 0.002 to 0.003). That is a miss no earlier write-up
  named: a real page has a more lopsided word list than any made page.
- One-sign look-alikes in the three lines above: still too few (0.38 to 0.39 against 0.46). In the book, as in
  every maker, the shuffled figure is almost the same as the real one. So this is about the page's stock of words
  being close-knit, not about copying from the lines just above. Version 3 came closest (0.469) by drawing changed
  copies from real words.

## An honest reading

**A maker that matches does not show that there is no message.** It shows only that these measures can be met
without one. A real text or a cipher with the same surface habits would score the same.

Our own benchmark makes this sharper ([BENCH-SCORE.md](BENCH-SCORE.md)). On 24 texts with known answers, the
workflow called a real Latin text under a code book "real words in random order", which is close to how the Voynich
text looks to our tests. In that file's words, our tests cannot yet tell a code-book message from a meaningless text.
Any match by a text-maker has to be read with that in mind.

A close match would show something narrower: that a scribe following simple rules (page settings, a sign chain, a
tie that restarts each line, a place slide) could make text with these statistics. It would not show that the scribe
did, and it would say nothing about meaning.

What this round adds (first half only):

- The place drift can be made by one simple rule, and that rule does no harm elsewhere.
- Grok 4.7's never-repeat rule is harmless and slightly helpful, but it does not cure the main faults.
- Drawing new words from the page's own family, at a counted rate, does not bring back near copies on its own.
- The ten measures are close to used up. Versions 2 to 4 score 9 or more out of 10 on most seeds, so
  further changes should be judged on checks like the ones above, written down before the run.
- The new lead is the lopsided page word list: real pages repeat their own favourite words more than any maker does.
  Tested in [FAVOURITES.md](FAVOURITES.md) (26 December 2026): the lean is about the same as in prose; the repeat of the word just before is what stands out.

## Caveats

- **First half only.** Nothing here was run on the second half, which has been used three times and was not touched.
  Every result is exploratory.
- Currier B only. The makers learn from, and are poured into, Currier B pages.
- Versions 1 to 4 use their saved settings, fitted on the first half in LINEMAKER.md against six quick measures.
  So their scores here on the first half are scores on the half they were fitted to.
- LINEMAKER.md's own 7 "hard" and 17 total measures were not re-run: its full scoring script is too heavy for this
  machine under the job's rules. The ten measures here are those of NUMBERS.md and CIPHERS2.md. The two scales are
  not the same.
- Split words (M6) are noisy from seed to seed. Even version 2 hits M6 in only 12 of 20 seeds. Small differences in
  distance (under about 0.05) are within seed noise.
- The A variant and the leave-one-out rows were added after seeing the first ladder. They are follow-ups, not clean
  tests.
- Tests run: 21 maker variants × 20 seeds = 420 made texts, each scored on the ten measures and four extra checks. No
  correction for many comparisons. The conclusions rest on large, consistent differences (for example, place drift r
  −0.12 against 0.00), not on single p-values.
- One transliteration (the one under Sources and credit), with uncertain spaces split.

## Files

All in `C:\projects\voynich`.

- `src/line5_make.py`: version 5, with each addition as a flag, and the counting of its settings.
- `src/line5_run.py`: counting, making, scoring and the summary (`count`, `book`, `score <variant> <from> <to>`,
  `table`). It loads the first half only.
- `results/line5_counts_B_explore.json`: the counted settings.
- `results/line5_book_B_explore.json`: the book's numbers for the extra checks.
- `results/line5_scores_<variant>_B_explore.json`: every text's ten measures, gaps and extra checks.
- `results/line5_summary_B_explore.json`: the summary by variant.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke Rare Book and Manuscript Library, MS 408, https://collections.library.yale.edu/catalog/2002046
- The copy-and-change idea behind the changed-copy step: Timm and Schinner (2019), "A possible generating algorithm of
  the Voynich manuscript", Cryptologia, https://doi.org/10.1080/01611194.2019.1596999 ; their published sample text
  and program, https://github.com/TorstenTimm/SelfCitationTextgenerator (MIT licence), see [SOURCES.md](SOURCES.md).
- The place-in-line drift of `sh` and `t`: Feaster (2022), "Rightward and Downward Grapheme Distributions in the
  Voynich Manuscript", https://ceur-ws.org/Vol-3313/paper12.pdf ; checked in [PLACE.md](PLACE.md).
- The never-repeat rule: Grok 4.7, in the round 11 panel ([ROUND11.md](ROUND11.md)).
- The ten measures, including M6 and M9 as defined by Zhang and Sheng (2026), as cited in [VERBOSE.md](VERBOSE.md):
  https://arxiv.org/abs/2610.34499
- Earlier makers and scoring: [LINEMAKER.md](LINEMAKER.md), [CIPHERS2.md](CIPHERS2.md), [NUMBERS.md](NUMBERS.md),
  [PAGETAIL.md](PAGETAIL.md), [WORDCODE.md](WORDCODE.md), [BENCH-SCORE.md](BENCH-SCORE.md).

AI wrote and ran this, and no person has checked it.
