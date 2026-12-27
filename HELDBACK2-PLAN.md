# HELDBACK2: a second, separate check of the new leads on the held-back leaves

**Status: APPROVED on 27 December 2026, before any held-back leaf was opened.** The project's owner chose option 1: the
second run in the same sitting as the first. The owner was then asked to agree to this sentence, and said yes: "The extra
log line is fine, and it does not void the first run." Nothing else in this plan has changed since it was first published.
Where the text below says "not approved" or "draft", it is the plan as it stood before that answer.

Draft plan, 27 December 2026. Not approved yet. Nothing in this plan has been run on any held-back leaf, and the file
that allows the run, `results/heldback2_go.txt`, has not been made.

No word is given a meaning and nothing is decoded. While this plan was built, the held-back leaves were not loaded,
opened, read or counted. Only their names, the sheet table and the first plan's published group list were used.

## The answer

**Yes, the new leads can be checked on fresh pages, but only straight after the first plan's run, on the same 21
leaves, in the same sitting, before anyone reads the first run's output.** Nothing in the first plan or its code
changes.

This needs your written yes, because your approval of the first plan covered one run only. The first plan's own text
also says "no second run" and counts a second opening as a problem (section "The cost and the conflict" below). Your
yes would have to say that this one extra opening is allowed.

## In short

- What it is: one more fixed run, `src/heldback2_real.py`, which tests 7 leads found on the open pages after the first
  plan was frozen. Each lead gets exactly one test and one pass mark, fixed now.
- Which leaves: the same 21 leaves the first plan opens. The 4 reserve leaves (f8, f48, f49, f51) stay sealed.
- When: in the same sitting as the first plan's run, which may start no earlier than 27 December 2026, 20:07:45
  Coordinated Universal Time (UTC). The script refuses to run if the first run's results file is more than 60 minutes
  old.
- Tests kept (7): the sheet test with a fresh leaf against its open partner (H1a); labels start with "o" (T2); labels
  hardly ever start with "q" (T3); label words are rare (T4); ring text starts like labels (T5); "pol" opens paragraphs
  in Currier B (T7); late plant pages lean towards recipe text, judged against fresh recipe text (T8).
