Run on 27 December 2026 (UTC): result in [PICREC-RESULT.md](PICREC-RESULT.md)

# Picture counts and the recipe text: plan, proof on fake data, and fixed pass marks

Plan written 27 December 2026.

**This is a plan. The test has not been run on the real recipe pages.** The file that allows the run,
`results/picrec_go.txt`, has not been created. One slip happened while checking the code, and it is described in
"What the designer has seen" below.

## The answer

Of the three questions, only the first is worth running, and only a strong link can show up in it.

In short:

- Q1 asks: does a row with more drawings get a longer passage? It can be tested on 17 rows on 6 pages. If the link is
  strong, the test finds it 76% to 97% of the time on fake data. If it is medium, only 30% to 44% of the time.
- Q2 asks: which drawings get a label? It is not worth running. Inside the rows that have labels, the two counters do
  not agree that any single drawing lacks one. The drawings with no label come as whole rows or a whole page. A test
  that compares drawings inside a row has nothing to work with.
- Q3 asks: does the label word change with the kind of drawing? It is not worth running. Labels can be matched one to
  one with drawings in only 4 rows (14 labels). Both counters call every one of those drawings a whole plant, so
  there is no other kind to compare with.
- One counted test in all (Q1). The correction for running several tests (the Holm method) therefore leaves the pass
  mark at 0.05.
- With nothing planted, the test gave a false "lead" in 2.7% of 5,000 fake cases.
- Two layouts with no real link stayed quiet: bigger pages with more of everything (2.4%), and passages that fill the
  same space whatever the drawings (2.4%).
- A third layout trap is real: on these pages the top rows tend to have more drawings. So a habit of writing a longer
  first passage could pass for a link. A fixed check on page position, set in advance, cuts that false "lead" to 0% to
  3.7%.
- Each question can end in only one of three words: "lead", "nothing" or "cannot tell". Q2 and Q3 are fixed at
  "cannot tell" now, before any run.
- The held-back recipe leaves, f99 and f102, were never loaded or looked at.

My judgement: worth one run for Q1, as a quick check of one claim. The claim came from a video: passages stay the
same size while the number of drawings changes. The run takes a few seconds. A "nothing" would rule out only a strong
link, and would not prove the video right.

## What happens next

