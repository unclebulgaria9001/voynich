## 1. What I looked at

I saw all 27 of the 27 contact sheets. I read the findings section in full and went through the typed text of all 171 pages. I did not count anything by hand, so any count below is a thing to check.

## 2. Ten ideas for finding a key

**Idea 1**

- **Name:** A different word list for each folded sheet
- **What the system would be:** The writer keeps one short list of the ~30 most common things to say. Each sheet is written with that list's word forms shuffled or moved down by a few places. The key is the shared list plus the shuffle for each sheet.
- **What changes and where:** It changes once per folded sheet and stays fixed on that sheet. This fits the finding that both leaves of a sheet share spelling habits, and the finding that sheets were written before nesting.
- **Where the key might be hiding in the book itself:** I'm not sure it is written down. The best places to look are the first line of a sheet's first leaf, and the two shared rare signs on folios 57 verso and 66 recto, which are halves of one sheet.
- **How a program would try it:**
  1. Keep only sheets with at least 1,500 words (the bathing and starred sections).
  2. Take the top 30 words of each sheet, and count which word follows which.
  3. For each pair of sheets in the same style and scribe, find the one-to-one matching of the 30 words that best lines up the follow-on counts.
  4. Check that the matchings are consistent: the matching from A to C should equal A to B followed by B to C.
  5. Print the 30-by-30 matching tables and the consistency rate.
- **What a hit would look like, and the chance test:** The matching should be different from "each word to itself" for at least 5 words, and it should be at least 30% consistent. Run the same search on text where each line is assigned to a random sheet within its section. Run it too on a made-up text of the same shape. Matching noise alone should give about 1 in 30.
- **What would kill it:** The best matching between any two sheets is "each word to itself", or the matchings are not consistent.
- **How sure, out of 100:** 8

**Idea 2**

- **Name:** Labels as counters or an ordered list
- **What the system would be:** Item number k on a wheel gets the k-th entry of a fixed list (day 1 to 30, moon 1 to 12). The entries are written as counters, with a changing end sign and a stable front. The key is the list, or the counting rule.
- **What changes and where:** The key is the same for the whole book, since the same list is used on each wheel. This fits "one label per drawn thing" and the 12, 29 and 30 counts.
- **Where the key might be hiding in the book itself:** The label lists on folio 67 recto (12 moon words and 12 rim words), the label list of folio 68 recto (the 29-star wheel), and the 30-label lists on folios 73 recto and 73 verso.
- **How a program would try it:**
  1. Fix each wheel's count N from the photographs, counted by two people.
  2. Split each label into front, middle and end.
  3. Score each list by the share of neighbouring labels that differ in only one part.
  4. For equal-length lists, line them up position by position under all N cyclic shifts.
  5. Count positions where two labels share their first two and last two signs.
  6. Print the best shift and the aligned table.
- **What a hit would look like, and the chance test:** A hit is a one-part-at-a-time pattern within a list, or a cross-list alignment above chance. Shuffle the order inside each list 10,000 times and take the best shift each time, so the shift is paid for. The typed text hints at a lead: the first four labels on 73 recto and 73 verso look alike in places (otedy/oteedy, yteeody/eeeody). That is only a reason to test.
- **What would kill it:** All labels in a list are different at every part, and no shift of two same-length lists beats shuffled lists.
- **How sure, out of 100:** 7

**Idea 3**

- **Name:** The first word of a page sets the key
- **What the system would be:** The first word, long and often starting with a tall `p`, `f`, `k` or `t`, acts like the key word of a Vigenère cipher or the index letter of an Alberti disc. The rest of the page is turned with it. The key is a table mapping first words to settings.
- **What changes and where:** It changes per page or per paragraph. This fits the `p` and `f` signs crowding the first line, and the first sign of many plant pages being drawn large with a bar.
- **Where the key might be hiding in the book itself:** The first word of each page and each paragraph. Repeats such as `pchedar`, which opens folios 26v, 34v, 75v and 108v, make a table.
- **How a program would try it:**
  1. Sort pages into groups by their word-ending profile. Use the share of words ending in -dy, -y, -n, -l, -m, -r, -s, plus the most frequent word.
  2. Measure how well the first word's first three signs predict the group.
  3. Do the same with the paragraph-opening word.
  4. Print the table of first-word start by group.
