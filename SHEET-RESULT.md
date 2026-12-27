# The sheet test: the result

Run once on 27 December 2026 at 06:27:35 UTC (Coordinated Universal Time; 01:27 on 27 December in US Eastern time),
by the plan in [SHEET-PLAN.md](SHEET-PLAN.md). The plan was published first, in commit 2321299 at 06:17:16 UTC, and
was confirmed live on both public copies at 06:17:34 UTC. The run started about ten minutes later.

## The answer

A lead, and only a lead. Inside one gathering, one section, one writing style and one scribe, the two leaves of one
folded sheet are more alike in their mix of words than two leaves on different sheets. This held in both counted
tests that were strong enough to count: against all other leaf pairs of the same gathering (p 0.0001, the smallest a
run of 10,000 shuffles can give) and against pairs the same distance apart (p 0.0012).

**A "lead" is not a finding.** It means "look closer". It says nothing about what any word means.

If it holds, the plainest reading is about how the book was made: the text was written sheet by sheet, each sheet at
one sitting or from one batch of whatever the scribe was working from, before the sheets were nested into gatherings.

In short:

- The question: are the two leaves of one sheet more alike in their mix of words than other leaves of the same
  gathering, with section, writing style (Currier A or B) and scribe held fixed? Verdict: lead (2 of 3 counted tests).
- The likeness is mostly in spelling habits: which signs start and end words, and which signs are used. Shared whole
  words add almost nothing.
- 17 of the 19 sheets lean the same way. Leaving out any one sheet, or any one gathering, the result stays clear.
- It is much stronger in Currier A (11 sheets) than in Currier B (8 sheets), where the two herbal B sheets lean the
  other way.
- The relay readers' own four measures (the third test) also leaned the same way, but the plan said in advance that
  this test was too weak to count, so its verdict is "cannot tell". The kind-of-drawing question was fixed at "cannot
  tell" before the run.
- The trap the plan named, "same depth in the gathering", is not ruled out. A check after the run, on the herbal A
  pages only, did not support it.
- The idea came from readers who had seen these same leaves, so this is not independent confirmation.
- 3 counted tests. The tests count rises by 3, to at least about 5,477.

## Sheet, leaf, page

A sheet is one piece of parchment folded in half. That makes two leaves, and each leaf has a front (recto) and a back
(verso). Sheets are nested one inside another and sewn through the fold to make a gathering, so the two leaves of one
sheet end up far apart in reading order, unless the sheet is the middle one.

```
One sheet lying flat, both faces, before it is folded

  face 1 (the outside, once folded)
  +-----------------------+-----------------------+
  |  second leaf, back    |  first leaf, front    |
  |  (verso)              |  (recto)              |
  +-----------------------+-----------------------+
                         fold
  face 2 (the inside, once folded)
  +-----------------------+-----------------------+
  |  first leaf, back     |  second leaf, front   |
  |  (verso)              |  (recto)              |
  +-----------------------+-----------------------+

The same sheet folded and nested in a gathering of four sheets

  leaf 1 -----------------\
  leaf 2 ---------------\  |
  leaf 3 -------------\  | |      this sheet = leaves 2 and 7
  leaf 4 -----------\  | | |
                     | | | |  <- fold, sewn here
  leaf 5 -----------/  | | |
  leaf 6 -------------/  | |
  leaf 7 ---------------/  |
  leaf 8 -----------------/
```

## The three counted tests

All open pages only, through the project's page loader. No held-back leaf was loaded. The 19 sheets used are the ones
listed in the plan (11 in Currier A, all herbal and scribe 1; 8 in Currier B: 2 herbal and 3 bathing by scribe 2, 3
stars pages by scribe 3).

Each pair of leaves gets one likeness score, made from four measures fixed in advance (how words start, how words end,
which signs are used, words in common), each on equal-length samples and put on a common scale. The number measured
is how much more alike the two leaves of a sheet are than the other pairs in their block, averaged over sheets. The
chance test shuffles which leaf sits in which place inside each block, 10,000 times, so gathering, section, style,
scribe and every distance stay the same.

