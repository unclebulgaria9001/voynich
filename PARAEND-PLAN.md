# Paragraph-ends plan: does a paragraph avoid ending on a one-word line?

*Written 28 December 2026 (UTC), before the measurement. Status: published. The measurement has not been made;
it is made once, after this page is public. Nothing on this page counts anything about the real last lines of the
manuscript's paragraphs. The manuscript was used only for layout facts that do not touch a paragraph's last line:
how many lines each paragraph has, and the width (in signs) and word count of every line except the last. No word
is given a meaning. The project owner released the held-back leaves on 28 December 2026, so the measurement reads
every page, through the loader's logged option.*

**Read this first.** The number this plan would measure has already been seen once. An outside reviewer counted
it, unplanned, on every leaf of the book, held-back leaves included
([REVIEW2-2026-12-28.md](REVIEW2-2026-12-28.md), section 5). So this can never be a fresh test. It can only be a
careful re-measurement, with the expected rate, the controls and the decision rule fixed before anyone looks
again.

## The claim

The reviewer counted the paragraphs of 3 or more lines in the main typed copy: 667. Only 11 end on a line holding
a single word, where about 77 would be expected if a fixed text simply ran out wherever it ran out. If that holds,
the writer was choosing where paragraphs stop, with the page in view. That is easy for someone shaping text as
they write it, and hard for someone copying out or enciphering a text that was already fixed. Things that could
fake it: the typist deciding where a paragraph ends by its short last line; a scribe squeezing a lone last word
onto the line above; lines made narrow by drawings; and, most important, real scribes of real texts also
avoiding lone last words.

```
  [1] a paragraph that ends on a full-ish line         [2] a paragraph that ends on one word

  |xxxx xxx xxxxx xx xxxx xxx xxxxx xx|                |xxxx xxx xxxxx xx xxxx xxx xxxxx xx|
  |xxx xxxxx xx xxxx xxx xxxxx xxxx xx|                |xxx xxxxx xx xxxx xxx xxxxx xxxx xx|
  |xxxxx xx xxxx xxx xxxxx xx         |  <- last line  |xxxxx                              |  <- last line
   \________________________/                           \___/
   last line about 0.7 of a full line                   one word, about 0.1 of a full line

  If text simply runs out, [2] happens about 1 time in 9 or 10 (see the expected rate below).
```

## What "ends on one word" means here

- A paragraph is cut exactly as the reviewer cut it (`src/paraend_core.py`, `real_layout()`): page by page,
  paragraph lines with words in them (every line type starting with `P`), split after each line carrying the
  transliteration's paragraph-end mark (`<$>`, read by `src/loader.py` as `ends_paragraph`). Only paragraphs of
  3 or more lines count.
- Widths are in signs (`ch`, `sh`, `cth` and the like are one sign), a space counting as one sign, because the
  scribe fills a line by width, not by word count.
- Word breaks are the typist's sure and unsure spaces both (the loader's default).

## The expected rate: what "text simply runs out" gives

Made by `src/paraend_sim.py expected`. Real books and texts with no message were poured into the manuscript's own
paragraphs (open pages: 579 paragraphs of 2 or more lines, 515 of 3 or more). Each line's room was taken from
that paragraph's own non-final lines: what was written there, plus part of one more word (the next word did not
fit). So lines narrowed by drawings stay narrow. The last line was given the room of the line above it. Room was
scaled so that each text's words take the same share of a line as the manuscript's words do (about 9 words a line;
plant pages 8, star pages 11, bathing pages 9, all from non-final lines).

How long is each paragraph? Two ways, both blind to real last lines:

- **Way A (kept line count).** The paragraph keeps its real number of lines. Its last line gets text of a length
  drawn evenly between nothing and that line's room, then rounded to whole words (at least one). This is the
  "runs out anywhere" idea made directly.
- **Way B (smooth length).** Each paragraph's total length is drawn from a smooth curve made from the non-final
  lines only: every real paragraph gives "sum of its non-final line widths, plus half a typical line" (the last
  line is unknown, so it is put at the middle of what it could be), and these points are smoothed by a bell one
  typical line wide. The line count then comes out of the pouring. Where a paragraph stops inside a line thus
  comes from the smoothing, never from a real last line.

Share of 3-or-more-line paragraphs ending on a one-word line, 20 pours of each text:

| Text poured into the manuscript's paragraphs | Way A | Way B |
|---|---|---|
| 46 real books in 14 languages (herbals, recipes, medicine, chronicles, law, verse): lowest | 0.100 | 0.133 |
| the same 46: middle | 0.118 | 0.153 |
| the same 46: highest | 0.125 | 0.165 |
| 5 real books turned into a "verbose cipher" (much longer words) | 0.117 to 0.137 | 0.142 to 0.169 |
| Published copy-and-change sample (Timm and Schinner's method) | 0.105 | 0.135 |
| Outside generator, letter chain | 0.109 | 0.148 |
| Outside generator, "volvelle" | 0.113 | 0.145 |
| The manuscript's own word widths (non-final lines only), shuffled | 0.109 | 0.144 |
| The reviewer's rule of thumb (1 / words per line, per paragraph) | 0.12 | |

So "about 1 in 8" is about right: 1 in 7 to 1 in 10, depending mostly on the way the paragraph length is drawn,
not on the language. On 667 paragraphs that is about 73 (way A, the manuscript's own word widths) to about 96
(way B). The reviewer's 77 sits inside that band. On 667 paragraphs one pour scatters by about 0.011 (way A),
and the lowest of 300 free pours was 0.076 (51 paragraphs).

What moves it:

- **Words per line.** This matters most. With the manuscript's own words, rooms halved (5 words a line) give 0.22;
  doubled (20 words a line) give 0.06; as built (10 words a line in way A's middle) 0.10.
- **How much word lengths vary.** Across the 46 books, the one-word share rises with the spread of word lengths
  (correlation 0.72) but hardly with average word length (0.22), because rooms are scaled to keep words per line
  fixed. The manuscript's words vary little in length, so it sits at the low end.
- **Section.** Way A, the 46 books: plant pages 0.12 to 0.15, star pages 0.07 to 0.10 (long lines), bathing pages
  0.08 to 0.14. With the manuscript's own word widths: plant 0.135, star 0.080, bathing 0.103.

The plan uses **way A with the manuscript's own word widths** as the yardstick, because it is the lowest
(the hardest bar for "too few" to clear) and keeps every real line count.

## The control that decides whether the claim means anything: real scribes

Searched: `data/` and `SOURCES.md`. Nearly every real text on disk is an edition with modern line breaks, so it
says nothing about scribes. The Gerard herbal of 1633 (`data/herbal/`) is a printed book and its file keeps no
line breaks.

**One real manuscript typed with its own line breaks was found: the Copiale cipher** (18th century, a German
text enciphered sign by sign and written out by hand; `data/copiale/`, credited in its README). The solvers'
plaintext keeps the document's own lines (1,819 lines, the same count as the cipher transcription, page markers
in the same places). Measured by `src/paraend_copiale.py`:

- A paragraph end was taken as a line whose last mark is the full stop, with no full stop at the end of the two
  lines before (so 3 or more lines, and stacked headings left out). Length played no part in choosing ends.
- 80 paragraphs found, 8 words a line (middle).
- **Ending on one word: 10 of 80 (0.125). Free pouring of Copiale's own words into the same paragraphs gives
  10.8 (0.135, spread 0.041).** Two words: 16 against 10.0. Over-long last lines: none in excess.

So this scribe, writing out a fixed, enciphered text, did not avoid lone last words. That is what the
"runs out" yardstick predicts for a copyist. But it is one scribe, three centuries later, 80 paragraphs, with
ends found by full stops.

**What is still needed** (nothing was downloaded): medieval manuscripts, ideally herbals, recipes or medicine,
transcribed line by line with the scribe's own line ends and paragraph marks (a "diplomatic" transcription).
Kinds of candidate, which I have not checked:

- editions in the Text Encoding Initiative format that mark each manuscript line end (`<lb/>`), such as those on
  e-codices or in the Medieval Nordic Text Archive (Menota), whose "diplomatic" level keeps the lines;
- the Canterbury Tales Project's line-by-line transcriptions of single manuscripts (verse, so a weak control);
- diplomatic transcriptions of late medieval German or Italian recipe and medical books (I'm not sure which of
  these are online with line ends kept);
- other enciphered manuscripts with published line-by-line transcriptions, like the Copiale.

Until at least one medieval prose manuscript is measured, a "lead" can only say "unlike a fixed text running out
and unlike the one real scribe measured", not "unlike real scribes".

## Fakes with a known answer

Made by `src/paraend_sim.py fakes`. Each fake book has the reviewer's sizes (plant 243, star 239, bathing 83,
other 102 paragraphs of 3 or more lines, layouts drawn from the open pages), poured by way A with the
manuscript's own word widths, then changed:

- (a) **free**: the text runs out wherever it runs out;
- (b) **avoid**: when a paragraph would end on a single word, the writer (with chance 25, 50, 75 or 100%) either
  stops a word early (the paragraph ends on the full line above) or adds a word (two words on the last line); each
  alone and half-and-half;
- (c) **squeeze**: with the same chances, the scribe squeezes the lone word onto the line above, which is then the
  last line and comes out over-long;
- (d) **circular typist**: true paragraph ends after a near-full last line (0.8 or more of the paragraph's middle
  line) are missed with chance 25% or 50%, so two paragraphs are typed as one.

Statistics, each computed exactly the same way on fakes and (later) on the manuscript:

| Name | What it is |
|---|---|
| S1 one-word share | share of paragraphs whose last line holds one word |
| S2 two-word share | share whose last line holds two words |
| S3 full share | share whose last line is at least 0.9 of the paragraph's middle non-final width |
| S4 over-long share | share whose last line is more than 1.1 of the paragraph's middle non-final width |
| S5 penultimate excess | mean log of (second-last width / middle width of the lines before it); reported only |

Averages over 200 fake books, all 667 paragraphs (free-pour expectation in the first row):

| Fake | S1 one word | S2 two words | S3 full | S4 over-long | S5 penultimate |
|---|---|---|---|---|---|
| (a) free (expectation, spread in brackets) | 0.110 (0.011) | 0.118 (0.013) | 0.176 (0.013) | 0.015 (0.004) | -0.043 (0.007) |
| (b) avoid by stopping early, 50% | 0.055 | 0.121 | 0.203 | 0.019 | -0.040 |
| (b) avoid by stopping early, 100% | 0.002 | 0.123 | 0.233 | 0.025 | -0.038 |
| (b) avoid by adding a word, 50% | 0.053 | 0.172 | 0.176 | 0.016 | -0.043 |
| (b) avoid by adding a word, 100% | 0.000 | 0.224 | 0.179 | 0.017 | -0.043 |
| (b) avoid, half and half, 25% | 0.081 | 0.133 | 0.183 | 0.016 | -0.043 |
| (b) avoid, half and half, 50% | 0.053 | 0.146 | 0.191 | 0.018 | -0.042 |
| (c) squeeze, 25% | 0.080 | 0.121 | 0.197 | 0.025 | -0.042 |
| (c) squeeze, 50% | 0.054 | 0.118 | 0.216 | 0.034 | -0.041 |
| (c) squeeze, 100% | 0.000 | 0.123 | 0.256 | 0.056 | -0.037 |
| (d) circular typist, 25% missed | 0.115 | 0.125 | 0.145 | 0.015 | -0.045 |
| (d) circular typist, 50% missed | 0.122 | 0.136 | 0.106 | 0.014 | -0.048 |

What this shows:

- A circular typist (d) cannot fake the claim. Missing breaks after full last lines leaves the short ends, so it
  makes one-word last lines a little more common, not less. Its mark is a shortage of full last lines (S3).
- Squeezing (c) and avoiding (b) both cut S1. They differ in what is left behind: squeezing makes over-long last
  lines (S4 up to four times its free value), avoiding does not; adding a word shows as extra two-word endings
  (S2); stopping early shows as extra full last lines (S3).
- The penultimate line (S5) tells nothing apart. A squeezed lone word goes onto the line above, which then
  becomes the last line, so the over-long line is the last one, not the second-last. S5 is kept only as a report.
- A reviewer's figure of 11 in 667 (0.016) would be far below the lowest free pour seen (0.076).

## Decision marks, and how often they are wrong

Made by `src/paraend_sim.py marks`. Each statistic is compared with its free-pour expectation for the same set
of paragraphs. The rule, in order:

1. S4 above expectation by more than the squeeze mark: **squeeze**;
2. else S1 below a share of its expectation (the avoid mark): **avoid**;
3. else S3 below a share of its expectation (the circular mark): **circular typist**;
4. else **free**.

The marks were fixed on seeds 0 to 99 of every fake (each true kind weighted the same) and the error rates below
are from seeds 100 to 199, never used for fixing.

Marks fixed on the training seeds:

| Set | Squeeze mark (S4 above expectation by more than) | Avoid mark (S1 below this share of expectation) | Circular mark (S3 below this share of expectation) |
|---|---|---|---|
| All 667 | 0.015 | 0.82 | 0.90 |
| Plant 243 | 0.020 | 0.72 | 0.88 |
| Star 239 | 0.0075 | 0.60 | 0.88 |
| Bathing 83 | 0.030 | 0.56 | 0.86 |

Share called right on the test seeds (100 fakes each), the manuscript's own word widths:

| Fake | All 667 | Plant 243 | Star 239 | Bathing 83 |
|---|---|---|---|---|
| (a) free | 0.91 | 0.61 | 0.76 | 0.61 |
| (b) avoid, half and half, 25% | 0.72 | 0.42 | 0.28 | 0.22 |
| (b) avoid, half and half, 50% | 0.99 | 0.96 | 0.76 | 0.59 |
| (b) avoid, half and half, 100% | 0.92 | 0.86 | 0.92 | 0.75 |
| (b) avoid by stopping early, 100% (the rest called squeeze) | 0.78 | 0.71 | 0.89 | 0.60 |
| (b) avoid by adding a word, 100% | 0.98 | 0.96 | 0.96 | 0.71 |
| (c) squeeze, 25% | 0.22 | 0.30 | 0.37 | 0.25 |
| (c) squeeze, 50% | 0.74 | 0.74 | 0.58 | 0.52 |
| (c) squeeze, 100% | 1.00 | 1.00 | 0.93 | 0.85 |
| (d) circular typist, 25% | 0.77 | 0.64 | 0.61 | 0.55 |
| (d) circular typist, 50% | 0.99 | 0.96 | 0.94 | 0.83 |
| Average over the four kinds, each weighted the same | 0.85 | 0.73 | 0.73 | 0.61 |

The same marks on a Latin herbal's words (Pliny) instead of the manuscript's: free 0.85, avoid 50% 0.99, squeeze
50% 0.90, circular 50% 0.99 (all 667).

What this means:

- On all 667 paragraphs, avoiding at 50% or more, squeezing at 75% or more and a circular typist at 50% are each
  told apart about 9 times in 10 or better. Weak habits (25%) are often missed or mixed up.
- The free kind is wrongly called something else about 1 time in 10 on all 667, so the cause-finding rule alone
  is not a test. The verdict also needs S1 to be far below every free pour (below).
- Section by section, only strong habits are told apart; bathing pages (83) are too few for anything but a
  100% habit. Sections are reported, not tested.
- "Stopping early" at 100% is called squeeze about 1 time in 5, because ending on a full line sometimes gives a
  last line a little longer than the middle one.

## Ink widths

The glyph map behind `results/gaps_table.csv` (Ryan Allen, ryanallen.com/voynich, CC BY 4.0; held-back leaves
already cut out; kept in a separate local folder beside the project, as `src/gaps.py` names it) gives every word it holds an ink box
(`ink_x0`, `ink_x1`, in pixels). A line's ink width is the right ink edge of its last word less the left ink edge
of its first word. It can be had only when the map holds both those words. Comparing with the same paragraph's
other lines makes the unit drop out.

Coverage, open pages, paragraphs of 3 or more lines, counted on non-final lines only (`src/paraend_ink.py`;
whether last lines are in the map was deliberately not counted):

| Pages | Paragraphs | Non-final lines with an ink width | Paragraphs with every non-final line covered | With the second-last line and one more covered |
|---|---|---|---|---|
| Plant | 179 | 646 of 967 | 53 | 110 |
| Star | 193 | 617 of 668 | 156 | 170 |
| Bathing | 60 | 288 of 500 | 6 | 24 |
| All open | 515 | 1,835 of 2,536 (72%) | 249 | 356 |

So the ink version is good for star pages, fair for plant pages and poor for bathing pages. It covers open pages
only (the map holds no held-back leaf).

The ink statistic: for each paragraph, last-line ink width over the middle ink width of its non-final lines.
Report the share under 0.2 (the ink form of "one word") and the share at 0.9 or more (S3), against a free pour in
which each poured word is given the ink width per sign of that paragraph's own non-final lines. This needs no
word count, so it cannot be moved by where the typist put spaces.

## What would be measured on the manuscript, once

`src/paraend_ms.py --run-once`, written but not run. It refuses to start unless this plan is published as
`PARAEND-PLAN.md` with the line "Status: published", the flag is given, and no earlier result exists.

1. **Main typed copy** (Zandbergen-Landini, all pages, the reviewer's cut): S1 to S5 for all paragraphs and for
   plant, star and bathing pages; 2,000 free pours of the manuscript's own word widths (non-final lines) into the
   same paragraphs give the expectations and the share of pours as low as the real S1.
2. **Second typed copy** (Takahashi, `data/transliteration/IT2a-n.txt`): the same, reported beside the main
   copy. It is **not an independent check of where paragraphs end.** Its file header says it was extracted from
   the 1999 interlinear file; the transliteration site's own notes (`data/outside/karolrybak_voynichese/ivtff/
   000_README.txt`) say that all five files in this format "now include paragraph start markers", added during
   the conversion by the same site that keeps the main copy. Its line breaks also follow the page, as in the main
   copy ([ALTLINES.md](ALTLINES.md), question 6). It does give a second reading of the words, so a word that one
   typist split in two would show up as a difference. I'm not sure whether its paragraph-end marks came from the
   1999 file or were added in the conversion.
3. **Ink version**, open pages, as above.

## How many tests

One test decides: S1 on all 667 paragraphs of the main typed copy. Everything else (sections, S2 to S5, the second
copy, ink) is reported and explained, and can only turn a "lead" into "cannot tell" as written below.

## Verdicts, fixed now

- **Lead**: S1 is at or below the lowest 1 in 1,000 of the free pours (2 or fewer of 2,000 pours as low), and the
  decision rule calls it **avoid** (not squeeze, not circular typist).
- **Nothing**: more than 1 in 20 free pours give an S1 as low as the real one.
- **Cannot tell**: anything else, including a very low S1 that the rule calls squeeze or circular typist.

## What each verdict would and would not show

- A **lead** would show that the typed copy's paragraph ends do not fall where a fixed text running out would put
  them, nor where the one real scribe measured put them, and that the pattern looks like choosing (stopping early
  or adding a word), not squeezing. It would **not** show that there is no message: real scribes of real texts may
  avoid lone last words too, and only one real scribe (the Copiale) has been measured. It would not show who
  marked the paragraph ends: the marks are the typist's.
- **Nothing** would show that the reviewer's count does not hold up when re-measured under fixed rules (for
  example, because of how paragraphs or words were cut). It would not show that the text was copied from a fixed
  source.
- **Cannot tell** would leave the question open, with the reason stated.

## Limits

- The number has been seen. The reviewer saw 11 of 667 on every leaf. Every choice here was made after that, by
  people who know it. The fixed rules limit, but cannot remove, the chance that the plan was bent towards it.
- The expected rate depends on the model: 0.109 (way A) to 0.144 (way B) with the manuscript's own word widths.
  The plan takes the lower; a careful reader may prefer the other. With 11 of 667 seen, the verdict would not move
  between them, but a smaller gap would.
- The real-scribe control is a single 18th-century cipher scribe with 80 paragraphs.
- The paragraph-end marks are the typist's. If the typist sometimes took a lone last word for a label, a title or
  part of the line above, one-word last lines would vanish from the typed copy without the scribe doing anything.
  Only the photographs can settle that, so a check by eye of a fixed random sample of paragraph ends against the
  photographs is part of the follow-up, whatever the verdict.
- Some lines may carry a line type starting with `P` but sit apart (right-aligned or title-like lines). Whether
  such lines count as a paragraph's last line changes the count. The plan keeps the reviewer's rule (every `P`
  type counts) and names this as a known weak point.
- A cipher with filler signs, or text set out as a list or verse, would also avoid lone words for reasons that
  have nothing to do with shaping text on the page.
- In the fakes, every choice is made by the same simple rule on every page. A real writer could vary.

AI wrote this plan, and no person has checked it.
