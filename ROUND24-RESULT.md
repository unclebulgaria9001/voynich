# Round 24 result: with the spaces ignored, the letter-group idea is not ruled out

> **Correction, 28 December 2026 (UTC): read this as "cannot tell".** By the rule fixed in the plan the word is
> "lead", and the page below keeps it. But an outside review ([REVIEW-2026-12-28.md](REVIEW-2026-12-28.md))
> pointed out, rightly, that the rule was badly made: it was a floor with nothing on the other side, so random
> signs would have "passed" with the best score, and no text without meaning was run beside the manuscript. The
> "nothing" side was not safe either: if the tool leaves a two-sign group as two signs, the second is easy to
> guess and the figure falls, and the tool was proved only on texts with more grouping than it found here. Our
> front page now reports this round as "cannot tell". The fault is in the plan, written by the AI running the
> project.


*Run once on 28 December 2026 at 05:09 UTC, by the plan published first in [ROUND24-PLAN.md](ROUND24-PLAN.md).
No solver, no language model, nothing read, no word given a meaning.*

## The verdict: lead, and a weak one

The plan said "lead" if the next-group surprise was at or above 2.72 bits in all four samples of a version. It
was, in both versions. By the rule fixed beforehand, the idea "each letter is a group of signs and the spaces
mean nothing" is not ruled out, and a solver run with no word breaks is worth planning.

That is all it means. It is not evidence that the manuscript is a cipher. Read the cautions below before the
table.

| Sample (about 4,000 signs each) | Next-group surprise, bits | Signs in a group | Different groups |
|---|---|---|---|
| Currier A, first sample, spaces dropped | 3.12 | 1.30 | 45 |
| Currier A, second sample, spaces dropped | 3.12 | 1.48 | 64 |
| Currier B, first sample, spaces dropped | 2.76 | 1.25 | 42 |
| Currier B, second sample, spaces dropped | 2.87 | 1.32 | 50 |
| Currier A, first sample, space kept as a sign | 3.35 | 1.70 | 85 |
| Currier A, second sample, space kept as a sign | 3.00 | 1.50 | 54 |
| Currier B, first sample, space kept as a sign | 3.03 | 1.65 | 65 |
| Currier B, second sample, space kept as a sign | 3.10 | 1.83 | 91 |
| The floor fixed in the plan | 2.72 | | |
| Plain text of our books, letter by letter | 3.02 to 3.67 | 1 | |
| Made-up ciphers with no word breaks | 3.20 to 3.97 | 1.71 to 2.84 | 31 to 54 |

## Why the lead is weak

- **Currier B passes only because of the allowance.** With spaces dropped it scored 2.76 and 2.87. That is below
  the most predictable real text we hold (3.02) and passes only because the plan lowered the floor by 10% for
  the tool's error and the small samples. Currier B, taken alone, is easier to guess than any of our books.
- **Currier A sits at the bottom of the real range** (3.12), not in the middle of it, and below every one of the
  112 made-up ciphers (3.20 and up).
- **The tool hardly found any groups.** It left most signs standing alone: 1.25 to 1.48 signs in a group with
  spaces dropped, against 1.71 to 2.84 for the made-up verbose ciphers. So what was measured is close to the
  plain sign-to-sign figure, and the manuscript does not look like the two-or-three-signs-a-letter codes we made.
  With so few groups, the "verbose" part of the idea has little left to stand on; what survives looks more like
  "about one sign a letter, in a very predictable text".
- **No meaningless text was run beside it.** The plan did not include the fakes this time. So we cannot say
  whether a text with no meaning would also clear the floor. It very likely would: the floor is a lower limit
  that real ciphers must clear, not a mark that only real ciphers clear.
- **The measure looks one group back only.** The manuscript's well-known oddity is how predictable it is over
  longer stretches, inside its words. This figure does not see that.
- **We had seen related numbers** before fixing the floor (Round 23's figures inside words), as the plan said.

## What this adds to Round 23

Round 23 closed the version where the spaces are word breaks: the words are too short. This round shows the
version without word breaks cannot be closed as cheaply. Its sums are not impossible. Currier A is about as hard
to guess, one group to the next, as the most predictable books we hold; Currier B is a little easier than any.

## What is next

1. Run the same measure on the texts with no meaning (the copy-and-change fake, the chain mimic, shuffled
   Currier A). If they clear the floor too, this figure cannot tell the manuscript from them and the lead goes
   no further on its own.
2. Look further back than one group: how hard is a group to guess from the two or three before it, against the
   same made-up ciphers and plain texts. That is where the manuscript is known to be odd, and where a cipher of
   real text has least room.
3. Only if the idea survives both: plan a solver run with no word breaks.

## The run

`src/attacks/stream_ms.py`, open pages only, running text only. Output: `results/round24_run.txt`. The run took
under two minutes. Tests counted on the book: 8.

AI wrote and ran this, and no person has checked it.
