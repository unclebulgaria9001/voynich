# Is the Voynich text music notation? The test

Run 26 December 2026, by the plan in `MUSIC-PLAN.md`, frozen beforehand in `results\music_plan.json`. Exploratory: first
("explore") half of the open pages only. The held-back leaves were never loaded. No sign was given a note or a meaning.

## The answer

Both parts come out "cannot tell", by the marks fixed in the plan. First half of the pages only.

In plain terms: chant written as signs looks no more like the Voynich than ordinary prose does, and the random-key
test was blind even to real chant, so its "no" is worth nothing.

The forum posts behind this idea could not be read: every way we tried to open them was refused. So the poster's own
sign-to-note keys were not tested, and this is not a verdict on their work.

- Part A, real chant against the book: "cannot tell". In the Currier A layout every way of writing chant was 2.8 to
  4.9 spreads from the book, farther than the nearest prose (Latin, 2.71) and the copy-and-change sample (2.38). In
  the Currier B layout the step and neume-outline encodings came to 1.66 to 1.84: under the 1.95 mark, but no closer
  than plain German or Hebrew prose (1.63, 1.64), and farther than the copy-and-change sample (1.51).
- Why "cannot tell" and not "nothing": one planted check failed. With a made copy-and-change text standing in for the
  book, the rule called it "music-like" in the A layout (check P2). A rule that can do that cannot be trusted to say
  "no".
- Part B, random keys: "cannot tell". Under random keys the Voynich's sign order made lines no more tune-like than
  the same pages with their words shuffled (0 of 8 tests pass; the smallest p was 0.32). But the same test also
  found nothing in real chant hidden behind random keys (check Q1). It cannot see a step notation even when one is
  there.

How a page sounds under a key is no evidence. The best of 1,000 random keys makes shuffled pages sound just as tuneful
as real ones (see the next section).

Two honest observations:

- Chant matches the book on how easy the next sign is to guess (about 2.0 to 2.2 against 2.0), and fails badly on
  where word breaks fall (the space rule, 0.10 to 0.40 against 0.78).
- Chant, like Currier B, repeats the word just before more often than a shuffle does (1.3 to 2.2 times for steps and
  pitches, 1.04 to 1.06 for neume outlines, against 1.45 in Currier B; prose 0.02 to 0.33). But in raw terms chant
  does it far more: 13 to 47 repeats per 100 neighbouring pairs, against about 1 in 100 in the book. So it does not
  explain the book's repeats.

The limits are in "What this does not show" and "Caveats" below: the pass mark was looser than meant, the chant
reading is simplified, the comparison pool was built for language and cipher texts, only Gregorian chant was tried,
and there are no clean confirming pages.

## What this means for the songbook idea

A key chosen by ear can make any page sound like a tune. Over 1,000 random keys, the best key on a real Currier B page
set gave lines that end on a downward step 99.9% of the time, and lines that come back to their first note 9.6% of the
time. The best key on the same pages shuffled at random gave 99.5% and 9.5%. A pleasing key is just as easy to find
for shuffled text, so how a page sounds is no evidence on its own.

## Part A: chant against the book, prose and the makers

Chant: 6,245 GregoBase chants (after removing duplicates and repeated incipits), three samples with no chant shared.
Each was written six ways and poured into the book's own pages and lines (see the plan for the encodings). Distance is
the root mean square gap to the book over the ten frozen measures, in spreads, where a spread is how much a measure
varies over the comparison pool. Hits: measures within half a spread (of 10). Music figures are the middle of 3 samples.

| Text | Distance, Currier A layout | Hits, A | Distance, Currier B layout | Hits, B |
|---|---|---|---|---|
| Book's own text-maker, version 5 (fitted to the book, shown for scale; B only) | - | - | 0.21 to 0.53 | 8 to 10 |
| Published copy-and-change sample (made text with no message) | 2.38 | 5 | 1.51 | 5 |
| Plain prose, best of six (German 1464 in B, Latin 1484 in A) | 2.71 | 2 | 1.63 | 1 |
| Plain prose, the other five | 2.74 to 3.94 | 0 to 4 | 1.64 to 2.75 | 2 to 4 |
| Other unfitted makers (copying and grille texts) | 3.09 to 3.67 | 2 to 3 | 2.31 to 3.02 | 2 to 3 |
| Chant E6, neume outlines, one syllable a word | 2.80 | 1 | 1.66 | 3 |
| Chant E3, steps with long notes | 2.95 | 3 | 1.76 | 4 |
| Chant E2, steps, one syllable a word | 2.89 | 3 | 1.81 | 4 |
| Chant E4, steps, one neume a word | 2.93 | 2 | 1.84 | 3 |
| Chant E7, steps, one phrase a line (not in the verdict) | 2.92 | 3 | 1.81 | 4 |
| Chant E5, pitches, one neume a word | 4.82 | 2 | 4.16 | 3 |
| Chant E1, pitches, one syllable a word | 4.87 | 3 | 4.20 | 3 |

