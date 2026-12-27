# Names on the wheels: the result

27 December 2026. The plan is [WHEEL-PLAN.md](WHEEL-PLAN.md), published first. Round 17 ([ROUND17.md](ROUND17.md)). No
word is given a meaning, and no held-back leaf was loaded.

## The answer

**Nothing, on both wheels, and neither was close.** The labels do not fit any of our lists of names or numbers better
than ordinary labels from elsewhere in the book do.

- The twelve moon labels and twelve rim labels on folio 67 recto do not fit the months or the zodiac signs.
- The 29 and 24 star labels on folio 68 recto do not fit numbers, numerals or weekday names.

This holds for a simple code, where one sign always stands for one letter. It does not rule out other codes.

## What was tested

Where a picture suggests what the words might be, we can try the guess. A wheel with twelve moon faces could name the
twelve months. So we lay each list of names round the wheel, at every starting place, both ways round, and ask how well
one simple code would fit.

```
  1. A list of names        2. Laid round the wheel         3. Does one code fit
     (months, numbers)         every start, both ways          better than on fake wheels?

     January, February ...  ---->   12 places x 2 ways  ---->   no: nothing
```

There were 65,272 combinations. They count as two tests, one for each folio, because the chance test repeats the whole
search on 2,000 fake wheels.

## The numbers

| | Folio 67, twelve labels | Folio 68, star wheels |
|---|---|---|
| Combinations tried | 9,216 | 56,056 |
| Chance does as well (p) | 0.25 | 0.94 |
| Needed for a lead | 0.0125 | 0.0125 |
| Check with the labels in shuffled order (p) | 0.26 | 0.57 |
| Verdict | Nothing | Nothing |

The strictest mark is shown. The plan allows a slightly easier one for a second pass, and neither wheel is near it.

How many labels could one code explain at once?

| | Real labels | Fake wheels, usual score |
|---|---|---|
| Folio 67 | 1 | 2 |
| Folio 68 | 2 | 2 |

A true simple code would explain nearly all of them. On both folios the real labels do no better than the fakes. The
search always names a best list, but here the best list is only the luckiest, so we do not discuss it.

## The recount

A second program was written from scratch, with its own fake wheels and another seed. It shares the page loader, the
name lists, the structure file and the rule that finds the labels, so a mistake in those would not show.

| | Run | Recount |
|---|---|---|
| Folio 67: code score, pattern score | 1.006, 0.418 | 1.006, 0.418 |
| Folio 68: code score, pattern score | 2.006, 0.289 | 2.006, 0.289 |
| Folio 67: p | 0.25 | 0.39 |
| Folio 68: p | 0.94 | 0.94 |

The folio 67 p differs by more than plain luck should allow, so we looked into it. The scores come in lumps. About 25
in 100 fake wheels share the same code score or beat it, and that lump sits right at the cut-off. It fell just
outside the count in the run and just inside in the recount. We also gave the same 360 fake wheels to both programs.
The scores agreed on 357 and differed by only a tie-break on 3. Either way the verdict is "nothing".

## What this does and does not rule out

On fake wheels with a hidden code, copying mistakes and one wrong label, the search found the code 40 times in 40 and
20 times in 20. So a simple code on these lists would very likely have shown.

It does not rule out:

- codes where a letter becomes a group of signs, or where a whole word gets a code word;
- names in a language or spelling not on our lists;
- labels that are names of something else, such as stars, or that are not names at all;
- labels that are in no fixed order round the wheel.

## How it was run

The plan was public in both copies of the project at commit `5de146cb04a974a46732a11e270edc806d890bc0`. Both were
checked at 15:19:28 UTC on 27 December 2026 and again at 15:29:29. The run started then, after the owner's yes. It ran
once, with the seed and the number of fake wheels fixed in the plan. No change from the plan was found.

Test count: 2. The floor in [TESTS-LEDGER.md](TESTS-LEDGER.md) rises to at least about 5,485, and the run is row 349 in
[TRIED.csv](TRIED.csv).

Two other wheels, folio 67 recto's left wheel and folio 67 verso, were kept out so that a lead could be checked on them.
There was no lead, so they stay unused.

## Files

- The run: [results/wheel_real.json](results/wheel_real.json) (SHA-256, a code that changes if the file changes:
  `6f354876efb928ee5e20ddb40b0d1500cfc1ca5124936d2fb59503f36e98229a`).
- The checks before it: [results/wheel_plan_live.txt](results/wheel_plan_live.txt) and
  [results/wheel_go.txt](results/wheel_go.txt).
- The recount: [src/wheel_recount.py](src/wheel_recount.py) and
  [results/wheel_recount.json](results/wheel_recount.json).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- The name lists and where each came from: [WHEEL-PLAN.md](WHEEL-PLAN.md), "The lists and their sources".
- Holm rule: S. Holm, 1979, https://www.jstor.org/stable/4615733 .

AI wrote and ran this, and no person has checked it.
