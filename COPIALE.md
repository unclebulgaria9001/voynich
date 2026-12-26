# Testing the workflow on a real cipher with a known answer: the Copiale cipher

26 December 2026. Critics said this project's workflow had never been shown to work on a real historical cipher
whose answer is known. This page runs it on one: the Copiale cipher, an 18th-century German manuscript of about
75,000 signs, solved in 2011 by a team of three researchers (see "Sources and credit").

## The short answer

The workflow as it existed did not identify Copiale. A solving step written for this test did read it, but by the
workflow's own pass mark that reading counts only as "partly read".

- The workflow as it existed said only "cannot tell". Its decision steps had no path for a text with many signs and
  no word breaks.
- A small kind-of-text check written for this test called it "plain German with the spaces removed", at low
  confidence. That is wrong. Copiale is a homophonic cipher (several signs for each common letter).
- A new solving step written for this test (a search that keeps changing the key while the decoded text looks more
  like German) read it as German. The best of three seeds was picked by its score alone, without the answer. On the
  held-back quarter of pages, which the search never saw, it got 91% of characters right (chance: about 10%).
- One seed in three failed outright, and one did only partly. A single run could easily have missed.
- By the workflow's own pass mark it counts as "partly read": 45% of its words were found in the German word list,
  and the mark is 50%. The word list comes from a German book of 1464, and 18th-century spelling is different.

On the Voynich comparison: Copiale shows none of the Voynich's extra order (an easy-to-guess next sign, lines that
stand alone, words that copy recent words). So "the Voynich does not behave like a homophonic cipher" holds up. This
test says nothing about verbose ciphers (each letter written as two or three signs), which can look more like the
Voynich.

One cipher is one test. It shows a solving step can work on a real cipher. It does not show how often it works.

## Limits to keep in mind

- The test-writer knew the outline of the answer from the brief: a homophonic German cipher with hidden spaces.
  Letting the search treat "word space" as one more letter may have been shaped by that.
- The "true" key used for scoring is this project's own alignment of cipher lines with the German lines, not the
  solvers' key table.
- Umlauts were counted as plain letters (a-umlaut as "a"), which makes the scores a little kinder.
- The transcription file starts with header lines that name what the word signs mean. They were seen while checking
  the file's layout, but no script used them.

## What was done, in order

The order was fixed in the task and kept: blind pass, then the attempt, then the answer opened, then the Voynich
comparison. The answer file was opened only after the predictions and the attempt's own verdict were saved with a
time on them.

| Step | Script | Output |
|---|---|---|
| Intake: format the cipher, hold back 25% of pages | `src/copiale_load.py` | `data/copiale/copiale.txt`, `data/any/copiale.split.json` (not published; rebuilt from the fetched files) |
| 1. Blind pass | `src/copiale_blind.py` | `results/copiale_predictions.json` (dated 2026-12-26) |
| 2. Attempt (3 seeds and 1 null run) | `src/copiale_attempt.py` | `results/copiale_attempt_*.json`, `results/copiale_attempt_verdict.json` (12:47) |
| 3. Unseal and score | `src/copiale_unseal.py` | `results/copiale_unseal.json` (12:54) |
| 4. Same tests on the Voynich | `src/copiale_compare.py` | `results/copiale_compare.json` |

### Intake

