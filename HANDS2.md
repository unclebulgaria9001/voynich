# Who sets a page's spelling habits: the scribe, or the place in the book?

26 December 2026. Exploratory: every new result here comes from the first half of the open leaves only (the
"explore" leaves in `data/tie_split.json`). No decoding was tried and no word was given a meaning. The held-back
leaves were never loaded. Nothing here has been checked on fresh pages.

## The answer

The data cannot separate the scribe from the place in the book. In Currier B, each scribe writes in their own
gatherings of pages (quires). No quire in this half has two Currier B scribes with enough text to compare. So "which
scribe" and "which quire" carry the same information, and no method can split them on these pages.

Do the habits change between sections inside one scribe's work? **Cannot tell with sheets kept together** (corrected
27 December 2026). The one exception is scribe 1's `k` / `t` in Currier A, which stands
([RESHEET-RESULT.md](RESHEET-RESULT.md)).
Scribe 2 (as the published hand study numbers them) uses `-aiin` about 30 to 40 points less often in the
balneological pages than in their other pages, but those are only a few sheets, and pages on one sheet are alike.
This page first said that the habits do change, and so that the scribe alone does not set them.

Whether the scribe adds anything on top of place in the book cannot be tested here. There is no clean two-scribe
contrast: wherever two scribes share a section they sit in different quires, and wherever they share a quire they
also differ in Currier language.

"No clear scribe effect" here is **weak evidence, not a "no"**. In a planted test (step 5), where the answer was known,
the method found a planted scribe effect only 10 to 25% of the time in Currier B. The sizes of the planted effects
were our own choice.

How many tests: 682 in all, 217 with a raw chance of 0.05 or less, and 22 after the Holm correction (a step-by-step
way of raising the bar when many tests are run). Of the 22, 14 are the old Currier A against B split, 6 are section
changes inside one scribe, and 2 rest on one small panel of 39 words. The Currier-B-only run (90 of the 682 tests) was
added after seeing the planned results.

All of this is exploratory and first half only.

## What was asked, and what was fixed first

[HANDS.md](HANDS.md) found that of four two-way spelling choices (switches), two hardly follow the scribe and two
partly do, with no correction for running many tests. [SHEETS.md](SHEETS.md) found that section and place in the book
cannot be told apart in Currier B. This page asks the question again with every factor in one model.

The four switches are the ones in `src/pagetail_run.py`: `-ain` or `-aiin`; one `e` or two before `-dy` / `-y`; first
tall sign `k` or `t`; first bench sign `ch` or `sh`. A "stem" is the word with the switched sign blanked out. Each
word's choice is compared with its own stem's average, so a page that happens to use stems that like `sh` does not
look like a page that prefers `sh`.

Every choice was written down before the run, in `results/hands2_plan.json`. One extra run was added after seeing the
results, and is marked as such below (Currier B only, `src/hands2_b_run.py`).

The factors:

- Scribe (hand): the five hands of the published hand study, as carried in the transliteration.
- Currier language: the two writing styles, A and B.
- Section: herbal, balneological, stars and so on, as tagged in the transliteration ("text only" kept as its own group).
- Quire: the gathering of folded sheets the page sits in.
- Sheet: the folded sheet (bifolio), two leaves joined at the fold.
- Position: page order in the bound book, as a smooth curve.

Programs: `src/hands2_run.py` (the plan) and `src/hands2_b_run.py` (the extra run). Numbers: `results/hands2.json`
and `results/hands2_b.json`.

## Step 1. The four HANDS.md figures, made again with fresh code

This step uses all open Currier B pages, as HANDS.md did, because it only re-checks published figures.

| Switch | Share of page-to-page variation between scribes | If scribes were dealt at random | Chance of that (raw) | After correcting for 4 tests |
|---|---|---|---|---|
| `-ain` / `-aiin` | 2.3% | 4.7% | 0.65 | 1.0 |
| one `e` / two `e` | 41.2% | 5.1% | 0.0005 | 0.002 |
| `k` / `t` | 2.8% | 4.9% | 0.66 | 1.0 |
| `ch` / `sh` | 18.6% | 5.9% | 0.014 | 0.042 |

