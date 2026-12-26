# Does the text keep a count of 28, 29 or 30 days?

Draft, 26 December 2026. Counting only. No word was given a meaning, and nothing was decoded. The held-back leaves
were never loaded.

## The answer

No. The labels and text we can test show no rhythm or count of 28, 29 or 30 above chance.

The zodiac pages do carry 30 labels for a whole sign (15 on each half-sign page). But each label sits beside a drawn
figure, so that number comes from the drawings, which were already known to show about 30 figures a sign. The order
of the labels shows no repeat every 28 to 30, labels in the same place on two pages are no more alike than chance,
and neighbouring labels do not share a start the way a running count would.

The bathing pages show no 28 to 30 rhythm either. But the bathing tests are weak: when we planted a pattern at half
strength in made-up bathing text, they missed it every time. So for the bathing pages the honest answer is: nothing
found, and a weaker rhythm could still be hiding.

## What we tested

The idea comes from a 2024 paper in the journal Social History of Medicine (see "Sources and credit") holding that parts of the book are about women's
medicine. A popular retelling says the zodiac and bathing pages follow a monthly cycle. We did not test either
reading. We only asked: if the pages followed a cycle of days, would numbers like 28, 29 or 30 show up in the
text more than by chance?

Every choice was written down in `results/cycles_plan.json` before any real result was looked at. But three changes
to the plan were made after the runs on made-up data (below) and before the real run; they are listed in the same
file and in the Caveats.

## What the open pages hold

Six zodiac pages are open: f70v2, f70v1, f71r, f71v, f73r and f73v. **The other six zodiac pages (leaf f72) are held
back** and were never loaded, so half the signs are missing.

The typed text marks each zodiac label as a label (kind `Lz`) and the ring text as circle text. It does not say
which ring a label is in. The only clue is the order: which circle line a run of labels follows in the file. We
report those runs as they stand; I'm not sure they match the rings on the page.

| Page | Labels | Label words | Runs of labels between circle lines |
|---|---|---|---|
| f70v2 | 30 | 35 | 19, 10, 1 |
| f70v1 | 15 | 25 | 10, 5 |
| f71r | 15 | 17 | 10, 5 |
| f71v | 15 | 22 | 10, 5 |
| f73r | 30 | 30 | 4, 16, 10 |
| f73v | 30 | 31 | 4, 16, 10 |

So a whole sign has 30 labels, and the runs look like an outer group of 20 and an inner group of 10 (10 and 5 on
half-signs). No run has 28 or 29. This matches the usual account of about 30 figures a sign, with Aries and Taurus
split 15 and 15, from the quire pages on voynich.nu.

The bathing section has 15 open pages (f80 and f83 are held back): 576 lines of running text, 63 paragraphs,
and 98 labels.

## Results

A test counts as passing (a "lead") only if, after allowing for the number of tests (Holm's method, explained
below), the chance of a fluke is under 1 in 100, the peak sits at 28 to 30 and stands alone in the scan, and the
same thing does not show in the plant pages or the recipe pages.

| Test | What it asks | What it showed |
|---|---|---|
| A. Label counts | Do the zodiac pages have 28, 29 or 30 labels? | 30 a sign (15 per half). This follows the drawings; no test against chance is possible |
| B. Rhythm in the zodiac labels | In written order, do labels 7, 14, 28, 29 or 30 apart look alike more than in shuffled order? Seven features, every gap from 2 to 40 | Nothing after correction. The best gaps were 3 and 37, not 28 to 30. Inside one page, gaps of 27 or more have too few pairs to test |
| C. Same place, same label? | Is label 5 on one page like label 5 on another page with the same number of labels? | No. As written, the matching place ranks anywhere from 1st to 35th of 30 to 60 ways of lining up the rings. Best of all line-ups: no better than shuffled |
| D. Bathing rhythm | Gaps 2 to 60 lines in line length, paragraph length and the five most common words; also the bathing labels | No 28 to 30 rhythm. Four results passed correction, all at gaps of 2 to 4 lines (see below) |
| E. Controls | The same scans on plant pages, recipe (star) pages and jar labels | About as many raw hits as chance would give, at scattered gaps |
| F. Running count | Do neighbouring zodiac labels share their first 2 or 3 signs more than shuffled order? | No: 22% against 27% shuffled for 2 signs, 13% against 11% for 3 |

The four results that did pass correction are not about cycles. Three say that lines next to each other in the
bathing text, 2 to 4 lines apart, have similar lengths. One says that one of the common words tends to come back
every second line ([ALTLINES.md](ALTLINES.md) follows this up) (also at 4, 6 and 8 lines, though only gap 2 passed). Neither has a peak at 28 to 30. The
second one is odd; it was followed up in [ALTLINES.md](ALTLINES.md).

