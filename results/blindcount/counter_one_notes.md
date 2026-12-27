# Counter one: notes

## Images used

All from `C:\projects\voynich\data\images`. The file names were the only guide to which folio each shows.

- `160_88r.jpg`: one page (88r).
- `161_88v_and_89r.jpg`: three panels. Left = 88v, middle = 89r first part, right = 89r second part (fold-out).
- `162_89v_part.jpg`: one wide page with a fold crease, treated as one panel (writing runs across the crease). A thin strip of another page at the far left was not counted.
- `163_89v_part_and_90r.jpg`: only the left page (89v, another part) was described. The other two pages are not recipe pages.
- `176_100r.jpg`: one page (100r).
- `177_100v_and_101r.jpg`: left = 100v; right = 101r fold-out, treated as one panel (writing runs across the fold).
- `178_101v_part.jpg`: the top page (101v part). A strip of a page underneath, at the far left, with part of another jar, was not counted.

No photograph of folio 99 or 102 was in the folder, so none was opened.

## How I looked

I made smaller copies and close-up crops in `C:\projects\voynich\results\blindcount\scratch_one` (Python with the PIL image library). I read the crops by eye.

For four text blocks I zoomed in on the left edge to count lines one by one (100v, the lower block of 101r, 101v, and the 89v-part columns).

## Rules as I applied them

- A drawing is one connected thing. Where a stem visibly runs from one part to another, I counted them as one. This merges several leaves and roots into single drawings, so my drawing counts are on the low side.
- "Word beside": a word was given to the nearest drawing. Where a word sat halfway between two drawings, I marked the drawing "unsure" or noted it.
- Jars: "word on the jar" is "no" for every jar. Several jars have a word beside them or under their foot, and I noted these, but none has writing on the jar itself.
- Stacked jars (several bands and bulges on one stand) were counted as one jar, and each is noted with medium confidence.

## Doubtful cases and how I decided

- 88r row 1: the large green leaf at top right looks joined to drawing 5 by its stem. I counted 5; 6 if it is separate.
- 88r row 2: the hardest row. Root plus hanging spotted pod, stump plus heart leaf, and the big group at right were each judged joined. I counted 5; 7 if each coloured part stands alone.
- 88r row 4: one long plant along the bottom margin. I counted it as a row of one, but it could be left out as a margin drawing.
- 88v row 1: drawings 3 and 4 touch where their roots end. The small star leaf seems joined to drawing 3. I counted 4 (other counts: 3 or 5).
- 88v row 2: two green leaves were judged joined to the plants beside them. I counted 3; 5 if not.
- 89r first part, jar 3: one tall stacked object (spotted oval over a cup). It could be two jars.
- 89r first part, row 3 drawing 2: the bundle of root strands has five small faces drawn among the strands.
- 89r second part, text block 1: three full lines, plus a short two-word line just above row 2 drawing 1. I treated the short line as a label, which gives 3 lines; it gives 4 if it belongs to the block.
- 89r second part, row 3: the small green star (drawing 4) may join drawing 5. I counted 7; 6 if joined.
- 89r second part, row 4: the leaf and the small faint root may be separate. I counted 3; 4 if separate.
- 89r second part, text under row 3: two blocks side by side (7 lines and 6 lines), split by a vertical gap.
- 89v part (photo 162): the green washes in row 1 overlap, so splitting them into drawings 2, 3 and 4 is a judgement. Row 3 is faint in places. The lower text is a left column of 8 lines and a right column of 4 + 4 lines. The two right groups are split only by a slightly bigger gap, so they could be one 8-line block.
- 89v part (photo 162), jar 3: its pale lower part fades into a faint outline, which may be a separate faint drawing.
- 89v other part (photo 163), jar 2: one tall stacked jar, or possibly two.
- 100r: one word above row 1 drawing 3 sits inside a drawn box or patch. The word above-left of row 2 drawing 6 might belong to row 1 drawing 5.
- 100v: under jar 1 there is a pale horn-shaped holder with a strap and a white beaded piece. A plant stands in a cup on it. I listed it as an "object" in the jar column and called row 1 drawing 1 "other". The holder may simply be part of that drawing.
- 101r: none of the 29 drawings has a word beside it. Jar 3 stands inside the bottom row of plants rather than in a column. Row 2 drawing 1 (tall blades) ends exactly at the top of jar 2. The blue flower in row 2 joins drawing 4 by a looping stem. The blue band up the top right edge was judged part of row 1 drawing 10.
- 101v: row 2 drawing 2 has a small root shaped like a four-legged animal. Row 3 drawing 4 has a small human face at its base. The text block has 9 full lines plus a short 10th line at the right.

## Repeats

I found no pair I would rate medium or high. Five low-confidence pairs are in the JSON. They share a layout, but none is clearly the same drawing drawn twice.

## Files opened and not opened

- Opened: the folder listing of `C:\projects\voynich\data\images` (names only, filtered for 88, 89, 100 and 101), and the seven image files listed above.
- Written: my own scratch crops, the scripts `crop.py`, `lines.py` and `build.py` in `scratch_one`, `counter_one.json`, and this notes file.
- Not opened: any other file in `C:\projects\voynich` or elsewhere. That means no transcription, no .md file, no results, no plans, no source code, no notes, and nothing else in `results\blindcount`. I did not read the other counter's output.
- No internet access and no git.
- I did not try to read any writing. The only use I made of writing was "is there a word here" and counting lines. The small numbers at the page corners were seen but not used; I took the folio guesses from the file names.
