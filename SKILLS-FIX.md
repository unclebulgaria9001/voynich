# Fixing the mystery-text workflow after the blind test

Update, 26 December 2026: the 41 of 48 on this page is a training score. On the fresh sealed test of 39 new texts, the same frozen workflow scored 21 of 78 and failed its pass mark. See [BENCH2-SCORE.md](BENCH2-SCORE.md).

## The answer

The new entry script, `src/any2_run.py` in this repository, scores 41 of 48 on the old 24-text benchmark. The old workflow scored 18 of 48.

This is a **training score, not a test score**. The old answers are public, I read them while building, and the made-up control texts copy the old generator's settings. The real test is the new sealed set, which I did not open.

Three old texts still fail:

| Text | What it is | What the script said | Mark |
|---|---|---|---|
| t10 | German, spaces removed and put back at random | German under a cipher, not read | partly right |
| t23 | Numbers in base 20, written with 35 signs | meaningless (a letter chain) | wrong, and a false "meaningless" |
| t24 | Words built from fixed slots (a word grammar) | cannot tell | cannot tell |

No meaningless or random text was called meaningful (no false "meaningful" on the old set). One real message was thrown away (t23).

The frozen command for the re-test, run from the top folder of this repository, one text at a time:

```
python -I -X utf8 src/any2_run.py <path to text file>
```

It writes `results/any2_<folder above the text>_<file name>.json` with one verdict in the benchmark's words, a confidence, the reasons, and (where there is a reading) the first 200 letters from the start of the file.

## What changed in the workflow

All new code is in new files. The old `any_*.py` scripts and their results are unchanged, so the first run can still be repeated.

| Task item | What was built | Where |
|---|---|---|
| 1. Code book (nomenclator) | Finds a small set of signs used almost only inside a small set of frequent short words. It sets those words aside and reads the rest as a substitution. | `codebook_split()`, `strip_code()` in `src/any2_checks.py` |
| 2. Verbose cipher | Learns units of 1 to 3 signs by minimum description length (the unit set that describes the text most cheaply). It merges units that stand for the same letter, then reads the merged stream with no spaces. | `verbose_units()`, `brown_merge()`, `verbose_read()`, `verbose_decode()` |
| 3. Repeating key | Measures how often a sign repeats d places later, inside each page only, plus the Kasiski count (spacing of repeated 3-sign strings). Neither needs the alphabet's order. It reports the period and whether each column looks like one simple substitution of a language. | `period_check()` |
| 4. "Meaningless" made harder | A decision rule (below). Real words are never "meaningless" on word order alone. | `src/any2_run.py`, `analyse()` |
| 5. Mixed text | Measures each page in order and looks for the best single break, against 200 page-order shuffles. The break must show again on the held-back pages and must move a "message" measure. | `page_features()`, `change_point()`, `confirm_change()` |
| 6. First-look faults | The random check needs four signs at once. "Reads back" needs real long words beyond a letter-chain control, and word order beyond a shuffle. No step compares raw sign spellings with a word list. | `random_check()`, `judge_read()`, `solve_hom()` |
| 7. Word lists that do not leak | A new shelf, `data/shelf3/`, built by `src/any2_shelf.py` (table below). | `src/any2_lang.py` |
| 8. Reading from the file start | The key found on the explore pages is applied, unchanged, to the first page of the file. | `text200()`, `first_words()` |
| 9. One entry script | `src/any2_run.py`, with every pass mark in one constants block (`MARK`) at the top. | |

Helper scripts: `src/any2_controls.py` makes the control texts, `src/any2_calibrate.py` runs them, and `src/any2_score_old.py` scores the old set by `data/benchmark_key/scoring.md`.

### A new solver

The old solver could "read" nonsense. It sent many signs to a few common letters and scored better than the true key.

The new solver adds the cost of spreading one letter over several signs to the letter-triple score. A model that gives one letter to many signs now pays for it. This one change made homophonic texts readable (t18 now reads, with 1 wrong letter in 166).

### The decision rule for "meaningless" (item 4)