## Could the tests have found a cycle?

Before the real run we built made-up label sets with a true 30-day pattern: 30 "day" labels taken from the real
zodiac labels, laid out on six fake pages the same size as the real ones, then spoiled by swapping some labels at
random. Each case was run 100 times.

| Made-up case | How often the test caught it (strict pass mark) |
|---|---|
| 30-day labels, 3 in 10 swapped | Same place test: every time. Rhythm test, last sign: every time; first sign: 4 in 5 |
| 30-day labels, half swapped | Same place test: 19 in 20. Rhythm test: 1 in 3 at best |
| 30-day labels, 7 in 10 swapped | Same place test: about 1 in 8. Rhythm test: almost never |
| Running count (5 labels in a row share a start), half swapped | 2 signs: 2 in 5; 3 signs: 9 in 10 |
| Real labels dealt at random (no pattern) | Never passed |
| Bathing: a common word added every 29th line | Lag test: never. Folding test (added after this): never at half strength; 3 in 4 times when added on every 29th line for a less common word |
| Bathing lines shuffled (no pattern) | Never passed |

So the zodiac tests would have seen a 30-day label pattern unless more than about half the labels broke it. The
bathing tests are much weaker. They would miss a word that turns up a little more often every 29 lines. That is
why the bathing answer is "nothing found", not "nothing there".

The power figures above assumed 811 tests in the main group, but 1,187 were run. So the real pass mark was a little
stricter than the one the power was measured with, and the real chance of catching a pattern is a little lower than
the table shows.

## Counting the tests

- Main group (zodiac and bathing): 1,187 tests. 28 had a raw chance under 1 in 100; about 12 would be expected by
  luck alone. After Holm's correction, 4 passed, none at 28 to 30.
- Controls (plant pages, recipe pages, jar labels): 1,827 tests; 31 raw hits, about 18 expected by luck.
- In all, 3,014 tests.
- Holm's method: sort the results from strongest to weakest and hold each one to a stricter bar the more tests
  remain. It keeps the chance of even one false alarm in the whole group under the stated level.
- Each test was compared with 10,000 shuffles of the order inside each page (2,000 for the controls). When no
  shuffle reached the real value, the chance was estimated from the spread of the shuffles.

## What this does not show

- It cannot say what the pages are about. A page can be about anything without its text keeping a count.
- The pictures were not used: no figures, tubs or stars were counted from the images.
- Six zodiac pages (half the signs) are held back and were never loaded. A pattern that needs all twelve signs was
  not testable.
- A count kept by the pictures alone, or by something we did not measure (the figures' poses, the order the
  labels should be read in), would not show here.
- The typed order of labels around a ring is the transcribers' order. If it starts at a different place on each
  page, test C's "best of all line-ups" covers that, and it found nothing either.

## Caveats

- Several features could not be tested on the labels: the `-ain` / `-aiin`, one e / two e and `ch` / `sh` choices
  are too rare in the zodiac labels to give 10 pairs at any gap.
- The paragraphs-per-page scan could not run on the bathing pages: there are too few pages in a row.
- Three changes were made after seeing the made-up results, before the real run: extra bathing plants, a folding
  test (lines laid out in rows of a given length, to see if one column stands out), and a rule that a peak at
  twice 28 to 30 counts as the same peak. All are written in the plan file.
- The ring grouping comes from the order of lines in the typed file, not from a ring mark. I'm not sure it is right.

## Files

- `src/cycles_common.py`, `src/cycles_plan.py`, `src/cycles_plant.py`, `src/cycles_run.py`
- `results/cycles_plan.json` (choices, written first), `results/cycles_plant.json`, `results/cycles_plant_bath.json`,
  `results/cycles_plant_fold.json` (made-up data), `results/cycles_A.json` to `results/cycles_F.json`,
  `results/cycles_summary.json`

## Sources and credit

- The idea: Keagan Brewer and Michelle L. Lewis, "The Voynich Manuscript, Dr Johannes Hartlieb and the Encipherment
  of Women's Secrets", Social History of Medicine, volume 37, issue 3, 2024, journal page https://academic.oup.com/shm . I'm not sure of
  its DOI link: one web search did not confirm it, so the journal link is given instead. We did not open the paper
  for this test; it is credited for the idea only.
- Figures a sign, and Aries and Taurus split 15 and 15: R. Zandbergen, voynich.nu quire pages,
  https://www.voynich.nu/q10/index.html and https://www.voynich.nu/q11/index.html (as cited in the project's
  `IMAGES.md`; not fetched again).
- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html (CC0).
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 .
- The four spelling choices come from this project's `PAGETAIL.md` (`src/pagetail_run.py`).
- Holm's method: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .

AI wrote and ran this, and no person has checked it.
