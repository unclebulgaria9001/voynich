---
name: mystery-text-maker
description: Build a text-maker with no message that copies how a mystery text was put on the page, fit it on one half, publish a guess, then score it on the other half and finally once on the held-back part. Use last among the statistical steps, after structure and kind-of-text tests, because it is the dearest and it spends the held-back data.
---

# Mystery text: text-maker

## Purpose

If a simple procedure with nothing to say can make text that matches the mystery text on every hard measure, on
pages it never saw, then the text does not need a message to look the way it does. If no procedure gets there,
that is a finding too. Either way it is the strongest test this method has, and the one that uses up the
held-back part.

## What you need

- The structure findings (they are the maker's parts: page settings, how words are built, reuse, copying from the
  line above, the tie between neighbours, dressing at line and paragraph edges).
- The explore half (fitting), the check half (scoring), the held-back part (one final go).
- A list of **hard measures** chosen before fitting: numbers the maker is not fitted on and that were hard for
  earlier makers (in the Voynich project: the tie, the tie across line ends, words seen once, slot order, split
  words, the period finder, near copies).

## Steps

1. **Design the maker from the panel's or your own description, written down first.** Every part counted from the
   explore half, not hand-set. Template: `src/line_make.py` to `src/line_make4.py` (Voynich-specific parts).
2. **Fit only a few numbers** (rates of reuse, copying, tie strength) on the explore half, on quick measures that
   are not the hard ones. Same number of tries as any rival maker or cipher.
3. **Publish the guess**: how many hard measures it will hit on the check half, written and dated before the run.
4. **Score on the check half**, at least 20 seeds, with the mystery text's own page and line shape. A measure is
   hit when the text's number is inside the middle 95% of the maker's runs.
5. If it fails, you may build one new version from what failed, fitted on the explore half again. Each new version
   gets a new written guess. Do not reuse the check half to tune.
6. **The final go on the held-back part**: once, with the frozen maker:
   `any_loader.load(file, "heldback", reason="final test of maker vN, guess written on <date>")`. The request is
   logged. No second try.

## Pass marks and stop conditions

- Matches every hard measure on the check half and on the held-back part: verdict "a no-message maker can make
  text like this". This does **not** prove the text has no meaning (a cipher that restarts each line could look the
  same); say so.
- Misses: verdict "not explained by this maker"; list the misses. Stop building versions when two in a row do not
  improve the count; in the Voynich project version 2 (6 of 7) was never beaten by versions 3 and 4.
- Never fit on the hard measures. Never open the held-back part more than once per frozen maker.

## Common mistakes

- Comparing one maker run with the text: use the spread over many seeds.
- Letting the maker copy real words wholesale and calling the match a finding.
- Fitting on the check half by quietly trying versions until one passes.

## Ethics and safety

Keep the held-back part closed until the one final go and log it. Report every version's score, failures included.
A made text is never evidence of a meaning; never say "solved".
