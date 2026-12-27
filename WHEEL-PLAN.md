# Cribs on the wheels: the plan (round 17, families A to D)

**Update, 27 December 2026: the search has now been run once. The result is in [WHEEL-RESULT.md](WHEEL-RESULT.md). The
rest of this page is the plan as it stood before the run.**

## The answer first

This plan searches two open wheels for a simple code that would turn a known list of names into their labels. **It has not been run on the real labels.** It has only been proved on fake wheels.

**The proof is finished and the plan is frozen. The search waits for the owner's yes.** Both families pass. On fake wheels, family A (12 moon faces and 12 rim labels) found a planted code 40 times out of 40 at the reference setting, and family C (star wheels) 20 out of 20. False leads on wheels with no code stayed under 2 in 100. Family C failed its first proof and was changed; these are the numbers for the present design.

Families E and F (pictures and words) are in a separate plan, [PICWORD-PLAN.md](PICWORD-PLAN.md), with their own run script and go file. The round is described in [ROUND17.md](ROUND17.md).

## In short

- A crib is a guessed piece of the plain text. Here the guess comes from the picture: a wheel of 12 moon faces may name the 12 months or the 12 zodiac signs; a wheel of 29 or 24 stars may count days.
- Family A: folio 67 recto, right wheel (67r2 in the typed text), two rings of 12 labels each, against 24 lists of month or sign names in 13 languages, any start, either way round.
- Family C: folio 68 recto, two star wheels (68r1 with 29 labels, 68r2 with 24), against 25 lists of numbers, numeral signs or weekday names.
- Family B (zodiac pages) is dropped: it was already searched ([ZODIAC-RESULT.md](ZODIAC-RESULT.md), nothing). Family D (single-sign strings) is fixed at "cannot tell": the idea makes no fixed prediction.
- Two kinds of match are tried: a sign-for-letter code, and a pattern match that needs no code.
- The search tries 65,272 combinations in all: 9,216 for family A and 56,056 for family C.
- The chance test redoes the whole search on decoy labels taken from other label lines, matched for length, so the search pays for its own freedom.
- Four tests are counted for the whole round (A, C, E, F), with the Holm correction across them.
- A best match is a candidate to test on a wheel not used here, never a reading.

## The wheels (a text picture)

Folio 67 recto, right wheel, as typed. The numbers are ring positions, not readings.

```
                    rim 1
          rim 12   moon 1    rim 2
       rim 11  moon 12   moon 2   rim 3

     rim 10  moon 11  [centre]  moon 3  rim 4

       rim 9   moon 10   moon 4   rim 5
          rim 8    moon 9 .. 5   rim 6
                    rim 7

  outer ring (1): 12 red rim labels, 1 to 3 words each
  inner ring (2): 12 moon faces, each with a label of 1 to 3 words
  Where position 1 really is, and which way the rings run, is not known.
```

What is fixed from the typed text (structure only, no word):

| Label set | Page | Labels | Words in each label, in typed order |
|---|---|---|---|
| A, rim labels | 67r2 | 12 | 3, 3, 3, 2, 2, 1, 3, 1, 2, 3, 3, 2 |
| A, moon labels | 67r2 | 12 | 1, 1, 2, 1, 2, 2, 3, 1, 1, 1, 1, 1 |
| C, 29-star wheel | 68r1 | 29 | 1 each |
| C, 24-star wheel | 68r2 | 24 | 1 each, but one label has 2 |

We do not know where each ring starts or which way it runs. So every start and both directions are tried, and that freedom is paid for in the chance test.

## The families

### Family A: twelve labels, twelve names (searched)

Are the rim labels, or the moon labels, of folio 67 recto's right wheel the 12 months or the 12 zodiac signs in order, under one of the codes below?

What is new compared with earlier tests: [ZODIAC-PLAN.md](ZODIAC-PLAN.md) looked for one sign, month or planet name on each of the six open zodiac pages (folios 70 to 73), under one shared code. It found nothing. Family A uses a different page (folio 67), whole ordered rings of 12 rather than one name per page, the ring order as extra evidence, both the rim and the moon labels, and five more languages (Venetian, Greek, Arabic, Hebrew and Czech month lists, and Greek and Czech sign lists). Where ZODIAC already had a list, its exact spellings are reused.

### Family B: zodiac pages (dropped)

Do the zodiac pages' labels hold the page's month or sign name, or count its figures? This is already answered for the open pages: [ZODIAC-RESULT.md](ZODIAC-RESULT.md) tested sign, month and planet names in eight languages under one letter-for-sign code (48 tests, nothing), and [CYCLES.md](CYCLES.md) tests C and F tested day counts on the same pages (nothing). The part not yet tested would need the order of the labels round each ring, and the typed text does not give it reliably. **Family B is not run**, and counts as no test.

