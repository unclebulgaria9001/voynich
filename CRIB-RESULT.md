# The plant-name test: the result

Round 12, item 3. Run once on 26 December 2026, by the plan in [CRIB-PLAN.md](CRIB-PLAN.md), which was published
first (commit dcb4249, 26 December 2026, 13:31 US Eastern time). The run finished at about 14:00 the same day.

## The answer

The result is "nothing". No run met its pass mark.

None of the 78 counted runs passed. No run had to be set aside because its check also fired, and every run could be
done. By the fixed rules in the plan, that is the report "nothing".

This is not a reading of anything. No Voynich word is given a meaning here, and the test never tried to give one.

## What was run

The test asks one question: do the plant names that people have proposed for each herbal page fit the words on those
pages better than the same name lists dealt to the wrong pages?

Pages in each run:

| Set | Latin names | Italian names | German names |
|---|---|---|---|
| Main (pages where unrelated sources agree on the plant) | 18 | 17 | 17 |
| Secondary (every open herbal page with a proposed plant its source did not reject) | 94 | 79 | 79 |

Six of the agreed pages were left out of the main set: f6v, f32r, f47r, f95r, f95v and f99r. The result file lists
them but does not say why. The plan gives the reasons: they are held back, are not herbal pages (f99r), or have a page
name that is unclear in the typed text (f95r exists only as two parts).

The words tried on each page:

- the first word of the first paragraph;
- the same word with the tall opening sign removed (the "gallows" signs, see [OPENER.md](OPENER.md));
- the word most typical of that page (common on it, rare elsewhere);
- a random word from the middle of the page, as a check. It is never counted as evidence. If it ever "passed", something
  other than a name would be making the match.

The five tests (families):

| Test | What it asks |
|---|---|
| Length | Are long names on pages whose word is long? |
| Repeat shape | Does the pattern of repeated letters in a name match the pattern of repeated signs in the word? |
| Pairs | Pages whose lists share a plant group or a name start: are their words more alike than other pairs? |
| Recurrence | Does a page's word turn up more often on pages whose lists share a plant? |
| One table | Fit one sign-to-letter table on half the pages, freeze it, and score the other half |

The first four tests ran on 3 words × 3 languages × 2 sets = 18 runs each, with 10,000 shuffles. The one-table test
ran on the first word with the tall sign removed only, 3 languages × 2 sets = 6 runs, with 2,000 shuffles (main set)
or 600 (secondary set). That is 4 × 18 + 6 = 78 counted runs. The seed was 20261226.

A "chance value" below is the share of shuffles that did at least as well as the real pairing (a p value). Small
means the real pairing did unusually well.

## The smallest chance values

The pass marks were fixed in advance: 0.00056 for the first four tests (0.01 divided by 18) and 0.0017 for the
one-table test (0.01 divided by 6). This is a Bonferroni rule (the limit divided by the number of runs in each family).

The ten smallest values, from the 78 counted runs and the 24 check-word values together:

| Rank | Run: set, language, word tried, test | Chance value | Pass mark | Counted or check |
|---|---|---|---|---|
| 1 | Main, German, first word without the tall sign, one table | 0.0170 | 0.0017 | Counted |
| 2 | Secondary, Italian, first word without the tall sign, length | 0.0173 | 0.00056 | Counted |
| 3 | Secondary, German, random middle word, length | 0.0182 | none (check only) | Check |
| 4 | Secondary, Latin, most typical word, recurrence | 0.0224 | 0.00056 | Counted |
| 5 | Secondary, Italian, first word, length | 0.0233 | 0.00056 | Counted |
| 6 | Secondary, German, most typical word, recurrence | 0.0255 | 0.00056 | Counted |
| 7 | Secondary, Italian, most typical word, recurrence | 0.0255 | 0.00056 | Counted |
| 8 | Secondary, German, most typical word, pairs | 0.0412 | 0.00056 | Counted |
| 9 | Secondary, Italian, most typical word, pairs | 0.0503 | 0.00056 | Counted |
| 10 | Main, Italian, most typical word, pairs | 0.0609 | 0.00056 | Counted |

The closest any run came was the one-table test on the main set with German names: 0.017, ten times its mark of
0.0017. The best of the first four tests, 0.0173, is about 30 times its mark of 0.00056.

One of the ten (rank 3) is the check word, not a counted run.

## How many small values chance alone would give

A simple sum, which treats the 78 runs as if they were unrelated to each other:

| Chance value at or below | Expected by chance alone (78 × the value) | Seen |
|---|---|---|
| 0.01 | 0.8 | 0 |
| 0.02 | 1.6 | 2 |
| 0.05 | 3.9 | 7 |
| 0.10 | 7.8 | 10 |

The runs are not unrelated. The first word and the same word without the tall sign are often the same word, and the
three languages test the same page words against overlapping lists. So small values come in clumps: three of the seven
under 0.05 are the recurrence test on the same "most typical" words, in each language. I'm not sure how much of the gap
at 0.05 that clumping explains. The plan does not count small values that miss the pass mark, and none came within ten
times of it.

## The check word did not misbehave

The random middle word gave 24 values (4 tests × 3 languages × 2 sets). One was at or below 0.05 (secondary set,
German, length, 0.018). Chance alone would give about 1 (24 × 0.05 = 1.2).

