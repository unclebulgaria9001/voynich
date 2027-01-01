# How many tests have we run? A ledger

26 December 2026. Counting and reading only. No new analysis was run, nothing was downloaded, and no word was given a meaning. The held-back leaves were never loaded. This is not a solution of the manuscript, and it does not claim one.

## The answer

We have run at least about 5,663 tests on the real book, counting the updates below. When this page was first written the figure was about 4,250. Both are floors, not totals: the true number is higher.

The first figure is made of 4,029 tests where a write-up states its own count, plus 228 that I estimated from the saved result files. Another nine write-ups give no count at all, and I could not build one, so they add nothing to the 4,250.

Update, 26 December 2026: the plant-name test has now run its 78 counted runs ([CRIB-RESULT.md](CRIB-RESULT.md)), so the floor rises to at least about 4,335 (4,029 stated + 78 = 4,107 stated, plus the 228 estimated). It used a Bonferroni rule fixed in advance, and no run passed.

Update, 26 December 2026: the favourites test adds 123 book tests in one Holm family, 90 under 0.05 raw and 33 after Holm ([FAVOURITES.md](FAVOURITES.md)), so the floor rises to at least about 4,458 (4,107 stated + 123 = 4,230 stated, plus the 228 estimated).

Update, 26 December 2026: the near-copy follow-up adds 68 tests in one Holm family, 18 under 0.05 raw and 2 after Holm, both failing the own-third yardstick ([UNDER2.md](UNDER2.md)), so the floor rises to at least about 4,526 (4,230 stated + 68 = 4,298 stated, plus the 228 estimated).

Update, 26 December 2026: the scribe-or-place test adds 682 tests, 217 under 0.05 raw and 22 after Holm when pooled (592 planned, plus 90 in a Currier-B-only run added after seeing the planned results) ([HANDS2.md](HANDS2.md)), so the floor rises to at least about 5,208 (4,298 stated + 682 = 4,980 stated, plus the 228 estimated).

Update, 26 December 2026: the second known-answer test of the fixed workflow, a method test on 39 sealed texts with its pass mark fixed in advance, failed: 14 right, 21 of 78 points ([BENCH2-SCORE.md](BENCH2-SCORE.md)). It ran nothing on the manuscript, so the floor above does not change.

Update, 26 December 2026: the music test adds 8 counted tests on the book (4 tune measures in 2 Currier layouts, Holm at 0.05 over the 8; none passes); its part A is a fixed rule with no p-values, and its planted checks are not counted ([MUSIC.md](MUSIC.md)). So the floor rises to at least about 5,216 (4,980 stated + 8 = 4,988 stated, plus the 228 estimated).

Update, 26 December 2026: the held-back plan ran only dry runs on open pages, to check its own method: 40 fake held-back sets (20 to measure power, 20 with the effect removed), 540 claim runs in all, plus 41 published open-page numbers recomputed ([HELDBACK-PLAN.md](HELDBACK-PLAN.md)). These are method checks, not tests on the book, so the floor above does not change. Nothing was opened, so the held-back count is unchanged: 25 leaves, never opened for analysis.