On single measures (Currier B layout, sample 1):

| Measure | Book | Plain Latin 1484 | Copy-and-change sample | Chant E2 steps | Chant E6 outlines | Chant E1 pitches |
|---|---|---|---|---|---|---|
| M1 how hard the next letter is to guess | 2.00 | 3.33 | 2.03 | 2.08 | 1.26 | 2.37 |
| M3 the tie (end of one word to start of the next) | 0.26 | 0.02 | 0.02 | 0.10 | 0.08 | 0.99 |
| M5 the space rule (can you tell where a space goes) | 0.78 | 0.41 | 0.65 | 0.12 | 0.40 | 0.12 |
| M6 split words | 0.126 | 0.005 | 0.008 | -0.001 | 0.002 | 0.005 |
| M8 share of words seen once | 0.68 | 0.71 | 0.55 | 0.60 | 0.62 | 0.58 |
| M10 near copies above chance | 0.063 | 0.001 | 0.113 | -0.002 | -0.120 | 0.015 |
| Signs per word (middle of 3 samples) | 4.65 | - | - | 2.06 | 1.15 | 1.97 |
| Repeats the word just before, against a page shuffle | 1.45 | 0.33 | 0.95 | 1.37 | 1.06 | 2.04 |
| Repeats per 100 neighbouring pairs | about 1 | - | - | 15 | 47 | 15 |

What the tables show:

- Chant written as steps is as easy to guess letter by letter as the book (M1 about 2.0 to 2.2). This was the strongest
  "for" argument, and it holds. But made text with no message does it too (2.03).
- Chant fails the space rule badly (M5 0.10 to 0.40 against 0.78). In the book you can tell from the signs on either
  side where a word space falls. In chant grouped by syllable or neume you cannot. That one measure accounts for much
  of the distance.
- Chant has no split words (M6) and no near copies beyond chance (M10), both of which the book has.
- Chant words are about half as long as Voynich words, from a much smaller set of signs (10 to 36 sign types, against
  39 to 53 in the book).
- Pitches (E1, E5) are much farther than steps, because the next pitch is tied far too tightly to the last one (M3
  about 1.0).

Planted checks for part A (the same nearest-text rule with something else standing in for the book):

| Check | Currier A layout | Currier B layout |
|---|---|---|
| P1 chant sample 3 as the unknown: is chant nearest? (should be yes) | yes (0.16 against 0.80) | yes (0.11 against 0.74) |
| P2 copy-and-change sample as the unknown: is chant nearest? (should be no) | **yes, a failure** (0.90 against 0.94) | no (0.80 against 0.79) |
| P3 plain Latin as the unknown: is chant nearest? (should be no) | no (0.80 against 0.38) | no (0.71 against 0.38) |

P2 failing means the rule can call a meaningless made text "music-like". That is why part A is "cannot tell" and not
"nothing".

## Part B: random keys

