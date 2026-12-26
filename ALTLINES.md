# Does a bathing-page word come back every second line?

Draft, 26 December 2026. Counting only. No word was given a meaning, and nothing was decoded. The held-back leaves
were never loaded.

## The answer

**An unexplained pattern in one word, and not a lead by the rule we fixed in advance.** One word, `qokedy`, tends
to come back two lines below itself in the bathing pages, but not one line below or three lines below.

Why it is not a lead: before looking, we said the "middle of the line only" check had to pass on the exploring half,
with a chance of a fluke under 0.01. It got 0.14, so it failed. The same check did pass on the confirming half. But
that half is not fully fresh: the first find used all the bathing pages, so the confirming half helped make it.

One word doing this is weak evidence of anything. Real texts poured into the same lines give single words like this
now and then: 2 to 3 of 40 tests for each text we tried (question 8).

None of our other checks explained it away. Line length does not switch long and short every other line. The word
sits in the middle of the line, not at an edge. The second transliteration shows it too. And it is still there when
the word is shuffled only among lines of the same length and the same place in the paragraph. It is not an artefact
(a false pattern made by the method or the layout) of anything we could find.

Two more limits. One plan file was added after exploring and before the confirming run (see "How the follow-up was
run"). And the odd and even line-number tests ran only on the exploring half, where the tests are weak. The
exploring half is small: our own made-up test shows it misses a true pattern of this kind more often than it catches
it.

## What the first find was (step 0)

The cycles test (`CYCLES.md`, test D) looked for rhythms in the bathing pages. For each of the five most common
words, it marked every line of paragraph text 1 if the word is on it and 0 if not. Then it asked: are lines k apart
more alike than when the lines of each page are shuffled? (The statistic is the average product of the
standardised 1s and 0s for line pairs k apart; 10,000 shuffles.)

The fourth most common word, `qokedy`, scored 0.215 at a gap of 2 lines, against 0.036 for shuffled pages. That is
z 4.3 (about 4 spreads above the shuffles), chance of a fluke about 7 in a million, and it passed Holm's correction
for the 1,187 tests in that group. Gaps of 4, 6 and 8 were also high before correction. All 15 open bathing pages
(576 lines) were used. Gap 1 was never tested.

A new script, written without the old code, gives exactly the same number (0.21535, z 4.3). It also adds gap 1,
which is at chance (z -0.3). That was the first hint of real alternation.

## How the follow-up was run

Every choice was written in `results/altlines_plan.json` before any new result was seen. One more plan file was
added after exploring and before the confirming run (`results/altlines_plan_amendment.json`). It only asks for a few
extra numbers to be reported from the confirming run; they were not used for the pass mark.

The bathing pages were split by leaf, using the project's fixed split (`data/tie_split.json`). The first half
(leaves f75, f79 and f82: 6 pages, 242 lines) was used to explore. The second half (f76, f77, f78, f81 and f84: 9
pages, 334 lines) was left untouched until one confirming run. The pass mark was written first: the effect must
show with the same sign and a corrected chance of a fluke below 1 in 100.

**The confirming half is not fully fresh.** The first find used all bathing pages, both halves, so the second half
helped make the find. Its result is still reported on its own.

The main measure in the follow-up only pairs lines inside the same paragraph. "Gap 2" means a line and the line two
below it in the same paragraph.

## Planting a known answer first

Before the real tests, we made fake data on the first-half layout. A marker word was put on random lines at the same
rate as `qokedy`, plus extra copies on every second line of each paragraph at four strengths. We also planted a
plain "bunching" pattern: extra copies on two neighbouring lines. 200 repeats each.

| Planted pattern | Gap 2 test caught it (chance under 1 in 100) | Alternation test caught it | Gap 1 test |
|---|---|---|---|
| None | 0 of 200 | 1 in 100 | quiet |
| Every second line, weak (1 in 10) | 1.5 in 100 | 1.5 in 100 | quiet |
| Every second line, medium (2 in 10) | 4.5 in 100 | 11 in 100 | quiet |
| Every second line, stronger (35 in 100) | 29 in 100 | 52 in 100 | quiet |
| Bunching on neighbouring lines | 0.5 in 100 | 0 | 99 in 100 |

The tests stay quiet when nothing is planted, and they tell bunching from alternation. But on the small first half
they are weak: even the stronger pattern is missed more often than not. The alternation test (gap 2 against the
average of gaps 1 and 3) is the stronger of the two.

## Question 1. Real alternation, or just bunching?

Alternation. On both halves, `qokedy` comes back two lines later far more than chance, but the line just below and
three lines below are at chance or lower.

| Measure (`qokedy`, same paragraph) | First half | Second half (confirm) |
|---|---|---|
| Word two lines below, if the word is here | 28% (10% if not) | 39% (16% if not) |
| Word one line below, if here | 18% (10% if not) | 24% (23% if not) |
| Word three lines below, if here | 5% (15% if not) | 21% (22% if not) |
| Gap 2 test, chance of a fluke | 0.008 | 0.0004 |
| Gap 1 test (either way) | 0.26 | 0.72 |
| Alternation test (gap 2 against gaps 1 and 3) | 0.014 | 0.0008 |
| Odd against even line number in paragraph | 0.17 | not run |
| Same, first lines left out | 0.29 | not run |
| Odd against even line number in page | 0.24 | not run |

The odd and even line tests find nothing. So the pattern is not "the word likes lines 1, 3 and 5 of a paragraph".
It is a gap of two that can start anywhere: once the word is on a line, it tends to come back two lines down.

## Question 2. One word, or a habit of many?

Mostly one word. Among the 50 most common first-half words, two pass the gap 2 test at 1 in 100 before correction
(`qokedy` and `qoty`), and two pass the alternation test (`qoty` and `qotal`). Luck alone would give about half a
word for each. But ordinary prose poured into the same lines gives a similar count (question 8), so this is not
clearly a habit.

| Word groups (share of a line's words) | Gap 1 | Gap 2 | Gap 3 | Alternation |
|---|---|---|---|---|
| Starts qo- | 0.009 | 0.010 | not found | not found |
| Ends -dy | 0.002 | 0.00004 | 0.001 | not found |
| Ends -ain or -aiin | not found | not found | not found | not found |
| Ends -ol | 0.03 | not found | not found | not found |
| Ends -ar | not found | not found | not found | not found |
| The four spelling choices | one e / two e 0.002; k / t 0.01; -ain / -aiin lower than chance (0.03) | k / t 0.03 | not found | not found |

Figures are chances of a fluke before correction; "not found" means above 0.05. The word groups bunch: neighbouring
lines are alike at every short gap. That is ordinary bunching, not alternation. Only a few single qo- words alternate.

## Question 3. Where on the line does it sit?

In the middle, and a little towards the start. It is not line-edge dressing.

| `qokedy` in the first half (43 copies) | Count |
|---|---|
| First word of its line | 4 (5 expected by chance place) |
| Last word of its line | 1 (5 expected; fewer than chance) |
| Place along the line, in fifths from the start | 10, 13, 13, 4, 3 |

| Gap 2 test using only copies in the middle of the line | First half | Second half |
|---|---|---|
| Gap 2 test | 0.14 (fails the pre-set mark of 0.01) | 0.003 |
| Alternation test | 0.07 | 0.007 |

Too few copies are first or last on a line to test those alone (under 5 lines each). The middle-only check is the
one that failed on the first half. On the second half (72 lines with a middle copy, against 26 in the first half) it passes.

## Question 4. Could the page layout make it?

No. Line length does not alternate, and the word effect stays when line length is held fixed.

| Measure (first half) | Gap 1 | Gap 2 | Gap 3 | Alternation test |
|---|---|---|---|---|
| Words per line | strong (z 7.6) | strong (z 6.6) | strong (z 4.7) | 0.34 (none) |
| Signs per line | strong (z 8.8) | strong (z 6.9) | strong (z 5.0) | 0.45 (none) |

Lines next to each other have similar lengths, and the likeness fades slowly with distance. That is the same at gap 1
as at gap 2, so it cannot make a gap-2-only pattern.

| `qokedy`, shuffled only among lines of the same page, length band and place in paragraph | First half | Second half |
|---|---|---|
| Gap 2 test | 0.006 | 0.0003 |
| Alternation test | 0.011 | not run |

Length bands are thirds of the first-half lines: up to 7 words, 8 or 9, and 10 or more. Place is first line, last
line, or other. Inside each band, the word is still more likely two lines after itself (middle band 25% against 7%;
long band 40% against 16%). The short band has too few pairs to say.

## Question 5. Only in the bathing pages?

As far as we can tell, yes, but elsewhere the word is rarer, so the tests are weaker.

| Place (first-half leaves) | Lines | Lines with `qokedy` | Gap 2 test | Alternation test |
|---|---|---|---|---|
| Bathing | 242 | 30 | 0.008 | 0.014 |
| Recipes (stars) | 474 | 33 | 0.28 | 0.58 |
| Currier B outside bathing | 770 | 50 | 0.37 | 0.63 |
| Currier B hand 3, outside bathing | 455 | 34 | 0.28 | 0.59 |
| Herbal | 600 | 10 | too few | too few |
| Currier A | 633 | 1 | too few | too few |
| Other sections | 353 | 8 | too few | too few |

Every bathing page is in hand 2, so hand cannot be split inside the bathing pages. Hands 2, 4 and 5 outside bathing
have under 15 lines with the word.

Each section's own 20 most common words: herbal 0 of 40 tests under 1 in 100, other sections 0 of 40, recipes 4 of 40
(`qokeedy` and `okeey` at gap 2; `okeey` and `shedy` on the alternation test). None survive correction.

## Question 6. Could the transliteration make it?

No. The repository has a second transliteration (`data/transliteration/IT2a-n.txt`; credited below). Its line breaks
are the same as the main file's on every first-half bathing page (same line counts), because both follow the lines
on the page; the transcriber does not choose them. About half the lines (112 of 242) are read word for word the
same.

| Second transliteration, first half | Result |
|---|---|
| Lines with `qokedy` | 31 (main file: 30) |
| Gap 1 | 0.44 |
| Gap 2 | 0.0025 |
| Gap 3 | 0.14 (lower than chance) |
| Alternation test | 0.003 |

## Question 7. Does a copy-and-change text maker make it?

Not in the two samples on disk. Neither shows any word at gap 2 or on the alternation test below 1 in 100 (0 of 40
tests each). No text maker was run; only files already in the repository were used.

| Text (first 576 lines, its own lines) | Tests | Under 1 in 100 |
|---|---|---|
| The published copy-and-change sample (credited below) | 40 | 0 |
| The repository's self-copy control (`self_copy.1`) | 40 | 0 |

## Question 8. Does real text do it?

Sometimes, at about the rate seen in the bathing pages. That is why the word-count in question 2 is not clear proof
of a habit.

| Text | Tests | Tests under 1 in 100 (words) |
|---|---|---|
| Kalevala (Finnish verse), its own verse lines | 40 | 2 (`siihen`, gap 2 and alternation) |
| Kalevala poured into the bathing line layout | 40 | 3 (`vieri`, `sanan`; `vanha`) |
| Latin travel journal (1480s) poured into the same layout | 40 | 3 (`cum`, `ex`; `cum`) |

None of these would pass correction. In the verse text it is one word, as in the bathing pages.

## Counting the tests

- Step 0 (re-creating the old number): 30 numbers, five words by six gaps. Not counted as new tests.
- Exploration (first halves, questions 1 to 8): 490 tests. 32 were under 1 in 100 before correction, against about
  5 by luck. After Holm's correction over all 490, 7 passed, all of them line length (words or signs per line, both
  transliterations). No `qokedy` test passed correction on the first half alone; its best was 0.006.
- Confirming run (second half): 3 tests, Holm over 3. All three passed: 0.0009 each after correction.
- Extra numbers from the confirming run (not tests for the pass mark): 4.
- The made-up data: 1,000 runs, used only to measure the tests.
- Holm's method: sort the results from strongest to weakest and hold each to a stricter bar the more tests remain.
  It keeps the chance of even one false alarm in the group under the stated level.

## What this does not show

- It does not say why the word does this. A scribe's habit, a way of laying out two strands of text, or a copying
  method could all leave this mark, and nothing here tells them apart.
- It says nothing about what any word means.
- It is one word, in one hand, in one section. The other qo- words that alternate (`qoty`, `qotal`) are few, and
  ordinary prose gives as many such words by chance.
- The odd and even tests were run on the first half only, where the tests are weak. A gap-2 pattern tied to line
  numbers could still be hiding there.
- The line-length check uses words per line in three bands. Width on the page (in ink) was not measured here.

## Caveats

- The lead rule was fixed in advance and is not met, because the middle-of-line check failed on the small first half.
  We did not change the rule after seeing that.
- The confirming half helped make the first find, so its pass is weaker proof than a fresh half would be.
- When no shuffle reached the real value, the chance was estimated from the spread of the shuffles, as in the cycles
  test. With only 2,000 shuffles in the scans, small chances are rough.
- The line-length shuffle could not move 12 of the 242 first-half lines (they were alone in their group).
- Kalevala "paragraphs" are its blank-line blocks, and pages are cut every 29 lines. The poured texts use the
  first-half bathing layout, repeated three times to reach 576 lines or more.
- In question 5, `qokedy` is also one of the recipe pages' top 20 words, so it was tested twice there (same answer).

## Files

- `src/altlines_step0.py`, `src/altlines_plan.py`, `src/altlines_common.py`, `src/altlines_plant.py`,
  `src/altlines_explore.py`, `src/altlines_confirm.py`
- `results/altlines_step0.json`, `results/altlines_plan.json` (choices, written first),
  `results/altlines_plan_amendment.json` (written before the confirming run), `results/altlines_plant.json`,
  `results/altlines_q1.json` to `results/altlines_q8.json`, `results/altlines_explore_summary.json`,
  `results/altlines_confirm.json`

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html (CC0).
- Second transliteration: Takahashi's, as kept on voynich.nu, https://www.voynich.nu/data/IT2a-n.txt .
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 .
- Copy-and-change sample: Torsten Timm and Andreas Schinner, "A possible generating algorithm of the Voynich
  manuscript", Cryptologia, 2019, https://doi.org/10.1080/01611194.2019.1596999 ; their program and sample text,
  MIT licence, https://github.com/TorstenTimm/SelfCitationTextgenerator .
- Kalevala (Finnish, 1849), Project Gutenberg, https://www.gutenberg.org/ebooks/7000 (public domain in the USA).
- Felix Fabri's pilgrim journal, volume 1, Project Gutenberg, https://www.gutenberg.org/ebooks/58528 (public domain
  in the USA).
- The first find: this project's `CYCLES.md` (test D). The four spelling choices: `PAGETAIL.md`. Line-edge background:
  `OPENER.md`, `PLACE.md`, `WIDTH.md`; hands: `HANDS.md`.
- Holm's method: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- Nothing was downloaded for this test.

AI wrote and ran this, and no person has checked it.
