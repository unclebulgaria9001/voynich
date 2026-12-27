# The zodiac-name test: the result

Run once on 26 December 2026 (US Eastern time; 27 December in UTC, Coordinated Universal Time), by the plan in
[ZODIAC-PLAN.md](ZODIAC-PLAN.md). The plan was published first, in commit f214ef0 at 21:38:17 US Eastern time
(02:38:17 UTC). The go file was made 81 seconds later, and the run finished about two and a half minutes after that.

## The answer

The result is "nothing". No run met its pass mark.

None of the 48 counted runs passed the Holm mark (the many-tests correction fixed in the plan). The smallest chance
value was 0.040, about 39 times too big for the strictest mark of 0.00104. No run passed Holm while failing another
rule, and the 32 runs that the fake-page proof says could see a name were all done. By the plan's fixed rules, that
is the report "nothing".

This is not a reading of anything. No Voynich word is given a meaning here, and the test never tried to give one.

## What was run

The test asks one question: is there one shared letter-for-sign code under which the names of the zodiac signs (or
their months, or their ruling planets) fit the six open zodiac pages better than chance?

- Pages: the six open zodiac pages, f70v2, f70v1, f71r, f71v, f73r and f73v, showing five signs (the Fishes, the Ram,
  the Bull, the Scorpion and the Archer). The six panels of leaf f72 are held back and were never loaded.
- Names: the fixed lists in the plan, in eight languages (Latin, Italian, German, Occitan or Catalan, French, Spanish,
  and Hebrew and Arabic written in Latin letters).
- Writing systems (families), as in the plan: a, one sign always stands for one letter; b, the same with vowels left
  out; c, the same as a but one group of letters may share one sign.
- Words searched: "labels only", or "labels and ring text" (the labels plus the words in the rings).
- 8 languages × 3 families × 2 word sets = 48 counted runs.

A "chance value" (a p value) is the share of shuffles that did at least as well as the real pages. Small means the
real pages did unusually well. Two are given for each run:

- the main test: words are moved between the six pages (same length only), 4,000 times;
- the check: each sign is given a wrong sign's list of names, 1,000 times.

The seed was 20261227, as planned.

## Checks made before publishing

- Same code as the plan. The SHA-256 fingerprints (a fingerprint changes if even one character of a file changes) of
  `src/zodiac_real.py`, `src/zodiac_core.py`, `src/zodiac_cribs.py` and `src/loader.py` were worked out again after
  the run. All four still equal the fingerprints printed in the plan.
- Run after the plan. The go file holds 2026-12-27T02:39:38Z. The plan's commit time is 2026-12-27T02:38:17Z, so the
  run started after it. The eight part files were written between 02:39:52 and 02:42:04 UTC.
- Run once. The run script refuses to start once `results/zodiac_real.json` exists. A later attempt was refused, and
  the console log ends with that refusal.
- Count and verdict worked out again by hand. The eight part files hold 6 runs each, 48 in all, and they agree with
  the combined file run for run. Sorting the 48 main chance values from smallest up, the smallest (0.040) is already
  above its Holm mark (0.05 ÷ 48 = 0.00104), so Holm stops at the first step and no run passes. With no run passing
  Holm, the other rules (the check at most 0.05, at least 3 of 5 signs matched, enough planted power) cannot make a
  lead or a "cannot tell". Family b's 16 runs count as unable to see a name, as the plan says; the other 32 runs
  could. So the verdict is "nothing", the same as the result file.
- Every chance value equals (1 + shuffles at or above) ÷ 4,001, as the plan's formula says.

## All 48 runs

"Signs matched" is how many of the five open signs one shared code fits. Two pass marks also apply to every run: the
check must be at most 0.05, and at least 3 of 5 signs must match. They only matter for a run that first passes Holm,
and none did.