- Tests dropped: the sheet test with both leaves fresh (H1b, too few sheets: power about 0.31); the line-end "m" lead
  (the first plan's claim 6 already tests it); stars against paragraphs (a picture count, not a text test).
- Proof on fake sets made from open leaves: 100 sets with the leads in place and 100 with them taken out. Power (share
  "confirmed", Holm over the 7): H1a 0.78, T8 0.93, the other five 1.00. False alarm: 0.00 to 0.01 for every test.
- Option 2 (the 4 reserve leaves only) cannot test anything. Option 3 (also open the reserve) would only help the
  sheet test, from about 0.77 to 0.87 at the plain 0.05 level, and would spend the reserve you decided to keep.
- My recommendation: option 1, keep the reserve sealed, and run in the same sitting. If a one-day delay costs nothing,
  start the sitting 24 hours after this plan is published, so it gets the same outside-comment wait the first plan had.
- The cost: after this, the 21 leaves are spent for every purpose. They already would be after the first run; this
  plan only fits more fixed questions in before that happens.

## What you need to decide, and by when

Before the first plan's run starts (no earlier than 20:07:45 UTC today), please say one of:

1. Yes to HELDBACK2 as written (option 1), in the same sitting, at 20:07:45 UTC or later today.
2. Yes, but start the sitting at least 24 hours after this plan is published (option 1 with a comment wait).
3. No. The first plan runs alone, and these leads stay leads.

A yes should also say, in words, that the 9th line HELDBACK2 adds to `logs/heldback_access.log` does not void the
first plan's run. Without that, someone could fairly read the first plan's section 8 ("more than one run line") as
voiding it.

If no answer comes before the first run starts, the first run should go ahead alone. This plan then lapses, because
its leaves are no longer fresh once anyone reads the first run's output.

## The options: which leaves and when

| Option | Leaves used | Sheets for the sheet test | Fresh label words (fake-set estimate) | Ring words | Currier B paragraphs | Fresh recipe leaves | What can be tested |
|---|---|---|---|---|---|---|---|
| 1. The same 21, straight after the first run | 21 | 7 | about 210 (175 to 267) | about 520 | about 93 | 2 (f99, f102) | All 7 kept tests |
| 2. The 4 reserve leaves only | 4 | 2 | about 0 to 2 | 0 | about 4 | 0 | Nothing |
| 3. The 21 plus the 4 reserve leaves | 25 | 9 | about 210 | about 520 | about 97 | 2 | The same 7; only the sheet test gains |

Why option 2 cannot work. Of the 4 reserve leaves, only f49 and f51 have a usable open partner (f56 and f54), each in a
block of 4 open leaves. The best chance value two such sheets can give is 1 in 16 (0.0625), already above 0.05 with no
correction at all. f8's partner f1 mixes sections, and f48's partner f41 is the only scribe-5 leaf in its block, so
neither counts. Plant leaves have almost no labels (about 0.1 a leaf on the open pages), no rings and only about 4
paragraphs, and there is no recipe leaf.

What option 3 would add. On the same 100 fake sets, the sheet test reached p at or under 0.05 in 77 of 100 sets with 7
sheets and 87 of 100 with 9; at or under 0.025, 58 against 72 (`results/heldback2_option3.json`). Nothing else gains.
It would spend the reserve that your decision 4 set aside.

Are the 21 leaves still fresh for these questions after the first run? Yes, as long as nobody has seen anything about
them in between. The first run prints only "done" and writes one file. Fresh means nobody opens that file before
HELDBACK2 has run.

Option 1 must come after the first run, not before. The first plan's script refuses unless the access log has exactly
its 7 setup lines. If HELDBACK2 ran first, it would add an 8th line and stop the first plan's run. That would change
the first plan, which this plan must not do.

## How leaks from the first run are stopped

Several of the first run's outputs touch these leads:

| First-plan output | Which HELDBACK2 test it touches |
|---|---|
| Claim 6: words ending in "m" at the line end | The "m" lead, which is why it is not in HELDBACK2 at all |
| Secondary 4 and 5: paragraph openers starting with a tall sign; p-type signs on first lines | T7 ("pol" starts with p) |
| Claim 8 and secondary 3: label words against their section and their page | T2, T3, T4 (label counts and sizes) |
| The page list: hand and size of every opened page | Which sheets enter H1a, and how big each test is |

The tests and pass marks are frozen in code with checksums, so reading that output could not change them. The real
risk is a choice made after reading, such as running HELDBACK2 only if the first output looks good. These rules stop
that:

1. HELDBACK2 runs in the same sitting. `src/heldback2_real.py` refuses unless the first run's results file exists and
   was written no more than 60 minutes earlier.
2. Nobody opens `results/heldback_results.json` until `results/heldback2_results.json` exists. HELDBACK2 never opens
   it either. It only takes its fingerprint (SHA-256, a code that changes if one character changes and says nothing
   about the contents) and writes it down, so anyone can later check the file was not changed.
3. The access log must have exactly 8 lines: the 7 setup lines, unchanged (checked by fingerprint), and the first
   plan's run line.
4. `data/holdout.json` must be unchanged, so "open pages" still means today's open pages. The first plan's step 9 (mark
   the 21 leaves "used") must wait until HELDBACK2 has run.
5. Whatever HELDBACK2 gives is published, including "not confirmed".

One script could also run both, one after the other, which would remove the human gap entirely. I did not build that,
because it would mean the first plan's run is started by a different command from the one it names. Two commands
typed back to back do the same job.

## Exactly what is opened, and when

- Opened: the 21 leaves the first plan opens, 47 pages: f6, f18, f19, f32, f36, f42, f44, f45, f47 (plants, Currier
  A); f31, f46, f50 (plants, Currier B); f99, f102 (recipe); f80, f83 (bathing); f69, f72 (sky); f105, f114, f116
  (stars; only f116r, since the loader drops f116v as later writing).
- Kept sealed: f8, f49, f51 (plants, Currier A) and f48 (plants, Currier B). The script drops them before any
  statistic, as the first plan's script does.
- How: once, through the loader's approved route, `load(which="heldback", reason=...)`, with the reason "HELDBACK2-PLAN
  one-time second run of src/heldback2_real.py, frozen code sha256 ...". This adds the 9th line to the access log.
- When: straight after the first plan's run, within 60 minutes, at or after 20:07:45 UTC on 27 December 2026 (or 24
  hours after publication if you choose that).

## The tests

Words with an unreadable sign are dropped everywhere. "Label" means a label line, "paragraph" a running-text line, and
"ring" a circle or radius line, all by the line types in the transliteration (the typed text). Signs are counted the
project's usual way (`ch`, `sh` and the like are one sign). Each test is one-sided and has one chance test.

