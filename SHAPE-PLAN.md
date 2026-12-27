# The sheet effect in word shapes: plan, proof on made-up books, and fixed pass marks

Plan written 27 December 2026. Round 18 shortlist 2 ([ROUND18.md](ROUND18.md)), listed in [BACKLOG.md](BACKLOG.md).

**This is a plan. Nothing has been worked out on the real pages.** No word shape, word length or ranked share of any
real leaf has been counted. The facts about the real leaves used here are structure (which leaf is on which sheet, and
how many words it has) and figures already published in [SHEET-RESULT.md](SHEET-RESULT.md). Real words were used only
as raw material for made-up books, pooled by writing style, as the sheet test did. The file that allows the run,
`results/shape_go.txt`, has not been created.

## The answer

The test passes its proof, but only narrowly, and on one reading of how big the published sheet effect is. I think it
is worth its one run, with the "no shape effect" outcome read with care.

The idea: the sheet test found that the two leaves of one folded sheet are more alike in spelling habits than leaves
on different sheets. If each sheet had its own key that trades signs one for one (a "swap"), that likeness would
vanish once we look only at things a swap cannot change. If it is a writing habit or a sitting, part of it should
stay.

In short:

- One counted test: the sheet test's main number (C1), worked out on six swap-proof measures in place of the sign
  measures. Three possible reports: "more than a swap", "no shape effect", "cannot tell".
- On made-up books with a swap key and no shared habit (small or full), the test said "more than a swap" 3 to 4 times
  in 100, and "no shape effect" 61 to 66 times in 100.
- On made-up habit books that reproduce the published sign result, it said "more than a swap" 74 to 75 times in 100
  and "no shape effect" 2 times in 100.
- A realistic habit reaches the shapes at about two thirds of its strength in signs. That is enough only because the
  published sign effect is far above chance (4 chance-spreads).
- **If the real effect is only as strong as the sheet test's own "medium" made-up books, the test falls short**: right
  30 to 47 times in 100, wrong 8 to 21 times in 100. This is the weakest point. See "The reference size".
- A sheet-wide preference between look-alike signs (`k` or `t`, `ch` or `sh`) is swap-like by nature. The test
  cannot tell it from a small swap key.
- A mix of a small swap and a small habit mostly gives "cannot tell".
- A full swap (a whole mixed alphabet for each sheet) is already ruled out by the published sizes, with no new run.
- 6,300 made-up books in the proof. Test count on the real book: 0 so far, 1 when run.

## What a swap does and does not change

```
  One word as written:        o   k   e   e   d   y
  This sheet's swap key:      k <-> t      e <-> a      (signs traded one for one, everywhere on the sheet)
  The same word after it:     o   t   a   a   d   y

                                    before        after       changed by a swap?
  1. which signs are used           o k e e d y   o t a a d y   YES  (the sheet test measured this)
  2. word shape                     1 2 3 3 4 5   1 2 3 3 4 5   no
  3. word length                    6             6             no
  4. kind of repeat                 one doubled   one doubled   no
  5. ranked shares on the leaf      commonest sign 14%, next 11%, next 9% ...
                                    the same list of shares; only the names on it change     no

  A habit is different:  writing -aiin for -ain, or ee for e, changes 2, 3 and 4.
                         Liking some signs more changes 5 (the shares themselves move).
```

"Word shape" is the pattern of repeated signs: each sign is replaced by the order in which it first appears.
"Ranked shares" are the shares of first signs, last signs and all signs, each sorted from largest to smallest, so
that which sign has which share is thrown away.

## What happens next

1. This plan is published before anything is run on the real pages.
2. Only after the owner says yes is `results/shape_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/shape_real.json` and refuses to run a second time.
4. The result is read with the fixed rule in "Pass marks and what each outcome means".
5. One row is added to `TRIED.csv` with a count of 1 test.

## The frozen command

```
python -I src/shape_real.py
```

It refuses to start if the go file is missing, if a result already exists, if the proof or the frozen plan is missing,
if any file below has changed, or if the leaves, word counts or pairs differ from the sheet test's own. I checked the
first refusal: it stopped with exit code 1 before loading any page. I did not check the other refusals, because that
needs the go file. A dry run of the same analysis on two made-up books gave "more than a swap" for a habit book (p
0.004) and "cannot tell" for a swap book (p 0.13).

SHA-256 fingerprints (they change if one character of a file changes), all checked by the run:

