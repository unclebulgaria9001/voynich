# Review of the graph, 28 December 2026

*An outside read of the tables in `model/` of the Voynich repository (public copy in the scratchpad `vpub` folder, working copy in `C:\projects\voynich`). Read-only. No manuscript text was read. No count was made on `lines.tsv`, `blocks.tsv` or `ink.tsv`; I did not open them. No word is given a meaning.*

## The answer first

The graph is sound as a filing system and weak as a judge. The file links are almost all right. The links of meaning (what a finding says about an idea) are wrong or doubtful about one time in eight.

The three worst faults:

1. **The door does not stop a plan being run twice.** A test run marked `real=False` can still read the real book, and the guard has no record of any of the 116 old runs.
2. **The finding the picture leans on most is not ours.** F63 (letters too easy to guess) is the same figure as outside claim O312, and its source page is wrong.
3. **The public tables are themselves an unlogged door to layout tests.** `lines.tsv` and `blocks.tsv` hold words per line and paragraph ends, which is all the paragraph-end test needs.

One thing to know about me: I am the same AI model (Claude Fable 5.2) as the third reviewer. My odds are not a separate opinion from that review's 45/21/17/8/4/5.

## What I checked myself, and what I did not

Checked myself:

- All 1,810 rows of `run_files.csv` against the saved versions in the public copy's history.
- All 168 rows of `texts.csv` against the files in the working copy (144 files; 24 rows are folders).
- All 116 rows of `runs.csv` against `TRIED.csv`.
- The numbers in about 60 of the 86 findings, against the page or the `TRIED.csv` rows they name.
- All 116 rows of `evidence.csv`, read one by one, and joined to ideas, findings and the 380 outside claims.
- Raw results: `results/heldback_results.json`, `results/heldback2_results.json`, `results/paraend/ms_result.json`, `results/paraend/kinds.json`, `results/pairs/tables.md`, `results/pairs/selection_rule.txt`.
- The code of `src/book.py`, `src/runlog.py`, `src/model_build.py`, `src/loader.py`, `tests/test_model.py`, `tests/test_one_door.py`, and the first part of `src/cards.py` and `src/model_runs.py`.
- `logs/reads.log`, the three files in `runs/`, and the end of `logs/heldback_access.log` (working copy).
- Four of the ten question pictures (1, 4, 6, 9).

Not checked:

- I ran no test and no project code. Every code fault below comes from reading, except where I say the log shows it.
- I did not open any outside source. Outside claims are taken as the table words them.
- I did not read `STATUS.md`, `README.md` or `MODEL-CRITIQUE.md` in full.
- I did not check whether result files in `results/` hold typed words. That would have meant reading them.

---

## 9. Faults in the new code (worst first)

Each fault names the file and the lines of thought. "Shown in the log" means I saw it in `logs/reads.log` or `logs/heldback_access.log`.