1. Real words of a language are never called meaningless, whatever their order. "Real words" means the reading passes the found-word marks: at least 45% of words found, 30 points above the same solver on shuffled signs, and real long words (or, where the word list is from another book, long words that repeat like real text).
2. Before any verdict that rests on word order, the code-book check runs first. If a code book is found, the verdict is "language under cipher, identified (code book)".
3. If the words are real and the order looks shuffled, the verdict is "language under cipher, identified; real words, word order looks shuffled", with the language named. Shuffled means that word pairs add almost nothing over the same words shuffled (pair gain under 0.03), and the word tie is under 0.10.
4. "Meaningless procedure" is reached only from a maker's own marks:
   - near copies of recent words far above a shuffle (copy-and-change);
   - a reading that is a language only letter by letter, whose long words are made up and seldom come back;
   - neighbouring words that are independent, with fixed sign places and no real words (a word grammar).
5. "Random" is reached only when all four parts of the random check hold: no sign order, flat sign counts, nearly every word seen once, and no sorted-letter twins.

## Word lists (item 7)

Only German has a book on the shelf that is not a source of any benchmark text. It is the deciphered Copiale text (1700s German, about 12,900 words).

For the other four languages, the only book is the benchmark's own source. I used its training part and dropped its first 15,000 words. **This is a weakness**: those four word lists come from the same books as the test texts, only from other pages.

| Language | Words | Source | From a benchmark book? |
|---|---|---|---|
| Latin | 93,587 | Fabri's journal, training part | yes |
| Italian | 18,973 | Villani's chronicle, training part | yes |
| German | 12,864 | Copiale, deciphered, whole | no |
| Hebrew | 27,478 | Guide for the Perplexed, training part | yes |
| Finnish | 15,287 | Kalevala, training part | yes |

There is no catalogue (list) word list: the only one in `data/` is the Linnaeus catalogue, a benchmark source. The list test therefore uses no list word list (see kind-of-text below).

The German word list is from a different century and spelling, so German readings find only about 55% of words and few long words. To cope, the script has a "reads, word list could not confirm" path. It applies when the letters fit German but the word list is weak, and words repeat like real text. It gives solved-readable with low confidence.

English books exist in `data/` (Forme of Cury, an Anglo-Saxon dictionary, Culpeper) but are not used, because English is not a benchmark language.

## Calibration on control texts

Every pass mark was set on control texts I made myself (new seeds `any2-<kind>-<language>-<seed>`, cut from the main part of each book, 14 pages each, about the size of the explore half of a benchmark text), plus the old benchmark's public answers.

How many runs: about 115 control runs in the first round, about 150 in later rounds, and the 24 old texts once. Each kind was tried on 2 seeds for each of 5 languages (2 seeds only for kinds with no language). That is far too few to rule anything out: **two misses in ten can easily be four in ten on new texts**.

Results of the last round (marks as frozen):

| Kind of control | Right | Notes |
|---|---|---|
| Simple substitution, spaces kept | 8 of 10 | Finnish 2 of 2 cannot tell (verse; word order weak) |
| Spaces removed and re-cut | 10 of 10 | 7 read, 3 identified only (German 2, Hebrew 1) |
| Letters shuffled in words | 10 of 10 | 9 read, German 1 identified only |
| Columns moved (transposition) | 10 of 10 | 4 read, 6 identified |
| Repeating key | 10 of 10 | right period and language each time |
| Homophonic | 7 of 10 | Latin 2 cannot tell; Hebrew 1 falsely "mixed" (run before the mixed rule gained its "message measure" condition) |
| Verbose | 6 of 10 | German and Hebrew 4 of 4 cannot tell |
| Code book | 10 of 10 | |
| Catalogue (list) | 2 of 2 | |
| Letter chain (meaningless) | 4 of 10 meaningless, 6 cannot tell | none falsely meaningful in the last round; an earlier round read one Italian order-4 chain as solved |
| Shuffled words | 9 of 10 | one cannot tell; one false "mixed" before the rule change |
| Random | 2 of 2 | |
| Word grammar | 2 of 2 | |
| Copy-and-change | 9 of 10 | Latin 1 cannot tell |
| Numbers (accounts) | 2 of 2 | |
| Mixed (half real, then another kind) | 8 of 10 | **2 called meaningless**: real text followed by a letter chain (German 1, Hebrew 2) |