1. This plan is published before anything is run on the real recipe pages.
2. Only after the owner says yes is `results/picrec_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/picrec_real.json` and refuses to run a second time.
4. The result is read with the fixed rules in "The possible reports".
5. One row is added to `TRIED.csv` (the project's list of everything tried), with a count of 1 test.

## The frozen command

From the project's top folder (`C:\projects\voynich`):

```
python -I src/picrec_real.py
```

The script refuses to start in any of these cases:

- `results/picrec_go.txt` does not exist;
- `results/picrec_real.json` already exists;
- the planted proof (`results/picrec_planted.json`) or the frozen plan (`results/picrec_plan.json`) is missing;
- any file in the table below has changed since the plan was written;
- the open recipe pages, their label runs or their paragraph line counts differ from the plan.

I checked the first refusal. With no go file, it printed "REFUSED: picrec_go.txt does not exist" and stopped with
exit code 1 before loading any page.

A fingerprint (SHA-256, the Secure Hash Algorithm with 256 bits) changes if even one character of a file changes. The
run checks all six before it loads anything:

| File | SHA-256 |
|---|---|
| `src/picrec_real.py` (the run script) | `2ca7e27e47e8ef7a5983a5a27fc36b34de17b2f17ff86af99f5d981a806ae317` |
| `src/picrec_core.py` (join, statistic, exact chance test, reading rules) | `b3e112434e20391446c76937e8e969465965dc08d85be3dae97401e6d685057f` |
| `src/loader.py` (the page loader, open pages only) | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `results/blindcount/counter_one.json` (first picture count) | `b9fbd64d0a5680f459e9ef1f393d26046f781e5d15f21636d5dfa4eb53dec740` |
| `results/blindcount/counter_two.json` (second picture count) | `909255a72bcfdecc3d3a0f32fbff4b32345dfa8449d55cab0952b8be11650533` |
| `results/picrec_planted.json` (the proof the run reads for the power bar) | `63dd3972dfbd692eaee06c484fd9064854c6134da53252a1c094f1200cb044b6` |

The loader is the same file the recipe, row-label and zodiac plans fingerprinted.

## The picture counts

Two AI counters worked apart and saw only the page photographs. Their files are `results/blindcount/counter_one.json`
and `counter_two.json`, with a notes file beside each.

For every panel (one page, or one part of a fold-out) they give:

- jars;
- rows of drawings, top to bottom;
- the drawings in each row, left to right;
- each drawing's kind, and whether a word sits beside it;
- the text blocks, with their line counts and the row or jar each sits by.

Counter one described 10 panels and counter two described 9. Counter two left out the photograph with the second part
of folio 89 verso (typed page `f89v1`), because it mostly shows another page. The task mentioned a README of the
counting rules. I did not find one in `results/blindcount`, so I took the rules from the two notes files and the
fields in the files.

## The join: how picture counts meet the typed text

The typed copy lists labels and paragraphs in typing order. The counters list rows top to bottom. The join has three
steps. They are written down as a fixed table (`JOIN` in `src/picrec_core.py`).

Step 1, panel to typed page. The photograph's file name and the panel's place in it give the page. The two parts of
folio 89 recto go by their number of rows. The fold-out part has four jar rows, and the typed `f89r2` has four label
runs, so the fold-out is `f89r2` and the middle panel is `f89r1`. In the same way, the folio 89 verso panel with three
rows is `f89v2`, and the one with two rows is `f89v1`.

| Photograph | Panel | Typed page |
|---|---|---|
| 160 | the one page | f88r |
| 161 | left, middle, right (fold-out) | f88v, f89r1, f89r2 |
| 162 | the one page | f89v2 |
| 163 | left page (counter one only) | f89v1 |
| 176 | the one page | f100r |
| 177 | left, right (fold-out) | f100v, f101r |
| 178 | top page | f101v |

Step 2, label run to rows. A label run is a stretch of typed label lines with no paragraph line between them (the
same rule as the row-label plan). On the jar pages, label run 1 is row 1, run 2 is row 2, and so on, top to bottom.
There are four exceptions:

- f88r has a fourth "row": one drawing along the bottom margin. Neither counter saw a word beside it, and it has no
  typed label run, so it is left out.
- On f100r, the first label run (13 labels) covers rows 1 and 2 (5 and 6 drawings). Rows 1 and 2 have no text
  between them, and both counters put the first text block under row 2.
- On f100v and f101v there is one label run for all three rows.
- f101r has no labels at all.

Step 3, paragraphs to rows. A row's passage is the typed paragraph that the counters show under that row, or beside
that row's jar. On f88v, f89r1, f89v2 and f89v1 the last paragraph is typed before the last row's labels, but sits
just above that row, beside its jar. Both counters say so, and it goes with that row. This matches the second step of
the older recipe pairing rule (RECIPE-PLAN.md), which the pictures now back up. The fourth row of f89r2 has no passage
(neither counter shows one), so it is left out of Q1.

### How well the join worked

Typed paragraph lines against the counters' text-block lines:

| Check | Comparisons | Same | Off by one line | Off by more |
|---|---|---|---|---|
| Text in one column | 37 | 30 | 7 | 0 |
| Text in two side-by-side columns (fold-outs) | 5 | 3 | 2 | 0 |
| All | 42 | 33 | 9 | 0 |

For text in two columns, the typed lines run across both columns. Such text is compared using its longer column. On
`f89v2` the two lower paragraphs are checked together as one stretch of 8 lines.

Every row the join gives a passage to has a matching text block in both counts, never more than one line off. I
judge the pairing of rows to passages to be sound.

Labels against drawings: the typed label count equals the number of drawings with a word beside them in only 6 of 22
groups (counter one) and 6 of 20 (counter two). Often there are more typed labels than drawings with a word. For
example, f89r1's second row has 5 labels but 2 or 3 drawings, and f101v has 18 labels against 6 to 8 drawings with a
word beside them. Some drawings carry two or three words (counter one notes this on f88r). The f101v photograph is
called "part" of the page by both counters, so part of that page may be out of view; I'm not sure. Q1 does not need
labels to match drawings. Q3 does, and this is why Q3 fails.

The full join table, every line check and every label check are in `results/picrec_join.json`.

## The usable counts

| Question | What is needed | Usable after the join | Worth running? |
|---|---|---|---|
| Q1 | rows with a passage, on pages with 2 or more such rows, on panels both counters described | 17 rows on 6 pages (f88r 3, f88v 3, f89r1 3, f89r2 3, f89v2 3, f100r 2), resting on 18 drawn rows and 71 to 74 drawings | Yes, for a strong link only (power 76% at strong; bar 60%) |
| Q2 | rows where both counters agree some drawings have a word and some do not | 0 of 20 rows. Counting "unsure" as "no word" gives 1 | No: power 0% |
| Q3 | labels matched one to one with drawings whose kind both counters agree is not a whole plant | 0 (14 labels can be matched, all on whole plants) | No |

Pages left out of Q1, and why:

- f100v, f101v and f101r have one passage area for the whole page, so a within-page comparison is impossible.
- f89v1 was described by counter one only.

On counter two's counts, f88v's three rows all have 3 drawings, so that page tells nothing for counter two. That
leaves 5 pages that vary.

## Q1: the one counted test, frozen

Question: inside a page, does the row with more drawings have the longer passage?

| Part | Fixed choice |
|---|---|
| Unit | One row (a label run) with its passage: the 17 rows above |
| Amount of writing | Words in the typed passage (lines are too coarse: 3 to 9 per passage) |
| Drawings | The counter's number of drawings in that row (rows 1 and 2 together for f100r's first unit) |
| The number measured | For each page, the correlation between drawings and the logarithm of words, times the page's number of rows; added over pages. Correlation is a number from -1 to 1 for how well two things rise together. Each page counts about once, so f100r's big merged row cannot carry the result alone |
| Chance test (null) | Passage lengths moved among the rows of the same page, every possible arrangement counted once: 6 × 6 × 6 × 6 × 6 × 2 = 15,552 arrangements. The p value (how often chance does at least as well) is exact, with no random shuffles |
| Direction | One-sided: more drawings, more words |
| Counter disagreement | The test is done twice, once with each counter's drawing counts. The p value used is the larger of the two, so both must pass |
| Kinds | Not used |