| Test | Question | Sheets | Measured | Shuffled average | p | Holm pass mark | Verdict |
|---|---|---|---|---|---|---|---|
| C1 | Same sheet against other sheets of the same gathering | 19 | 0.378 | 0.001 | 0.0001 | 0.0167 | lead |
| C2 | Same sheet against pairs the same distance apart | 17 | 0.443 | 0.000 | 0.0012 | 0.025 | lead |
| S1 | As C1, on the relay readers' four measures | 19 | 0.219 | 0.000 | 0.0066 | 0.05 | cannot tell (too weak to count, fixed in advance) |
| C3 | Does the kind of drawing do the same job? | | not worked out | | | | cannot tell (fixed in advance) |

The scores are in standard units: 0 means "as alike as the average other pair in the block". The shuffled values
spread by about 0.095 (C1) and 0.14 (C2), so the real values sit about 4 and 3 spreads above chance.

S1 passed its Holm mark too. That does not change its verdict. On fake leaves it found a medium sheet effect only 27
times in 100, under the bar of 60 the plan set, so the plan fixed its report at "cannot tell" whatever it showed.

What the likeness is made of. The run also saved each measure's own sheet-minus-other difference, for description only
(no chance test):

| Measure | Sheet minus other pairs (raw units) |
|---|---|
| How words start | +0.021 |
| How words end | +0.016 |
| Which signs are used | +0.013 |
| Words in common | +0.001 |

So the two leaves of a sheet share their spelling habits more, but not, to any useful degree, more of the same words.

## Looking underneath (after the run, not part of the plan)

Everything in this section was worked out after the run, with separate code, on the same open leaves. None of it is
part of the plan, none of it changes the verdicts, and the p values here are not corrected for the several looks. All
of the looks made are reported, whatever they showed.

### a. Sheet by sheet

For each sheet: how much more alike its two leaves are than the average other pair in its block (same scale as C1),
and where its own pair ranks among all leaf pairs in the block.

| Sheet | Leaves | Gathering, section, style, scribe | Apart (leaves) | Likeness above block average | Rank in block |
|---|---|---|---|---|---|
| q01s2 | f2, f7 | 1, herbal, A, 1 | 5 | +0.43 | 6 of 10 |
| q01s4 | f4, f5 | 1, herbal, A, 1 | 1 | +1.03 | 1 of 10 |
| q02s1 | f9, f16 | 2, herbal, A, 1 | 7 | +0.42 | 3 of 21 |
| q02s2 | f10, f15 | 2, herbal, A, 1 | 5 | +0.17 | 10 of 21 |
| q02s3 | f11, f14 | 2, herbal, A, 1 | 3 | +0.07 | 12 of 21 |
| q03s1 | f17, f24 | 3, herbal, A, 1 | 7 | +0.99 | 2 of 15 |
| q03s4 | f20, f21 | 3, herbal, A, 1 | 1 | +1.31 | 1 of 15 |
| q04s3 | f27, f30 | 4, herbal, A, 1 | 3 | +0.15 | 5 of 10 |
| q04s4 | f28, f29 | 4, herbal, A, 1 | 1 | +0.69 | 1 of 10 |
| q05s1 | f33, f40 | 5, herbal, B, 2 | 7 | -0.11 | 4 of 6 |
| q05s2 | f34, f39 | 5, herbal, B, 2 | 5 | -0.21 | 5 of 6 |
| q05s3 | f35, f38 | 5, herbal, A, 1 | 3 | +0.33 | 1 of 3 |
| q07s4 | f52, f53 | 7, herbal, A, 1 | 1 | +0.38 | 2 of 6 |
| q13s1 | f75, f84 | 13, bathing, B, 2 | 9 | +0.25 | 6 of 21 |
| q13s3 | f77, f82 | 13, bathing, B, 2 | 5 | +0.16 | 8 of 21 |
| q13s4 | f78, f81 | 13, bathing, B, 2 | 3 | +0.48 | 1 of 21 |
| q20s4 | f106, f113 | 20, stars, B, 3 | 7 | +0.30 | 3 of 28 |
| q20s5 | f107, f112 | 20, stars, B, 3 | 5 | +0.05 | 13 of 28 |
| q20s6 | f108, f111 | 20, stars, B, 3 | 3 | +0.32 | 1 of 28 |