Update, 26 December 2026: the neighbour-repeat test adds 192 tests on the book (64 kinds of text, each against 3 of the book's numbers; 179 under 0.05 raw, none after Holm, which cannot go below about 0.19 with 2,000 resamples); its 13 planted-check cells are not counted ([NEIGHREP.md](NEIGHREP.md)). So the floor rises to at least about 5,408 (4,988 stated + 192 = 5,180 stated, plus the 228 estimated).

Update, 26 December 2026: the zodiac-name test adds 48 counted tests on the book (8 languages, 3 writing systems, 2 word sets; Holm at 0.05 over the 48; none passes, smallest 0.040 against 0.00104) ([ZODIAC-RESULT.md](ZODIAC-RESULT.md)). Its fake-page proof is a method check and is not counted. So the floor rises to at least about 5,456 (5,180 stated + 48 = 5,228 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the recipe-label test adds 7 counted tests on the book (4 claims on the ten open recipe pages; Holm at 0.05 over the 7; the two claim B tests pass, the other five do not; verdicts A nothing, B lead, C nothing, D nothing) ([RECIPE-RESULT.md](RECIPE-RESULT.md)). Its fake-page proof and the recount of claim B's two shares are not counted. So the floor rises to at least about 5,463 (5,228 stated + 7 = 5,235 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the row-label test adds 9 counted tests on the book (3 questions, row, page and neighbour, on the plant-part labels of the ten open recipe pages; Holm at 0.05 over the 9; none passes, smallest 0.059 against 0.0056; verdicts row nothing, page nothing, neighbour nothing) ([ROWLAB-RESULT.md](ROWLAB-RESULT.md)). Its fake-page proof is a method check and is not counted, and neither is the plain count of jar words (`src/recipe_jar_describe.py`), which has no chance test. So the floor rises to at least about 5,472 (5,235 stated + 9 = 5,244 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the picture-count test adds 1 counted test on the book (on 17 rows of 6 open recipe pages, does a row with more drawings get a longer passage? p 0.49 and 0.14 on the two picture counts, both had to pass at 0.05; verdict nothing; the two label questions were fixed at cannot tell and not worked out) ([PICREC-RESULT.md](PICREC-RESULT.md)). Its fake-page proof and the join of picture counts to the typed text are not counted. So the floor rises to at least about 5,473 (5,244 stated + 1 = 5,245 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the plants-come-twice test adds 1 counted test on the book (are the two late Currier A plant sheets closer to the recipe pages than the early plant sheets, in word beginnings and endings? p 0.0087 over all 231 pairs of sheets, Holm over one test at 0.05; verdict lead; "reads differently" was fixed at cannot tell and not worked out) ([TWICE-RESULT.md](TWICE-RESULT.md)). Its 3 nearness checks (p 0.0865, 0.1748, 0.5593; none tripped) are recorded but not counted, as the plan says: they are uncorrected and could only block a lead, never make one. Its fake-book proof, the separate recount and the reproduction with the frozen seed are checks, not counted. So the floor rises to at least about 5,474 (5,245 stated + 1 = 5,246 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the sheet test adds 3 counted tests on the book (are the two leaves of one folded sheet more alike in their mix of words, with gathering, section, style and scribe held fixed? C1 p 0.0001 against other pairs of the same gathering, C2 p 0.0012 against pairs the same distance apart, S1 p 0.0066 on the relay readers' measures; Holm across the 3 at 0.05, all pass; verdicts C1 lead, C2 lead, S1 cannot tell because it was under the power bar, C3 cannot tell, fixed in advance) ([SHEET-RESULT.md](SHEET-RESULT.md)). Its fake-leaf proof and the separate recount are checks, not counted. The after-the-run looks in that write-up (sheet by sheet, leaving out each sheet and gathering, Currier A and B apart, same depth, and page pairs on one sheet; about 7 p values plus 27 leave-one-out repeats, uncorrected) are labelled as not part of the plan and are not added to the floor, which stays a floor. So the floor rises to at least about 5,477 (5,246 stated + 3 = 5,249 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the sheet re-checks add 5 counted tests on the book (do five earlier results hold when whole folded sheets are kept together? section share of one e / two e p 0.0010 and `ch` / `sh` p 0.0076 in Currier B, section share of `k` / `t` in Currier A p 0.0033, scribe share of one e / two e p 0.0044, labels on their own page p 0.0285; Holm across the 5 at 0.05, all pass; verdicts four stand, labels weakened, the most the plan allowed) ([RESHEET-RESULT.md](RESHEET-RESULT.md)). They are re-checks on pages already used, not fresh evidence. The fake-book proof, the recount and the label figures without a p value are not counted. So the floor rises to at least about 5,482 (5,249 stated + 5 = 5,254 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the salt loop adds 1 counted test on the book (does undoing a disc or table row, set by one of six page features, make pages agree better? the best of 432 combinations against the best that shuffled salts reach; p 0.011 against a mark of 0.01, change in agreement -4.93 against a floor of -1; nothing) ([SALT-RESULT.md](SALT-RESULT.md)). The made-up books, the recount and the 12 seed checks are not counted. So the floor rises to at least about 5,483 (5,254 stated + 1 = 5,255 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the wheel search adds 2 counted tests on the book (do the labels of folio 67 recto's right wheel fit month or sign names, and those of folio 68 recto's star wheels fit numbers or weekdays, under a simple code? 65,272 combinations against 2,000 fake wheels each; p 0.25 and 0.94; nothing) ([WHEEL-RESULT.md](WHEEL-RESULT.md)). Round 17's other two planned tests were fixed at "cannot tell" and never run, so they are not counted. The fake wheels and the recount are not counted. So the floor rises to at least about 5,485 (5,255 stated + 2 = 5,257 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the sign-flair tests add 4 counted tests on the book (on the ring of folio 57 verso and the column of folio 66 recto: R1 do the column signs use the ring's rare shapes, R2 next-door neighbours, R3 pairs sharing a shape, R4 pairs across pages; 9,999 shuffles; p 0.000016, 0.46, 0.97, 0.37; verdicts R1 a weak lead that re-reads lead 21 under a generous null, R2 to R4 nothing) ([FLAIR-RESULT.md](FLAIR-RESULT.md)). The decorated-first-letter test was fixed at "cannot tell" in the proof and never run, so it is not counted; neither are the made-up-book power checks or the binomial recount. So the floor rises to at least about 5,489 (5,257 stated + 4 = 5,261 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): the word-shape sheet test adds 1 counted test on the book (does the folded-sheet likeness survive in features no sign-swap can change: repeat pattern, length, repeat kind, ranked sign shares? C1 on the shape value, 10,000 shuffles; p 0.0003, about 3.3 chance-spreads; verdict more than a swap) ([SHAPE-RESULT.md](SHAPE-RESULT.md)). Its made-up-book proof, the two fresh-seed recounts and the independent recompute of the observed number are checks, not counted. So the floor rises to at least about 5,490 (5,261 stated + 1 = 5,262 stated, plus the 228 estimated).

Update, 27 December 2026 (UTC): Round 21, the long-range test, adds 6 counted tests on the book: two measures (how fast the link between far-apart words fades, and how much each word bunches up), each on the whole text and on the Currier A and B parts ([ROUND21-RESULT.md](ROUND21-RESULT.md)). The page first called this a lead on word bunching; it was corrected on 28 December 2026 to "cannot tell", because the plan needed both measures to pass and the other was too weak to use. So the floor rises to at least about 5,496. Round 20 ([ROUND20.md](ROUND20.md)) broke an already-solved cipher, the Zodiac 408, to check a tool. It ran nothing on the manuscript and adds nothing here.

Update, 27 December 2026 (US Eastern): Round 22, the verbose-cipher run, adds 90 counted runs on the book (2 texts, 5 ways of grouping the signs, 9 languages) against one fixed pass mark ([ROUND22-RESULT.md](ROUND22-RESULT.md)). 57 reached the mark, but so did 9 of the 45 control runs on texts with no meaning, so the verdict is "cannot tell" and there is no lead. The floor rises to at least about 5,586.

Update, 27 December 2026 (US Eastern): Round 23 adds 4 counted tests on the book (two 1,000-word samples from each of Currier A and B, cut into sign groups and counted against one fixed range) ([ROUND23-RESULT.md](ROUND23-RESULT.md)). Three texts with no meaning were measured for comparison and are not counted.

Update, 28 December 2026 (UTC): Round 24 adds 8 counted tests on the book (two samples from each of Currier A and B, in two versions: spaces dropped, and the space kept as a sign) against one fixed floor ([ROUND24-RESULT.md](ROUND24-RESULT.md)).

If every one of the first 4,257 tests were pure chance, about 43 would still pass a "1 in 100" bar and about 213 would pass a "1 in 20" bar (4,257 times 0.01 and 0.05). These are simple sums that assume the tests are independent of each other. Many of them share the same pages, so the real spread of lucky hits is wider, and I can't say by how much.

Most of our strong results sit far beyond those bars, so they do not depend on luck. The borderline ones do, and a few write-ups say so themselves.

When this page was first written, only two write-ups used a correction for running many tests (the Holm method: ALTLINES.md and CYCLES.md). One more used a Bonferroni rule fixed in advance (CRIB-PLAN.md, run once afterwards: nothing passed, see CRIB-RESULT.md). The other 44 write-ups that run tests used none. Since then, most of the newer planned tests listed in the updates above have used one.

Update, 28 December 2026: the count on real medieval scribes ([SCRIBES-RESULT.md](SCRIBES-RESULT.md)) read no Voynich text and adds no test on the book. Update, 28 December 2026: the paragraph-ends measurement adds 12 tests on the book (1 counted, 11 reported; [PARAEND-RESULT.md](PARAEND-RESULT.md)). Its main number had been seen once before the plan was written, by an outside reviewer, so it is graded as a re-measurement, not a confirmation. That reviewer's own unplanned counts (four small scripts) are not included in the total. Update, 28 December 2026: nine claims now hold the grade "confirmed on fresh held-back data", from the one-time run of 27 December 2026 on 21 held-back leaves ([HELDBACK-RESULT.md](HELDBACK-RESULT.md)): first-plan claims 3 and 4, and second-plan tests H1a, T2, T3, T4, T5, T7 and T8. That run adds 27 tests on the book (14 counted, 13 reported only). The 21 leaves are now used. The sentence that follows is how things stood before that run. No claim is graded "confirmed on fresh held-back data". The 25 held-back leaves have never been opened for analysis. Every "confirmed" claim rests on the second half of the open leaves, and that half has now been used 11 times as a confirming set (by 9 write-ups), and by about 22 more write-ups that used all open leaves without a split. So it is no longer fresh.

Update, 28 December 2026: Round 30, far word pairs, adds 1 counted test on the book (one verdict from two scores; cannot tell) ([ROUND30-RESULT.md](ROUND30-RESULT.md)).

Update, 28 December 2026: Round 34, a second typed copy, adds 11 counted tests on the book (11 leads about the typing) and 1 reported figure ([ROUND34-RESULT.md](ROUND34-RESULT.md)).

Update, 28 December 2026: Round 37, labels and body text, adds 5 counted tests on the book (5 times nothing) and 18 reported figures ([ROUND37-RESULT.md](ROUND37-RESULT.md)).

Update, 28 December 2026: Round 43, plants and jars, adds 6 counted tests on the book (5 times nothing, 1 cannot tell) and 5 reported figures ([ROUND43-RESULT.md](ROUND43-RESULT.md)). The floor rises to at least about 5,660.

Update, 28 December 2026: Round 38, the message finder, adds 1 counted test on the book (cannot tell) and 10 reported figures ([ROUND38-RESULT.md](ROUND38-RESULT.md)). It read two typed copies for one verdict. A first try at the second copy stopped before any word reached the finder; it is on record and adds nothing. The floor rises to at least about 5,661.

Update, 28 December 2026: Round 47, the first signs of the lines, adds 1 counted test on the book (nothing) and 6 reported figures ([ROUND47-RESULT.md](ROUND47-RESULT.md)). The floor rises to at least about 5,662.

Update, 28 December 2026: Round 48, the finder's score for the running text, adds 1 counted test on the book (nothing for four kinds of message, cannot tell for the others) and 2 reported figures ([ROUND48-RESULT.md](ROUND48-RESULT.md)). The floor rises to at least about 5,663.

Update, 29 December 2026: Round 51, the word maps of the two halves, adds 1 counted test on the book (cannot tell) and 10 reported figures ([ROUND51-RESULT.md](ROUND51-RESULT.md)). The floor rises to at least about 5,664.

Update, 29 December 2026: Round 52, the word maps with the known habits taken out, adds 1 counted test on the book (nothing, close to the mark) and 14 reported figures ([ROUND52-RESULT.md](ROUND52-RESULT.md)). The floor rises to at least about 5,665.

Update, 29 December 2026: a count for building the Round 46 writer (how often the front of a word stands alone) read both typed copies as exploring. It adds no counted test and 40 reported figures (`src/round46_look.py`).

Update, 29 December 2026: the word model (`src/word_weights.py`) read the open pages of one typed copy three times while it was being built, as exploring. It adds no counted test. It reports a table of 828 words, two graphs of links (68 and 39) and 197 doubtful pairs. Round 54 was stopped on made-up books and adds nothing here.

Update, 29 December 2026: Round 55 ([ROUND55-RESULT.md](ROUND55-RESULT.md)) used made-up books only. It read nothing from the manuscript and adds no counted test.

Update, 29 December 2026: Round 53, unsteady spaces, adds 1 counted test on the book (lead, second copy close to the mark) and 16 reported figures ([ROUND53-RESULT.md](ROUND53-RESULT.md)). The floor rises to at least about 5,666.

I read most write-ups in full, but the long panel-round pages (ROUND3.md to ROUND12.md and BRAINSTORM.md) were only skimmed by heading and keyword. A test count hidden in them would be missed.

The project's own running list, `TRIED.csv`, had 324 rows and stopped on 25 December 2026, with no row for any of the 26 December work. Nine rows were added on 26 December, one for each write-up of that day (see "Rules from 26 December 2026").

## Figures checked again before publishing

Before this page was published, these figures were checked once more against the write-ups and result files they come from. All eight were right, and no headline total changed.

| Figure | Checked against | Result |
|---|---|---|
| ALTLINES: 493 tests (490 exploring and 3 confirming); 32 raw passes, 7 after Holm | ALTLINES.md "Counting the tests" | Right |
| CYCLES: 3,014 tests (1,187 main and 1,827 controls); 28 raw and 4 after Holm in the main group; 31 raw in the controls | CYCLES.md "Counting the tests" | Right |
| CURRIER-A: about 140 comparisons, no correction | CURRIER-A.md "How many tests" | Right |
| PLACE: about 220 comparisons (186 and about 36) | PLACE.md "Caveats" | Right |
| GEOMETRY: 1.13 (A, z 3.0) and 1.28 (B, z 8.5) times the strictest yardstick | GEOMETRY.md results table | Right |
| LABELREF: 0.99 times chance by section (p 0.68); 1.11 times by page (p 0.0005) | LABELREF.md results table | Right |
| HANDS: share of page variation between scribes 2%, 3%, 19% and 41% | HANDS.md first table | Right |
| TRIED.csv: 324 rows, 92 "yes", 149 "no", 83 "-", last date 25 December | TRIED.csv itself | Right (before the nine new rows) |

The sums also check out: the stated counts add to 4,029, the estimated ones to 228, and the seven follow-ups' claims to 53, of which 43 held. One estimate is soft: `results\hands.json` holds 14 entries with a p or z value, not 10, depending on whether each scribe's own z is counted. That would add at most 4 to the 4,250, so the headline stands. The 228 is an estimate throughout.

## Totals

| What | Number | Where it comes from |
|---|---|---|
| Write-ups that run or design tests (of 129 `.md` files) | 47 | My list in the table below |
| Tests on the real book, count stated by the write-up | 4,029, in 9 write-ups | ALTLINES 493, CYCLES 3,014, CURRIER-A about 140, PLACE about 220, WIDTH 20, SHEETS about 60, PLANTS-AI 32, WORDCODE 20, LISTS about 30 (each file's "How many tests" or "Counted" part) |
| Tests on the real book, my estimate | 228, in 12 write-ups (a floor) | Entries holding a z or p value in `results\*.json`: UNDRESS 24, GRID 87, LINEBREAK 50, LABELREF 12, HANDS 10, GEOMETRY 9, STACK 9, UNDER 8, PAGETAIL 8, OPENER 6, NEARCOPY 3, INK 2 |
| Write-ups with no count I could find or build | 9 | POWER, READING, SWAP, BLIND2, BLIND3, STROKES, LINEMAKER5, PLANTS-SOURCES, counts/ |
| Claims written down before the second half was run, then scored | 53, in 7 follow-ups; 43 held | TIE 8 (7 held), NUMBERS 8 (7), IDEAS 7 (5), GAPS 9 (8), RECIPES 8 (5), PERIOD 6 (4), VERBOSE 7 (7); each file's "Counted" table and RESULTS.md |
| The same kind of claim from the separate second-look model | 22 checks; 21 held | second-look\REPORT.md ("What held on the second half"). It also says it examined "roughly 150-200 statistics" on its first half (second-look\PREDICTIONS.md) |
| Tests on made-up texts or method checks, count stated | 544 | RESULTS.md step 1: 40; CIPHERS2.md: 306 + 114 + 57 + 27 = 504 |
| Runs planned, now run | 78 | CRIB-PLAN.md: 4 families of 18 runs plus 6, run once on 26 December 2026 (CRIB-RESULT.md). Not counted in the totals above; see the update line under "The answer" |
| Settings and texts made (workload, not tests) | 9,000 settings (step 5); 13,000 settings (follow-ups); 3,200 settings (VERBOSE); 6,500 and 1,500 texts per language (RESULTS.md) | RESULTS.md "What we tried, counted"; VERBOSE.md "Counted" |
| Rows in the running list | 324 (92 "yes", 149 "no", 83 "-") before 26 December; 333 after the nine rows added for the 26 December write-ups | TRIED.csv |

Two cautions on the 4,029. CYCLES.md's 3,014 includes 1,827 control tests on plant pages, recipe pages and jar labels, so the main-group figure is 1,187. And these counts are not all the same kind of test, so adding them gives a size, not a precise number.

## How many findings would luck give us?

Three write-ups give both numbers, so we can see luck in action:

| Write-up | Tests | Passed the raw 1-in-100 bar | Expected by luck | After Holm correction |
|---|---|---|---|---|
| ALTLINES.md | 490 (exploring half) | 32 | about 5 | 7, all of them line length. None for the word `qokedy` on the first half alone (best 0.006) |
| CYCLES.md, main group | 1,187 | 28 | about 12 | 4, none at 28 to 30 days |
| CYCLES.md, controls | 1,827 | 31 | about 18 | not stated |

"Expected by luck" here is the simple sum: the number of tests times 0.01. It assumes the tests are independent, which they are not quite.

So in two groups of tests, raw hits ran about two to six times what luck gives, and most of them did not survive correction (ALTLINES.md "Counting the tests"; CYCLES.md "Counting the tests"). PLANTS-AI.md ran 32 tests and every one beat all 10,000 shuffles, so a correction "changes nothing" there (PLANTS-AI.md, last section).

For context, the outside audit the project reads (community\evidence-ledger-findings.md) grades 223 findings from about 190 rounds: 15 "Holds", 135 "Partial Support", 73 "Not interpretable". That is another project's count, and we have not re-run it.

## How I graded

Each write-up gets one of five grades. A few rules I kept to:

- "Confirmed on fresh held-back data" needs leaves nobody had looked at. The only such leaves were the 25 held back. Until 27 December 2026 they had never been opened, so no claim had this grade; eight claims earned it in the one-time run of that day (a ninth, T8, met its mark on pages already seen) (see the update above).
- "Confirmed on reused data" means a pass mark was written first and the second half agreed, but that half, or the quantity, had been seen before.
- "Exploratory only" means no confirming set, or both halves used without a split, or the write-up says so.
- "Null result" means the write-up looked for something and did not find it. A null from a weak test is still graded null, with the weakness noted.
- "Method test (known answer)" means the point of the test was to check a tool or a workflow against texts whose answer is known.

## The table of write-ups

"Plan first" says whether choices and pass marks were written down and committed before looking. "Confirming set" says what was held back or kept for a check. "Raw / corrected" is how many results passed before and after any correction. Every number carries the file in brackets. "Not stated" means I could not find it. Each date is the first date in the file, or "not dated" if there is none.

### A. The first plan and the numbered follow-ups (24 and 25 December)

| # | Write-up | Date | Question | Tests (stated, or my estimate) | Plan first | Confirming set | Correction | Raw / corrected | Headline claim | Grade |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | RESULTS.md and PLAN.md, steps 1 to 5 and follow-ups 1 to 3 | 24 Dec | Can our measures tell made-up texts apart? Did a pen habit put in the spaces? Cipher or nonsense? | 40 tests on made-up texts in step 1 (RESULTS.md); 9,000 and 13,000 settings; tests on the book not stated | Yes (PLAN.md, committed first) | None; all open leaves (the split file was made at follow-up 4, src\tie.py) | None. A 0.01 divided by N rule is written for step 8 only (PLAN.md) | No maker passed, in step 5 or the follow-ups (RESULTS.md) | Cannot tell cipher from nonsense; not a plain language; decoding not worth trying now | Null result |
| 2 | TIE.md (follow-up 4) | 24 Dec | What makes the tie between neighbouring words? | 8 claims; about 150 numbers per language and half; 600 maker settings (TIE.md "What was tried, counted") | Yes (claims committed in PLAN.md) | Second half, run once. "Fresh only for the finer questions" (TIE.md) | None | 7 of 8 held (TIE.md) | The tie is several habits; `y` then `q` is about half of it in B; it falls to a fifth or less at line ends | Confirmed on reused data |
| 3 | NUMBERS.md (follow-up 5) | 24 Dec | Could the text be numbers? | 8 claims; 1,056 number texts measured (NUMBERS.md) | Yes ("all settings fixed before any score") | Second half, once; the ten book measures were already used on both halves (PLAN.md) | None | 7 of 8 held | Not plain numbers; a code book of numbers is not ruled out | Null result |
| 4 | IDEAS.md (follow-up 6) | 24 Dec | Five ideas: shortened Latin, word symbols, fillers, pen strokes, reading order | 7 claims; about 62 cuts measured per half; 480 made-up texts (IDEAS.md "Counted") | Yes (PLAN.md) | Second half, once | No formal one. A hit had to be rarer than 1 in 100 because five ideas were tested | 5 of 7 held (2 in part) | None of the five brings a made text nearer the book | Null result |
| 5 | GAPS.md (follow-up 7) | 24 Dec | What are the real gaps between words, measured from traced ink? | 9 claims; about 82,000 inside-word gaps measured; 26 TRIED rows (GAPS.md "What was tried, counted") | Yes | Second half, measured once | None | 8 of 9 held | Three sizes of gap; sure spaces are real; the tie grows as the gap shrinks; this corrected TIE.md's two-habit reading | Confirmed on reused data |
| 6 | RECIPES.md (follow-up 8) | 24 Dec | Does the text behave like recipes? | 8 claims; about 650 texts measured (RECIPES.md "What was tried, counted") | Yes ("0 tests changed after a score") | Second half, once | None | 5 of 8 held (the 3 misses were narrow or about a badly made mark) | Not plain recipes; one medieval cookery book stands for "recipes" | Null result |
| 7 | LINESTARTS.md (follow-up 9) | 24 Dec | Why does a line avoid the first sign of the line above? | Not stated; 83 TRIED rows (rows 197 to 279, TRIED.csv) | Partly: checks, predictions and kill marks committed; three checks added after seeing numbers (LINESTARTS.md "What failed or is weak") | None fresh: "both halves had already been used" (LINESTARTS.md) | None | Habit survived the kill attempts; one kill mark was met and set aside by the authors | Lines start like the line above 6.0% of the time in A (13.4% expected) and 10.7% in B (16.0%); found first by others | Confirmed on reused data |
| 8 | PERIOD.md (follow-up 10) | 25 Dec | Is there a repeating key or period? | 6 claims; 56 made-up texts scanned; 9 or 10 scans per half (PERIOD.md "Counted") | Yes (PLAN.md) | Second half. Its access log is not in the public copy | None | 4 of 6 held (the 2 misses were side claims) | No repeating key of 2 to 120 signs that changes a few percent of signs; planted keys that strong were all flagged, one with the wrong length | Null result |
| 9 | VERBOSE.md (follow-up 11) | 25 Dec | Does a many-spellings cipher, or a number code in the book's sign order, fit? | 7 claims; 3,200 settings; 400 texts per half (VERBOSE.md "Counted") | Yes | Second half, once per language. Its access log is not in the public copy | None | 7 of 7 held | Many-spellings cipher "dead as we built it" (3 of 7 hard measures in A, 1 of 7 in B) | Null result |
| 10 | POWER.md | Not dated (round 7) | Could our cipher search have found a planted cipher? | 3 planted ciphers, each scored as truth and as search (POWER.md table); no total | Not stated | First half of the B layout only | None | The true method hit 7 of 7; the search hit 3 to 6 on plants against 0 or 1 on the book | The VERBOSE "no" has power | Method test (known answer) |

### B. Copying and word-grid tests (rounds 3 to 6, 25 December; the write-ups are not dated)

| # | Write-up | Date | Question | Tests (my estimate) | Plan first | Confirming set | Correction | Raw / corrected | Headline claim | Grade |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | STACK.md | Not dated | Do repeated runs sit stacked on each other? | 9 (results\stacking.json) | Not stated | None; all open pages | None | Not stated | About 1.1 to 1.2 times chance; thin | Exploratory only |
| 12 | NEARCOPY.md | Not dated | Do words have a one-sign twin a line or three above? | 3 (results\nearcopy.json) | Not stated | None; all open pages | None | Not stated | B 1.04 times a shuffle (z 5.7); A 1.01 | Exploratory only |
| 13 | GEOMETRY.md | Not dated; notes added 26 Dec | Where does a look-alike sit? | 9 (results\geometry.json) | Not stated | None; all open pages | None | Not stated | Against the strictest null: B 1.28 (z 8.5), A 1.13 (z 3.0) | Exploratory only |
| 14 | LABELREF.md | Not dated | Do picture labels behave like names? | 12 (results\labelref.json) | Not stated | None; all open pages | None | Not stated | By section 0.99 times chance (p 0.68); by page 1.11 times (p 0.0005) | Null result (section level) |
| 15 | GRID.md, with round 6 re-runs | Not dated | Is the tie set by one boundary sign or by the whole word? | 87: 9 + 30 + 48 (results\grid.json, grid_recheck.json, grid_robust.json) | Not stated | None; all open pages; second transliteration used for the re-run | None | Not stated | Whole word adds about 0.12 bits (about 36%); about a third smaller once page drift is taken out (README.md "Corrected") | Exploratory only |

### C. Rounds 7 to 11 (25 and 26 December; most are not dated)

| # | Write-up | Date | Question | Tests (stated or my estimate) | Plan first | Confirming set | Correction | Raw / corrected | Headline claim | Grade |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | OPENER.md | Not dated (round 7) | Are paragraph openers new words or a decorated capital? | 6 (results\opener.json) | Not stated | None; all open pages, two transliterations | None | Not stated | Once-only share 0.527 against 0.162 (z 24); 84% start with a tall sign; with it removed the rest is an ordinary word (0.68 against 0.72) | Exploratory only |
| 17 | LINEBREAK.md | Not dated (round 7) | Does the word-level tie cross a line break? | 50: 32 + 18 (results\linebreak.json, linebreak_matched.json) | Not stated | None; all open pages; known-answer prose controls | None | Not stated | About 37% crosses in the book; 95% to 121% in wrapped Latin, Italian and German | Exploratory only |
| 18 | READING.md | Not dated | What would six blind AI readers notice? | No count. 277 claims sorted, not tested (READING.md) | Not stated | None; 171 open pages | None | All six told real from scrambled | Leads for later tests; four readers said they half-remembered the published text | Exploratory only |
| 19 | SWAP.md (round 8) | Not dated | Are first-line `p` words the page's `t` and `k` words in disguise? | No count; about 27 rates; "no shuffle test was run" (SWAP.md "Caveats") | Not stated | None; all open pages | None | Not stated | Partly: yes in A, mostly an added sign in B | Exploratory only |
| 20 | PAGETAIL.md (round 8) | Not dated | Does a page pick its word-ending? | 8 spread tests (results\pagetail.json) | Not stated | None; all open pages, one transliteration | None | Not stated | In B a page leans one way on four spellings; stems move together (r 0.41 to 0.65) | Exploratory only |
| 21 | UNDRESS.md (round 8) | Not dated | With the "dressing" removed, does the tie cross the line break? | 24 (results\undress.json) | Yes ("rules fixed before any measure was run") | None; all open pages | None | Of 5 panel predictions: 2 held, 2 failed, 1 half right (STATUS.md) | The tie still stops at the line break | Null result |
| 22 | BLIND2.md (round 9) | Not dated | Can blind readers pick the next line? | No test count; 149 items, 4 readers (BLIND2.md) | Not stated | Not stated | None | Readers did not pass the qualifying round | Run says nothing about the manuscript's lines | Method test (known answer) |
| 23 | BLIND3.md (round 9) | Not dated | What gives machine-made text away? | No count; 4 makers against 46 real B pages | Not stated | Not stated | None | Not stated | A maker that picks each sign from the one before is no longer told apart in short passages | Exploratory only |
| 24 | LINEMAKER.md (versions 1 to 4) | Not dated; updated 26 Dec | Can a no-message, line-by-line maker meet the 7 hard measures? | 17 measures per scoring; 3 scorings on the second half (LINEMAKER.md) | Yes: a guess committed before each second-half run | Second half, scored 3 times (v1, v2, v3). "The second half has already been used three times" (LINEMAKER.md) | None | Hard measures on the second half: v1 4 of 7, v2 6 of 7, v3 5 of 7 | A made text with no message hits 6 of 7 hard measures | Confirmed on reused data |
| 25 | STROKES.md (round 10) | 26 Dec | Is the page lean in the ink, not the typist's reading? | No count; page test run once; 3,135 words (STROKES.md) | Partly: the counter was judged on agreement with the typing before the page test | None | None | Not stated | Page lean from the ink agrees with the typing (r 0.70; shuffled pages reach it 1 time in 2,000); first counter failed and was replaced | Exploratory only |
| 26 | UNDER.md (round 10) | 26 Dec | Does a near copy sit under its source? | 8 (results\under.json) | Partly: the 150-pixel line was fixed before the run; no other width tried | None; all open pages | None | Not stated | No extra sideways closeness. Reconciled with GEOMETRY.md in UNDER2.md (exploratory) | Null result |
| 27 | INK.md (round 10) | Not dated | Where does the ink turn darker (pen refills)? | 2 (results\ink.json) | Not stated | None; all open pages | None | Not stated | The test could not see refills (same result with each line read backwards) | Null result |
| 28 | BLIND4.md (round 10) | Not dated | Can 8 models tell real sheets from machine-made ones? | 22 claims counted (BLIND4.md) | Not stated | None; first half only | None; "many measures were counted" (BLIND4.md) | 18 of 22 claims held; 4 of 8 readers picked right | The maker breaks sign-place rules and under-reuses words | Exploratory only |
| 29 | HANDS.md (round 11) | 26 Dec | Do page settings follow the scribe's hand? | 10 (results\hands.json), plus 12 in leaf.json | Not stated | None; open B pages | None. "No correction for that is made here" (HANDS.md) | Not stated | Two of four settings do not follow the hand; the other two partly do; mostly section or place | Exploratory only |
| 30 | WIDTH.md (round 11) | Not dated | Are long spellings padding for a cramped line? | 20 (WIDTH.md "Caveats") | Not stated | None; open B pages | None | Not stated | No link inside a page | Null result |
| 31 | SHEETS.md (round 11) | Not dated | Do settings follow section, place in the book, or the folded sheet? | About 60 p-values (SHEETS.md "Caveats") | Partly ("the planned test") | None | None | Planned sheet test p 0.06; a rank check p 0.01 | Section and place cannot be told apart; a weak sign that two leaves of one sheet agree | Exploratory only |
| 32 | PLACE.md (round 11) | 26 Dec | Do `sh` and `t` drift along the line? | About 220: 186 + about 36 (PLACE.md "Caveats") | Not stated | None; "nothing here is a fresh confirmation" (PLACE.md) | None | Not stated | The drift is real and was found first by outside work; survives matched words | Exploratory only |
| 33 | CURRIER-A.md (round 11) | Not dated | Does A work like B? | About 140 (CURRIER-A.md "How many tests") | Not stated | None; open pages | "There is no correction" (CURRIER-A.md) | Not stated | Three clear differences; "borderline ones I would not lean on" | Exploratory only |
| 34 | LISTS.md | 26 Dec | Could the text be a list? | About 30 numbers set against a shuffle (LISTS.md "Caveats") | No: "No claims were written in advance" (LISTS.md) | First half only | None | Not stated | Mostly not a sorted list, glossary or inventory with one entry a line | Null result |

### D. 26 December work

| # | Write-up | Date | Question | Tests (stated or my estimate) | Plan first | Confirming set | Correction | Raw / corrected | Headline claim | Grade |
|---|---|---|---|---|---|---|---|---|---|---|
| 35 | CYCLES.md | 26 Dec | Is there a count of 28, 29 or 30 days? | 3,014: 1,187 main + 1,827 controls (CYCLES.md "Counting the tests") | Yes (plan file written first; 3 changes after made-up runs, before the real run) | None. Six zodiac pages (leaf f72) are held back and were never loaded | Holm | Main: 28 raw, 4 after Holm; controls: 31 raw | No rhythm above chance; the bathing tests missed a planted half-strength pattern every time | Null result |
| 36 | ALTLINES.md | 26 Dec | Does a bathing-page word come back every second line? | 493: 490 exploring + 3 confirming (ALTLINES.md "Counting the tests") | Yes (plan file, one dated amendment) | 5 bathing leaves of the second half, one run; "not fully fresh" because the first find used all 15 bathing pages | Holm | Exploring: 32 raw, 7 corrected (all line length). Confirming: 3 of 3 pass (0.0009 each) | `qokedy` returns two lines down; it failed the rule set in advance (0.14, needed under 0.01) | Exploratory only |
| 37 | CIPHERS2.md | 26 Dec | Do ciphers with a memory fit? | 504 text-level checks: 306 + 114 + 57 + 27 (CIPHERS2.md "Caveats") | Not stated | First half only; "not a check-half result" | None | Not stated | None of nine ciphers looks like the book | Null result |
| 38 | WORDCODE.md | 26 Dec | Could each word stand for one dictionary word? | 14 counts + 6 shuffle tests (WORDCODE.md) | Not stated | First half only | None | 13 of 14 counts inside the range of real texts | Mostly "cannot tell"; B repeats words in a row at 132% of chance | Exploratory only |
| 39 | LINEMAKER5.md | 26 Dec | Does maker version 5 come closer? | No count; 20 seeds per maker; 21 score files (my count of results\line5_scores_*) | Partly: one variant "added after reading the result, so it is not a clean test" (LINEMAKER5.md) | First half only | None | Not stated | No closer than versions 2 to 4 (0.53 against 0.24) | Null result |
| 40 | COPIALE.md | 26 Dec | Does the workflow work on a real cipher with a known answer? | About 7 runs: 1 blind pass, 3 seeds and 1 null, 1 unseal, 1 compare (COPIALE.md "How many tests") | Yes (order fixed; predictions saved before the answer was opened) | Copiale's own held-back quarter (26 of 105 pages), opened once | None | One seed in three failed | Partly read: 45% of words found against a mark of 50% | Method test (known answer) |
| 41 | BENCHMARK.md, BENCH-RUN.md, BENCH-SCORE.md | 26 Dec | Does the whole workflow work on 24 texts with known answers? | 24 texts, one blind run (BENCH-SCORE.md) | Yes (pass mark of 20 of 24 set in advance) | Each text had 20% of pages held back; the answer key was opened once and is now public | None | 10 right, 4 partly, 18 of 48 points | Did not reach the pass mark; called two real messages meaningless | Method test (known answer) |
| 42 | CRIB-PLAN.md | 26 Dec | Do proposed plant names fit herbal-page words? | 78 runs planned (18 x 4 + 6); proof on 500 planted no-link cases, 4 false leads (CRIB-PLAN.md) | Yes (frozen command, fixed marks) | Not yet run on the manuscript when this page was written | Bonferroni (0.01 divided by 18, or by 6), planned | Not yet run | A plan and a proof on a planted herbal | Method test (known answer) |
| 43 | PLANTS-AI.md | Not dated | Do three AI models name the same plants? | 32 (PLANTS-AI.md) | Not stated | None; 88 open plant pages | None needed: all 32 beat all 10,000 shuffles | 32 of 32 | Models agree far above chance; this does not show the names are right | Exploratory only |
| 44 | PLANTS-SOURCES.md | Not dated | Who proposed which plant? | No tests; data only | n/a | n/a | n/a | n/a | 916 proposals for 125 page sides | Not graded (data only) |
| 45 | counts\README.md | Not dated | Can petals and leaves be counted? | No count; 10 pages, 2 AI counters | Not stated | None | None | Leaves matched on 8 of 9 pages | Counting works for leaves; not yet compared with the text | Exploratory only |
| 46 | second-look\REPORT.md (a separate model) | Not dated | What makes the tie? | 22 formal checks; roughly 150 to 200 statistics on its first half (second-look\PREDICTIONS.md) | Yes (predictions written before its second half) | Its own second half, a different split (42 and 42 leaves, its own seed) | Not stated | 21 of 22 held | The tie is made one sign at a time and broken by drawings and line ends | Confirmed on reused data |
| 47 | skills\README.md (smoke tests) | 26 Dec | Does the early stop work on known texts? | 6 first-look runs (skills\README.md "How many tests") | Yes (marks fixed first) | First half of the Voynich text; each test text has 20% held back | None | 3 of 3 known texts right; one extra plain-Latin text missed | The first two skills work on plain, swapped and random texts | Method test (known answer) |
| 48 | NEIGHREP.md | 26 Dec | Which kinds of text give both the book's neighbour-repeat ratio (1.45) and its raw rate (about 1 in 100)? | 192 (64 cells x 3 measures) + 13 planted-check cells (NEIGHREP.md "Counting the tests") | Yes (NEIGHREP-PLAN.md, results\neighrep_plan.json) | First half only | Holm reported (none pass; 2,000 resamples cannot go below about 0.19); verdict uses a pre-set 95% range | 0 of 64 cells match both; 13 of 192 tests inside the range; 3 of 3 planted checks pass | Nothing: no kind tried gives both numbers; only planted word doubling in Latin did | Exploratory only |

### E. Pages that run no tests

These were read, and they hold no test count of their own: STATUS.md, SUMMARY.md, CLAIMS.md and README.md (summaries); KNOWN.md, SEARCH.md, IMAGES.md, LINESTARTS-SEARCH.md and SOURCES.md (searches of other people's work; IMAGES.md says "no programs were run"); BRAINSTORM.md, CROSS-MODEL.md and ROUND3.md to ROUND12.md (13-model panel answers that design tests; the tests they led to are in the rows above); COMMUNITY.md and community\*.md (ideas from outside, including the outside audit); HANDOFF.md, CONTRIBUTING.md, REDDIT.md, TEST-REQUEST.md, BENCHMARK.md; the 11 skill files in skills\; the data READMEs; graph\README.md; and the reader and answer files in reading\ and results\blind and results\read2.

graph\README.md holds the project's own grading of its findings: 34 "well supported", 95 "fair", 25 "weak", 10 "withdrawn" (graph\README.md, counts block). That grading is not the one in this ledger.

## Every positive claim the README makes now, with its grade

This table quotes README.md as it stood before 26 December's rewording. Rows 12, 14, 15, 18 and 19 have since been reworded to match their evidence (see the next section). Where a row has a "found first by others" source, our test repeated it. The 311-language figures are from the outside paper (KNOWN.md), not our count.

| # | README claim | Our number | Rests on | Grade |
|---|---|---|---|---|
| 1 | Not a plain language written letter for letter | Letters 2.0 against 2.77 to 6.14 in 311 languages | RESULTS.md; outside paper (KNOWN.md). No planted check yet (STATUS.md, "Smaller items still owed") | Exploratory only |
| 2 | Words are built from slots (front, middle, ending) | none | Outside work; our own slot-order number held in both halves (NUMBERS.md) | Confirmed on reused data |
| 3 | The tie exists; `y` then `q` is nearly half of it in B | About 0.25 bits in B | TIE.md | Confirmed on reused data |
| 4 | The tie nearly stops at a line end | Cut to a fifth or less | TIE.md (a small leftover in B on the second half) | Confirmed on reused data |
| 5 | The word-level tie does not cross a line break; it does in prose | B: 24% crosses; prose 95% to 121% | LINEBREAK.md, UNDRESS.md | Exploratory only |
| 6 | A line avoids starting with the same sign as the line above | 0.45 (A) and 0.67 (B) of chance | LINESTARTS.md, IDEAS.md | Confirmed on reused data |
| 7 | `sh` commoner early in a line, `t` late | `sh` 40% to 24%; `t` 25% to 39% | PLACE.md | Exploratory only |
| 8 | Paragraphs open with a tall sign; first line packed with `p` and `f` | 83% to 87% of openers; about 14 times the usual rate | OPENER.md, SWAP.md | Exploratory only |
| 9 | A paragraph's first word is once-only, but without the tall sign it is an ordinary word | Once-only 3 to 4 times chance | OPENER.md | Exploratory only |
| 10 | In B each page leans one way on four spellings, and unrelated words lean together | r 0.41 to 0.65 | PAGETAIL.md | Exploratory only |
| 11 | That lean is in the ink, not the typist's reading | r 0.70 | STROKES.md | Exploratory only |
| 12 | The page settings mostly do not follow the scribe | 2% to 3% of the variation for two of the four | HANDS.md | Exploratory only |
| 13 | Long spellings are not padding for a cramped line | No link line by line | WIDTH.md | Null result |
| 14 | Near copies are common but mostly chance; a near copy does not sit under its source | B 1.04 times a shuffle; A none | NEARCOPY.md, UNDER.md | Exploratory only |
| 15 | A made text with no message meets 6 of 7 hard measures on the second half | 6 of 7 | LINEMAKER.md | Confirmed on reused data |
| 16 | A many-spellings cipher as we built it does not fit, and the search could have found one | 1 of 7 on the book; 3 to 6 of 7 on planted | VERBOSE.md, POWER.md | Null result |
| 17 | Not a sorted list, glossary or inventory (first half only) | 0.07 to 0.09 against 0.12 to 0.14 | LISTS.md | Null result |
| 18 | A differs from B in three ways | `m` ends its line 46% (A), 81% (B) | CURRIER-A.md | Exploratory only |
| 19 | Picture labels do not behave like names | 0.99 times, section level | LABELREF.md | Null result (section level) |
| 20 | Who proposed which plant | 916 proposals for 125 pages | PLANTS-SOURCES.md | Not graded (data only) |
| 21 | The workflow did not reach its pass mark on 24 known-answer texts | 10 of 24 right; 18 of 48 points | BENCH-SCORE.md | Method test (known answer) |
| 22 | No repeating key of 2 to 120 signs | Both halves; planted keys of a few percent of the signs all flagged, one with the wrong length; weaker ones missed | PERIOD.md | Null result |
| 23 | A real homophonic cipher (Copiale) shows none of the Voynich's extra order | One cipher | COPIALE.md | Method test (known answer) |
| 24 | No 28, 29 or 30 day count (bathing tests weak) | 3,014 tests, Holm | CYCLES.md | Null result |
| 25 | Nine ciphers with a memory do not fit (first half only) | 1.6 to 2.7 of 10 measures | CIPHERS2.md | Null result |
| 26 | Maker version 5 is no closer (first half only) | 0.53 against 0.24 | LINEMAKER5.md | Null result |
| 27 | `qokedy` returns two lines down; unexplained and not a lead by the rule set | 493 tests, Holm | ALTLINES.md | Exploratory only |
| 28 | The tie is stronger in B than in any ordinary book we measured (intro) | About 0.25 bits | TIE.md, RESULTS.md | Exploratory only |

The README's "Ruled out" list (plain numbers or data, plain recipes, shortened Latin, word symbols, fillers, pen-stroke splits, other reading orders) rests on NUMBERS.md, RECIPES.md and IDEAS.md, all graded "Null result" above.

## Claims that should be worded more carefully

These rest on exploratory-only or reused-data evidence, or the README leaves something out. Listed from the most to the least serious.

Items 1 to 5 were reworded on 26 December 2026 in README.md, SUMMARY.md and STATUS.md, using the numbers below, re-checked against the write-ups. The near-copy claim and the label claim also moved under "Open" in the README. Items 6 to 8 are not yet reworded.

1. The README says near copies "do not sit under the word they copy". UNDER.md says that, and GEOMETRY.md finds aligned look-alikes 1.13 to 1.28 times the strictest yardstick (z 3.0 and 8.5). Both pages say the two tests "have not been reconciled". The claim should say the tests disagree. Settled since, 26 December 2026: [UNDER2.md](UNDER2.md) finds that a near copy does not sit directly under the word it copies; look-alikes line up just as much five lines apart as one (exploratory, first half only).
2. "The page settings mostly do not follow the scribe: 2% to 3% for two of the four." HANDS.md's own table shows the other two do partly (19% for ch/sh, 41% for one e / two e), and section and place in the book cannot be told apart (SHEETS.md). Say "two of four".
3. The label row quotes only the section-level figure (0.99). LABELREF.md also finds the page level at 1.11 times chance (p 0.0005) and calls it same-page word reuse. The README should give both.
4. "6 of 7 hard measures on pages it was not fitted on." The second half has been scored three times, and version 2 is the best of the versions scored on it. The README table says the half "is no longer a fresh check", but the opening paragraph and "The problem in one minute" do not.
5. "A differs from B in three ways." CURRIER-A.md ran about 140 comparisons with no correction, A is mostly one section and one scribe, and the page itself calls the borderline ones not worth leaning on.
6. The "Holds up" list is headed "checked on both halves of the open pages". LINEBREAK, UNDRESS and STROKES used all open pages with no split, so "both halves" is not shown for them. PERIOD does have both halves.
7. Rows 7 to 12 and 14 (PLACE, OPENER, PAGETAIL, STROKES, HANDS, NEARCOPY, UNDER) were run on all open pages with no pass mark written first and no correction. They are real measurements, not confirmed claims. "We measured" fits better than "holds".
8. Row 1 (not a plain language). The strong support is from the outside paper. Our own check has no planted-text control yet; STATUS.md lists one as owed.

## How often each split has been used

The files are `data\tie_split.json` (38 first-half leaves and 38 second-half leaves; seed 20261224) and `data\holdout.json` (25 held-back leaves, 56 pages, about 22% of words; seed 408).

### Second half ("check", 38 leaves): used 11 times in confirming runs, plus all-open-leaf use

| Use | Write-up | Evidence |
|---|---|---|
| 1 | TIE.md, once | Log `logs\tie_check_half_access.log`: 4 entries, 24 Dec 21:28 to 21:31 |
| 2 | NUMBERS.md, once | `logs\numbers_check_half_access.log`: 2 entries, 22:13 and 22:19 |
| 3 | GAPS.md, once | `logs\gaps_check_half_access.log`: 1 entry, 22:37 |
| 4 | RECIPES.md, once | `logs\recipes_check_half_access.log`: 2 entries, 23:01 and 23:05 |
| 5 | IDEAS.md, once | `logs\ideas_check_half_access.log`: 7 entries, 23:12 to 23:21 |
| 6 | PERIOD.md, once | Write-up says "second half"; its log is named in `src\period_common.py` but is not in the public copy |
| 7 | VERBOSE.md, once per language (2 runs, counted here as one use) | Write-up says so (VERBOSE.md "Counted"); log `src\verbose_run.py` names is not in the public copy |
| 8 to 10 | LINEMAKER.md versions 1, 2 and 3 | Result files `results\line_full_check_B.json`, `line2_full_check_B.json`, `line3_full_check_B.json`; LINEMAKER.md says "used three times" |
| 11 | ALTLINES.md, on 5 of the 38 leaves (the bathing leaves f76, f77, f78, f81, f84) | `results\altlines_confirm.json`; "not fully fresh" (ALTLINES.md) |

Five of these (rows 1 to 5) ran within about two hours on one evening, 24 December, by the log times above. A twelfth use, LINESTARTS.md, used all open leaves, so it touched this half without a split.

About 22 more write-ups used all open leaves, which includes this half, with no split: RESULTS.md (steps 3 to 5), LINEBREAK, UNDRESS, GRID, GEOMETRY, NEARCOPY, STACK, LABELREF, OPENER, SWAP, PAGETAIL, STROKES, UNDER, INK, HANDS, SHEETS, WIDTH, PLACE, CURRIER-A, CYCLES, READING and PLANTS-AI.

Because the tie and the ten book measures had already been measured on all open leaves before the split was made, TIE.md says the half was "fresh only for the finer questions" (TIE.md "How the leaves were used"; PLAN.md says the same for follow-ups 5 and 6). By any strict reading, this half stopped being fresh on 24 December.

The separate second-look model used its own split of the open leaves (seed 20251224, 42 and 42 leaves, second-look\PREDICTIONS.md). That does not make fresh data, since the leaves overlap.

### First half ("explore", 38 leaves): used by 16 write-ups with a split, plus all-open use

It is meant for exploring, so heavy use is expected. TIE, NUMBERS, IDEAS, GAPS, RECIPES, PERIOD and VERBOSE explored on it. LINEMAKER and LINEMAKER5 fitted on it. CIPHERS2, WORDCODE and LISTS used only it. BLIND4 used only it. ALTLINES explored on 3 bathing leaves of it (f75, f79, f82). POWER used its B layout. skills\README.md ran its first look on it twice. In addition, LINESTARTS and the 22 all-open write-ups above used it without a split.

### Held-back leaves (25 leaves): opened for analysis 0 times

- `logs\heldback_access.log` has 7 entries, all on 24 Dec between 16:28 and 16:32, all during setup: loader checks against whole-book totals (6) and a word count per section (1). RESULTS.md says none of these steps loaded them.
- No write-up reports a result from the held-back leaves. The plan for opening them is in PLAN.md step 8: one go per idea, a pass bar of 0.01 divided by N, and a pass in both languages. LINESTARTS.md describes a clean test there but did not run it.
- They are not secret from the world. Outside papers measured the whole book, and the project says it has read them (PLAN.md "The held-back pages"; SEARCH.md).
- Other held-back parts are separate: Copiale's 26 of 105 pages (opened once, COPIALE.md) and 20% of each of the 24 benchmark texts (BENCH-RUN.md). The benchmark answer key is now public, so those 24 texts are used up for testing the workflow.

## Rules from 26 December 2026

These four rules apply to every test from 26 December 2026 on.

1. One running count of tests. Every new write-up says how many tests it ran on the real book, and adds a row to `TRIED.csv` (the project's running list, in its existing columns). The running total starts from this ledger: at least about 4,250.
2. Plan first, then correct for the number of tests. Every new test writes down its choices and pass marks in a dated plan file before any real result is looked at. It then corrects for the number of tests it runs, using the Holm method, and reports the passes before and after that correction side by side.
3. The second half of the pages is no longer called a confirming set. It has been used 11 times. Results on it are labelled "reused pages", never "confirmed".
4. The held-back leaves are opened once only. That happens only for a short list of claims that are fixed and published in advance, each with its pass mark, and only with the project owner's yes. After that one opening they count as open pages, and nothing on the manuscript can be called fresh again unless new held-back material exists.

Two more suggestions from this ledger are not rules yet: put one of the five grades beside every claim in README.md, and have the loader write every use of the first half, the second half and the held-back leaves to one log (today five logs exist and two are missing from the public copy).

## Caveats

- This is a reading and counting job. I did not re-run anything. I read in full, or in the sections that matter, the write-ups in the table, the README, STATUS, the follow-up "counted" tables, the plan's step 8 and its claim sections, and the logs. I only skimmed by header and keyword search the long panel pages (ROUND3 to ROUND12, BRAINSTORM.md), PLAN.md as a whole, `community\evidence-ledger-findings.md`, and the reader outputs in `reading\`. A test count hiding in those pages would be missed.
- "Stated" counts are in different units: tests, comparisons, p-values, claims, text-level checks. I add the real-book ones as a size, not a precise number. The "estimated" figures count entries with a z or p value in the saved files. They can be lower than the true number (for example `results\sheets.json` shows 10 p entries, while SHEETS.md says about 60) and can double count when a file repeats a test with a variant.
- Several write-ups have no date. I used the first date in the file, and "not dated" where none exists. I did not use git history.
- Grades are my judgement from what each page says about itself. Another reader could grade some a step up or down.
- I did not read any file named crib_real*, any2_* or SKILLS-FIX*, nor the folders data\benchmark2 and data\benchmark2_key. README.md says the plant-name run is "under way". Whatever it has found is not in this ledger, and when it is done its 78 tests should be added.
- The two missing access logs (PERIOD and VERBOSE) may exist on the working machine and simply not have been published. I only saw the public copy.
- The "expected by luck" sums assume independent tests. Many of these tests share data, so the true spread of luck hits is wider and I can't give it.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046
- The two writing styles A and B are described in Currier 1976, https://www.voynich.nu/extra/curr_main.html
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of Statistics, 1979, https://www.jstor.org/stable/4615733 (as cited in ALTLINES.md)
- Letter-predictability comparison against 311 languages: Lindemann and Bowern 2020, https://arxiv.org/abs/2010.14697 (as cited in README.md)
- Copying-method comparison: Timm and Schinner 2020, https://doi.org/10.1080/01611194.2019.1596999 (as cited in README.md)
- The outside audit used for context: the Evidence Ledger by Reddit user lit1337, https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit (as cited in community\evidence-ledger.md; we have not re-run it)
- The Bonferroni correction is named in CRIB-PLAN.md; it is a standard method and I did not use any source for it.
- Every other number comes from the project's own public write-ups and result files named in brackets above.

## Counted apart: tests on made-up books

- Round 29, the fake book test (28 December 2026): 108 answers on 26 made-up books. No manuscript page was read, so the count of tests on the book does not go up ([ROUND29-RESULT.md](ROUND29-RESULT.md)).
- Round 32, real ciphers and the line habit (28 December 2026): 50 answers on 40 made-up cipher books. No manuscript page was read ([ROUND32-RESULT.md](ROUND32-RESULT.md)).

AI wrote and ran this, and no person has checked it.

Update, 29 December 2026: Round 56 ([ROUND56-RESULT.md](ROUND56-RESULT.md)) was a review with made-up books. It read nothing from the manuscript and adds no counted test. The verdict of Round 53 stays "lead", but its page now says that favourite pairs can give the same result.

Update, 29 December 2026: the flair part of the word model ([weights/README.md](weights/README.md)) is a description made by exploring. It adds no counted test.

Update, 29 December 2026: Round 50, hidden paths, adds 5 counted tests on the book (three nothing, two leads) and 22 reported figures ([ROUND50-RESULT.md](ROUND50-RESULT.md)). The floor rises to at least about 5,671.

Update, 29 December 2026: Round 58 ([ROUND58-RESULT.md](ROUND58-RESULT.md)) used made-up books only. It read nothing from the manuscript and adds no counted test. It explains the second lead of Round 50 with a plain habit (corrected the same day: pairs reused from nearby, not from anywhere); the verdict of that run stays "lead".

Update, 29 December 2026: Round 59, one sign for one letter under five ways of cutting the signs, adds 10 counted tests on the book (all nothing, one of them close to the mark) and 20 planned figures; its files hold 110 ([ROUND59-RESULT.md](ROUND59-RESULT.md)). The floor rises to at least about 5,681. Round 62 used made-up books only and adds none.

Update, 29 December 2026: Round 60, order between words two apart, adds 3 counted tests on the book (all nothing) and 48 reported figures ([ROUND60-RESULT.md](ROUND60-RESULT.md)). The floor rises to at least about 5,684.

Update, 30 December 2026: Round 63 so far (the library of made-up books, the fit and the key search, [ROUND63-KEYSEARCH.md](ROUND63-KEYSEARCH.md)) used made-up books only. It read nothing from the manuscript and adds no counted test.

Update, 30 December 2026: a count of how far the two typed copies disagree, sign by sign ([src/noise_copies.py](src/noise_copies.py), numbers only, exploration through the door). Running text: 2.6 sign edits per 100 signs between the copies (style A 3.3, style B 2.3); labels and ring text 7 to 11. It is an exploration, counted apart, and adds no counted test. It sets the share of wrong signs the key search's judge must stand before the real run.

Update, 30 December 2026: Round 66, the lists of single signs and the letters on 1r tested as keys, adds 16 counted tests on the book (11 nothing, 5 cannot tell, no lead) and 32 reported figures ([ROUND66-RESULT.md](ROUND66-RESULT.md)). The floor rises to at least about 5,700.

Update, 30 December 2026: Round 67, the margin sign as the answer for one word of its line, adds 2 counted tests on the book (both nothing), each the best of 12 tries, and 6 reported figures ([ROUND67-RESULT.md](ROUND67-RESULT.md)). The floor rises to at least about 5,724.

Update, 31 December 2026: Round 65, one key search on the manuscript with its repeat on the second typed copy, adds 2 counted tests on the book (style A cannot tell, style B nothing, no lead), each the best of 24 ways of reading ([ROUND65-RESULT.md](ROUND65-RESULT.md)). The floor rises to at least about 5,726. Two loops of exploration the same day counted about 1,770 more figures on the book without marks ([OBJECTIVE.md](OBJECTIVE.md)); they are not tests and are not in the floor.

Update, 1 January 2027: the Round 72 engine ran once on the book as exploration, without marks: about 136,000 ways of cutting, each measured, and 13 key fits, beside 20 copies with no message ([README.md](README.md)). A third loop of exploration counted about 1,500 more figures, and one table of word ends against word starts was counted. None of these is a counted test, so the floor stays at about 5,726; but the number of looks at the first typed copy is now very large, which is why anything that stands out must be checked once on the second typed copy.