| File | SHA-256 |
|---|---|
| `src/shape_real.py` | `8c8adaab04c2af21b89dbf73a19282fe2929d1a0c37da5bdc95e5eaa4e055657` |
| `src/shape_core.py` | `f4d5cac940111efc2dce4c865e8251adf094f4fcd85414ca5af96bc285063d71` |
| `src/sheet_core.py` | `205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef` |
| `src/sheet_structure.py` | `7be977ec7a6f0ffe654b9e49180011b3c38b71b48614dea9afe717e8d211beed` |
| `src/sheet_real.py` | `984ad3d6e5dc8672b8e83bb1ac42f0256c29ec00c9cde41e7a6529b59b36f96c` |
| `src/loader.py` | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `data/structure/bifolios.tsv` | `8f336511dafbd9604e7838bb9f4a1c2a8f27505c412c1961bd18c4fc1adcbf30` |
| `results/shape_planted.json` | `b3d393f65a4e92dc0fbaac96d575a6d7ec2cb5a10a648b638e60977f7de9e7f7` |
| `results/sheet_real.json` | `3939e82268a41db8025dec084724639566756592af4d916a73f7ee1cfb364663` |

The four sheet-test files and the loader have the same fingerprints as in [SHEET-PLAN.md](SHEET-PLAN.md).

## The test

Everything is the sheet test's own, except the measures: the same 61 usable leaves, the same blocks (one gathering,
section, writing style and scribe), the same 19 sheets, the same equal-length samples (20 samples a leaf), and the
same chance test (leaves shuffled among the places of their block, 10,000 times, seed 20261230).

The six swap-proof measures. Each compares two leaves by 1 minus the Jensen-Shannon divergence (a standard 0-to-1
measure of how different two sets of shares are) between their shares of:

| Plain name | Code name | Shares of |
|---|---|---|
| Word length | `len` | words of 1, 2, ... 9 or more signs |
| Word shape | `shape` | each pattern of repeated signs (this carries the length too) |
| Kind of repeat | `rep` | no repeat, one, two or more; with or without a doubled neighbour (no length) |
| Ranked first signs | `rstart` | first signs, sorted from commonest to rarest |
| Ranked last signs | `rend` | last signs, sorted the same way |
| Ranked signs | `rsigns` | all signs, sorted the same way |

Each measure is put on a common scale and the six are averaged into one "shape value" for each pair of leaves. The
number measured is how much higher the shape value is for the two leaves of a sheet than for the other pairs of their
block, averaged over the 19 sheets. One test, one-sided.

Signs are counted the project's usual way (`ch`, `sh`, `cth`, `ckh`, `cph`, `cfh` one sign each).

Is length fair to include? Yes. A swap cannot change it, so a swap key can never cause a length effect. On made-up
books length alone was a weak measure (it found a reference-size habit about a third of the time), and it helps only
as part of the mix.

Left out: repeats of a whole word close together. That is swap-proof too, but made-up books have no word order to
prove it on.

## Pass marks and what each outcome means

Fixed now, from made-up books only. p is the share of shuffles that do as well as the real arrangement.

| The run shows | Report | What it would mean |
|---|---|---|
| p at most 0.03 | "more than a swap" | **A swap key for each sheet, on its own, looks unlikely.** The two leaves of a sheet share something no swap can make: word forms, or how unevenly signs are used. A habit or a sitting fits. It does not rule out a swap on top of a habit. |
| p at least 0.35 | "no shape effect" | **A general spelling habit of the published size looks unlikely.** What the sheet shares is which sign gets written, not the form of words. That fits a small swap key for each sheet, and it fits equally a sheet-wide preference between look-alike signs. The test cannot split those two. |
| p between 0.03 and 0.35 | "cannot tell" | Neither. Most likely a weaker habit, or a mix. |

The run also saves, for description only: how many chance-spreads the shape value stands above chance, and its ratio
to the published sign figure (3.97). In made-up books this ratio was 0.65 for a habit (9 in 10 books between 0.3 and
1.0), 0.5 for a habit with a small swap on top, and 0.0 for a swap (between -0.8 and 0.6). The ranges overlap, so
the ratio is a guide and not a second test.

## The proof

Made-up books copy the real structure: the same leaves, sheets, blocks and word counts. Words are drawn from a word
list for each writing style (all open paragraph text of that style pooled, so the list carries no sheet or leaf
information), and every leaf gets its own random spelling habit, as in the sheet test (`src/sheet_plant.py`). Then
the two leaves of each sheet are given something in common, by kind. Each book is tested with 1,000 shuffles.

