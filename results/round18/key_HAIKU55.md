## 1. What I looked at

I looked at all 27 contact sheets. I read the findings in full and went through the typed text, but I did not check every line of all 171 pages one by one.

## 2. Ten ideas for finding a key

1. **Name:** Line reversal (writing every second line backwards)
   - **What the system would be:** The writer wrote odd lines left to right and even lines right to left, the way some scribes wrote alternate-direction lines (boustrophedon). The key is one rule: which lines are reversed. To undo it, you reverse those lines back.
   - **What changes and where:** The rule is the same for the whole book, but it applies line by line. It fits the fact that the tie between words stops at the line end, because a reversed line would put the tie at the other end.
   - **Where the key might be hiding in the book itself:** Any multi-line page, especially the dense text pages with the margin stars (sheets 182 to 198, such as 103r and 111r). Check whether the m-final words that sit at line ends stay at line ends after reversal.
   - **How a program would try it:** For each page, reverse every second line, then count word pairs that cross a line break and word pairs inside a line. Score each version by the ratio of observed to expected pairs. Compare the original, the reversed version, the reverse-every-line version, and a version with shuffled line order. Print the four scores per page and in total.
   - **What a hit would look like and the chance test:** A hit is a reversed version where pairs across line breaks score as high as pairs inside lines, and clearly higher than the original. The chance test is the shuffled line order and the all-lines-reversed version, run on the same pages.
   - **What would kill it:** Reversing alternate lines leaves the across-break score where it was, or lower than shuffled line order.
   - **How sure, out of 100:** 18. The line-break test already showed that word ties do not cross a line break as written. It did not test reversed lines, so this idea is not ruled out by it.

2. **Name:** Star-marked key change
   - **What the system would be:** Each margin star marks a point where the writer changed the key, perhaps a new shift or a new alphabet. The text between two stars uses one key. To undo it, you need the key for each star-to-star stretch.
   - **What changes and where:** The key changes at each star, so it changes every few lines, not every page or sheet. This fits the 268 stars against 232 paragraphs: the stars are not just paragraph marks.
   - **Where the key might be hiding in the book itself:** The steady star pace on 108v, 111r and 111v (sheets 193 to 195), and the margin stars on 103r to 116r.
   - **How a program would try it:** For each star, take the 40 signs before and the 40 signs after it. Measure how different their sign counts are (a standard test of how far counts differ from chance). Do the same at random points with the same spacing between them. Print the average difference for stars and for random points.
   - **What a hit would look like and the chance test:** A hit is a clearly larger change in sign counts at the stars than at the random points, after a correction for running many tests. The chance test is random points at the same spacing, plus star positions shuffled within each page.
   - **What would kill it:** The star points show no more change than the random points.
   - **How sure, out of 100:** 15.

3. **Name:** Ring-step key that resets for each sheet
   - **What the system would be:** The writer uses the 17 signs on folio 57 verso as a ring. The key is a start point on the ring and a step size. Each plain sign moves the pointer by the step, and the writer writes the sign under the pointer. At each new folded sheet, the start point is set again. To undo it, you need the ring order, the step and the start point for each sheet.
   - **What changes and where:** The key stays fixed inside a sheet and resets at each sheet boundary. The two leaves of a sheet share spelling habits, which fits a reset per sheet and not per page.
   - **Where the key might be hiding in the book itself:** The 17-sign ring on folio 57 verso (sheet 113). The first sign of the first leaf of each sheet may be the start point.
   - **How a program would try it:** For each sheet, map its signs to ring positions and skip signs not on the ring. For each step from 1 to 16 and each start point from 1 to 17, count how often neighbouring signs differ by that step on the ring. Print the best step and start point for each sheet, and the score.
   - **What a hit would look like and the chance test:** A hit is one step that stands out in a sheet, with a score above the best of the 16 steps on shuffled sheets. The chance test is the same search on shuffled text and on random sheets of the same length.
   - **What would kill it:** The best step on each sheet scores no better than the best step on shuffled sheets.
   - **How sure, out of 100:** 12. The period test ruled out repeating keys of 2 to 120 signs across the book. A key that resets at each sheet escapes that test, but short sheets might still show a repeat, so check that too.

