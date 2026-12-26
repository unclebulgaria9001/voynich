# Ciphers with a memory, and ciphers that mix letters in pairs

Follow-up, 26 December 2026. Exploratory, on the first ("explore") half of the open leaves only. No decoding was
tried. The held-back leaves were never loaded, and the second ("check") half was not touched.

## The answer

None of the nine ciphers we built looks like the book. Each one, poured into the book's own lines, matches only 1.6 to 2.7
of the ten frozen measures on average (4 at best, for a single key). That is fewer than the best earlier text, which
matches 5. Every one is farther from the book than that text: 2.26 to 3.82 against 1.95.

They all fail in the same few ways, whatever the cipher:

- The letters are far too hard to guess. The book scores about 2.0 to 2.2 on this measure; the ciphers score 3.6 to 4.6.
- They have no near copies. In the book, about 45% of words have a word one sign different in the three lines above.
  In the ciphers it is 1.5% to 17%.
- They almost never repeat a word twice in a row. The book does this about once in 100 to 130 neighbouring pairs.
- Their words keep no order of signs inside them. The book's slot-order score is 0.27; the ciphers score -0.003 to 0.07.

So the gap left open in [README.md](README.md) ("stateful ciphers we never built") is now closed for these ciphers
as built, on the first half. **This is not a check-half result.** By the project's own rule, "ruled out" needs the
second half too, so the verdicts below say "first half only".

## What to take from it

- Autokey, running key, Playfair, Bifid, Trifid and the Alberti disk can come off the "still open" list, with the label
  "first half only".
- The nomenclator (code words for common words) is the one new cipher that gets the tie and the space rule right on
  Currier B. It still misses on letters, near copies, split words and words seen once. It does not fit on its own.
- Homophonic ciphers with free choice among the options had already been built. They are in the comparison pool of
  every earlier test, and [VERBOSE.md](VERBOSE.md) covers the many-spellings kind.
- Two cases remain that these tests cannot tell apart from "no message". The section "What is still not tested" explains
  why.

## The ciphers, and when each existed

The manuscript's vellum was radiocarbon-dated to 1404 to 1438 by the University of Arizona in 2009, as reported in
Wikipedia's article on the manuscript (see the sources).