| # | Fault | Where | How sure |
|---|---|---|---|
| 1 | **A plan can be run on the real book any number of times.** The run-once guard only acts when the caller says `real=True`. The door (`book._why`) checks that a test run is open for the plan. It does not check `real`. So `runlog.start(kind="test", plan=X, seed=1, real=False)` followed by `book.read(purpose="test", pages="all", ...)` reads the whole book, every time. | `src/book.py` `_why`; `src/runlog.py` `start` | Sure, from the code. Not run. |
| 2 | **The guard knows nothing of the old runs.** `runs/` holds 3 records (two builds, one card run). None of the 116 runs in `model/runs.csv` is there. So a real run of `PARAEND-PLAN.md`, `HELDBACK-PLAN.md` or any other old plan would be let through today. | `runs/`, `src/runlog.py` `real_runs` | Sure. Not run. |
| 3 | **`runs/` and `logs/reads.log` are not saved in version control and not in the public copy.** A second laptop, or a fresh copy, starts with an empty `runs/` folder and the guard passes. Deleting one file removes a block. Nobody outside can check the log. | `git status` in the working copy shows both as new and unsaved | Sure |
| 4 | **"lookup" is an open pass.** `purpose="lookup"` needs only that the plan file exists. No run, no check that the rows asked for are the rows the plan lists. It can return every word of the book. | `src/book.py` `_why` | Sure |
| 5 | **"build" and "card" are open passes too.** They need a reason of 15 letters and nothing else. Shown in the log: 30 of the 80 reads so far gave **words** of the whole book under purpose "build" with "no run". They came from the test suite. | `logs/reads.log`; `tests/test_model.py` `door()` | Sure |
| 6 | **A read with no line in the read log has already happened.** The door tests point `book.LOG` at a spare folder. `logs/heldback_access.log` has a line "book.py, exploration: self-check of the door". `logs/reads.log` has no such line. The same trick (`book.LOG = ...` or `runlog.RUNS = ...`) works for any script. | `tests/test_model.py` class `Door`; both logs | Sure |
| 7 | **The door has side doors in its own file.** `book._load(...)` returns words and writes nothing (the log line is written later, by `read`). `book.COPIES`, `book.INK` and `loader.ZL` are ready-made paths. `book.INK.read_text()` gives the outside map with its `reading` column, which is the typed word for every open leaf. The one-door search does not match these. | `src/book.py`; `tests/test_one_door.py` `PATHS` | Sure for the code; I did not run the search |
| 8 | **166 scripts still call `loader.load` themselves.** For open pages (171 of 227) that leaves no log line at all. The written list `tests/one_door_old.txt` has 32 scripts, because it only lists scripts that name a text file. The plan says this is a known weak spot; the size of it is not said. | `src/*.py` | Counted by a search for the call |
| 9 | **The one-door search skips whole folders.** Any script inside a folder named `outside`, `raw` or `media` is not searched. It also looks only at nine file endings. | `tests/test_one_door.py` `SKIP`, `SCRIPTS` | Sure |
| 10 | **A new name plus one changed letter makes a "new" plan.** The guard knows a plan by its path or its fingerprint. Copy the plan to a new name and change one character, and both differ. | `src/runlog.py` `real_runs` | Sure |
| 11 | **The log cannot say who read.** Under the test runner the script is written as `<outside>/__main__.py`. From `python -c` it is "interactive" with an empty fingerprint. 72 of the 80 log lines have "no run". | `src/runlog.py` `script`; `logs/reads.log` | Sure |
| 12 | **Words can reach a run record.** `command_line` keeps every argument, `reason` and `verdicts` are free text, and `why` in the read log is free text. Only paths and the user name are cleaned. Nothing compares them with typed words. | `src/runlog.py` `start`, `_end` | Sure it is possible; I saw no case |
| 13 | **Two words are already in the tables.** `model/runs.csv`, row run-023, column `what`, holds a typed word. `model/findings.csv`, row F58, holds another in two columns. Signs are named in F07, F14, F48, F49, F50, F54 and F55 and in `open_questions.csv` Q04. Rule 2 says "never a word or a sign". The word check in `tests/test_model.py` covers the `.tsv` tables and the cards only, not the `.csv` tables. `src/model_runs.py` copies text from `TRIED.csv` unfiltered. | the rows named | Sure |
| 14 | **Rule 3 is broken by the tables themselves.** Rule 3 says counting words per line is a test. `lines.tsv` has `pieces` and `words_if_joined` for every line, and `blocks.tsv` has every paragraph's last line. Anyone can redo the paragraph-end count, or try fifty variants, with no door and no log. | `model/TABLES.md` | Sure of the columns (from `model_build.py`); I did not open the tables |
| 15 | **One run, many reads.** Inside one open run a script may call `book.read` with both space settings, both typed copies and any line kinds. It is logged, but nothing ties the plan to one setting. | `src/book.py` | Sure |
| 16 | **Two clocks.** `reads.log` is in world time (UTC). `heldback_access.log` is in local time with no zone. The same reads show as 14:25 and 09:25. | both logs | Sure |

What I would fix first: faults 1, 2 and 3 together. Make the door refuse `pages` other than made-up books unless the open run has `real=True`. Write one run record for every old real run from `runs.csv`. Save `runs/` and `logs/reads.log` in the repository.

---

## 2. Wrong or missing links, with the error rate

