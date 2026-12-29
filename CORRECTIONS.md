# Do our own pages contradict each other?

27 December 2026. Three AI reviewers listed 88 contradictions between this project's pages (38, 36 and 14).

## The answer

With repeats merged, the 88 come to 63. Of those, 42 are real, 10 are not real, and 11 are differences the pages already explain.

All 42 real ones have been dealt with. One was in an old row of TRIED.csv. Old rows are never changed, so a new row corrects it.

Most of the real ones are a summary page saying more than its detail page. No result file was changed and no test was re-run. Every fix makes a claim weaker or clearer, or updates one that was out of date.

## How it was checked

Each quote was looked up in both files. Where they differed, the detail page, the result file or the code decided. Summary pages were reworded. Dated result pages kept their wording and got a short dated note. RESULTS.md was treated as a summary page, so three of its lines were reworded.

A cause was found for the one difference marked "not sure why" (row 16).

The quotes were nearly all exact. Two were credited to the wrong file. The merging and the verdicts are one AI model's judgement.

## The table

| No. | What conflicted (files) | Verdict | What was changed |
|---|---|---|---|
| 1 | Does the tie between words stop at a line end? "Gone", "nothing" and "resets" against "cut to a fifth or less" (RESULTS, CLAIMS, SUMMARY, STATUS, LINEBREAK against TIE) | Real | RESULTS, CLAIMS, SUMMARY and STATUS now say mostly lost. Dated note in LINEBREAK. |
| 2 | Is there copying from nearby lines? 1.1 to 1.2 times chance against 1.04 and 1.01 (LINESTARTS against NEARCOPY, CURRIER-A) | Real | Dated note in LINESTARTS. STATUS now says it was line maker version 2 whose fit set copying to zero. |
| 3 | Look-alike words one line up: "strictest shuffle", still open (CLAIMS against GEOMETRY, UNDER2) | Real | CLAIMS row marked corrected. The code confirms the old shuffle moved words between lines. |
| 4 | "Ruled out" used for ideas tried on the first half only, or in one design (SUMMARY, CLAIMS, STATUS against LISTS, CIPHERS2) | Real | New label "does not fit" in SUMMARY and CLAIMS; rows reworded, also in STATUS. |
| 5 | "Holds up, checked on both halves" against tests with no split (README against TESTS-LEDGER, SHEET-AUDIT) | Real | README heading and items now say what each rests on, and that the second half is not fresh. |
| 6 | How often the second half was used: "several times", three times, 11 times (CLAIMS, LINEMAKER5 against TESTS-LEDGER) | Real | CLAIMS now says 11. LINEMAKER5 left alone: its "three times" counts line-maker scorings only. |
| 7 | Plain language "ruled out" while our own planted check is still owed (STATUS against TESTS-LEDGER) | Real | STATUS and README now say so. |
| 8 | The tie is "the same on every page and for every scribe" (CLAIMS, RESULTS against TIE section 5) | Real | CLAIMS and RESULTS reworded; dated note in TIE. First half: bathing pages 0.34, herbal 0.20. |
| 9 | Do page habits follow the scribe? "With the scribe" against "mostly not" (README, CLAIMS against HANDS, RESHEET-RESULT) | Real | Both now say: two of four show no sign of it, one partly does, one cannot be told. |
| 10 | Page habits in style A against style B (SHEET-RESULT against PAGETAIL) | Not real | Different measures. No change. |
| 11 | Sheets matter against sheets do not (SHEET-RESULT against FAVOURITES) | Already explained | SHEET-RESULT explains it. Pointer added in FAVOURITES. |
| 12 | "Three separate looks point the same way" on sheets (README against SHEET-RESULT, ROUND15) | Real | README now says the looks are not independent, and that three readers contradicted one lead. |
| 13 | Sheet against depth in the gathering (README, SHEET-RESULT) | Already explained | README already limits it to style A plant pages. No change. |
| 14 | Two sides of one leaf agree, or do not (CLAIMS against CURRIER-A, SHEET-RESULT) | Real | CLAIMS now says style B only, and that the later look was too weak to test it. |
| 15 | Weak sheet effect against a clear one (SHEETS against SHEET-RESULT) | Already explained | SHEET-RESULT explains it. No change. |
| 16 | Repeating the word just before: 1.45 against 1.32 times chance (FAVOURITES, WORDCODE), and "about chance" (RESULTS) | Real | Cause found in the code: 1.45 counts pairs inside a line, 1.32 also counts pairs across line ends. RESULTS shuffled each line, not the page. Notes in all three, README reworded. |
| 17 | The 1.45 is given for all of style B, but herbal and text-only pages show 1.00 and 1.01 (README, STATUS, SUMMARY against FAVOURITES) | Real | All three now say so. |
| 18 | Pass mark of 0.73 in a held-back plan against 1.45 | Not real | The plan's claim is "more than any real prose", which is a different bar. Plan not touched. |
| 19 | Is a paragraph's first word an ordinary word? (OPENER against UNDRESS) | Not real | One looks in the whole text, the other on the same page. STATUS now gives both. |
| 20 | "Our best cipher hit 1 of 7" (STATUS, CLAIMS, LINEMAKER against VERBOSE) | Real | The number code hit 4 of 7 in style B and 5 of 7 in style A. STATUS and CLAIMS corrected, note in LINEMAKER. |
| 21 | The line-break test: clear, or too weak? (README, CLAIMS, LINEBREAK against CIPHERS2, WORDCODE) | Real | Added: on half the pages it cannot tell the book from wrapped text. |
| 22 | The tie is "the hardest thing to copy" (SUMMARY against TIE, VERBOSE) | Real | SUMMARY reworded: one simple rule copies it. |
| 23 | Near copies as a hint of nonsense (RESULTS hint 2 against its follow-up 6) | Real | Note added in RESULTS. |
| 24 | Ciphers with a memory "never built" (CLAIMS against CIPHERS2) | Real | CLAIMS now says built, does not fit, first half only. |
| 25 | Two different rules for a "hit" (LINEMAKER against LINEMAKER5) | Already explained | LINEMAKER5 explains it. No change. |
| 26 | 3,200 settings against 800 (SUMMARY against VERBOSE) | Real | 800 for each style; 3,200 counts two makers and two styles. SUMMARY fixed, note in VERBOSE. |
| 27 | Table and card: "worse than copying", linked to a page about other people's tests (SUMMARY against KNOWN) | Real | SUMMARY now links our own scores (a little worse than our copying text) and credits the others separately. |
| 28 | "No decoding" against name tests | Not real | Planned tests with pass marks; no reading was made. No change. |
| 29 | Extra p on a paragraph's first line: on top, or swapped (SWAP, STATUS, UNDRESS) | Not real | The third page only used a trial rule. No change. |
| 30 | Line habits "the same" in style A and all through the book (CLAIMS against LINESTARTS) | Real | CLAIMS now covers the line-start habit only, and says it is weak in star pages and not seen in cosmological pages. |
| 31 | TIE points withdrawn elsewhere but still standing (TIE, RESULTS, GAPS) | Real | Notes in TIE, RESULTS and GAPS. |
| 32 | Word order: "under 1%", "almost none", 1.1% to 2.2% (KNOWN against RESULTS) | Real | KNOWN gives both figures and says weak, not absent. |
| 33 | The plant-stalk argument is stated as sure, then doubted (TIE) | Real | Note in TIE. It holds only if the scribe wrote straight across. |
| 34 | A published cipher's tie: near zero against 0.260 (KNOWN, SEARCH) | Not real | Two different ciphers. One of the quotes was given to the wrong file. No change. |
| 35 | "Every key we planted was found" (README, TESTS-LEDGER, RESULTS against PERIOD, VERBOSE) | Real | Reworded in all three, also CLAIMS and SUMMARY; note in PERIOD. Weak keys were missed, one got the wrong length, one in 27 slipped past. |
| 36 | Salt search: a plain "nothing" against one close pass rule (README against SALT-RESULT) | Real | README now gives the close figure and says which rule the verdict rests on. |
| 37 | Recipe labels against drawings: 39 and 39 called firm, a third count called undone (FINDINGS, ROUND15 against BLINDCOUNT) | Real | FINDINGS updated, note in ROUND15. The folio 67 recto description was already corrected in PAGES. |
| 38 | Held-back leaves "never used" against two plans to open them (BACKLOG) | Real | BACKLOG rule 5 reworded. |
| 39 | Crosses on the last page stated as fact, though that leaf is held back (FINDINGS) | Real | Now given as other people's reading, not checked by us. |
| 40 | BACKLOG says every item needs picture counts, and that the recount is still to do | Real | Both lines corrected. |
| 41 | Scribe 2 and the `-aiin` share | Not real | One figure is an average over sections, the other is one section. No change. |
| 42 | Leaf agreement of 0.24 against 0.62 (HANDS) | Already explained | HANDS and CLAIMS give both and say the pages left out differ. I'm not sure why it moves so much. |
| 43 | Narrow letters and the double e (WIDTH against STROKES) | Already explained | Already corrected in STROKES, CLAIMS and WIDTH. |
| 44 | Split words: 0.169 against 0.128 (RESULTS) | Not real | The measure shrinks with less text. No change. |
| 45 | Whose second typed copy? (OPENER against KNOWN, ALTLINES) | Real | It is Takahashi's. Note in OPENER. |
| 46 | Number of models: 12, 9, 11 and 13 (README, ROUND16) | Already explained | Twelve asked, nine answered blind, eleven with pictures; thirteen is another panel. README now says so. |
| 47 | The verbose cipher "best fits the book's look" (BENCH2-SCORE against VERBOSE) | Real | Note in BENCH2-SCORE. |
| 48 | A real cipher shows no extra order, without saying it was one cipher (README against COPIALE) | Real | README now says one. |
| 49 | "Confirmed" against "no claim is confirmed" (CLAIMS against TESTS-LEDGER) | Already explained | Different meanings. A line in the CLAIMS label table now says so. |
| 50 | LINEMAKER5 against FAVOURITES on lopsided pages | Already explained | The page says "half right". No change. |
| 51 | Scribe 2's habits change between sections (TRIED row 336 against HANDS2) | Real | Old row kept, by rule. New row 350 corrects it. |
| 52 | "Three clear exceptions" against "apparent" (CURRIER-A) | Real | Note in CURRIER-A. |
| 53 | Does the evidence lean to a message? (RESULTS, STATUS) | Not real | RESULTS says there is no lean. No change. |
| 54 | Label words "used once in the whole book" (FINDINGS against the label count) | Real | Now: 96 of 143 never occur in the running text compared. |
| 55 | TRIED.csv size: 347 against 349 rows (README) | Real | README now says 349. |
| 56 | Test total of 4,250 against 5,485, and "only two write-ups used a correction" (TESTS-LEDGER) | Real | Top of the page now gives both figures and dates the old statement. |
| 57 | "Everything from the latest session" (README, FINDINGS) | Real | Now "most of", with what is left out. |
| 58 | "Hands" used for writing styles and for scribes (OPENER, GRID, NEARCOPY, SUMMARY) | Real | Notes in three pages; SUMMARY reworded. |
| 59 | Zodiac test names: star names or planet names (FINDINGS against ZODIAC-RESULT) | Real | FINDINGS corrected to sign, month or planet names. |
| 60 | Labels on their own page: 1.11 times chance, or no lift (LABELREF against RECIPE-RESULT) | Already explained | Whole book against ten pages. README now says so. |
| 61 | Old readings left in HANDS2 | Already explained | Already marked corrected there. No change. |
| 62 | Different "what's next" lists (README against STATUS) | Real | STATUS now points to the held-back run first. |
| 63 | Slips in how the work was done | Not real | Already on record, and not contradictions. No change. |
| 64 | Round 21 called a "lead" when its own plan gave "cannot tell" (ROUND21-RESULT against ROUND21-PLAN) | Real | Correction at the top of ROUND21-RESULT; README and STATUS now say "cannot tell". Found by an outside review, 28 December 2026. |
| 65 | Round 21 said no held-back leaf was touched; it read a whole-book file that includes them, reserve leaves among them (ROUND21-RESULT against HELDBACK-PLAN) | Real | Correction at the top of ROUND21-RESULT; note in STATUS. |
| 66 | Round 24 called a "lead" on a one-sided rule with no meaningless text beside it (ROUND24-RESULT) | Real | Note at the top of ROUND24-RESULT; README and STATUS now say "cannot tell". |
| 67 | Round 23 "closes that form of the idea" (STATUS against ROUND23-PLAN, Limits) | Real | Note at the top of ROUND23-RESULT; STATUS now says which codes it closes. |
| 68 | "It works on real books and on made-up ciphers" (STATUS against WORDORDER, Honest limits) | Real | STATUS now says what was tested and what was not. |
| 69 | Front-page list stale: tools "being built", held-back run "comes next", Rounds 23 and 24 missing (README) | Real | README list brought up to date. |
| 70 | "9 confirmed on pages nobody had tested before": T8's late sheets are open pages (HELDBACK-RESULT against HELDBACK2-PLAN) | Real | Correction at the top of HELDBACK-RESULT; README and STATUS reworded. Found by the second outside review. |
| 71 | Claim 5 "keeps its old grade" though the open-page 1.45 is outside the fresh range 0.51 to 1.23 (HELDBACK-RESULT, README, STATUS) | Real | Correction at the top of HELDBACK-RESULT; notes beside the 1.45 in README and STATUS. |
| 72 | Claim 4 "page spelling settings" pools three sections and two scribes (HELDBACK-RESULT) | Real | Correction at the top of HELDBACK-RESULT. |

