# Decorated letters and single signs as a setting: the test plan

Plan written 27 December 2026, while the lookers were still recording. The planner had not opened their answers. The
session that runs the project had: before this page was published it had compared the two lists of single signs and seen
the total for each letter shape. It passed none of that to the planner, and it had not compared the letter shapes
paragraph by paragraph. The marks below are the planner's, unchanged.

**This is a plan. Nothing here was scored on the real pages.** The facts about the real pages used are structure:
which photographs the lookers were given, where the typed paragraphs start, how long they are, which typed sign opens
each one, and how many signs the ring and the columns have. Real words were used only as raw material for made-up books.

## The answer

Five tests are worth running, and they answer less than the idea asks.

- **Decorated letters: one test.** It can see a shape that pulls spelling about as hard as the folded sheet does
  (found 83 times in 100 on made-up books), but not one half as strong (27 in 100). With no effect it raised no false
  lead in 600 made-up books.
- **Single signs: four small tests**, all on the 34-sign column of folio 66 recto. They can see only blunt effects.
  Nothing about the columns on folios 75 verso and 76 recto is worth a test of its own: 6 and 9 signs are too few.
- **No test here can show that the ring is a key.** At best the tests show that the ring and the column were made
  from one small set of shapes, and whether the column steps round the ring.

I expect "nothing" from the letter test and from three of the four sign tests. The fourth (rare shapes shared by ring
and column) mostly checks something the typed text already suggests.

## The idea in one picture

A "salt" is something that changes from part to part and is mixed with one fixed method. Here the salt would be a
thing the reader can see:

```
  1. A mark you can see            2. sets the method for          3. so parts with the same mark
     at the start of a part           that part                       should spell alike

     ornate first letter    ---->     setting X            ---->      paragraph 2 and paragraph 9
     plain first letter     ---->     setting Y                       (both ornate) agree more than
     a single sign by a line ---->    setting for that line           paragraph 2 and paragraph 3
```

No test asks what a word means. Each asks only whether parts with the same mark agree more than parts with different
marks.

## What happens next

1. This plan is published before the lookers' answers are opened by anyone who scores.
2. The answers are merged by a script that reads no text. The agreement marks below decide what may be used.
3. The proof on made-up books is run again with the real merged marks in place of invented ones. Still no real text.
4. The run script is written, fingerprinted and frozen. It has **not** been written yet, so this plan has no frozen
   command and no fingerprint table for it. That is a gap to close before any run.
5. Only after the owner says yes: one run, 9,999 shuffles, seed 27122026.

## Family 1: the drawn shape of a paragraph's first letter

### The units

The lookers were given 151 photographs. 19 show a fold-out or more than one page and are left out. That leaves
127 typed pages with 483 typed paragraphs.

A paragraph's **body** is every line after its first, so the first word and the whole first line are left out. The
first line has its own dress (it is packed with `p` and `f`, see [SWAP.md](SWAP.md)), and a stretched letter sits over
it. Bodies under 15 words are dropped. That leaves 415 paragraphs on 126 pages; 385 of them are on a page with at
least one other.

| Group (section / writing style / scribe) | Paragraphs with a body of 15 words or more |
|---|---|
| stars / Currier B / scribe 3 | 169 |
| herbal / Currier A / scribe 1 | 115 |
| bathing / Currier B / scribe 2 | 58 |
| herbal / Currier B / scribe 2 | 29 |
| eight small groups | 44 |

Typed opening signs: `p` 201, `t` 92, `k` 49, `f` 23, not a tall sign 50 (a tall sign joined to a bench counts with
its tall sign).

### Matching a looker's paragraph to a typed paragraph

The lookers never see the typed text, so a script does the matching, with fixed rules.