Some kinds were run while the code was still being changed between kinds. Verbose and mixed were run again at the end with the frozen code. The others were not all repeated. The results files are `results/any2_calib_*.json`; the ones tagged `_final` and `_s12` are the latest.

## Pass marks changed after seeing old-set results

None. The full run on the 24 old texts happened once, after all marks were frozen, and nothing was changed after it. `CHANGED_AFTER_OLD_RESULTS` in `src/any2_run.py` is empty.

Before the full run, six old texts (t03, t05, t09, t11, t13, t16) were each run once as smoke tests, with no mark changed. After the t16 run, one piece of code was fixed: its reading had come from the explore pages, not from the file start.

I did not tune further, on purpose. 41 of 48 on a set whose answers I could read is a weak claim. Pushing it to 48 would mostly fit the old set.

## Kinds still not detected well

- Numbers written with many signs (t23: base 20, 35 signs). The numbers check only looks at texts with 26 signs or fewer. Above that, the text goes to the readers and ends as "letter chain", which throws away a real message.
- Word grammars that also have some sign order (t24). Rigidity was 0.12 to 0.39 on controls. Its word tie sits near the mark.
- German and Hebrew verbose ciphers (0 of 4 on controls). The merged stream does not read well enough with these word lists.
- Mixed texts whose second half is a letter chain (2 of 5). The letter chain gets caught first and the whole text is called meaningless.
- German spaced-out texts (t10) and German column texts: identified but not read. This is because of the weak German word list.

## Changes to the skills (new text, not put into the skills folder)

Each part says what to change in one skill's instructions. The skills are in the published copy's `skills` folder; none of them were edited.

### mystery-text-run-all

- Replace "run `any_first_look.py`, then follow the table" with one command for the cheap steps: `python -I -X utf8 src/any2_run.py <file>`. It writes one verdict in the benchmark's words, with a confidence and its reasons.
- Use the benchmark's verdict words everywhere: solved-readable, language-under-cipher-not-solved-but-identified, list, numbers, meaningless-procedure, random, mixed, cannot-tell. Retire "plain language", "behaves like a natural language in an unread script" and "a no-message maker can make this" as final verdicts.
- New order of the checks:
  1. numbers;
  2. random;
  3. code book;
  4. spaced reading;
  5. mixed (page change);
  6. list;
  7. reads back, or real words in shuffled order;
  8. repeating key;
  9. letters shuffled in words;
  10. verbose;
  11. spaces that are not word breaks (columns, moved spaces, transposition);
  12. the makers' marks (near copies, made-up words, a grammar with no memory);
  13. otherwise cannot tell.
- Copy the decision rule for "meaningless" (above) into the "Pass marks" section, word for word.
- Add: a reading is always given from the start of the file (first 200 letters), even when pages are held back. Decisions use the explore pages. The key found there is then applied, unchanged, to page 1 and to the check half.
- Add: all pass marks live in the `MARK` block of `src/any2_run.py`. Any mark changed after seeing a scored result is added to `CHANGED_AFTER_OLD_RESULTS`, with the result that prompted it.

### mystery-text-intake

- The split is now written to `results/any2_splits/<name>-<short hash of the full path>.json`, so two files both called `t01.txt` in different folders no longer share a split.
- For a batch of texts, one plan and one tried-ideas file for the batch is enough. Each result file records what was tried.
- Add to the size rule: decisions use the explore half, about 40% of the text (a fifth is held back, and the rest is split into explore and check halves). Below about 2,000 words in that half, expect the readers and the page-change check to lose power, and say so.
- Add: the word lists must not come from the book the text might be cut from. List which books are on the shelf and which are possible sources (`data/shelf3/README.json`).

