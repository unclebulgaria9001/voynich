# Fixed rules for looking at decorated letters, single signs and small drawings

27 December 2026. These rules were fixed before anyone looked. AI wrote them, and no person has checked them.

## Rules for every job

- Look at photographs only, from your own list. Do not open the typed text, the word lists, our results, our page
  descriptions, any other looker's files, or the web.
- Two lookers do each job, each working alone. Their answers are compared afterwards.
- Do not say what any sign or word means, sounds like or stands for. Do not write words out.
- Enlarge a part of the page whenever a shape is not clear. Say "cannot see" when it still is not. Never guess to
  fill a gap.
- Give each answer a confidence: sure, about or rough.
- No photograph of a held-back leaf is on any list. If you think you have one, stop and say so.

## Job F: how the first letter of each paragraph is drawn

A paragraph is a block of lines that starts again at the left, or is set apart by a gap, a star or a short last line.
Take paragraphs from top to bottom, and left column before right. On a fold-out, take panels from left to right.

For each paragraph give:

1. `n`: its order on the page (1, 2, 3), and `panel` if the photograph shows more than one page.
2. `lines`: how many lines of writing it has.
3. `tall`: does the first letter have a tall stem that rises clearly above the letters after it? yes or no.
4. `loops`: how many closed loops at the top of that letter: 0, 1, 2 or more.
5. `shape`, one of:
   - `plain`: drawn like the other tall letters on the page;
   - `stretched`: its top bar runs over two or more of the letters after it, or its two stems stand that far apart;
   - `doubled`: a stem or a loop is repeated;
   - `ornate`: extra curls, dots, fill or strokes that other tall letters on the page do not have;
   - `not tall`: the first letter is not a tall one.
   If two fit, give the one that stands out more and put the other in `also`.
6. `height`: the letter's height divided by the height of a small round letter in the same line, to the nearest half.
7. `line1_other`: how many other letters in the first line are stretched, doubled or ornate.
8. `ink`: same as the text, darker, red, or other.
9. `conf`.

For each page also give `end_flourish` (how many lines end in a letter with a long extra tail stroke), `red_marks`
(how many separate marks in red ink) and `odd` (one line on anything unusual in how letters are drawn).

## Job S: signs that stand alone

Four pages: folio 57 verso, folio 66 recto, folio 75 verso and folio 76 recto. A single sign is one standing with a
clear gap on both sides, not part of a word.

1. For each ring, column or row of single signs, list the signs in order. On a ring, start at the top and go
   clockwise, and say if a start mark is drawn. Give each sign a shape label of your own (A, B, C and so on), one label for
   one shape, and use the same labels on all four pages.
2. For each label describe the strokes in plain words: loops, stems, bars, hooks, and whether they are open or closed.
3. For each pair of places (ring and column, for example) say which labels occur in both, and how sure you are that the
   shapes are the same.
4. For each ring, say whether the run of signs repeats, how many times, and where the copies differ.
5. For each column, say which line of the main text each sign stands beside, and which lines have none.

## Job W: sky wheels and bathing pages

For each page or panel give these counts, each with a confidence: people; pools or tubs; tubes or pipes; large discs or
wheels; rings of writing in each wheel; wedges or sectors; rays; stars, split into those with a tail and those
without; moons; suns; groups of tick marks, with the number of strokes in each; labels (short writing standing alone); blocks
of writing; and lines of writing in the blocks.

## Job P: stars in the margin

For each star in the margin of a text page, from top to bottom, give: `points` (number of points); `tail` (yes or no);
`centre` (empty, dot, filled); `paint` (none, yellow, red, other); `beside_first_line` (yes or no: does it stand beside
the first line of a paragraph?); `para_lines` (lines in that paragraph); and `conf`. For each page also give the number of
paragraphs and of lines, and how many paragraphs have no star.
