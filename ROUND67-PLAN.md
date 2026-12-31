# Round 67 plan: is the margin sign the answer for its line?

Status: published
Plan id: ROUND67
Seed: 20261267

*Written 30 December 2026. AI wrote this. No person has checked it.*

## The idea

On 49v and 66r a single sign stands in the margin beside each line. Maybe each sign is a worked example: the answer for its line. One word of the line would then carry a letter in one part of the word, and the margin sign would name that letter.

If so, lines with the same margin sign should share that word part more often than lines with different signs. That should hold even when a letter has 2 or 3 spellings.

## What we had seen before writing this

- We have looked at both columns many times. We transcribed them from our own notes.
- Round 66 has been run on the real pages. All its tests on the lines beside the columns said "nothing". They compared whole lines (signs, first signs, whole words, counts), not one word part at a fixed place. So this question is still open.
- We have not looked at which words stand at the start or end of these lines for this round.

## Test A: the one test run on the manuscript

**Which word, and which part.** Fixed now: the first word, the second word or the last word of the line. The part is cut the way our key search cuts words (`src/round63_keysearch3.py`):

- middle and ending;
- front and ending;
- the whole word;
- the ending without its tall and bench signs.

That is 3 places × 4 cuts = 12 tries on each page, and 24 in all.

**The score.** We count the pairs of lines that have the same margin sign and also the same word part.

**How the tries are paid for.** Each of the 12 tries is put on one scale, using 2,000 shuffled columns. The best of the 12 is then compared with the best of the 12 in up to 2,999 more shuffles. So picking the best try is already allowed for.

**The mark:** at most 5 shuffles in 1,000 do as well, on that page. With two pages, the risk of any false lead is about 1 in 100.

## Test B: a rule for later, not run now

If the key search ever returns a table (word part → letter), the two columns are a free outside check. We read the word at each of the three places with the table's own cut. Then we count the agreeing lines.

**Agreeing lines:** for each margin sign, the lines whose letter is that sign's commonest letter, less one for each sign. A sign seen once adds nothing. The most there can be is 17 on 49v and 18 on 66r.

**The table passes only if, on at least one page, all three hold:**

1. At most 5 shuffled columns in 1,000 do as well.
2. At most 5 in 1,000 of the same table, with its letters dealt again among its parts, do as well.
3. At least 8 lines agree.

Point 2 is needed. Without it, any table at all would pass wherever word parts simply repeat beside the same sign. The made-up pages showed this.

**What test B cannot do.** If each letter has only one spelling, a true table cannot be told from the same table with its letters dealt again. Then the check proves nothing either way. It can back a table only where the table gives two or more different word parts the same letter, and the margin agrees.

## The proof on made-up pages

All marks above were fixed first. The proof then used 24 fresh made-up books with no message; a third of them keep the order of neighbouring word parts.

- **Planted cases:** in every line, the word at one place carries its margin sign's letter, in one part of the word. The place and cut were drawn at random.
- **Misreading:** 3 signs in 100 were misread, in the lines and in the column.
- **Lines:** each page had as many lines as the real page (26 and 31).

**Test A: planted cases found**

| Spellings a letter | 49v | 66r |
|---|---|---|
| 1 | 24 of 24 | 24 of 24 |
| 2 | 23 of 24 | 24 of 24 |
| 3 | 23 of 24 | 24 of 24 |

In 129 of the 142 cases found, the best try was the planted place and cut.

**Test A: false alarms, 3 in 192.** About 1 was expected at this mark. So the real risk may be a little above 1 in 200 for each page.

| Case with nothing planted | 49v | 66r |
|---|---|---|
| The true column beside made-up lines | 0 of 24 | 1 of 24 |
| Shuffled column | 0 of 24 | 0 of 24 |
| List markers (12 marks that repeat) | 0 of 24 | 1 of 24 |
| Short cycle with slips | 1 of 24 | 0 of 24 |

**Test B, with the true table plus 60 other parts given chance letters:**

- 2 or 3 spellings a letter: found in 48 of 48.
- 1 spelling a letter: 0 of 24, as expected (see above).
- False alarms: 0 in 144, across shuffled columns and chance tables at 1 and 2 spellings.

**What this tells us.** At 26 and 31 lines, test A can give an answer, but only for the case it was built for: every line carries the example. We did not test a margin sign that is the answer for only some of its lines. A "nothing" does not cover that.

## The verdict for test A, fixed now

For each page:

- **Lead:** the mark is met.
- **Nothing:** the mark is not met, and the planted cases with one spelling a letter were found at least 8 times in 10 on that page.
- **Cannot tell:** everything else, including both of these:
  - the page does not have the expected number of lines (26 on 49v, 32 on 66r);
  - more than half its lines begin with a word of one sign (that would mean the margin signs were typed into the lines).

A lead is not a reading. We give no word a meaning.

## What a "nothing" would not cover

- A carrier word at another place in the line (the third word, the word under the sign, a word chosen by a rule).
- A cut other than these four.
- A margin sign that is the answer for only some of its lines.
- More than 3 spellings for a letter.

## The real run

    python -X utf8 -I src/round67_margin.py --real

It refuses to start unless this plan is published with the lines and fingerprints below, and the proof was made with the same program.

It reads only 49v and 66r, paragraph lines, from the main typed copy (Zandbergen-Landini), through `src/book.py`. It writes `results/round67/margin.json`.

Fingerprints:

- this program: `c6faa9eefea82276fde6134dfb5b9755b085c90285a489f1bfd4ae0c2a18fa39`
- the Round 66 program it borrows from: `795178f53e5332dae07766ecb49d0f0c6334d6eb836ec00aed9c5f41abd4976c`
- the word cuts: `892ea48df6c8e53ae4935ee7f7c3ac1983ecca01773e1fa11acf0543eed5f6b3`