Why the shuffle stays inside the page: each page keeps its own passage sizes in every arrangement. So page size, line
width, the hand and the page's layout cannot make the test pass. Only how passage length is spread among a page's
rows can.

The position guard (fixed now, and not a counted test). On these pages the top rows tend to have more drawings. The
within-page correlation between drawings and "being higher on the page" is 0.47 for counter one and 0.29 for counter
two. So a scribe who simply writes a longer first passage would look like a link. The run therefore works out the
same number a second time, with page position (top passage first) in place of drawings. A pass counts as a "lead"
only if its p value is below the position guard's p value. If the drawings pass but position does as well or better,
the answer is "cannot tell". This guard can only turn a pass into "cannot tell", never create one, so it adds no
false alarms.

## The fixed pass marks

- Counted tests: 1 (Q1). The Holm method over 1 test leaves the pass mark at p ≤ 0.05. Nothing else is worked out on
  the real pages.
- The power bar: Q1 counts only if its planted power at the strong link is at least 0.6. It is 0.76, the lower of the
  two strong cells below.
- Q2 and Q3 fall short of the bar, and are fixed at "cannot tell" now. Nothing is computed for them on any word.

## The possible reports

- Q1 "lead": both counters' p values are at or below 0.05, and both are below the position guard's p value.
- Q1 "cannot tell": both pass, but page position alone does as well or better.
- Q1 "nothing": at least one counter's p value is above 0.05.
- Q2 and Q3: "cannot tell" (too few usable units), whatever happens.