| Cipher | What it does | First known | Existed by the early 1400s? |
|---|---|---|---|
| Homophonic substitution | common letters get several signs, chosen freely each time | 1401, Mantua | Yes |
| Nomenclator (code book plus letter cipher) | a list of code words for common words; other words letter by letter, often with nulls (signs that mean nothing) | 1379 (a codebook for an antipope's court); the main method from the 1400s on | Yes |
| Alberti cipher disk | a turning disk of mixed letters; a capital letter in the text says when it was turned | about 1467 | No, a generation or two later, but close |
| Autokey (key is the plain text itself) | after a short key word, each plain letter becomes the key for a later letter | 1586, Vigenère | No |
| Running key (key is another book) | the key is a long passage from another text | first described 1892 | No |
| Playfair | letters enciphered in pairs on a 5 by 5 square | 1854, Wheatstone | No |
| Bifid | letters turned into row and column numbers on a 5 by 5 square, then the numbers mixed across a block | about 1901, Delastelle | No |
| Trifid | the same on a 3 by 3 by 3 cube of 27 signs | 1902, Delastelle | No |

Sources for the dates are listed under "Sources and credit" at the end. So only the homophonic cipher and the
nomenclator are plausible for the early 1400s. The others are tested because they keep coming up as the "stateful"
gap, not because they are likely.

## What was built

Code: `src/ciphers2_make.py` (the ciphers) and `src/ciphers2_run.py` (the scoring). The ciphers follow their textbook
descriptions; for autokey and Bifid the script checks that the cipher text can be read back to the plain text.

- Plain texts: Latin (1484), Italian (1350s) and German (1464), from `data/compare` (see [SOURCES.md](SOURCES.md)).
- Ciphers: autokey keyed by the plain text; autokey keyed by the cipher text; autokey whose key starts again on every
  line; running key (the key is another part of the same book); Playfair; Bifid (blocks of 5, 7 or 9 letters);
  Trifid (blocks of 5); the Alberti disk (turned every 15 to 30 letters, with the capital index letter written into the
  text, as Alberti described); a nomenclator (code words of 2 to 3 signs for the 60 commonest words, vowels with two
  signs each chosen freely, a null sign in about 1 letter in 20, and a null word in about 1 place in 30).
- Two ways to handle word spaces:
  - "keep": the plain text's word spaces stay where they were;
  - "recut": the cipher signs are run together and cut again into words, with lengths drawn from the book's own
    word lengths (Currier A and B apart).
  The autokey that restarts on each line was built with spaces kept only.
- Three keys (seeds) for each cipher, word-handling variant and plain text. That makes 153 cipher texts for each
  Currier language, 306 in all.
- Each text was poured into the book's own lines (words per line, page by page) for the first half, Currier A and B
  apart.

## Scoring

The ten frozen measures (`src/measures.py`, unchanged) were taken on each text. "Distance" and "hits" are worked out
exactly as in `src/numbers_run.py`. Each gap to the book is counted in "spreads", meaning how much that measure varies
across the earlier comparison texts. A hit is a gap of half a spread or less. A measure a text cannot give counts as 2
spreads. The book's own numbers, and the pool used for the spreads, were read straight from
`results/numbers_measures_explore.csv`. So the scale is the same one used in [NUMBERS.md](NUMBERS.md) and
[RECIPES.md](RECIPES.md).

Distance is the average of the Currier A and B figures, each the middle value over 3 plain texts and 3 keys. Hits are
the mean over all those texts, with the best single text in brackets.

| Cipher | Spaces | Distance | Hits of 10 (best) | Verdict |
|---|---|---|---|---|
| Best earlier text: published copy-and-change sample | | 1.95 | 5 (5) | |
| Plain Latin, for scale | | 2.21 | 2.5 (3) | |
| Nomenclator | keep | 2.26 | 1.6 (3) | Does not fit on its own |
| Nomenclator | recut | 3.82 | 2.4 (3) | Ruled out, first half only |
| Trifid | keep | 2.54 | 2.3 (4) | Ruled out, first half only |
| Trifid | recut | 2.58 | 2.7 (3) | Ruled out, first half only |
| Playfair | keep | 2.66 | 1.9 (4) | Ruled out, first half only |
| Playfair | recut | 2.57 | 2.1 (3) | Ruled out, first half only |
| Bifid | keep | 2.62 | 2.2 (3) | Ruled out, first half only |
| Bifid | recut | 2.60 | 2.5 (3) | Ruled out, first half only |
| Autokey, plain-text key | keep | 2.68 | 2.1 (3) | Ruled out, first half only |
| Autokey, plain-text key | recut | 2.61 | 2.2 (3) | Ruled out, first half only |
| Autokey, cipher-text key | keep | 2.81 | 1.6 (3) | Ruled out, first half only |
| Autokey, cipher-text key | recut | 2.80 | 2.0 (2) | Ruled out, first half only |
| Autokey, key restarts each line | keep | 2.83 | 1.9 (3) | Ruled out, first half only |
| Running key | keep | 2.77 | 2.3 (3) | Ruled out, first half only |
| Running key | recut | 2.71 | 2.3 (3) | Ruled out, first half only |
| Alberti disk | keep | 2.74 | 1.8 (3) | Ruled out, first half only |
| Alberti disk | recut | 2.62 | 2.5 (3) | Ruled out, first half only |
| Homophonic, free choice (built earlier) | keep | 2.27 to 2.51 | 1.5 to 3 | Already in the pool; see [VERBOSE.md](VERBOSE.md) |

Files: `results/ciphers2_closest_summary_explore.csv`, `results/ciphers2_closest_by_book_explore.csv`, and the
per-text rows in `results/ciphers2_closest_explore.csv`.

### Which measures they hit and miss

These are Currier B figures, the middle value over 3 plain texts and 3 keys. The measures run M1 to M10:

- M1: how hard the letters are to guess
- M3: the tie (how much a word's last sign says about the next word's first sign)
- M5: the space rule (how much the signs on each side say about whether a space falls between them)
- M6: split words (words that also appear elsewhere as two neighbouring words)
- M8: share of different words seen only once
- M9: whether pairs of common words come back
- M10: near copies (words one sign away from one of the ten words before)

| Text | M1 letters | M3 tie | M5 space rule | M6 split words | M8 seen once | M9 pairs come back | M10 near copies |
|---|---|---|---|---|---|---|---|
| The book | 2.00 | 0.26 | 0.78 | 0.126 | 0.68 | 0.082 | 0.063 |
| Nomenclator, keep | 3.62 | 0.27 | 0.67 | 0.000 | 0.87 | 0.24 | 0.002 |
| Playfair, keep | 3.82 | 0.46 | 0.30 | 0.001 | 0.72 | 0.18 | 0.002 |
| Trifid, keep | 4.38 | 0.21 | 0.09 | 0.002 | 0.86 | cannot be measured | 0.003 |
| Bifid, keep | 4.30 | 0.10 | 0.04 | 0.001 | 0.89 | cannot be measured | 0.002 |
| Autokey (plain-text key), keep | 4.42 | 0.03 | 0.05 | 0.004 | 0.90 | cannot be measured | 0.002 |
| Running key, keep | 4.42 | 0.01 | 0.04 | 0.000 | 0.93 | cannot be measured | 0.001 |
| Alberti disk, keep | 4.58 | 0.06 | 0.08 | 0.000 | 0.87 | cannot be measured | 0.006 |
| Any of them, recut | 3.97 to 4.60 | 0.00 to 0.95 | 0.02 to 0.05 | 0.000 to 0.012 | 0.91 to 0.97 | cannot be measured | about 0.00 |

What the table shows:

- The hits the ciphers do get are cheap. No word order (M2) and a tiny link between word endings (M7) are what the book
  has too, but scrambled text has them as well.
- Every cipher misses letters (M1), split words (M6) and near copies (M10). Every cipher except Playfair with spaces
  kept also misses words seen once (M8).
- Most of these ciphers make almost every word different, so "pairs come back" (M9) cannot be measured at all. It is
  counted as a miss of 2 spreads, as in the earlier tests.
- The nomenclator is the only one that gets the tie and the space rule close to the book (Currier B). Its code words
  for common words make the text partly word-like.

## The direct tests

One key per cipher, variant and plain text. All tests use first-half pages only.

### 1. Sign order inside words (slot order)

The test fits one fixed row of signs on half of the different words and scores it on the other half, less the score
of scrambled words (`numbers_tests.slot_test`, one split). It was run on Currier B only, on the Latin cipher texts and four
cipher texts from a first trial run, because the test takes about a minute a text.

| Text | Slot-order score |
|---|---|
| The book | 0.27 (folds 0.23 to 0.27) |
| Published copy-and-change sample | 0.18 |
| Plain Latin, Italian, German | 0.05 to 0.08 |
| Nomenclator, keep (Latin, German) | 0.04 to 0.07 |
| Playfair, keep | 0.05 |
| All other ciphers, both variants | -0.003 to 0.013 |

Letter-mixing ciphers wipe out even the small sign order that plain language has. The book has far more order than
any of them. File: `results/ciphers2_direct_slots*_explore.json`.

### 2. Near copies from the lines just above, and words repeated in a row

Near copies here means the share of words (2 or more signs) that have a word exactly one sign different in the three
lines above on the same page. It is set against the page's own words shuffled into the same places (10 shuffles).

| Text (Currier B layout) | Near-copy share | Same, shuffled | Repeat in a row | Same, shuffled |
|---|---|---|---|---|
| The book | 0.46 | 0.45 | 0.0096 | 0.0066 |
| Published copy-and-change sample | 0.59 | 0.54 | 0.0092 | 0.0096 |
| Plain Latin, Italian, German | 0.09 to 0.17 | 0.08 to 0.16 | 0.0002 to 0.0024 | 0.007 to 0.013 |
| Ciphers, spaces kept | 0.03 to 0.17 | 0.02 to 0.16 | 0.0000 to 0.0021 | 0.0000 to 0.0101 |
| Ciphers, recut | 0.015 to 0.048 | 0.015 to 0.042 | 0.0000 to 0.0004 | 0.0000 to 0.0001 |

Currier A gives the same picture: the book 0.43 and 0.0077; the ciphers 0.02 to 0.16 and at most 0.0016.

The book's words are drawn from a stock so close-knit that almost half have a one-sign look-alike just above. Ciphers
cannot do this, because they spread one word's letters over many different spellings. The book also repeats a word in a
row more often than its own shuffle does (Currier B). Real languages avoid that, and the ciphers almost never do it at
all. File: `results/ciphers2_direct_local_*_explore.json`.

### 3. Does the word-level link cross a line break?

This is the same measure as [LINEBREAK.md](LINEBREAK.md): what the whole previous word adds, beyond its last sign,
about the next word's first sign. It compares the across-break pairs with within-line pairs cut down to the same
number. It uses lighter settings than LINEBREAK.md (400 shuffles for the across value, 100 cut-down draws of 30 shuffles
each), and Currier B only, because LINEBREAK.md found Currier A too small to judge.

| Text (Currier B layout, first half) | Across a break | Inside a line, same size (95% range) | Draws at or below the across value |
|---|---|---|---|
| The book | +0.021 (z 1.2) | +0.034 (-0.009 to +0.065) | 20% |
| Plain Latin | +0.041 | +0.018 | 96% |
| Plain Italian | +0.109 | +0.086 | 88% |
| Ciphers with a clear link inside the line (15 texts, mostly spaces kept, German and Italian) | +0.006 to +0.140 | +0.007 to +0.181 | 2% to 95%; 13 of 15 texts above 5% |
| Ciphers with no link even inside the line (cipher-text autokey, running key, most recut texts) | about 0 | about 0 | nothing to compare |

What it says:

- Every cipher here was applied to running text and then wrapped into lines. Where the cipher keeps a word-level link
  at all, the link crosses the break, as in real prose. The one oddity: two of the three Playfair texts carry it across
  more weakly (62% and 78% of the within-line figure, 2% and 3% of draws). It is still clearly there (z 3.5 and 10).
- **On the first half alone, this test does not separate the book from wrapped text.** With only about 1,000 breaks,
  the book's within-line link is itself not clearly above zero. Its across value sits at the 20th percentile, which is
  not significant. The clear result in LINEBREAK.md used all open pages, about 2,000 breaks.
- So this test adds nothing new for these ciphers. Their other failures are far larger.

File: `results/ciphers2_direct_break_B_*_explore.json`.

## What is still not tested

1. A cipher that restarts on each line. We built only an autokey that restarts its key word on each line. That changes
   just the first few letters of each line, so it behaves like the plain autokey: same misses, and its link still
   crosses the break.
   - A cipher whose plain text is itself cut line by line (one short phrase a line) would stop the link at the break, as
     the book does. The line-break test cannot tell that from "no message", and nor can any test that looks only at
     line edges.
   - But the other tests can tell it from the book, as long as the cipher is one of the letter-mixing kinds built here.
     Restarting on each line does not change how hard the letters are to guess, the lack of near copies, or the lack
     of sign order inside words.
2. A cipher where the writer chooses freely among options. With free choice there is no fixed rule to detect. We can
   only compare the surface of the text.
   - The free-choice ciphers we hold (homophonic in the pool, the many-spellings cipher in [VERBOSE.md](VERBOSE.md)) do
     not reach the book.
   - A free-choice cipher built to copy the book's surface (its sign order, its look-alike words, its tie, a fresh start
     each line) would score like a "no message" text. **These tests cannot separate such a cipher from no message.** No
     test of surface statistics can, short of reading it.
