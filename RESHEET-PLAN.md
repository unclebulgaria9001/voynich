Run on 27 December 2026, result in [RESHEET-RESULT.md](RESHEET-RESULT.md)

# Re-checking five earlier results with whole sheets kept together: plan and proof on fake books

Plan written 27 December 2026.

**This is a plan. It has not been run on the real labels.** The file that allows the run, `results/resheet_go.txt`,
has not been made. All file names below are relative to the top of this repository.

## The answer

Of the five results that [SHEET-AUDIT.md](SHEET-AUDIT.md) asked to have re-checked, parts of three can be re-run
fairly. That makes 5 counted tests. The other parts cannot give a clear answer on these pages, so they are fixed at
"cannot tell" now and will not be run.

The audit was right to worry. On fake books with a strong sheet effect and nothing else, the old section and scribe
tests raised a false alarm 5 to 27 times in 100 (a fair test: 5), and the guessing test 50 times. The old label test
did so 39 times with nothing planted at all, and 94 times with a middling sheet habit. The corrected tests that
should have stayed quiet did so: 1 to 6 times in 100.

**These are re-checks on pages already seen, not fresh confirmation.** A result that "stands" has only survived a
fairer chance test. It has not been found again on new pages.

## In short

- Kept, 5 tests: section share for one `e` or two, and for `ch` or `sh` (Currier B); section share for `k` or `t`
  (Currier A); scribe share for one `e` or two; labels found on their own page or sheet more than elsewhere.
- Dropped now as "cannot tell": section shares for `-ain` / `-aiin` and `k` / `t` in Currier B; scribe share for `ch` /
  `sh`; both HANDS2 side findings; the scribe-by-scribe contrasts; and "own page" against "own sheet" for labels.
- So some published sentences must change whatever the run says. They are listed below.
- A new problem turned up in the label test. One fold-out page (fRos) holds 157 of the 799 label words, and its long
  text catches 58 in 100 label words from other sheets, against 39 for an average labelled page. That alone gives a
  "lift" of about 1.04 with no tie at all. The published lift is 1.11.
- A "stands" for section or scribe still cannot rule out the gathering (sheets sewn together). In the fakes, a
  gathering habit fired the corrected Currier B tests 38 to 46 times in 100.

## What is kept together

A sheet unit is all the open pages of one folded sheet. If the other leaf is lost or held back, the open leaf is a unit
of its own. A fold-out sheet is one unit.

```
Old chance test: section names dealt page by page

   sheet 1: [herbal] [herbal] [herbal] [herbal]   ->   [stars] [herbal] [bathing] [herbal]
            the sheet is broken up, so chance looks smaller than it is

Corrected chance test: a whole sheet takes another sheet's name

   sheet 1: [herbal] [herbal] [herbal] [herbal]   ->   [stars] [stars] [stars] [stars]
            the sheet stays whole; the pages and their spelling never move
```

A sheet that carries two names (for example a "text only" page and a herbal page) stays as it is in every shuffle.

The audit suggested swapping only between sheets with the same number of usable pages. I tried both ways on fake
books. Both were quiet when they should be. Swapping between all sheets found a real effect about as often or more
often, and in Currier A far more often (73 against 22 in 100), so it is the one used.

## The five kept tests

"Published" is the number now in the project's pages. "Ways to deal" is how many different arrangements the corrected
shuffle can make. The pass mark is the Holm rule (a stricter mark when several tests are run) over these 5 tests: the
smallest chance value p must be at most 0.01, the next 0.0125, then 0.0167, 0.025 and 0.05, stopping at the first that
fails.

| Test | Claim and published number | Number measured | What is dealt, and within what | Ways to deal |
|---|---|---|---|---|
| 1 B, one `e` / two `e` | 46% of page variation goes with the section (p 0.0005) | Unchanged: share of page variation between sections, 53 pages with 15 or more cases | Section names among 15 one-name sheets, all Currier B; 3 mixed sheets (9 pages) stay | 630,630 |
| 1 B, `ch` / `sh` | 37% goes with the section (p 0.0005) | The same, 65 pages | Section names among 16 sheets; 3 mixed (11 pages) stay | 1,441,440 |
| 1 A, `k` / `t` | 25% goes with the section (p 0.0005) | The same, 81 Currier A pages | Section names among 24 sheets; 1 mixed (2 pages) stays | 6,072 |
| 2, one `e` / two `e` | 41% goes with the scribe (p 0.0005) | Unchanged: share between scribes, pages weighted by number of cases, 52 pages | Scribe names among 18 sheets, all Currier B | 1,225,224 |
| 4b, labels | A label word, or one a single sign away, is in its own page's text 1.11 times as often as in another page's of the section (p 0.0005) | Changed, see below: share found on the own page, minus what that page's text catches of label words from other sheets | All labels of a page move together to another page's text, same section and writing style; 799 label words | about 10^30 |

