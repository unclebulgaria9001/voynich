# The recipe-label test: plan, proof on fake pages, and fixed pass marks

Run on 27 December 2026 (UTC): result in [RECIPE-RESULT.md](RECIPE-RESULT.md).

Plan written 26 December 2026.

**This is a plan. Nothing has been run on the real recipe pages yet.** No test number has been worked out on any
real recipe page. The open recipe pages were loaded once, only to count their layout (how many labels, lines and
words, and how long each word is). The code is written and frozen, and the one command is given below. The file that
allows the run, `results/recipe_go.txt`, has not been created.

## The answer

The test can be done, and the proof on fake pages says it is worth running once.

In short:

- Each claim can end in only one of three words: "lead", "nothing" or "cannot tell". No word of the manuscript is
  given a meaning, whatever the result.
- Ten recipe pages are open (the recipe section is also called the pharmaceutical section: jars, small drawings of
  plant parts with one-word labels, and passages of text). Nine of them have labels: 143 label words in all, 19 of
  them written on jars.
- Six recipe pages are held back and not used: the two leaves (sheets) f99 and f102, which are pages f99r, f99v,
  f102r1, f102r2, f102v2 and f102v1 (r is the front of a sheet, v the back). They were never loaded or counted.
- The typed text marks which labels are on jars and which are beside plant parts, and the order of its lines lets us
  tie most label rows to a paragraph. That pairing is a guess from typing order. It has not been checked against the
  pictures, so it may be wrong for some rows.
- A scribe who simply copies nearby words could pass claim A with no names at all. That case was not faked in the
  proof. So a pass on claim A would be a "lead", to be followed by a test that rules out plain copying, and not a
  finding.
- Some things the test cannot see: labels written in the text with a changed ending (it found those 1 time in 200),
  and weak effects (found only 3% to 57% of the time).

Seven tests are planned, for four claims. On fake pages built to the real pages' shape, each claim was found nearly
every time when the effect was strong:

| Claim, in short | Strong effect | Medium | Weak |
|---|---|---|---|
| A. A label turns up in its own row's paragraph | 100% | 99% | 57% |
| B. Labels are rare words, like names | 100% | 88.5% | 27% |
| C. Jar words look like each other across pages | 99.5% | 66% | 16% |
| D. Recipe labels turn up in the first lines of the plant (herbal) pages | 96% | 32% | 3% |

Each figure is the share of 200 fake cases in which the claim was called a "lead".

With nothing planted, 19 of 500 fake cases (3.8%) gave a false "lead" for some claim. The overall limit set was 5%.

My judgement is that all four claims are worth one run, because the run is cheap and each claim passed the power bar.
Claims A and C answer the clearest questions. Claim B is the weakest: a "lead" there could mean that labels are a
different kind of word, not that they are names. Claim A has been half-done before: its page-level test repeats an
earlier one on a smaller set of pages (see "Overlap with earlier tests").

## What happens next