| Language | Writing system (family) | Words searched | Signs matched | Chance value, main test | Chance value, check |
|---|---|---|---|---|---|
| Latin | a. one sign, one letter | labels only | 1 of 5 | 0.962 | 0.644 |
| Latin | a. one sign, one letter | labels and ring text | 2 of 5 | 0.915 | 0.671 |
| Latin | b. vowels left out | labels only | 2 of 5 | 0.930 | 0.388 |
| Latin | b. vowels left out | labels and ring text | 3 of 5 | 0.962 | 0.566 |
| Latin | c. one merged group | labels only | 1 of 5 | 0.958 | 0.696 |
| Latin | c. one merged group | labels and ring text | 2 of 5 | 0.923 | 0.704 |
| Italian | a. one sign, one letter | labels only | 2 of 5 | 0.963 | 0.272 |
| Italian | a. one sign, one letter | labels and ring text | 2 of 5 | 1.000 | 0.535 |
| Italian | b. vowels left out | labels only | 2 of 5 | 0.992 | 0.430 |
| Italian | b. vowels left out | labels and ring text | 3 of 5 | 0.867 | 0.434 |
| Italian | c. one merged group | labels only | 2 of 5 | 0.963 | 0.291 |
| Italian | c. one merged group | labels and ring text | 2 of 5 | 1.000 | 0.568 |
| German | a. one sign, one letter | labels only | 2 of 5 | 0.220 | 0.101 |
| German | a. one sign, one letter | labels and ring text | 2 of 5 | 0.824 | 0.516 |
| German | b. vowels left out | labels only | 2 of 5 | 0.990 | 0.622 |
| German | b. vowels left out | labels and ring text | 3 of 5 | 0.996 | 0.452 |
| German | c. one merged group | labels only | 2 of 5 | 0.229 | 0.091 |
| German | c. one merged group | labels and ring text | 2 of 5 | 0.865 | 0.593 |
| Occitan or Catalan | a. one sign, one letter | labels only | 2 of 5 | 0.952 | 0.849 |
| Occitan or Catalan | a. one sign, one letter | labels and ring text | 3 of 5 | 0.334 | 0.067 |
| Occitan or Catalan | b. vowels left out | labels only | 3 of 5 | 0.147 | 0.034 |
| Occitan or Catalan | b. vowels left out | labels and ring text | 4 of 5 | 0.664 | 0.443 |
| Occitan or Catalan | c. one merged group | labels only | 2 of 5 | 0.953 | 0.913 |
| Occitan or Catalan | c. one merged group | labels and ring text | 3 of 5 | 0.329 | 0.109 |
| French | a. one sign, one letter | labels only | 1 of 5 | 0.785 | 0.820 |
| French | a. one sign, one letter | labels and ring text | 2 of 5 | 0.515 | 0.824 |
| French | b. vowels left out | labels only | 3 of 5 | 0.040 | 0.014 |
| French | b. vowels left out | labels and ring text | 3 of 5 | 0.839 | 0.382 |
| French | c. one merged group | labels only | 1 of 5 | 0.794 | 0.815 |
| French | c. one merged group | labels and ring text | 2 of 5 | 0.538 | 0.818 |
| Spanish | a. one sign, one letter | labels only | 2 of 5 | 0.835 | 0.243 |
| Spanish | a. one sign, one letter | labels and ring text | 3 of 5 | 0.675 | 0.054 |
| Spanish | b. vowels left out | labels only | 3 of 5 | 0.048 | 0.019 |
| Spanish | b. vowels left out | labels and ring text | 3 of 5 | 0.978 | 0.180 |
| Spanish | c. one merged group | labels only | 2 of 5 | 0.855 | 0.266 |
| Spanish | c. one merged group | labels and ring text | 3 of 5 | 0.668 | 0.079 |
| Hebrew | a. one sign, one letter | labels only | 1 of 5 | 1.000 | 1.000 |
| Hebrew | a. one sign, one letter | labels and ring text | 3 of 5 | 0.136 | 0.019 |
| Hebrew | b. vowels left out | labels only | 3 of 5 | 0.905 | 0.148 |
| Hebrew | b. vowels left out | labels and ring text | 4 of 5 | 0.289 | 0.047 |
| Hebrew | c. one merged group | labels only | 2 of 5 | 0.560 | 0.412 |
| Hebrew | c. one merged group | labels and ring text | 3 of 5 | 0.146 | 0.029 |
| Arabic | a. one sign, one letter | labels only | 2 of 5 | 0.205 | 0.052 |
| Arabic | a. one sign, one letter | labels and ring text | 2 of 5 | 0.495 | 0.509 |
| Arabic | b. vowels left out | labels only | 3 of 5 | 0.613 | 0.658 |
| Arabic | b. vowels left out | labels and ring text | 4 of 5 | 0.803 | 0.496 |
| Arabic | c. one merged group | labels only | 2 of 5 | 0.205 | 0.060 |
| Arabic | c. one merged group | labels and ring text | 2 of 5 | 0.505 | 0.561 |

## The closest runs

| Run | Chance value, main test | Holm mark for that step | How far off |
|---|---|---|---|
| French, vowels left out (b), labels only | 0.040 | 0.00104 (0.05 ÷ 48) | about 39 times too big |
| Spanish, vowels left out (b), labels only | 0.048 | 0.00106 (0.05 ÷ 47), if the first had passed | about 45 times too big |
| Hebrew, one sign one letter (a), labels and ring text | 0.136 | | about 130 times the first mark |
| Hebrew, one merged group (c), labels and ring text | 0.146 | | about 140 times the first mark |
| Occitan or Catalan, vowels left out (b), labels only | 0.147 | | about 140 times the first mark |

Holm stops at the first value that misses its mark, so only the first row was actually tested against a mark. The
others are shown for scale.

Two of the 48 main chance values are at or below 0.05. With 48 tries and no names at all, chance alone gives about two
or three such values (48 × 0.05 = 2.4). So two is what chance would give.

## What each writing system shows

- Family a, one sign for one letter: nothing. Its 16 runs could see a name on every page (the proof found one 76% to
  85% of the time), and the smallest chance value was 0.136. At most 3 of the 5 signs matched.
- Family c, one group of letters sharing a sign: nothing. Its 16 runs could see a name on every page (88% in the
  proof), and the smallest chance value was 0.146. At most 3 of the 5 signs matched.
