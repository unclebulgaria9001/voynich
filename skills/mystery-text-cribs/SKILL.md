---
name: mystery-text-cribs
description: Try known words (cribs) on a mystery text - picture labels, names, numbers, a bilingual passage - but first test whether labels behave like names at all, and always score any proposed reading against wrong pairings. Use only when the text has pictures, labels or likely names, after the structure step.
---

# Mystery text: cribs

## Purpose

A crib is a known word that unlocks a script, the way royal names helped read Egyptian hieroglyphs. Cribs are the
one route that can give meaning, and also the easiest place to fool yourself, because a person can always find a
fit. This skill makes the route a test.

## What you need

Labels or candidate names tied to places in the text (a `@label` line on a page with a `picture=` label), and a
written list of the candidate words **before** looking for them.

## Steps

1. **Gate: do labels behave like names?** A label word should turn up in its own picture section's running text
   more than in a random section's. Null: shuffle labels between sections. Template: `src/labelref_run.py`.
   If labels do not refer, stop the crib route and say so (the Voynich labels did not).
2. **Write the crib rule as a program** before running: which label is paired with which candidate word, which
   signs give which sounds, what freedom the reader has (dropped vowels, swapped letters). If a person must choose
   between readings, it is not a rule.
3. **Score against wrong pairings.** Run the same rule with the labels paired to the wrong pictures (all
   permutations, or at least 1,000 random ones). The real pairing must beat at least 99% of them.
4. Build the key on the explore half, score it on the check half.

## Pass marks and stop conditions

- Gate failed: STOP the crib route, verdict "labels do not behave like names".
- A reading passes only if it beats 99% of wrong pairings on the check half, and gives the same sign values in at
  least three sections without changing the rule. Then one go on the held-back part. No second try.

## Common mistakes

- Choosing which labels to use after seeing which ones fit.
- Allowing anagrams, dropped letters and "abbreviations": each freedom must also be given to the wrong pairings.

## Ethics and safety

Never publish a "reading" that has not passed the wrong-pairing test; never say "solved". Respect image licences.
Keep the held-back part closed until the one final go.
