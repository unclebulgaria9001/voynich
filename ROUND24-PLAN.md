# Round 24 plan: a letter-group cipher that ignores the spaces

*Written 28 December 2026 (UTC), before the run. The floor below is fixed. The run happens once, after this page
is public.*

## The question

Round 23 ([ROUND23-RESULT.md](ROUND23-RESULT.md)) found that the manuscript's words are too short for each group
of signs to be a letter of a word. It said beforehand what it could not rule out, and the first item was this:
the hidden text may not respect the spaces. A cipher could write each letter as a group of signs and put spaces
wherever it likes, so that one real word runs across several written "words".

(An earlier round measured the gaps on the page photographs and found the clear spaces are real gaps,
[GAPS.md](GAPS.md). That is about the ink. This round is about whether the hidden text follows them.)

## The idea being tested, exactly

1. Each letter of a hidden text is written as a group of one to three signs.
2. The spaces carry no meaning: either they are dropped in freely (version 1), or the space is itself one of
   the signs that groups are built from (version 2).
3. The hidden text is ordinary writing in Latin, Italian, German, French, Hebrew, Greek or Czech.

## The reasoning

A cipher of this kind cannot make a text easier to guess than the text it hides. Swapping letters for groups
keeps the order of the letters, and using several groups for one letter only adds surprise. So if we cut the
stream into groups and ask "how hard is the next group to guess from the one before it?", a cipher of real text
cannot come out much below the figure for real text itself.

No solver is used, no language model, and nothing is read. No word is given a meaning.

## The tool and the range, measured on made-up ciphers first

The dictionary tool (`src/attacks/group_dict.py`, proofs in [GROUPING.md](GROUPING.md)) cuts each line of signs
into groups without using any language.

112 made-up ciphers with no word breaks (`src/attacks/stream_range.py`): seven languages, four styles of code,
with no errors and with 2% copying errors, two seeds each, about 4,000 signs each, written in lines of 14 to 22
letters.

| Figure, after the tool's cut | Range over the 112 made-up ciphers | The same with the true cut |
|---|---|---|
| Next-group surprise, in bits | 3.20 to 3.97 | 3.19 to 3.98 |
| Signs in a group | 1.71 to 2.84 | 1.82 to 2.85 |
| Different groups | 31 to 54 | 39 to 51 |
| Pair fill (share of possible ordered pairs of groups that occur side by side) | 0.17 to 0.48 | 0.16 to 0.37 |

The tool's figure for surprise stayed between 6% below and 4% above the true one in every cipher.

Those ciphers use up to three groups for a letter, which adds surprise. A cipher with one group for a letter
would sit at the figure for the plain text. So we also measured plain text, letter by letter, in every book we
hold in the seven languages (recipes, herbals and medicine included), two samples of 2,000 letters from each:
the lowest was 3.02 bits (a German building-trade book of 1464; a French recipe book was next at 3.06) and the
highest 3.67 (Hebrew).

## The floor, fixed now

**2.72 bits.** That is the most predictable real text we hold (3.02), lowered by 10% to cover the tool's error
and the small samples.

## What will be run

`src/attacks/stream_ms.py`, once. Open pages only (`src/loader.py`), running text only. For each of the
manuscript's two "languages" (Currier A and Currier B), two samples of about 4,000 signs: the first 4,000 and
the next 4,000. Each line is cut by the tool with the same settings as the made-up ciphers.

- **Version 1, spaces dropped:** 4 samples. These decide the verdict.
- **Version 2, the space kept as one more sign:** the same 4 samples. Reported with its own verdict by the same
  rule.

That is 8 tests on the book.

## Verdicts, fixed now (for each version on its own)

- **Nothing** (the idea does not fit): next-group surprise is below 2.72 bits in all four samples.
- **Lead** (the stream is as hard to guess as a cipher of real text would be; worth a solver run with no word
  breaks): at or above 2.72 in all four samples.
- **Cannot tell**: anything else.

## Said before the run: what we have already seen

Round 23 measured the same figure inside written words only: 2.99 and 2.61 bits for the two Currier A samples,
2.42 and 2.42 for Currier B. So we already know that inside words Currier B is very predictable and Currier A
sits near this floor. Joins across spaces were not in that figure and usually add surprise. We do not know
which way this run will go, and the two "languages" may get different verdicts in spirit even if the rule gives
one.

## What a "nothing" would and would not rule out

It would rule out the three-part idea above for that version. It would not rule out: a hidden text that is far
more repetitive than any book we hold (a bare list of a few dozen terms, say); heavy abbreviation; groups that
stand for syllables or whole words; a cipher that adds meaningless filler signs by a fixed habit; or signs that
are not what our transliteration takes them to be.

## Limits

- The tool cannot find groups longer than three signs and assumes no group is the start of another.
- If the tool cuts the manuscript badly, the figure moves. On made-up ciphers a wrong cut moved it by at most 6%;
  the manuscript could be harder for the tool than they were.
- The surprise figure is measured from one group back only. A text can be ordinary by that figure and odd in
  other ways.
- Samples of 4,000 signs are small. The made-up ciphers and the plain-text samples are the same size, so the
  comparison is like for like.

AI wrote this plan, and no person has checked it.