The run saves passage word counts, the two p values, the guard and the verdicts. It never saves or prints a word.

## The planted proof

The fake data keep the real structure: the 17 real rows on 6 pages, and the two counters' real drawing counts for each
row. Only the passage lengths are made up. Inside a page, passage size varies by about 30%, and page sizes differ.
No real passage length was used. The test was run exactly as it will be on the real pages (exact null, both counters,
position guard).

What was planted for Q1 (the link is a within-page correlation between drawings and the logarithm of words):

| Fake set (plain name) | Code name | What is planted |
|---|---|---|
| Link, true count known | `tie` | Strong 0.8, medium 0.5, weak 0.3. The true count is the average of the two counters' counts |
| Link, true count unsure | `tie_unsure` | The same, but each row's true count is drawn from every reading either counter gave (their count and their "other reasonable count"). This copies the counters' own doubt |
| Layout: page size | `page_size` | Bigger pages get longer passages and more drawings. No link inside a page. Must stay quiet |
| Layout: fill the space | `fill` | Every passage on a page is about the same size, whatever the drawings. Must stay quiet |
| Layout: longer first passage | `top_longer` | The first passage on a page is longer, the next shorter (strong 0.8, medium 0.5). No link to drawings |
| Layout: longer last passage | `bottom_longer` | The reverse (0.8) |
| Nothing | `null` | Nothing planted |

### Q1 power and false alarms

Share of fake cases ending in each answer:

| Fake set | Cases | "lead" | "cannot tell" (position does as well) | Both counters passed, before the guard |
|---|---|---|---|---|
| Link, true count known, strong | 2,000 | 97.1% | 1.2% | 98.3% |
| Link, true count known, medium | 2,000 | 44.2% | 3.4% | 47.5% |
| Link, true count known, weak | 2,000 | 17.4% | 1.3% | 18.6% |
| Link, true count unsure, strong | 2,000 | 76.0% | 0.8% | 76.8% |
| Link, true count unsure, medium | 2,000 | 29.7% | 1.4% | 31.1% |
| Link, true count unsure, weak | 2,000 | 12.9% | 0.5% | 13.4% |
| Nothing planted | 5,000 | 2.7% | 0.1% | 2.8% |
| Layout: page size | 2,000 | 2.4% | 0.8% | 3.1% |
| Layout: fill the space | 2,000 | 2.4% | 0.3% | 2.7% |
| Layout: longer first passage, strong | 2,000 | 0.05% | 6.7% | 6.8% |
| Layout: longer first passage, medium | 2,000 | 3.7% | 4.5% | 8.2% |
| Layout: longer last passage, strong | 2,000 | 0% | 0% | 0% |

How to read it:

- The false-alarm rate with nothing planted is 2.7%, under the 5% limit. Requiring both counters to pass makes the
  test a little cautious. Each counter alone gave 5.2%, as a fair test should.
- Power passes the bar only at the strong link. At medium (correlation 0.5), the test finds the link less than half
  the time.
- Without the guard, the longer-first-passage layout would have given a false "lead" 6.8% to 8.2% of the time. With
  the guard, 0.05% to 3.7%, and the rest become "cannot tell". The guard cost little power: 98.3% fell to 97.1% at
  strong.
- Counter one's counts alone would have passed the longer-first-passage layout 18% to 27% of the time. Its drawing
  counts fall more steeply down the page than counter two's.

### Q2 proof: why it is not worth running

The Q2 design, had there been data for it:

- Units: drawings in rows where both counters give the same number of drawings, so drawing k is the same drawing for
  both. Pages with no label at all are left out, which deals with f101r: a page with no labels says nothing about
  which drawings get one.
- Only a label status (word / no word) and a kind that both counters agree on are used.
- Two tests: are drawings at a row's ends (first or last) more often unlabelled, and are part-only drawings (root,
  leaf, flower or stem alone) more often unlabelled?
- The chance test moves the "no word" marks around inside each row, keeping each row's number of unlabelled
  drawings.

