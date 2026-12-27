# The mild salt: plan, proof on made-up books, and the verdict "cannot tell"

Plan and proof written 27 December 2026. Round 19's bold salt loop is in [SALT-PLAN.md](SALT-PLAN.md); it found 0 of
18 for a sheet-by-sheet spelling switch at half strength, because it scored every sign together. This page builds a
test aimed only at the few spelling choices the sheet effect actually lives in, and asks whether those choices are
set from a few fixed settings that come back on far-apart sheets.

**Nothing here was scored on the real pages. The proof is on made-up books only, and it did not pass, so no real run
was prepared: there is no run script, no `results/mild_go.txt`, and nothing was published.**

The facts used about the real book are structure (55 usable leaves, 110 pages, 35 sheets in 4 groups of one section,
writing style and scribe; paragraph word counts) and already published figures (the page-to-page spread of each
spelling choice, from [PAGETAIL.md](PAGETAIL.md) / `results/pagetail.json`). Real words were used only as raw material
for made-up books, exactly as `src/salt_plant.py` does.

## The answer

**Cannot tell.** With only 35 sheets, no fair test can reach the agreed power at a realistic effect size, so the mild
salt idea cannot be settled on these pages. The correct verdict is to run nothing.

Two marks were fixed in writing before any made-up book was scored (`results/mild_marks.json`):

- false leads at most 5% in every kind of no-salt book;
- power at least 60% at a reference setting (3 returning settings, all 35 sheets, a realistic effect size).

The best statistic found gives **22% false leads** on the hardest no-salt books and **23% power** at the reference.
Both marks fail. More telling: a test **told every true value** (the true effect size, every sheet's noise, the
number of settings) reaches 60% only when the salt is on nearly every sheet at a large size. At a realistic setting
it reaches **37%**. So the shortfall is not a weak statistic; **35 sheets is too few.**

In short:

- The idea under test: a few spelling choices (`-ain`/`-aiin`; one `e`/two before `-dy` or `-y`; first `k`/`t`; first
  `ch`/`sh`) are set once per sheet, from a FEW fixed settings that come back far apart, as opposed to habits that
  spread smoothly or drift.
- Four made-up no-salt kinds, including the hard one the task names: a smooth sheet habit of realistic size (just
  "sheets differ"), plus slow drift, an even spread and heavy tails. A fifth, "linked", was added after the proof
  (see the design log).
- The decisive control is a test told everything: if even that cannot reach 60%, no redesign helps.

## Why the bold loop could not see this

The salt loop scores all signs at once, so a change in four two-way spelling choices is a drop in an ocean of common
signs. This test measures only those four choices, as a per-leaf "lean" toward the second form, with the mix of words
taken out (the same stem-controlled lean as PAGETAIL.md). That removes the noise the bold loop drowned in. It still
fails, for a different reason: too few sheets.

## The statistic (no language, no meaning)

For each leaf and each of the four choices, a lean toward the second form: over the leaf's words that have the choice,
the count of the second form minus what its stem's own overall rate predicts, divided by the chance spread of that
count. Leans are put on one scale by dividing by the published page-to-page spread for the writing style, so Currier A
and B sit together. Leaf leans are pooled into one lean per sheet, with each sheet's own counting noise and the
leaf-to-leaf noise allowed for.

Two questions were planned, and two more statistics were added during the proof (design log below). Each is one number
per book:

- **clump:** does the best fit of 2, 3 or 4 fixed settings (one per sheet) beat one smooth bell-shaped spread?
- **return:** on pairs of sheets in different gatherings, do the two agree as closely as two copies of one setting
  would, more than a smooth spread gives?
- **onoff** (added): clump, but a setting is a plain list of four on/off choices; the likelihood is averaged over
  every possible set of 2 to 4 such lists and over all/half the sheets, so nothing is searched.
- **sized** (added): the strongest form a real run could reach, averaging over three effect sizes as well.

## The chance test

Both planned statistics, and the two added ones, use the same null: refill every sheet, as a whole, from the smooth
spread fitted to that same book, keeping the groups (section, style, scribe), the group averages, the leaves, the
counts and the noise. Refit and re-score. `p = (1 + refills at least as large) / (1 + refills)`.

Shuffling whole sheets, as the bold loop does, cannot work here: it moves settings around but leaves the set of
settings, clumped or not, unchanged. The whole question is whether the set is clumped, so the null must be able to
make a smooth set.

Section, writing style and scribe are held fixed throughout: every group average is free, and comparisons for "return"
are within one group.

## The made-up books

Structure copied from `data/salt/salt_structure.json`; words drawn from each style's pooled word list
(`sheet_plant.word_lists`), so no real leaf's own words or leans enter. Each leaf gets a random word habit plus a lean
for each choice. The effect size is set so a made-up smooth book shows the same page-to-page spread as the published
figures.

No-salt kinds (the false-lead check): no sheet effect; a smooth sheet habit of realistic size; that plus slow drift
over about 5 and about 20 folios; an even spread; heavy tails; and "linked".

