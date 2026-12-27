# Round 17: has anyone seen a key, and can anything be brute-forced?

**Being planned, not run.** The two plans are being finished and proved on fake pages; they will be published here before anything is run, and the links to them below will work from then. Nothing has been searched on the real labels or pages. Results: not run yet.

## The idea

A reader of the project asked two plain questions. Has anyone ever seen a key to the writing? And if not, could a computer simply try everything?

Nobody has a key. But in a few places a picture lets us guess what the words beside it ought to be. Code-breakers call such a guess a crib (a guessed piece of the plain text). Where there is a crib, a small search that tries every possibility is fair, as long as it is planned first and pays for its own freedom.

The same reader then asked about pictures and words more widely: does a page with a moon or a star drawn on it carry a word for it, and do pages with alike pictures share words? Those questions are planned here too.

The round is split into two plans, each with its own run script and its own go file (the file that, once the owner says yes, allows the one real run):

| Plan | Families (groups of tests) | Run script | Go file |
|---|---|---|---|
| [WHEEL-PLAN.md](WHEEL-PLAN.md) | A to D: cribs on the wheels | `src/wheel_real.py` | `results/wheel_go.txt` |
| [PICWORD-PLAN.md](PICWORD-PLAN.md) | E and F: pictures and words | `src/picword_real.py` | `results/picword_go.txt` |

## What is searched

| Family | Question | Searched? |
|---|---|---|
| A | Folio 67 recto, right wheel: are its two rings of 12 labels the 12 months or 12 zodiac signs in order, under some simple code? | Yes, if the proof says it can see it |
| B | Zodiac pages: do the labels or rings hold the page's month or sign name, or count the figures? | No. Already searched by an earlier test ([ZODIAC-RESULT.md](ZODIAC-RESULT.md): nothing) and by the day-count tests ([CYCLES.md](CYCLES.md): nothing) |
| C | Folio 68 recto, two star wheels (29 and 24 labels): are the labels a run of numbers or of weekday names? | Yes, if the proof says it can see it |
| D | Strings and columns of single signs (folios 57 verso, 66 recto, 75 verso, 76 recto): an ordered alphabet or a run of numerals? | No. The idea makes no fixed prediction we could test |
| E | A drawn thing has a word: is there a word on all pages showing stars (or moons, suns, women in water, jars) and rare elsewhere? | No. On the open pages the thing cannot be told apart from the sheet, section or scribe |
| F | Similar pictures, shared words: do plant pages whose plants are alike share more words, comparing only pages on different sheets? | Yes, if the proof says it can see it |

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

Not run yet.

AI wrote this, and no person has checked it.