| Table | Rows checked | What was checked | Faults |
|---|---|---|---|
| `run_files.csv` | 1,810 of 1,810 | The file exists in the named version and the fingerprint matches | 0 |
| `texts.csv` | 144 of 168 (the rest are folders) | The file exists; fingerprint and size match | 0 |
| `runs.csv` | 116 of 116 | Row ranges, tallies and dates against `TRIED.csv` | 1: run-015 gives rows 165 to 196 (32 rows) but says 24 tries; rows 181 to 188 are also in run-016 |
| `findings.csv` | about 60 of 86 | Each number against the named page or rows | 3 serious, 1 out of date, 4 small (below) |
| `evidence.csv` | 116 of 116 read; 6 reviewer links looked up in the review pages | Does the "why" follow from the finding? | 14 doubtful (below) |

So: file links are wrong about 1 time in 2,000. Links of meaning in findings and evidence are wrong or doubtful about **1 time in 8**.

Things the zero for `run_files.csv` hides:

- 456 rows (1 in 4) are marked by the table itself as "saved together with the rows; may belong to another run". Runs 012 to 016 all point at the same 25 code files and 40 result files.
- 156 rows are marked "added to the repository after the result".
- The `fingerprint` column there is the version-control file id. In `texts.csv` it is a different kind of fingerprint (SHA-256). The tables do not say so.

Faults in `findings.csv`:

1. **F63.** Source page is given as `RESULTS.md`. The figure "311 languages, 2.77 to 6.14" is not there. It is in `KNOWN.md`, and it is from Lindemann and Bowern (2020). The same figure is outside claim O312. Our part is only the manuscript side (2.0 to 2.1).
2. **F19.** It says a writer who avoids repeats fitted best at "0.58 to 0.73". In `TRIED.csv` rows 272 to 277, 0.73 is that writer and 0.58 is a different maker, added after the first scores. The finding leaves out row 277: a cipher whose clerk avoids repeats scored 0.96, better than the key-for-each-line cause (1.43).
3. **F16 and its evidence row.** The finding says 12 reading orders. The evidence row and `model/README.md` say six. Row 196 also shows words read right to left reaching 1 in 5,000 in Currier B, so "no hidden order" is too flat.
4. **F61** still says 11 of 667. The correction to 3 of 601 ordinary last lines (`results/paraend/kinds.json`) is not in the row or its caveat.
5. Small: F22, F25, F48 and F51 each give a number that comes from a page other than the `source_page` named.

Missing links:

- 27 findings (F26, F63 to F86) have no row in `TRIED.csv`.
- 16 findings have no evidence row at all, among them one "confirmed" (F57) and two leads (F59, F70).
- Ideas LA.SEM, LA.SLV, LA.GRK and LA.URA have no evidence row, yet `texts.csv` holds 17 Hebrew, 16 Finnish, 4 Greek, 3 Czech and 2 Arabic texts that tests used.
- 131 of 168 comparison texts have no link, and 99 are "not named by file in SOURCES.md".
- `texts.csv` has one text for "what no message looks like". None of the outside makers (O258, O270, O291) is held.

---

## 1. Contradictions, and rows that say more than the raw result

Raw files opened for the first five.

