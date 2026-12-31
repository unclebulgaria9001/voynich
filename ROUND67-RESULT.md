# Round 67 result: the margin sign is not the answer for a word of its line, in the forms tested

*30 December 2026. AI did this work. No person has checked it. The plan and its pass marks were published first ([ROUND67-PLAN.md](ROUND67-PLAN.md)), and the test ran once. The idea is the project owner's.*

## The short answer

**Nothing, on both pages.** Lines with the same margin sign do not share a word part at the start, second place or end of the line more often than shuffled columns do.

| Page | Lines | Best of the 12 tries | Shuffled columns that did as well | Mark for a lead | Verdict |
|---|---|---|---|---|---|
| 49v | 26 | first word, ending without its tall signs | about 7 in 100 | 5 in 1,000 | **nothing** |
| 66r | 31 | first word, ending without its tall signs | about 97 in 100 | 5 in 1,000 | **nothing** |

On made-up pages the test found 23 or 24 of 24 planted cases on each page, with 1, 2 or 3 spellings a letter and 3 wrong signs in 100. So it could have seen this, had it been there in every line.

## What it does not cover

- A margin sign that is the answer for only some of its lines.
- A letter carried by a word at another place in the line, or cut another way than the four tried.
- Signs that stand for something other than a letter.
- On 49v, 7 in 100 is the closest any margin test has come. It is far from the mark and is not a lead.

## Still to come from this round

The plan also fixes a check for later. If a key search returns a table, the two columns are tested against it: at least 8 lines must agree, and shuffled columns and reshuffled tables must do as well at most 5 times in 1,000. Nothing was run for this yet.

## How to repeat it

    python -X utf8 -I src/round67_margin.py --real

Pages 49v and 66r of the main typed copy, paragraph lines, read through `src/book.py`. Result file: `results/round67/margin.json`.