| Test | Lead (where it came from) | The number measured | Chance yardstick | Predicted | Floor (least material) |
|---|---|---|---|---|---|
| H1a | The two leaves of one sheet share spelling habits (SHEET-RESULT.md) | For each fresh leaf whose sheet partner is open, in a block of 3 or more open leaves with the same gathering, section, style and scribe: its likeness to the partner minus its average likeness to the block's other open leaves. SHEET-PLAN's four measures and code (`src/sheet_core.py`). Then the average over sheets | The partner drawn at random among the block's open leaves, for every sheet, 10,000 times | Above 0 | 4 sheets |
| T2 | Labels start with "o" (round 15, lead 6) | How many label words (2 or more signs) start with "o" | Label and paragraph tags dealt again inside each group of the same leaf (or section, if the leaf has under 30 paragraph words) and the same length | More than chance | 100 label words |
| T3 | Labels hardly ever start with "q" (lead 34) | How many label words start with "q" | As T2 | Fewer than chance | 100 label words |
| T4 | Label words are rare (lead 9) | Average commonness of label words, commonness being log(1 + how often the word occurs in the open running text) | As T2 | Lower than chance | 100 label words |
| T5 | Ring text starts like labels (lead 24) | Share of ring words starting with "o", after taking out ring words that are also labels on the same page | Whole lines dealt again between "ring" and "paragraph" inside each leaf (or section) | Higher than chance | 100 ring words in 10 ring lines, with 10 paragraph lines |
| T7 | "pol" opens paragraphs in Currier B (lead 35) | How many paragraph-first words on Currier B pages start with "pol" | Inside each page, the first words of its lines dealt again among its lines | More than chance | 30 paragraphs |
| T8 | Late plant pages lean towards recipe text (TWICE-RESULT.md) | Late plant sheets' average lean towards the fresh recipe text (f99, f102), minus every early plant sheet's average lean. Lean as in TWICE (first two and last two signs; open early plant text as the other reference; no reference page within 5 leaves) | Every choice of 2 sheets as "late", each once (about 276 choices) | Above 0 | 200 fresh recipe words, both late sheets scored |

The 7 sheets H1a should find, from names and open tags (the run uses the tags it finds, by the same rule):

| Fresh leaf | Open partner | Open leaves in its block |
|---|---|---|
| f6 | f3 | 5 (gathering 1, plants, A, scribe 1) |
| f18 | f23 | 6 (gathering 3) |
| f19 | f22 | 6 (gathering 3) |
| f32 | f25 | 5 (gathering 4) |
| f36 | f37 | 3 (gathering 5) |
| f80 | f79 | 7 (gathering 13, bathing, B, scribe 2) |
| f116 | f103 | 8 (gathering 20, stars, B, scribe 3) |

This is the cleanest fresh form of the sheet lead: the fresh leaf has never been seen, and its open partner is judged
against open leaves that had the same chances.

A note on T7. Paragraph first lines are already known to be crowded with p-type signs, so a pass would mostly confirm
that known habit, with "ol" after it. A pass would not show that "pol" matters beyond the "p".

A note on T8. None of the 25 held-back leaves is a late plant leaf. What is fresh here is the recipe text the lean is
measured against, plus 9 fresh early plant leaves among the comparison sheets. The late sheets themselves are the open
ones already seen. "Written at about the same time" is still not ruled out: f99 and f102 sit in the same gathering as
the open recipe leaves.

## Pass marks and what each verdict means

Holm across the 7 kept tests, overall false-alarm limit 0.05, one-sided. Holm is a standard way of raising the bar
when several things are tested at once: sort the p-values from smallest up; the smallest must be at most 0.05 / 7
(about 0.0071), the next at most 0.05 / 6, and so on, stopping at the first that fails. Shuffle tests use 10,000
shuffles, so the smallest p is about 0.0001. The first plan's Holm family is separate. Across both plans together, the
chance of at least one false "confirmed" is at most about 0.10.

- Confirmed: the floor is met and the Holm-adjusted p is at most 0.05. The lead earns "confirmed on fresh held-back
  data" in TESTS-LEDGER.md.
- Not confirmed: the floor is met, the test did not pass, and the measured effect is at most half its open-page size
  (or in the wrong direction). It counts against the lead and is reported plainly. The open-page sizes are frozen in
  the script: H1a 0.753, T2 0.284, T3 0.105, T4 0.562, T5 0.067, T7 0.153, T8 0.296 (the median on the fake sets).