Planted kinds: 2, 3 and 4 returning settings; on all sheets or half; realistic and small sizes; with copying noise (a
share of words written without regard to the setting). Kinder cases were added too (variation sitting in pages rather
than leaves; each leaf its own unit).

## Pass marks and the result

200 no-salt books and 100 planted books a cell (`results/mild_planted.json`). The chosen statistic is **onoff**, which
was right most often at the reference in the first stage. A fresh set of seeds was used for these confirm numbers.

No-salt books, share called a lead at `p` 0.05 (onoff):

| No-salt book | Books | False leads (onoff) | False leads (sized) |
|---|---|---|---|
| No sheet effect | 200 | 22% | 7% |
| Smooth habit, realistic size | 200 | 16% | 8% |
| Smooth habit + drift, ~5 folios | 200 | 10% | 4% |
| Smooth habit + drift, ~20 folios | 200 | 11% | 7% |
| Even spread | 200 | 9% | 8% |
| Heavy tails | 200 | 13% | 6% |
| Linked (choices linked, no salt) | 200 | 11% | 11% |

Every kind is over the 5% mark. The "no sheet effect" books are worst: with 35 noisy sheets, chance alone makes leans
look a little clumped.

Planted books, power at `p` 0.05 (onoff), beside a test told every true value:

| Planted book | Books | Power (onoff) | Told everything |
|---|---|---|---|
| Reference: 3 settings, all sheets, realistic | 100 | 23% | 37% |
| 2 settings, all sheets | 100 | 34% | 63% |
| 4 settings, all sheets | 100 | 19% | 25% |
| 3 settings, half the sheets | 100 | 16% | 13% |
| 3 settings, small size | 100 | 11% | 14% |
| 3 settings, more copying | 100 | 9% | 37% |
| 3 settings, all sheets, double size | 100 | 89% | 98% |
| 3 settings, all sheets (variation by page) | 100 | 32% | 73% |

Both marks fail. The last rows show the only way to pass is an effect far larger than the real book shows, or on
nearly every sheet. At realistic sizes even the all-knowing test falls short.

## Why "cannot tell", not "nothing"

A "nothing" would need power at the reference of at least 60%. The best possible test reaches 37% there, and clears
60% only for all-sheet, large-size, or 2-setting cases. So a real "nothing" could not be trusted: the test would miss
a true mild salt most of the time. The honest verdict is that these 35 sheets cannot settle the question. **No run
script was written and no go file was created**, by the rule fixed in advance.

## Design log (every change, and the made-up result that prompted it)

1. Planned statistics were **clump** and **return**. First stage: clump found the reference 15% of the time at
   `p` 0.05, return 5%. Added **onoff** (plain on/off settings, nothing searched), which did better (28%).
2. The first "told everything" test compared settings against a plain smooth spread and reached 76% at the reference.
   But fixed settings also link the four choices to each other, and a link alone is not a salt. Added a **linked**
   no-salt book and made the all-knowing test compare against linked smooth habits. Its reference power fell to 37%.
   This is the key correction: it stops a mere correlation between the four choices counting as a find.
3. onoff reached only about 28 to 30% while the all-knowing test (kinder case) reached 72%. Added **sized**, the
   nearest a real run could get to the all-knowing test. It did no better (23 to 43%).
4. Added kinder cases (variation in pages not leaves; each leaf its own unit) to check whether a gentler model
   rescues it. The all-knowing test rose to 73%, but the real test stayed near 32%, still under 60%.

None of these was decided after seeing a real-page number; the real pages were never scored.

## Limits

- Made-up books stand in for the real one. If real sheets differ in ways not modelled, the numbers would shift.
- The realistic effect size is taken from published page-to-page spreads, not sheet-to-sheet; sheets may vary less,
  which would only lower power further.
- 35 sheets, and three of the four groups have only 4 or 5 sheets, so almost all weight is on herbal Currier A.
- A larger or all-sheet salt could be found; this says only that a realistic mild salt cannot.

## Files

- Code: `src/mild_core.py` (machinery and statistics), `src/mild_plant.py` (made-up books), `src/mild_proof.py`
  (the whole procedure), `src/mild_limit.py` (the test told everything), `src/mild_marks.py` (the marks, written
  first), `src/mild_summary.py`.
- Results: `results/mild_marks.json`, `results/mild_planted.json`, `results/mild_proof_confirm_*.json`,
  `results/mild_limit.json`, `results/mild_limit_more.json`; superseded first-stage files in `results/mild_first/`.
- No `src/mild_real.py`, no `results/mild_go.txt`: the proof did not pass.

## Sources and credit

- Typed text, with its sheet and gathering tags: the Zandbergen-Landini transliteration,
  https://www.voynich.nu/transcr.html , of Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046 .
- The four spelling choices and their page-to-page spreads: [PAGETAIL.md](PAGETAIL.md).
- The sheet effect this builds on: [SHEET-RESULT.md](SHEET-RESULT.md) and [RESHEET-RESULT.md](RESHEET-RESULT.md).
- The two writing styles: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Scribes: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 .

AI wrote and ran this, and no person has checked it.