The solvers' transcription types each sign as a short code ("lam", "x.", "three", ":"), with spaces between signs and
no word breaks at all. Each written line was kept as one unit, the signs as transcribed (capital letters counted as
their own signs), and the catch words at the foot of a page (a repeat of the next page's first word) were dropped.

26 of the 105 pages were held back (seed 2011). The blind pass used the "explore" half only: 39 pages, about 27,600
signs. The attempt used all open pages (79 pages, about 56,000 signs). Neither touched the held-back pages.

One leak to admit: the transcription file starts with a few comment lines that name what the word signs mean. I saw
those lines while checking the file's layout. No script used them.

## 1. The blind pass: what the workflow said

| Question | What the workflow said | Right? |
|---|---|---|
| Random? | No. The signs carry 1.06 bits of order, far above the random mark of 0.16 | Right |
| Plain language? | No (words cannot be looked up: there are no word breaks) | Right |
| Simple substitution (one sign, one letter)? | Not tried: 118 different signs, too many for one sign per letter | Right: it is not a simple substitution |
| How many signs? | 118 different signs on the explore half; 77 cover 99% of the text. "A syllabary or an alphabet with extra signs" | Fair. The solvers describe about 90 signs |
| How uneven are the sign counts (h1, entropy of single signs)? | 6.03 bits (German letters: about 4.0) | A measurement |
| How predictable is the next sign (h2)? | 4.71 bits, spaces left out. The five comparison languages: 3.3 to 3.8 | A measurement: the next sign is harder to guess than in any language |
| Word length and spacing | No word breaks, so no word lengths. Lines average 42 signs | Right that spaces were hidden, but the workflow did not find them |
| Repeating key? | No. The period scan's best ratio is 1.003 (repeating-key controls: 1.58 to 1.98) | Right |
| Letters moved (transposition)? | No sign of it: the column scan gained nothing | Right |
| Kind, from the existing decision steps | "Cannot tell" (stopped at the structure step) | Not wrong, not useful |
| Kind, from the nearest planted control (built for this test) | Nearest: plain German with spaces removed. Then homophonic (spaces as a letter), homophonic (spaces dropped), verbose, random | Wrong |
| Best single verdict | "Plain German, spaces removed", low confidence | Wrong |

The planted controls were German text from the comparison shelf, cut to the same length and line width, in six
forms: plain, simple substitution, two homophonic forms, a verbose cipher (each letter written as 1 to 3 signs) and
random signs. The nearest form was taken on five numbers: signs covering 99%, how flat the sign counts are, h2,
order, and the share of very rare signs.

Why it went wrong, found after the fact:

- Copiale has a long tail of rare signs (29% of its different signs make up under 0.05% of the text each). These are
  mostly word signs and oddities. The workflow's "how flat are the counts" pointer multiplies by every sign, so the
  rare tail made Copiale look as uneven as a plain language (2.13) instead of flat like a homophonic cipher (about
  1.07). Counted over the 77 common signs, the figure is 1.39, between the two.
- The rule gave every number the same weight, so 77 signs against German's 21 counted for little.
- There was no code-book control (a cipher with signs for whole words), though the skill names that kind. The
  workflow's own earlier controls show code-book ciphers have very uneven counts (3.3 to 4.6), close to what Copiale
  showed. That was a gap in the planted set.

## 2. The attempt: a bounded hill climb, without the answer

Method (all in `src/copiale_attempt.py`):

- Each sign may stand for any of 27 symbols: the 26 letters or a word space. Several signs may share a letter.
  The space was allowed because the transcription had no word breaks: if the writer hid spaces among the signs, the
  search can find them. If they were dropped, it is free not to use it.
- The key is scored by how German the decoded text looks, letter by letter (how likely each letter is after the
  three before it). The German model was built from Endres Tucher's building-works book (Nuremberg, from 1464), the
  only German text already in the project. Nothing was downloaded for it.
- The search changes one sign at a time, sometimes accepting a worse key early on so it does not get stuck
  (simulated annealing). Budget: 1,000,000 steps per seed, the same for every seed, about 4 minutes each.
- Null run: the same search on the same signs shuffled into random order.

| Run | Score (higher is better) | Words of 3+ letters found in the 1464 German word list |
|---|---|---|
| Seed 1 | -2.88 | 45% |
| Seed 2 | -3.03 | 35% |
| Seed 3 | -3.54 | 7% |
| Null (signs shuffled) | -5.25 | 1% |

The blind choice was seed 1, picked by its score, not by the answer. Read by eye, its opening already reads as German:

- Seed 1, start of its first decoded line: `des   gesetz buts  der hoterleutte`
- The solvers' German (opened later): `gesetz buchs / der hocherleuchte`

That is the only decoded text quoted here. The longer decoded samples the runs saved were taken out of the public
result files, because a decoded reading reproduces the solvers' text (each file says so under "removed for
copyright"; the numbers and keys are unchanged).

The verdict saved before unsealing (`results/copiale_attempt_verdict.json`): German under a homophonic cipher, with
the word space hidden among the signs. Under the workflow's marks, "language identified, partly read", because 45%
is under the 50% mark.

## 3. Unsealed: how right was it?

The solvers' German text runs line by line beside the transcription, but not sign by sign: some signs stand for a
space, some for whole words, and the spaces were tidied. So each cipher line was lined up with its German line by a
small alignment program that learnt the pairing from the lines alone (it used nothing from the attempt). Each sign's
true value is the symbol it lines up with most often. On average 92% of a sign's alignments agree.

Umlauts were folded into plain letters (a-umlaut counted as "a") because the attempt's alphabet had none.

| Run | Signs mapped right (of 109 letter or space signs) | The same, weighted by how often each sign is used | Held-back quarter: characters right | Held-back, alignment-free check |
|---|---|---|---|---|
| Seed 1 (the blind choice) | 88 (81%) | 92% | 91% | 0.87 |
| Seed 2 | 71 (65%) | 77% | 76% | 0.67 |
| Seed 3 | 17 (16%) | 26% | 26% | 0.13 |
| Null run | 17 (16%) | 18% | 18% | 0.05 |
| Chance: seed 1's letters dealt to the signs at random (1,000 times) | | | 10% on average (best of 1,000: 23%) | 0.13 |
| Chance: every sign read as a space (the commonest symbol) | | | 18% | |

"Held-back quarter: characters right" compares, sign by sign, the attempt's letter with the true letter on the 26
pages the search never saw (18,739 signs). The alignment-free check compares the decoded held-back pages with the
solvers' German, spaces removed, page by page (a matching ratio from 0 to 1, Python's difflib). Both say the same.