The rule, set in the brief: the wrong report at most 5 times in 100 in every kind, the right report at least 60 times
in 100 at the reference size.

| Kind of made-up book | Books | Sign effect (chance-spreads) | Shape effect (chance-spreads) | "More than a swap" | "No shape effect" | "Cannot tell" | Rule |
|---|---|---|---|---|---|---|---|
| No sheet effect | 1,900 | 0.0 | 0.0 | 2.7% | 63.6% | 33.7% | met |
| No sheet effect, quieter leaves | 800 | 0.0 | 0.0 | 4.3% | 64.5% | 31.2% | met |
| Small swap: a quarter of the sheets trade two common signs | 500 | 3.0 | 0.0 | 3.0% | 62.6% | 34.4% | met |
| The same, quieter leaves | 200 | 3.4 | 0.1 | 3.0% | 61.0% | 36.0% | met |
| Small swap of look-alike signs on every sheet | 500 | 3.8 | -0.1 | 3.4% | 65.8% | 30.8% | met |
| Full swap: every sheet its own mixed alphabet | 400 | 7.7 | 0.0 | 3.7% | 65.7% | 30.5% | met |
| Habit in signs only, reference size | 400 | 3.8 | 2.5 | 75.0% | 2.2% | 22.8% | met |
| General habit (signs and words), reference size | 400 | 3.9 | 2.6 | 73.8% | 1.8% | 24.5% | met |
| Both: reference habit and a small swap | 200 | 5.2 | 2.6 | 79.5% | 1.0% | 19.5% | met |

The figures in the two effect columns are medians. The published sign effect on the real book is 3.97 chance-spreads.

Kinds outside the rule, shown so that the limits are plain:

| Kind of made-up book | Books | Sign effect | Shape effect | "More than a swap" | "No shape effect" | "Cannot tell" |
|---|---|---|---|---|---|---|
| General habit at the sheet test's own "medium" | 200 | 3.0 | 1.8 | 47.0% | 7.5% | 45.5% |
| Habit in signs only at that "medium" | 200 | 2.6 | 1.4 | 30.0% | 20.5% | 49.5% |
| Both, at about half size each | 200 | 3.4 | 1.4 | 33.0% | 13.5% | 53.5% |
| Habit in the four known spelling choices only | 200 | 4.2 | 2.0 | 52.5% | 7.0% | 40.5% |
| Preference between look-alike signs only | 200 | 3.1 | 0.4 | 4.5% | 47.0% | 48.5% |

Reading it:

- A swap never reaches the shapes. Small, look-alike or full, the shape effect sits at zero, as it must.
- A general habit reaches the shapes at about two thirds of its strength in signs.
- The four known page choices ([PAGETAIL.md](PAGETAIL.md)) split in two. `-ain` or `-aiin` and one `e` or two change
  shapes. `k` or `t` and `ch` or `sh` do not: they act like a partial swap, and the last row shows the test reads them
  as one.
- A habit made of those four choices alone does not match the published pattern anyway: it gives no likeness in how
  words end (+0.000), where the real book showed +0.016.

### The reference size

This is the choice the pass rests on, and it was made after seeing made-up results (before the proof books above).

The sheet test called its "medium" made-up books about the right size. They do match the published value (0.38
against 0.378). But they stand only 2.6 to 3.0 chance-spreads above chance, where the real book stood 3.97. Made-up
leaves at that setting are noisier than the real ones.

So the reference here is a made-up habit book that matches the published sign result on every published figure at
once:

| | Sign value | Chance-spreads | How words start | How words end | Which signs | Words in common |
|---|---|---|---|---|---|---|
| Published, real book | 0.378 | 3.97 | +0.021 | +0.016 | +0.013 | +0.001 |
| Reference, habit in signs only | 0.40 | 3.7 | +0.020 | +0.016 | +0.008 | +0.005 |
| Reference, general habit | 0.49 | 3.9 | +0.022 | +0.022 | +0.009 | +0.012 |
| Sheet test's "medium", general habit | 0.38 | 3.0 | +0.020 | +0.019 | +0.009 | +0.011 |
| Small swap of two common signs, a quarter of sheets | 0.42 | 3.3 | +0.027 | +0.046 | +0.005 | +0.027 |
| Full swap on every sheet | 2.32 | 7.7 | +0.38 | +0.62 | +0.23 | +0.10 |

(Medians of 60 made-up books a row, `results/shape_size.json`. The reference books have quieter leaves and a larger
shared part than "medium": shared share 0.5 and 0.45, habit strength 0.7 and 0.735, against 0.3 and 0.9.)