- **What a hit would look like, and the chance test:** Shuffle the first words among pages that share a sheet-matched stratum (section, style, scribe), so the sheet effect is kept. The real score must beat 99% of 10,000 shuffles.
- **What would kill it:** Pages with the same first word look no more alike than pages from the same stratum with different first words.
- **How sure, out of 100:** 7

**Idea 4**

- **Name:** Margin signs that reset an Alberti-style disc
- **What the system would be:** A wheel with a ring of signs and a movable inner ring. A single sign inserted in the margin tells the reader to turn the inner ring to a new setting for the lines that follow. The key is the ring order plus what each index sign means.
- **What changes and where:** It changes within a page, at each index sign. This fits the columns of single signs on folios 66 recto, 75 verso and 76 recto.
- **Where the key might be hiding in the book itself:** The 17-sign string on 57 verso gives the ring order. Its four copies differ in only two slots (`f`/`p` and the last sign), like a setting being moved. The 66 recto column is the index list, and the rare signs `x` and `v` appear in both places.
- **How a program would try it:**
  1. Cut folios 66r, 75v and 76r into blocks between index signs.
  2. Give each block a profile: share of words with each ending, share starting with `qo`, and so on.
  3. Test whether blocks with the same index sign are more alike than blocks with different ones.
  4. Test whether the distance between two index signs on the 57v ring predicts how different two blocks are.
- **What a hit would look like, and the chance test:** Give the index signs random blocks, within the page, 10,000 times. Those three pages are few, so power is low and I would say so in the write-up.
- **What would kill it:** Blocks with the same index sign are no more alike than chance, and the ring distance predicts nothing.
- **How sure, out of 100:** 6

**Idea 5**

- **Name:** A three-part word code with a table chosen by sheet
- **What the system would be:** Each word is built from three slots (front, middle, end, like `qo`+`ke`+`dy`). Each slot is looked up in its own small table and carries a separate piece of plain content (a letter, a number, a case). The key is the three tables. Each sheet picks a row.
- **What changes and where:** The tables are fixed for the book, and each sheet picks its row. This fits the sheet effect and the verbose-cipher gap in the project's tests.
- **Where the key might be hiding in the book itself:** The label lists, whose words are rare and simple in shape. They would hold single table entries.
- **How a program would try it:**
  1. Split every word into front, middle and end by a fixed rule (`qo`, `ch`, `sh`, ... then an `e` run, then `dy`, `y`, `in`, `m`, ...).
  2. For slot distance 1 and 2, measure how much one slot predicts another inside a word.
  3. Measure the same between slots in neighbouring words on the same line.
  4. Print the two numbers side by side.
- **What a hit would look like, and the chance test:** If slots are separate plain units, the within-word value should be about equal to the across-word value. Compare with a made-up text of the same shape whose words are whole units.
- **What would kill it:** The within-word value is far above the across-word value. That would mean words are real units, and this idea fails.
- **How sure, out of 100:** 6

**Idea 6**

- **Name:** The first sign of each line sets that line
- **What the system would be:** Each line starts a new round of the cipher, and the line's first sign tells which setting is used. The key is the table from first sign to setting.
- **What changes and where:** It changes per line. This fits the line being a real unit, the tie stopping at line ends, and `m` words at line ends.
- **Where the key might be hiding in the book itself:** The first sign of each line, and the first line of a paragraph, where `p` and `f` crowd.
- **How a program would try it:**
  1. For each page, take each line's profile, such as the share of words ending in `-dy`, the share starting with `qo`, and the line-end sign.
  2. Group lines by their first sign.
  3. Compute how much of the variation between lines is explained by the first sign.
