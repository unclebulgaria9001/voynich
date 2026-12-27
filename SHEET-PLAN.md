Run on 27 December 2026 (UTC): result in [SHEET-RESULT.md](SHEET-RESULT.md)

# The sheet test: plan, proof on fake leaves, and fixed pass marks

Plan written 27 December 2026.

**This is a plan. Nothing has been run on the real same-sheet comparison.** No similarity between any two real leaves
has been worked out. The only facts about the real leaves used here are structure: which sheet and gathering each leaf
is on, its section, writing style (Currier A or B), scribe, and how many paragraph words it has. The file that allows
the run, `results/sheet_go.txt`, has not been created.

## The answer

The test can be done, and the proof on fake leaves says it is worth one run, with two warnings.

The first warning: most of the question is already partly answered. This project's own [SHEETS.md](SHEETS.md) found a
weak sign that the two leaves of one sheet agree on four spelling choices. Published work on the scribes found that
scribes worked sheet by sheet. The new test adds one thing: it asks whether the sheet still matters inside one
gathering, one section, one style and one scribe, using general measures of word mix chosen in advance.

The second warning: the idea came from readers who looked at these very leaves. A "lead" on them would back the
readers up, but it would not be a fresh, independent confirmation.

In short:

- The question: are the two leaves of one folded sheet more alike in their mix of words than two leaves of the same
  gathering on different sheets? Section, style and scribe are held fixed. No word is given a meaning, whatever the
  result.
- The sheet make-up comes from the project's table `data/structure/bifolios.tsv`, typed from the voynich.nu quire pages.
  It agrees with the gathering and sheet tags in the transliteration for every open page.
- 21 sheets have both leaves open, usable and alike in section, style and scribe. 19 of them can be used for the main
  comparison (C1), and 17 for the distance-matched one (C2).
- 3 counted tests, with one correction for running several tests (the Holm method) across all 3.
- On fake leaves with the real structure, a planted sheet effect was found 100% of the time at strong strength, 79%
  (C1) and 64% (C2) at medium, and 28% and 22% at weak.
- With nothing planted, 37 of 1,000 fake cases (3.7%) gave a false "lead". The limit was 5%.
- A nearness-only effect, a scribe-only effect and a gathering-only effect did not fool the test (0% to 3%).
- One trap is real: a smooth change from the outer sheets of a gathering to the inner ones fires the test every time.
  The test cannot tell "same sheet" from "same depth in the gathering".
- The relay readers' own measures (a fixed set of four, as a secondary test) have low power (27% at medium). By the
  rules fixed now, that test can only report "cannot tell".
- C3 (does the kind of drawing do the same job?) is fixed at "cannot tell" now. Inside one section, style and scribe,
  every page has the same coarse kind of drawing in the picture descriptions.
- Held-back leaves were never loaded. Every sheet with a held-back leaf is out.

My judgement: worth one run. It takes under a minute, and two of the three tests pass the power bar. A "nothing"
would weigh against the relay readers' repeated claim. A "lead" would most likely mean the two leaves were written at
one sitting, and nothing more.

## Sheet, leaf, page and gathering

A sheet (bifolio) is one piece of parchment folded in half, which makes two leaves, and each leaf has two pages (front
and back). Several sheets nested one inside another and sewn through the fold make a gathering (quire), so the two
leaves of one sheet sit far apart in reading order unless the sheet is the middle one.

```
A gathering of 4 sheets, seen from the top edge (leaves numbered in reading order)

   leaf 1 ----------------------------\   outer sheet: leaves 1 and 8
   leaf 2 --------------------------\  |  sheet 2:     leaves 2 and 7
   leaf 3 ------------------------\  | |  sheet 3:     leaves 3 and 6
   leaf 4 ----------------------\  | | |  middle sheet: leaves 4 and 5 (side by side)
                                 | | | |  <- fold, sewn here
   leaf 5 ----------------------/  | | |
   leaf 6 ------------------------/  | |
   leaf 7 --------------------------/  |
   leaf 8 ----------------------------/
```

