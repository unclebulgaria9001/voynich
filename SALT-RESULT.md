# The salt loop: the result

27 December 2026. The plan is [SALT-PLAN.md](SALT-PLAN.md), published first. Round 19 ([ROUND19.md](ROUND19.md)). No
word is given a meaning, and no held-back leaf was loaded.

## The answer

**Nothing.** We tried 432 ways of undoing a changing key, and not one made the pages agree better. The best of them
still made the pages agree much worse than they do as written.

So a turning disc or a table row, set by one of these six page features, on half or more of the sheets, is now
unlikely. The milder idea, a few spellings chosen sheet by sheet, was **not** tested. This loop is too weak to see it.

One of the two rules for a lead was close. Please read "The close call" below.

## What was tested

A "salt" is a number that changes through the book and sets the key for that part. The loop asks: if each page is
turned back by its own salt, do the pages' spelling habits agree better?

```
  1. Take each page's salt      2. Turn its signs back      3. Do the pages agree better?

     page with 13 lines  ---->     undo setting 1   ---->     yes: a lead
     page with  8 lines  ---->     undo setting 0             no:  nothing
```

- Two kinds of key: a disc that turns, and a table with 11 rows.
- Six salts: depth from the centre fold, folio number, lines on the page, paragraphs on the page, first sign of the
  page, and flowers drawn.
- 432 combinations, counted as one test, because the chance test repeats the whole loop.

## The numbers

| Rule for a lead | Needed | Found | Met? |
|---|---|---|---|
| Chance does as well (p) | at most 0.010 | 0.011 | No, just missed |
| Change in agreement after undoing | -1 or better | -4.93 | No, far off |
| The loop's power, from made-up books | at least 0.60 | 0.88 | Yes |

The combination with the highest score was a table row set by whether the page has an odd or even number of lines. It
is named for description only.

A true salt should bring the pages into line. Here is how all 432 combinations did:

| Change in agreement | Combinations |
|---|---|
| Better than before (above 0) | 0 of 432 |
| About as good (-1 or better) | 0 of 432 |
| Best of all | -2.00 |

## The close call

The p of 0.011 missed its mark of 0.010 by one step. That miss is **not** what the verdict rests on.

The p moves a little with the random shuffles. With 12 other sets of shuffles, the same code gave p from 0.003 to
0.012, and 10 of the 12 met the mark. A separate recount with ten times the shuffles gave 0.0054. So with more
shuffles this rule would probably have been met.

The verdict rests on the second rule, and that one is not close. In every one of those checks the change in agreement
was -4.1 or worse, so every one of them ends in "nothing".

You should know when that second rule was made. It was added after seeing made-up books with no salt, and before any
real page was scored. In those books a low p always came with pages agreeing much worse, just as here.

What could the low p be, then? Undoing a wrong key hurts. Here it hurt slightly less with the real line counts than
with shuffled ones: -4.926 against about -4.952. That is a tiny difference. It also disappears between pages in
different gatherings (p 0.41). A small likeness between nearby pages could do this, but I'm not sure that is the cause.
We build nothing on it.

## The recount

A second program was written from scratch, without the run's scoring code, with another seed and 9,999 shuffles in
place of 999. It shares the page loader, the page structure file and the flower counts, so a mistake in those would
not show.

| | Run | Recount |
|---|---|---|
| Combinations | 432 | 432 |
| Change in agreement, highest-scoring combination | -4.92568 | -4.92568 |
| Its score (z) | 4.58 | 4.75 |
| p | 0.011 | 0.0054 |
| Verdict by the plan's rules | Nothing | Nothing |

The recount and all 12 other seeds name a near twin as the best combination: the same salt and kind of key, with
the signs in alphabetical order, at -4.15. The recount and the seed checks are checks, not new tests.

## What this does and does not rule out

On made-up books with a salt on half the sheets, the loop found the right answer 88 times in 100. So it makes the bold
form of the idea unlikely, not impossible.

It does not rule out:

- a few spelling choices set sheet by sheet;
- a salt on a quarter of the sheets or fewer;
- other salts, other orders of the signs, or other kinds of key;
- a code where one letter becomes several signs, or a later step that hides the salt;
- the sheet effect itself, which stands ([SHEET-RESULT.md](SHEET-RESULT.md)).

## How it was run

The plan was public in both copies of the project at commit `468008641f247201eaf00d5bbdc9419c1f1d2a9a`. Both were
checked at 09:10:05 UTC on 27 December 2026 and again at 09:20:07, and the run started at 09:20:08. It ran once, with
999 shuffles and the seed fixed in the plan.

One thing went wrong. The computer ran low on memory during the ten-minute wait, and the job was reported as stopped.
It had in fact kept going and finished. So these pages said "not run" for about five hours after it had run. We found
the finished result when we came to start it again, and did not run it a second time.

Test count: 1. The floor in [TESTS-LEDGER.md](TESTS-LEDGER.md) rises to at least about 5,483, and the run is row 348 in
[TRIED.csv](TRIED.csv).

## What comes next

The mild form needs its own plan and its own proof on made-up books. The ideas are in [ROUND18.md](ROUND18.md): swaps
between sheets that chain, one map of word endings for each sheet, and whether a sheet's habits come back far away.

## Files

- The run: [results/salt_real.json](results/salt_real.json) (SHA-256, a code that changes if the file changes:
  `f1cbfce43eab6dca26d985c1a3ec6caba3ac76a466129b567a510d855be200bd`) and
  [results/salt_real.out](results/salt_real.out).
- The checks before it: [results/salt_plan_live.txt](results/salt_plan_live.txt) and
  [results/salt_go.txt](results/salt_go.txt).
- The recount: [src/salt_recount.py](src/salt_recount.py), [results/salt_recount.json](results/salt_recount.json).
- The other seeds: [src/salt_seedcheck.py](src/salt_seedcheck.py),
  [results/salt_seedcheck.json](results/salt_seedcheck.json).

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Gatherings and sheets: René Zandbergen's quire description, https://www.voynich.nu/descr.html .
- Scribes: Lisa Fagin Davis, Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the
  transliteration.
- The two writing styles: Currier 1976, https://www.voynich.nu/extra/curr_main.html .

AI wrote and ran this, and no person has checked it.