1. This plan is published (committed) before anything is run on the real recipe pages.
2. Only after the owner says yes is the file `results/recipe_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/recipe_real.json` and refuses to run a second time.
4. The result is read with the fixed rules in "The three possible reports". No word is given a meaning.
5. One row is added to `TRIED.csv` (the project's list of everything tried) with the count of 7 tests.

## The frozen command

From the project's top folder:

```
python -I src/recipe_real.py
```

The script refuses to start in any of these cases:

- `results/recipe_go.txt` does not exist;
- `results/recipe_real.json` already exists;
- the planted proof (`results/recipe_planted.json`) or the frozen plan (`results/recipe_plan.json`) is missing;
- any of the first three files in the table below (the run code and the page loader) has changed since the plan was
  written;
- the open recipe pages or their counts differ from the plan.

I checked the first refusal: with no go file, it stopped with exit code 1 before loading any page.

The SHA-256 fingerprints (SHA-256 is the Secure Hash Algorithm with 256 bits; a fingerprint changes if even one
character of the file changes) of the code the real run uses:

| File | SHA-256 |
|---|---|
| `src/recipe_real.py` | `b01f89d19d3539518816434482e70399ad20dcef5247e97c93dccfa268c181b8` |
| `src/recipe_core.py` | `15a6a17339850b182c6875622dc060933a7a9dc149186bc24f017983ff709cc0` |
| `src/loader.py` | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `results/recipe_planted.json` (the proof the run reads) | `096a3ad1d17e055603122ff405f4d4cf5be042acefd5d5bd61dc6f74e9d3d847` |

The first three are also in `results/recipe_plan.json`, and the run checks them before it loads anything. The fourth
is listed here for the record. The loader is the same file the zodiac plan fingerprinted.

## The open pages

The project's held-back list (`data/holdout.json`) holds back 2 of the 6 recipe leaves.

| Leaf | Pages | Open? | Labels (on jars / beside plant parts) | Paragraph words |
|---|---|---|---|---|
| f88 | f88r, f88v | open | 3 / 13, 3 / 11 | 134, 131 |
| f89 (a fold-out) | f89r1, f89r2, f89v2, f89v1 | open | 3 / 12, 5 / 17, 3 / 13, 2 / 7 | 126, 212, 165, 145 |
| f99 | f99r, f99v | held back, never loaded | not counted | not counted |
| f100 | f100r, f100v | open | 0 / 19, 0 / 14 | 91, 79 |
| f101 | f101r, f101v | open | 0 / 0, 0 / 18 | 227, 197 |
| f102 (a fold-out) | f102r1, f102r2, f102v2, f102v1 | held back, never loaded | not counted | not counted |

Page names are the manuscript's leaf numbers: f88r is leaf 88, front side (r); v is the back. Fold-out panels carry a
second number.

All ten open pages are Currier A (one of the book's two writing styles) and, by the typed text's note, the same scribe.
So "the same Currier language and section" means all of them.

Totals: 143 label words (19 on jars, 124 beside plant parts) and 1,507 paragraph words, 1,280 of them on the nine
pages with labels. f101r has paragraphs but no labels.

## Can a label be tied to its row and paragraph? (feasibility)

What the typed text gives us:

- Every line has a kind (a short code the transcriber gave it). On these pages there are three: `Lc`, `Lf` and `P`
  (paragraph text).
- `Lc` lines are single words, one at the top of each label stretch, and they appear only on the six jar pages. `Lf`
  lines follow them. That fits "the word on the jar, then the plant-part labels beside it". I read `Lc` as a label
  on a container and `Lf` as a label on a plant part (a "fragment"), from the transcription format's list of
  kinds (the IVTFF format, short for Intermediate Voynich Transliteration File Format). I'm not sure of the exact
  wording of those definitions, but the pattern on the pages fits it.
- Lines are numbered in the order the transcriber typed them, and paragraphs are marked where they start and end.

What it does not give us:

- Which drawing a label sits beside, or where on the page anything is. There are no positions.
- Which paragraph belongs to which row of jars. We only have the typing order.
- Whether a label stretch typed after two paragraphs belongs with the paragraph above or below it.

On most jar pages the typing order is: jar word, plant labels, paragraph; jar word, plant labels, paragraph,
paragraph; jar word, plant labels, and then the page ends. So the last jar row usually has no paragraph after it, and
the row before it has two.

The pairing rule, fixed before any test was run:

1. A label stretch is a run of label lines with no paragraph line between them.
2. Each label stretch takes the paragraphs typed after it, up to the next label stretch.
3. If a label stretch got no paragraph and the stretch just before it got two or more, it takes that stretch's last
   paragraph.

What the rule gives:

| Page | Rows (jar labels, plant labels, paragraphs) |
|---|---|
| f88r | (1, 5, 1) (1, 5, 1) (1, 3, 1) |
| f88v | (1, 5, 1) (1, 3, 1) (1, 3, 1) |
| f89r1 | (1, 4, 1) (1, 5, 1) (1, 3, 1) |
| f89r2 | (1, 4, 1) (1, 4, 1) (1, 5, 1) (2, 4, none) |
| f89v2 | (1, 5, 1) (1, 4, 1) (1, 4, 1) |
| f89v1 | (1, 3, 1) (1, 4, 1) |
| f100r | (0, 13, 1) (0, 6, 1) |
| f100v | (0, 14, 1) |
| f101v | (0, 18, 3) |

So 21 of the 22 label stretches get a paragraph. The row-level test (claim A, row level) uses the 7 pages with two or
more such rows: 19 rows and 105 label words.

Weaknesses of the rule:

- Step 3 is a guess that the last jar row's paragraph was typed before its labels. It gives every jar page one
  paragraph per row except f89r2, which fits, but I have not checked it against the pictures.
- If the true pairing is plain steps 1 and 2 (the row before takes both paragraphs), the rule gives four rows a
  wrong paragraph. The proof tested this case on purpose (below). Power at the strong effect stayed at 100%, and at
  the medium effect it fell from 99% to 79%.
- The last row of f89r2 has two jar words and no paragraph. It is left out of the row-level test.
- On f89v2 the line numbers skip 26. I did not look at why.
- The pages with no jar words (f100r, f100v, f101v) have one big label block above each paragraph. There the row is
  really the page.

## The claims, frozen

A word is the same as another when every sign is the same. Signs are counted the project's usual way (`ch`, `sh`,
`cth`, `ckh`, `cph` and `cfh` as one sign each). A length class is a word's length in signs, with 1 and 2 together
and 8 or more together.

For every test, the chance value p (how often a shuffle does at least as well as the real pages) is (1 + shuffles at
or above the real value) ÷ (1 + 10,000 shuffles), one-sided. The shuffles start from the fixed seed 20261228, so
anyone running the code gets the same shuffles.

| Test | Claim | The number measured | The chance test (null) |
|---|---|---|---|
| A_row (row level) | A | Share of label words found in their own row's paragraph | Labels dealt among the rows of the same page. Each row keeps its number of labels |
| A_page (page level) | A | Share of label words found in their own page's paragraphs | Labels dealt among the 9 labelled pages. Each page keeps its number of labels |
| B_unseen (never seen) | B | Share of label words never seen in the running text | A matched resample: inside each length class, the "label" or "paragraph word" tag is shuffled among the labels and the paragraph words of the same 9 pages |
| B_atmost1 (seen at most once) | B | Share of label words seen at most once in the running text | The same |
| C_same (same or one sign apart) | C | How often two jar words on different pages are the same or one sign apart, minus the same for two plant labels on different pages | The jar or plant tag shuffled among labels of the same length class, across the 6 jar pages |
| C_startend (same start or end) | C | The same, but counting pairs with the same first two signs or the same last two signs | The same |
| D_herbal (herbal first lines) | D | Share of label words found in the first paragraph line of any open herbal page | Matched resample, as in B |

"Running text" for claim B is all paragraph text of the open Currier A pages outside the recipe section: 6,720 words.
Neither the labels nor the paragraph words they are compared with are part of it.

"First lines of the herbal pages" for claim D is the first paragraph line of each of the 96 open herbal pages, both
writing styles (one of them, f65v, has no style marked in the typed text): 797 words.

## The fixed pass marks

- The Holm method across all 7 tests, with an overall false-alarm limit of 0.05. The Holm method sorts the p values
  from smallest up: the smallest must be at most 0.05 ÷ 7 = 0.0071, the next at most 0.05 ÷ 6, and so on, stopping
  at the first that fails.
- A claim counts only if its planted power at the strong effect is at least 0.6. All four met that mark (100%, 100%,
  99.5% and 96%), so no claim is "cannot tell by rule".
- Test count: 7 on the real book. That is the whole count. Nothing else is run on the real pages.

## The three possible reports

Each claim gets one of three words, with numbers: "lead", "nothing" or "cannot tell". No reading of any word is
allowed in any case. The real run saves counts, shares and p values only, never a word.

- Claim A: "lead" if A_row passes Holm. If only A_page passes, the report is "cannot tell": words reused on the same
  page can do that alone (it was found before, in LABELREF.md, and the proof below shows it). So the page-level part
  of claim A on its own can never give more than "cannot tell". "Nothing" if neither passes.
- Claims B, C and D: "lead" if any of the claim's tests passes Holm, "nothing" if none does.
- Any claim whose planted power at the strong effect were under 0.6 would be "cannot tell", whatever it showed.

## What a "lead" would and would not mean

It would mean a tie between labels and the text near them, or between labels and other labels, stronger than chance
allows. It would not mean that any label has been read, that the paragraphs are recipes, or that the labels are names.

Each lead has a plainer explanation that the test cannot rule out:

- A: words reused close together in writing order. The rows are written close to their paragraphs, so a scribe who
  copies nearby words would pass this test with no names at all. That case was not faked in the proof. A "lead" on
  claim A would therefore need a copying control next (a test, planned in advance, of whether plain copying of nearby
  words explains it) before it could count as a finding.
- B: labels may just be a different kind of word, such as a different spelling habit for words standing alone.
- C: jar words may share a written form (say, a common first sign) for reasons of layout or style.
- D: shared word stock between two sections that both draw plants.

Any lead would need its own plan, written and published in advance, on other pages. The held-back f99 and f102 would
be the natural place, but they can be opened only once, with the owner's yes, and they are not part of this plan.

## What a "nothing" would and would not mean

It would rule out only the effects the proof could see: labels copied letter for letter into their own row's text at
about 3 in 10 labels or more (claim A), most labels being rare made-up words (B), jar words drawn from a small shared
set on most jars (C), and recipe labels repeated in the plant pages' first lines at about half the labels (D).

It would not rule out:

- labels that are names but are written differently in the text, for example with a changed ending. The proof shows
  the test is blind to that: with every copy's last sign changed, claim A was found 0.5% of the time (1 in 200);
- labels that are quantities, part names ("root", "leaf"), numbers, or not words about the drawings at all;
- paragraphs that are not recipes, or that never name their ingredients;
- a wrong pairing of rows and paragraphs worse than the one tested;
- weak effects: at the weak rates the power is 3% to 57%.

## The planted proof

Fake recipe pages copy the real open pages' structure exactly: the same lines in the same order, the same kinds
(`Lc`, `Lf`, `P`), the same paragraph starts and ends, and the same length in signs for every word
(`src/recipe_structure.py`, `results/recipe_structure.json`). I loaded the open recipe pages only to record these
counts. No word or sign on them was saved or used, and no statistic was worked out on them.

The fake words are real Voynich words, drawn by length from the open Currier A paragraph text outside the recipe
section. For each fake case those source pages are split at random. About a third fill the fake recipe pages and the
fake herbal first lines; the rest stand in for the running text (about 3,900 to 4,700 words, smaller than the real
6,720).

Copies made by planting get copying errors at the rate the project's two typed copies of the book disagree (as in the
zodiac plan): 1.3% of signs changed, 3.9% of words with a sign added or lost.