- Cannot tell: anything else, including a floor not met, or a fail while the effect is still above half its open size.
  The lead keeps its old grade, and the write-up says the fresh check was too small.

The dropped test H1b is still worked out and its number reported, marked "cannot tell (under the power bar, fixed in
advance)". It is outside Holm and earns no grade.

None of these verdicts says anything about meaning.

## The proof on fake sets

A fake set takes open leaves with the same make-up as the 21 leaves, group by group, and with the same sheet
relations: 5 plant leaves set aside from sheets whose partner stays open; 2 whole plant sheets of one gathering; 3
plant B leaves with no usable partner; 1 bathing leaf with an open partner and f76; 1 whole star sheet and 1 star leaf
with one page dropped; 2 recipe leaves; 2 sky leaves matched for page count. The fake set is taken out of the
background pages, as the real leaves are. Code: `src/heldback2_fake.py`. Results: `results/heldback2_proof.json`,
`results/heldback2_gate_final.json` and the 4 part files `results/heldback2_proof_part_*.json`.

"Leads in place" sets (seeds 1 to 100) keep every open-page effect at its open size. "Leads taken out" sets (seeds 101
to 200) remove each lead's structure: a random non-partner leaf is called the partner (and the true partner leaves the
background); crosswise pairs for H1b; label and ring words swapped for paragraph words of the same group and length;
line-first words dealt again on each Currier B page; two random early plant sheets called "late".

### Power and false alarm, Holm over the 7 kept tests

| Test | Power: confirmed | Power: raw p at most 0.05 | Power: p at most 0.05 / 7 | False alarm: confirmed | False alarm: raw p at most 0.05 | Size on fake sets (min, middle, max) |
|---|---|---|---|---|---|---|
| H1a sheet, fresh leaf | 0.78 | 0.80 | 0.31 | 0.00 | 0.02 | 7 sheets every time |
| T2 labels "o" | 1.00 | 1.00 | 1.00 | 0.00 | 0.03 | 175, 210, 267 label words |
| T3 labels "q" | 1.00 | 1.00 | 1.00 | 0.01 | 0.07 | as T2 |
| T4 labels rare | 1.00 | 1.00 | 1.00 | 0.00 | 0.01 | as T2 |
| T5 rings like labels | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 500, 520, 600 ring words |
| T7 "pol" in B | 1.00 | 1.00 | 1.00 | 0.01 | 0.03 | 71, 93, 108 paragraphs |
| T8 late plants and fresh recipe text | 0.93 | 1.00 | 0.11 | 0.01 | 0.06 | 434, 675, 1,056 recipe words |

How to read it. H1a and T8 pass mostly because the strong label tests pass first, which lowers their Holm bar. On
their own, at the strictest step (0.05 / 7), they would pass only 31 and 11 times in 100. So if the label leads fail
on fresh pages, H1a and T8 become much harder to confirm.

The "raw p at most 0.05" false-alarm column should be about 0.05 for a fair test. It runs from 0.00 to 0.07. With
100 sets, anything from about 0.01 to 0.10 fits chance, but I'm not sure T3 (0.07) and T8 (0.06) do not lean slightly.

### The gate, step by step

Rule, fixed before the proof: a test is kept if its power with Holm over the tests left is at least 0.6; otherwise the
weakest is dropped and Holm is worked out again.

| Step | H1a | H1b | T2 | T3 | T4 | T5 | T7 | T8 |
|---|---|---|---|---|---|---|---|---|
| Holm over all 8 (proof as drawn) | 0.69 | 0.60 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.87 |
| H1b with its block cut to the real 4 leaves (raw p at most 0.05) | | 0.31 | | | | | | |
| Holm over the 7 kept | 0.78 | dropped | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.93 |

Why H1b was dropped although it touched 0.60. In the real set, the plant block of gathering 6 is made of only the 4
fresh leaves f42, f44, f45 and f47, so there are only 3 ways to pair them. The fake blocks had 1 to 3 open leaves
beside the 4 set-aside ones, which made the test look stronger. With the fake block cut to exactly 4 leaves, H1b
reached even the plain 0.05 level only 31 times in 100. An earlier run of the same proof, before a fix described
below, gave H1b 0.58. The decision was made on fake sets and structure only.

### Fixes made while building, all on fake sets

- The fake-set builder first broke ties between a leaf's section groups in an order that changed from one run to the
  next, so the same seed could give a different fake set. I fixed the order and ran the whole proof again. All
  numbers above are from the rerun.