17 of 19 sheets lean towards "more alike". Six are the most alike pair in their whole block. The two that lean the
other way are the two herbal B sheets in gathering 5. The effect is spread across many sheets, not carried by one or
two: the middle sheets (leaves side by side) are among the strongest, but the outer sheets of gatherings 2 and 3, with
their leaves 7 apart, are strong too.

Leaving out each sheet in turn, the average stays between 0.33 and 0.41, and no more than 1 in 2,000 shuffles does as
well each time. Leaving out each gathering in turn, it stays between 0.29 (without gathering 3) and 0.45 (without
gathering 5), with at most 4 in 2,000 shuffles doing as well.

### b. Currier A and Currier B apart

| Style | Sheets | Likeness above block average | Shuffles as good or better | p |
|---|---|---|---|---|
| Currier A | 11 | 0.54 | 5 of 10,000 | 0.0006 |
| Currier B | 8 | 0.16 | 219 of 10,000 | 0.022 |

The plan expected each style alone to be too small for a fair test. Currier A is clear even so. Currier B is weaker,
and what there is comes from the bathing and stars gatherings; the two herbal B sheets lean the other way. So the
result is mainly a Currier A result.

### c. Same sheet, or same depth in the gathering?

The two leaves of a sheet always sit at mirrored places in the gathering (second from the front and second from the
back, and so on). If the writing simply changed from the outer sheets to the inner ones, the two leaves of a sheet
would look alike for that reason alone. The plan said its test could not tell these apart. Two simple checks are
possible with the open pages:

First, across gatherings. Only herbal Currier A by scribe 1 spans several gatherings of the same make-up (gatherings
1, 2, 3, 4, 5 and 7, all of four sheets, 30 usable leaves). If depth mattered in the same way in every gathering, two
leaves at the same depth in different gatherings should be more alike than two leaves at different depths.

| Pair of herbal A leaves | Pairs | Average likeness |
|---|---|---|
| Same sheet | 11 | +0.80 |
| Same gathering, other sheet | 54 | +0.18 |
| Other gathering, same depth | 95 | -0.09 |
| Other gathering, other depth | 275 | -0.04 |

Same depth in different gatherings is not more alike than different depth (p 0.67 by shuffling leaves inside each
gathering). The same sheet is far more alike than the same depth elsewhere (p 0.002).

Second, inside the test's own blocks: how alike are two leaves by how many sheets apart they sit (0 is the same
sheet)? A smooth outer-to-inner change would make neighbouring sheets nearly as alike as one sheet, falling off
step by step.

| Sheets apart | 0 (same sheet) | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Pairs | 19 | 46 | 29 | 18 | 6 | 2 |
| Likeness above block average | +0.32 | -0.04 | -0.10 | -0.06 | -0.08 | +0.23 (2 pairs only) |

The likeness jumps at the sheet itself and is flat for neighbouring sheets. That fits a sheet effect, not a smooth
drift with depth.

What this does not rule out: a depth pattern that differs from gathering to gathering, which inside one gathering is
the same thing as the sheet; and Currier B, where each block sits in one gathering, so the first check cannot be made.

### d. Which pages of one sheet are most alike?

If a sheet was written flat at one sitting, the pages written together were the two on the same face of the flat sheet.
From the picture above: face 1 holds the first leaf's front and the second leaf's back; face 2 holds the first leaf's
back and the second leaf's front. Each sheet's four pages make three kinds of pair:

- same face: first leaf front with second leaf back, and first leaf back with second leaf front;
- other face, other leaf: first front with second front, and first back with second back;
- two sides of one leaf: front with back of the same leaf.

The same likeness score was worked out page by page, on equal samples (44 words a page in herbal A, 74 in herbal B,
200 in bathing and stars), and compared within each of the 19 sheets by shuffling its four pages.

| Kind of page pair | Average likeness |
|---|---|
| Same face of the flat sheet | +0.07 |
| Other face, other leaf | -0.09 |
| Two sides of one leaf | +0.02 |

Same-face pairs were a little more alike than other-face pairs in 11 of 19 sheets (p 0.08). The two sides of one leaf
were not more alike than pages on the other leaf (p 0.38). Plainly: there are too few words on a page here to say
anything either way. A page of herbal A gives only 44-word samples. This neither supports nor rules out "one face, one
sitting", and it does not back the earlier finding that the two sides of one leaf agree; it is too weak to test it.

## How this fits earlier work

It fits:

- [SHEETS.md](SHEETS.md) found a weak lean: conjugate leaves agree on four spelling choices more than other leaves of
  the same gathering (Currier B p 0.06; Currier A p 0.03, falling to 0.14 once depth was allowed for). The new test,
  with measures chosen in advance and with section, style and scribe held fixed, makes that lean clear.
- SHEETS.md also found that both leaves of a sheet share Currier A or B every time (27 of 27). That is the same story
  at a coarser level: a sheet was made as one piece of work.

It conflicts with:

- [FAVOURITES.md](FAVOURITES.md): pages on the same folded sheet share no more of their top five words than other
  pages (14 pairs, first half of the open pages only).
- The outside audit's row R121 (the Evidence Ledger by Reddit user lit1337): pages on the two leaves of one sheet did
  not couple beyond chance (p 0.124).

Why the answers may differ:

- Different measures. FAVOURITES.md counted shared top words. Here, shared words were the one measure that showed
  almost no sheet difference (+0.001); the likeness is in spelling habits. So the two results may both be right.
- Holding things fixed. Here every comparison is inside one gathering, section, style and scribe. Section and style
  differences are large and can swamp a small sheet effect when pairs are compared across the book.
- Power. FAVOURITES.md had 14 sheet pairs on half the pages. The audit's test was a page-to-page measure built for
  another question. Neither said how often it would have found a medium sheet effect.
- I'm not sure how the audit's measure was built in detail; we have not re-run it.

## Published work on scribes and sheets

Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript", Manuscript
Studies 5(1), 2020, identified five scribes. The plan recalled, without re-reading the paper, that it found scribe
changes falling at sheet boundaries, which would fit sheets being written separately before binding. The paper was not
re-read for this result either, so I'm not sure of its exact wording on this. This result is about a finer level: two leaves of the same sheet by the
same scribe are more alike than two leaves of different sheets by that same scribe.

## Not independent

The idea came from the relay readers of round 15 ([ROUND15.md](ROUND15.md)), who looked at these same leaves and saw
the word mix follow the sheet. SHEETS.md had looked at nearly all of them too. A lead on the same leaves backs the
readers up, but it is weaker than a test on leaves nobody has looked at.

## Limits

- Same sheet against same depth: not split by the planned test. The after-the-run check (c) argues against a depth
  pattern shared across the herbal A gatherings, but cannot reach Currier B.
- Bound order may not be writing order. That does not change which leaves share a sheet, but it blurs the distances
  used in C2.
- The make-up of gatherings 8, 13, 19 and 20 is in doubt (lost middle sheets in 8 and 20; 13 and 19 often said to be
  out of order).
- 19 sheets (17 in C2), 4 of them middle sheets. Currier B alone is weak.
- The relay readers' own measures (S1) were too weak to count by the plan's rule, so nothing is claimed about those
  particular spellings (`e`, ending in `m` and the rest).
- Paragraph text only; labels and ring text left out.
- The power estimate rested on fake leaves whose habits were set from readers' reports, not measured.

## What this means for the rest of the project