What it got right and wrong (seed 1):

- Space signs: it found 43 of the 52 signs that stand for a space, and called no letter sign a space. Of the nine it
  missed, eight are rare (used under ten times each); the ninth, the sign "e" (504 uses), it read as "t".
- Its wrong signs that matter most: ":" (read "t", true "l"), "arr" ("t" for "c"), "bas" ("n" for "c"), "hk" ("n" for
  "t"), "gam" ("s" for "k"), "cross" ("g" for "h"). I'm not sure why these went wrong; spelling differences between
  the 1464 model and 18th-century German are one possible reason, not checked.
- The 11 word signs (whole words such as "lodge" or "master") cannot be found by a letter search, and were not.

Scoring each blind verdict:

| Blind verdict | Right? |
|---|---|
| Not random | Right |
| Not a plain language | Right |
| Not a simple substitution | Right |
| About 77 signs in common use, "an alphabet with extra signs" | Right in spirit: several signs per letter, plus space signs and word signs |
| No repeating key, no transposition | Right |
| Existing decision steps: "cannot tell" | Not wrong, but no help |
| Nearest planted kind: plain German with spaces removed | Wrong: it is homophonic |
| After the attempt: German, homophonic, spaces hidden among the signs | Right |
| After the attempt: "partly read" by the marks | Too cautious: 91% of characters were right |

## 4. The key table: the Voynich tests, run on Copiale

The Voynich numbers are the project's first-half figures (`results/any_voynich_explore.json`, not re-run) and sign
counts from the open first-half pages, read with the project's loader; no held-back page was loaded. The
language range is the project's own plain-text controls (five languages, two samples each,
`results/any_bench_calib_cheap.json`). Copiale is the explore half; for the word measures its words were cut at the
signs the blind attempt took for spaces.

| Test | Voynich (first half) | Plain languages | Copiale | Does Copiale flag too? |
|---|---|---|---|---|
| How predictable the next sign is (h2, word gaps counted) | 2.24 bits: below every language (easier to guess) | 2.89 to 3.52 | 4.17: above every language (harder to guess) | It flags as "not plain language", but in the opposite direction |
| The same with spaces left out | 2.46 | 3.3 to 3.8 | 4.71 | Same: opposite direction |
| Is the line a unit? The tie between the last sign of a line and the first of the next, above a shuffle of the line order | -0.01 bits (none: each line stands alone) | (not measured this way here) | 0.21 bits, 20% of the tie inside a line, about 7 shuffle spreads | No. Copiale's lines run on like prose: words even break across lines |
| Near copies: words one sign away from a recent word, above chance (M10) | 0.085 | -0.01 to 0.03 | 0.002 | No |
| How well signs predict a word gap (M5) | 0.75 | 0.40 to 0.59 | 0.60 | Barely (at the top of the range) |
| Share of different words seen once (M8) | 0.69 (inside the range) | 0.45 to 0.74 | 0.86 | Copiale flags, the Voynich does not: one word is spelled many ways by the homophones |
| Tie between last sign of a word and first of the next (M3) | 0.19 (top of the range) | 0.01 to 0.19 | 0.08 | No |
| Word length, mean and spread | 4.5 signs, spread 1.65 (narrow) | 4.1 to 6.6; spread 1.5 to 2.9 (shelf books) | 4.8, spread 2.65 | No |
| The same sign twice in a row | 6.6% | 1.4% to 6.6% (shelf books) | 0.1% | Copiale is lower than any language: homophones break up doubled letters |
| Repeating key | No (1.003) | | No (1.003) | Both no |

What this table shows:

- The things that make the Voynich text look odd are extra order: an easy-to-guess next sign, lines that stand
  alone, words that copy recent words. Copiale, a real cipher of the 1700s, shows none of these. Its oddity is extra
  disorder: a hard-to-guess next sign and many spellings of each word, which is what a homophonic cipher does.
- So, for this one kind of cipher, the workflow's tests tell the two apart, and "the Voynich does not behave like a
  homophonic cipher" holds up.
- It does not show that "looks unlike a cipher" verdicts on the Voynich are safe in general. A verbose cipher
  (each letter written as two or three signs) lowers h2, as the Voynich does; the project's verbose controls give
  2.3 to 2.9 bits. Copiale says nothing about that kind. One known-answer cipher checks one family.
- Copiale was written about 300 years after the Voynich manuscript's vellum is dated. Ciphers of the 1400s were
  mostly simpler.