- The run script printed an error on the dropped test (no Holm value). Fixed before the final checksums.
- One rehearsal of the run script on fake set 103 with the leads taken out gave T7 a false "confirmed". This is one
  of the false alarms already counted in the table (the proof found the same set, p 0.0005). I checked that the
  shuffle really scattered the "pol" words. It did. With about 93 paragraphs, a 1-in-100 false alarm is what the
  table says to expect.

### Each statistic on all open pages, for scale

These are background figures, not tests (`results/heldback2_open_effects.json`): label words starting with "o" 0.556
against 0.274 by chance; starting with "q" 0.015 against 0.147; ring words starting with "o" 0.374 against 0.292;
Currier B paragraphs opening with "pol" 0.150 against 0.033; the late-plant lean 0.286 (TWICE reported 0.272); H1b on
all open sheets 0.61 (SHEET-RESULT reported 0.62 on the same reading). T4's open figure is inflated, because each open
paragraph word is counted in its own reference; the fake sets do not have that problem.

## The cost and the conflict with the first plan

- After this run the 21 leaves are spent for every question. Under the first plan they would be "used" anyway. This
  plan uses the short window before that to ask 7 more fixed questions.
- The first plan's section 7, step 8 says "no second run", and its section 8 counts "more than one run line" in the
  access log as voiding it. HELDBACK2 adds a 9th line after the first run. It does not touch the first run's code,
  data, marks or output, but it does go against the first plan's wording. That is why your yes must say that this
  extra line does not void the first run.
- The first plan's step 9 (marking the leaves "used" in `data/holdout.json`) must wait until HELDBACK2 has run.
  HELDBACK2 refuses if that file has changed.
- The overall false-alarm limit across both plans together rises to about 0.10, because each plan keeps its own 0.05.

## The procedure

### Before the run

1. This plan, the code and the proof are published, with a commit time, before the first plan's run starts.
2. You give your written yes (or a no). Only after a yes may anyone make `results/heldback2_go.txt`. No code makes it.

### The run, in one sitting

3. The first plan's run, exactly as that plan says: make `results/heldback_go.txt`, then

   `python -I src/heldback_run.py --set real --open-heldback-once`

   It prints "done". Do not open its results file.
4. Within 60 minutes, make `results/heldback2_go.txt`, then from the project folder run, once:

   `python -I src/heldback2_real.py --set real --open-heldback-once`