- **What a hit would look like, and the chance test:** Shuffle first signs among the lines of the same page 10,000 times, so page effects stay in. The real value must beat 99% of them.
- **What would kill it:** The explained share is no higher than the shuffled share on pages with at least 40 lines.
- **How sure, out of 100:** 5

**Idea 7**

- **Name:** The margin stars as settings or counters
- **What the system would be:** Each star starts a block of text and tells which setting (or which count) applies. The stars look different, with red and ochre ones. The key is what colour or shape means. On folios 108v, 111r and 111v the stars keep a steady pace beside solid text, so they may count lines rather than mark paragraphs.
- **What changes and where:** It changes per block on the starred pages. This fits the 268 stars against 232 paragraphs.
- **Where the key might be hiding in the book itself:** The star's colour, its number of points, and the gap in lines between stars.
- **How a program would try it:**
  1. Measure each star's colour from the photograph.
  2. Cut each starred page into blocks at the stars.
  3. Compare the profile of blocks with red stars and blocks with ochre stars.
  4. Measure the line gap between stars on the three steady pages.
- **What a hit would look like, and the chance test:** The colour groups should differ more than shuffled colours within the page do. A fixed line gap on the steady pages would be a counter. The colour step needs a person to check the program's colour calls.
- **What would kill it:** Colour groups behave like shuffled ones, and line gaps vary freely.
- **How sure, out of 100:** 4

**Idea 8**

- **Name:** A shift of the alphabet once per folded sheet
- **What the system would be:** One list of signs in a fixed order, a different shift on each sheet (A becomes C on sheet 1, A becomes F on sheet 2). The key is the order plus the shift per sheet.
- **What changes and where:** It changes once per sheet. This is the sheet effect, read at sign level.
- **Where the key might be hiding in the book itself:** The order is the 57 verso ring, or the order the signs appear in on folio 1 recto. The shift is hidden in the first word of a sheet.
- **How a program would try it:**
  1. For each sheet, try every shift of each candidate sign order.
  2. Keep the shift that most raises the share of the sheet's words found in the rest of its stratum.
  3. Print the shifts per sheet, and whether the two leaves of a sheet agree.
- **What a hit would look like, and the chance test:** Non-zero shifts that the two leaves of a sheet share, more often than for fake sheets of random leaves.
- **What would kill it:** The best shift is zero for most sheets. The widely shared words such as `qokedy` and `daiin` suggest it is.
- **How sure, out of 100:** 4

**Idea 9**

- **Name:** A running key that restarts on every line
- **What the system would be:** Each line starts the key from its first step (as in a Vigenère or a progressive shift) and runs it along the line. The key is the keyword or shift rule.
- **What changes and where:** It restarts every line. The earlier "no repeating key" test ran across a continuous stream, where line lengths differ, so it would miss this.
- **Where the key might be hiding in the book itself:** The 17-sign ring as the key word.
- **How a program would try it:**
  1. For each period P from 2 to 40, number signs from the start of each line.
  2. Pool the signs by position modulo P.
  3. Compute how alike the signs within each pool are (the index of coincidence).
  4. Print the P with the highest score.
- **What a hit would look like, and the chance test:** Compare with shuffles of the signs inside each line, taking the best P in every shuffle too.
- **What would kill it:** The same word is spelled the same way at many different positions in lines. It is, which argues against this idea.
- **How sure, out of 100:** 3

**Idea 10**

- **Name:** A drawn count sets the page key
- **What the system would be:** The number of leaves, roots or flowers in the drawing sets the page's shift. The key is count equals setting.
- **What changes and where:** It changes per page. It would show only on pages with drawings.
- **Where the key might be hiding in the book itself:** The plant itself, counted by two blind people.
- **How a program would try it:**
  1. Count three features per page (roots, flowers, leaves).
  2. Compute four page statistics (for example, the share of words starting with `qo`).
  3. Compute rank correlation for each pair, after removing the sheet.
  4. Print the strongest.
