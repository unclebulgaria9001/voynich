# Round 23 result: the sums do not work for "one letter = a group of signs"

> **Note added 28 December 2026 (UTC), after an outside review ([REVIEW-2026-12-28.md](REVIEW-2026-12-28.md)).**
> The verdict stands by the rule fixed beforehand, but its reach is narrower than this page says. The plan allowed
> 5% for the tool's error. The plan's own "Limits" show that on text with about one sign a letter the tool counts
> about 13% low (Latin 4.88 against 5.60), and the manuscript came out in that low-grouping zone. With a 13%
> allowance the lower limit would be about 3.5, and the second Currier B sample (3.70) would be inside it. So:
> the result closes codes of about two or more signs a letter with the spaces as word breaks, which is plain
> division on a four-sign word. It does not close a code of mostly one sign a letter, where Currier B is near
> the edge. The samples were also only the first 2,000 words of each "language".


*Run once on 28 December 2026 at 04:56 UTC (27 December, US Eastern), by the plan published first in
[ROUND23-PLAN.md](ROUND23-PLAN.md). No solver, no language model, nothing read, no word given a meaning.*

## The verdict: nothing

The plan said "nothing" if the number of groups in a word was below 3.86 in all four manuscript samples. It was.

| Sample (1,000 words each) | Signs in a word | Groups in a word | Signs in a group |
|---|---|---|---|
| Manuscript, Currier A, words 1 to 1,000 | 4.04 | **3.04** | 1.33 |
| Manuscript, Currier A, words 1,001 to 2,000 | 3.87 | **3.00** | 1.29 |
| Manuscript, Currier B, words 1 to 1,000 | 4.12 | **3.26** | 1.26 |
| Manuscript, Currier B, words 1,001 to 2,000 | 4.54 | **3.70** | 1.23 |
| What a verbose cipher of real text gives (112 made-up ciphers) | 7.8 to 14.2 | 4.24 to 5.93 | 1.81 to 2.85 |
| The range fixed in the plan | | 3.86 to 7.00 | |

## What this means

The idea tested had three parts: the spaces are real word breaks; each letter of a hidden text is written as a
group of one to three signs; and the hidden text is ordinary writing in Latin, Italian, German, French, Hebrew,
Greek or Czech. Taken together, they do not fit. The manuscript's words are too short. A word of about four
signs cannot hold the four to six letters an average word needs if each letter costs about two signs.

The tool did not even find many groups to join: it left most signs standing alone (1.23 to 1.33 signs in a
group). Verbose ciphers of real text came out at 1.81 to 2.85.

This answers Round 22's "cannot tell" for this form of the idea, and it means the full solver run we were
preparing for it is not needed.

## What it does not rule out

As the plan said beforehand:

- Spaces that are not word breaks. If the true words are longer than the written ones, the sums change.
- A text written in heavy abbreviation.
- A code where a group stands for a syllable or a whole word, not a letter.
- A language with much shorter words than the seven.
- Signs that are not what our transliteration takes them to be.

## Things to be honest about

- **One sample came close.** The second Currier B sample scored 3.70 against a limit of 3.86. The limit includes
  a 5% allowance for the tool's error and starts from our shortest book (a Hebrew medical text, 4.06 letters a
  word). The verdict rule was "all four below", and all four were, but B is nearer the edge than A.
- **The texts with no meaning look the same as the manuscript here.** The copy-and-change fake gave 2.52 groups
  a word, the chain mimic 3.54, shuffled Currier A 3.21. This test does not separate the manuscript from them and
  was not meant to.
- **The two side figures agree with the verdict but were not needed for it.** Pair fill was 0.12 to 0.14 (made-up
  ciphers: 0.17 to 0.50) and next-group surprise 2.42 to 2.99 bits (made-up: 2.85 to 4.08).
- **The tool's limits apply.** It cannot find groups longer than three signs and assumes no group is the start
  of another. Longer groups would make the count lower still, not higher.
- **This is a simple point.** Much of it follows from word length alone, which has long been known to be short
  in this manuscript. What the round adds is the measured range for seven languages and four styles of code,
  fixed beforehand.

## The run

`src/attacks/sums_ms.py`, open pages only. Output: `results/round23_run.txt`. The run took 38 seconds. Tests
counted on the book: 4.

## What is next

The line "one letter = a group of signs, with the spaces as word breaks" is closed. The open versions are the
ones this round could not reach, and the first of them is whether the spaces are real word breaks. The tools
built this week (the grouping tool, the word-order mark, the books in fourteen languages and dialects) carry over.

AI wrote and ran this, and no person has checked it.