I think the reference is the fairer reading, because how far a result stands above chance is what decides whether a
second, weaker measure can see it. But I'm not sure of it, and a reader who prefers "medium" should treat a "no
shape effect" report as weak.

Two things the table shows without any new run:

- A full swap for each sheet would make the sheet effect about 20 to 40 times larger than published. It is ruled out
  already, as [SALT-RESULT.md](SALT-RESULT.md) also found for a turning disc.
- A swap of common signs makes the leaves of different sheets share fewer whole words (+0.027). The real book showed
  almost none of that (+0.001). This leans against a swap of common signs, but it is not a test: the made-up habit
  books overshoot on this figure too.

### Choices made after seeing made-up results

None was made after seeing a real number.

- The shape value. Twelve candidate mixes of nine swap-proof measures were tried on a first set of made-up books
  (about 1,200, other seeds). The mix of six was the strongest for general habits. On habits of about the reference
  size, at a mark of 0.05, length alone was right 35 to 37 times in 100, word shape alone 51 to 63, the ranked shares
  alone 62 to 75, and the mix of six 80 to 89.
- The reference size, as above.
- The "more than a swap" mark was tightened from 0.05 to 0.03. The chance test is exact (over all 4,300 made-up books
  with no shared habit, p was at most 0.05 in 5.4% and at most 0.03 in 3.2%), but single sets of 200 books showed 6%
  to 7% by luck at 0.05. The mark of 0.03 leaves room. All the proof books were then read with 0.03.
- More books were added to "no sheet effect, quieter leaves" after its first 200 showed 5.5%. With 800 it is 4.3%.

## What each outcome would and would not show

"More than a swap" would show that the sheet likeness is not only a matter of which sign stands for which. It would
weigh against the plain form of the idea that each sheet has its own swap key, and it would fit the sitting reading
in SHEET-RESULT.md. It would not show there is no swap at all: a habit with a small swap on top gives the same report.

"No shape effect" would show that a general habit as large as the reference does not reach the shapes. It would not
show a key. A preference between look-alike signs gives the same report about half the time, and so does a real habit
if it is only "medium" in size (8 to 21 times in 100).

Neither outcome says anything about what any word means.

## Caveats

- The pass depends on the reference size. At the sheet test's "medium" the test does not meet the rule.
- "Swap" here means signs traded one for one, in the project's sign units. A key that writes one sign as two, or
  merges two signs into one, changes shapes and is not covered.
- Look-alike sign preferences and small swap keys cannot be told apart by this test.
- A mix of a small swap and a small habit mostly reports "cannot tell", and 13 times in 100 "no shape effect".
- The made-up habits are one model of how leaves differ. A real habit could reach shapes more or less than two thirds.
- The sheet test's own limits carry over: same sheet and same depth in the gathering cannot be split; the result is
  mainly a Currier A result; 19 sheets; the readers who suggested the sheet idea had seen these leaves.
- A shape effect could also come from what a sheet is about (longer or shorter words on one topic). That still counts
  against a swap as the whole cause, which is all "more than a swap" claims.
- Paragraph text only. Held-back leaves were never loaded.

## Files

- Code: `src/shape_core.py` (measures, test, reading rule), `src/shape_real.py` (the one real run, not run),
  `src/shape_plant.py` (made-up books), `src/shape_size.py` (the reference-size table),
  `src/shape_planted_summary.py`, `src/shape_plan.py` (fingerprints and dry run).
- Proof: `results/shape_planted.json` (summary) and the part files `results/shape_planted_confirm_*.json`.
  First-look books: `results/shape_planted_choose_*.json`. Size table: `results/shape_size.json`.
  Frozen plan: `results/shape_plan.json`.
- Counts: about 1,200 first-look books, 1,320 for the size table (and 600 in an earlier pass of it, overwritten),
  6,300 in the proof.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Gatherings and sheets: René Zandbergen's quire description on voynich.nu, https://www.voynich.nu/descr.html .
- Scribes: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Jensen-Shannon divergence: J. Lin, "Divergence measures based on the Shannon entropy", IEEE Transactions on
  Information Theory, 1991 (a standard method; no outside code was used).
- The idea of comparing sheets on word shapes came from three AI models in round 18 (Haiku 5.5, Opus 5.5 and
  Sonnet 5.5; [ROUND18.md](ROUND18.md), idea F2).
- Nothing was downloaded for this plan.

AI wrote and ran this, and no person has checked it.
