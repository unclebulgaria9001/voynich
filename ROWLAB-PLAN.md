# The row-label test: plan, proof on fake pages, and fixed pass marks

Run on 27 December 2026 (UTC): result in [ROWLAB-RESULT.md](ROWLAB-RESULT.md).

Plan written 26 December 2026.

**This is a plan. Nothing has been run on the real recipe pages.** No test number has been worked out on any real
recipe label. The only facts about the real pages used here are their layout: how many labels each row has and how
long each label is, in signs. Those come from `results/recipe_structure.json`, made for the earlier recipe plan. The
file that allows the run, `results/rowlab_go.txt`, has not been created.

## The answer

The test can be done, and the proof on fake pages says it is worth running once.

In short:

- The question: do the small label words beside the plant-part drawings on the recipe pages look more like each other
  inside one row than across rows? No word is given a meaning, whatever the result.
- Each of the three questions below can end in only one of three words: "lead", "nothing" or "cannot tell".
- 9 tests, counted in advance, with one correction for running several tests (the Holm method) across all 9.
- On fake pages with the real layout, a planted shared beginning or ending in each row was found every time when
  8 in 10 of a row's labels carried it, and 86% to 93% of the time when half did. When 3 in 10 did, only about 1 time
  in 4.
- With nothing planted, 76 of 2,000 fake cases (3.8%) gave a false "lead" on some question. The limit was 5%.
- A page-only habit (every label on a page sharing a beginning or ending, whatever its row) did not fool the row
  question: it fired 1% to 2% of the time, the same as with nothing planted.
- Plain copying of the label just before also passes the row question. So a row "lead" is a lead, not a finding: it
  needs a later test, planned in advance, that rules out copying.
- The rows are a guess from typing order, not checked against the pictures. If the guess is off by one label at each
  row edge, power at the "half the labels" strength falls from 86% to 33%.
- Six recipe pages are held back and were never loaded: leaves f99 and f102.

My judgement: worth one run. It is cheap (well under a minute), every question passed the power bar, and the
false-alarm rate is under the limit. It is the first test in this project of how labels relate to other labels in the
same row.

## What happens next