1. **Line starts are held against ciphers, but our own row says a cipher can do it.** Evidence rows F17 to CI.SUB and F17 to CI.HOM say a fixed cipher "cannot pick its line starts". `TRIED.csv` row 277 built a cipher whose clerk avoids repeats and it scored 0.96, third of the six causes tried and ahead of a key for each line (1.43). F17's own caveat (kill mark K1, row 227) says the habit goes away when the first sign is taken off.
2. **Paragraph ends are held against ciphers, but two findings say a copyist can do it.** Evidence row F61 to CI.SUB says a copyist "cannot choose where a paragraph runs out". F62 says one real scribe does avoid lone last words (5 of 98 against 16.2). F83 says a copyist who adds or drops a small word cannot be told from a writer.
3. **F34 lives on after its target died.** F34 ("no text kind repeats like the book") is graded "nothing" and feeds three evidence rows. Its target figure, 1.45, was withdrawn (F33: 0.81 on fresh pages). One of the three rows is the only support for TH.PAD. Another is the only row against CI as a whole.
4. **`HELDBACK-RESULT.md` still says "9 were confirmed on pages nobody had tested before"** in its answer, and section 4 still lists T8 as held on fresh pages. The note at the top says 8. `TRIED.csv` row 376 and `runs.csv` run-046 ("yes: 9") also still say 9. `findings.csv` (F59, lead) is right. The numbers in both raw result files match the page.
5. **F46 says less than the raw result.** It gives p 0.011 against a mark of 0.010. `SALT-RESULT.md` and row 348 say 10 of 12 other seeds met the mark and a recount gave 0.0054. The "nothing" rests on the other rule and stands. But a score that beats chance about 1 time in 200 is left unexplained.
6. **F49 is graded "confirmed" while its caveat says it may be a section and scribe difference.** The grade says more than the caveat allows.
7. **F74 is linked as "strong".** Its own page says that with the tool's 13% under-count the second Currier B sample (3.70) would be inside the range.
8. **Six evidence rows count for or against an idea from a finding graded "cannot tell" or "stopped before the book":** F19 (three rows), F23, F48, F51.
9. **Outside against ours.** O064 says nothing crosses a line break; F06 says mostly lost. O244 says word-swap codes are ruled out; F30 says cannot tell. O203's note says "our letter measure covers 311 languages"; O312's note says the languages are their figures. O312 is right.
10. **Label "chance" is odd.** F54 gives 49% as the chance share of label words starting with one sign. F57 gives 21% for paragraph words. `heldback2_results.json` confirms both. I think the 49% pool is mostly other labels, which makes the test strict, not wrong. I'm not sure, because checking would need the text.

---

## 5. Independence: what is counted as separate but is not

```
 One typed copy (ZL 3b) -----> every finding of ours, and most outside claims
   |
   |-- 1. Line starts      F17, F18, F19, F16, F69, F52     one measure
   |-- 2. Line as a unit   F06, F65, F68                    one measure, same pages
   |-- 3. Easy letters     F63, F64, O312, F11, F12, F75    one figure, not ours
   |-- 4. Labels           F40, F54, F55, F56, F57          the same 344 words
   |-- 5. Sheets and pages F43, F44, F45, F49, F53, F59, F77, F67
   |-- 6. Paragraph shape  F61, F62, F83, F58, F66
   |-- 7. One yardstick    F04, F05, F07, F08, F10, F12, F21, F26, F27, F29, F86
```

1. **Line starts.** F69 counts against "list" (medium) using "lines share a first sign less than chance". That is F17 again.
2. **Line as a unit.** F06, F65 and F68 give three rows against plain language, two for verse, two for a key per line. It is one fact.
3. **Easy letters.** F64 is a deduction from F63, and F63 is O312. Two "strong" rows rest on one outside figure, measured on the typed copy's own way of cutting signs.
4. **Labels.** "Starts with one sign" and "never starts with another" are two sides of one coin: a word has one first sign. T2, T3 and T4 share the same 344 words and the same shuffles. Three "confirmed" there are worth about one and a half.
5. **Sheets and pages.** One effect, found on open leaves (F44, F45, F77), seen once on fresh leaves (F53, 7 sheets). F49 may be the same effect seen page by page.
6. **Paragraph shape.** F62 and F83 exist only to explain F61, so they are not separate support for anything.
7. **One yardstick.** Eleven findings and about 20 evidence rows use the same ten measures (or the seven "hard" ones) on the same first-half pages. The line maker was built to fit those measures. The ciphers were not. So "the maker fits, the ciphers do not" partly measures effort.

Also not separate:

- Both held-back plans ran on the same 47 pages in one sitting. All 8 "confirmed" come from them. 5 of the 8 are habits known for many years.
- The value 0.0007 on six of them is the floor of the method, as the page says.
- All three outside reviews, and this one, are by one family of AI model. 29 of the 116 evidence rows are an AI's judgement and not a result page ("first review" 7, "second review" 9, "your own reading" 13).
- `OUTSIDE.md` says many outside projects use the same typed copy and AI models. 223 of the 380 claims come from one source.

---

## 3. Holes

**Ideas with no evidence row:** SH (as a whole), TH (as a whole), OT, LA.SEM, LA.SLV, LA.GRK, LA.URA, TH.LSTML, TH.CLS. And all 16 ideas in `new_ideas_needed.csv`.

