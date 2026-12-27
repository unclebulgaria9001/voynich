# Counter two - notes

## Images used (all in C:\projects\voynich\data\images)
- 160_88r.jpg (page 88r)
- 161_88v_and_89r.jpg (three panels: 88v on the left, then two parts of the 89r spread: middle page and the fold-out half on the right)
- 162_89v_part.jpg (right page of that spread, page number 89 visible)
- 176_100r.jpg
- 177_100v_and_101r.jpg (left panel 100v; right panel 101r, a fold-out)
- 178_101v_part.jpg
Not used: 163_89v_part_and_90r.jpg (it mainly shows 90r, outside the four folios). No photograph of folio 99 or 102 was seen in the list (names jump from 178 to 182), and none was opened. I did list the image folder names only.

## What I could not see well
- 89r fold-out (right part of 161): the edge of the fold, creases and faint green wash make the bottom row hard. One faint plant (row 4, index 3) is almost invisible.
- 162 (89v): bottom row is a crowded cluster of overlapping plants and a torn page edge; its row 3 count is a guess (alt 4 to 7).
- 101r: two dense bands of drawings with no clear row break; counts are 10 / 10 / 9 plus one object. The top band may have an 11th, partial plant at the right edge.
- The photographs were reduced in size for viewing, then cropped at full size for the dense areas.

## Rules I applied, and the doubtful cases
- "Connected" drawings: I merged two parts only when a drawn stem clearly joins them to one plant crown. Long thin links between neighbouring plants were treated as separate. This is a judgement; each doubtful row has an "alt_count" in the JSON.
- 88r row 2: I counted 4 (A+B, C+D, E+F, speckled root + leaf fan + leaf branch). The other reasonable count is about 8. Merging is low confidence.
- 88r row 4: a trumpet-shaped pale root with long green pods is cut off at the bottom edge. Counted as a fourth row of 1 drawing, beside no jar.
- 88v row 1 and row 2: red coiled root plus two star leaves counted as one (alt 5 or 6).
- 89r-left row 3: the root with five small faces and the club-leaf-and-berries plant are separate from the big pale root only by a stem I judged weak. I joined berries with the big root, not the face root. Alt 4 or 2.
- 89r fold-out: row 1 plant 4 continues as a very long stem down the right margin to the big root at the bottom; I kept it in row 1 only and did not use it again in row 4. Rows there follow the jars (4 jars).
- 89r fold-out text: lines run across the central crease. I split each into a left and right column block, except the top block (one block, 4 lines). Line counts there are low confidence.
- 89v (162): row and block counts are low confidence (see above).
- 100r: the red cylinders are counted as jars. Row 2 sits below jar 1 and beside none.
- 100v: only one jar. Row 1 is beside it; the tall plant at far top right (arching frond) is counted with plant 4. Plant 5 (broccoli head with long stem) could be counted in row 2 instead.
- 101r: no word beside any drawing; only the two text blocks. The small plain cylinder in the bottom row is listed as a jar (third position) with looks_like_jar "object". The "beside jar" values are judgements: row 1 beside jar 1 only roughly.
- 101v: bottom row has no words near it that I could see (unsure about faint marks). A root drawn as a small face is in row 3 index 4 (also, 89r-left row 3 index 2 has five tiny faces).
- Word position is from my first look; where a word sat between two drawings I gave it to the drawing it sat nearest.
- Jars in 88r, 88v, 89r, 89v: I saw no word written on any jar. Words near the foot of some jars are noted.

## Repeats
Strict list is in the JSON. Only one is medium (88r row 3 plant 2 and 89r fold-out row 4 plant 4); the rest are low. Nothing is high.

## Files
Opened: only the six images listed above (full photographs reduced, plus crops I made in results\blindcount\scratch_two). Listed the image folder. Wrote counter_two.json, this file and the scratch crops, plus a helper script in the session scratchpad (outside the project) that wrote the JSON.
Did not open: any transcription, any .md or text file in C:\projects\voynich, any result, plan or source code, anything in results\blindcount from another counter, anything on the internet, any photograph of folios 99 or 102.
No git was used, nothing was edited outside results\blindcount.