1. This plan is published before anything is run on the real recipe pages.
2. Only after the owner says yes is the file `results/rowlab_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/rowlab_real.json` and refuses to run a second time.
4. The result is read with the fixed rules in "The three possible reports".
5. One row is added to `TRIED.csv` (the project's list of everything tried) with the count of 9 tests.

## The frozen command

From the project's top folder (`C:\projects\voynich`):

```
python -I src/rowlab_real.py
```

The script refuses to start in any of these cases:

- `results/rowlab_go.txt` does not exist;
- `results/rowlab_real.json` already exists;
- the planted proof (`results/rowlab_planted.json`) or the frozen plan (`results/rowlab_plan.json`) is missing;
- any file in the table below has changed since the plan was written;
- the open recipe pages, or their rows and label lengths, differ from the plan.

I checked the first refusal: with no go file, it printed "REFUSED" and stopped with exit code 1 before loading any
page.

The SHA-256 fingerprints (SHA-256 is the Secure Hash Algorithm with 256 bits; a fingerprint changes if even one
character of the file changes). The run checks all four before it loads anything:

| File | SHA-256 |
|---|---|
| `src/rowlab_real.py` (the run script) | `6a1313ea0e8782b6b8bde5d82f62ebf708f23c28900871d70bd7dd1a0892dfd4` |
| `src/rowlab_core.py` (rows, statistics, chance tests, Holm, reading rules) | `46a7e7eb031df84362f65a9fc0bc368a3389934c4a01d45b34492e5d3d6dee55` |
| `src/loader.py` (the page loader, open pages only) | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `results/rowlab_planted.json` (the proof the run reads for the power bar) | `eb4320006838259c8ab46a3215c51417d94ed04e1ed57f35c77d40c59afadad2` |

The loader is the same file the recipe and zodiac plans fingerprinted.

## The pages and the rows

The ten open recipe pages are the same as in [RECIPE-PLAN.md](RECIPE-PLAN.md): f88r, f88v, f89r1, f89r2, f89v2, f89v1,
f100r, f100v, f101r and f101v. All are Currier A (one of the book's two writing styles). f101r has no labels.

What counts as a label here: one word on a line the typed text marks as a plant-part label (kind `Lf`). Jar words
(kind `Lc`) are left out of every statistic: they are a different kind of label, and the recipe test already compared
them with plant labels. A label line with two or three words gives two or three labels.

What counts as a row: a run of label lines with no paragraph line between them, in the order the transcriber typed
them. This is the first step of the recipe plan's pairing rule. Paragraphs play no other part.

Inside a row, labels keep typing order. Two labels are neighbours when one comes straight after the other.

The rows this gives (number of plant-part labels in each row):

| Page | Rows | Used by |
|---|---|---|
| f88r | 5, 5, 3 | all three questions |
| f88v | 5, 3, 3 | all three |
| f89r1 | 4, 5, 3 | all three |
| f89r2 | 4, 4, 5, 4 | all three |
| f89v2 | 5, 4, 4 | all three |
| f89v1 | 3, 4 | all three |
| f100r | 13, 6 | all three |
| f100v | 14 | neighbour question only; also a donor of labels in the page shuffle |
| f101v | 18 | neighbour question only; also a donor in the page shuffle |

Totals: 124 plant-part labels on 9 pages. The row and page questions use the 7 pages with two or more rows (20 rows,
92 labels). The pairs each question uses: 210 pairs in the same row; 395 pairs on the same page in different rows;
102 neighbour pairs and 352 other pairs in the same row (22 rows with 3 or more labels).

## The three measures

Signs are counted the project's usual way: `ch`, `sh`, `cth`, `ckh`, `cph` and `cfh` count as one sign each
(`loader.glyphs`). For two labels a and b:

| Measure (plain name) | Code name | What it counts |
|---|---|---|
| Same beginning | `first` | 1 if a and b start with the same two signs, else 0 |
| Same ending | `last` | 1 if a and b end with the same two signs, else 0 |
| Spelling closeness | `spell` | 1 minus the edit distance over signs, divided by the longer word's length. Edit distance is the fewest signs changed, added or lost to turn one word into the other. 1 means the same word, 0 nothing alike |

Why two signs and not one. The task asked for "the first sign group". One sign alone is shared too often to show
anything: among label words from the rest of the book (outside the recipe pages), two random labels share their first
sign 31% of the time and their last sign 22%. Two signs are shared 7% and 6% of the time. The recipe plan's jar test
also used two signs. A one-sign word compares its one sign.

## The nine tests, frozen

Every test is one-sided: it asks only whether labels are more alike than chance.

| Test | Question | The number measured | The chance test (null) |
|---|---|---|---|
| R_first, R_last, R_spell | Row: does a row matter beyond its page? | For each row, the average measure over its label pairs; then the average over the 20 rows (each row counts once) | Labels dealt at random among the rows of the same page. Each row keeps its number of labels |
| P_first, P_last, P_spell | Page: does the page matter? | For each page, the average measure over pairs on that page that are in different rows; then the average over the 7 pages | Labels dealt at random among all 124 plant-label places on the 9 pages, only among labels of the same length class. Each place keeps its row, page and label length class |
| N_first, N_last, N_spell | Neighbour: are next-door labels more alike? | For each row with 3 or more labels, the average over neighbour pairs minus the average over the row's other pairs; then the average over the 22 rows | The order of labels shuffled inside each row |

A length class is a label's length in signs, with 1 and 2 together and 8 or more together.

Which null answers which question:

- The row null keeps every page's own labels on that page. A page's spelling habits are therefore the same in the real
  pages and in every shuffle, so they cannot make the row tests pass. Only something tied to the row can.
- The page null moves labels between pages. It only looks at pairs in different rows, so a row effect cannot feed it.
  It keeps label lengths, so pages with longer labels cannot pass just because of length.
- The neighbour null keeps each row's labels in the row and only changes their order. It asks whether labels next to
  each other are more alike than labels further apart in the same row.

For every test the chance value p (how often a shuffle does at least as well as the real pages) is (1 + shuffles at or
above the real value) ÷ (1 + 10,000 shuffles). The shuffles start from the fixed seed 20261231, so anyone running the
code gets the same shuffles.

## The fixed pass marks

- The Holm method across all 9 tests, with an overall false-alarm limit of 0.05. It sorts the p values from smallest
  up: the smallest must be at most 0.05 ÷ 9 = 0.0056, the next at most 0.05 ÷ 8 = 0.0063, and so on, stopping at the
  first that fails.
- The power bar: a question counts only if its planted power at the strong effect is at least 0.6. If it were under,
  the question could only give "cannot tell". All three questions reached 1.0 (100%), so none is "cannot tell" by
  rule. The power used is the row question on the "row beginning" and "row ending" plants (the lower of the two), the
  page question on the "page habit" plant, and the neighbour question on the "copying" plant.
- Test count: 9 on the real book. That is the whole count. Nothing else is run on the real pages.

## The three possible reports

Each question gets one word, with its numbers. The real run saves counts, averages and p values only, never a word.

- Row question: "lead" if any of R_first, R_last, R_spell passes Holm; "nothing" if none does.
- Page question: "lead" if any of P_first, P_last, P_spell passes Holm; "nothing" if none does.
- Neighbour question: "lead" if any of N_first, N_last, N_spell passes Holm; "nothing" if none does.
- Any question under the power bar: "cannot tell", whatever it shows. (None is.)

## What a "lead" would and would not mean

A row "lead" would mean: plant-part labels typed in the same row share a beginning, an ending or their spelling more
than labels in other rows of the same page. It would not mean that any label has been read, that the labels name
plant parts, or that a row belongs to one jar.

Plainer explanations the test cannot rule out:

- Copying. A scribe who writes each label partly by copying the one just written would pass the row question with no
  naming at all. The proof shows this: the copying plant passed the row question 100% of the time at the strong
  effect. The neighbour question helps tell the two apart: with copying it also fired (100%), while a part shared
  across the whole row left it quiet (about 1% to 2%). But a scribe copying from the first label of a row would look
  like a shared part. So a row lead needs a copying control next, planned in advance, before it could count as a
  finding.
- Writing at one sitting. Labels in a row were probably written together, with the same pen and the same habits of
  the moment. That is a row effect with no meaning in it.
- The rows themselves are a guess from typing order (see "Honest limits").

A page "lead" alone says only that labels on one page share spelling habits. That is expected in this book (nearby
words are known to resemble each other, see [NEIGHREP.md](NEIGHREP.md)) and says nothing about rows or names.

A neighbour "lead" alone says labels typed next to each other are more alike than labels further apart in the same row.
Copying would do that; so would a part shared by small groups of labels.

## What a "nothing" would and would not mean

A row "nothing" would rule out only what the proof could see: a beginning or ending of two signs, shared inside each row
and different between rows, carried by about half of a row's labels or more (found 86% to 93% of the time at that
strength, and every time at 8 in 10).

It would not rule out:

- a shared part carried by fewer labels: at 3 in 10 the test found it only about 1 time in 4 (25% to 27%);
- a shared part of one sign, a part in the middle of a word, or a part spelled differently from label to label;
- a part that is the same on every row, such as one word for "root" used on all pages. That is not a row effect, and
  this test, by design, cannot see it: the row null keeps it, and the page null moves it along with the labels;
- rows grouped differently from typing order (with boundaries off by one label, power at half strength fell to 33%);
- labels that are not words at all, or that carry meaning in some way other than spelling.

A page "nothing" rules out a page habit carried by about half of a page's labels or more (96%), not weaker ones
(38% at 3 in 10). A neighbour "nothing" rules out copying of the label just before in about 3 in 10 labels or more
(96%), not rarer copying (46% at 15 in 100).

## Traps designed against

| Trap | What could go wrong | What the design does |
|---|---|---|
| Page habits | Labels on one page share that page's spelling, which looks like a row effect | The row null deals labels only within their own page. Proof: a planted page-only habit fired the row question 1.0% to 2.2% of the time, the same as with nothing planted (1.3%) |
| Length | Longer labels share less by construction; a row of long labels looks different from a row of short ones | Fake labels keep the real length of every label, so any length pattern in the real rows is in the proof. The page null deals labels only among the same length class. With nothing planted, each test's raw pass rate stayed at 4% to 6% (a fair test gives 5%) |
| Jar labels | Jar words are a different kind of label | Left out of every statistic |
| Rows are a guess | Typing order may not match the drawn rows | Tested on fake pages: true rows shifted by one label at each edge (see the "row guess off by one" lines below) |
| Copying | Copying a neighbour's spelling passes with no naming | Planted on fake pages; the neighbour question is there to show it; a row pass is only a "lead" |
| Big rows weigh too much | f100r's 13-label row has 78 pairs, a jar row of 4 has 6 | Every row (and every page) counts once in the averages, whatever its size |

## The planted proof

Fake recipe pages copy the real open pages' layout exactly: the same lines in the same order, the same kinds, the same
number of label words on each line, and the same length in signs for every label. Only `results/recipe_structure.json`
was used for the real pages. No real recipe label was read, and no statistic was worked out on them.

The fake labels are real Voynich label words from the rest of the book (open pages only, outside the recipe section:
659 label words from the zodiac, astronomical, cosmological (round-diagram), bathing, text-only and herbal pages), drawn at random by length class. So the
fakes have label spelling habits, not running-text habits.

Planted labels also get copying errors at the rate the project's two typed copies of the book disagree (as in the
zodiac and recipe plans): 1.3% of signs changed, 3.9% of words with a sign added or lost. Labels of 1 or 2 signs never
get a planted part.