By the plan, the check matters only when a counted run reaches its pass mark in the same run. No run did, so the rule
for "cannot tell" was not triggered. The one-table test has no check word, by design.

## What this rules out and what it does not

In line with the reading fixed in the plan, this rules out only this: that the first words of the plant pages are the
plant's name written in a plain letter-for-sign system, or one with several signs per letter (a "homophonic" cipher),
in Latin, Italian or German, with the right name on the proposed lists for roughly 30 to 40% of pages or more.

It does not rule out:

- a verbose cipher (each letter written as a group of signs) or a word code (each word swapped for a made-up word);
- another language;
- names written somewhere other than the first word (the most typical word was also tried, but the proof showed it
  adds little);
- a case where the proposed names are mostly wrong;
- a text with no plant names in it at all.

The planted proof showed the test barely sees verbose ciphers or word codes. These are the rows from the power table
in [CRIB-PLAN.md](CRIB-PLAN.md) (how often the first four tests found the planted names):

| Cipher | Right name on 5% of lists | 10% | 20% | 30% | 40% | 60% | Test that does it |
|---|---|---|---|---|---|---|---|
| Verbose, spaces kept | 0% | 0% | 0% | 0% | 12% | 50% | length only |
| Verbose, spaces re-cut | 0% | 0% | 0% | 0% | 0% | 6% | none |
| Word code | 0% | 0% | 12% | 12% | 38% | 56% | recurrence |

And from the one-table proof:

| Cipher | Main set (24 pages) | Secondary set (100 pages) |
|---|---|---|
| Verbose (both kinds) | 0 of 3 | 0 of 3 |
| Word code | 0 of 3 | 0 of 3 |

## Weak points, carried over from the plan

- Few agreed pages. The real main set has 17 or 18 usable pages, against 24 in the planted proof, so its power is lower
  than the proof's main-set figures.
- Most period names are unsourced. Most of the medieval and local names in `data/plants/names.tsv` come from general
  knowledge. Wrong names lower the share of right lists, and the proof shows how fast that blinds the test.
- The one-table test was checked only lightly in the proof: few cases and few shuffles, and one false alarm in 16
  no-link cases on the small main set.
- The secondary set cannot be rebuilt exactly from the public files. The script decides "the source rejected this
  plant" from a private column holding the sources' own wording. The public `rejected_by_source` column was made
  separately and differs on 60 of 916 rows. The main set, the names and the planted proof are fully public.
- Published plant names only. The plant names suggested by AI models ([PLANTS-AI.md](PLANTS-AI.md)) were not used.
- The proof is in English with English name lists; the manuscript's language, if any, is unknown.

## Changes from the plan

None found in what was run. The result file matches the plan on every setting we could check:

- shuffles: 10,000 for the first four tests, 2,000 and 600 for the one-table test (each table run reports the full
  count done);
- runs: 78 counted (4 families of 18, plus 6), as planned;
- parts: the seven parts named in the plan, all present;
- pass marks: 0.00056 and 0.0017, as planned; seed 20261226;
- pages per run: 18, 17, 17, 94, 79 and 79, the same as the plan's count table.

The code that ran (`src/crib_core.py` and `src/crib_real.py`) was last changed at 12:03 that day and is the same, byte
for byte, as the copy published with the plan.

One timing point, stated so nobody has to dig for it: the first part's file (`crib_real_part_cheap.json`, the first
four tests) was written at 13:31:53, 42 seconds after the plan's commit time of 13:31:11. No log of the start time was
kept, so I'm not sure whether that part started a little before or after the commit. The plan's text, code and pass
marks were all fixed before the commit either way.

## What happens next

- A second plant-name run, adding the names suggested by AI models, may follow. If it does, it will be declared
  separately and in advance, and it counts as a weaker test, because a model naming a plant is a guess from a drawing
  and the models may remember the published names.
- The dictionary-match test from round 12 stays parked.

## Files

- Result: [results/crib_real.json](results/crib_real.json) (the whole run and the reading) and the seven part files
  `results/crib_real_part_*.json`. These were checked before publishing for any text from the private wording column;
  they hold only numbers, page names and test names, so nothing was removed.
- Code: `src/crib_core.py`, `src/crib_real.py` (published with the plan).
- Plan and proof: [CRIB-PLAN.md](CRIB-PLAN.md).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Planted herbal (used in the proof): Nicholas Culpeper, The Complete Herbal (first published in the 1600s; the 1850
  printing, as listed in `SOURCES.md`), Project Gutenberg eBook #49513, released 24 July 2015 (public domain),
  https://www.gutenberg.org/ebooks/49513 .
- Plant proposals and period names: the sources listed in `PLANTS-SOURCES.md` and `data/plants/README.md`.
- The test design follows the panel's answers in `ROUND12.md`. The opening tall signs are from `OPENER.md`.
- The verbose cipher in the proof follows the project's `src\verbose_make.py`, itself built from public summaries of
  the Naibbe cipher.
- The gibberish null in the proof is a simple copy-and-change text, in the spirit of T. Timm and A. Schinner's
  generator (see `SOURCES.md`).

AI wrote and ran this, and no person has checked it.