5. The script refuses, before loading anything, unless every guard holds: the flag; the go file; no earlier HELDBACK2
   start or result; its own fingerprint written in this plan; the fingerprints below; the first run finished within
   60 minutes; the access log at exactly 7 unchanged setup lines plus the first run's line. Then it writes
   `results/heldback2_run_started.txt` (with the first run's results fingerprint), loads the held-back leaves once,
   drops the 4 reserve leaves, runs the tests, writes `results/heldback2_results.json` and prints "done". On a failure
   it prints only the error type and line number, with no data.

### After the run

6. Both results files are read and reported in full, failures included.
7. Nothing is tuned afterwards: no second HELDBACK2 run, no changed mark, no new statistic on these leaves.
8. Only then are the 21 leaves marked "used" (the first plan's step 9). TESTS-LEDGER.md gets the new grades, and
   `TRIED.csv` gets one row per HELDBACK2 test (7 counted and 1 reported only).

A crash before the results file is written, with no output seen, allows one re-run with a fix limited to the cause,
published first, as in the first plan. A second crash, or any sign that someone read the first run's output before
HELDBACK2 ran, makes HELDBACK2 void, and it is reported as void.

### How the script was tested

Only on fake sets, through its own test entry point: `python -I src/heldback2_real.py --set fake --seed 3 --mode
power` (all 7 confirmed; H1b p 0.16, reported only) and `--seed 103 --mode null` (6 not confirmed, T7 the counted
false alarm). The refusal was checked by calling its guard function directly, which reads no page: with no go file it
gives "results/heldback2_go.txt does not exist; the owner has not said yes" and stops. The real mode was never run. The
access log still has its 7 setup lines.

## Fingerprints (SHA-256)

| File | SHA-256 |
|---|---|
| `src/heldback2_real.py` (the run script) | `4ad84c9132c043c47b89a6a5f95a9d3fd064b3080ec85f464e2afc8fefeba263` |
| `src/heldback2_core.py` (all statistics, Holm, verdicts) | `702f7e70f5540882295e699123cedd704410a16fbf9d5b08c6583a6174484b77` |
| `src/loader.py` (the page loader) | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `src/sheet_core.py` (SHEET-PLAN's measures, used by H1a) | `205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef` |
| `data/holdout.json` | `315d8c4ec523a766a13b81f798f19c9cbaa346c71fe81301f3911f014ddbf40e` |
| `data/transliteration/ZL3b-n.txt` | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
| `data/structure/bifolios.tsv` | `8f336511dafbd9604e7838bb9f4a1c2a8f27505c412c1961bd18c4fc1adcbf30` |
| `results/heldback_reserve.json` | `966e5bf3e6ef7311315f41db88163057dac27e7c2685cb1174cbd0337a316bfe` |
| `results/heldback2_proof.json` | `5622e71013c5c0571c342a01f02e2aa834abf245bba8c8ac7aa1fc3b433d6505` |
| `results/heldback2_gate_final.json` | `5b760f9d59eaac7d9571c0bf553e89764a09bc876f313443adf863b99fca3281` |
| The 7 setup lines of `logs/heldback_access.log` | `a75ad2a20314d15d3f0c532e23176a1b2d3f5699d41a42257926f94e80aa846c` |
| `src/heldback_run.py` (the first plan's script, unchanged) | `5a0065226abd64575e20d62fb128a68cb65a30cc35a864dc29c48b4e5607e703` |

The proof's own code, for the record: `src/heldback2_fake.py`
`d4d05b16adb08dc72af6b065d2791a69a6f1c13d2a53e826e87c871505705938`, `src/heldback2_option3.py`
`6592ce268ff445b07d7072ca38a10f38635d79db2a0a0de75635ebe82ed76b11`.

## How many tests this plan ran

All on open pages, to check the method. No claim about the manuscript is made from them.

- Proof: 200 fake sets times 8 candidate tests; 100 sets times 3 extra checks (H1a with 7 and 9 sheets, H1b with the
  block cut to 4); 2 rehearsals of the run script.
- Each statistic once on all open pages, for scale (8).
- The run itself would add 7 counted tests (Holm) and 1 reported number.

## Caveats

- Power is an upper bound. The fake sets are the pages the leads were found on, so their effects are as big as the
  effects that made the leads look good. True power on fresh pages is lower, and I can't say by how much. That matters
  most for H1a (0.78) and T8 (0.93), which also lean on the label tests passing first.
- 100 sets for each figure, so a power of 0.78 could be anywhere from about 0.69 to 0.86.
- The held-back leaves' scribes are not known until the run. The plan assumes each carries its group's usual scribe.
  If one does not, the fixed rule leaves that sheet out of H1a, and H1a may fall below its floor of 4.
- The label tests (T2, T3, T4) and the ring test (T5) all lean on "starts with o" and on labels, so they are not
  independent. One habit could pass or fail all four together.
- T7 mostly re-tests the known p-type habit on paragraph first lines.
- T8's late sheets are not fresh, only its recipe reference and some comparison sheets are. Nearness in the book is not
  ruled out.
- "Same sheet" and "same depth in the gathering" still cannot be told apart by H1a, as SHEET-PLAN says.
- The first plan and this plan each keep 0.05, so together the false-alarm limit is about 0.10.
- Section labels, Currier languages and scribe hands are other people's judgement. The split of held-back plant leaves
  into A and B comes from the first plan's list (Currier 1976).
- The loader reads the whole transliteration file and keeps open pages only, so held-back bytes passed through memory
  in every open-page run here, as in every earlier script. Nothing of them was kept, looked at or counted.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046
- Gatherings and sheets: René Zandbergen's quire description on voynich.nu, https://www.voynich.nu/descr.html , and the
  visual collation, https://www.voynich.nu/layout.html (via `data/structure/bifolios.tsv`)
- Currier A and B, and the herbal folios in each: P. Currier, 1976, https://www.voynich.nu/extra/curr_main.html
- Scribe hands: L. F. Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration file.
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733
- Jensen-Shannon divergence (in SHEET-PLAN's measures): J. Lin, "Divergence measures based on the Shannon entropy",
  IEEE Transactions on Information Theory, 1991.
- The leads: the project's own HELDBACK-PLAN.md, ROUND15.md, SHEET-PLAN.md, SHEET-RESULT.md, TWICE-RESULT.md and
  ROUND16.md. Written and run with Claude Opus.

AI wrote and ran this, and no person has checked it.