All tests ask one way only: more than chance. The run uses 10,000 shuffles, and p is (1 + shuffles at or above the
real value) ÷ 10,001.

Why the label number changes. The old one counts a hit in a long text the same as a hit in a short one, and the page
with the most labels has a text that catches a great deal. Subtracting each text's expected catch removes that. With
the old number and the new shuffle, power at the 0.01 mark was 56 in 100; with the fair number it is 88.

## What each outcome changes

| Outcome | Rule, fixed now |
|---|---|
| Stands | The test passes its Holm mark |
| Weakened | p is 0.05 or less, but the Holm mark is missed |
| Withdrawn | p is above 0.05: we no longer say this goes beyond sheets being alike. It is not proof that there is no effect |
| Cannot tell | Fixed now, for the dropped parts |

The label test is different. It can never "stand", because own page and own sheet cannot be told apart (test 4a is
dropped). If it passes its Holm mark the claim is "weakened"; if not, it is "withdrawn".

### Sentences that change whatever the run says

| Where | Now | Change |
|---|---|---|
| CLAIMS.md, section 6 | "A fifth to nearly a half of the settings goes with the section of the book", "22% to 46% between sections" | Add: "for `-ain` / `-aiin` (32%) and `k` / `t` (22%) we cannot tell, because pages on one sheet are alike and too few sheets are open". "A fifth" goes; it rested on `k` / `t` |
| CLAIMS.md, section 6 | "The settings are mostly not the scribe", "19% and 41% for the other two" | Keep 2% and 3%. For the 19% (`ch` / `sh`), add "cannot tell from sheets being alike" |
| README.md, "Open" | "Picture labels do not behave like names of their section, but turn up on their own page a little more than chance" | The first half stays. "On their own page" becomes "on their own page or sheet", if the run keeps it at all |
| README.md, table of pages, HANDS.md row | "Two of four do not, two partly do" | "Two of four show no sign of it; one cannot be told; one is being re-checked" (then the result) |
| README.md, "Open", the sheet audit line | "None has been re-run yet" | Point to this plan, then to its result |

The README line "Scribe or place in the book: these pages cannot separate them" stands. It is about which pages exist.
"Inside one scribe's work the settings change between sections" (STATUS.md point 11, SUMMARY.md, HANDS2.md) must be
marked "cannot tell with sheets kept together", except for scribe 1's `k` / `t`, which test 1 A decides.

### Sentences that depend on the run

| Test | Stands | Weakened | Withdrawn |
|---|---|---|---|
| 1 B, one `e` / two `e` | CLAIMS.md section row keeps 46% and adds "also with whole sheets kept together" | The row keeps 46% and adds "only just beyond sheets being alike" | 46% is taken out of the row as a finding and marked "not beyond sheets being alike" |
| 1 B, `ch` / `sh` | The same, 37% | The same, 37% | The same, 37% |
| Both of those withdrawn | | | The whole CLAIMS.md row "A fifth to nearly a half..." is withdrawn |
| 1 A, `k` / `t` | No sentence in README.md or CLAIMS.md gives this number. CURRIER-A.md's table row "Settings go with the section of the book" keeps 25% | That row adds "only just" | That row says "not beyond sheets being alike" |
| 2, one `e` / two `e` | CLAIMS.md scribe row keeps 41%, "also with whole sheets kept together; scribe or gathering not separable". README HANDS.md row: "one partly does" | The same, with "only just" | CLAIMS.md: 41% marked "not beyond sheets being alike". README HANDS.md row: "none clearly does" |
| 4b, labels | (not possible) | README label line: "turn up on their own page or sheet a little more than elsewhere; page and sheet cannot be told apart" | README label line stops after "names of their section". The own-page lift is withdrawn |

The README's first point under "Where things stand" says spelling habits go "with the scribe and writing style". If
test 2 is withdrawn, "the scribe and" comes out of that sentence, unless it is kept on ROUND15.md's evidence alone.

## What is dropped now, and why

The first reason is too few ways to deal: the smallest possible p misses the pass mark. The second is power: on fakes
with an effect of the published size, the corrected test finds it less than 60 times in 100 at its strictest mark.

