# Round 17: has anyone seen a key, and can anything be brute-forced?

**Nothing has been searched on the real labels or pages.** Here is where the six families (groups of tests) stand.

- The two picture-and-word questions (families E and F) are finished, and both are "cannot tell". That was fixed at the planning stage ([PICWORD-PLAN.md](PICWORD-PLAN.md)).
- The two wheel searches (families A and C) have now passed their proof on fake wheels, and the plan is frozen ([WHEEL-PLAN.md](WHEEL-PLAN.md)). Family C failed its first proof and was redesigned. Neither has been run: that waits for the owner's yes.
- Family B was dropped, because earlier tests already covered it.
- Family D is "cannot tell", because the idea makes no fixed prediction to test.

## The idea

A reader of the project asked two plain questions. Has anyone ever seen a key to the writing? And if not, could a computer simply try everything?

Nobody has a key. But in a few places a picture lets us guess what the words beside it ought to be. Code-breakers call such a guess a crib (a guessed piece of the plain text). Where there is a crib, a small search that tries every possibility is fair, as long as it is planned first and pays for its own freedom.

The same reader then asked about pictures and words more widely: does a page with a moon or a star drawn on it carry a word for it, and do pages with alike pictures share words? Those questions are planned here too.

The round is split into two plans, both published before anything is run. Each plan has its own run script and its own go file (the file that, once the owner says yes, allows the one real run):

| Plan | Families (groups of tests) | Run script | Go file |
|---|---|---|---|
| [WHEEL-PLAN.md](WHEEL-PLAN.md) | A to D: cribs on the wheels | `src/wheel_real.py` (not run) | `results/wheel_go.txt` (not made) |
| [PICWORD-PLAN.md](PICWORD-PLAN.md) | E and F: pictures and words | `src/picword_real.py` (not run) | Not made; not needed |

## What is searched

| Family | Question | Searched? |
|---|---|---|
| A | Folio 67 recto, right wheel: are its two rings of 12 labels the 12 months or 12 zodiac signs in order, under some simple code? | Not yet. On fake wheels the test found a planted code 40 times in 40, with no more than 1 false lead in 100 |
| B | Zodiac pages: do the labels or rings hold the page's month or sign name, or count the figures? | No. Already searched by an earlier test ([ZODIAC-RESULT.md](ZODIAC-RESULT.md): nothing) and by the day-count tests ([CYCLES.md](CYCLES.md): nothing) |
| C | Folio 68 recto, two star wheels (29 and 24 labels): are the labels a run of numbers or of weekday names? | Not yet. The first design failed its proof: it gave 60 false leads in 200 on ordinary runs of labels with no code in them. It was redesigned. The new design found a planted code 20 times in 20, with under 2 false leads in 100 |
| D | Strings and columns of single signs (folios 57 verso, 66 recto, 75 verso, 76 recto): an ordered alphabet or a run of numerals? | No: "cannot tell". The idea makes no fixed prediction we could test |
| E | A drawn thing has a word: is there a word on all pages showing stars (or moons, suns, women in water, jars) and rare elsewhere? | No: "cannot tell". On the open pages the thing cannot be told apart from the sheet, section or scribe |
| F | Similar pictures, shared words: do plant pages whose plants are alike share more words, comparing only pages on different sheets? | No: "cannot tell". On fake pages the test found a planted link only 4 times in 100 at the reference strength, under the bar of 60 |

## What is not being searched

- No word is given a meaning, a sound or a translation, whatever the result. A best match, if one ever turns up, is a candidate to test elsewhere, never a reading.
- The held-back leaves are not used. Folios 69 and 72 hold wheels and zodiac panels, and they stay out.
- Two open wheels with 12 labels (folio 67 recto, left wheel, and folio 67 verso, the sun wheel) are kept out of this round on purpose, so a "lead" can be checked next on a wheel not used here.
- Codes where one letter becomes a group of signs, word codes and code books are not searched. Neither are other spellings or languages than the fixed lists.

## Rules

- Everything is fixed before any real label or page is scored: the lists of names (with a source for each spelling), the codes allowed, the score, the chance test and the pass marks.
- The chance test repeats the whole search on decoys, so the search's own freedom is paid for.
- Four tests are counted for the whole round (A, C, E and F), with the Holm correction (a standard way of making each test stricter when several are run) across them. A family that cannot be run counts as a failed test, which only makes the others stricter.
- Each run happens once, only after the owner's yes, and refuses to run a second time.
- Verdicts are only "lead", "nothing" or "cannot tell".

## Results

| Family | Result |
|---|---|
| A, twelve labels on folio 67 recto | Not run; proof passed, waiting for a yes |
| B, zodiac pages | Dropped; already tested |
| C, star wheels on folio 68 recto | Not run; second proof passed, waiting for a yes |
| D, strings of single signs | Cannot tell, fixed at the planning stage |
| E, a drawn thing has a word | Cannot tell, fixed at the planning stage |
| F, similar pictures, shared words | Cannot tell, fixed at the planning stage |

"Cannot tell" is not "nothing". It means the open pages, or the test, could not have answered the question either way.

AI wrote this, and no person has checked it.