1. The photograph's place in the looker's list gives the page.
2. A typed paragraph is a run of paragraph lines from one start mark to the next (the project's loader).
3. A page is matched only if **both** lookers give the same number of paragraphs as the typed text. Then the first
   goes with the first, and so on.
4. A matched page is kept only if, for every paragraph, at least one looker's line count is within one of the typed
   count. Otherwise the whole page is dropped. No page is repaired by hand.
5. A check on the matching: "tall: yes" should go with a typed tall sign. If that holds for under 90 in 100 of the
   kept paragraphs, for either looker, the matching is not trusted and the verdict is "cannot tell".

### Agreement needed before the shapes may be used

Two pairs of lookers did the work (78 photographs, then 74). Each pair is judged alone.

Agreement is measured beyond luck (Cohen's kappa: 0 is no better than luck, 1 is perfect). Plain agreement is not
enough, because if most letters are "plain" two lookers agree often by luck.

| Agreement beyond luck on `shape`, matched paragraphs | What happens |
|---|---|
| 0.60 or more | The five shapes are used |
| under 0.60, but 0.60 or more for "plain" against "stretched, doubled or ornate" (with "not tall" apart) | Those two classes are used |
| under 0.60 both ways | That pair's pages are not used |

A paragraph is used only where both lookers gave the same shape and neither called it rough. If neither pair passes,
the verdict is "cannot tell" and no text is scored.

### The statistic

1. For each body, work out three sets of shares, as in the sheet test: first signs of words, last signs of words, all
   signs. The 20 commonest signs of the writing style are counted one by one, the rest together.
2. Take out, by an ordinary fit, the page's average, the average for the typed opening sign, and the average for
   "first paragraph on the page", the last two inside each group. What is left is how the body differs from what its
   page, its letter and its place already explain. No shape is used in this step.
3. Likeness of two bodies = how far their leftovers point the same way (the sum of their products, each of the three
   sets scaled by its own spread). Unlike a distance, this is not pushed up or down by how long the bodies are.
4. The number: the average likeness of same-shape pairs minus that of different-shape pairs, over all pairs in the same
   group. Pairs on different pages count, because a setting should come back.

Sheet, scribe, style and section are held fixed because the page is (a page has one of each).

### The shuffle

Shapes are moved among the paragraphs **of one page**, 9,999 times. The text stays put. p = (1 + shuffles at least as
large) / 10,000.

A second, stricter shuffle is the guard for "which letter it is": shapes move only among paragraphs of one page that
open with the same typed sign. Only about 130 paragraphs can move in that one, so it is weaker.

### Made-up books

They copy the real pages, paragraphs, body lengths, sheets and opening signs. Words come from each style's pooled word
list with random habits for each paragraph, page and sheet (`src/sheet_plant.py`), plus a habit for the opening sign and
one for the first paragraph on a page.

The shapes are invented, because the real ones are unseen: either mixed (plain 55 in 100, stretched 17, doubled 10,
ornate 18) or mostly plain (80, 8, 4, 8). They lean on the sheet, the page, the letter, the body's length and being
first on the page, to make the no-effect books as awkward as I could. A quarter of the paragraphs are dropped to stand
for lost pages, and 5 in 100 of the marks are wrong.

"Shape habit 0.20" means the shape explains as large a share of a paragraph's habit as the sheet does in these books.

| Made-up books (60 each; 100 each with no effect) | p at most 0.05 | p at most 0.01 |
|---|---|---|
| No effect, six kinds of book, four ways of shuffling | 0% to 8% | 0 of 600 |
| Shape habit 0.10, mixed shapes | 50% | 27% |
| **Shape habit 0.20, mixed shapes** | 92% | **83%** |
| Shape habit 0.20, mostly plain | 62% | 43% |
| Shape habit 0.40, mostly plain | 95% | 88% |
| Shape habit 0.20, mixed, only half the paragraphs kept | 68% | 57% |
| Two common signs trade places in decorated paragraphs, mixed | 98% | 98% |
| The same, mostly plain | 98% | 85% |
| Guard shuffle (same letter only), shape habit 0.20, mixed | 87% | 68% |

With 60 books a cell, 83% could truly be about 72% to 91%.

### Pass marks

One counted test. It is a **lead** only if all of these hold:

- p at most 0.01 with the page shuffle;
- p at most 0.05 with the same-letter shuffle;
- power of at least 0.6 at shape habit 0.20, from the proof re-run with the real merged marks.

It is **cannot tell** if the agreement or matching marks fail, if the power is under 0.6, or if the first mark is met
and the second is not (then the letter itself is not ruled out). Otherwise it is **nothing**.

A lead would be a reason to plan a narrow test. It would not show a cipher or a key: a scribe who drew fancier letters
on days when he also spelled a little differently would give the same result on one page only, so the write-up must
say how much of the number comes from pairs on different pages.

### Dropped from family 1

- `tall` and `loops`: these are the typed letter over again. They are used only to check the matching.
- `height`, `line1_other`, `ink`, `end_flourish`, `red_marks` (round 18's S14): each would be one more test, with no
  reason to expect one over another. Red marks sit on too few pages.
- The shape as a setting for a turning disc (the salt loop's method): the test above already sees a two-sign swap 85
  to 98 times in 100, and a disc changes far more.
- The first letter of the page or of the sheet's first page (S2): about 127 and about 60 units, with no partner on the
  same page to shuffle against.

## Family 2: the ring and the columns of single signs

### What these few signs can and cannot show

The ring on folio 57 verso has 17 places and 16 shapes (one comes twice), written four times. The columns have about
34 signs (folio 66 recto), 9 (76 recto) and 6 (75 verso). Folios 57 and 66 are the two halves of one sheet.

- 17 places give one order. One order cannot be tested against itself. It can only be used to ask something of
  another string, and the only other string long enough is the 34-sign column.
- "The ring is the alphabet the columns draw on" has no fair chance level for the common shapes. Nine of the ring's
  shapes are among the commonest in the book, so any column of ordinary signs would "draw on the ring". Only the
  ring's rare shapes can carry weight.
- These pages have been looked at already. A reader of the typed text saw that two rare typed signs are on both
  halves of the sheet, that the column does not repeat as the ring does, and that the column's signs are not the first
  signs of their lines ([RELAY-NOTES.md](RELAY-NOTES.md), leads 21 and 36). So no test here is on fresh ground. What
  is new is the lookers' own reading of the shapes.
- No result can show a key. "Same small set of shapes, written on one sheet at one sitting" explains every outcome
  below just as well.

### Agreement needed

- Ring: both lookers give the same number of places per copy, and their own labels agree at 15 or more of 17 places
  after the best turn of one list against the other.
- Column on 66 recto: the two lists differ in length by at most 2. A sign is used only where both lookers put it at
  the same place on the ring, or both say it is not a ring shape. 27 or more signs must be left, or it is
  "cannot tell".
- Lines: a sign's line is used only where both lookers put it beside the same line. 27 or more again.
- Two signs count as "the same shape" only where both lookers say so, and "different" only where both say so.

### The four tests kept (all on the 66 recto column, each at p at most 0.01)

| Test | Question | Number | Chance level | What it can see, on made-up columns |
|---|---|---|---|---|
| R1 | Does the column use the ring's rare shapes? | How many agreed column signs are ring shapes that are not among the 20 commonest signs of the book | The rate of those shapes in the rest of the typed book, or 1 in 100 if that is larger. 3 or more of 34 has chance 0.005 | Found 67% of the time if 1 column sign in 10 is such a shape, 98% if 1 in 5 |
| R2 | Does the column step round the ring? | Neighbours in the column that are next-door on the ring, either way | The column's own signs in shuffled order | 78% if 3 steps in 10 are next-door (57% if a fifth of the signs are lost to disagreement); 25% at 1.5 in 10 |
| R3 | Is a line's sign a setting for that line's spelling? | Family 1's number, on lines: same-sign lines against different-sign lines, first word left out | Signs shuffled among the lines of the page | Only the bold form: 100% if every line is turned on a disc by its sign, 63% if half are, 11% if a quarter. A shared habit as strong as 0.40: 20% |
| R4 | Does a line's sign go with the line's own first sign, by any fixed table? | Among pairs of lines with the same column sign, the share with the same typed first sign, against other pairs | As R3 | 65% if half the lines obey a table, 14% if 3 in 10 do |

False alarms at p 0.01 on made-up columns with no effect: 0 to 1 in 200 for each test.

R1 is partly known already from the typed text, so passing it mostly says the typing was right. I'm not sure of the
book rate of the rare shapes; it has to be counted from the typed text first, without the two pages.

Four tests on one column of 34 signs is a lot. One pass among the four is reported as "one of four". Verdicts: **lead**
at p at most 0.01; **cannot tell** if the agreement marks fail; otherwise **nothing**, with the size the test could
have seen written beside it.

### Dropped from family 2

| Dropped | Why |
|---|---|
| Ring order against the 75 verso and 76 recto columns | Found under 1% (6 signs) and 9% (9 signs) of the time at 3 next-door steps in 10. Even a column that follows the ring exactly is found only 24% (6 signs) and 95% (9 signs), falling to 7% and 47% if a fifth of the signs are lost |
| The two short columns pooled (15 signs) | 32% at 3 steps in 10; a table for first signs is found 13% at half the lines |
| Line settings on 75 verso and 76 recto | 6 lines: 0.5%. On 76 recto a sign stands every two to four lines, so the unit is not even clear |
| "Both short columns start with `s` and end `r, s`" | Seen first, with nothing to compare it with |
| Share of column signs that are ring shapes | No fair chance level (see above). It is reported as a plain count, 66 recto beside the two short columns, and is not a test |
| Column sign equals the line's first sign | Already looked at: 1 to 3 matches, 2.4 expected |
| A mild line-by-line spelling habit | 7% to 20% found |
| Reading the text with the ring as an alphabet | The project does not decode, and the freedom of such a search cannot be paid for |

## Test count

At most 5 counted tests: 1 for the letters, 4 for the signs. The made-up books and columns are not counted.

## Limits

- **The made-up books' noise is assumed, not measured.** How much real paragraphs on one page differ was not measured,
  to keep hands off the real text. If real paragraphs differ more, the power is lower than the table says.
- The real mix of shapes is unknown. If nearly all letters are plain, the power falls (43% in the "mostly plain" row).
  Step 3 of "What happens next" settles this before any text is scored.
- The letter and the place on the page are taken out by a fit, which removes averages only. The stricter shuffle is
  the answer to that, and it is weaker.
- A shape may be little more than the letter: if "doubled" is nearly always one typed sign, nothing is left to test.
- A lead on one page's pairs only would point to the scribe's mood, not to a setting.
- Family 2 is one page of one scribe. Whatever it shows is about that page.
- The power figures for family 2 used labels, where the real tests use "same or different" pairs agreed by both
  lookers. The proof must be re-run in that form before the run.

## Files

- `src/flair_structure.py` and `results/flair_plan_structure.json`: the units (structure only).
- `src/flair_power.py`, `results/flair_power_null.json`, `results/flair_power_planted.json`: family 1 on made-up books.
- `src/flair_power2.py`, `results/flair_power2.json`: family 2 on made-up signs and lines.
- The lookers' rules: `results/flair/RULES.md`.

SHA-256 fingerprints (they change if one character of a file changes):

| File | SHA-256 |
|---|---|
| `src/flair_structure.py` | `2658cd8482807847adc55ef3a134b790b0a7b216a005c6b2493672fb2d524e1e` |
| `src/flair_power.py` | `ff92e0817a635df8ad467343542b278a9f6ec378c826ca14098ba81420b4bff5` |
| `src/flair_power2.py` | `12a977434d76bee434b5597748e0f6eaec944116009402cf300f69dd50112f2c` |
| `results/flair_plan_structure.json` | `4fe9b2ba4b91435508e542b0cbf4a6fecdda7e68880adb76c41f53f84ebb8123` |
| `results/flair/RULES.md` | `a1c03266a9918c3e886db117e50f0e6fcedbacfe7b8bd858f6c953d5827eaafd` |

## Caveats

- This is a design. The run script, its frozen command and its fingerprints do not exist yet.
- The pass marks were set after seeing made-up books, and before any real mark or score.
- The plan's author read the typed 57 verso string (in the salt loop's structure file) and the typed short columns as
  quoted in the relay notes, but not the 66 recto column.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Gatherings and sheets: René Zandbergen's quire description, https://www.voynich.nu/descr.html .
- Scribes: Lisa Fagin Davis, Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the
  transliteration.
- The two writing styles: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Agreement beyond luck: J. Cohen, "A coefficient of agreement for nominal scales", Educational and Psychological
  Measurement, 1960, https://doi.org/10.1177/001316446002000104 (a standard method; no outside code was used).
- A setting written into the text as a capital letter: Wikipedia, "Alberti cipher",
  https://en.wikipedia.org/wiki/Alberti_cipher .

AI wrote and ran this, and no person has checked it.
