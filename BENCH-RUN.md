# First blind run of the mystery-text workflow on the 24 test texts

The workflow ran end to end on all 24 texts and gave a verdict for each. It said "cannot tell" for 7 of them. For the other 17 it named a kind, and for 9 it gave readable text back.

This page does not score the run: the answer key was not opened while it was written. The scoring was done afterwards, in `BENCH-SCORE.md`. All paths on this page are in the adourish/voynich repository.

The main finding is about the skills, not the texts. Only steps 0 to 2 could be run as written. The first look, run exactly as written, called t01 "random", and t01 then read back as Italian with its letters shuffled inside words. It also called t07 and t12 random, which the later checks would not confirm. And it reported "reads back" for three texts (t06, t11, t23) that the later checks call meaningless. Everything after step 2 had to be built new for this run (listed below).

## What was run

- Step 0, intake. Each file was loaded with `src/any_loader.py`, using a sign list (`data/any/bench_signs.txt`: every `q` or `x` joined to the letter after it) so that the 72 signs split cleanly. 20% of the pages of each text were held back (seed 11). Decisions used the "explore" half only, which is about 40% of the pages.
- Steps 1 and 2, first look. The frozen `any_first_look.first_look()` ran on each explore half, with its shelf switched to `data/shelf2/` (see "The shelf" below). Its verdict is kept in each result file under "first look". After that, this run's own checks took over (`src/any_bench_run.py`). They repeat the random and substitution checks with extra second checks, because the controls showed the first look's marks give confident wrong answers (see "Skills problems").
- Step 3, cheap cipher checks (`src/any_cipher_checks.py`, new): index of coincidence (a measure of how uneven the sign counts are), a repeating-key period scan, a repeating-key solver, an in-word shuffle detector and anagram solver, a "spaces are not word breaks" detector, a solver that works with the spaces removed, a scan that undoes column transposition line by line, and a longer substitution solver for texts with more signs than letters.
- Step 4, structure (`src/any_structure.py`, new): the ten frozen measures (M1 to M10, from `src/measures.py`), how fixed each sign's place in the word is, line-start and line-end effects, and a front/back split test for texts made of two parts.
- Step 5, kind of text (`src/any_kind.py`, new): a numbers check, a list check (Latin only) and signs of a no-message maker.
- Steps 6 to 8 (cribs, text-maker, blind reading) were not run. The texts have no pictures or labels, and steps 7 and 8 cost days or money.
- One Python process at a time. Every run stayed under 5 minutes. Solvers have fixed budgets (for example 4 restarts of 4,000 steps for substitution, and 8 restarts for the repeating key).

## The shelf: second halves only

The first look's word lists (`data/compare/*.train.txt`) are "the rest of the book" after its first 38,000 words. A test text could have been cut from them. So `src/any_shelf2.py` rebuilds each book in reading order and keeps only its second half, in `data/shelf2/`. Every letter count, letter-triple table, word list and word-pair list used for decisions comes from there, including the Latin plant catalogue (second half). The first halves were used only to make calibration controls.

What difference this could make: if a test text was cut from a book's second half, the shelf still holds its words, and its "words found" share will be higher than it would be for a truly unknown text. This probably happened for t08: 94% of its words, and 99% on the check half, are in the catalogue's second half, far above anything else.

## The pass marks and how they were set

Every mark is in `MARK` at the top of `src/any_bench_run.py`, with the control ranges written beside it. They were all fixed from controls before any test text was run. The controls were made by `src/any_bench_controls.py` from the first halves of the books, or from nothing (generated texts), with signs relabelled at random. They were run by `src/any_bench_calibrate.py`, and the results are in `results/any_bench_calib_*.json` (14 files).

The controls are my own guesses at each kind. I did not see the benchmark's recipes.