All four match HANDS.md. The correction here is the Holm method (a step-by-step way of raising the bar when many
tests are run).

## Step 2. One model for all factors (first half only)

### a. How the pages cross-classify

Pages with at least 50 words and 5 lines of running text: 77 of the 89 explore pages. Each cell gives pages and words.

| Scribe | Language | Sections | Quires |
|---|---|---|---|
| 1 | A (40 pages) | herbal 33 (2,783 words), pharmaceutical 6 (1,072), text only 1 (215) | A, B, C, D, E, G, O, Q, S |
| 2 | B (15) | balneological 6 (2,065), text only 3 (1,227), herbal 4 (491), cosmological 2 (389) | E, M, N |
| 3 | B (14), A (2) | stars 10 (4,717), herbal 6 (535) | T (8), Q (6), H (2) |
| 4 | none (1) | cosmological 1 (55) | I |
| 5 | B (5) | herbal 4 (363), text only 1 (294) | H (3), F (2) |

Where the factors can and cannot be told apart:

- Scribe and language: scribe 1 is always Currier A, and scribes 2 and 5 are always Currier B. Only scribe 3 has both
  (2 Currier A pages, f58r and f58v).
- Scribe and quire: three quires hold two scribes (E, Q and H), but in each the two scribes also differ in language.
  Quire N adds scribe 4 on one small panel (39 words). Inside Currier B, every quire has a single scribe.
- Counted as free columns in the model: once quire is known, scribe adds nothing new inside Currier B (0 columns).
  Across both languages it adds 2 columns after quire and language, and these only ask "is the A-against-B gap the
  same in quires E, Q and H?"
- Scribe and section: the herbal section has four scribes (1, 2, 3, 5), but each sits in a different quire.
  Section adds 4 columns inside Currier B after scribe, so "section within one scribe" can be tested.

### b. How much each factor explains

Share of the page-to-page variation (R squared) explained by each factor alone. In brackets: the same with that
factor's labels shuffled among the pages (the share you get by chance from having that many groups). All explore
pages, both languages.

| Switch (pages) | Scribe | Language | Section | Quire | Sheet | Position |
|---|---|---|---|---|---|---|
| `-ain` / `-aiin` (49) | 12% (6%) | 11% (2%) | 35% (10%) | 43% (23%) | 72% (47%) | 4% (6%) |
| one `e` / two `e` (31) | 22% (10%) | 3% (4%) | 41% (16%) | 53% (31%) | 67% (47%) | 37% (10%) |
| `k` / `t` (75) | 5% (5%) | 1% (3%) | 20% (8%) | 33% (19%) | 62% (39%) | 2% (4%) |
| `ch` / `sh` (77) | 13% (5%) | 7% (3%) | 25% (8%) | 25% (18%) | 40% (40%) | 10% (4%) |

Sheet explains a lot alone only because it has many groups: its shuffled share is almost as high. The gap between
the real and the shuffled share is largest for section in all four switches.

Each factor's unique share: what is lost when it is dropped from a model that has all the others (scribe, language,
section, quire, position).

| Switch | All five together | Scribe | Language | Section | Quire | Position |
|---|---|---|---|---|---|---|
| `-ain` / `-aiin` | 61% | 0% | 0% | 8% | 6% | 9% |
| one `e` / two `e` | 66% | 0% | 0% | 10% | 12% | 11% |
| `k` / `t` | 54% | 5% | 0% | 4% | 20% | 1% |
| `ch` / `sh` | 32% | 0% | 0% | 5% | 6% | 3% |

Scribe and language have almost no unique share. That is not a finding about scribes. It is because, once quire and
language are in the model, scribe has almost no room left to explain anything (see the free columns above). Adding
sheet to the model makes everything else drop to near zero, because sheet then nearly gives each page its own group.

Extra run (added after the plan), Currier B pages only:

| Switch (pages) | Scribe | Section | Quire | Position |
|---|---|---|---|---|
| `-ain` / `-aiin` (28) | 6% (7%) | 45% (14%) | 42% (19%) | 12% (11%) |
| one `e` / two `e` (26) | 26% (8%) | 38% (16%) | 47% (24%) | 41% (12%) |
| `k` / `t` (35) | 11% (9%) | 45% (12%) | 64% (17%) | 39% (9%) |
| `ch` / `sh` (32) | 18% (7%) | 38% (13%) | 34% (20%) | 34% (10%) |

### c. Shuffles that keep the structure

"Scribe beyond section": scribe labels are shuffled only among pages of the same section, so the test can only see a
scribe effect inside a section. "Scribe beyond quire" does the same inside quires. "Section beyond scribe" shuffles
section labels only among pages by the same scribe. Each cell: the extra share explained, and in brackets the raw
chance of that (2,000 shuffles).

| Switch | Scribe beyond section | Scribe beyond quire | Section beyond scribe |
|---|---|---|---|
| All explore pages | | | |
| `-ain` / `-aiin` | 3% (0.52) | 1% (0.70) | 26% (0.052) |
| one `e` / two `e` | 2% (0.81) | 0% (1.0) | 22% (0.31) |
| `k` / `t` | 10% (0.10) | 17% (0.036) | 25% (0.001) |
| `ch` / `sh` | 1% (0.97) | 1% (0.92) | 13% (0.04) |
| Currier B only (extra run) | | | |
| `-ain` / `-aiin` | 1% (0.52) | cannot move | 40% (0.041) |
| one `e` / two `e` | 2% (0.83) | cannot move | 14% (0.37) |
| `k` / `t` | 11% (0.17) | 1% (0.84) | 46% (0.006) |
| `ch` / `sh` | 1% (0.83) | cannot move | 21% (0.083) |

"Cannot move" means no Currier B quire has two scribes among the pages with enough cases, so the shuffle changes
nothing. For `k` / `t` one quire (N) has a second scribe on one small panel; that shuffle has only 6 possible outcomes.

Reading (corrected 27 December 2026): this first said that section matters inside one scribe's work for `k` / `t` and
probably `-ain` / `-aiin`. With whole sheets kept together we cannot tell, except for scribe 1's `k` / `t`. Scribe never shows up
beyond section. But inside Currier B "beyond section" really means "different quire too", and the planted test below
shows this shuffle has little power. None of these survive the correction for all tests run.

## Step 3. The natural experiments

These are the only places where the question can really be answered: two scribes in the same section, quire or sheet,
or one scribe in two sections or languages. Every one in the explore half is listed. Each number is side 1 minus
side 2, in points of the second form (stem-controlled), with a 95% range. The range allows for pages differing from
each other, not just for the number of words. "Also differ" lists the other factors that are not the same on both
sides.