"Conjugate leaves" are the two leaves of one sheet. "Distance" is how many places apart two leaves are in the gathering
(leaves 2 and 7 are 5 apart).

## What happens next

1. This plan is published before anything is run on the real comparison.
2. Only after the owner says yes is `results/sheet_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/sheet_real.json` and refuses to run a second time.
4. The result is read with the fixed rules in "The possible reports".
5. One row is added to `TRIED.csv` (the project's list of everything tried) with a count of 3 tests.

## The frozen command

From the project's top folder (`C:\projects\voynich`):

```
python -I src/sheet_real.py
```

The script refuses to start in any of these cases:

- `results/sheet_go.txt` does not exist;
- `results/sheet_real.json` already exists;
- the planted proof (`results/sheet_planted.json`) or the frozen plan (`results/sheet_plan.json`) is missing;
- any file in the table below has changed since the plan was written;
- the usable leaves, their word counts or the pairs differ from the plan, or the transliteration headers no longer
  agree with the sheet table.

I checked the first refusal: with no go file it printed "REFUSED: sheet_go.txt does not exist; the owner has not said
yes" and stopped with exit code 1, before loading any page.

The SHA-256 fingerprints (SHA-256 is the Secure Hash Algorithm with 256 bits; the fingerprint changes if even one
character of the file changes). The run checks all six before it loads anything:

| File | SHA-256 |
|---|---|
| `src/sheet_real.py` (the run script) | `984ad3d6e5dc8672b8e83bb1ac42f0256c29ec00c9cde41e7a6529b59b36f96c` |
| `src/sheet_core.py` (pairs, measures, tests, chance tests, Holm, reading rules) | `205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef` |
| `src/sheet_structure.py` (builds the leaf facts from the loader and the sheet table) | `7be977ec7a6f0ffe654b9e49180011b3c38b71b48614dea9afe717e8d211beed` |
| `src/loader.py` (the page loader, open pages only) | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `data/structure/bifolios.tsv` (the sheet table) | `8f336511dafbd9604e7838bb9f4a1c2a8f27505c412c1961bd18c4fc1adcbf30` |
| `results/sheet_planted.json` (the proof the run reads for the power bar) | `09aad3db6b733bed411f50f4df189fe4d4db699a9917042804869a79bcb51078` |

The loader is the same file the row-label and recipe plans fingerprinted.

## Where the sheet make-up comes from

The loader does carry it. Each page header in the Zandbergen-Landini transliteration has a quire letter (`$Q`, A to T
for gatherings 1 to 20) and a sheet number inside the quire (`$B`). `src/loader.py` puts these on every page as
`Page.quire` and `Page.bifolio`.

The project also has a full table, `data/structure/bifolios.tsv`, made for SHEETS.md from the quire pages of
voynich.nu. For all 116 leaf numbers it gives the gathering, the sheet, the position in the gathering, the other leaf
of the sheet, and whether the leaf is open, held back or missing. Each leaf's "opp" link on voynich.nu names the other
leaf of its sheet.

I used the table and checked it against the loader: for all 75 open leaves, the quire letter and sheet number agree
(no mismatches). Both come from the same researcher's work, so this checks the typing, not the facts.

Doubts, as the table's own notes say:

- Gatherings 1, 3, 4, 5 and 7 follow the standard nesting (four sheets, outermost first), as voynich.nu describes.
- Gathering 8 has lost its three middle sheets; gathering 20 has lost its middle sheet, so f108 and f111 now face each
  other although they are 3 places apart as first made.
- Fold-outs (leaves wider than one page) are left out: f67 to f70, f72, f85/f86, f89, f90, f95, f102.
- Single leaves and lost leaves (f12, f74, gatherings 16 and 18) leave their partner alone.
- The bound order is today's order. Some researchers think some sheets were bound in a different order from the order
  they were written in. That would not change which leaves share a sheet, but it would blur any distance.
- Gathering 13 (bathing pages) and gathering 19 are the ones most often said to be out of order.

## Which leaves and pairs are used

A leaf is usable when it is open, is not a fold-out, all its pages have one section (not "text only"), one style (A or
B) and one scribe, and it has paragraph text. A block is the usable leaves with the same gathering, section, style and
scribe. Only pairs inside one block are ever compared.

The scribe rule takes out f115: 129 of its 871 paragraph words carry a different scribe tag (on f115r). So the sheet
f104 + f115 is out.

### The sheets used

| Sheet | Leaves | Block (gathering / section / style / scribe) | Distance | Paragraph words | In C1 | In C2 |
|---|---|---|---|---|---|---|
| q01s2 | f2, f7 | 1 / herbal / A / 1 | 5 | 162, 144 | yes | yes |
| q01s4 | f4, f5 | 1 / herbal / A / 1 | 1 (middle) | 148, 102 | yes | yes |
| q02s1 | f9, f16 | 2 / herbal / A / 1 | 7 | 171, 160 | yes | yes |
| q02s2 | f10, f15 | 2 / herbal / A / 1 | 5 | 149, 166 | yes | yes |
| q02s3 | f11, f14 | 2 / herbal / A / 1 | 3 | 108, 151 | yes | yes |
| q03s1 | f17, f24 | 3 / herbal / A / 1 | 7 | 213, 195 | yes | yes |
| q03s4 | f20, f21 | 3 / herbal / A / 1 | 1 (middle) | 175, 162 | yes | yes |
| q04s3 | f27, f30 | 4 / herbal / A / 1 | 3 | 155, 162 | yes | yes |
| q04s4 | f28, f29 | 4 / herbal / A / 1 | 1 (middle) | 136, 159 | yes | yes |
| q05s1 | f33, f40 | 5 / herbal / B / 2 | 7 | 188, 208 | yes | yes |
| q05s2 | f34, f39 | 5 / herbal / B / 2 | 5 | 266, 303 | yes | no (no comparison pair) |
| q05s3 | f35, f38 | 5 / herbal / A / 1 | 3 | 185, 112 | yes | yes |
| q07s4 | f52, f53 | 7 / herbal / A / 1 | 1 (middle) | 147, 134 | yes | yes |
| q13s1 | f75, f84 | 13 / bathing / B / 2 | 9 | 742, 695 | yes | no (no comparison pair) |
| q13s3 | f77, f82 | 13 / bathing / B / 2 | 5 | 642, 584 | yes | yes |
| q13s4 | f78, f81 | 13 / bathing / B / 2 | 3 | 585, 463 | yes | yes |
| q17s1 | f93, f96 | 17 / herbal / A / 1 | 3 | 241, 140 | no (only 2 leaves in block) | no |
| q19s2 | f100, f101 | 19 / recipe / A / 1 | 1 (middle) | 170, 424 | no (only 2 leaves in block) | no |
| q20s4 | f106, f113 | 20 / stars / B / 3 | 7 | 876, 1,031 | yes | yes |
| q20s5 | f107, f112 | 20 / stars / B / 3 | 5 | 949, 821 | yes | yes |
| q20s6 | f108, f111 | 20 / stars / B / 3 | 3 | 1,075, 1,192 | yes | yes |

"Bathing" is the section the transliteration calls balneological; "recipe" is pharmaceutical.

Counts by style for C1: 11 sheets in style A (all herbal, scribe 1) and 8 in style B (2 herbal scribe 2, 3 bathing
scribe 2, 3 stars scribe 3). 4 of the 19 are middle sheets, whose two leaves are side by side.

### Sheets left out, and why

| Why | Sheets |
|---|---|
| One or both leaves held back (never loaded) | f3+f6, f1+f8, f18+f23, f19+f22, f25+f32, f26+f31, f36+f37, f41+f48, f42+f47, f43+f46, f44+f45, f49+f56, f50+f55, f51+f54, f76+f83, f79+f80, f99+f102, f103+f116, f105+f114, f69+f70, f71+f72 |
| One or both leaves lost | f12+f13, f59 to f64 (3 sheets), f73+f74, f91+f92, f97+f98, f109+f110 |
| Fold-out | f67+f68, f85+f86, f87+f90, f88+f89, f94+f95 (and f69+f70, f99+f102 above) |
| Leaves differ in section, style or scribe, or a leaf mixes them | f57+f66, f58+f65, f104+f115 (f1, f71, f73 and f76 also fail on their own) |

Is it enough? For C1 and C2, yes at a medium effect (see the proof). Split by style it would not be: 11 and 8 sheets
alone would each fall under the power bar, which is why the test pools them (each block keeps its own style).

## The measures of word mix, fixed in advance

A leaf's words are the words on its paragraph lines (both pages). Labels and words in circles are left out. Signs are
counted the project's usual way: `ch`, `sh`, `cth`, `ckh`, `cph` and `cfh` are one sign each.

Length matching. Leaves differ a lot in length (102 to 1,192 words), and longer samples look more alike by chance.
So every comparison uses the same number of words from each leaf: n = the shortest usable leaf of that section, style
and scribe, capped at 400 (herbal A: 102; herbal B: 183; bathing B and stars B: 400). Each leaf gets 20 random samples
of n words, drawn once from a fixed seed. Sample 1 of one leaf is compared with sample 1 of the other, and so on; the
pair's value is the average over the 20.

The four main measures (chosen before looking at any real pair, and none of them is a relay reader's measure):

| Plain name | Code name | What it compares |
|---|---|---|
| How words start | `start` | The share of words starting with each sign, compared as 1 minus the Jensen-Shannon divergence (a standard 0-to-1 measure of how different two sets of shares are; 1 means the same) |
| How words end | `end` | The same for the last sign of each word |
| Which signs are used | `signs` | The same for all signs in the words |
| Words in common | `vocab` | Distinct words found in both samples, divided by distinct words found in either |

Each measure is put on a common scale (standard scores over all pairs in the same blocks) and the four are averaged
into one value per pair. One combined value means one test per question, which keeps the test count low.

The secondary set (declared as chosen after looking, from relay leads 12, 13, 22 and 23): the leaf's share of words
that contain `e`, end in `m`, contain `ed`, or end in `al` or `ar`. A pair's value is minus the difference of the two
shares, put on the same scale and averaged over the four.

## The three counted tests, frozen

All three are one-sided: they ask only whether the two leaves of a sheet are more alike.

| Test | Question | The number measured | Pairs |
|---|---|---|---|
| C1 | Same sheet against other sheets of the same gathering | For each sheet: its pair value minus the average over all the block's pairs that are not on one sheet. Then the average over sheets | 19 |
| C2 | Same sheet against pairs the same distance apart | For each sheet at distance d: its value minus the average of the block's other pairs at distance d or d − 1. Then the average over sheets | 17 |
| S1 | As C1, on the secondary set (the readers' measures) | As C1 | 19 |

Why "d or d − 1" in C2: comparison pairs are never further apart than the sheet's own leaves, so plain nearness can
only help the comparison pairs, never the sheet. Exact distance alone left too few pairs.

The chance test (null) for all three: the leaves of each block are shuffled among the block's places. Positions stay
put, and each leaf's words move with it. So gathering, section, style, scribe and every distance are kept; only which
leaf sits where changes. 10,000 shuffles in the real run, from the fixed seed 20261228. The chance value p is
(1 + shuffles at or above the real value) ÷ (1 + 10,000).

C3 (kind of drawing) is not tested. In the picture descriptions (`pages_brief.txt`), every page of the usable herbal
leaves is a "plant page", every bathing page a "people-and-pools page", and every stars page "text only". Inside one
block there is no second kind to compare. The one finer sorting (pools against tubs on bathing pages) came from a
single AI checker on 15 pages, not blind and not agreed, so it is not used.

## The fixed pass marks

- Holm across all 3 tests, overall false-alarm limit 0.05. The smallest p must be at most 0.05 ÷ 3 = 0.0167, the next
  at most 0.025, the last at most 0.05, stopping at the first that fails.
- Power bar: a test counts only if its power at the medium planted sheet effect is at least 0.6. C1 (0.79) and C2
  (0.64) pass. S1 (0.27) does not, so S1 can only report "cannot tell".
- Test count: 3 on the real book. Nothing else is run on the real comparison. The run also saves each measure's
  average sheet-minus-other difference for description only, with no chance value.

## The possible reports

- C1: "lead" if C1 passes Holm; "nothing" if not.
- C2: "lead" if C2 passes Holm; "nothing" if not.
- S1: "cannot tell" (under the power bar), whatever it shows.
- C3: "cannot tell", fixed now.

## The planted proof

Fake leaves copy the real structure exactly: the same 61 usable leaves, blocks, sheets, positions and paragraph word
counts. No real leaf's own words are used. Every fake word is drawn from a word list for its style (all open paragraph
text of that style pooled together, so the list carries no sheet, leaf or page information).

How a fake leaf gets its own habits. Each word in the list has a base share. Each leaf gets a random "habit" that
raises or lowers words by their first sign, last sign, the signs they contain, and the word itself. So a habit changes
both spelling and vocabulary. Then the leaf's words are drawn. What is planted is a habit shared between leaves:

| Fake set | What is shared | Strength (share of the habit that is shared) |
|---|---|---|
| Sheet, strong / medium / weak | The two leaves of one sheet | 0.5 / 0.3 / 0.15 |
| Nearness only | A habit that drifts smoothly along the book (leaves d apart correlate by e to the power −d/2) | 0.6 |
| Scribe only | All leaves of one scribe | 0.6 |
| Gathering only | All leaves of one gathering | 0.6 |
| Outer-to-inner drift | A habit that drifts smoothly with a sheet's depth in its gathering, the same in every gathering | 0.6 |
| Nothing | Nothing shared | 0 |

For scale: the medium strength (0.3) is about the size SHEETS.md estimated for conjugate leaves (r 0.28), and the
strong one (0.5) is about the agreement between the two sides of one leaf.

How strong the habits are overall was set so that, on fake herbal A leaves, the share of words containing `e` varies
from leaf to leaf by about 5 points (spread 0.052). The relay readers reported page shares of 0 to 32 in 100 inside
the herbal gatherings, so this is a middling choice. A "quiet" run halved the habit strength (spread 0.038).

Each fake case used 1,000 shuffles a test (the real run uses 10,000) and the full Holm rule over all 3 tests. 300
cases a cell, 1,000 with nothing planted: 3,700 fake cases in all.

### Power and false alarms: how often each test was called a "lead"

| Fake set | C1 | C2 | S1 | Any test |
|---|---|---|---|---|
| Sheet, strong | 100% | 99.3% | 55.0% | 100% |
| Sheet, medium | 78.7% | 64.0% | 27.0% | 80.3% |
| Sheet, weak | 28.3% | 22.0% | 10.3% | 33.3% |
| Sheet, medium, quiet habits | 49.7% | 30.7% | 8.7% | 53.0% |
| Nearness only | 0% | 0.3% | 0.7% | 1.0% |
| Scribe only | 2.7% | 1.7% | 1.3% | 4.3% |
| Gathering only | 1.0% | 1.3% | 1.0% | 2.7% |
| Outer-to-inner drift | 100% | 98.3% | 52.7% | 100% |
| Nothing planted (1,000 cases) | 1.6% | 2.0% | 1.8% | 3.7% |
| Nothing planted, quiet habits | 2.0% | 2.3% | 1.7% | 5.0% |

Each test's share of raw p values at or below 0.05 with nothing planted: 5.2% (C1), 4.9% (C2), 4.9% (S1). A fair test
gives about 5%.

Reading it:

- The sheet test finds a strong effect every time and a medium one most of the time. A weak one (like a sheet that
  shares 15% of its habits) is usually missed.
- Nearness does not fool it: under nearness alone the tests were quieter than with nothing planted, because the sheet's
  leaves are usually further apart than the pairs they are compared with.
- Scribe and gathering do not fool it, by design: they are the same for every leaf in a block.
- An outer-to-inner drift fools it completely. Both leaves of a sheet sit at the same depth, so the test cannot tell
  the two apart. See "Limits".
- If real leaves differ less in habit than the fakes (the quiet run), power falls to 50% (C1) and 31% (C2). So a
  "nothing" is only as strong as this calibration.

### Choices made on fake leaves before freezing

- A short look (40 to 60 fake cases per cell, other seeds; files kept in the session scratch folder, not part of the
  proof) showed C2 at 45% power at medium with exact distance or, failing that, d − 1. I changed C2 to use pairs at d
  and d − 1 together, which raised it to about 75% in a second short look. This was decided on fake leaves only.
- The power bar is set at the medium strength, not the strong one, so that a "nothing" means something. This was
  decided before the full proof.

## What a "lead" would and would not mean

A C1 "lead" would mean: inside one gathering, section, style and scribe, the two leaves of one sheet share more of their
word mix than leaves on other sheets. A C2 "lead" would add that this is not just nearness.

The likeliest plain explanation is that a sheet was written in one sitting, flat, before it was folded and sewn: same
pen, same ink, same habits of the day. That says nothing about meaning. It fits a text whose surface habits drift with
time of writing, whatever the text is.

It would not show:

- that any word means anything, or that a sheet is a "chapter";
- that the sheet matters more than the depth in the gathering (outer-to-inner drift gives the same result);
- that the drawing does not matter (C3 cannot be tested);
- that the relay readers' particular measures (`e`, `-m`) follow the sheet (S1 cannot tell);
- an independent confirmation: the readers found the pattern on these same leaves.

## What a "nothing" would and would not mean

A "nothing" would rule out a sheet effect of medium size or more (found 64% to 79% of the time at medium, every time at
strong), with these measures and if real leaves vary in habit about as much as the fakes.

It would not rule out a weak effect (missed about 3 times in 4), an effect in a few specific spellings that the
general measures dilute, or an effect only in style A or only in style B. It would not undo SHEETS.md's spelling-choice
lead, which used other measures.

## Overlap with earlier and published work

Searched: SHEETS.md, HANDS.md, HANDS2.md, FAVOURITES.md, CLAIMS.md, TESTS-LEDGER.md, TRIED.csv (325 lines, for
"gathering", "sheet", "quire"), RESULTS.md, STATUS.md, SUMMARY.md, CYCLES.md, WHOLE-LOOK.md, the relay notes
(`results/relay/NOTES.md`) and the outside audit extract (`community/evidence-ledger-findings.md`).

Already established here:

- [SHEETS.md](SHEETS.md): conjugate leaves agree on four page spelling choices (`-ain`/`-aiin`, one or two `e`, `k`/`t`,
  `ch`/`sh`) more than other leaves of the same gathering. Currier B, 10 pairs: p 0.06 planned, 0.01 on ranks. Currier A,
  13 pairs: p 0.03, falling to 0.14 once depth in the gathering is allowed for. About 60 p values, no correction. Listed
  in CLAIMS.md as "OPEN (a lead)". Same question, same sheet table; different measures (four fixed spelling choices
  against general word mix) and no scribe held fixed. Overlapping leaves: almost all.
- SHEETS.md: both leaves of a sheet share their Currier style in 27 of 27 pairs. This is why style is held fixed here.
- HANDS2.md: inside Currier B each gathering has one scribe, so scribe and gathering cannot be separated. This test
  does not try to; it holds both fixed.
- FAVOURITES.md: pages on the same folded sheet share no more of their top five words than other pairs (14 pairs).
- TRIED.csv rows 285, 300 and 305: leaves of the same gathering a little more alike than of different gatherings in
  Currier A on the first half; did not hold on the second half.
- Relay notes, leads 4, 5, 12, 13 and 17, and WHOLE-LOOK.md observations 4 and 5: readers saw the word mix follow the
  sheet, not the drawing. Their measures were chosen after looking; here they are only the secondary set (S1).

Outside work:

- The outside audit (the Evidence Ledger by Reddit user lit1337) row R121: pages on the two leaves of one sheet did not
  couple beyond chance (p 0.124), while the two sides of one leaf did. Row R132: pool paint colours on the bathing pages
  cluster by sheet. Rows R48 and R134 held sheet fixed as a background factor. We have not re-run any of these.
- Scribes and sheets: Lisa Fagin Davis (2020, Manuscript Studies 5(1)) identified five scribes and, as I recall, found
  that scribe changes fall at sheet boundaries, which fits sheets being written separately before binding. I have not
  re-read the paper for this plan, so I'm not sure of the exact wording.
- Currier (1976) first described the two styles A and B. Whether he wrote down that each sheet is all one style I'm not
  sure; SHEETS.md found no source stating it.

Does a new test add anything? A little. Sheet against style and against scribe is already known (27 of 27; Davis). The
new piece is the sheet effect inside one style and one scribe, with general measures and a guard against nearness.
SHEETS.md came close with spelling choices and got p 0.06; the outside audit's whole-page test got p 0.124. A
planned, single-shot test with stated power settles whether that weak lean is real at medium size.

## Limits

- Same sheet and same depth cannot be split. A smooth outer-to-inner change in a gathering passes as a sheet effect.
  SHEETS.md saw such a depth link in Currier A.
- The idea came from these leaves. The relay readers and SHEETS.md looked at nearly all of them. A "lead" is weaker
  evidence than a test on unseen leaves would be. The sheets that include a held-back leaf (18 that are not
  fold-outs) would be the natural fresh set if the held-back leaves are ever opened under their own plan; this plan does
  not touch them.
- The power numbers depend on how much fake leaves differ in habit. That was set from readers' reported ranges, not
  measured on the real leaves (which this task forbade). Halving it halves the power.
- Small sample: 19 and 17 sheets, 4 of them middle sheets.
- The sheet table is one researcher's reading of the gatherings; bound order may differ from writing order.
- The fake habits are one model of how leaves differ. Real differences might sit mostly in a few spellings, which the
  general measures would dilute.
- Paragraph text only. Labels and circle text are left out.
- The test count on the real book for this plan is 0 so far, and 3 when the run is done.

## Files

- Structure (leaf facts, no statistic): `results/sheet_structure.json`, made by `src/sheet_structure.py`.
- Plan, design, sheets used, every sheet and why it is in or out, fingerprints: `results/sheet_plan.json`, made by
  `src/sheet_plan.py` (which also dry-runs the real script's word gathering on stand-in pages).
- Code: `src/sheet_core.py`, `src/sheet_real.py` (the one real run, not run), `src/sheet_plant.py` (fake leaves and the
  proof), `src/sheet_planted_summary.py`.
- Proof: `results/sheet_planted.json` (summary) and 13 part files `results/sheet_planted_<set>_<strength>_<start>.json`.
  Run log: `logs/sheet_plant.log`.

Fingerprints of the proof's own code, for the record (also in `results/sheet_plan.json`): `src/sheet_plant.py`
`1bf491cc438cfd9ab21543106f59aa038a45235092e2062217337b8ae6b85057`, `src/sheet_plan.py`
`89a9d6e918e9ece6a552da8e13bf60f341ab304cee8e46e49e1ff63c88493227`, `src/sheet_planted_summary.py`
`598319c0c2fe9b5f14929a4d7f288eeb1c2b588050b97150d6de0ef0b00db631`, `results/sheet_structure.json`
`c841e952bb258c72ae5ed3c631c0a341fe28a78a3763c8b756ae4f009070d34e`.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Gatherings and sheets: René Zandbergen's quire description on voynich.nu, https://www.voynich.nu/descr.html , the
  visual collation https://www.voynich.nu/layout.html and the per-quire pages (listed in `data/structure/README.md`).
- Scribes: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, as carried in the transliteration file.
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Outside audit: the Evidence Ledger by Reddit user lit1337,
  https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit (as extracted in
  `community/evidence-ledger-findings.md`; not re-run).
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- Jensen-Shannon divergence: J. Lin, "Divergence measures based on the Shannon entropy", IEEE Transactions on
  Information Theory, 1991 (a standard method; no outside code was used).

AI wrote and ran this, and no person has checked it.