## 5. Conclusion, and what should change in the skills

The workflow as it existed could only say "cannot tell". With a solving step written for this test, most of the text
was read, but by the workflow's own mark that counts as "partly read". The failures, plainly:

1. The existing decision steps had no path for a text with many signs and no word breaks. Every solver in them needs
   either word spaces or an alphabet-sized sign set, so none ran, and the answer was "cannot tell".
2. The kind-of-text check built for this test picked the wrong kind (plain German). Its numbers were sound, but
   the rule that combined them was poor, and the code-book control was missing.
3. The "how flat are the sign counts" pointer is thrown off by a tail of rare signs.
4. The read-back mark called a 91%-correct reading only "partly read", because the only German word list is from
   1464.
5. One seed in three failed completely and one did only partly. A single run could easily have missed.
6. My first version of the line-end tie had no shuffle baseline and gave a meaningless 2.9 bits, because there were
   few pairs for many signs. The table uses the corrected version.

Changes to make in the skills (suggestions, not yet made). Each was found by this one test, so each needs its own
check on other texts:

- `mystery-text-cipher-tests`: add a homophonic solver that treats the word space as one more plain symbol, for any
  text with 30 to 100 common signs, with or without word breaks. Run at least five seeds, pick by score, and run the
  same search on shuffled signs as the null. This one step did the work here.
- `mystery-text-first-look`: work out the "how flat" pointer over the signs covering 99%, not all signs, and report
  the share of rare signs as its own pointer (it suggests word signs, as in a code book).
- `mystery-text-kind-of-text`: planted controls must include every kind the skill names (the code book was missing),
  and the rule that picks the nearest kind must first be tried on controls, as the pass marks were.
- `mystery-text-first-look` and the read-back marks: a reading should also pass if its letter score beats the
  shuffled-sign null by a wide margin, not only on a word list. Add a period-matched word list for each likely
  language (here, 18th-century German).
- `mystery-text-intake`: strip a transcription's header notes before the blind pass. They can name meanings.
- `mystery-text-structure`: every tie measure needs its shuffle baseline before the number is read.

## How many tests

Blind pass: one run (first look, decision steps, sign measures, six planted controls). Attempt: three seeds and one
null run, plus one short speed test (20,000 steps, output deleted). Unseal: one scoring run (an earlier try timed
out before writing anything). Comparison: one run. Nothing was re-run to get a better number.

## Caveats

- One cipher, one language, one kind of cipher. This shows the method can work, not how often.
- I knew the answer's outline before starting. The task described Copiale as a homophonic German cipher with hidden
  spaces, and allowing "space" as a plain symbol may have been shaped by that. It is a normal choice for a text with
  no word breaks, but a truly blind analyst might not have made it first.
- The true key comes from my own alignment of cipher lines with the German lines, not from the solvers' key table.
  It agrees with itself on 92% of alignments. A few signs, ":" in particular (only 25% of its alignments agree), may
  be wrong in my "truth". I'm not sure of those few, but they are too rare to change the totals much, and the
  alignment-free check agrees.
- Umlauts were folded into plain letters, which makes the scores a little kinder than a strict letter match.
- The German model is from a 1464 book in Nuremberg spelling. A model from 18th-century German would likely do
  better. It was not tried.
- The Voynich numbers and the Copiale numbers come from different amounts of text (65,000 and 27,600 signs).
- Nothing here says anything about what the Voynich text means. The Voynich manuscript is not solved.

## Sources and credit

- The Copiale cipher and its solution: Kevin Knight, Beata Megyesi and Christiane Schaefer, "The Copiale Cipher",
  Proceedings of the 4th Workshop on Building and Using Comparable Corpora (BUCC), ACL 2011,
  https://aclanthology.org/W11-1202.pdf (the paper was not read for this test, and not downloaded).
- The transcription and the German text, by the same three researchers, downloaded on 2026-12-26 from the Stockholm University
  project page, https://www.su.se/english/research/research-catalogue/research-projects/d/decipherment-of-historical-manuscripts/the-copiale-cipher
  (their old Uppsala page, https://stp.lingfil.uu.se/~bea/copiale/ , did not answer that day). File details, sizes,
  checksums and how to fetch the files yourself are in [data/copiale/README.md](data/copiale/README.md). No terms of
  use are stated, so the files are not in this repository, and this page quotes under one line of each.
- German letter statistics: Endres Tucher, Baumeisterbuch (building-works book), from 1464, public domain,
  https://www.gutenberg.org/ebooks/48689
- Voynich typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, Yale University Library, https://collections.library.yale.edu/catalog/2002046
- The idea of testing the workflow on Copiale came from the AI panel in this project's round 12 (10 of 13 models
  named it).
- Models: Claude Opus 5.5 wrote the scripts and this page.

AI wrote and ran this, and no person has checked it.
