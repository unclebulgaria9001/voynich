---
name: mystery-text-blind-reading
description: Give real and machine-made passages of a mystery text to several AI models blind, re-lettered with a secret key, after a qualifying round, and turn what they notice into claims that a program then counts. Use at a decision point to find what a text-maker still gets wrong, or to find new patterns worth testing - not as evidence on its own. Costs money.
---

# Mystery text: blind reading

## Purpose

AI readers are good at noticing patterns and bad at proving them. Used blind, they point at differences between
the real text and a made one; a program then counts each claim. Their verdicts are opinions, not measurements.

## What you need

- Real passages from the explore half only, and passages from your text-maker (or a scrambled copy) in exactly the
  same page and line shape.
- A budget (the Voynich runs cost about one to a few US dollars per round of eight readers) and the user's yes to
  spend it.
- A way to ask models that the user has set up. **This skill does not include one**; the Voynich project's
  `src/blind_ask.py` and `src/read2_ask.py` use the `claude` command and OpenRouter with a key from the user's vault.

## Steps

1. **Qualifying round first, small.** Can the readers tell a shelf text under a sign swap from the same text
   shuffled, at this passage length? If they cannot (the Voynich first run failed this), stop: longer passages or
   another task are needed. Templates: `src/blind_make.py`, `src/blind_score.py`.
2. **Re-letter every item** with a secret key (each sign swapped for a letter), so readers cannot match it to a
   published transcription. Seal the key and which item is real until scoring.
3. **Ask each reader separately**, no tools, no code: "list differences a program could count; then say which is
   the original". Alternate which comes first.
4. **Count every claim** on the real text and on at least 20 maker runs with other seeds. A claim holds only if the
   real text is outside the maker's range. Template: `src/read2_count.py`.
5. Feed the claims that hold into the next maker version or structure test.

## Pass marks and stop conditions

- Qualifying round: at least 70% right, or the run says nothing about the text. Stop.
- "Readers could not tell" is a weak result: say how many readers and items. In the Voynich project 4 of 8 picked
  right, and the useful output was 18 counted claims, not the vote.

## Common mistakes

- Reading the readers' verdicts as evidence about meaning.
- Giving a reader the real transcription's letters (it may know them).
- Using the check half or held-back pages as reading material.

## Ethics and safety

Only send text you have the right to share with an outside service; check the licence and the service's terms.
Never send personal information. Keep keys out of files and logs. Keep the held-back part closed. Report failed
runs. No meanings, never say "solved".
