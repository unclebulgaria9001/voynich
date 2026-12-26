This test has now been run once. Result: nothing. See [CRIB-RESULT.md](CRIB-RESULT.md).

# The plant-name test: plan, proof on a planted herbal, and fixed pass marks

Round 12, item 3. Plan published 26 December 2026.

**This is a plan. The test has NOT been run on the manuscript.** The code that will run it is written and frozen, and
the exact command is given below. This page is made public first, with a commit time, so that anyone can check later
that the pass marks were not moved after the result was seen.

## The answer

We built a test that asks one question: do the plant names that people have proposed for each herbal page fit the
words on those pages better than the same name lists dealt to the wrong pages?

We proved it on a planted herbal: 100 entries of a public-domain English herbal (see "Sources and credit"),
enciphered five different ways, with noisy name lists like the real ones.

- It sees through a simple letter-for-letter cipher and a cipher with several signs per letter (a "homophonic"
  cipher). With the right name on 30% of the lists it finds the planted names 69% to 100% of the time.
- It goes blind when the lists are mostly wrong. With the right name on only 10% of lists it finds them about a
  third of the time at best. At 5% it finds almost nothing.
- It cannot see through a verbose cipher (each letter written as a group of signs), and only partly through a word
  code (each word swapped for a made-up word), and then only when 40% or more of the lists are right.
- It almost never fires when there is nothing to find. On 500 planted cases with no real link between names and
  pages it called "a lead" 4 times (0.8%), and no single test family did so more than 0.4% of the time.

So a "nothing" from the real run would rule out only the simple ciphers, and only if the proposed names are right
fairly often. It would not rule out a verbose cipher or a word code.

## What happens next

- This plan is published before anything is run on the manuscript.
- Then the one command below is run, once. It writes `results\crib_real.json`. It refuses to run a second time.
- The result is read with the fixed rules in "The three possible reports". No meaning may be claimed for any word,
  whatever happens.

## The frozen command

Run once, from the project folder:

```
python -I src/crib_real.py
```

Or the same plan in seven smaller runs, in any order; the last one to finish writes the file:

```
python -I src/crib_real.py --part cheap
python -I src/crib_real.py --part table_main_latin
python -I src/crib_real.py --part table_main_italian
python -I src/crib_real.py --part table_main_german
python -I src/crib_real.py --part table_secondary_latin
python -I src/crib_real.py --part table_secondary_italian
python -I src/crib_real.py --part table_secondary_german
```

It writes `results\crib_real.json`. When this plan was published, that file did not exist and the command had not
been run.

## The fixed pass marks

- Tests 1 to 4 (length, repeat shape, pairs, recurrence): a run passes if its p (the share of shuffles that do at
  least as well as the real pairing) is at most 0.01 ÷ 18 = 0.00056. Each family has 18 runs on the manuscript
  (3 units × 3 languages × 2 sets), so this holds false alarms to at most 1 in 100 per family. On the planted nulls,
  the mark that would have given exactly 1 in 100 was 0.0011 to 0.0019 (6 runs per case), so the fixed mark is
  stricter.
- The check: a pass from tests 1 to 4 counts only if the random middle word of the same run has p above 0.05.
- Test 5 (one table): a run passes if its p is at most 0.01 ÷ 6 = 0.0017 (3 languages × 2 sets). With 2,000 or 600
  shuffles this means the real pairing must beat every shuffle, or all but 2 or 3 on the main set.
- Shuffles: 10,000 for tests 1 to 4; 2,000 (main set) and 600 (secondary set) for the one-table test. Fixed seed
  20261226.
- With five families each held to 1 in 100, the chance that "a lead" is called by chance alone is at most about 5 in
  100.

## The three possible reports

The result will be one of three words. Each has a fixed meaning.

"A lead": at least one counted run meets its pass mark (and, for tests 1 to 4, its random-middle-word check stays
above 0.05). It would mean that the plant names line up with the pages' first words more than chance would give. It
would **not** mean that anything is read. No word would be given a meaning.

"Nothing": no pass mark is met and the runs could be done. Given the planted proof, this rules out only what the test
can see: a plain or homophonic letter-for-sign system, in the languages tried (Latin, Italian, German), with the right
name on roughly 30 to 40% or more of pages. It cannot rule out verbose ciphers or word codes, another language, or a
case where the proposed names are mostly wrong.