4. **Name:** Label codes by kind of drawing
   - **What the system would be:** Labels are codes for kinds of drawn things. A bath jar always gets the same label, and a wheel always gets the same label, on whatever page it appears. The key is the code list for each kind.
   - **What changes and where:** The code is the same across the book. It differs by drawing kind, not by row or page.
   - **Where the key might be hiding in the book itself:** The ten bath jars on folio 75 verso (sheet 135), each with two words. Compare them with the jar labels on the other bath pages (sheets 134 to 152), and the wheel labels on folio 67 recto.
   - **How a program would try it:** Tag each label by hand with a drawing kind (bath jar, wheel, star, root, flower, leaf). For each pair of labels, measure how alike they are (shared first two signs, shared ending). Compute the average similarity for pairs within one kind and for pairs across kinds. Print the ratio.
   - **What a hit would look like and the chance test:** A hit is a within-kind similarity clearly above the across-kind similarity. The chance test is 1,000 shuffles of the kind tags, and the ratio is judged against those.
   - **What would kill it:** The within-kind and across-kind similarity are the same.
   - **How sure, out of 100:** 12. The row tests grouped labels by row only. Grouping by kind of drawing is a different test.

5. **Name:** Shared rare signs as a sheet start key
   - **What the system would be:** The two leaves of each sheet share two rare signs that appear nowhere else. The writer used that pair as the key for the whole sheet, one sign for the shift and one for the alphabet choice.
   - **What changes and where:** The key changes per sheet.
   - **Where the key might be hiding in the book itself:** The two shared rare signs on folios 57 verso and 66 recto (sheets 113 and 118). Look for the same pair at the same place on the other sheets.
   - **How a program would try it:** List the signs that occur on both leaves of each sheet and nowhere else in the book. For each sheet, note whether those signs sit at the same position in the first line of both leaves. Count how often the same pair appears on several sheets.
   - **What a hit would look like and the chance test:** A hit is the same rare pair in the same position on several sheets. The chance test is the same count with the leaf pairs shuffled across sheets.
   - **What would kill it:** The shared rare signs do not recur at matching positions.
   - **How sure, out of 100:** 10.

6. **Name:** Twelve rim words as a cycling index
   - **What the system would be:** The twelve words round the rim of the moon wheel on folio 67 recto are a list. The writer's text starts a new line with each word in turn, so the list works as a cycle of twelve.
   - **What changes and where:** The index changes by line, and it cycles through twelve values.
   - **Where the key might be hiding in the book itself:** The twelve rim words on folio 67 recto (sheet 120). Look at the start of each line in the text pages.
   - **How a program would try it:** Take the twelve rim words and search the whole text for each one as the first word of a line. Record the gaps between occurrences of each word. Check whether the gaps are regular, for example twelve lines apart.
   - **What a hit would look like and the chance test:** A hit is rim words that appear at line starts at regular gaps, more often than sets of twelve random labels. The chance test is 1,000 random sets of twelve labels from elsewhere in the book.
   - **What would kill it:** The rim words are scattered with no regular gaps.
   - **How sure, out of 100:** 10. This is an open item in the project list, so it is not ruled out.

7. **Name:** Paragraph count mod k
   - **What the system would be:** The first-line p and f signs are a counter. Paragraph number mod k sets the key for that paragraph, so the same key comes back every k paragraphs.
   - **What changes and where:** The key changes by paragraph and repeats every k paragraphs.
   - **Where the key might be hiding in the book itself:** The first lines of paragraphs on the text pages, marked by p and f signs.
   - **How a program would try it:** Number the paragraphs in book order. For each k from 2 to 12, group the paragraphs by number mod k. Test whether the p and f count, or the first sign, differs between groups more than chance. Print the best k.
   - **What a hit would look like and the chance test:** A hit is one k with clear group differences. The chance test is the same search on shuffled paragraph order.
   - **What would kill it:** No k beats the shuffled order.
   - **How sure, out of 100:** 8.

8. **Name:** Single-sign margin column as a key sign
   - **What the system would be:** Each single sign in the left margin sets the key for the text line beside it. The writer used that sign as a shift.
   - **What changes and where:** The key changes by line, and only on lines with a margin sign.
   - **Where the key might be hiding in the book itself:** The single-sign columns on folio 66 recto (sheet 118) and the margin lines on folio 75 verso (sheet 135).
   - **How a program would try it:** For each line that has a margin sign, record the sign and the text line's sign counts. Group lines by margin sign and test whether the counts differ between groups more than with shuffled margin signs.
   - **What a hit would look like and the chance test:** A hit is a clear difference between groups, which disappears when the margin signs are shuffled.
   - **What would kill it:** The margin sign does not predict the line's sign counts.
   - **How sure, out of 100:** 8.

