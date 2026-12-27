# Word shapes across a folded sheet: the result

27 December 2026. The plan is [SHAPE-PLAN.md](SHAPE-PLAN.md), published first. No word is given a meaning, and no
held-back leaf was loaded.

## The answer

**More than a swap.** The likeness between the two leaves of one folded sheet, found earlier in spelling habits
([SHEET-RESULT.md](SHEET-RESULT.md)), is still there in features of a word that no sign-for-sign swap can change: the
pattern of repeated signs, the length, the kind of repeat, and the ranked shares of first, last and all signs.

- The test statistic was well above chance: p = 0.0003, about 3.3 chance-spreads above the shuffled books.
- A separate run with two fresh seeds gave the same verdict (p = 0.0006 and p = 0.0001; 3.1 and 3.6 chance-spreads),
  and an independent recompute of the observed number matched the program to four decimals.

**What it means, and does not mean.** A key that just trades one sign for another, even a whole mixed alphabet, the same
across a sheet, leaves all these features untouched; yet the two leaves of a sheet still look alike in them. So a plain
per-sheet swap key is an unlikely reason for the sheet effect. A shared writing habit, or one sitting, fits. This does
**not** rule out a swap laid on top of a habit, and it reads no meaning into any word.

**Weak point (disclosed in the plan).** The size of the made-up reference books was chosen after the fakes were seen, so
the reading rule is softer than a fully blind one. The result clears the rule comfortably and survives the seed change,
but that choice is a known soft spot.

## How it was run

One real run of the frozen program (`src/shape_real.py`, sha256 `8c8adaab04c2af21…`), the sheet test's own C1 statistic
on the swap-proof shape value, 10,000 shuffles, on the open leaves only, after a live check that the public copies
matched the frozen fingerprints. Full numbers: [results/shape_real.json](results/shape_real.json).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html

AI wrote and ran this, and no person has checked it.