"Cannot tell": a run fails or cannot be done (no main-set run is possible, or a part stops with an error so no result
file is written), or the control misbehaves (a run reaches the pass mark while its random-middle-word check also
fires, at p 0.05 or less). A run with fewer than 10 pages counts as not possible.

## What the test looks at (the "units")

For each open herbal page the test takes a few single words, called units:

- first: the first word of the first paragraph, as written.
- first, tall sign removed: the same word with its first sign taken off if that sign is an opening tall sign (the
  "gallows" signs t, k, p, f and their combined forms cth, ckh, cph, cfh; see `OPENER.md`).
- most page-unique word: the word that is common on this page and rare in the rest of the book (count on the page
  times the log of how few pages have it; the first word is left out).
- random middle word (a check, never counted as evidence): a word picked at random from the middle half of the page,
  seeded by the page name. If this ever "passes", something other than a name is making the match.

On the manuscript there are 97 open herbal pages. How many have names: see the table under "Sets and languages".

## The five tests

None of the first four needs a sign-to-letter table.

| Test | What it asks |
|---|---|
| 1. Length | Are long names on pages whose word is long? (rank correlation, which compares the order of the lengths, not their size; a list's length is the middle length of its names, so no picking) |
| 2. Repeat shape | Does the pattern of repeated letters in a name (like the two a's in "alkanet") match the pattern of repeated signs in the word? Best name on the list is scored |
| 3. Pairs | Pages whose lists share a plant group (genus) or a name start (first three letters): are their words more alike than other pairs? |
| 4. Recurrence | Does a page's word turn up more often on pages whose lists share a plant than on other pages? |
| 5. One table | Fit one sign-to-letter table for the whole book on half the pages, freeze it, and score the other half: how close is each word to the best name on its list? |

The one-table test is allowed some freedom, with a cap. Only the 20 commonest signs of the training words get a
letter. Each of them may stand for one letter or for nothing, and every other sign never matches. The fit has a fixed
budget: 2 random starts, at most 5 passes over the signs.

The chance test is the same for all five. The name lists are dealt to the wrong pages, keeping each list whole, and
the whole test is redone each time. That includes picking the best name on each list and, for test 5, fitting a new
table from scratch. The result is the share of shuffles that do at least as well as the real pairing.

## Sets and languages

Main set: pages where unrelated sources agree on the species (from `results\plants_agreement.json`), using only the
agreed plant's names.

Secondary set: every open herbal page, with every proposed plant whose source did not reject it.

Three languages, each its own counted test:

- Latin: the scientific name plus the medieval or pharmacy Latin names in `names.tsv`.
- Italian: the Italian names in `names.tsv`.
- German: the German names in `names.tsv`.

Each name is matched in two forms: its first word, and the whole name run together. Accents are dropped.

This run uses the published plant names only. The plant names suggested by AI models (`PLANTS-AI.md`) are **not
used**. Any later run with them would be declared separately, before it is run, as a secondary and weaker test.

Counts on the manuscript (counted only, nothing tested):

| Set | Language | Pages with names | Names |
|---|---|---|---|
| Main | Latin | 18 | 67 |
| Main | Italian | 17 | 28 |
| Main | German | 17 | 26 |
| Secondary | Latin | 94 | 854 |
| Secondary | Italian | 79 | 262 |
| Secondary | German | 79 | 281 |

Of the 24 agreed pages, 6 drop out of the main set: they are held back, are not herbal pages (f99r), or have a page
name that is unclear in the transliteration (f95r exists only as f95r1 and f95r2).

## The planted herbal

The plain text is a public-domain English herbal (Project Gutenberg #49513; see "Sources and credit"). We took 100
entries spread through the book. Each "page" is the plant's name followed by its entry, cut to 120 to 220 words.

Ciphers:

1. Substitution: each letter always becomes the same sign.
2. Homophonic: each letter becomes one of several signs (common letters get more), picked at random.
3. Verbose, spaces kept: each letter becomes one of 3 groups of 1 to 3 signs.
4. Verbose, spaces re-cut: the same, but each written word holds only 1 or 2 letters, like the project's own verbose
   cipher (`src\verbose_make.py`).
5. Word code: each different word becomes a made-up word. Here letter tests must fail and only recurrence can work.

Each ran with and without a made-up opening sign on each page's first word.

Name lists were made noisy like the real ones:

- 1 to 8 names per page.
- The right name is on only some of the lists (5%, 10%, 20%, 30%, 40% or 60%).
- The wrong names are other plants from the same herbal: half are plants the entry itself mentions, half any plant
  in the book.
- 30% of names get a spelling change, and a Latin, Italian or German name from `names.tsv` is mixed in where one can
  be linked.
- A planted main set of 24 pages has one name each.

Nulls (cases with nothing to find):

- the same lists dealt to the wrong pages;
- the plant's name taken out of its own entry;
- made-up gibberish (a copy-and-change text) with the real lists attached.

Altogether there were 960 planted cases and 500 null cases for tests 1 to 4, and 37 cases for test 5.

## What the planted proof shows (the power table)

How often the test finds the planted names. These are tests 1 to 4 together, with the opening sign added. A case
counts if any test passes the fixed mark in either set and the random-word check stays clean. There were 16 cases per
cell.

| Cipher | Right name on 5% of lists | 10% | 20% | 30% | 40% | 60% | Test that does it |
|---|---|---|---|---|---|---|---|
| Substitution | 0% | 31% | 75% | 100% | 100% | 100% | repeat shape |
| Homophonic | 0% | 0% | 38% | 69% | 100% | 100% | repeat shape |
| Verbose, spaces kept | 0% | 0% | 0% | 0% | 12% | 50% | length only |
| Verbose, spaces re-cut | 0% | 0% | 0% | 0% | 0% | 6% | none |
| Word code | 0% | 0% | 12% | 12% | 38% | 56% | recurrence |

Without the opening sign the numbers are about the same, and a bit higher for substitution at 10% to 20% (44%, 94%).

The one-table test, with 3 cases per cipher (right name on 30% of lists unless the row says otherwise). Each entry is
how often the real pairing scored at least 2.94 spreads (standard deviations) above the shuffles, the same strictness
as the pass mark:

| Cipher | Main set (24 pages) | Secondary set (100 pages) |
|---|---|---|
| Substitution, right name on 10% | 0 of 3 | 2 of 3 |
| Substitution, 30% | 2 of 3 | 3 of 3 |
| Substitution, 60% | 3 of 3 | 3 of 3 |
| Homophonic | 1 of 3 | 3 of 3 |
| Verbose (both kinds) | 0 of 3 | 0 of 3 |
| Word code | 0 of 3 | 0 of 3 |

How often it fires on the nulls (tests 1 to 4, "a lead" level). Overall: 4 false alarms in 500 null cases, a
false-alarm rate of 0.8%.

| Null | Cases | False alarms |
|---|---|---|
| Gibberish with real lists | 100 | 0 |
| Lists dealt to wrong pages | 200 | 3 (1 homophonic, 2 verbose re-cut) |
| Name taken out of the text | 200 | 1 (word code, recurrence) |

By family, the share of null cases where any of the 6 runs reached the pass mark was: length 0.2%, repeat shape 0.4%,
pairs 0.2%, recurrence 0.2%. All are under the 1-in-100 limit.

For the one-table test on 16 null cases, the secondary set never reached 2.94 spreads. The main set did once (4.4
spreads, word code with the name removed). This rough check is shaky on 12 test pages. The real run uses exact
shuffle counts instead, but this one case is a warning (see "Weak points").

## Which units and tests do the work

- The first word with the tall sign removed does most of the work. With an opening sign on the page, the raw first
  word finds the names much less often (63% against 100% for substitution at 30%), because the extra sign hides the
  shape.
- The most page-unique word helps a little at high shares; it fired on its own once on a "name removed" null (p not
  at the pass mark).
- The random middle word never passed, in any planted case or null.
- The pairs test is close to useless here (at most 6%). It is kept because it was declared, but expect nothing from
  it.
- The length test needs many right names (50% to 94% power only at 60%). It is the only one that ever saw the verbose
  cipher with spaces kept.

## Weak points

- The one-table test was checked only lightly: few cases and few shuffles (200 on the main set, 30 on the secondary
  set, judged by spreads above the shuffle average), because each fit is slow. It gave one false alarm in 16 null
  cases on the small main set, which is more than the 1 in 100 aimed for. I'm not sure whether that is chance or a
  weakness of a 12-page test half. The exact shuffle count in the real run guards against the rough check, not
  against that weakness.
- The real main set is smaller than the planted one: only 17 or 18 agreed pages are usable, against 24 in the proof.
  So its power will be lower than the main-set figures above.
- Most period names in `names.tsv` come from general knowledge and are marked unsourced. Wrong names lower the share
  of right lists, and the proof shows how fast that blinds the test.
- The planted proof is in English with English name lists. On the manuscript the language is unknown, which is why
  three languages are run. If the text's language is none of them, the test cannot see the names.
- The wrong names in the planted lists are half plants the entry mentions. This helps the recurrence test. The real
  lists may not have that link.
- The secondary Latin one-table run on the manuscript may be slow (854 names). I'm not sure of its time; it could take
  20 minutes or more. That is why the command can be split into parts.
- All shuffles keep each list whole. Pages showing the same plant (f17v, f96v and f99r) are not independent.
- The time to run each piece was measured only on planted data, never on the manuscript.
- The secondary set is not fully rebuildable from the public files. The script decides "the source rejected this
  plant" from the sources' own wording (the `source_confidence` column), which is kept private (see
  `data/plants/README.md`). The public `rejected_by_source` column was made separately and differs on 60 of 916 rows,
  so a rerun from the public copy would need a small change to the script and would not give exactly the same
  secondary set. The main set, the names and the planted proof are fully public.

## What will be run on the manuscript, fixed in advance

- Units: first word of the first paragraph; the same with an opening tall sign (t, k, p, f, cth, ckh, cph, cfh)
  removed; the most page-unique word. Check unit: a random middle word, seeded by page name.
- Sets: main = agreed-species pages (open herbal pages only), agreed species only; secondary = all open herbal pages,
  all candidates their source did not reject. Published plant names only; no AI-suggested names.
- Languages: Latin (scientific name plus period Latin), Italian, German, from `names.tsv`. Each is a separate,
  counted test.
- Tests: length, repeat shape, pairs, recurrence (each on 3 units × 3 languages × 2 sets = 18 runs); one table
  (first word with the tall sign removed only, 3 languages × 2 sets = 6 runs).
- Shuffles: 10,000 for tests 1 to 4; 2,000 (main set) and 600 (secondary set) for the one-table test. Each shuffle
  redoes the best-name pick and the whole table fit. Fixed seed 20261226.
- Pass marks: 0.00056 for tests 1 to 4, and 0.0017 for the one-table test. This is the 0.01 limit divided by the
  number of runs in each family (a Bonferroni correction). A pass from tests 1 to 4 also needs the check unit's p in
  the same run to be above 0.05. A run with fewer than 10 pages is "cannot tell".
- "A lead": at least one counted run passes.
- "Cannot tell": no run passes, but a run reached the mark while its check unit also fired, or no main-set run could
  be done, or a run fails.
- "Nothing": no run passes and the runs could be done. This rules out only what the planted proof could see: a plain
  or homophonic letter-for-sign system in the languages tried, with the right name on roughly 30 to 40% or more of
  pages. It does not rule out a verbose cipher, a word code, or another language.
- No meaning will be claimed for any word, even if a test passes. A pass would only say that the pairing of name
  lists and pages beats chance.

## Files

- Code: `src\crib_core.py` (all fixed choices and the tests), `src\crib_plant.py` (planted herbal),
  `src\crib_planted_run.py` and `src\crib_planted_summary.py` (the proof), `src\crib_real.py` (the real run).
- Results: `results\crib_planted.json` (summary) and `results\crib_planted_cheap_*.json`,
  `results\crib_planted_table_*.json` (every case).
- Inputs, all already public in this repository: `data\transliteration\ZL3b-n.txt` (typed text, read through
  `src\loader.py`), `data\plants\names.tsv`, `data\plants\candidates.tsv` (public copy; see the last weak point),
  `results\plants_agreement.json`, `src\plants_merge.py`, and the planted herbal's plain text
  `data\lists_raw\pg49513.txt`.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Planted herbal: Nicholas Culpeper, The Complete Herbal (first published in the 1600s; the 1850 printing, as listed
  in `SOURCES.md`), Project Gutenberg eBook #49513, released 24 July 2015 (public domain),
  https://www.gutenberg.org/ebooks/49513 .
- Plant proposals and period names: the sources listed in `PLANTS-SOURCES.md` and `data/plants/README.md`.
- The test design follows the panel's answers in `ROUND12.md`. The opening tall signs are from `OPENER.md`.
- The verbose cipher follows the project's `src\verbose_make.py`, itself built from public summaries of the Naibbe
  cipher.
- The gibberish null is a simple copy-and-change text, in the spirit of T. Timm and A. Schinner's generator (see
  `SOURCES.md`).

AI wrote and ran this, and no person has checked it.