| # | Where | Sides (pages) | Words | Also differ | `-aiin` | two `e` | `t` | `sh` |
|---|---|---|---|---|---|---|---|---|
| 1 | cosmological section | scribe 2 (3) v 4 (2) | 438 v 94 | language, quire | -18 (-42 to +6) | -3 (-34 to +27) | +9 (-11 to +30) | -2 (-22 to +18) |
| 2 | herbal section | scribe 1 (35) v 2 (4) | 2,879 v 491 | language, quire | +3 (-13 to +19) | +1 (-14 to +16) | +20 (+10 to +30) | +0 (-10 to +11) |
| 3 | herbal section | scribe 1 (35) v 3 (6) | 2,879 v 535 | language, quire | +8 (-6 to +22) | -6 (-20 to +6) | +6 (-2 to +15) | -3 (-12 to +6) |
| 4 | herbal section | scribe 1 (35) v 5 (4) | 2,879 v 363 | language, quire | -4 (-25 to +18) | +9 (-4 to +23) | +12 (+1 to +22) | +2 (-9 to +12) |
| 5 | herbal section | scribe 2 (4) v 3 (6) | 491 v 535 | quire | +5 (-15 to +25) | -8 (-24 to +9) | -14 (-26 to -1) | -4 (-17 to +9) |
| 6 | herbal section | scribe 2 (4) v 5 (4) | 491 v 363 | quire | -7 (-33 to +18) | +8 (-9 to +25) | -8 (-22 to +5) | +1 (-13 to +15) |
| 7 | herbal section | scribe 3 (6) v 5 (4) | 535 v 363 | quire | -12 (-37 to +12) | +16 (+0 to +31) | +5 (-8 to +18) | +5 (-8 to +18) |
| 8 | text-only pages | scribe 1 (1) v 2 (3) | 215 v 1,227 | language, quire | -33 (-67 to +0) | -8 (-30 to +14) | -22 (-43 to -1) | +4 (-16 to +24) |
| 9 | text-only pages | scribe 1 (1) v 5 (1) | 215 v 294 | language, quire | -38 (-78 to +2) | -4 (-31 to +22) | +1 (-23 to +26) | -4 (-28 to +21) |
| 10 | text-only pages | scribe 2 (3) v 5 (1) | 1,227 v 294 | quire | -5 (-35 to +25) | +4 (-18 to +24) | +23 (+5 to +41) | -8 (-28 to +11) |
| 11 | quire E | scribe 1 (4) v 2 (4) | 352 v 491 | language | +6 (-14 to +27) | +24 (-3 to +50) | +30 (+15 to +44) | -5 (-19 to +9) |
| 12 | quire H | scribe 3 (2) v 5 (3) | 753 v 495 | language, section | -10 (-36 to +16) | -7 (-28 to +15) | +4 (-11 to +19) | -10 (-26 to +6) |
| 13 | quire N | scribe 2 (6) v 4 (1) | 1,665 v 39 | section | -9 (-36 to +17) | +9 (-33 to +51) | +5 (-22 to +32) | +6 (-20 to +33) |
| 14 | quire Q | scribe 1 (4) v 3 (6) | 381 v 535 | language | +3 (-21 to +28) | -6 (-26 to +15) | +9 (-6 to +24) | +0 (-13 to +13) |
| 15 | sheet N1 (the big fold-out) | scribe 2 (6) v 4 (1) | 1,665 v 39 | section | same pages as 13 | | | |
| 16 | scribe 1 | herbal (35) v pharmaceutical (6) | 2,879 v 1,072 | quire | +0 (-13 to +12) | -11 (-24 to +2) | +19 (+11 to +28) | +7 (-2 to +15) |
| 17 | scribe 1 | herbal (35) v text only (1) | 2,879 v 215 | quire | +27 (-4 to +58) | +9 (-12 to +29) | +16 (-3 to +35) | -12 (-30 to +6) |
| 18 | scribe 1 | pharmaceutical (6) v text only (1) | 1,072 v 215 | quire | +27 (-5 to +59) | +19 (-2 to +41) | -3 (-23 to +17) | -18 (-38 to +1) |
| 19 | scribe 2 | balneological (6) v cosmological (3) | 2,065 v 438 | quire | -29 (-49 to -9) | -2 (-16 to +11) | -20 (-32 to -8) | +7 (-6 to +20) |
| 20 | scribe 2 | balneological (6) v herbal (4) | 2,065 v 491 | quire | -31 (-50 to -12) | +4 (-10 to +19) | +14 (+3 to +26) | +12 (+0 to +24) |
| 21 | scribe 2 | balneological (6) v text only (3) | 2,065 v 1,227 | quire | -41 (-60 to -22) | +4 (-8 to +17) | -11 (-22 to +0) | +4 (-8 to +15) |
| 22 | scribe 2 | cosmological (3) v herbal (4) | 438 v 491 | quire | -2 (-25 to +20) | +7 (-10 to +24) | +34 (+20 to +49) | +5 (-10 to +19) |
| 23 | scribe 2 | cosmological (3) v text only (3) | 438 v 1,227 | none | -12 (-34 to +10) | +7 (-9 to +22) | +9 (-5 to +23) | -3 (-17 to +11) |
| 24 | scribe 2 | herbal (4) v text only (3) | 491 v 1,227 | quire | -10 (-31 to +11) | +0 (-16 to +16) | -26 (-39 to -13) | -8 (-21 to +6) |
| 25 | scribe 3 | herbal (6) v stars (10) | 535 v 4,717 | language, quire | +7 (-8 to +22) | -2 (-14 to +10) | +0 (-8 to +10) | +5 (-4 to +15) |
| 26 | scribe 4 | astronomical (3) v cosmological (2) | 112 v 94 | language, quire | -42 (-123 to +40) | +4 (-33 to +41) | -16 (-40 to +8) | +0 (-23 to +24) |
| 27 | scribe 5 | herbal (4) v text only (1) | 363 v 294 | quire | -7 (-40 to +26) | -5 (-26 to +17) | +6 (-13 to +25) | -17 (-36 to +3) |
| 28 | scribe 3 | Currier A (2) v Currier B (14) | 753 v 4,499 | section, quire | +16 (-5 to +37) | -17 (-36 to +1) | -4 (-16 to +8) | +1 (-12 to +14) |
| 29 | scribe 4 | Currier B (1) v no language tag (4) | 39 v 167 | section, quire | +17 (-26 to +59) | -24 (-70 to +22) | +8 (-22 to +37) | -7 (-36 to +22) |