## Found along the way

- STATUS.md and SUMMARY.md said verbose-cipher and code-book texts "have not been tried yet". NEIGHREP.md tried them the same day, and none gave the 1.45. Both pages now say so.
- README.md said the page spelling leans are in the ink. STROKES.md checked two of the four. README.md now says two.
- TRIED.csv row 336 says scribe 2's habits change between sections. HANDS2.md now says we cannot tell. The old row stays as it was, and a new row 350 corrects it.
- PARAEND-RESULT.md counted title, centred, right-hand and free-floating lines as ordinary last lines (the plan never mentioned line kinds). 8 of the 11 one-word endings are such lines; among ordinary last lines it is 3 of 601. It also said titles "would drop out of the count"; they are in it. Found by the third outside review, confirmed with `src/paraend_kinds.py`. A note is at the top of the page.
- The ink check in `src/paraend_ms.py` and `src/paraend_ink.py` reads a word-position file kept outside this repository, not through the loader. It holds open pages only and only its ink columns are used, but the read is not logged and others cannot repeat it. STATUS.md also said the ink widths "agree"; they use the same paragraph marks, so they do not check where paragraphs end.
- The run-once guards of `paraend_ms.py`, `pairs_ms.py`, `returns_ms.py` and `tie3_ms.py` only check that a result file is absent, so a crash after reading would allow a second run. None was run twice. Three of them were never run at all.
- PROOFS-NOT-RUN.md, test 5: the row "copyist who adds or drops a small word: 2 of 20" was the maker that stretches lines to full. Relabelled. Test 4 was stopped against its own rule written first; to be planned again.
- SCRIBES-RESULT.md said the large scribe avoids lone last words "almost as strongly" as the manuscript; it is about half as strongly. README.md and SCRIBES-RESULT.md set formal chapter ends beside short working paragraphs; both now say that is not like for like.
- EYECHECK.md gave line numbers that counted labels (off by up to 134 on 12 rows) and drew from paragraphs of 2 or more lines. Redrawn.
- The loader leaves out the last page (f116v) and loose text unless asked, so "whole book" counts do not include them.