**Ideas whose only rows are "says nothing":** SH.ABB, LA.SHORT, CI.VRB.NS, TH.MUS.

**Ideas resting on one row, about our own build:** NM.TC, CI.HOM.CP, CI.VRB, CI.FIL, CI.ORD, CI.MEM, CI.KEY.PER, SH.LAT, SH.LOG, LA.FAR, TH.NUM, TH.CAL, TH.PAD.

**The idea on top has nothing that can count against it.** NM (no message) has 0 rows against, 3 weak "fits" and 5 "says nothing". Q01 says no test can separate it. An idea that cannot lose collects whatever the others drop. Its 45% is a leftover, not a score.

**Thin content (21% in the last review) has the thinnest table.** TH.PAD has one row, on a withdrawn target. TH.LST, TH.NUM, TH.REC and TH.CAL each count against. Outside claims add 5 rule-outs for numbers and 3 for calendars.

**The finding the picture leans on most: F63.** If the low letter figure comes from how the typed copy cuts signs, these fall: the "strong" row against plain language, the "strong" row against one sign per letter (F64), the rows against shortened Latin (F11), word symbols (F12) and far languages, and the reason for chasing many-signs ciphers at all (F74, F75). F15 tried two other cuts, but only for the link between words, not for this figure. Q12 says our own planted check is still owed.

**Second: the one typed copy.** Q04 is open. Not one of the 8 confirmed habits has been run on the second typed copy.

**Third: the one yardstick** (group 7 above). About 20 rows fall together if the ten measures are a poor judge.

---

## 4. What the joined graph shows that no page says

1. **"Labels name things" has been tested about sixteen times and lost each time.** Ours: F39, F41, F51, F79 against, F38 rules out a form. Outside: 11 claims against (O167, O189, O233, O240, O264, O274, O290, O294, O295, O346, O355). Everything "for" is one fact (labels are rare words with their own shape). And plants drawn twice has **already been done three times by others**: O294 (1 of 22), O274 (0 of 8), O167 (planted names found 10 times in 10, real ones not).
2. **TH.CLS (a made-up scheme of slots) is our emptiest idea and the outside world's busiest.** We have 0 rows. Outside there are 17 claims, 10 of them "fits". Four of those (O328, O330, O342, O350) name our own F08 as the matching result, yet `evidence.csv` has no F08 to TH.CLS row. Q30 says "never tested". Outside, at least six slot makers were built, and the best "does worse than a meaningless rival" (O212). That answers Q30 in part.
3. **Q28 already has an outside answer.** O242: words that share a page do not meet again on far pages (1.005 times), unlike all 14 plain texts. O276: what a no-message maker leaves over "shows no topics". Both predict a low far-pairs score.
4. **"Copying: nothing" is only about copying from nearby.** F35, F18 and F19 test the lines just above. `results/pairs/tables.md` shows that copying runs from far back at 2% or more scores 8 to 47, well above every fair no-message text (top 5.3). So the far-pairs test is also the first real test of far copying (O226, O291).
5. **O291 sits oddly with our own rows.** It is a copying maker fitted to Currier A plant pages. F70 and F52 (item 7) say Currier A shows no extra near copies (1.00). Either its 19 measures do not include near copies, or its copies come from far back. Worth reading before using it.
6. **Every cipher "nothing" is "as we built it", and four outside claims of a fit are unchecked.** O224 and O270 (a hand cipher that can be read back), O311 and O313. O270 is said to copy the link between words and its stop at the line end.
7. **The sheet effect may be in the drawings too.** O282: helpers who could not see the text matched plant pages to their sheet partner 15.5 times in 21 (chance 7). O157 and O158: front and back of a leaf share words, sheet partners do not. With F44 and F53 (partners alike in spelling) this reads as "one sitting, one habit", not content.
8. **O254 ties line ends to paragraph ends.** It says two last signs of a line depend on whether the paragraph goes on. We have F50 (cannot tell) and F61. If O254 holds, the writer knew at each line end whether the paragraph was ending. We have not tested that.
9. **Open questions that an outside claim already speaks to:** Q05 (O232), Q13 (O297, its own source), Q14 (O045, O080), Q20 (O258, O269, O291), Q29 (O268, O322).

---

## 6. My odds