What was planted:

| Fake set (plain name) | Code name | What is planted | Strong / medium / weak |
|---|---|---|---|
| Row beginning | `begin` | Each row gets its own two-sign beginning; each label in the row carries it with this chance | 0.8 / 0.5 / 0.3 |
| Row ending | `end` | The same with a two-sign ending | 0.8 / 0.5 / 0.3 |
| Row guess off by one | `shift` | As row beginning, but the true rows are the tested rows with each boundary moved one label (the first label of each row, after the first, belongs to the row before) | 0.8 / 0.5 / 0.3 |
| Page habit | `page` | Each page gets its own two-sign beginning or ending, carried by each label with this chance, whatever its row. No row effect | 0.8 / 0.5 / 0.3 |
| Page favourites | `reuse` | Each page draws 3 in 10 of its labels from its own 10 favourite label words. No row effect | one setting |
| Copying | `copy` | Each label after the first in its row is, with this chance, a copy of the label just before with one sign changed | 0.6 / 0.3 / 0.15 |
| Nothing | `null` | Nothing planted | 2,000 cases |

Each fake case used 1,000 shuffles a test (the real run uses 10,000) and the full Holm rule over all 9 tests. 500 cases
a cell, 2,000 for nothing planted: 10,000 fake cases in all.

### Power: how often each question was called a "lead"