What was planted, at strong, medium and weak strength:

| Case | What is planted | Strong / medium / weak |
|---|---|---|
| A | Each label is copied into its own row's paragraph | chance 0.6 / 0.3 / 0.15 for each label |
| A, wrong pairing | The same, but the true rows follow plain steps 1 and 2; the test still uses step 3 | the same |
| A, changed ending | The same as A, with each copy's last sign changed | strong only |
| B | Each label is a rare made-up name (a word of the same length with one sign changed) | 0.6 / 0.3 / 0.15 |
| C | Each jar word is one of 4 related jar words sharing their first two signs | 0.8 / 0.5 / 0.3 |
| D | Each label is copied into a random herbal first line | 0.5 / 0.25 / 0.1 |
| Nothing | Nothing planted | 500 cases |
| Page reuse | Each page leans on its own 60 favourite words (30% of its words, labels too); no row tie, no names | 200 cases |

Each fake case used 1,000 shuffles a test (the real run uses 10,000) and the full Holm rule. 200 cases a cell.

### Power: how often each claim was called a lead

| Case | Claim A | Claim B | Claim C | Claim D |
|---|---|---|---|---|
| A strong | 100% | 0.5% | 2% | 3% |
| A medium | 99% | 1.5% | 0.5% | 0.5% |
| A weak | 57% | 1.5% | 0.5% | 0% |
| A, wrong pairing, strong | 100% | 0% | 1.5% | 0% |
| A, wrong pairing, medium | 79% | 1.5% | 1.5% | 0.5% |
| A, wrong pairing, weak | 26.5% | 0.5% | 1.5% | 0.5% |
| A, changed ending, strong | 0.5% | 0% | 0% | 9% |
| B strong | 0.5% | 100% | 1% | 0% |
| B medium | 0.5% | 88.5% | 1% | 0% |
| B weak | 0.5% | 27% | 0% | 0% |
| C strong | 0% | 20.5% | 99.5% | 0% |
| C medium | 0% | 12.5% | 66% | 0% |
| C weak | 0% | 2% | 16% | 0% |
| D strong | 0.5% | 1.5% | 2% | 96% |
| D medium | 0% | 1% | 1.5% | 32% |
| D weak | 0.5% | 1.5% | 0.5% | 3% |