## After the outside review of the graph (28 December 2026)

The review is [GRAPH-REVIEW-2026-12-28.md](GRAPH-REVIEW-2026-12-28.md). We checked each fault before changing anything.

- 27 rows of [findings.csv](model/findings.csv) and 24 of [evidence.csv](model/evidence.csv) were corrected, and 4 evidence rows were added. Each has a date and a reason in the `changed` column.
- Two rows said a cipher clerk could not make the line-start habit or the paragraph-end habit. Our own record does not support that, so they no longer count against ciphers.
- The figure for 311 languages is Lindemann and Bowern's, not ours. The finding now says so.
- Findings that are really one thing seen several times now carry a group name, so they are not counted twice.
- "No message" has no row against it because no test so far could count against it. Its first place is a leftover, not a score.
- The count of claims confirmed on fresh pages is 8. Pages that still said 9 with no limit were corrected.
- The reviewer was wrong on some points: one cipher row it used is about a different kind of cipher, two findings it listed as sharing the label words do not, and 25 findings lack a row in TRIED.csv, not 27.

## Sealed first words seen by accident, 28 December 2026

Four leaves (8, 48, 49 and 51) are kept sealed: no test has used them. On this day the AI opened a [web page of 1998](https://www.ic.unicamp.br/~stolfi/EXPORT/00-EXPORT/98-01-27-plant-names/PlantNames.html) that lists the opening words of each plant page, for a reader who had sent the link. The list includes pages of these four leaves (8r, 8v, 48r, 48v, 49r, 51r and 51v). So their opening words, one to three a page, were on the AI's screen, outside the one logged way of reading the book.

- No count was made with them, and the copy was deleted.
- **The opening words of plant pages on these leaves are no longer fresh.** A test of plant names or first words must not use them as sealed evidence. The rest of those leaves is not affected.
- Later the same day it happened again, on one page. A [paper on plant shapes](https://crackingthevoynichcipher.com/wp-content/uploads/2022/10/5_the_morphology_of_the_voynich_plants_siv_bugge_vatne_2022.pdf) has a table with a column for 49r. The filter took out the line with the page number, but not the words below it, so a few of the first words of its paragraphs were seen.
- From now on any page of a paper or website that mentions one of these four leaves is skipped whole.

## Round 48 said too much about word codes, 29 December 2026

Round 48 said "nothing" for word codes. Its made-up codes listed the common words only and spelt the rest in parts. A code that lists every word scores under the mark in 8 of 26 texts, so for that kind the answer is "cannot tell" ([ROUND48-RESULT.md](ROUND48-RESULT.md)). The run itself was sound.

AI wrote and ran this, and no person has checked it.

## Round 51 said too much about word order, 29 December 2026

Round 51 found the word maps of the book's two halves a little alike (0.14) and said something about word order stays the same through the book. An [outside review](ROUND51-REVIEW.md) showed that two writing styles with different word rates can give that score with no word order at all. We checked it, and it does (0.06 to 0.32). The verdict was "cannot tell" and still is. What was wrong is what we said the number shows ([ROUND51-RESULT.md](ROUND51-RESULT.md)).