What the table shows:

- There is no clean two-scribe contrast. Wherever two scribes share a section, they sit in different quires; wherever
  they share a quire, they also differ in Currier language, or the second scribe has one small panel (rows 13 and 15).
- Where three Currier B scribes meet in the herbal pages (rows 5 to 7), 10 of 12 differences have ranges that cross
  zero. Two just clear it (`t` for scribes 2 against 3, two `e` for scribes 3 against 5).
- One scribe across sections (cannot tell with sheets kept together, see the top): scribe 2 changes a lot (rows 19 to
  22 and 24, `-aiin` and `t`). Scribe 3 does not
  change at all between herbal and stars pages (row 25), though these are 10 quires apart. So one scribe can be
  steady across the book and another not.
- The only contrast where nothing but the section differs is row 23 (scribe 2, cosmological against text-only panels
  of the same fold-out sheet). It shows no clear difference.
- Rows with a single page on one side (8, 9, 10, 17, 18, 27, 29, and 13/15 on one side) rest on very few words; their
  ranges lean on the model's guess of how much pages differ.

A second check shuffles whole pages between the two sides where each side has 2 or more pages. It is weaker,
because with so few pages it has few possible outcomes; its chances are in `results/hands2.json`.

## Step 4. More habits than four

Six more page habits, fixed in advance: share of words starting `qo-`; share ending `-dy`; mean word length in signs;
share of lines (not the first line of a paragraph) that start with a tall sign; share of lines whose last word ends
in `-m`; share of words that repeat the word before them on the line. These are plain page rates, with no stem
control.

Structured shuffles, Currier B only (extra run). Extra share explained and raw chance.

| Habit | Scribe beyond section | Section beyond scribe |
|---|---|---|
| `qo-` start | 7% (0.058) | 73% (0.0005) |
| `-dy` end | 32% (0.0025) | 11% (0.34) |
| mean word length | 33% (0.0025) | 27% (0.047) |
| line starts with a tall sign | 19% (0.017) | 64% (0.0005) |
| line ends in `-m` | 1% (0.89) | 18% (0.21) |
| repeat of previous word | 2% (0.76) | 18% (0.15) |

Two habits (`-dy` end and word length) do differ between Currier B scribes inside the herbal pages. But there, each
scribe is in their own quire, so this reads "scribe or quire". Across both languages the same habits split scribe 1
from the rest, which is the old Currier A against B difference. The full tables for all ten habits, both page sets,
are in the result files.

### Predicting a page's scribe, section and quire from its habits

All ten habits together, leave one page out, nearest group average. Accuracy, then what shuffled labels give.