Each cell is out of 200 fake cases, so the figures go in steps of 0.5%.

Read each claim's own plant (case A for claim A, and so on) for its power; the other columns show how often a claim fires on someone else's plant. Claim B also fires on the C plant (12.5% to 20.5%), because the planted jar
words are new words and so rare. That comes from how the fakes were made, not from a fault in the test.

### False alarms (nothing planted)

| Fake set | Cases | Any claim called a lead | Share of p values at or below 0.05, by test |
|---|---|---|---|
| Nothing planted | 500 | 19 (3.8%) | A_row 3.0%, A_page 4.4%, B 5.2% and 4.6%, C 3.4% and 4.2%, D 6.0% |
| Page reuse, no names | 200 | 5 (2.5%) | A_row 4.5%, A_page 98%, the rest 2% to 4.5% |

A fair test puts about 5% of p values at or below 0.05. All seven stay close to that.

The page-reuse set is why claim A needs the row level. When each page simply reuses its own favourite words, the
page-level test passes Holm 91.5% of the time, while the row-level test passes 0.5% of the time.

### Changes made on fake pages before freezing

Two choices were changed after seeing fake results, before anything was run on the real recipe pages. The first
proof's files are kept in `results/recipe_planted_v1/`.

1. Matching. At first, claims A and D counted a label as found if the text held the same word or one a sign away
   (the near-match rule of LABELREF.md). In fake herbal first lines, 83% of words already have such a neighbour, so
   it found almost everything. On 100 fake cases at the medium effect, exact matching gave claim A 98% against 82%,
   and claim D 31% against 12%. Exact matching was chosen. The design-stage files are
   `results/recipe_planted_*_x*_5000.json`. The cost is the blind spot for changed endings, shown above.