| Part | Published | Ways to deal | Found, of 100 fakes | Why "cannot tell" |
|---|---|---|---|---|
| Section share, Currier B, `k` / `t` | 22%, p 0.0045 | 1,441,440 | 0 | The pattern sits mostly in three pages of one fold-out sheet that cannot move |
| Section share, Currier B, `-ain` / `-aiin` | 32%, p 0.0015 | 1,261,260 | 23 | Low power |
| Scribe share, `ch` / `sh` | 19%, p 0.014 | 1,225,224 | 13 | Low power |
| HANDS2, section beyond scribe, `k` / `t` (first half) | 25% extra, p 0.001 | 5,250 (Currier B alone: 40) | 29 | Low power |
| HANDS2, guessing the section from ten habits (first half) | 52% right against 31%, p 0.001 | 6,000 (Currier B alone: 240) | 9 | Low power once the whole sheet is left out |
| Labels: own page against other pages of the same sheet (4a) | part of the 1.11 lift | about 8 × 10^14 | 52 | Just under the bar |
| HANDS2, section contrasts inside one scribe (6 passed Holm) | see below | 3 to 136 | not tried | Too few sheets |
| Section or scribe names dealt among whole gatherings | not published | 105 for scribe | not tried | Smallest possible p is about 0.01; mixed gatherings cannot move |

The six contrasts, by number of sheet units on each side: scribe 2, bathing against herbal (3 and 2: 10 ways); scribe 2,
bathing against text only, two habits (3 and 1: 4 ways); scribe 2, cosmological against herbal (1 and 2: 3 ways);
scribe 1, herbal against text only (15 and 1, and they share a sheet); scribe 1, herbal against recipe pages (15 and 2:
136 ways). The audit asked for at least three units a side, and none has that. The last one is in practice test 1 A,
which uses more pages.

The "2%" and "3%" scribe shares were already "nothing" and need no re-check.

## The proof on fake books

Every fake book keeps the real pages, sheets, sections, scribes and number of cases. The spelling is made up.

- Items 1 to 3: each page gets a made-up lean, part shared by its sheet and part its own. How much pages vary is taken
  from the published figures. A medium sheet effect means the sheet carries 0.3 of that variation, the medium of
  [SHEET-PLAN.md](SHEET-PLAN.md); a strong one, 0.5.
- An "effect of the published size" follows the published section or scribe pattern, scaled until the old test's
  average number equals the published one.
- Labels: the page texts are real, but each page's labels are drawn from label words of other sheets. They can be made
  to lean towards words in the page's own text or in its sheet's texts.
- 1,000 fakes a cell for shares, 200 for guessing, 2,000 for labels. Shuffles: 999 for the corrected tests (499 for
  guessing) and 1,999 for the old ones (999 for guessing).

### False alarms: a sheet effect, but no section, scribe or page effect

Share of fakes with p at or below 0.05 (a fair test gives about 5 in 100), and at or below the published p.

| Test | Old, medium sheet effect | Old, strong | Old, strong, at the published p | Corrected, medium | Corrected, strong |
|---|---|---|---|---|---|
| 1 B, one `e` / two `e` | 14% | 19% | 1.6% | 5.3% | 5.4% |
| 1 B, `ch` / `sh` | 14% | 22% | 1.6% | 4.1% | 4.2% |
| 1 A, `k` / `t` | 3% | 5% | 0.1% | 2.3% | 3.3% |
| 2, one `e` / two `e` | 8% | 12% | 0.3% | 2.0% | 2.7% |
| 1 B, `-ain` / `-aiin` (dropped) | 15% | 27% | 3.7% | 3.7% | 4.8% |
| 1 B, `k` / `t` (dropped) | 16% | 25% | 7.0% | 5.3% | 6.0% |
| 2, `ch` / `sh` (dropped) | 8% | 9% | 4.7% | 4.7% | 3.6% |
| 3a, section beyond scribe (dropped) | 9% | 14% | 0.6% | 4.7% | 5.2% |
| 3b, guessing the section (dropped) | 28% | 50% | 8.0% | 4.0% | 2.5% |

| Labels | Old test | Old, at the published p | 4a, own page against own sheet | 4b, own page or sheet against elsewhere |
|---|---|---|---|---|
| No tie at all | 39% | 2.3% | 4.0% | 3.7% |
| No tie, labels from the same section | 28% | 0.9% | 1.5% | 1.3% |
| No tie, labels on a page alike | 37% | 2.2% | 2.5% | 2.4% |
| Sheet habit only, weak | 75% | 14% | 2.9% | 15% (should fire) |
| Sheet habit only, middling | 94% | 40% | 2.7% | 34% (should fire) |

Reading it: for the four kept share tests, the sheet alone would seldom give p values as small as the published ones.
For the guessing test, and most of all for the labels, it easily could.