| Fake set | Row question | Page question | Neighbour question |
|---|---|---|---|
| Row beginning, strong | 100% | 12.2% | 1.8% |
| Row beginning, medium | 86.4% | 5.0% | 1.4% |
| Row beginning, weak | 26.6% | 2.0% | 1.2% |
| Row ending, strong | 100% | 7.2% | 0.8% |
| Row ending, medium | 92.8% | 4.6% | 1.6% |
| Row ending, weak | 25.6% | 2.2% | 0.6% |
| Row guess off by one, strong | 96.0% | 53.0% | 12.8% |
| Row guess off by one, medium | 32.6% | 16.0% | 3.0% |
| Row guess off by one, weak | 5.8% | 4.4% | 1.6% |
| Page habit, strong | 1.4% | 100% | 1.2% |
| Page habit, medium | 2.2% | 96.0% | 1.2% |
| Page habit, weak | 1.0% | 37.6% | 1.2% |
| Page favourites | 1.6% | 3.4% | 1.6% |
| Copying, strong | 100% | 15.6% | 100% |
| Copying, medium | 90.6% | 8.0% | 95.6% |
| Copying, weak | 42.0% | 3.6% | 46.0% |
| Nothing planted (2,000 cases) | 1.3% | 1.3% | 1.3% |

Read each question's own plants for its power: rows (beginning, ending) for the row question, page habit for the page
question, copying for the neighbour question. The other columns show how often a question fires on someone else's
plant. The page question fires a little on row plants (5% to 12% at strong) because two rows on one page sometimes
get the same common beginning by chance; with the row guess off by one, the moved labels carry their true row's part
into the next row, which the page question sees (53%).

Which of the three measures did the work: on row beginnings the "same beginning" test carried it (it passed Holm in
86% of medium cases), on row endings the "same ending" test (92%). Spelling closeness passed in 36% to 52% of medium
cases. The other edge's test stayed near zero, as it should.

### False alarms

| Fake set | Cases | Any question called a "lead" | Each test's share of p values at or below 0.05 |
|---|---|---|---|
| Nothing planted | 2,000 | 76 (3.8%) | 3.8% to 6.1% |
| Page favourites (page habit, no row effect) | 500 | 32 (6.4%), of which the page question 3.4% | row and neighbour tests 3.4% to 6.8%; page tests 7.8% to 11.4% |

A fair test puts about 5% of p values at or below 0.05. With nothing planted all nine stay close to that (the highest,
R_first, is 6.1%). On the page favourites set the page tests rise a little, which is right: a page habit was planted.
The row question stayed at 1.6%.

### Choices made on fake pages before freezing

- Before the full proof, I ran a short look: 100 fake cases in each of 7 cells (nothing, row beginning strong and
  medium, row ending medium, page habit strong, page favourites, copying medium), with other seeds. Nothing in the
  design was changed after it. Those files are kept outside the project, in the session's scratch folder, and are not
  part of the proof.
- Two signs, not one, for "same beginning" and "same ending", for the reason given above. This was decided from label
  words outside the recipe pages, before any fake case was run.
- Every row and page counts once in the averages, so f100r's big rows do not drown the jar rows. Decided before any
  fake case was run.

## Overlap with earlier tests