The stand-in family (the poster's keys could not be read): each Voynich sign gets one of down 2, down 1, repeat, up 1,
up 2 or silent. Each line is a phrase starting at note 0. The value for a text is the middle of 100 random keys. The
null is 199 copies with words shuffled inside each page. Melody-like means smaller range, more lines returning to the
first note, more steps back after a leap, and more lines ending on a downward step.

| Text | Range | Returns | Gap fill | Downward ending | Holm passes |
|---|---|---|---|---|---|
| Book, Currier B (real / shuffled mean) | 14.8 / 15.1, p 0.32 | 0.025 / 0.024, p 0.43 | 0.45 / 0.46, p 0.87 | 0.49 / 0.49, p 0.51 | 0 of 4 |
| Book, Currier A | 12.8 / 12.4, p 0.80 | 0.029 / 0.035, p 0.98 | 0.45 / 0.46, p 0.60 | 0.52 / 0.51, p 0.39 | 0 of 4 |
| Q0 real chant steps, true key | 4.3 / 5.9, p 0.005 | 0.22 / 0.10, p 0.005 | 0.67 / 0.59, p 0.005 | 0.48 / 0.53, p 1.0 | 3 of 4 (pass) |
| Q1 real chant steps, random keys | 9.4 / 9.3, p 0.68 | 0.036 / 0.038, p 0.54 | 0.38 / 0.39, p 0.62 | 0.55 / 0.50, p 0.09 | 0 of 4 (blind) |
| Q2 copy-and-change sample, random keys | p 0.95 | p 0.60 | p 0.62 | p 0.20 | 0 of 4 (quiet, as it should be) |
| Q3 plain Latin, random keys | p 0.995 | p 0.95 | p 0.995 | p 0.93 | 0 of 4 (quiet, as it should be) |

Q0 shows the four measures do see real melody when the true key is known. Q1 shows that a random key wipes it out. So a
test with random keys of this kind cannot tell a step notation from anything else. Only a key fixed in advance by
someone else, such as the poster's published table, could be tested this way.

## Tests counted

- Part A: a fixed rule, no p-values. 42 chant texts scored (36 in the verdict), plus 6 planted comparisons. The repeat
  and near-copy counts are descriptions.
- Part B: 8 counted tests (4 measures × 2 Currier languages), Holm correction at 0.05 over the 8: none passes. The
  planted checks add 16 p-values, judged in the same 8-test layout and not counted as evidence.

## What this does not show

- It does not show the text is not music. It shows that Gregorian chant, written as signs in six common ways, does not
  look like the book on these measures, and no more so than prose.
- Only Gregorian chant was tried. Secular song, instrumental music and Byzantine chant were not tested. No open,
  machine-readable Byzantine neume corpus was found, and two other corpora (the Cantus chant corpus and the Essen
  folk song collection) were left out because their licences are not fully open.
- The forum poster's keys were not tested, because the posts could not be read (access refused). This is not a
  verdict on their work.
- Part B says nothing either way: the test was blind to the planted case.

## Caveats

- One mark in the plan was looser than intended. The 1.95 mark is the published copy-and-change sample's average over
  the A and B layouts. On its own it is 2.38 (A) and 1.51 (B). So in the B layout "under 1.95" does not mean "closer
  than the made text". The verdict does not change: no encoding got under 1.95 in the A layout.
- The comparison pool and its spreads were built for language and cipher texts, not music.
- The chant reading is simplified. The gabc reading ignores flats and sharps, takes long notes only from dots and episemas (a short line over a note),
  and treats any bar sign glued to notes as a phrase end. One transcription was kept per incipit and type of chant, so
  2,799 versions were dropped.
- The corpus has no field marking copyrighted chants. Every file carries a CC0 statement, so none was dropped for that
  reason.
- Words were poured across chant boundaries, as prose is poured. Only E7 keeps phrases as lines.
- First half only. The first half of the pages has been used many times before, and there are no clean confirming
  pages.

## Files

- Plan: `MUSIC-PLAN.md`, `results\music_plan.json` (SHA-256 28f068a4..., written before any statistic).
- Code: `src\music_make.py` (gabc to notes), `src\music_run.py` (part A), `src\music_keys.py` (part B).
- Results: `results\music_texts.json` (parsed chants; 24 MB, so not in the public copy: rebuild it with
  `src\music_make.py` after fetching the corpus as `data\music\README.md` says), `results\music_measures_<A|B>_<E1..E7>_explore.csv`,
  `results\music_local_<A|B>_explore.json`, `results\music_A.json`, `results\music_B_*_explore.json`,
  `results\music_B_best_explore.json`, `results\music_B.json`.
- Download record: `data\music\README.md`.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Chant: GregoBase, https://gregobase.selapa.net/ , through the GregoBase Corpus v0.4 prepared by B. Cornelissen and
  colleagues, https://github.com/bacor/gregobasecorpus , downloaded from
  https://github.com/bacor/gregobasecorpus/releases/download/v0.4/gregobasecorpus-v0.4.zip (32.5 MB), licence CC0 1.0,
  https://creativecommons.org/publicdomain/zero/1.0/ .
- The idea tested: two r/voynich posts by a forum poster, https://www.reddit.com/r/voynich/s/unFqhD7YGw and
  https://www.reddit.com/r/voynich/s/JJN9M7HguU (not readable by us: access was refused; summarised from a description).
- Earlier music ideas: Voynich Ninja, https://www.voynich.ninja/printthread.php?tid=4912 and
  https://www.voynich.ninja/thread-5724.html ; Cipher Mysteries comments, https://ciphermysteries.com/?p=10140 ;
  Cusanus Voynich blog, https://cusanusvoynich.blogspot.com/2024/01/cantus-firmus-nymphs-sing.html .
- Measures and comparison texts: `CIPHERS2.md`, `NUMBERS.md`, `LINEMAKER5.md`, `FAVOURITES.md` and `SOURCES.md`; M6 and
  M9 as defined by Zhang and Sheng (2026); the published copy-and-change sample by T. Timm and A. Schinner.

AI wrote and ran this, and no person has checked it.
