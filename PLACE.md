# Place in the line: sh early, t late

Follow-up to section 3 of WIDTH.md, 26 December 2026. No decoding was tried. The held-back leaves were never loaded.

## The answer

**The two drifts are real, and they are not our find.** Patrick Feaster reported both in 2022, measured on
matched pairs of words, in the same direction: words starting `sh` sit further left in the line than the same
words starting `ch`, and words with `t` sit further right than the same words with `k`.

What this follow-up adds is a set of checks Feaster left open. In short:

- Most of the drift is not just "some words like the left". About two thirds of it is still there when the
  0/1 choice is shuffled only among copies of the same word frame (the "stem", explained below).
- It is a drift across the whole line, not a property of the first or second word. It is best described by
  relative place (how far along the line, as a share of the line), not by counting words from either end.
- It holds in both Currier languages, in every section of Currier B and for both main Currier B scribes. In
  Currier A the `sh` drift holds; the `t` drift is weaker and, inside matched stems, I'm not sure it is there.
- It is not a side effect of the word before. The last sign of the previous word does change the choice, but
  that sign hardly changes along the line.
- None of our text makers (versions 1 to 4) and not the published copy-and-change sample shows it. Their code
  sets these choices once per page, with no regard to place, so they cannot.
- The simplest rule that gives it: choose `sh` over `ch`, and `k` over `t`, with odds that slide steadily from
  the left end of the line to the right end.

Currier B, paragraph lines of five or more words, first and last word left out. Programs `src/place_run.py` and
`src/place_check.py`; numbers in `results/place.json` and `results/place_check.json`.

## Words used here

- Switch: a two-way spelling choice. Here: the first bench sign of a word is `ch` or `sh`; the first tall sign
  is `k` or `t`. The definitions are those in `src/pagetail_run.py`.
- Stem: the word with the switched sign blanked out. `chedy` and `shedy` share the stem `_edy`. Comparing inside a
  stem compares like with like.
- Place: word number from the left, counted from 0, divided by (words in the line minus 1). 0 is the first word, 1
  the last.
- r: the correlation between place and the choice (0 none, plus or minus 1 perfect), with each page's own average
  taken out of both.
- Shuffle test: the 0/1 choices are dealt out again at random, keeping some things fixed (say, the page and the
  stem). If the drift is only due to the things kept fixed, the shuffles show it too. "z" is how many shuffle
  spreads the real value sits from the shuffled average.

## 1. Who reported it first