### mystery-text-first-look

- The random check needs all four of these at once:
  - no sign order;
  - near-flat sign counts (coincidence times number of signs at most 1.2);
  - almost every word seen once (at least 85%);
  - no sorted-letter twins (different words that match once their letters are sorted: ratio at least 0.85).

  A text whose letters were shuffled inside words keeps a language's uneven counts and its twins, so it is never called random.
- Never compare raw sign spellings with a word list. Drop check 2 as written: it can only pass on a text that is not enciphered and already uses the shelf's letters. Drop the old check 4 and use the anagram solver instead. Any "letter counts match a language" pointer must use the sorted letter profile.
- "Reads back" needs all of these, each against controls made at run time:
  - at least 45% of words found, and 30 points above the solver run on shuffled signs;
  - at least 30% of the different 5-plus-letter words real, and 6 points above a letter-chain text made from the same word list (a letter chain gets short words right and long ones wrong);
  - word order carries information: neighbouring pairs found in the word list, minus the same with the words shuffled, at least 0.09.
- When the word list is from another book (German), allow "reads, word list could not confirm". The words found must still pass. Long words must repeat like real text: at least 25% of the 7-plus-letter word types come back. The word tie must be at least 0.20. The verdict is solved-readable with low confidence.
- Real words with no word order are "word salad". Made-up long words that seldom come back are "gibberish". Neither is "meaningless" until the decision rule says so.
- Replace the solver with the homophonic likelihood (letter triples plus the cost of spreading one letter over several signs).
- Add the `-X utf8` flag to every command. Hebrew output crashed the Windows console without it.

### mystery-text-cipher-tests

- Repeating key, new text: "Measure how often a sign equals the sign d places later (d = 1 to 60), inside each page only, so that held-back pages do not break the key's rhythm. A period shows as peaks at every multiple of p. Confirm with the Kasiski count. Neither needs the order of the sign alphabet. Then line the pages up and check that each column looks like one simple substitution of a language (column coincidence times signs at least 1.35). Report the period, and the language nearest to the columns' sorted letter profile. Solving is optional." Marks: peak ratio at least 1.25, at least 60% of multiples raised, Kasiski ratio at least 1.5. Template: `period_check()`.
- New step, code book: "Look for a small set of signs that occur almost only inside a small set of frequent short words. The marks: isolation at least 0.85, at least 8% of words, at most 300 such words, mean length at most 5 signs. Set those words aside, drop stray code signs, and read the rest as a substitution. If the rest reads (at least 20% of words found, 15 points above the null), the verdict is language under cipher, identified, code book. Run this before any verdict that rests on word order." Template: `codebook_split()`.
- Verbose cipher, new text: "When no reading has worked and the sign set is small (24 signs or fewer), learn units of 1 to 3 signs by minimum description length: a unit model, refitted in rounds, with a discount that drops rare units. Spaces count only as a soft hint of a boundary. Merge units that stand for the same letter, keeping the most information between neighbours (homophones can be swapped for each other). Read the merged stream with no spaces. Score it by how much of it splits into known long words, against the same language's letter chain." Marks: at least 30% of units longer than one sign, description length at least 3% shorter. Templates: `verbose_units()`, `brown_merge()`, `verbose_read()`.
- Spaces that are not word breaks: keep the old detector and the no-spaces solver. Add: a language's letter counts with no sign order, and spaces that are not word breaks, mean a transposition. Say "language under cipher, identified (transposition)", naming the language by the sorted letter profile.
- Add the "language under cipher, not read" exits to the stop conditions, each with the language named and the evidence: code book, repeating key, transposition, verbose, shuffled word order.
- Replace "ruled out only if found 16 times in 20" with: say "not detected" for every kind whose controls were not run 20 times. The any2 controls ran 2 per kind and language.

### mystery-text-structure