9. **Name:** Folio number as a key
   - **What the system would be:** The leaf number is the key. The writer shifted each leaf by its own number, or by the number modulo some value.
   - **What changes and where:** The key changes for every leaf.
   - **Where the key might be hiding in the book itself:** The folio numbers written in the top corners of the text pages (for example 33r, 34r and 35v on sheets 064 to 068).
   - **How a program would try it:** For each leaf with a known number n, and for each k from 2 to 30, group leaves by n mod k. Test whether the sign counts differ between groups more than with shuffled leaf numbers. Print the best k.
   - **What a hit would look like and the chance test:** A hit is one k with clear group differences, which vanish with shuffled numbers.
   - **What would kill it:** No k beats the shuffled numbers.
   - **How sure, out of 100:** 6.

10. **Name:** Fixed sign swap between the two leaves of a sheet
    - **What the system would be:** One leaf of each sheet is a copy of its partner with a fixed sign-for-sign swap. The key is that swap table.
    - **What changes and where:** The swap changes per sheet.
    - **Where the key might be hiding in the book itself:** The matched leaf pairs of each sheet, such as 57 verso and 66 recto.
    - **How a program would try it:** For each sheet pair, line up the two leaves line by line. Count the pairs (sign on leaf A, sign at the same place on leaf B). Print the ten most common pairs for each sheet.
    - **What a hit would look like and the chance test:** A hit is a sign that maps to one partner sign in most of its uses, and the same mapping on several sheets. The chance test is the same count with the line alignment shuffled.
    - **What would kill it:** No sign dominates its pairs, and the pairs look random.
    - **How sure, out of 100:** 6.

## 3. A key for each page?

Some things speak for a key per sheet or per page. The two leaves of a sheet match in spelling, which points to a key set once per sheet. The first lines of paragraphs are crowded with p and f signs, which could be a setting at the start of each paragraph. The margin stars keep a steady pace on some pages, which could mark a setting.

Some things speak against it. The wheel pages (folio 67 recto and folio 70) show their counts of twelve, twenty-nine and thirty on each page, which suggests the picture sets the content and not a hidden setting. The line-end pattern also suggests the line is the unit, not the page.

The most likely place for a setting is the first sign of the first line of each sheet's first leaf, or the first sign of a paragraph. The single best test is the sheet-shuffle test: if a per-sheet key is real, the spelling match should follow the sheet pairing and not any other grouping of leaves.

## 4. Cribs

Each crib is a place where the picture gives a count or a word that the text should contain. Each is a place to test, not a match.

- **Folio 67 recto (sheet 120):** twelve moon faces and twelve rim words. Test: are the twelve rim words all different, and do their endings repeat?
- **Folio 57 verso (sheet 113):** a string of 17 signs written round a ring. Test: does that 17-sign string appear as a word or part of a word in the running text?
- **Folio 75 verso (sheet 135):** ten bath jars with two words each. Test: do the twenty jar words appear in the running text of the bath pages, and do the ten pairs repeat?
- **Folios 70 verso and 71 recto (sheets 126 to 128):** rings of thirty figures. Test: do the labels around the ring number thirty, and do the paragraphs on the same page number thirty?
- **Folio 103 recto (sheet 182):** margin stars down the left side. Test: count the stars and the paragraphs on the page; do they match?
- **Folio 111 recto (sheet 194):** star marks at a steady pace beside solid text. Test: compare the star count with the line count.
- **Folio 66 recto (sheet 118):** a left-margin column of single signs. Test: does the number of single signs equal the number of paragraph starts on the page?
- **Folio 88 recto (sheet 160):** roots with labels above them. Test: does the number of labels equal the number of root-shaped drawings?

## 5. If it is not a cipher

The procedure I find most likely is a scribe's exercise: a model alphabet or set of common signs written round a ring, then copied out in lines. Copying would produce spelling habits that follow the copyist's sheets, with errors that build up within each sheet. A cipher would produce a key that repeats in a fixed pattern. The test: track the spelling changes across the book. Copy drift should grow and reset with each sheet, while a key should follow its own step rule.

## 6. The one thing to do first

Run the line-reversal test (idea 1) first. It takes one script and a short run on the text pages. It tests whether the line is the real unit of the text, which the project's line-end facts suggest, and it has not been tested before. If reversing alternate lines makes the across-break ties look like the rest of the text, the line is a unit of the procedure, and the star test and the sheet test should be run on that basis.