- Family b, vowels left out: "cannot tell", by the plan's rule. Its proof found a planted name only 2% to 3% of the
  time, so the plan fixed in advance that it could only ever say "cannot tell", whatever it showed.

The two smallest chance values (French 0.040 and Spanish 0.048) both came from family b, labels only. That is the weak
family, and both are far from the mark. Short consonant skeletons such as "trs" fit many words, which is why the plan
gave this family no weight. In the plan's fake pages with no names, family b's check came out at or below 0.05 in
about 16% of cases (labels only), so its small check values here (0.014 and 0.019) mean little too. The three runs
with 4 of 5 signs matched are also all family b, for the same reason.

## What this rules out and what it does not

It rules out only this: a name for each sign (its name, its month or its ruling planet, in one of the eight languages
as spelled on the plan's lists) on nearly every open zodiac page, written in a simple one-sign-for-one-letter code,
possibly with one group of letters sharing a sign.

The proof's power, from the plan (how often a planted name was found, labels only and labels plus ring text):

| Writing system (family) | Names on all 6 pages | On 3 pages (half) | On 2 pages | On 1 page |
|---|---|---|---|---|
| a. One sign for one letter | 76% to 85% | 1% to 2% | 0% | 0% |
| b. The same, vowels left out | 2% to 3% | 0% | 0% to 1% | 0% |
| c. The same, one group of letters sharing a sign | 88% | 1% to 2% | 0% | 0% |

So it does not rule out:

- names on only some of the pages: names on half the pages would almost always be missed;
- a code that leaves vowels out, or any code that is not a letter-for-sign swap (a letter written as a group of signs,
  a word code, a code book);
- other spellings or other languages;
- names on the six zodiac panels of leaf f72, which are held back and were not used;
- labels that are something other than these names: numbers, star names, degree marks, women's names, or not names
  at all.

## Weak points, carried over from the plan

- Six open pages showing five signs is very little. The test can see names only if they are on nearly every page.
- The fake pages were built from plain text and from labels on other pages. Real zodiac labels may repeat words or
  patterns in ways the fakes do not.
- Power was measured only for Latin, Italian and German. For the other five languages it was not measured.
- Most names come from general knowledge, not from a downloaded list. A missing or wrong spelling lowers the power.
  The month pairing rests on published descriptions of the later hand's month names, not re-checked against the
  images.
- The test was changed twice on fake data before it was frozen (the score counts signs, not pages; and the main test
  and the check swapped roles). Both changes came before any search on a real page.
- The label-line joining, the 4-letter minimum, the length groups and the eight letter groups were choices. Other
  reasonable choices would give a slightly different test.
- The Bull's second half (f72r1) is held back, so the Bull has only one page; the Ram's two pages count as one sign.
- These open zodiac pages were used before, for the day-count tests ([CYCLES.md](CYCLES.md)). They are open, not
  fresh.

## Changes from the plan

None found. The code that ran has the same fingerprints as the plan's. The run used 48 runs, 4,000 word shuffles,
1,000 wrong-sign shuffles, seed 20261227, Holm at 0.05, and the eight languages named in the plan, one at a time.

One gap in the record, stated so nobody has to dig for it: the console log (`results/zodiac_real.out`) is missing the
six Arabic run lines. After the heading "== arabic" it goes straight to the end of the combined summary. I'm not sure
why. The Arabic numbers are in `results/zodiac_real_part_arabic.json` and in the combined file, which agree with each
other. The log is published as it is.

The plan's commit time is the time the commit was made. I did not check when it reached the public copies, so I'm not
sure it was visible online before the run started 81 seconds later. The plan's text, code and pass marks were all
fixed in that commit either way.

## What the test count becomes

48 tests on the real book, as the plan said. The tests ledger floor rises to at least about 5,456
([TESTS-LEDGER.md](TESTS-LEDGER.md)), and the run is one new row in [TRIED.csv](TRIED.csv).

## Files

- Result: [results/zodiac_real.json](results/zodiac_real.json) (the whole run and the verdict) and the eight part files
  `results/zodiac_real_part_<language>.json`. They hold only numbers, page names and settings. No sign-for-letter
  table and no matched word was ever written down.
- Console log: [results/zodiac_real.out](results/zodiac_real.out). Go file: [results/zodiac_go.txt](results/zodiac_go.txt)
  (the start time in UTC).
- Code: `src/zodiac_real.py`, `src/zodiac_core.py`, `src/zodiac_cribs.py`, `src/loader.py` (published with the plan).
- Plan and proof: [ZODIAC-PLAN.md](ZODIAC-PLAN.md).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Zodiac pages, signs and the later hand's month names: René Zandbergen's description of quire 11,
  https://www.voynich.nu/q11/index.html .
- Ruling planets: Ptolemy, Tetrabiblos, book 1 (the traditional scheme, from general knowledge).
- The fake-page proof's texts and sources are listed in [ZODIAC-PLAN.md](ZODIAC-PLAN.md).

AI wrote and ran this, and no person has checked it.