Fake labels were planted in two ways (400 cases a cell, 400 shuffles a case):

| Planted | A: real pattern (each row keeps its real number of unlabelled drawings) | B: made-up pattern, for information only |
|---|---|---|
| Ends unlabelled, strong | 0% | 99.3% |
| Ends unlabelled, medium | 0% | 79.8% |
| Ends unlabelled, weak | 0% | 31.0% |
| Part-only drawings unlabelled, strong | 0% | 0.3% |
| Nothing planted | 0% | 3.5% (ends), 0% (kind) |

Version A is the one that counts, because the test can only move labels inside a row. In the real counts no row has
both a labelled drawing and one that both counters agree is unlabelled. Every arrangement is then the same, so nothing
can ever pass.

Version B shows the design itself works when labelling varies inside rows, but only for position. Kind can never work
here: on the pages with labels, only 1 drawing has a part-only kind that both counters agree on.

## What a "lead" would and would not mean

A Q1 "lead" would mean: on these pages, the row with more drawings tends to have the longer passage, beyond what
page position alone gives, by both counters' counts.

It would not mean the passages list or discuss the drawings, and it would not give any word a meaning. Plainer
explanations it cannot rule out:

- The counters could see the writing. They were told not to read it, but a counter might, without meaning to, split a
  plant into more drawings where more text sits nearby. Two counters with the same habit would both pass. This is the
  biggest weakness.
- Space: a row of many small drawings might leave a different shape of space for text than a row of a few large
  ones.
- With 17 rows, one or two odd rows can carry a result.

## What a "nothing" would and would not mean

A Q1 "nothing" would rule out only a strong link: one where, inside a page, more drawings nearly always go with a
longer passage (a correlation of about 0.8). The test found such a link 76% to 97% of the time.

It would not rule out:

- a medium or weak link (found 30% to 44% and 13% to 17% of the time);
- a link with lines rather than words, or with the labels rather than the passage;
- a link hidden by layout. If the scribe filled the space beside each jar, passages would be the same size even if
  they did discuss the drawings. "Nothing" cannot tell "no link" from "the space set the length";
- a link on the pages left out (f100v, f101r, f101v, f89v1) or on the held-back pages.

A "nothing" would also not prove the video's claim that passages stay the same size. It would only mean no strong
link was seen.

## Traps designed against

| Trap | What could go wrong | What the design does |
|---|---|---|
| Layout sets the size | The scribe fills the space beside each jar | The shuffle stays inside each page. Proof: "fill the space" and "page size" stayed at 2.4% |
| Top rows have more drawings | A longer first passage looks like a link | The position guard. Proof: false "lead" down from up to 8.2% to at most 3.7% |
| Very few rows | Only big effects can be seen | Power is stated for strong, medium and weak. Only strong passes the bar, and this is said in "What a nothing would not mean" |
| The counters disagree | Their drawing counts differ by one in 3 of 9 panels, and a lot where plants are joined by thin lines | The test runs on both counts and both must pass. The proof also plants the link on counts drawn from the counters' own "other reasonable" readings (76% at strong) |
| Kinds are judgements | One counter calls a drawing "root-only", the other "whole-plant" | Only kinds both agree on are used. That leaves almost none, so Q2 (kind) and Q3 are not run |
| f101r has no labels at all | A whole unlabelled page would swamp Q2 | Q2 leaves out pages with no labels. f101r is also not in Q1, because it has one text area for the page |
| The counters saw the writing | Counts could lean towards the text | Cannot be fixed now. Said plainly as the main weakness of a "lead" |
| Held-back pages | Using them would spend the reserve | Only `load()`, which leaves out f99 and f102. Nothing named `heldback_*` was opened or run, and no go file was made |

## Observations from the counts (no chance test)

These are picture facts, not test results:

- Drawings with no word beside them come as whole units: all about 30 drawings on f101r, the 5 drawings of f101v's
  bottom row, and the single margin drawing at the foot of f88r.