3. Two-step ciphers. One example is a letter-mixing cipher whose output is then written with a varying number of signs
   per letter. A second step like that could bring the letters back near 2 and add sign order. We did not build it.
4. The nomenclator in other forms: a larger code list, code words built to the book's sign order, or Zhang and Sheng's
   two-key version (which they say survives only in Arabic or Hebrew). Ours is one simple design.
5. The second ("check") half. Nothing here has been run on it.

## What this does not show

- It does not show that the text has no message. It shows only that these nine ciphers, built this simple way on
  these three plain texts, do not look like the book.
- It does not rule out other designs of the same ciphers, two-step ciphers, or a cipher built to copy the book's
  surface (see "What is still not tested").
- It is not a check-half result. Nothing here was run on the second half, so every "ruled out" is first half only.

## Caveats

- First half only, so the "ruled out" verdicts are provisional by the project's own rule.
- Distance is a crude summary. In Currier B alone the nomenclator in Italian scores 1.55, about level with the best
  earlier text (1.51), but with only 2 hits. The hits and the measure table carry the real result.
- For most ciphers M9 cannot be measured, and it counts as a miss of 2 spreads. Without that rule their distances would
  be a little lower, but the hits would not change.
- The cipher alphabets are 25 to 30 signs (26 to 39 for the nomenclator), against about 21 in the book. A reader could
  argue that a smaller alphabet would lower the letters score (M1). But the plain texts themselves, with 21 to 22
  letters, already score lower, and the ciphers spread their letters evenly by design.