### Family C: a run of numbers or weekdays (searched)

Are the labels of folio 68 recto's two star wheels a run of numbers (1 to 29, 1 to 24), numeral signs (Roman, Greek or Hebrew letters used as numbers, or written digits), or weekday names going round?

What is new: [NUMBERS.md](NUMBERS.md) asked whether the whole text behaves like numbers written in signs, and found it is far from Roman numerals. It never looked at these two wheels or at runs in ring order. No earlier test targeted folio 68.

The first design also had a score for neighbouring labels being alike, as twenty-one and twenty-two are. It was dropped after the first proof (see below).

### Family D: strings of single signs (cannot tell)

Folio 57 verso has a ring of single signs repeated (68 items, 18 different signs), and folios 66 recto, 75 verso and 76 recto have columns of single signs. One idea is that such a ring is an alphabet in order. But an alphabet's order makes no fixed prediction about the text: in our Latin, Italian and German comparison texts, how early a letter comes in the alphabet is only a loose guide to how common it is (rank correlations 0.06 to 0.53, `results/wheel_alphabet.json`). The ring also holds 4 rare-sign codes, and 75 verso and 76 recto have only 6 and 9 items. **Family D is fixed at "cannot tell"** and counts as no test.

## The lists and their sources

All lists are frozen in `data/wheels/lists.json`, with a source for each. Names are written in lower case, accents off, j as i, v as u, spaces and hyphens removed. Numeral lists are kept as written.

