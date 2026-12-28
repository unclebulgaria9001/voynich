# Critique of the model plan (linked tables for the manuscript)

28 December 2026. A review of `MODEL-PLAN.draft.md` in the working repository, before anything is built. It covers the draft as changed today, with tables 12 and 13 (runs and run files) and rules 9 and 10.

I read the plan, the loader, the structure, picture and plant folders, the notes of the outside word-position map, and the published record. I read no manuscript text, did not call the loader, and changed no file.

## The answer first

Do not build the thirteen tables. Build about a third of it, in a different order.

- **Keep:** fixed names, the last-line kind, the ink-trust column, rule 3 (freeze the picture links first), rule 4 (keep both sources), rule 6 (made-up books in the same shape), the page card, and a record of every run.
- **Cut:** the signs table, the general links table, a text table with "a column for each typed copy", the drawing-parts table, new finding and idea tables, and any plan to trace all old runs.
- **Change:** no manuscript words in any file on disk. Words come only through one function that writes a log line. The run record is written at the start of a run, not the end. Rule 5 is rewritten.

The worst fault: as drafted, the model is a second door to the text. Rule 1 guards the build. Nothing guards the reading. The word tables would sit in the repository as plain files, whole book included, and any script could open them with no log. That is the fault of the outside word-position map and of Round 21, made permanent.

Is it worth building at all? The small version, yes. Most of what the big version promises is already in the typed copy's own tags. The loader throws part of them away. Fixing that is cheaper than a new model.

```
  What I would build instead

  [1] the typed copies ----> [2] the loader ----> [3] one door (book.py) ----> scripts, cards
       (never opened            (small fix: keep       every call names a plan
        any other way)           what it drops)        and writes a log line
                                                              |
  [4] small tables with no words:  sheets, leaves, pages, lines, blocks, ink places
  [5] picture tables, only for the plants drawn twice
  [6] a record of every run, started before the first read
  [7] one check that fails if any script goes round the door
```

## Things I found while checking

These are facts about the project today. The plan should be judged against them.

1. Seven scripts read the outside word-position map directly, not two. The corrections page names `src/paraend_ms.py` and `src/paraend_ink.py`. A search of the working repository also finds `src/gaps.py`, `src/linestarts_common.py`, `src/strokes_run.py`, `src/under2_run.py` and `src/under2_repro.py`. I did not check what each one does with it.
2. The working repository has 357 scripts. Only 63 are under version control (the tool that records each saved version, git). The last saved version is from 25 December. About 1,500 files have never been saved to it. The published copy has 373 scripts and 209 saved versions.
3. The "commit" column of TRIED.csv never holds a real version. In 350 rows it holds the words "the commit that added this row". In 29 rows it is empty.
4. The loader drops one character of every line tag. It sits between the comma and the line kind. The format guide uses it to say how a line sits against the one before. I did not re-read the guide today, so I am not sure of each code. The builder must check.
5. The loader treats two different marks, `<->` and `<~>`, as one "drawing" gap. I am not sure what the second one means.
6. The loader and the sheet table disagree on what a leaf is. The loader joins folios 85 and 86 into one leaf. The sheet table has two rows.
7. Sheets have two names already: `q13s2` in the sheet table and codes like `M1` in the picture plans.
8. A linked map of questions, ideas and findings already exists in the published `graph` folder. The plan does not mention it.
9. The published list of best-agreed drawn-twice pairs leans on folios 102 and 48 (seven pairs and two pairs). Folio 102 is a fold-out with several panels. Both were held back until today.

## 1. Is a set of linked tables the right form?

### For our scripts

Partly. Tables suit the object (sheets, leaves, pages) and the pictures. They do not suit the words.

- Every script would write its own joins (matching rows of one table to rows of another). Each join is a new place for a mistake. The paragraph-end fault was a grouping mistake of just this kind.
- Plain files have no rule that a link must point at something real. Rule 7 checks this at build time only.
- A words table of about 38,000 rows is no easier for a script than the loader's list. It is only easier to open without a log.

### For an AI reviewer with limited reading room

No reviewer will read tables of thousands of rows. What a reviewer needs is the page card and a one-line-per-page list. Those are made from the tables, so the tables are plumbing. Judge them only as plumbing.

### The alternatives, honestly