- Both unlabelled rows on labelled pages are bottom rows. I noticed this only after looking at the counts, so it
  cannot now be tested as if it were planned in advance. It rests on 2 rows.
- Both counters call nearly every drawing a whole plant. One counter calls 7 drawings root-only, the other 2, and they
  agree on just one of them.

## What the designer has seen

Being open about this matters, because a plan made in advance is only worth something if the designer has not seen
the answer.

- To build the join, I read the structure file `results/recipe_structure.json` (made for the recipe plan). It holds
  every paragraph's line count and, for each line, the number of words and their lengths. I printed it for the first
  five pages while working out the join, so I have seen line and word counts of those paragraphs. I did not put them
  beside drawing counts or work out any link.
- The slip: after the plan and its fingerprints were frozen, I checked that the run script's code works, using
  stand-in pages. The stand-in passages had made-up word counts, but I built them line by line (7 to 12 words per
  typed line). That made them follow the real line counts. The dry run's output was therefore a rough, noisy look at
  a line-based version of Q1 on the real pages. It showed no sign of a positive link for counter one (p about 0.87)
  or counter two (about 0.59), and position did not stand out either.
- Nothing in the design was changed after that dry run. The fingerprints above were taken before it, and they still
  match. A reader should still treat a Q1 "nothing" with that in mind. The dry-run script is kept outside the
  project, in the session's scratch folder (`picrec_dry.py`).

## Honest limits

- The counters are two AI models (Claude Opus and Claude Sonnet), not people. They may share the same blind spots.
- Drawing counts are a matter of judgement where plants are joined by thin lines. One counter notes a row that could
  be 5 or 7.
- 17 rows on 6 pages. Only a strong link can be seen.
- The passage words come from one typed copy (Zandbergen-Landini). Uncertain spaces are taken as word breaks, as the
  loader does by default.
- The strengths (0.8, 0.5, 0.3), the 30% spread of passage size, and words on a logarithm scale were my choices.
  Other reasonable choices would give a slightly different test.
- f89r2 and f89v2 have text in two side-by-side columns. Which typed paragraph goes with which row there rests on the
  top-to-bottom order and one counter's column split. I'm fairly sure of it, but not certain.
- The test count on the real book for this plan is 0 so far, and will be 1 when the run is done.

## Files

- Plan, frozen settings, typed shape, join and fingerprints: `results/picrec_plan.json` (from `src/picrec_plan.py`).
- Join table, line checks, label checks and usable counts: `results/picrec_join.json` (from `src/picrec_join.py`,
  which also checks that the run script's page reader gives the same shape on stand-in pages).
- Planted proof: `results/picrec_planted.json` (from `src/picrec_plant.py`).
- Code: `src/picrec_core.py` (join, Q1 statistic, exact chance test, position guard, Q2 and Q3 counts, reading rules),
  `src/picrec_real.py` (the one real run, not run).
- Fingerprints for the record, not checked by the run: `src/picrec_plant.py`
  `e61d353f0f004654fd97283753a65bd6e91187412de34c5b83d9e5c222b59668`, `src/picrec_join.py`
  `995cc765eeb6d2e71f389c30a92ec25e2c8e9feedaa57e558b9096e3c3b899ff`, `src/picrec_plan.py`
  `ae73a67d120bd79d6e63c81e131fe007e0d741be69a0637c2d7ca5bc4bf0009f`, `results/picrec_join.json`
  `ff834837c709f3a8901eb5d39cfb87fed450fea9fa5b4dd29e14b52050cec85c`.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Line kinds and paragraph marks: the IVTFF transcription format, https://www.voynich.nu/software/ivtt/IVTFF_format.pdf .
- Page photographs the counters used: Beinecke MS 408 scans, https://collections.library.yale.edu/catalog/2002046 .
- Picture counts: the project's two separate AI counts, `results/blindcount/` (see FINDINGS-2026-12-27.md, section 3).
- Pairing rule and recipe layout: the project's RECIPE-PLAN.md and ROWLAB-PLAN.md.
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .

AI wrote and ran this, and no person has checked it.