I searched `TRIED.csv` (325 lines) for "label", and read LABELREF.md, CYCLES.md, RECIPE-PLAN.md and RECIPE-RESULT.md.
No earlier test asked whether labels in the same row resemble each other. The nearest:

- RECIPE-RESULT.md, claim C (jar words alike across pages): same labels and the same "same first two or last two
  signs" measure, but only pairs on different pages, and jar labels against plant labels. Result: nothing. This plan
  leaves jar labels out and looks at pairs on the same page. Partial overlap in the labels and the measure, declared;
  the 9 tests here are counted in full.
- RECIPE-RESULT.md, claims A, B and D: labels against paragraph text and the rest of the book, not label against label.
  Claim B found labels are rare words (a "lead"). That is why the fake labels here are label words, not running-text
  words.
- CYCLES.md, controls (part E): scanned the recipe pages and jar labels for rhythm, comparing labels 2 to 40 places
  apart in typing order, with seven features. That includes some pairs inside one row at gaps of 2 to 4. It found
  about as many raw hits as chance. It did not test gap 1 (neighbours) and did not use rows. Partial overlap, declared.
- CYCLES.md, part F: asked whether neighbouring zodiac labels share their first 2 or 3 signs (a running count). It
  found nothing. Same kind of measure as N_first here, on other labels.
- LABELREF.md: labels against their own page's and section's text. Not label against label.
- NEIGHREP.md and FAVOURITES.md: words next to each other in the running text repeat or nearly repeat more than a
  shuffle gives. Not about labels, but it is why copying is a real trap here.
- HELDBACK-PLAN.md has label claims for the held-back leaves. This plan never touches held-back leaves, nothing named
  `heldback_*` was run or opened, and no go file was made.

## Honest limits

- Rows come from typing order, not from the pictures. I'm not sure the typed rows match the drawn rows, and I did not
  look at the pictures. On f100r, f100v and f101v there are no jar words, so a "row" there is a whole block of labels.
- Small sample: 20 rows on 7 pages for the row question. Weak effects will be missed.
- The fake labels come from label words elsewhere in the book, placed at random. Real recipe labels may share more (or
  less) by habit than these fakes do. The null's own false-alarm rate is measured on the fakes, but the real pages'
  chance test is the shuffle itself, which does not depend on the fakes.
- The kinds `Lf` and `Lc` are the transcriber's reading of the pictures. A label given the wrong kind would be left in
  or out wrongly.
- The planted parts were always exactly two signs at the start or end. A real shared part could be longer, shorter or
  spelled with variation. Spelling closeness is there to catch some of that, but its power was lower.
- The strengths (8, 5 and 3 labels in 10), the length classes and the two-sign choice were mine. Other reasonable
  choices would give a slightly different test.
- The test count on the real book for this plan is 0 so far, and 9 when the run is done.

## Files

- Plan, frozen settings, layout and fingerprints: `results/rowlab_plan.json` (written by `src/rowlab_plan.py`, which
  also checks that the run script's page-reading code gives the same layout on stand-in pages built from the structure
  file).
- Code: `src/rowlab_core.py` (rows, measures, the nine tests, chance tests, Holm, reading rules), `src/rowlab_real.py`
  (the one real run, not run), `src/rowlab_plant.py` (fake pages and the proof), `src/rowlab_planted_summary.py`.
- Planted proof: `results/rowlab_planted.json` (summary) and 18 part files `results/rowlab_planted_<set>_<strength>_<start>.json`.
  Run log: `logs/rowlab_plant.log`.
- Structure used (made for the recipe plan, not changed): `results/recipe_structure.json`.

Fingerprints of the proof's own code, for the record (also in `results/rowlab_plan.json`): `src/rowlab_plant.py`
`e0f34c0d7c873e4bcb895928a2bf344cb68da76128db11089b49e6456179d1b3`, `src/rowlab_plan.py`
`1880cfb96f611988d4a91016383835c5137b55afee977c92bb1a3d3033ea5451`, `src/rowlab_planted_summary.py`
`8a34293e3396e55cdd02602c3a86b6136372b27cdcb4096ff7ce44d13dd8721b`.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Line kinds: the IVTFF transcription format, https://www.voynich.nu/software/ivtt/IVTFF_format.pdf (as named in
  `src/loader.py`).
- Layout of the recipe pages, rows and the copying error rate: the project's RECIPE-PLAN.md and ZODIAC-PLAN.md.
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- Edit distance: V. I. Levenshtein, "Binary codes capable of correcting deletions, insertions, and reversals", Soviet
  Physics Doklady, 1966 (a standard method; no outside code was used).
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .

AI wrote and ran this, and no person has checked it.
