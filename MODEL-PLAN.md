# Round 28: a map of everything we know (the graph)

*28 December 2026. This plan was changed after an outside critique, which is published in full: [MODEL-CRITIQUE.md](MODEL-CRITIQUE.md). It is a tool for asking questions. It is not evidence, and building it tests nothing.*

## The short version

- We want one place that holds what is on each page, what sits next to what, every test we ran, and what each result says about each idea.
- The form is plain tables with fixed names. Things and the links between them make a graph. A person, a program and an AI can all read it.
- No word of the manuscript is stored in it. Words come only through one door, and the door writes down every read.

## The picture

```
 5. WHAT IT MIGHT BE    ideas <---- other people's claims
                          ^
                          |  counts against, or fits
 4. THE TESTS           findings <-- runs --> plan, code, inputs, raw results
                          ^                     ^
                          |                     |  comparison texts (books, languages, made-up ciphers)
 3. THE WRITING         blocks and lines: places and kinds only, no words
                          ^
 2. THE PICTURES        drawings, and which label sits by which one      (the big gap)
                          ^
 1. THE BOOK            sheets, leaves, pages, photographs, scribes
```

## What is built and what is not

| Layer | Files | State on 28 December 2026 |
|---|---|---|
| 1 and 3, the book and the writing | [sheets](model/sheets.tsv) 58, [leaves](model/leaves.tsv) 116, [pages](model/pages.tsv) 227, [photos](model/photos.tsv) 213, [lines](model/lines.tsv) 5,385, [blocks](model/blocks.tsv) 1,997, [scribe changes](model/scribe_spans.tsv) 2, and [one card for each page](model/cards/INDEX.md) | first version, 24 checks pass. What each column means: [TABLES.md](model/TABLES.md) |
| 2, the pictures | `model/pictures/` | not started; needs its own plan (plants drawn twice) |
| 4, our tests | [findings.csv](model/findings.csv), [runs.csv](model/runs.csv), [run_files.csv](model/run_files.csv) | first version |
| 4, comparison texts | [texts.csv](model/texts.csv) | first version |
| 5, ideas | [ideas.csv](model/ideas.csv), [evidence.csv](model/evidence.csv), [open_questions.csv](model/open_questions.csv) | first version |
| 5, other people's work | [outside_sources.csv](model/outside_sources.csv), [outside_claims.csv](model/outside_claims.csv) | first version |

An older map is in [graph/](graph/README.md). It stops at 24 December. The tables in `model/` are the current ones.

## The rules, after the critique

1. **One door.** Words come only through `src/book.py`. It has no default settings, and it logs every call. A check fails if any other new script names a text file.
2. **No words on disk.** The tables hold places, kinds and counts, never a word or a sign.
3. **Layout is evidence too.** Counting words per line is a test, even though no word is read. So there are three kinds of read: a planned test (plan published first), an exploration (logged, counted apart, never a finding), and a lookup (fetching rows that a plan lists).
4. **The run record is written before the first read,** not at the end. If a run crashes, the record stays, and the run cannot quietly be done again.
5. **Picture links are made and frozen before anyone compares them with words.** Two counters work alone, from photographs with the writing blanked out.
6. **Where sources disagree, both are kept.** Every link judged by eye says who judged it and how sure they were.
7. **A made-up book goes in the same shape,** in its own folder, so a test can be proved on it with the same code.
8. **Faults are listed, not hidden.** A fault points at every run it touched.

## What we changed because of the critique

| The critique said | What we did |
|---|---|
| Thirteen tables is too many; cut the signs table, the words table and the general links table | Cut |
| Tables of words on disk would be a second, unlogged door to the text | No words are stored; one door |
| Do not trace every old run | Partly followed. A script made a first pass over all 379 tries in minutes, so it is kept, with a column that says how sure each link is. Nobody will dig through the uncertain ones unless a finding rests on them |
| Do not make new idea and finding tables; one exists in `graph/` | Not followed. The old map stops at 24 December and does not know the later corrections. The new tables take its place |
| Seven scripts read the outside word-position file directly, not two | A search found 32 scripts that name a text file directly. They are on a [written list](tests/one_door_old.txt) and must use the door before any new use |

## The lock, after the outside review

The review found 16 faults in the door and the run recorder ([GRAPH-REVIEW-2026-12-28.md](GRAPH-REVIEW-2026-12-28.md), section 9). All 16 were real and were fixed the same day:

- A test can read the real book only as a real run of a published plan with its own plan id, and only once.
- [runs/old_runs.json](runs/old_runs.json) blocks 25 older plans from being run again. Only 41 of the 116 old runs could be matched to a plan. The other 75 are listed there.
- Every read needs an open run started by a saved script. The [run records](runs/) and the [read log](logs/reads.log) are now public. Each log line is chained to the one before, so a removed line shows.
- Words per line are no longer in `lines.tsv`. Any count made on `lines.tsv` or `blocks.tsv` is a test and needs a published plan.

What can still be got round:

- opening the text files by hand, or editing the door's own code;
- an old script on the [written list](tests/one_door_old.txt) (164 entries) still uses the old loader;
- a plan reworded under a new id only gives a warning;
- somebody could rebuild the whole log chain.

Other things to know:

- While the door was being built, the text files were read twice without a log line, once to count format marks and once to check the columns of the outside word-position file. Nothing was measured.
- The loader keeps four more facts for each line. Every older field is unchanged (checked in 24 combinations), but its fingerprint is new, so an old frozen script that checks it will refuse to run. The older loader is in this repository's history.
- For 15 photographs we do not yet know which fold-out panel they show.

## The rounds after this one

1. **Round 29, the fake book test:** do other people's made-up Voynich books pass our own checks? Done: four of five habits, yes ([ROUND29-RESULT.md](ROUND29-RESULT.md)).
2. **Round 30, far word pairs:** the same two words side by side, far apart, planned again as a one-sided test. Done: cannot tell ([ROUND30-RESULT.md](ROUND30-RESULT.md)).
3. **Round 31, plants drawn twice:** does the small plant's label turn up on the big plant's page? Others have tried this three times and found nothing. It is now the second road in [PATH.md](PATH.md).
4. **Round 32, real ciphers:** does a cipher that can be read back have the line habit too? This is the half Round 29 could not ask. Done: cannot tell ([ROUND32-RESULT.md](ROUND32-RESULT.md)).
5. **Round 33, the path:** 13 AI models read the graph. What comes next is now in [PATH.md](PATH.md).

Beside these: the panel of 13 AI models uses the map, with the counts from [HUMAN-EYES.md](HUMAN-EYES.md), and a person checks paragraph ends against the photographs ([EYECHECK.md](EYECHECK.md)).

AI wrote this plan, and no person has checked it.