2. The jar-word chance test. At first the jar or plant tag was shuffled inside each page, ignoring length. With
   nothing planted, the start-or-end test gave p at or below 0.05 in 17% of fake cases (fair is 5%), and the overall
   false-alarm rate was 6.4%. Jar words have their own lengths, and words of the same length share endings more.
   The tag is now shuffled only among labels of the same length class. A check on 200 fresh no-effect cases gave 4%,
   and the full proof gave 4.2%.

## Overlap with earlier tests

I searched `TRIED.csv` (the public copy, 341 rows) for "label", "recipe", "pharma", "jar" and "name".

- LABELREF.md (round 5, 12 tests by the ledger's estimate, not in `TRIED.csv`) asked whether label words turn up in
  their own page's text more than on other pages of the same section, across all open pages, recipe pages included.
  It found a small same-page lift (1.11 times chance). A_page repeats that test on the recipe pages alone. It is
  declared here as a repeat and counted again. Its result alone can only give "cannot tell". The row-level test,
  the rarity test, the jar test and the herbal-link test have not been run before in this project.
- CYCLES.md used jar labels and recipe pages as controls for a day-count test. Different question, same pages.
- CRIB-PLAN.md and CRIB-RESULT.md looked for real-language plant names in the first word of herbal pages. Claim D
  looks only for the book's own recipe labels in herbal first lines, with no outside names. Same herbal pages,
  different question.
- RECIPES.md (follow-up 8) asked whether the running text is shaped like recipes. It did not use the labels.
- HELDBACK-PLAN.md has a section-level label claim and a page-level label item for the held-back leaves. This plan
  never touches held-back leaves, nothing named `heldback_*` was run or opened, and no go file was made, so the two
  cannot interact.
- Outside work, from IMAGES.md: Marco Ponzi (2017) found about 4 close matches of jar-section labels in the text
  beside them, in over 200, by hand. Zhang and Sheng (2026, draft) found labels in their own page's text 14.4% of
  the time against 12.3% to 14.6% when moved to other pages. Neither used rows.

## Honest limits

- The pairing of rows to paragraphs comes from typing order, not from the pictures. I'm not sure it is right for the
  jar rows typed after two paragraphs.
- Ten open pages is a small sample. The row-level test has 19 rows and 105 label words. Weak effects will be missed.
- The fake pages are built from real Currier A words outside this section, filled in at random. Real recipe pages
  repeat words in local ways the fakes only partly copy (the page-reuse set is one such case). Row-level copying by
  writing order was not faked, and it would make claim A pass with no names.
- The fake running text is smaller than the real one (about 3,900 to 4,700 against 6,720 words). So in the real run more words
  will have been seen before, and claim B's power may differ a little.
- The strong effects are generous, especially claim D's (half of all labels repeated in plant-page first lines).
  Claims C and D have power of only 66% and 32% at the medium effect.
- The kinds `Lc` and `Lf` are the transcriber's reading of the pictures. If a label was given the wrong kind,
  claim C is weakened.
- Claim B compares label words, which stand alone, with words inside running text. A difference could come from that
  alone.
- The length classes, the planted rates, the 4-word jar set and the two-sign start and end were my
  choices. Other reasonable choices would give a slightly different test.
- The test count on the real book for this plan is 0 so far, and 7 when the run is done.

## Files

- Plan, frozen settings, shape and fingerprints: `results/recipe_plan.json` (written by `src/recipe_plan.py`).
- Code: `src/recipe_core.py` (pairing, statistics, chance tests, Holm, reading rules), `src/recipe_real.py` (the one
  real run, not run), `src/recipe_plant.py` (fake pages and the proof), `src/recipe_planted_summary.py`,
  `src/recipe_structure.py` (counts and lengths only).
- Structure: `results/recipe_structure.json`.
- Planted proof: `results/recipe_planted.json` (summary) and 23 part files: 19 for the proof used,
  `results/recipe_planted_<case>_<start>.json`, and the 4 design-stage files `results/recipe_planted_*_x*_5000.json`.
  The first proof, from before the two changes: `results/recipe_planted_v1/`. Run logs: `logs/recipe_plant.log`
  (first proof) and `logs/recipe_plant2.log` (the proof used).

Fingerprints of the proof's own code, for the record: `src/recipe_plant.py`
`bbff9085728226b354867ab4869e67e7a8dc2cfc432628d90c41aa2b73c30708`, `src/recipe_structure.py`
`985f0a4536f99f884ee1615d4db5eb69dc0ff5a52ffcec22f6278aa991034452`, `src/recipe_plan.py`
`1eff516b16a141fbe1a4195510fe8e7124c96355498a2f1c09b5cc703b73adc6`, `src/recipe_planted_summary.py`
`a5023c8fe330fba9663e2cb57f3cb0a70f24d410c4147a5282797b8f6b21b9bb`.

## Not in this plan

Several ideas have been raised since this plan was frozen, mostly in [ROUND13.md](ROUND13.md) (the panel of AI models
asked how to test the tie between pictures and text) and in
[community/recipe-section-jars-and-passages.md](community/recipe-section-jars-and-passages.md) (a public video's
counts on the recipe pages). Each of them needs counts taken from the pictures (jars, rows, drawings, which drawings
are repeats). Those counts must be gathered blind first, by people who have not seen our text results, with the
writing covered and the counting rules written down in advance. So they wait for a later plan:

- passage length against the number of drawings beside it;
- the order in which label words appear in a passage, against the order of the drawings;
- the same drawing carrying the same word where it is drawn again;
- passages paired with jars from blind picture counts, instead of from typing order as here.

None of them is part of the 7 tests above, and none will be run under this plan.

## Corrections made before publishing

A check before publishing recounted the plan's numbers from the result files and read the frozen code against the
plan's words. The code, the pass marks and the fingerprints are unchanged. These statements were corrected:

- The power tables now give exact figures, in steps of 0.5%. Before, values ending in .5 were rounded unevenly (for
  example, claim B at the medium effect is 88.5%, claim C at the strong effect 99.5%, and some 1.5% cells were shown
  as 1%).
- With every copy's last sign changed, claim A was found 0.5% of the time (1 in 200), not 1%.
- In the page-reuse set, the page-level test passes Holm 91.5% of the time, not 92%.
- Claim B fires on the C plant 12.5% to 20.5% of the time, not 12% to 20%.
- The fake running text is about 3,900 to 4,700 words, not about 4,700.
- The run checks the fingerprints of three files; the fourth in the table (the planted proof) is listed for the
  record only. The plan said "any of the three files below" above a table of four.
- The 23 part files are 19 for the proof used and 4 from the design stage.
- One of the 96 herbal pages (f65v) has no writing style marked in the typed text.

The plain-language summary at the top and the section "Not in this plan" were also added at this check.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Line kinds and locus codes: the IVTFF transcription format, https://www.voynich.nu/software/ivtt/IVTFF_format.pdf
  (as named in `src/loader.py`).
- Copying error rate and the plan's discipline: the project's ZODIAC-PLAN.md and CRIB-PLAN.md, and the rules of 26
  December in TESTS-LEDGER.md.
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- Earlier outside work on labels, as cited in IMAGES.md: Marco Ponzi, 2017, https://www.voynich.ninja/thread-2013.html ;
  Zhang and Sheng, 2026 (draft), https://arxiv.org/html/2610.34499v1 .
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .

AI wrote and ran this, and no person has checked it.