If two leaves of one sheet are more alike than two leaves of different sheets, then pages are not separate,
independent pieces of evidence. Pages on one sheet carry part of the same signal. A test that shuffles pages freely
treats the four pages of one sheet as four independent units, so its chance spread is too narrow, and "lead" results
from such tests may look stronger than they are. "Nothing" results usually stand, but an effect that lives at the sheet
level can be diluted when pages are mixed.

So, from now on, tests that compare pages should treat the sheet, not the page, as the unit: shuffle whole sheets, or
hold the sheet fixed.

- [TWICE-RESULT.md](TWICE-RESULT.md) already did this right: it shuffled whole sheets.
- Earlier tests I can identify that shuffled or dealt pages freely within a section, scribe or set of pages: the
  scribe and section shares in [HANDS.md](HANDS.md) (scribes dealt at random among pages); the "scribe beyond
  section" and "section beyond scribe" shuffles in [HANDS2.md](HANDS2.md) (labels shuffled among pages of one section
  or one scribe; its section-beyond-scribe leads, such as `k` or `t` at p 0.001, should be read with this in mind);
  the page favourites in [FAVOURITES.md](FAVOURITES.md) (each page against a deal of its section's words); and the
  page question in [ROWLAB-RESULT.md](ROWLAB-RESULT.md) (labels dealt among the pages of a few sheets; nothing). I'm
  not sure this list is complete.

## Checks made before publishing

- Same code and data as the plan. The SHA-256 fingerprints (a fingerprint changes if even one character of a file
  changes) of all six files the plan fingerprints (`src/sheet_real.py`, `src/sheet_core.py`,
  `src/sheet_structure.py`, `src/loader.py`, `data/structure/bifolios.tsv`, `results/sheet_planted.json`) were worked
  out again after the run, in the private working copy, in the public copy and in the plan's commit. All six still
  equal the plan's (`984ad3d6...`, `20536488...`, `7be977ec...`, `a9f70aab...`, `8f336511...`, `09aad3db...`).
- Run after the plan was live. The plan's commit is dated 06:17:16 UTC. The dated checks in
  [results/sheet_plan_live.txt](results/sheet_plan_live.txt) saw it live on both public copies at 06:17:34 UTC, with the
  served run script matching the local fingerprint, and again at 06:27:35 UTC. The go file
  ([results/sheet_go.txt](results/sheet_go.txt)) holds 2026-12-27T06:27:35Z. The result file was written in the next
  second.
- Run once. The run script refuses to start if its result file already exists. It was not run again.
- Recounted with separate code. A second program, written from the plan's text and not from the test's code, loaded
  the open pages through the loader and rebuilt everything: the 61 usable leaves and their word counts, the sample
  sizes, the 19 sheets in C1 and 17 in C2 with the same comparison pairs (all exactly as in the run), each likeness,
  each statistic, and its own shuffles.

| Test | Run (10,000 shuffles) | Recount, value | Recount, 10,000 shuffles | Recount, 200,000 shuffles |
|---|---|---|---|---|
| C1 | 0.3779; 0 shuffles as good; p 0.0001 | 0.3801 (second set of draws: 0.3779) | 2 as good, p 0.0003 (other draws: 0, p 0.0001) | 17 as good, p 0.00009 (other draws: 10, p 0.00005) |
| C2 | 0.4434; 11 as good; p 0.0012 | 0.4459 (0.4485) | 9, p 0.0010 (5, p 0.0006) | 220, p 0.0011 (160, p 0.0008) |
| S1 | 0.2189; 65 as good; p 0.0066 | 0.2189 (exact) | 60, p 0.0061 (53, p 0.0054) | 1,194, p 0.0060 (1,155, p 0.0058) |

- C1's p of 0.0001 is the floor of a 10,000-shuffle run: none of the run's 10,000 shuffles did as well, and the
  smallest p such a run can give is 1 in 10,001. With 200,000 shuffles the recount puts the true value at about 1 in
  10,000 to 1 in 20,000.
- Small differences in C1 and C2 come from the random word samples (each leaf is cut to equal-length samples); S1 uses
  whole leaves and matches exactly. The plan's "common scale over all pairs in the same blocks" was read as one scale
  over all blocks together, which reproduces the run. Read instead as a separate scale in each block, the values are
  larger (C1 0.62, C2 0.68) and the verdicts the same.
- Verdicts worked out again by the plan's rules. Holm across 3: the smallest p (C1) is under 0.0167, the next (C2)
  under 0.025, the last (S1) under 0.05; all three pass. Power bar 0.6 at the medium planted effect: C1 0.79 and C2
  0.64 pass, S1 0.27 does not. So C1 lead, C2 lead, S1 cannot tell, C3 cannot tell (fixed). All match the result
  file.

No mismatch was found. The recount checks the same tests; it is not a new test and is not counted.

## Changes from the plan

None found. The code that ran has the plan's fingerprints, and the run used the plan's leaves, sheets, measures, three
counted tests, shuffles and reading rules. The "looking underneath" section is extra, after the run, and labelled so.

## What the test count becomes

3 counted tests on the book, as the plan said. The planted proof, the recount and the after-the-run looks are not
counted. The tests ledger floor rises to at least about 5,477 ([TESTS-LEDGER.md](TESTS-LEDGER.md)), and the run is
one new row (346) in [TRIED.csv](TRIED.csv).

## Next steps

These are in [BACKLOG.md](BACKLOG.md). Each needs its own plan, fake-page proof and pass mark, published before any run.

- Sheet or depth, planned: the cross-gathering check in (c), fixed in advance with a power proof, for Currier A.
- One face, one sitting: compare same-face pages with other-face pages within each sheet, with a measure that works on
  short pages, and a power proof first (round 15's facing-pages lead).
- Which habits carry the sheet: word starts, word ends or the mix of signs, tested separately.
- Re-read earlier page-shuffle results with sheets as the unit: re-run the page-shuffle tests listed above with whole
  sheets shuffled, and say which results change.
- Read the scribes paper again for exactly what it says about sheets (reading only, no test).

## Files

- Result: [results/sheet_real.json](results/sheet_real.json) (leaves, word counts, pairs, statistics, p values,
  verdicts). It holds only numbers, leaf names and settings, never a word.
- Console log: [results/sheet_real.out](results/sheet_real.out).
- Timing: [results/sheet_plan_live.txt](results/sheet_plan_live.txt) (the dated checks) and
  [results/sheet_go.txt](results/sheet_go.txt) (the start time in UTC).
- Recount and after-the-run looks: `src/sheet_recount.py`, [results/sheet_recount.json](results/sheet_recount.json)
  (10,000 shuffles), [results/sheet_recount_200k.json](results/sheet_recount_200k.json) (200,000 shuffles),
  `src/sheet_after.py`, [results/sheet_after.json](results/sheet_after.json).
- Code and proof (published with the plan): `src/sheet_real.py`, `src/sheet_core.py`, `src/sheet_structure.py`,
  `src/loader.py`, [results/sheet_planted.json](results/sheet_planted.json),
  [results/sheet_plan.json](results/sheet_plan.json), [results/sheet_structure.json](results/sheet_structure.json).
- Plan and proof on fake leaves: [SHEET-PLAN.md](SHEET-PLAN.md).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Gatherings and sheets: René Zandbergen's quire description on voynich.nu, https://www.voynich.nu/descr.html , and the
  visual collation https://www.voynich.nu/layout.html .
- Scribes: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Outside audit: the Evidence Ledger by Reddit user lit1337,
  https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit (as extracted in
  `community/evidence-ledger-findings.md`; not re-run).
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- Jensen-Shannon divergence: J. Lin, "Divergence measures based on the Shannon entropy", IEEE Transactions on
  Information Theory, 1991 (a standard method; no outside code was used).

AI wrote and ran this, and no person has checked it.