With nothing but a strong sheet effect in the share tests and nothing at all in the labels, the Holm rule over all 5
tests raised any false alarm 3.4 times in 100.

### Power: an effect of the published size on top of a sheet effect

| Test | At the strictest mark (0.01), medium sheet effect | Strong sheet effect | With the full Holm rule, if all five are real |
|---|---|---|---|
| 1 B, one `e` / two `e` | 84% | 74% | 94% |
| 1 B, `ch` / `sh` | 73% | 60% | 89% |
| 1 A, `k` / `t` | 73% | 65% | 89% |
| 2, one `e` / two `e` | 66% | 57% | 84% |
| 4b, labels | 88% | 94% | 95% |

The bar is 0.6 in the first column, fixed before any real run. With a strong sheet effect the scribe test falls just
under it, so a "withdrawn" there is the least certain. For labels, the two columns are a page tie with an equal or a
double sheet tie.

## Limits

- Not fresh evidence. The questions, patterns and sizes all come from these same pages.
- Sheets are the unit, not gatherings. Currier B sections and scribes sit in their own gatherings, so a gathering
  habit looks the same as a section or scribe habit. With only a gathering habit planted, the corrected tests fired 46
  (one `e` / two `e` by section), 42 (`ch` / `sh`), 38 (by scribe) and 2 (Currier A) times in 100.
- The fake effects are set to the published size. If the published numbers are too high (likely, as small samples
  exaggerate), real power is lower than the table says.
- The amount of page-to-page variation comes from the first half of the pages, and the real sheet share is not known.
- The fake books leave out differences in word mix between pages.
- Test 1 A rests on two recipe-section sheets. One more or one less would change it a lot.
- fRos holds a fifth of the label words. The run also reports the label numbers without it, for description only.
- The Holm figures treat the five tests as separate, but the scribe test and one section test use nearly the same
  pages. Holm is still a safe rule for linked tests.
- Choices made while looking at fakes, before freezing: which sheets may swap; the fair label number; working out each
  text's expected catch from the fake labels, as the real run does from its own (the first version did not, and 4b
  then raised 8 false alarms in 100); and a smaller made-up scribe effect in the guessing fakes, to match the
  published chance level.

## The run

From the top of the repository, once, only after the owner says yes and `results/resheet_go.txt` is made:

```
python -I src/resheet_real.py
```

It takes under a minute. It refuses to start without the go file, if `results/resheet_real.json` exists, if any file
in `results/resheet_plan.json` has changed, or if the pages or groups differ from the plan. I checked the first
refusal: it printed "REFUSED: resheet_go.txt does not exist; the owner has not said yes" and stopped with exit code 1.
The run's code was rehearsed on three books with every word dealt again over the pages.

Test count: 0 so far, 5 when run. The label figures by page, sheet and elsewhere are described without a p value.

Fingerprints (SHA-256, a code that changes if one character of the file changes):

| File | SHA-256 |
|---|---|
| `src/resheet_real.py` (the run) | `817cc9bb039a0facd5acd80d66a0cf2367a3dfdadcf46af6d862855783afd918` |
| `src/resheet_core.py` (the tests) | `8bff5e6a65f6e075c38287e3baa15cf83fa98099fcec7417760ef31b284c71aa` |
| `src/loader.py` (open pages only) | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `results/resheet_plan.json` (structure, and the fingerprints of seven more files) | `28ea58d80bf0254756458350b3ac0e4a7feccf7bfc4a4efe51a086c54623dafb` |

The run checks every file in the table except the last, which holds the list it checks against.

## Files

- Code: `src/resheet_core.py`, `src/resheet_real.py` (not run), `src/resheet_fakes.py` (the proof),
  `src/resheet_summary.py`, `src/resheet_plan.py`.
- Numbers: `results/resheet_proof_rates.json`, `results/resheet_proof_guess.json`, `results/resheet_proof_labels.json`,
  `results/resheet_proof_summary.json`, `results/resheet_plan.json`.

## Sources and credit

- Typed text, with its sheet and gathering tags: the Zandbergen-Landini transliteration,
  https://www.voynich.nu/transcr.html , of Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046 .
- Scribes: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- The two writing styles: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Holm rule: S. Holm, 1979, https://www.jstor.org/stable/4615733 .
- Earlier project pages: SHEET-AUDIT.md, SHEET-PLAN.md, SHEET-RESULT.md, HANDS.md, HANDS2.md, LABELREF.md,
  CURRIER-A.md, and GERARD-PROOF.md for the idea of moving whole texts.

AI wrote and ran this, and no person has checked it.