An opinion, not a finding. I am the same model as the last reviewer, so this is one voice twice.

| Explanation | Last review | Mine |
|---|---|---|
| No message | 45% | 43% |
| Thin content with padding | 21% | 17% |
| Shorthand or abbreviated notes | 17% | 13% |
| A cipher of ordinary language | 8% | 12% |
| Plain language in an unknown script | 4% | 4% |
| Other | 5% | 11% |

What moved me:

- **Cipher up.** The two rows that carried "the text was elastic, so not a fixed text" are contradicted inside the record (section 1, points 1 and 2). Every cipher "nothing" comes from one yardstick and from makers nobody fitted (section 5). Four outside fits are unchecked.
- **Thin content down.** Its table support is one row on a withdrawn target. Its 21% came from a reviewer's reasoning, not from rows.
- **Shorthand down.** No row for it. O186 (real abbreviation in 66 manuscripts makes letters harder to guess) and O242 count against a word-for-word shorthand.
- **No message about the same.** It cannot lose (section 3), and the makers that "fit" were built to fit.
- **Other up.** Four reviews by one model family, one typed copy and one yardstick mean the true spread is wider than the tables show.

Nothing in the graph moved plain language.

---

## 7. The next three tests

### First: put the outside made-up books through our own confirmed habits

**Why first:** it reads no manuscript text, so it cannot spoil anything. It tells you which of the 8 confirmed habits can separate one idea from another. And the other two tests need these books for their proof anyway.

- **Question:** Do the texts of O258 (a no-message line program on the real page layout), O291 (a copying program), O270 (a cipher that can be read back, with a table that restarts each line) and O232 (key per line plus copying) show our habits? Use only the frozen code of the two held-back plans, unchanged.
- **Exact pass mark, fixed now:** a made-up book "shows" a habit when its value is inside the fresh-page range in `results/heldback_results.json` and `results/heldback2_results.json`. For line starts that is 0.35 to 0.75. For the sheet test it is partner ranked first or second on at least 5 of 7 sheets. A habit "separates" when the no-message books and the cipher book fall on different sides.
- **Made-up books it must be proved on first:** our own line maker (version 2) and one plain Latin book poured into the page layout, to show the frozen code runs on a book that is not the manuscript and gives the values already on record for them.
- **What "nothing" would mean:** if no made-up book shows any habit, the outside books are poor stand-ins, and their "81 of 88" and "19 of 19" scores are about other measures. If all of them show all habits, the 8 confirmed habits cannot tell a cipher from no message, and the evidence rows that use them against ciphers must go.
- **Limit:** O258 has a page layout. I'm not sure O270, O291 and O232 do. Those without pages can only take the line tests.

### Second: far word pairs, as a one-sided test

- **Question:** Does the same pair of words, side by side, come back far away more than in a fair no-message text?
- **Exact pass mark** (figure "tokens", whole book, from `results/pairs/tables.md`): score at or below 5.3 = "nothing"; score at or above 12.4 (the lowest real book with sheet habits) = "lead"; between = "cannot tell". One run, plan published first, through the door with `real=True`.
- **Made-up books first:** the ones already in the proof, plus the four outside books from the first test. The O270 cipher matters most: if readable cipher text scores under 5.3, then "nothing" does not touch ciphers, and the plan must say so before the run.
- **What "nothing" would mean:** not a book read word for word, not a word-for-word code or shorthand, and no copying of runs from far back at 2% or more. It would **not** rule out a message thinned with filler: real books with 75% filler score -0.6 to 3.1 in the same table. O242 and O276 already predict "nothing".
- **What a lead would mean:** language, or far copying. Both are new.

### Third: plants drawn twice, kept small

- **Question:** Is the label by a small plant on its big plant's page, exactly or within one sign, more often than on other plant pages of the same sheet type?
- **Exact pass mark:** "lead" if 4 or more of the frozen pairs match and no more than 1 shuffle in 100 does as well. "Nothing" is allowed only if the proof finds a planted link in 8 of 10 made-up books when a quarter of the pairs truly match. Otherwise "cannot tell".
- **Made-up books first:** the real page layout with labels dealt at random (must give "nothing"), and the same with a quarter of pairs planted (must give "lead").
- **What "nothing" would mean:** a fourth "no" after O294, O274 and O167. It would close the label line for good. It would not count for "no message", because a shortened or changed name would also miss.
- **Why last:** three outside tries already say no, and the blind picture work costs the most.