| Page set | Predict | Accuracy | Always guess the biggest group | Labels shuffled freely | Shuffled inside section | Shuffled inside quire | Shuffled inside scribe |
|---|---|---|---|---|---|---|---|
| All (76 to 77 pages) | scribe | 70% | 53% | 26% (0.001) | 46% (0.001) | 65% (0.074) | |
| All | section | 52% | 61% | 18% (0.001) | | | 31% (0.001) |
| All (70 pages) | quire | 39% | 14% | 9% (0.001) | | | |
| Currier B (34 pages) | scribe | 62% | 44% | 35% (0.007) | 54% (0.18) | cannot move | |
| Currier B (32 pages) | section | 66% | 44% | 26% (0.001) | | | 31% (0.001) |
| Currier B (32 pages) | quire | 59% | 25% | 16% (0.001) | | | |

Correction, 27 December 2026: these guesses left out one page, not its whole sheet. On fake books with a strong sheet
effect, that raised a false alarm 50 times in 100. Whether habits predict the section beyond that is now "cannot
tell" ([RESHEET-PLAN.md](RESHEET-PLAN.md)).

Reading, as first written: habits predict all three far better than shuffled labels. The decisive columns are the structured ones.
In Currier B, section is predicted far better than chance even when section labels are shuffled only within each
scribe's pages. Scribe is not predicted better than chance once its labels are shuffled within sections, and cannot
be tested within quires. Across both languages, scribe prediction is mostly the A-against-B split. Section accuracy
across both languages (52%) is below always guessing "herbal" (61%).

### Was the scribe attribution made from these habits?

We understand that the published attribution sorted the pages by the shapes of the letters (palaeography, the study
of handwriting), not by which letters or words are used. The study's author describes the method that way in a 2022
summary of the same work (see "Sources and credit"). We could not open the 2020 paper itself for this job, so it was
not checked there, and we are not sure that no spelling evidence entered it. If the attribution rests on letter
shapes alone, the spelling habits here are separate evidence, and agreement between them would mean something. The
scribes line up with Currier's two languages and with sections, which is the very overlap that blocks this test.

## Step 5. A planted answer

Made-up choices were dealt onto the real pages, with the real words, stems and labels, so the overlap of scribe,
section and quire is exactly the real one. Four designs: neither (page noise only), scribe sets the rate, section
sets the rate, both (each at 0.7 of the size). The planted group effects are moderate, about the size of the real
section effects. Each design was run 30 times (20 for Currier B only), and each time the three structured shuffles of
step 2c were run. The table gives how often each shuffle said "clear" (raw chance 0.05 or less), as a range over the
four switches.

| Planted design | Scribe beyond section | Scribe beyond quire | Section beyond scribe |
|---|---|---|---|
| All explore pages | | | |
| Neither | 3 to 10% | 0 to 7% | 0 to 7% |
| Scribe sets it | 10 to 50% | 0 to 27% | 0 to 7% |
| Section sets it | 0 to 10% | 0 to 7% | 43 to 63% |
| Both | 10 to 33% | 0 to 27% | 10 to 37% |
| Currier B only | | | |
| Neither | 0 to 10% | 0% | 0 to 5% |
| Scribe sets it | 10 to 25% | 0% | 5 to 10% |
| Section sets it | 0 to 5% | 0% | 25 to 55% |
| Both | 5 to 25% | 0% | 10 to 30% |

What this says about the method on these pages:

- It rarely raises a false alarm: when nothing is planted, or the other factor is planted, the wrong shuffle fires
  at about the chance rate.
- It can find a planted section effect about half the time.
- It finds a planted scribe effect only now and then, and in Currier B "scribe beyond quire" can never fire.
- So a real section effect would usually show, and a real scribe effect would usually be missed. The real results
  (section shows inside scribes, scribe does not show inside sections) fit "place matters", but they would also
  often appear if the scribe mattered too.
- With both planted, both are hard to see. The data cannot say "both, and how much each".

## Counting the tests

| Family | Tests | Raw chance 0.05 or less | After Holm correction |
|---|---|---|---|
| Step 1 (all open Currier B pages) | 4 | 2 | 2 |
| Steps 2 to 4, planned run (first half) | 592 | 181 | 22 |
| Extra Currier B run (first half) | 90 | 36 | 2 inside its own family, 0 when pooled with the planned run |
| Planned and extra run pooled | 682 | 217 | 22 |

