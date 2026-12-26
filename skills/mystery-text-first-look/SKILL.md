---
name: mystery-text-first-look
description: Run the quick exits on a mystery text - is it random, a plain language, a simple one-for-one substitution (try to solve it), or letters moved inside words - and, if none fits, the frozen basic measures against a shelf of comparison texts. Use right after mystery-text-intake; it often ends the whole study in minutes.
---

# Mystery text: first look

## Purpose

Many mystery texts break at once: a plain language in an odd alphabet, a simple substitution, or random filler.
This step finds those in a few seconds to a few minutes and stops with a clear verdict, so nothing dearer is run
for nothing. If none fits, it writes down the basic numbers every later step compares against.

## What you need

- The text after `mystery-text-intake` (a split file exists in `data/any/`).
- The shelf of comparison languages: `data/compare/*.train.txt` (Latin, Italian, German, Hebrew, Finnish). For a
  text likely in another language, add that language's text as `<name>.train.txt` (public domain or open licence
  only) and add its name to `SHELF` in `src/any_first_look.py`.

## Steps

1. Run it on the explore half (the check half is for confirming claims later):
   `python -I src/any_first_look.py <file> --which explore [--signs sep:-|list:<file>]`
   Seconds for the exits; under a minute with the measures. Output: `results/any_<name>.json`.
2. Read the verdict. The checks run in this order and the first that passes ends the run:

   | Check | How | Verdict when it passes |
   |---|---|---|
   | 1. Random | Order information between neighbouring signs, minus sign-shuffled copies, against a quarter of the least ordered shelf language | **random or near-random**: STOP |
   | 2. Plain language | Share of words (3+ signs) found in a shelf word list; mark 50% | **plain language (<language>)**: STOP |
   | 3. Simple substitution | Hill-climbing solver maps each sign to a letter, scored on letter triples of each shelf language; the same solver on sign-shuffled text is the null; mark 50% of words found and 30 points above the null | **simple substitution: the solver reads it back**: STOP |
   | 4. Letters moved inside words | Words with letters sorted, against sorted shelf words; mark 50% | **transposition inside words**: STOP |
   | none | | **no early exit**: go on |

3. If it stopped, **check the verdict a second way before reporting it**: read 20 solved lines yourself; for a
   substitution, run it once more with another seed. For "random", look at whether words repeat (word salad from a
   fixed list is not random at sign level, and would not stop here).
4. If it did not stop, read the pointers in the output for the next step:
   - "partly read": many words found but under 50%. Get a bigger word list of that language and run again before
     going on. (The shelf lists come from one book each.)
   - sign count: about 20-35 signs looks like an alphabet; 36-100 a syllabary; over 100 word signs. Letter-cipher
     tests in step 3 only make sense for the first.
   - index of coincidence ("times flat"): near 1 with order present points to a cipher that changes key
     (polyalphabetic): run the period tests in `mystery-text-cipher-tests`.
   - h2 (unsureness about the next sign) far below every shelf language points to signs that spell one letter with
     several signs (a verbose cipher) or to a made-up system.
   - letter counts that match a language while words do not read: a whole-text transposition.
5. The ten frozen measures (M1-M10, see PLAN.md step 1 in the Voynich project) are in `measures`. Compare them with
   the same measures on shelf texts cut to the same shape before saying "unlike any language".

## Pass marks and stop conditions

Fixed in the code before any smoke test: random below 25% of the least ordered shelf language; plain or solved at
50% of words found; solver at least 30 points above its shuffled-sign null. Do not change them for one text; if you
must, write the new mark in the plan first and say so.

## What to write down

The verdict line, the JSON file, the solved key if any, the seed, which shelf languages were tried. A row in
`TRIED.csv` for each language the solver tried.

## Common mistakes

- Calling a text "not a language" because it failed the word list of one book. Unknown languages, and old spellings,
  fail word lists. Only a positive verdict here is strong; "no early exit" is not a negative verdict.
- Trusting the solver without the null. With many signs mapped to few letters it finds some words in anything
  (the Voynich pages reached 19% in Hebrew against a 1.5% null; short words make it easy).
- Running the solver on a syllabary or word-sign script. It is skipped above 80 signs for that reason.
- Forgetting that a simple substitution has exactly the same frozen measures as its plain text. The measures cannot
  tell them apart; only solving can.

## Ethics and safety

If the text reads, the job is done: report the verdict, not a translation of someone else's protected text. Respect
each source's licence, keep the held-back part closed, report failures. Never say "solved": say "reads back
under a simple substitution, checked by eye on 20 lines", which is what was shown.