---

## 8. The ten human-eyes questions

### Leading or weak

| Q | Fault |
|---|---|
| **4** | **The example answer on the page is "4 = a dog".** It hands people an answer to question 4. Change the example to a question that does not exist ("11 = a boat") before posting. |
| 9 | "Why we ask" says it "looks like a month name". That gives the kind of answer. The picture also shows the animal, which hints at the month. |
| 5 | "Ordinary letters" and "which language" tell people it is readable and in a known language. |
| 2 | "One green, or two?" Asked to spot a difference, people find one. The "why" then says what two greens would mean. |
| 8 | "Walls" and "look at the shape along the top" point at one well-known answer. |
| 3, 7 | "What flower", "what real object" assume it is real. No room for "not a real one". |
| 6 | "1 ring" can mean the round drawing or a thing in a hand. People will answer different questions. |
| 1 | The six stars are not numbered, so "which" will come back in many forms. Phone screens shift reds. |
| 10 | Fair. "3" and "round" are in the question, which is fine. |

Other points:

- Hide the "why we ask" lines until after answers. They are the leading part of 2, 5, 8 and 9.
- Every question links to the whole page, and several answers (3, 5, 8, 9) can be looked up in seconds. Count those as "may be looked up".
- **None of the ten bears on any idea in `ideas.csv`.** They are about paint, objects, place and later owners. That is fine, but the panel must be told, or it will bend the answers into the text question.

### How to count

1. Fix the answer groups for each question before reading any comment. Always include "not a real one", "cannot tell" and "joke or off topic".
2. Take only first-level comments. One answer per account, the first one. Ignore replies.
3. Two coders work alone (two AI models or a person and a model). Report how often they agree. Below 8 in 10, the question is not handed on.
4. Report for each question: how many usable answers, the count in each group, and the same counts for the first 20 comments alone (before people could copy each other).
5. Never weight by likes. Report likes apart if at all.
6. Under 30 usable answers: mark "too few" and do not hand it on.
7. Mark question 4 as spoiled if the example was not changed in time.

### The brief for the panel (copy as is)

> **Crowd answers to ten picture questions. Read this before the counts.**
>
> People on a video app were shown ten small pieces of manuscript pages and asked what they saw. Below are counts. You answer alone.
>
> **What the counts are.** They show what a drawing or a colour looks like to people today, on phone screens. People could see each other's answers and could look things up. The first-20 column is the least copied.
>
> **What they are not.** They are not evidence about what the text is. None of the ten questions bears on any idea in `model/ideas.csv`. They do not show what the maker meant. A colour answer is not a measurement.
>
> **Counts**
>
> | Question | Usable answers | Groups and counts | First 20 only | Coders agreed | Notes |
> |---|---|---|---|---|---|
> | 1 | [n] | [group: count; group: count; ...] | [group: count; ...] | [share] | [too few / spoiled / may be looked up] |
> | ... | | | | | |
> | 10 | [n] | [...] | [...] | [share] | [...] |
>
> **Your task.** For each question marked usable, say in two lines whether the answers agree (one group has over half), split, or scatter. Then say whether any result points to a check that a person or a specialist could do on the photographs. If none does, say "no test". That is a good answer.
>
> **You must not:**
>
> 1. Give any word, sign or label a meaning or a sound.
> 2. Use a crowd name (a plant, an animal, a month, a place) as a key for reading text, or propose a test that does.
> 3. Change the odds of any idea about the text because of these counts.
> 4. Treat agreement as proof of what was drawn.
> 5. Add what you remember from published work as if the crowd said it. If you know a published answer, say so apart, and say it may be where the crowd got theirs.
> 6. Judge the pictures yourself and report it as support. Your own look, if you give one, goes under its own heading.
> 7. Combine questions into a story.
>
> **If you propose a test**, give: the question, the exact pass mark, the made-up pages it must be proved on first, and what "nothing" would mean. A test with no pass mark will be dropped.

---

AI wrote this review. No person has checked it.