Most of the planned tests are the natural-experiment rows (490 of them, ten habits each, plus the page-shuffle
check). The 22 that survive are all step 3 rows. 14 are the old Currier A against B difference (`-dy` end, word length and
tall line starts, between Currier A and Currier B pages). 6 are section changes inside one scribe: `-aiin` and `qo-`
for scribe 2 between balneological and other pages, `t` for scribe 2 (cosmological against herbal) and scribe 1
(herbal against pharmaceutical), and tall line starts for scribe 1 (herbal against its one text-only page). 2 are
scribe 2 against scribe 4's single small panel for line-end `-m` (rows 13 and 15, the same pages), which rest on 39
words and should not be leaned on. No "scribe beyond section" or "scribe beyond quire" test
survives.

Step 5 runs on made-up data, so it is not counted as tests on the book.

## What this does not show

- It does not show that scribes have no spelling habits. Scribe 3's steadiness from herbal to stars pages, and the
  `-dy` and word-length gaps in the herbal pages, are open to a scribe reading. The test simply cannot separate
  scribe from quire on these pages.
- It does not show that the book's place causes anything. "Section" and "quire" could stand for the time of writing,
  the source being copied, or the subject matter. Nothing here tells those apart.
- It does not show anything about the other half of the open pages or the held-back leaves. Every new result is from
  the first half.
- It says nothing about what any word means.

## Checks for the held-back leaves

Fixed now, to be run once each, with the bar set by the number of checks:

1. Currier B only, "section beyond scribe" for the four switches, same statistic and shuffle. The first-half guess:
   clear for `k` / `t` and `-ain` / `-aiin`.
2. Every natural contrast the held-back leaves add, especially any quire or sheet holding two Currier B scribes.
   That is the one thing that could separate scribe from quire, and it does not exist in this half.
3. Scribe 2 across sections (`-aiin` lower in balneological pages) and scribe 3 across herbal and stars pages
   (no change), with the same 95% ranges.
4. Nearest-group prediction of section in Currier B, with section shuffled inside scribe.
5. The planted test redone on the full overlap pattern, to say how much power the final test has before it is run.

## Caveats

- The scribe labels are one published judgement; other scholars count the scribes differently.
- Page counts are small: 26 to 35 Currier B pages per switch, 49 or fewer pages for the first two switches overall.
- "Text only" pages and fold-out panels are kept as their own group; in [SHEETS.md](SHEETS.md) they were left out.
- The page-to-page allowance in step 3 is pooled over all scribe-and-section groups; for one-page sides it is a
  model guess.
- The planted effect sizes were our own choice; a bigger or smaller real effect would change the power figures.
- The Currier B run was added after seeing the planned results. It is reported, and corrected for, but it was not
  in the plan.
- One transliteration.

## Sources and credit

- Hand of each page: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich
  Manuscript", *Manuscript Studies* 5(1), 2020, https://muse.jhu.edu/article/754633 (open copy:
  https://repository.upenn.edu/mss_sims/vol5/iss1/6 ). Taken only as carried in the transliteration file.
- How the hands were told apart: Lisa Fagin Davis, "Voynich Paleography", keynote at the International Conference
  on the Voynich Manuscript 2022, CEUR Workshop Proceedings vol. 3313, https://ceur-ws.org/Vol-3313/keynote2.pdf .
- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , including its quire and
  sheet tags (SHEETS.md found these agree with the quire pages at https://www.voynich.nu/descr.html ).
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 .
- Currier's two "languages": Prescott Currier's 1976 notes, https://www.voynich.nu/extra/curr_main.html .
- Correction for many tests: Sture Holm, "A simple sequentially rejective multiple test procedure", *Scandinavian
  Journal of Statistics* 6(2), 1979, https://www.jstor.org/stable/4615733 .
- Earlier project pages built on here: [HANDS.md](HANDS.md), [SHEETS.md](SHEETS.md), [PAGETAIL.md](PAGETAIL.md),
  [CURRIER-A.md](CURRIER-A.md), [TESTS-LEDGER.md](TESTS-LEDGER.md).
- Written and run with Claude Opus 5.5.

AI wrote and ran this, and no person has checked it.