| What the mark decides | Mark | Controls it was set on |
|---|---|---|
| Reads back: words of 3+ letters found in the shelf list | at least 50%, and 30 points above the solver on shuffled signs | First-look marks, kept |
| ... and different words of 5+ letters found | at least 0.38 | Real text 0.44 to 0.72. Letter-chain gibberish 0.13 to 0.29. Grammar text 0.00 to 0.06 |
| ... and word order matters: neighbouring pairs seen in the shelf, minus the same with words shuffled | at least 0.06 (below 0.03: real words in random order) | Real text 0.11 or more. Words in random order 0.003 or less. Letter-chain 0.026 or less |
| A language seen but not read | 25% found, 20 points above the null | Partial reads of the homophonic and code-book controls |
| Spaces are word breaks (how well signs predict a space) | at least 0.13 | Real spaces 0.15 or more. Respaced, columnar and random 0.10 or less |
| Letters shuffled inside words (different words once letters are sorted, over different words) | below 0.70 | Shuffled 0.26 to 0.62. Plain 0.94 or more |
| Repeating key (column coincidence over the whole text's) | at least 1.2 | Repeating key 1.58 to 1.98. Everything else 1.007 or less |
| Column transposition undone (gain in neighbour information) | at least 0.15 bits | Columnar 0.33 to 0.81. Everything else 0.006 or less |
| No-spaces text reads: share of letters inside known words of 6+ letters | 1.4 times a Markov text made from the same language, and 0.10 above the null | Real 0.16 to 0.45. Markov controls 0.09 to 0.16 |
| Random (second checks after the first look's order test) | Sign counts near flat (coincidence times sign count at most 1.2) and at least 85% of different words seen once | Random 1.00 and 0.93 to 0.97. Transpositions 1.59 or more. Copy-and-change words repeat (0.70) |
| Numbers | At most 20 signs, then either signs in a fixed order (0.88) with doubled signs (0.25), or digits that do not depend on each other (0.10 bits) with a skewed first sign (0.08) | Adding systems 0.90 to 0.94 and 0.40 to 0.58. Place-value 0.02 to 0.07 and 0.15 to 0.19 |
| Copy-and-change (near copies above a shuffle, M10) | at least 0.10 | Copy-and-change 0.36 to 0.40. Everything else 0.034 or less |
| Two parts (best front/back split of sign counts) | distance at least 0.05 bits and 3 shuffle spreads | Two-part controls 0.22 to 0.54. Single texts 0.017 or less |
| List (Latin) | Catalogue words found 25 points above prose words, and the 30 commonest prose words under 15% of tokens | Catalogue control: 66% against 21%, 4% |

Before the test texts, the whole decision chain ran on one or two controls of every kind. Two rules were added after those control runs and before any test text: the second and third random checks, and the "spaces are not word breaks, language named" exit. Here is how the chain did on the controls:

- Read back: plain substitution, repeating key, homophonic (Italian), in-word shuffle, columnar and respaced controls.
- Called correctly: word salad, letter-chain gibberish, copy-and-change, grammar, numbers, random, list and mixed controls.
- Language seen, not read: German homophonic, German in-word shuffle, Italian code book.
- Cannot tell: the German code book, all four verbose-cipher controls, and the Hebrew respaced control (before that exit was added).

These control runs are in `results/any_bench_calib_decide_*.json`.

## The verdicts

All 24 are in `results/bench_verdicts.json`, with full detail per text in `results/any_bench_tNN.json`. No verdict was changed after it was written, so there is no `first_verdict` field. The "first look" column is what the frozen first look said on its own.

| File | Verdict | Language | Method guessed | Confidence | Stopped at | Deciding numbers | First look alone | Seconds |
|---|---|---|---|---|---|---|---|---|
| t01 | solved-readable | Italian | letters shuffled inside words, then signs | medium | 3 | in-word ratio 0.46; sorted words found 0.88 (null 0.06); check half 0.86 | random | 59 |
| t02 | list | Latin | simple substitution | medium | 2 + 5 | catalogue words 0.62 against prose 0.18; function words 0.04 | no early exit | 19 |
| t03 | meaningless-procedure | Finnish | real words in random order | medium | 2 + 4 | found 0.70; 5+ letter words 0.54; pair gain 0.026 | reads back (Finnish) | 15 |
| t04 | solved-readable | Hebrew | simple substitution | high | 2 | found 0.71 (null 0.03); 5+ letter 0.46; pair gain 0.15; check half 0.74 | reads back (Hebrew) | 18 |
| t05 | cannot-tell | - | - | low | 4 | 19 signs; coincidence times signs 1.06 (flat); no period up to 30 (1.06) | no early exit | 26 |
| t06 | meaningless-procedure | German | letter-by-letter gibberish (letter chain) | medium | 4 | found 0.60 but 5+ letter words 0.23; pair gain 0.022 | reads back (German) | 15 |
| t07 | cannot-tell | - | - | low | 4 | no sign order (0.000 bits) but uneven counts (1.81); spaces not word breaks (0.037); columnar gain 0.03 | random | 16 |
| t08 | list | Latin | simple substitution | medium | 2 + 5 | catalogue words 0.94 against prose 0.17; check half 0.99 | no early exit | 17 |
| t09 | solved-readable | Latin | simple substitution | high | 2 | found 0.74 (null 0.01); 5+ letter 0.56; pair gain 0.10; check half 0.72 | reads back (Latin) | 18 |
| t10 | solved-readable | German | spaces removed and put back at random | medium | 3 | spaces 0.024; 6+ letter coverage 0.47 against Markov 0.13; check half 0.44 | no early exit | 20 |
| t11 | meaningless-procedure | - | copy-and-change | medium | 4 | near copies 0.18; once-only words 0.77 | reads back (Hebrew) | 17 |
| t12 | cannot-tell | - | - | low | 4 | 27 signs; coincidence 1.05 (flat); sign order present; no period (1.08) | random | 14 |
| t13 | meaningless-procedure | Latin | real words in random order | medium | 2 + 4 | found 0.56; 5+ letter 0.47; pair gain 0.015; 32 signs | no early exit | 18 |
| t14 | solved-readable | Finnish | spaces removed and put back at random | medium | 3 | spaces 0.027; coverage 0.40 against Markov 0.18; check half 0.45 | no early exit | 16 |
| t15 | random | - | - | high | 1 | order 0.0001 bits (mark 0.154); coincidence 1.00; once-only 0.93 | random | 1 |
| t16 | cannot-tell | - | - | low | 4 | 16 signs; spaces not word breaks (0.10); coincidence 1.25 | no early exit | 12 |
| t17 | solved-readable | German | several signs for some letters (homophonic) | medium | 3 | 62 signs; found 0.75 (null 0.07); pair gain 0.17; check half 0.93 | no early exit | 150 |
| t18 | solved-readable | Italian | several signs for some letters | high | 2 | found 0.66 (null 0.02); 5+ letter 0.47; pair gain 0.19; check half 0.84 | reads back (Italian) | 65 |
| t19 | cannot-tell | - | - | low | 4 | 33 signs; best partial read 0.23 (null 0.05), under the mark | no early exit | 40 |
| t20 | numbers | - | adding system (signs in a fixed order) | medium | 5 | 7 signs; fixed order 0.91; doubled signs 0.35 | no early exit | 2 |
| t21 | meaningless-procedure | - | copy-and-change | medium | 4 | near copies 0.13; once-only words 0.56 | no early exit | 12 |
| t22 | cannot-tell | - | - | low | 4 | 16 signs; spaces 0.085; coincidence 1.21 | no early exit | 13 |
| t23 | language-under-cipher-identified-not-solved | Hebrew | several signs per letter or code signs | low | 3 | 35 signs; found 0.67 (null 0.23); 5+ letter words 0.00 | reads back (Hebrew) | 38 |
| t24 | cannot-tell | - | - | low | 4 | 19 signs; neighbouring words independent (0.004); no read | no early exit | 17 |

Counts: 7 solved-readable, 7 cannot-tell, 5 meaningless-procedure, 2 list, 1 random, 1 numbers, 1 language under cipher. No text was called "mixed".

Time: 637 seconds for all 24 (12 minutes), from 1 second (t15) to 150 seconds (t17, the long homophonic solver). Building and calibrating took most of the session.

What the solved texts read like: I read the first lines of each by eye. All nine read as real Italian, Latin, Hebrew, German or Finnish. The first 200 letters are in the verdicts file. Two notes:

- In t01, words whose sorted letters match no shelf word stay sorted (for example "aiilmnos").
- t10 and t14 have no word spaces of their own, so the reading carries this run's guessed word breaks.

## Verdicts I doubt, written down before scoring

These are worries about rules that were fixed beforehand. The verdicts stand as written.

- t23 is probably wrong. Its "language seen" exit let through a decode whose long words are all made up (0.00 of 5+ letter words found, against 0.13 or more for any real-language control). In the step 3 code, a text with "gibberish" status can still take the partial-read exit. That is a rule mistake I made, and it may count as finding a message that is not there.
- t03 and t13 (word salad) have word-order gains of 0.026 and 0.015. That is in the gap between the salad controls (0.003 or less) and real text (0.11 or more). t13 also has 32 signs, more than Latin letters. It may be a homophonic text that the solver read only partly, so the word pairs came out wrong. Both could be meaningful texts called meaningless.
- t05 and t12 look like a cipher with a changing key: flat sign counts, but with sign order. Yet no period from 2 to 30 showed. "Cannot tell" is the honest answer, but the repeating-key check may be missing a variant: a key longer than 30, a key that runs over spaces in another way, or an autokey.
- t16 and t22 (16 signs, spaces not word breaks) look like the verbose-cipher controls, which also ended "cannot tell". There is no verbose solver.

## Skills problems found (the main product)

Each item names the file and step. "Run-all" means `skills/mystery-text-run-all/SKILL.md`.

### Step 1 and 2: `mystery-text-first-look` and `src/any_first_look.py`

1. The random check calls transposed texts random, with no second check in the code (check 1). In the controls, every in-word shuffle and line-columnar text failed the order test (0.006 to 0.03 bits against a mark of 0.153). Moving letters destroys neighbour order but keeps a language's uneven letter counts. On the test texts, the first look called t01 random, and t01 then read back as Italian. The skill's step 3 says to check "random" a second way, but it only mentions repeated words. Add a check that the sign counts are near flat.
2. The random check also catches copy-and-change text (my control: order 0.135 against 0.153). The skill's "do words repeat?" advice fixes this, but the code does not do it.
3. The "reads back" marks (50% found, 30 points above the null) let meaningless text through. On controls:
   - Letter-chain gibberish in German reached 64%, and in Hebrew 62%.
   - A grammar text with short words reached 60%.
   - Real words in random order reached 72% to 93%.
   On the test texts, the first look said "reads back" for t06, t11 and t23, which the later checks call meaningless. Two more checks are needed: the share of different long words found, and a word-order test against shuffled word order.
4. Check 2 (plain language) and check 4 (letters moved inside words) compare the raw sign spellings with word lists. On any text in made-up signs they can never pass, so check 4 is dead. In-word shuffles need a solver: here, an anagram solver that reads 4 of 5 controls and t01.
5. The letter-count pointer ("letter counts match a language: try transposition") also compares raw signs with letters, so it means nothing for made-up signs. It needs the sorted frequency profile instead.
6. The shelf leaks. The `*.train.txt` lists are the rest of the same books the test texts came from. `first_look()` has no option for another shelf, so this run had to change its `COMPARE` and `SHELF` settings from outside.
7. Numbers can fail step 1. Place-value numbers have almost no sign order (digits do not depend on each other), so the random check fires first. Here the numbers check was moved ahead of random. The run-all order table does not allow for that.
8. `python -I` ignores `PYTHONIOENCODING`. Printing Hebrew crashed on the Windows console until `-X utf8` was added. None of the skill commands mention this.

### Step 0: `mystery-text-intake`

9. The plan file (`PLAN.md`), the tried-ideas log (`TRIED.csv`) and the sources file (`SOURCES.md`) for every text do not fit a 24-text batch. Here the plan and marks are in code and in this page, and each result file records what was tried.
10. `set_aside` names its split file after the file name alone (`data/any/t01.split.json`). Another project's `t01.txt` would collide with it.
11. The size rule gives no advice on how much is lost when only the explore half (40%) is used for every decision.

### Step 3: `mystery-text-cipher-tests`

12. Repeating key, step 2. "If a period is found, split the text into columns and run the first-look solver on each column" does not work when the sign labels are unknown. Each column is then its own substitution with only a twelfth of the text, and the shared shift is thrown away. What worked here (10 of 10 controls): search the sign-to-alphabet labels with each column taking its best shift from single-letter counts, then refine with letter triples. This assumes the key shifts letters in the usual alphabet order. The template `period_common.py` is Voynich-only.
13. No exit for "language under cipher, not read". None of the stop conditions in any skill names the language of a text that cannot be read. The benchmark asks for exactly that, so this run added exits (partial read, profile-based guess), and one of them produced the doubtful t23.
14. No check at all for word spaces removed or moved. Spaces that are not word breaks need their own detector (how well signs predict a space) and a solver that works without spaces, scored by splitting into known words. The skill lists neither. It is the most common case in the respaced, columnar and verbose controls.
15. Transposition, step 5. "Try columnar with key lengths 2 to 20, scoring with the shelf letter triples" cannot score while the letters are still unknown signs. What works: undo each candidate transposition and measure the neighbour information, which does not depend on the sign labels. Only straight columns (no keyed column order) were tried here.
16. Verbose cipher, step 4. The templates (`verbose_*.py`) are Voynich-only and too heavy to run. The step gives no way to read the text or name its language, so verbose texts can only end "cannot tell".
17. Code book (nomenclator) and meaningless filler signs are not mentioned at all.
18. The power rule ("found 16 times in 20 at this length") was not met. Each kind had 1 to 4 planted controls per language, and there was no time for 20. So no kind is "ruled out" in the skill's sense.

### Step 4: `mystery-text-structure`

19. Every template it names is Voynich-only: it loads with the Voynich loader, splits signs the Voynich way, and splits the book into its two writing styles. Generic versions were written instead.
20. The stop rule "inside the shelf range on 8 of 10 measures, so a natural language in an unread script" would also fire on many ciphers of known languages, and cannot help with made-up signs. It was not used. Shelf ranges for all ten measures, cut to each text's shape, were not built.
21. There is no test for a text made of two parts. Step 7 (page settings) needs candidate sign pairs or page labels. A front/back split test was built (`any_structure.page_change`).
22. "Beats its shuffle in the explore half and again in the check half" was not done for every habit. Only readings were confirmed on the check half.
23. M4 (the link across a line end) goes wild when M3 is small (2.0 on a Latin control), because it divides by M3.

### Step 5: `mystery-text-kind-of-text`

24. "Build at least three texts of each kind, pour them into the text's lines, confirm on the held-back part" costs hours per kind and was not done. Direct tests were used instead. The skill has no direct numbers test: only "numbers rise and fall along a line". The signs-in-fixed-order and never-first-zero tests used here are not in it.
25. A list cannot be told from running text until the text is read. Here the only list test is catalogue words against prose words after reading, and it exists only for Latin.

### Across the skills

26. The verdict names do not line up. The skills end with "plain language", "behaves like a natural language in an unread script" or "a no-message maker can make this". The benchmark asks for solved-readable, list, numbers, meaningless procedure, random, mixed, cannot tell or language-under-cipher.
27. "Meaningless procedure" can only be reached through step 7 (a text-maker, days of work). Here three direct signs were used instead: near copies, made-up long words, and word order that carries nothing.
28. Every skill says "never say solved", and the shared rules for this job say "no decoding". The benchmark is a decoding test whose top verdict is "solved-readable". I followed the task. In prose this page says "reads back". To be clear: those rules are about the Voynich manuscript. Reading a test text whose answer is already known is the whole point of this benchmark, and breaks neither rule.

### Found at scoring: where the readings came from

29. The run gave the "first 200 letters" of each reading from the first page it was allowed to look at (the first explore page), not from the start of the file. For t04, t09 and t14 page 1 was in the check half, so the reading started on page 2 or 3 and did not match the answer key. The readings themselves were correct, but by the scoring rules they are marked partly right. The key was right; this is a fault of the run. The readings also ran to only 157 to 171 letters, not the 200 asked for. Fix: decode the whole file once the sign mapping is found, and give the first 200 letters of page 1.

## What was built (all new files; nothing existing was changed)

| File | What it does |
|---|---|
| `src/any_shelf2.py` | Second-half shelf in `data/shelf2/` |
| `src/any_cipher_checks.py` | Step 3 checks and solvers |
| `src/any_structure.py` | Step 4: frozen measures, word-place rigidity, line edges, two-part split |
| `src/any_kind.py` | Step 5: numbers, list and maker signs |
| `src/any_bench_controls.py` | Control texts of each kind, from first halves or generated |
| `src/any_bench_calibrate.py` | Calibration runs, `results/any_bench_calib_*.json` |
| `src/any_bench_run.py` | Intake, first look, decision chain, check-half confirmation, `results/any_bench_tNN.json`, `results/bench_verdicts.json` |
| `data/any/bench_signs.txt`, `data/any/t01..t24.split.json` | Sign list and held-back choices |

## Did the run stay blind?

Yes for the key. Nothing in `data/benchmark_key/` was opened, listed or searched, and `src/bench_make.py` was never opened. No file dates or sizes were used as evidence, and no text was matched against a whole book.

Two smaller leaks:

- t02. Before calibration I printed the first 300 characters of each comparison file to check its format. The Linnaeus file starts with the same words that t02 decodes to. This did not drive the verdict (fixed rules gave "list"), but I recognised the text afterwards.
- t08. Its words are 94% to 99% in the catalogue's second half. It was probably cut from the part of the book that the shelf holds, so its list verdict leans on the very text it came from.

The general leak, which the benchmark page also notes: the shelf languages are the source languages, so a truly unknown language would do worse.

## Caveats

- 24 texts, and 1 to 4 controls per kind and language, so no failure rate can be read from this.
- The controls are my own recipes. The benchmark's versions may differ, for example where its spaces go after a transposition, or which alphabet its repeating key uses.
- The solvers have small fixed budgets. A failed solve is not proof of anything.
- Several marks sit close to control values: Hebrew in the no-spaces rule, and the word-order gap. They were set on 2 to 10 control texts each.
- The traps in the set are not described anywhere, so I cannot say which verdicts they might have caught.
- Not tested at all: autokey and other stateful ciphers, keyed columnar transposition, verbose ciphers, and code books beyond a partial read.

## Sources and credit

- Test set description: `BENCHMARK.md` in this project.
- Comparison texts (second halves for the shelf, first halves for controls): Felix Fabri, https://www.gutenberg.org/ebooks/58528 ; Matteo Villani, https://www.gutenberg.org/ebooks/69898 ; Endres Tucher, https://www.gutenberg.org/ebooks/48689 ; Kalevala, https://www.gutenberg.org/ebooks/7000 ; Guide for the Perplexed (Ibn Tibbon), https://www.sefaria.org/Guide_for_the_Perplexed ; Linnaeus, https://www.gutenberg.org/ebooks/20771
- Methods: index of coincidence and the Kasiski idea (Friedman, Kasiski); copy-and-change text after Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999 ; the ten frozen measures and the mystery-text skills of this project.
- The project's Voynich text, not used in this run: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html ; manuscript Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046
- Nothing was downloaded for this run.

AI wrote and ran this, and no person has checked it.