- The slot-order test was run on the Latin cipher texts only (and four others), one split, Currier B only. The
  line-break test used lighter settings than LINEBREAK.md.
- Tests run: the ten measures on 306 cipher texts; near copies and repeats on 114 texts; the line-break test on 57;
  slot order on 27. Verdicts rest on consistent large gaps, not on any single p-value, so no correction for many tests
  was applied.
- One transliteration (Zandbergen-Landini).

## Files

All paths below are in this repository (adourish/voynich).

- `src/ciphers2_make.py`: the ciphers, with self-checks (`python -I src/ciphers2_make.py`).
- `src/ciphers2_run.py`: measures, distance and direct tests (first half only; it has no path to the second half).
- `results/ciphers2_measures_explore_A.csv` and `results/ciphers2_measures_explore_B.csv`: the ten measures.
- `results/ciphers2_closest_*.csv`: distance and hits.
- `results/ciphers2_direct_*_explore.json`: the direct tests.
- `results/ciphers2_summary_explore.json`: all of it in one file.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke Rare Book and Manuscript Library, MS 408, https://collections.library.yale.edu/catalog/2002046
- Radiocarbon date of the vellum (1404 to 1438, University of Arizona, 2009), as reported in Wikipedia, "Voynich
  manuscript", https://en.wikipedia.org/wiki/Voynich_manuscript