- **What a hit would look like, and the chance test:** Shuffle counts among pages of the same sheet type, taking the best of all 12 pairs each time.
- **What would kill it:** No pair beats the shuffles.
- **How sure, out of 100:** 2

## 3. A key for each page?

The facts favour a key or setting per sheet, not per page. The two leaves of one sheet agree, and halves of one sheet that sit 9 leaves apart (folios 57 verso and 66 recto) share signs found nowhere else. The writing looks like it was done sheet by sheet.

A per-page setting is not ruled out. Plant pages have text wrapped around one drawing, with nothing in the drawing that obviously changes the writing. Against a per-page setting, pages on the same sheet look alike, which a per-page setting would have to match by luck.

Where it would most likely sit:
- The first word of the page.
- The first line.
- The first sign of the first line (the large drawn sign with a bar on many plant pages).
- The single signs in the margin (folios 66r, 75v, 76r).

I think a label or a drawn count is least likely.

The single best test is a prediction test. For each page, predict its profile (word endings, share starting with `qo`) from the first word and first line of its own page. Then predict it from a random page in the same section, style and scribe. If the first line wins, the first line carries the setting. If a sheet's other leaf wins, the setting belongs to the sheet.

## 4. Cribs

These are places to test, not matches.

1. **Folio 67 recto, right wheel.** The 12 rim words and 12 moon words. Guess: month names or numbers 1 to 12. Test: are all 12 words different, and do they change one part at a time? Does the nth moon word equal the nth rim word?
2. **Folio 68 recto, star wheel.** The label list, one label per line (I count 32 lines before the last line, so fix the star count first). Guess: day numbers 1 to 29. Test: the first and last labels for special shapes, and the one-part-at-a-time pattern.
3. **Folio 73 recto and 73 verso.** The 30 labels on each page, in the label lists. Guess: day numbers 1 to 30. Test: position-by-position alignment, with the shift paid for.
4. **Folio 57 verso, ring.** The 17-sign string (four copies). Guess: an alphabet or a count, with the two changed slots as season marks. Test: does the string's order match sign frequency, or match the single-sign column on folio 66 recto?
5. **Folio 66 recto, left column.** The single signs, with `x` appearing at three places. Guess: `x` marks a group of lines. Test: is the gap between `x` signs in lines about the same each time?
6. **Folio 75 verso.** The ten jars with two words each (the short-word list after the main paragraph in the typed text). Guess: name plus amount, or numbers. Test: pair the 20 words as drawn, then compare first words with second words, and look for a one-part-at-a-time pattern.
7. **Folio 65 recto.** The single label under the plant (typed as `otaim dam alam`). Guess: the plant's name. Test: do any of the three words occur in the first lines of the facing page or of plants with similar roots?
8. **Folio 88 recto.** The short label words next to the root pieces and the leaf pieces (the first six typed lines, then `otaldy oram dary okol sorory otyda`). Guess: one word for root and one for leaf. Test: group labels by the drawn part type, not by row.

## 5. If it is not a cipher

The procedure I find most likely is a scribe writing by copying and slightly changing earlier lines, mostly the line above or two lines above. That fits `qokedy` returning two lines down on the bathing pages, and the tie stopping at line ends.

The test: for every word, find its nearest earlier relative (one sign different) and record how many lines back it is. Self-copying shows sharp peaks at 1 and 2 lines back that vanish when lines are shuffled within the page. My best cipher idea (a word list per sheet) predicts no such peak, only a smooth fall-off by distance.

## 6. The one thing to do first

I would run the copy-distance test from section 5 on every page, because it is cheap and it splits the field. If sharp peaks at 1 and 2 lines back show up, most key ideas above are probably aimed at the wrong thing. If they do not, I would run Idea 1 (a different word list for each sheet), because it uses the strongest lead the project has: the sheet effect. Test it on a made-up self-copying text with the same sheet structure, so you know what matching noise looks like.