- The ten frozen measures are not used for verdicts. Drop the stop rule "inside the shelf range on 8 of 10 measures": it fires on ciphers of known languages too.
- New step, change point: "Measure each page in order:
  - sign entropy;
  - mean word length;
  - share of 1-2 sign words;
  - once-only share inside the page;
  - near copies inside the page;
  - if a key was found, the share of decoded words found.

  Find the one break that best splits the pages (sum of squared t statistics, pooled variance) and compare it with 200 page-order shuffles. Call 'mixed' only if all of these hold:
  - the break beats the shuffles (p at most 0.01, z at least 6);
  - it moves a message measure (near copies by at least 0.08, or words found by at least 0.15);
  - the same break shows on the check half with the same key."

  Templates: `change_point()`, `confirm_change()`.
- Known weakness: a real half followed by a letter-chain half can be called meaningless before the change point is accepted (2 of 5 such controls).

### mystery-text-kind-of-text

- Add direct tests that need no built texts:
  - Numbers: few signs (26 or fewer cover 99%), and either signs in a fixed order inside words with doubled signs (an adding system), or independent digits with a skewed first sign (a place-value system).
  - Accounts: numbers with a few unit words, found by the same fixed-order test with a lower doubling mark (0.10).
  - A list test with no catalogue word list: the reading is the language letter by letter (words found at least 15%, 15 points above the null). Yet the language's commonest words are nearly absent (8% or less), short unknown words come back again and again (at least 6% of words), and long words repeat (at least 20%).
- Say plainly that the shelf has no list or catalogue of its own. The only one in `data/` is a benchmark source.
- Known gap: numbers written with many signs (more than 26) are not caught. Add a test for "few unit words plus a place-value part" that does not depend on sign count.

### mystery-text-write-up

- Every write-up of a benchmark run says which word lists came from the same books as the test texts.
- Readings are quoted from the start of the file.
- Report "training score" for the old benchmark (answers public), and "test score" only for a sealed set.

## Caveats

- **41 of 48 is a training score.** I read the old key and its notes while building. The control generator copies the old generator's settings (for example the verbose cipher's space chances). The new sealed set may use other settings.
- Four of the five word lists come from the benchmark's own source books, only from other pages. A text cut from those same books will look more readable than a truly new one.
- The controls are few (2 per kind and language), and some kinds were run while the code was still changing. The rates in the calibration table are rough.
- Each run uses fixed seeds, but the solvers are random searches. A different seed can change a borderline verdict, most likely for German, verbose texts and letter chains.
- Two scored "right" marks (t01, t17) came from readings that did not match the plain text closely enough. Under the scoring rules they were marked as "language under cipher", which was the right answer for those two texts.
- The new sealed set (`data/benchmark2`, `data/benchmark2_key`, `src/bench2_make.py`) was never opened, listed or searched.
- Nothing was downloaded. No Voynich text was read or decoded in this work.

## Sources and credit

- The benchmark's language texts: Fabri's journal (https://www.gutenberg.org/ebooks/58528), Villani's chronicle (https://www.gutenberg.org/ebooks/69898), Tucher's building book (https://www.gutenberg.org/ebooks/48689), the Kalevala (https://www.gutenberg.org/ebooks/7000), Linnaeus's catalogue (https://www.gutenberg.org/ebooks/20771), and the Hebrew Guide for the Perplexed (https://www.sefaria.org/Guide_for_the_Perplexed).
- The German word list comes from the deciphered Copiale cipher: Knight, Megyesi and Schaefer, "The Copiale Cipher", 2011, https://aclanthology.org/W11-1202.pdf. It is kept locally and not republished.
- The copy-and-change controls follow Timm and Schinner, https://doi.org/10.1080/01611194.2019.1596999, and their text generator, https://github.com/TorstenTimm/SelfCitationTextgenerator.
- The Voynich typed text and manuscript behind the wider project: https://www.voynich.nu/transcr.html and https://collections.library.yale.edu/catalog/2002046.
- The methods are standard ones: the index of coincidence and Kasiski's test for repeating keys, minimum description length for finding units, and Brown-style merging of word classes.

The work was done by Claude (Opus).

AI wrote and ran this, and no person has checked it.
