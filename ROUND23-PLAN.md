# Round 23 plan: do the sums work for "one letter = a group of signs"?

*Written 27 December 2026 (US Eastern), before the run. The pass ranges below are fixed. The run happens once,
after this page is public.*

## The question

Round 22 asked whether each letter of a hidden text is written as a group of signs (a "verbose cipher"), and
ended in "cannot tell". Before trying again with a solver, two models on our review panel pointed out a cheaper
check ([PANEL-ROUND14.md](PANEL-ROUND14.md)): a manuscript word is about five signs long. If a letter takes one
to three signs, a five-sign word is only two or three letters, and no language we are considering has words that
short on average.

So: cut the manuscript's words into groups with our dictionary tool, and count the groups in a word. If the idea
is right, groups are letters, and the count should look like the letters-per-word of a real language.

No solver is used, no language model, and nothing is read. No word is given a meaning.

## The idea being tested, exactly

All of these together:

1. The manuscript's spaces are real word breaks.
2. Each letter of the hidden text is written as a group of one to three signs.
3. The hidden text is ordinary writing, not heavily shortened, in one of: Latin, Italian, German, French, Hebrew,
   Greek, Czech.

## The tool, and its proof

The dictionary tool (`src/attacks/group_dict.py`, final settings in `group_dict_hard_final.py`) finds the groups
without using any language. Its proofs are in [GROUPING.md](GROUPING.md): on made-up ciphers with head-plus-tail
groups, word gaps and copying errors it finds about 99% of true group ends.

For this round it was run on 112 more made-up ciphers (`src/attacks/sums_range.py`): seven languages, four
styles of code (head-plus-tail groups; random groups; more one-sign groups; mostly three-sign groups), with no
errors and with 2% copying errors, two seeds each, 1,000 words each.

| Figure, after the tool's cut | Range over the 112 made-up ciphers |
|---|---|
| Signs in a word | 7.8 to 14.2 |
| Groups in a word | 4.24 to 5.93 (the true letters per word were 4.26 to 5.60) |
| Signs in a group | 1.81 to 2.85 |
| Different groups | 32 to 59 |
| Pair fill: share of possible ordered pairs of groups that occur side by side in a word | 0.17 to 0.50 |
| Next-group surprise: how hard a group is to guess from the one before it, in bits | 2.85 to 4.08 |

The tool's count of groups in a word stayed within 6% of the true letters per word in every cipher.

Across all the books we hold in those seven languages (recipes, herbals and medicine included), the average word
is 4.06 letters at the shortest (a Hebrew medical text) and 6.36 at the longest (a Latin plant catalogue).

## What will be run

`src/attacks/sums_ms.py`, once. It loads the open pages only (`src/loader.py`), takes the running text of the two
"languages" of the manuscript (Currier A and Currier B), and measures four samples of 1,000 words: words 1 to
1,000 and 1,001 to 2,000 of each. Each sample is cut by the tool with the same settings as the made-up ciphers.

For comparison only, the same is done for the first 1,000 words of three texts with no meaning: a published
copy-and-change fake (Timm and Schinner's method), a chain mimic of Currier A, and Currier A with its words
shuffled. These do not enter the verdict.

That is 4 tests on the book.

## Pass ranges, fixed now

**Main figure: groups in a word.** The range that fits the idea is **3.86 to 7.00**. It is the shortest and
longest average word in our books (4.06 and 6.36), widened by 5% below and 10% above to cover the tool's error.

Two side figures, each the made-up range widened by 10%: pair fill 0.15 to 0.55; next-group surprise 2.56 to
4.49 bits.

## Verdicts, fixed now

- **Nothing** (the idea, as stated above, does not fit): groups in a word is below 3.86 in all four samples.
- **Lead** (the sums work; go on to a solver run): groups in a word is inside 3.86 to 7.00 in all four samples,
  and both side figures are inside their ranges in at least three of four.
- **Cannot tell**: anything else.

## What a "nothing" would and would not rule out

It would rule out the three-part idea above. It would not rule out: spaces that are not word breaks; a text
written in heavy abbreviation; a language with much shorter words than the seven; a code where a group stands for
a syllable or a whole word; or signs that are not what our transliteration takes them to be.

## Limits

- The tool has a blind spot: it cannot find groups longer than three signs, and it assumes no group is the start
  of another.
- On text with one sign per letter (no verbose cipher at all) the tool still joins some letters: Latin came out at
  4.88 groups a word against 5.60 letters, Italian 3.94 against 4.57. So a count inside the range does not by
  itself show a verbose cipher; signs in a group (about 1.15 there, against 1.81 to 2.85) tells those apart.
- The made-up ciphers choose groups at random. A real cipher could be less even.
- 1,000 words is a small sample; two samples per "language" are a check on steadiness, not a proof of it.

AI wrote this plan, and no person has checked it.