- Homophonic cipher, Mantua 1401, and the nomenclator era: Wikipedia, "Substitution cipher",
  https://en.wikipedia.org/wiki/Substitution_cipher
- Codebook of 1379 for the Antipope Clement VII: Wikipedia, "Codebook", https://en.wikipedia.org/wiki/Codebook
- Alberti's disk, about 1467, and his capital-letter index: Wikipedia, "Alberti cipher",
  https://en.wikipedia.org/wiki/Alberti_cipher
- Autokey, Vigenère 1586: Wikipedia, "Autokey cipher", https://en.wikipedia.org/wiki/Autokey_cipher ; and Wikipedia,
  "Vigenère cipher", https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher , which cites David Kahn, *The Codebreakers*.
- Running key, first described 1892: Wikipedia, "Running key cipher", https://en.wikipedia.org/wiki/Running_key_cipher
- Playfair, 1854: Wikipedia, "Playfair cipher", https://en.wikipedia.org/wiki/Playfair_cipher
- Bifid, about 1901: Wikipedia, "Bifid cipher", https://en.wikipedia.org/wiki/Bifid_cipher
- Trifid, 1902: Wikipedia, "Trifid cipher", https://en.wikipedia.org/wiki/Trifid_cipher
- Two-key nomenclator: Zhang and Sheng (2026), as cited in [VERBOSE.md](VERBOSE.md), https://arxiv.org/abs/2610.34499
- The published copy-and-change sample: Timm and Schinner (2019), https://doi.org/10.1080/01611194.2019.1596999 , made
  with their program, https://github.com/TorstenTimm/SelfCitationTextgenerator (MIT licence); see [SOURCES.md](SOURCES.md).
- The plain texts: see [SOURCES.md](SOURCES.md) (Project Gutenberg editions).

AI wrote and ran this, and no person has checked it.