| Source | What it says about sh / ch and k / t by place in the line | How much was read |
|---|---|---|
| [Feaster 2022](https://ceur-ws.org/Vol-3313/paper12.pdf), "Rightward and Downward Grapheme Distributions in the Voynich Manuscript" | "words beginning with [ch] routinely score rightward of homologous words beginning with [Sh]". Mid-line words (first and last left out): `sh` mean place 0.433 (2,167 words), `ch` 0.481 (3,600). "words containing [t] routinely score rightward of homologous words containing [k]": mid-line `k` 0.490 (6,048), `t` 0.541 (3,467). In his graphs the `sh` share falls more steeply left to right than `ch`, and the `t` set "increases gradually in proportion from the left to right of the mid-line by a factor of about 1½". Same measure of place as ours. Zandbergen-Landini text, all paragraph text, Currier A and B together. | Whole paper |
| Feaster 2022, same paper, open questions | Says space did not allow him to check "whether distribution patterns are affected by different line lengths; whether they play out differently in different sections". Argues the copy-and-change idea, as it stands, does not explain such patterns. | Whole paper |
| [Smith 2017](https://agnosticvoynich.wordpress.com/2017/01/17/word-position-in-quire-20/), "Word Position in Quire 20" (with Marco Ponzi) | Second words of lines in the star pages start with `ch` or `sh` more often than expected (8 of the 10 most second-placed words). Nothing on `k` / `t`. Nothing beyond the second word. | Summary of the page by a reading tool |
| [Currier 1976](https://www.voynich.nu/extra/curr_main.html), on voynich.nu | "the line is a functional entity"; "the occurrence of certain symbols is governed by the position of a word in a line". Speaks of line starts and line ends only. Names no change across the middle of the line, and nothing on `ch` / `sh` or `k` / `t` that the reading tool found. (His alphabet differs from ours; I'm not sure which of our signs his "S" is.) | Summary of the page by a reading tool |
| [Stafford 2022](https://ceur-ws.org/Vol-3313/paper13.pdf), "Seven Habits of Highly Eccentric Paragraphs" | Tall signs by scribe at paragraph start, line start and mid-line. Nothing on drift across the line; names it as future work, citing Feaster. | Searched by keyword, not read in full |

Not reached: Vogt 2012 ("The Line as a Functional Unit"), Petersen 2020 ("Medieval Padding", which Feaster
says found `-ain` and `-aiin` later in the line than `-oin`), Zandbergen's analysis pages, Timm 2014 and Timm and
Schinner 2019 beyond what Feaster says of them, and the voynich.ninja forum. A search found no forum thread on
`sh` / `ch` or `k` / `t` by place, but I did not read the forum in full.

Our own stem-by-stem check (section 2) gives a mean shift of 0.07 of a line for `sh` against `ch` and 0.06 for
`t` against `k` in Currier B. Feaster's figures are 0.05 and 0.05. They agree well, by a different route.

## 2. Is it only which words sit where?

Words differ by place in the line. Maybe stems with `sh` are just stems that like the left. Four ways to check.

| Currier B | `sh` | `t` |
|---|---|---|
| Share of second form, left / middle / right third | 40% / 31% / 24% | 25% / 30% / 39% |
| r, as seen | -0.15 | +0.13 |
| r expected if only the stem mattered (choices shuffled among the same stem across Currier B) | -0.05 | +0.05 |
| Share of the drift left over | 68% (z -8.9) | 64% (z 7.8) |
| Same, shuffled among the same stem on the same page | 33% left (z -6.1) | 35% left (z 5.7) |
| Stems with at least 5 of each form where the second form sits further left (sh) / right (t) | 36 of 47 | 46 of 60 |
| Slope of place in a fit with a separate term for every stem and page (log-odds, left end to right end) | -1.44 (without stem terms -1.37) | +1.08 (without +1.13) |

- **The drift survives inside matched stems.** Every way says so, with large margins.
- About a third of the raw drift is stem mix: the stems themselves lean left or right.
- The page-and-stem shuffle is the one asked for, and it leaves the least (a third). It is also the strictest: a
  stem seen only once on a page cannot move, so the shuffles keep about half of all words where they are. That
  makes the "expected" value creep toward the seen one. The other three ways do not have this problem.

## 3. Counted from the left, from the right, or a share of the line?

Share of the second form by word number (2 is the second word; from the right, 2 is the second-to-last word):

| Currier B | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9+ |
|---|---|---|---|---|---|---|---|---|
| `sh`, from the left | 46% | 36% | 31% | 31% | 29% | 28% | 28% | 22% |
| `sh`, from the right | 24% | 24% | 30% | 32% | 31% | 36% | 34% | 40% |
| `t`, from the left | 24% | 26% | 28% | 29% | 31% | 35% | 39% | 39% |
| `t`, from the right | 40% | 37% | 34% | 29% | 31% | 29% | 26% | 25% |

- The rate keeps changing far from both ends. Words at least four from both ends of lines of nine or more words
  still differ: `sh` 30% in the left half against 27% in the right; `t` 28% against 34%.
- The second word of the line has extra `sh` (46%). That is the second-word effect found by Smith and Ponzi. Even
  with the first two and last two words left out, the drift stays: `sh` 34% / 31% / 24%, `t` 26% / 30% / 38%.
- The second word's rate depends on how long the line is. `sh` at word 2 is 38% in lines of 5 to 6 words and 46%
  to 50% in lines of 9 or more. Word 2 of a long line is nearer the left end, as a share of the line. That is what
  a share-of-the-line rule predicts, and what a pure count from the left does not.

Which simple description fits best (logistic fits with a term for each page; "gain" is the improvement in fit,
counting a cost of 1 per extra number; higher is better):

| Description | `sh`, B | `t`, B | `sh`, A | `t`, A |
|---|---|---|---|---|
| Count from the left, straight line | 118 | 95 | 21 | 11 |
| Count from the right, straight line | 97 | 72 | 21 | 9 |
| Share of the line, straight line | 128 | **105** | **31** | **18** |
| Share of the line, six steps | **139** | 93 | 24 | 11 |
| Both counts, each word number its own (10 numbers) | 129 | 100 | 20 | 8 |
| Line length only | -1 | 2 | -2 | -2 |

**Share of the line wins in all four.** The lead over "count from the left" is clear but not huge, so a mix of
the two cannot be ruled out. Line length alone does nothing.

## 4. Where in the book

Inside-page r, then the part left over after shuffling among the same stem on the same page (the strict test):

| Part of the book | Words (`sh`; `t`) | `sh`: left / right third, r | `t`: left / right third, r | Left over inside stems (`sh`; `t`) |
|---|---|---|---|---|
| Currier B, all | 5,700; 6,741 | 40% / 24%, -0.15 | 25% / 39%, +0.13 | z -6.1; z 5.7 |
| B, bathing pages | 1,378; 1,615 | 53% / 35%, -0.16 | 23% / 39%, +0.13 | z -4.0; z 2.3 |
| B, herbal | 751; 865 | 33% / 16%, -0.16 | 25% / 31%, +0.08 | z -1.2; z 0.8 |
| B, stars | 2,809; 3,435 | 34% / 18%, -0.16 | 23% / 39%, +0.15 | z -3.7; z 5.0 |
| B, text only | 645; 700 | 49% / 32%, -0.12 | 36% / 46%, +0.09 | z -2.7; z 2.3 |
| B, scribe 2 | 2,475; 2,842 | 47% / 30%, -0.14 | 28% / 40%, +0.11 | z -4.8; z 2.8 |
| B, scribe 3 | 2,788; 3,512 | 36% / 19%, -0.17 | 23% / 38%, +0.14 | z -4.1; z 5.0 |
| B, scribe 5 (5 pages) | 245; 239 | 43% / 32%, -0.13 | 26% / 27%, +0.02 | too few |
| Currier A, all | 2,585; 1,869 | 34% / 21%, -0.11 | 32% / 43%, +0.10 | see below |
| A, herbal | 1,848; 1,180 | 31% / 21%, -0.09 | 36% / 54%, +0.16 | |
| A, pharmaceutical | 484; 370 | 37% / 20%, -0.14 | 22% / 22%, +0.05 | |

- `sh` falls left to right in every part with enough words, both Currier languages, both main scribes.
- `t` rises in every part of Currier B. In Currier A it rises in the herbal pages and not in the pharmaceutical
  pages (370 words).
- Currier A inside stems: A's pages are short, so few stems repeat on a page and the strict test has little to
  work with. With the stem shuffle across all of Currier A, 61% of the `sh` drift is left (z -4.4) but only 37% of
  the `t` drift (z 2.1), and stem by stem `t` sits further right in only 14 of 26 stems. **So in Currier A the
  `t` drift may be mostly stem mix.** I'm not sure either way.
- Also checked, all holding in Currier B: paragraph-first lines left out (`sh` r -0.14, `t` +0.11), lines of eight
  or more words only (-0.16, +0.13), first and last words put back (-0.17, +0.06).

## 5. Which signs drift

| Switch, Currier B | Words | Left / middle / right third | r | z |
|---|---|---|---|---|
| `ch` / `sh`, first in the word | 5,700 | 40% / 31% / 24% | -0.15 | -11.4 |
| `ch` / `sh`, second or later in the word | 142 | 26% / 14% / 10% | -0.12 | -1.1 |
| `k` / `t`, first in the word | 6,741 | 25% / 30% / 39% | +0.13 | +10.5 |
| `k` / `t`, second or later in the word | 57 | 17% / 22% / 27% | +0.24 | +1.2 |
| `ckh` / `cth` (share of `cth`) | 571 | 30% / 35% / 39% | +0.09 | +2.2 |
| `cph` / `cfh` | 70 | 27% / 33% / 18% | +0.04 | +0.2 |
| `p` / `f` | 591 | 24% / 27% / 23% | +0.01 | +0.3 |
| plain tall sign against looped (`k`, `t` against `p`, `f`) | 7,305 | 6% / 8% / 9% | +0.05 | +4.2 |
| `-ain` / `-aiin` (for comparison) | 2,252 | 62% / 60% / 65% | +0.03 | +1.4 |

- A second bench or tall sign in one word is rare (under 3% of these words). Those few lean the same way, but are
  too few to say.
- The bench-tall signs follow the plain ones: `cth` rises like `t`, in Currier A as well (55% to 71%, r +0.14),
  though the stem checks cannot confirm it at these numbers.
- `p` / `f` and `cph` / `cfh` show nothing. (`p` and `f` mostly live in paragraph-first lines, so there are few.)

## 6. Is it the word before?

The last sign of the previous word does change the choice: `sh` follows `y` 29% of the time and `r` 39%. If the
mix of previous signs changed along the line, that could make a drift. It barely changes: a `y` comes before 36%
of left-third words and 42% of right-third words; the other signs move by a point or two.

| Currier B | `sh` | `t` |
|---|---|---|
| r as seen | -0.15 | +0.13 |
| r expected, shuffled inside page and previous word's last sign | -0.01 | +0.01 |
| r expected, shuffled inside page and next word's first sign | -0.04 | +0.02 |
| Slope of place in a fit with terms for page, stem and previous last sign | -1.45 | +1.07 |

**The drift is not a side effect of the word before or after.** Shuffles that keep the neighbouring signs leave
almost all of it. The fit with terms for stem and previous sign keeps the full slope.

## 7. The made texts

| Text | `sh`: left / right third, r | `t`: left / right third, r |
|---|---|---|
| Blind reading 2, text X (the real one; 15 Currier B pages) | 43% / 26%, -0.15 | 24% / 43%, +0.17 |
| Blind reading 2, text Y (text maker version 2) | 35% / 36%, 0.00 | 37% / 40%, +0.02 |
| Text maker version 1, two fresh samples, all Currier B page shapes | -0.01, -0.02 | 0.00, +0.01 |
| Text maker version 2, two fresh samples | -0.01, 0.00 | -0.01, -0.01 |
| Text maker version 3, two fresh samples | -0.01, -0.01 | -0.01, -0.02 |
| Text maker version 4, two fresh samples | -0.02, -0.02 | +0.02, -0.01 |
| Timm and Schinner's published copy-and-change sample (1,200 lines) | 21% / 20%, -0.01 | 37% / 35%, -0.02 |

- **No made text has the drift.** The largest maker value is about a sixth of the book's.
- Why, from the code (`src/line_make.py` to `src/line_make4.py`): every maker takes the four spelling leanings
  of one real page and applies them with the same chance to every new word, wherever it falls in the line. The
  only place-based rules are a sign added to the first word of a line or paragraph and an `-m` ending on the last
  word. Copies from the line above or the same line carry a word's form along, but not toward either end. The tie
  to the previous word (choosing among a few candidates by how well they follow the word before) could only make
  a drift if the previous word's last sign drifted, and section 6 shows it hardly does. So none of them could make
  it, and none does.
- The fresh samples were made with each maker's saved best settings, learned on all open Currier B pages (not the
  first half only, as in the fits). They were used only for this measure.

## 8. What a text maker would need

The simplest rule that gives the drift:

1. Each page keeps its own leaning for `sh` and for `t`, as now.
2. When a word with a bench sign or tall sign is written, move the odds by place in the line: in Currier B,
   a change of about 1.4 on the log-odds scale (the logarithm of the odds) from the left end of the line to the right
   end for `sh`, falling, and about 1.1 for `t`, rising, each centred on the page's own rate. In plain shares: at a
   page rate of 32%, `sh` runs from about 49% at the left end to about 19% at the right end; at 31%, `t` runs from
   about 21% to about 44%.
3. Use the share of the line (place from 0 to 1), not a count of words. This needs the writer to know how far
   across the line a word falls, which a writer filling a ruled space always does.
4. Apply it to the stem's own rate, so that stems that already lean one way keep doing so (that part is the
   third of the drift that is stem mix).
5. Optionally, extra `sh` on the second word of the line.

A single "place" number per word, shared by both switches, would do. The two drifts point opposite ways, so it is
not one sign being favoured everywhere; it is two choices both tied to place.

What it does not say: whether the place rule came from meaning (as in verse, where Feaster found a similar drift
for Latin endings in the Aeneid), from a way of enciphering (choosing among options by place on the page, as
Feaster suggests), or from a writer's habit. All three can make it.

## Caveats

- **The drift itself is Feaster's find, not ours.** What is new here is the checks in sections 2 to 7.
- About 220 comparisons were run across both programs (`place_run.py` counts 186; `place_check.py` adds about
  36). No correction for running many. The main results sit 5 to 11 shuffle spreads out, far beyond what that
  number of tests would give by chance. The section and scribe rows with z under 3 should be read as "same
  direction", not as proof.
- The pages were all used before (WIDTH.md looked at the same lines). Nothing here is a fresh confirmation.
- The stem is defined by blanking one sign. Two words with the same stem may not be "the same word" in any deeper
  sense, and different words may share a stem.
- Place is counted in words, not measured on the page. Measured distance across the page (glyph map) was not
  tried; it might describe the drift better still.
- One transliteration (Zandbergen-Landini). Uncertain spaces are split, as in the rest of the project.
- The prior-work search reached Feaster's paper in full and four other sources in part. Some named sources were not
  read (listed in section 1). Someone may have reported these drifts elsewhere.

## Files

| File | What it is |
|---|---|
| `src/place_run.py` | Parts a to f: shuffle tests, word-number tables and fits, sections and scribes, other switches, previous word, made texts |
| `src/place_check.py` | The second look at parts a and e: stem shuffles across the language, fits with stem terms, stem by stem, first two and last two words left out |
| `results/place.json`, `results/place.out` | Numbers from `place_run.py` |
| `results/place_check.json`, `results/place_check.out` | Numbers from `place_check.py` |

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 .
- P. Feaster, "Rightward and Downward Grapheme Distributions in the Voynich Manuscript", International Conference
  on the Voynich Manuscript 2022, CEUR-WS Vol-3313, https://ceur-ws.org/Vol-3313/paper12.pdf .
- E. M. Smith, "Word Position in Quire 20", 2017, https://agnosticvoynich.wordpress.com/2017/01/17/word-position-in-quire-20/ .
- P. Currier, papers of 1976, on voynich.nu, https://www.voynich.nu/extra/curr_main.html .
- Stafford, "Seven Habits of Highly Eccentric Paragraphs", CEUR-WS Vol-3313,
  https://ceur-ws.org/Vol-3313/paper13.pdf .
- T. Timm and A. Schinner's published generated text, kept in `data/timm_schinner/` (see SOURCES.md).
- The finding being checked: GPT-5's test in ROUND11.md, run in WIDTH.md.

AI wrote and ran this, and no person has checked it.