| Family | Lists | Languages |
|---|---|---|
| A, months | 13 | Latin, Italian, Venetian, German, French, Occitan (with the later hand's month forms on the zodiac pages), Catalan, Spanish, Greek, Hebrew, Arabic (from Syriac), Arabic (lunar), Czech |
| A, zodiac signs | 11 | Latin, Italian, German, French, Occitan, Catalan, Spanish, Greek, Hebrew, Arabic, Czech |
| C, numbers 1 to 29 | 10 | Latin, Italian, German, French, Catalan, Spanish, Greek, Hebrew, Arabic, Czech |
| C, numeral signs | 4 | Roman, written digits, Greek letters as numbers, Hebrew letters as numbers |
| C, weekdays | 11 | Latin, Italian, German, French, Occitan, Catalan, Spanish, Greek, Hebrew, Arabic, Czech |

Sources (all checked on 27 December 2026 unless marked):

- This project's zodiac lists of 26 December 2026, `src/zodiac_cribs.py` ([ZODIAC-PLAN.md](ZODIAC-PLAN.md)), reused wherever the language was already covered.
- The later hand's month names on the zodiac pages, as summarised at https://www.voynich.nu/q10/index.html , https://www.voynich.nu/q11/index.html and https://www.voynich.nu/q12/index.html
- https://en.wikipedia.org/wiki/Latin_numerals , https://en.wikipedia.org/wiki/Roman_numerals , https://en.wikipedia.org/wiki/Greek_numerals , https://en.wikipedia.org/wiki/Hebrew_numerals
- https://en.wikipedia.org/wiki/Hebrew_calendar , https://en.wikipedia.org/wiki/Islamic_calendar , https://en.wikipedia.org/wiki/Assyrian_calendar , https://en.wikipedia.org/wiki/Month (Czech months)
- https://en.wikipedia.org/wiki/Names_of_the_days_of_the_week (Latin and Occitan weekdays checked)
- https://en.wiktionary.org/wiki/Appendix:Zodiac (Czech and Greek signs)
- Not checked line by line against a source (general knowledge, marked "general" in the file): the Venetian and Greek month lists, the Catalan sign list in part, the numbers in languages other than Latin, written digits, and the weekday lists other than Latin and Occitan. I'm not sure every one of those spellings is right; a wrong spelling only weakens the test.

## The kinds of code tried (mapping types)

1. Sign-for-letter code (T1). Each sign stands for one letter, the same everywhere on the wheel. The score is the largest number of labels that can all be matched to their list names under one shared code (equal length and the same pattern of repeated signs and letters), plus a tiny bonus for the number of signs fixed.
2. Pattern form (T2), no code needed. Do labels whose names start with the same letter start with the same sign? The same for last letters, and do longer names get longer labels? The score is the average of those three agreements.
Each label is read two ways: its words joined, or its first word only (only where a set has a label of more than one word). Signs are counted two ways: as the typed text splits them, or with runs like iin and ir counted as one sign.

Each list is tried at every start and in both directions. Weekday lists on a ring longer than 7 can also start on any day.

## The statistics and the chance tests

For each family, each code gives its best score over the whole search. Each best score is turned into a chance value, and the family's score is the smallest of them (min-p). That is judged against the decoys' own smallest values, so trying several codes is paid for.

- Null 1, decoy labels (the main chance test): the same number of label lines, drawn from other open label lines (590 lines on 34 pages), matched to the real labels for number of words and length in signs. The target pages and the two reserved wheels are never used as decoys. The whole search is redone on each decoy set: 2,000 sets in the real run.
- Null 2, order shuffle (a check): the real labels in a shuffled order round the ring, 1,000 times. A real code in ring order should beat its own shuffles. A lead needs this check at 0.05 or less too.

## Total search size and counted tests

| Family | Sign-for-letter code | Pattern form | In all |
|---|---|---|---|
| A | 4,608 | 4,608 | 9,216 |
| C | 28,028 | 28,028 | 56,056 |
| Both | 32,636 | 32,636 | 65,272 |

Counted tests: four for the whole of round 17 (A, C, E and F), corrected together by the Holm method (the smallest chance value must be at most 0.05 / 4 = 0.0125, the next at most 0.05 / 3, and so on). B and D count as no test. A family that is not run enters the correction at p = 1, which only makes the others stricter.

## Pass marks

- A family is run only if its power at the reference setting (see below) is at least 0.6, **and** it gives false leads at most 5% of the time on decoy labels and on runs of similar labels from one page. Otherwise it is fixed at "cannot tell". The 5% limit was added after the first proof and before the second.
- Lead: the family passes its Holm step, and its order-shuffle check is at most 0.05.
- Nothing: it does not pass, and the run could be done.
- Cannot tell: the family is not run, or it passes Holm but fails the check.

## The planted proof: power and false alarms

Fake wheels copy the real structure: same number of labels, same words per label, same lengths. Their labels are decoy lines from other pages. In a planted case, one label set's first words are overwritten by a list from the frozen file, put through a known code, at a random start and direction, with copying noise at the rates measured in [ZODIAC-RESULT.md](ZODIAC-RESULT.md) (1.3% of signs changed, 3.9% of words gain or lose a sign). No real target label is read.

The reference setting is "sub_ref": a sign-for-letter code, a list picked at random, copying noise, and one label replaced by an unrelated word.

### Power, family A

How often a planted code came out as a lead:

| Fake case | Found |
|---|---|
| Clean code, no errors | 40 of 40 |
| Copying noise | 40 of 40 |
| Reference: copying noise and one label wrong | 40 of 40 |
| One wrong sign in a quarter of the labels | 40 of 40 |
| One wrong sign in half of them | 40 of 40 |
| One wrong sign in three quarters of them | 40 of 40 |
| Copying noise, two neighbours swapped | 40 of 40 |
| Reference, with runs like iin as one sign | 40 of 40 |
| Only first and last letters coded | 40 of 40 |
| Two signs for each letter | 39 of 40 |
| English names, not on our lists | 40 of 40 |

The last row matters. A list we never search for is still found, because English month names look like their Latin and French cousins. So a lead would point to a kind of list, not to a language.

### Power, family C

Every planted case came out as a lead: 20 of 20 in each of 14 settings. They are the 11 settings in the table above, plus the reference setting with only Roman numerals, only Latin numbers and only Latin weekdays.

Twenty cases a setting is few. A true rate of about 86 in 100 could still give 20 out of 20.

### False alarms, present design

| Fake wheel with no code in it | Family A | Family C |
|---|---|---|
| Decoy labels | 5 of 480 | 5 of 300 |
| Run of labels from any one page | 0 of 320 | not run again (60 of 200 in the first design) |
| Run of labels from one page, similar length | 0 of 200 | 2 of 200 |

The similar-length check is thinner than 200 cases sounds. For family A's rim labels, only two such runs exist, both on folio 70v1, so the same two came up again and again. For the moon labels there are 21 pages to draw on, and for the star wheels 4 or 5.

In family A the test is also cautious on these runs: ordinary labels from one page fit worse than mixed decoys do. That makes false leads rarer, and it means a small p would be more surprising than it looks.

In family C, runs of similar labels get a decoy chance value of 0.05 or less 16.5% of the time, about three times too often. The order-shuffle check is what stops them becoming leads, so that check must never be dropped.

### The first proof of family C failed

In the first design, runs of ordinary labels from one other page came out as a lead 60 times in 200, with no code in them. Two causes were found:

- The neighbour score reacts to neighbouring labels being alike, which happens in this book anyway. It was dropped.
- On pages with very short labels, such as the column of single signs on folio 66 recto, the sign-for-letter score is far too easy to reach. The real star wheels have longer labels, so the new control uses runs whose mean length is within 1.5 signs of theirs. **It is not a test of short labels.**

The design was changed after seeing these fake results. No real target label had been scored. The first proof is kept in `results/wheel_v1/`.

### A list in the wrong order

A coded list whose names were put round the ring in random order passed the decoy test 39 times in 40 for each family. The order check cut that to 2 leads in 40 for family A and 3 in 40 for family C. So a lead rests on the order check as well as on the decoys.

## Limits

- Only these codes are tried. A code where one letter becomes a group of signs, a word code, or a code book would not be found.
- Only these lists, spellings and languages are tried.
- The labels on folio 67 recto may not be names at all, or may not be in ring order.
- Decoys are mixed from many pages, but the real labels come from one page and may be alike for that reason alone. That makes the decoy test too easy to pass for family C.
- The control with similar labels draws on only a few pages with enough labels (24 or 29), so its cases are not independent.
- Planted fakes only show what the test could see if a simple code were there.

## What a lead or a nothing would mean

A lead would mean that one of these lists fits the ring better than decoy labels and better than its own shuffled order, beyond what the size of the search explains. It would not mean that the labels are months, signs or numbers, and it would not give any sign a sound or a meaning. The best-scoring match would be written down as a candidate to test.

**A lead must next be checked on a wheel not used here**: folio 67 recto's left wheel or folio 67 verso (both kept out of this round on purpose), or a held-back wheel only with the owner's yes. No forecast is written for that check.

Nothing would rule out only what the proof shows the test can see: a simple sign-for-letter code or a clear pattern, on one of these lists, with light copying noise. It would not rule out other codes, other lists or other languages.

## Why this is not a decipherment

No word is given a meaning, a sound or a translation, whatever the result. The real run saves scores, chance values and the identity of the best match (list name, start, direction), and never writes a label word or a sign-for-letter table.

## Overlaps with earlier work

- [ZODIAC-PLAN.md](ZODIAC-PLAN.md) and [ZODIAC-RESULT.md](ZODIAC-RESULT.md): names on the zodiac pages under one code (nothing). Same idea on different pages; lists reused.
- [CYCLES.md](CYCLES.md): day counts and running counts on the zodiac pages (nothing).
- [CRIB-PLAN.md](CRIB-PLAN.md) and [CRIB-RESULT.md](CRIB-RESULT.md), round 12: plant names on the herbal pages (nothing). Same family of methods (repeat shape, length), different pages and lists.
- [NUMBERS.md](NUMBERS.md): the text as a whole is far from Roman numerals. Family C asks about two wheels only.
- Relay leads 8, 21, 25 and 26 in `results/relay/NOTES.md` (wheel and label counts).

## How to run it (only after the owner says yes)

```
cd C:/projects/voynich
python -I src/wheel_real.py --part A
python -I src/wheel_real.py --part C
```

It refuses unless `results/wheel_go.txt` exists, refuses if `results/wheel_real.json` already exists, refuses if a part has already been run, and refuses if any of these files differ from their fingerprints (SHA-256) in `results/wheel_plan.json`:

| File | SHA-256 |
|---|---|
| `src/wheel_real.py` | `a0377ff66f67e784a8536d2c9bd9a4c48193b38a99124e93d4c6d269f67d0afb` |
| `src/wheel_core.py` | `cc5ba77c736796c39b16981fbf9b761cf8c1a02772fa1001e65409ecc6cc93b4` |
| `src/wheel_structure.py` | `5f5d47045d616bbe37cb5b5e998612be2ffc463dafef892da436ff4a00b8ed93` |
| `src/loader.py` | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `data/wheels/lists.json` | `25d583448fd457f4347642ba40d6ef1a6a10250794c71761bcbebf518967bfd9` |
| `results/wheel_planted.json` | `fb02617a9e8710ef74a312bc8324e93ed28abad51920433f869b2da5efc6a4ba` |

The refusal was checked: with no go file it stopped before loading any page. The proof used 34 open pages' labels as decoys and never read a label from the wheels under test.

To rebuild the proof: `python -I src/wheel_structure.py`, the proof cells (`python -I src/wheel_plant.py ...`), `python -I src/wheel_planted_summary.py`, then `python -I src/wheel_plan.py`.

## Sources and credit

- Typed text of the manuscript: the transliteration files described at https://www.voynich.nu/transcr.html
- The manuscript: Beinecke Rare Book and Manuscript Library, Yale University, MS 408, https://collections.library.yale.edu/catalog/2002046
- Name lists: the sources listed above and in `data/wheels/lists.json`.

AI wrote and ran this, and no person has checked it.