| Form | Good | Bad | Verdict |
|---|---|---|---|
| Plain tables (the plan) | Readable. Changes show line by line. No tools needed | No checked links. Joins by hand. Text lies open | Right for the small tables. Wrong for the words |
| SQLite (a small database in one file) | Links are enforced. Real queries. In Python already | Changes do not show line by line. A file with the words in it is another open door | Use it in memory only: load the tables, ask, throw it away. About ten lines. Never save it |
| JSON per page | Best for a reviewer. One file is one page | Poor for questions across pages | This is the page card. Make it from the tables |
| RDF, GraphML, Neo4j (graph tools) | Good when links are many, uneven and many steps deep | A server or a new query language. Nobody here reads it. Our links are a tree plus a few hundred picture and evidence links | No. If wanted later, a 20-line script can write the link list |
| TEI XML (the scholars' standard for texts) | It has ready answers for much of section 2: other readings, unclear signs, a change of scribe mid-page, later additions, areas on a photograph | Wordy. Every script would need an XML reader. It handles overlapping units badly (line against paragraph against ring) | Borrow its ideas, not its format. Offer an export only if a specialist asks |
| The loader plus two or three side tables | Cheapest. One door stays one door | Needs a small loader fix first | This is nearly enough. See below |

The typed copy's format already holds most of layer 3: line kinds, same-row marks, unsure spaces, other readings, rare signs, scribe changes. The model would write out again what the loader half-reads. So: fix the half, then add small side tables for what the typed copy does not hold (sheets, photographs, ink places, pictures, runs).

## 2. Each table and link

### Table by table

| # | Table | Verdict | Why |
|---|---|---|---|
| 1 | sheets | Keep | Add the second sheet name as a column. Add "how sure" (the sheet notes call three places least certain). Say the order is today's binding |
| 2 | leaves | Keep | Settle the folio 85 and 86 clash. Keep missing leaves as rows. Add when each leaf was released |
| 3 | pages | Change | A fold-out side is several panels. "Photograph" is many to many: one photo shows several panels, and some spreads are two photos joined. Scribe, section and language are other people's judgements, so name the source in the column name |
| 4 | drawings | Change | "Who counted, how sure" in the same row means either one row per counter or a silent merge. Keep each counter's raw file. Add a box on a named photograph. Add "blind or not" (the star counts on record are marked not blind) |
| 5 | drawing_parts | Cut for now | No test on the list needs it |
| 6 | blocks | Change | Add the last ordinary line, not only the last line. Add "start chosen by the typist" for rings. Say the paragraph marks are the typist's reading |
| 7 | lines | Change | Add the raw tag, the same-row mark, the line number counting text lines only, and two word counts (one for each reading of unsure spaces). Drop "line above" as a stored column: it has no meaning for rings, labels and titles. Work it out by a stated rule |
| 8 | words | Do not store | Give words through the door at read time. Keep ink places in their own table |
| 9 | signs | Cut | The loader's sign splitter already gives them. A table of over 150,000 rows adds nothing, and its names would change with every reading rule |
| 10 | findings | Do not add | Use the existing map. "Page" as a column name is unclear: manuscript page or write-up page? |
| 11 | ideas | Do not add | Same |
| 12 | runs | Keep, changed | See section 8 |
| 13 | run_files | Keep, changed | See section 8 |
| - | word_text, a column per typed copy | Cut | The two copies cut lines and words differently. They do not share places, so they cannot share rows |
| - | links (general) | Cut | "Is part of" and "is followed by" repeat what the tables already say. Two places for one fact will disagree. The judged links each need their own columns, so give each its own small table |

### The hard cases

| Case | What the plan does | What is wrong or missing | Fix |
|---|---|---|---|
| Text that wraps round a drawing | "Space after: drawing" on the word | Good at word level. A line cut by a drawing is two pieces of ink. Width and word-count tests are affected. Two marks are folded into one (finding 5) | Keep both marks apart. Add "drawing breaks" to the line |
| A title on the same row as a last line | Line kind, and last-line kind on the block | The title is still inside the paragraph, so "last line" is the title. The same-row mark is dropped by the loader | Keep the mark. Store "shares a row with". Store the last ordinary line |
| Fold-outs with several panels | "Fold-out or not" on the leaf | No panel unit. No way to say which photo shows which panel. Leaf clash (finding 6) | The page row is a panel. Add panel number, both leaf names, and a photos table |
| Labels whose neighbour is unclear | "How sure" on a link | A missing row could mean "not looked at" or "looked, cannot say". Two candidates cannot be stored | One row per label per counter. The answer may be a drawing, "unclear" or "two candidates" |
| Rings with no clear start | Order within the line | The first word of a ring is the typist's choice. Any "first word" or "last word" test on rings is false | Mark rings. Tests on position must leave them out or turn them |
| Unsure spaces | A column on the word | Right idea. But word numbers and "number of words" shift with the reading | Name the smallest pieces (split at every space). A joined word is a run of pieces. Store both counts on the line |
| Other readings | Nothing | The loader takes the first reading and says nothing | The door gives all readings on request. Mark words that have one |
| Rare signs | Nothing | The loader turns each into a private character that shows as nothing in most editors and for an AI | In any card or print, write them in the typed copy's own form (`@123;`) |
| Scribe change inside f115r | Scribe on the page and on the word | Two places, so they will disagree. The line holds only its first word's scribe | A small table of spans: page, from word, to word, scribe, source. The page says "mixed" |
| Two typed copies cut differently | One column per copy | Not possible (see above) | Each copy loads on its own. No word-by-word match now. No test on the list needs one |
| f116v and loose text | Nothing | The model takes the loader's default and repeats fault 15 of the third review: "whole book" without the last page | Rows for them, marked "not in the default load". Check totals both ways |
| Writing never typed (month names, the f1r column, plain-letter lines) | Nothing | The model would say these pages hold less than they do | A short hand-made list, later. About 15 rows |
| Bound out of order | "Is followed by: page to next page" | That is file order, so today's binding. Stored as a link it looks like a fact about writing order | A plain number, "bound order". A separate table for order proposals, empty until needed. No "next page" link |
| Later-hand writing | Nothing | Only the loose-text kind marks it | A column on the line: main, outside, unsure, with its source |
| The ink-position file | "Ink position" and "how far to trust" on the word | Matching by place number alone is the known fault. The file has its own word column, so it is manuscript text. It is a snapshot that its maker remakes. Its "held out" column means something else (the map maker's own training set) | Bring it behind the door. Match on name and on word together. Store "same, differs or no partner". Drop its word column. Fix it by fingerprint. Rename its "held out" column |

Only 460 of the map's 29,236 words were checked by a person. The plan's trust column is right, and any test on ink must say which trust levels it used.

### What the loader does not give today

The plan says "yes, from the loader" for layer 3. That is not true for these: the same-row mark, the two drawing marks apart, other readings, the raw tag, and both readings of unsure spaces in one pass. The loader needs a small change first. The model builder must not read the typed copy itself to get round this.

## 3. Names that never change

Rules for all names: a name is given once. It is never reused and never renumbered. A name that is retired stays in a list with what replaced it. The build fails if a name from the last build is gone.

| Thing | Name | Example | Why it lasts |
|---|---|---|---|
| Typed copy | Short name with its version | `ZL3b`, `IT2a` | The manifest (the list of inputs) holds each file's fingerprint |
| Sheet | The sheet table's code. The other code is a second column | `q13s2` (also `M1`) | A label only. A new view of the binding goes in the proposals table |
| Leaf | The library's folio number | `f85` | Fixed for centuries. The loader's joined leaf is a second column |
| Page (panel) | The main typed copy's page name | `f1r`, `f85r2`, `fRos` | Already shared by other researchers |
| Photograph | The library's image number, with a fingerprint | as in the map's `pages.tsv` | The fingerprint catches a changed image |
| Line | Page and the tag number in ZL 3b | `f1r.12` | Fixed to that version, not to "the latest" |
| Block | Page, `B`, and the number of its first line | `f1r.B12` | Lasts if the end moves. A split makes a new block; the old name stays |
| Word | Line, `w`, and the number of the smallest piece | `f1r.12.w3` | Does not shift with unsure spaces. A joined word is written `f1r.12.w3-4` |
| Sign | No stored name. Say it as word plus count plus the splitting rule | | Signs depend on the reading rule |
| Drawing | Page, `d`, and a number from the frozen list, tied to a box on a photo | `f88r.d03` | The box is the real identity. The number is only a handle |
| Counter | A letter and the frozen file's date | `counterA-2026-12-29` | One file per counter, never edited |
| Made-up book | Its own folder and short name | `fake-g01` | Never in the same file as the real book, so names cannot clash |
| Run | Start time, script name, four letters of the code fingerprint | `20261229T1402Z-paraend_ms-3fa9` | Made by the program. Unique even if two agents run at once |
| Old run | `tried-` and the TRIED.csv row | `tried-378` | Says plainly that it was rebuilt from the record |
| Finding, idea | The names already in the published map | | Do not coin a second set |
| Fault | `fault-` and a number | `fault-016` | Append only |

When a new version of the typed copy comes:

1. Names stay as they are, meaning "as in ZL 3b".
2. The build makes a table from old names to the new copy's tags, matched by page, order and likeness. A person or a second check looks at every row that is not an exact match.
3. A thing that first appears in the new copy gets the new copy's name in front, for example `ZL4:f1r.12`.

One thing to check before trusting word names: the outside map numbers its words "as in ZL 3b". I do not know whether it counts unsure spaces as breaks. The build must test this by counting pieces per line.

## 4. Past faults: prevented, hidden or made worse

| Fault on record | With this plan |
|---|---|
| Titles and centred lines counted as ordinary last lines | Not prevented by a column. The loader already had the kind, and the plan never asked. What prevents it: the door has no default for line kinds, so every script must choose |
| "Whole book" that left out the last page | Prevented only if those rows exist and are marked. As drafted, hidden |
| Eye-check line numbers that counted labels | Prevented, if the line table has a text-line number. The draft does not have one |
| The word-position map read outside the loader | Made worse. The model's own tables become the easier way round |
| Round 21 read a whole-book copy, held-back leaves included | Made worse, for the same reason. An outside whole-book copy also still sits in `data/outside` |
| Weak run-once guards (a crash allows a second run) | Repeated. Rule 10 writes the run record "when it finishes". That is the same fault. The record must be written before the first read |
| A "lead" called where the plan said "cannot tell" | Not prevented. The runs table has a verdict column but does not say who fills it. The frozen program must fill it from the plan's rule |
| Summary pages saying more than detail pages (most of the 42) | Made worse, if findings become one more copy of each claim beside README, STATUS, CLAIMS and the map. Prevented only if summaries are made from one source |
| "Confirmed on fresh pages" for pages that were open | Partly prevented, if each run lists its exact pages and each leaf has a dated release state |
| Sections and scribes pooled; "the same on every page" | Helped a little by scope columns on a finding. Not prevented |
| Test totals that did not agree | Helped, if the count is added up from run records and never typed by hand |
| "Hands" used for two things | Helped by fixed column names |
| Made-up writers tuned on the manuscript's own figures | Made easier. A handy model gives handy figures. The run record must list every input, so a tuned maker shows |

### Is rule 5 strong enough?

No. Four holes.

1. It draws the line in the wrong place. It says places, sheets and pictures are free. The paragraph-end test used only places (words per line), and it was a counted test. The picture-count test used pictures and places. Layout is evidence.
2. "It needs a plan first" is a hope. Nothing checks it.
3. It has no room for honest exploring. The third review ran six unplanned counts with the whole text. That was fine because it was logged and labelled. The rule should name this path, not pretend it is not there.
4. No fresh pages are left. So the only guards now are plans written first, proofs on made-up books, and honest counts. The model makes unplanned looks cheap, so the count of them matters more than before.

A rule that would hold:

- Every read goes through the door. The door has no defaults: the caller must give the plan name, which pages, which copy, which line kinds, loose text in or out, and how unsure spaces are read.
- Three kinds of read. A planned test: the plan exists and is published. An exploration: logged, counted apart, labelled in any write-up, and never a finding. A lookup: fetching named rows that a plan lists.
- Any number about the manuscript that ends up in a write-up comes from a planned test or carries the word "exploratory". It does not matter which columns it used.
- A plan that grew out of an exploration says so, and its result is a re-measurement. The paragraph-end page already did this well.
- One check in the test folder searches every script for the paths of the typed copies, the outside map and any other text file. It fails if anything but the loader and the door names them. This is the only part that can be enforced, so it must exist.

### How to log and count reads

One log line per call of the door: time, run name, script and its fingerprint, plan name, kind of read (test, exploration, lookup, build, card), pages asked for, copy, line kinds, loose text in or out, space reading, words or places only, and how many pages came back.

Count three things, apart:

- Builds and reads. These are not tests. They are counted so that nothing is hidden.
- Counted tests. The number comes from the plan and is written by the program into the run record. The ledger is the sum.
- Explorations. One per logged session, with the number of figures reported.

Cards with words given to a reviewer are one logged read for the batch, with the list of pages. A reviewer who gets all the cards has read the book.

## 5. Three needs, tried on paper

### A. The plants drawn twice

Steps:

1. Publish the plan: the question, the measure, the pass mark, the comparison pages.
2. List every small plant on the recipe pages, matched or not. Each gets a name and a box on a photograph. This list is the full set to be judged, so pairs that fail are counted too.
3. Hide the writing. See the warning below.
4. Two counters work alone. For each small plant, each gives the big-plant page it matches, a second choice, or "none", and how sure.
5. Freeze each counter's file. Publish its fingerprint. Only then make the merged list: pairs both chose.
6. Find the label of each small plant by a fixed rule from the ink boxes (the nearest label box), not by eye. Freeze that too.
7. Only now read words, through the door, as a planned test. Is the label on the big plant's page, exactly or within one sign, more often than on like pages? Shuffle the pairings for chance. Prove it first on made-up pages.

What the picture table must hold: drawing name, page (panel), photograph, box, kind, row and place on the page, who listed it, date.

How the counters' work is recorded: one file per counter. Each row has the small drawing, first choice, second choice or "none", sureness, and a note. The file's top says who or what the counter was, the date, exactly which images were shown (by fingerprint), and whether the counter could have seen published match lists. The file is never edited. The merged file has one row per pair, says how they agreed (both first choice, or first and second), and names the merge rule.

What the plan lacks:

- A warning on blindness. A counter who sees the photograph sees the label's ink. A counter who can compare shapes can match a label to a word on the big page without any typed text. The writing must be blanked in the images. The outside map's ink masks can do this, but most of that map is unchecked machine work.
- The label link. The order of work puts "label beside part" after this test. This test needs it for every small plant in the list. The order is wrong.
- Boxes on photographs, "none" answers, second choices, and many-to-one matches.
- Fold-out panels. Folio 102 is in most of the published pairs.
- The fact that an AI counter may know the published pair lists. Blind to the text can be reached. Blind to earlier matching cannot. Record it.
- An honest word on strength. With about 22 pairs it can only see a strong link. The outside count was 1 in 22.

### B. Section G's maker, scored on all habits at once

Steps:

1. Take the empty frame of the real book: sheets, pages, blocks, lines, word counts, label places, scribe spans. No words.
2. The maker writes a made-up book into that frame.
3. Run each habit's measure on the made-up book with the same code as on the real one.
4. Report how many of the six habits it reaches at one setting, and how many settings were tried.

What the plan lacks:

- Habits as things that can be run. A finding is a row of words. This need wants a small list: habit, the function that measures it, the real book's value, the pass band, what it needs.
- A separate place for each made-up book. Loaded "into the same tables", its names would clash with the real ones.
- Ink distance. The neighbour habit fades with distance on the page. A made-up book has no ink. The plan must say what stands in for it.
- Facing pages. The maker copies from the facing leaf. That needs the bound order, and it breaks on fold-outs.
- A count of tuning. The maker is fitted to the same six numbers it is scored on. That is fitting, not testing.

The model is not what this need is short of. The loader's layout function already gives the frame. The missing piece is the habit list.

### C. The paragraph-end recount by last-line kind

Steps: take paragraphs of three or more lines. Group by the kind of the last line. Count those whose last line is one word. One grouping over blocks and lines.

What the plan lacks: the last ordinary line, the same-row mark, the word count under both space readings, the second typed copy as its own load, and the match state of the ink.

This recount was done today with a script of about thirty lines and the loader alone. The model saves little here. What would have stopped the fault is the door asking "which line kinds?" every time.

## 6. The page card

Length: at most 60 lines, about 500 words, for the form without words. The form with words adds the page's text. Also make a list with one line per page, since even short cards for every page are too much to read at once.

Two forms, as the plan says. But the form without words must hold no number taken from the typed text. No words per line, no most common ending. Those are layout, and layout is evidence. It may say how many blocks there are and of what kind.

An example with made-up content. The page name does not exist.

```
PAGE f200r      card without words, made 2026-12-29 from build 0007

OBJECT
  leaf f200, front side, one panel (not a fold-out)
  sheet q21s2 (also X2); the other leaf of this sheet is f205
  place in the binding today: 401 of 452; faces f199v
  photograph: image 0999 (the library's number)
  leaf status: open from the start

TAGS FROM THE MAIN TYPED COPY (other people's judgement)
  section: plants    writing style: A    scribe: 1, no change on this page

PICTURES (frozen list 2026-12-29, two counters, writing blanked)
  f200r.d01  plant, whole page; both counters agree
  f200r.d02  small root, lower left; one counter only

WRITING (kinds and places only)
  f200r.B1   paragraph, lines 1 to 6, right of d01, last line ordinary
  f200r.B7   paragraph, lines 7 to 11, below d01, last line a title
             on the same row as line 10
  f200r.B12  label, beside d02 by the nearest-box rule (ink place: machine, unchecked)
  not typed: a folio number in a later hand, top right

LEFT OUT OF THE DEFAULT LOAD
  nothing on this page
```

What must never be on a card:

- A finding, lead or verdict about this page, or what an earlier reviewer thought. It steers.
- Plant-name guesses, unless the task is about them. They steer picture matching.
- Any number from the typed text on the form without words.
- A typed count beside a box that the reader is asked to fill by eye. That was a fault of the eye-check sheet.
- A meaning for any word.
- Machine paths, people's names, or anything about who ran what.
- On the form with words: rare signs as hidden characters. Write them in the typed copy's own form.

## 7. Runs and run files (tables 12 and 13, rules 9 and 10)

### Is one row per run the right unit?

Yes for "which code, which input, which result". No for the verdict and no for counting tests.

The record has three units already and they do not line up: TRIED.csv has 379 rows (one per thing tried), the ledger counts about 5,600 tests, and there are over 1,000 result files. One run of the held-back program gave 14 verdicts. One run of the paragraph-end program was 1 counted test and 11 reported sets.

So:

- A run is one start of one program. Crashed, stopped and repeated starts are runs too.
- The verdict does not go on the run. It goes on one row per claim. TRIED.csv is already that table. Add a run-name column to new rows. Never rewrite old rows.
- The run holds two numbers written by the program: counted tests and reported figures.
- A proof on made-up books is one run, however many trials it holds.
- A finding points to several runs: the proof, the real run, any recount.

### The exact code version for old runs

For most old runs it cannot be known. See findings 2 and 3 at the top. Do not fill the gap with a guess. Grade it:

| Grade | Meaning |
|---|---|
| A, exact | The run recorded its own version. No old run has this |
| B, reproduced | A named version, run again on the same input with the same seed, gives the same result file. This is the strongest proof there is, better than a remembered version |
| C, bounded | The script is the same in the published versions just before and just after the result's date |
| D, earliest known | Only a later published version exists. The code may have changed in between |
| E, unknown | Only today's file and its fingerprint |

Notes:

- File dates on disk are weak evidence. Copying a folder resets them. Prefer a date or seed written inside the result file.
- Running again to reach grade B reads the text again. Log it as a reproduction. It is not a new test. If the number differs, publish both.
- The most useful single step is not in the plan: save the whole working copy to version control now. Until then, every run made today is an "old run" tomorrow.
- Give each code link as a full web link to the published copy at a fixed version. Where the code was never published, say so in the row.

### How to flag a finding from faulty code

Do not edit the finding or the run. Add two small append-only tables.

- `faults`: fault name, date found, who found it (for example "third outside review"), file, function or lines, first and last version affected, what is wrong, how sure.
- `fault_hits`: fault, run, checked or not, and the effect on that run: verdict changed, number changed, wording only, none, or not checked.

A finding's state is then worked out, not typed: stands; stands with a corrected number; under question (a fault touches it and is not yet checked); withdrawn.

Three things make this work:

- A fault in a shared file touches every run that used it. So the run record must list every project file the program loaded, each with its fingerprint, not only the main script. Without this, question 6 of the plan cannot be answered.
- Faults in inputs count too (a picture table with a mistake, a count that was not blind). Same table.
- The fifteen faults listed by the third review are the first rows. They fit this shape as they stand.

### What each program should write by itself, from now on

At the start, before the first read, one small file per run:

- run name, time, script, the fingerprint of the script and of every project file it loads
- the saved version of the repository, and whether there are unsaved changes (a counted test refuses to run if there are)
- the command line and the seed
- the plan file, its fingerprint and its public link (a counted test refuses if the plan is not published)
- the versions of Python and the main libraries
- state: started

During the run: every call of the door writes its log line with the run name.

At the end: state finished, each result file with its fingerprint, counted tests, reported figures, and the verdict for each claim, worked out by the program from the plan's rule.

On a crash: state crashed. The started file stays. The run-once guard is then simply "does any run file exist for this plan?".

One file per run, not one shared table. Several agents share one copy of the repository, and two programs adding to one file at once will lose rows. The runs table is made from the files.

No user names and no machine paths in a run file. Paths are written from the top of the repository.

### Should these tables come before the picture layer?

Split the answer.

- The run recorder, the door and the check: yes, first. About a day. They pay back on every later run, the drawn-twice test included.
- Filling in old runs: no. Tracing 379 rows and over 1,000 result files is days of digging for little gain. Trace only the runs behind the findings still carried forward. Mark the rest "not traced". A second helper can do this alongside.
- The picture work for the drawn-twice test does not wait for any of the filling-in. It is the only part of this plan that can produce new evidence.

## 8. My corrected minimal version

### Files

No file below holds a manuscript word. All are made by the build unless marked "by hand".

| File | One row is | Columns |
|---|---|---|
| `model/manifest.json` | (one file) | each input's name, version and fingerprint; build number and time; the builder's fingerprint; row counts |
| `model/sheets.tsv` | a folded sheet | sheet, second_code, quire, sheet_in_quire, leaves, foldout, how_sure, source |
| `model/leaves.tsv` | a leaf | leaf, sheet, partner_leaf, position_in_quire, present_or_missing, foldout, loader_leaf, release_state, release_date |
| `model/pages.tsv` | a page or panel | page, leaf, side, panel_no, bound_order, section_zl, style_zl, scribe_zl, scribe_mixed, in_default_load |
| `model/photos.tsv` | a photograph | photo, library_number, fingerprint, width, height, pages_shown |
| `model/lines.tsv` | a typed line | line, page, raw_tag, kind, row_mark, shares_row_with, block, order_in_block, text_line_no, pieces, words_if_joined, drawing_breaks, is_ring, hand_kind, in_default_load |
| `model/blocks.tsv` | a paragraph, ring, spoke, label, title or outside note | block, page, kind, first_line, last_line, last_ordinary_line, last_line_kind, lines, is_last_on_page, start_is_typists_choice, marks_source |
| `model/scribe_spans.tsv` | a run of words by one scribe, only where a page is mixed | page, from_word, to_word, scribe, source |
| `model/ink.tsv` (stays on our machine) | a word place in the outside map | word, map_word_id, match (same, differs, none), trust, photo, box, ink_box, map_holdout |
| `model/pictures/drawings.tsv` | a drawing in the frozen list | drawing, page, photo, box, kind, row, place_in_row, listed_by, date |
| `model/pictures/counter_A.tsv`, `counter_B.tsv` | one counter's answer | drawing, first_choice, second_choice, sureness, note (top of file: who, date, images shown, could have seen published lists) |
| `model/pictures/same_drawing.tsv` | an agreed pair | pair, small_drawing, big_page, how_agreed, merge_rule |
| `model/pictures/label_of_drawing.tsv` | a label tied to a small drawing by rule | drawing, block, distance, rule, ink_trust |
| `model/pictures/freeze.json` | (one file) | the fingerprint and date of each picture file, and where it was published |
| `runs/<run name>.json` | one run | as in section 7 |
| `model/runs.tsv`, `model/run_files.tsv` | made from the run files | run, start, state, script, plan, read_kind, counted_tests, reported_figures, version, version_grade; and run, role (plan, code, module, input, result, write-up, log), path, version, fingerprint, link |
| `model/faults.tsv`, `model/fault_hits.tsv` (by hand, append only) | a fault; a fault touching a run | as in section 7 |
| `logs/reads.log` | one call of the door | as in section 4 |

Code:

- `src/loader.py`: a small change to keep what it drops today.
- `src/book.py`: the door. No defaults. Logs every call. Gives words, other readings, scribe per word and ink places at read time.
- `src/runlog.py`: writes the run file at start and end.
- `src/model_build.py`: makes the tables.
- `src/cards.py`: makes the page cards and the one-line-per-page list.
- `tests/test_one_door.py`: fails if any other script names a text file.
- `tests/test_model.py`: the self-checks below.

Evidence layer: no new tables. Use the published map as the one source for findings and ideas. Add the finding's name to TRIED.csv rows and run files.

### Build steps

1. Save the whole working copy to version control. Add the run recorder, the door and the one-door check. Move the seven scripts that read the outside map onto the door, or mark them retired.
2. Change the loader to keep the same-row mark, the raw tag, the two drawing marks apart, and other readings. Check that every published result that can be re-run without breaking a run-once rule still gives the same number.
3. Build sheets, leaves, pages, photos, lines and blocks. One logged whole-book read per build, kind "build".
4. Build the ink table, with the match test.
5. Make the cards.
6. Pictures, only for the drawn-twice test: the list, the blanked images, the two counters, the freeze, the label rule.
7. Trace the old runs behind the findings still carried forward.

### Self-checks

- Page, line and word totals equal the loader's, four ways: open and all pages, loose text in and out.
- Every leaf in the hold-back list exists. Every page's leaf is in the sheet table. Partner leaves point back at each other. Each sheet has two leaves, apart from a written list of exceptions.
- The two leaf names differ only for folios 85 and 86.
- The two sheet codes match one to one.
- Every name is unique. No name from the last build has gone.
- Every line is in exactly one block. Blocks do not overlap. Every last ordinary line is of the ordinary kind.
- The ink match rate is reported by trust level. The build fails under a mark set in advance.
- No file has a column outside its written list, so no word column can slip in.
- Building twice gives the same bytes.
- The one-door check passes.
- Every run file is well formed. Every fault hit and every TRIED.csv run name points at a run that exists.
- The picture files match their published fingerprints.

### Size and effort

| Part | Size | Effort |
|---|---|---|
| Sheets, leaves, pages, photos | 58 sheets, 116 leaves, about 225 pages, about 160 photos | with the next row |
| Lines, blocks | about 5,300 lines, about 1,500 to 2,000 blocks (my estimate, to be checked) | 1 to 1.5 days with the loader change |
| Ink | 29,236 rows | half a day |
| Door, run recorder, one-door check | 3 short files | 1 day |
| Cards | about 225 small files and one list | half a day |
| Pictures for the drawn-twice test | 100 to 200 drawings, 2 counter files | 1 day, plus the counters' time |
| Old runs behind standing findings | 20 to 40 runs | 1 day |

About five working days in all. Everything fits in a few megabytes. The plan's own alarm ("if step 1 takes more than a day, stop") will ring, because fold-outs and the same-row mark are fiddly. Set it at a day and a half.

### Leave out for now

- The signs table and the general links table.
- A stored words table or text table of any kind.
- A word-by-word match between the two typed copies.
- Drawing parts, and "label beside part" for the whole book.
- Drawings beyond the plants needed for the drawn-twice test.
- Plant-name guesses as links ("might show").
- Order-of-writing proposals (keep the empty table's name only).
- The list of writing never typed.
- New finding and idea tables.
- Tracing every old run.
- Any graph tool or saved database.

## What I am not sure of

- The meaning of each same-row code in the format guide, and of the `<~>` mark. I did not re-read the guide.
- How the outside map numbers words where a space is unsure.
- The totals of pages, lines and blocks. They are from memory of the typed copy's size, not from a count today.
- What the five extra scripts do with the outside map. I only saw that they name it.
- Whether the cut-down ink table may be published. The map's licence (CC BY 4.0) allows reuse with credit, but I did not check the terms of the word boxes it builds on.

## Credits

The transliterations are by René Zandbergen and Gabriel Landini (ZL) and by Takeshi Takahashi (IT). The scribe numbers follow Lisa Fagin Davis. The word-position map is by Ryan Allen, "Voynich glyph map", ryanallen.com/voynich, CC BY 4.0. TEI is the Text Encoding Initiative's guidelines.

AI wrote this critique, and no person has checked it.
