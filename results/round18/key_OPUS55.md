## 1. What I looked at

I saw all 27 contact sheets. I read section (b) in full and all 171 pages of typed text.

## 2. Ten ideas for finding a key

**1.**
- **Name:** A swap list for word endings, changed each sheet.
- **What the system would be:** The writer has one fixed scheme that turns content into words made of a beginning, a middle and an ending. This could be a code list or a table of syllables. Before starting each folded sheet, they pick a short swap list, kept on a slip or in their head. It says things like "on this sheet, write -dy where the scheme says -y, and -ol where it says -ar". The key is the base scheme plus each sheet's swap list.
- **What changes and where:** The swap list changes by sheet and stays fixed within one. That fits the lead that the two leaves of one sheet share spelling habits. It also fits why the same common words (daiin, chedy, ol, ar) turn up everywhere, only leaning differently. A swap moves a few forms. It does not scramble the whole alphabet. This escapes the "no repeating key of 2 to 120 signs" ruling, because nothing repeats along the text. It escapes the homophonic ruling because no plain letter is spread over many signs.
- **Where the key might be hiding in the book itself:** Most likely in the first line of the sheet's first page, the line with the `p` and `f` signs. Otherwise it is nowhere, kept in the head. Read it off by comparing that line's endings with the swap list the program finds.
- **How a program would try it:**
  1. Split each word into a beginning and one of the 12 commonest endings (y, dy, edy, eedy, aiin, ain, ol, or, al, ar, am, ey).
  2. Group the pages into sheets. Keep writing style and scribe fixed, and work only on the half of the open pages kept for exploring.
  3. For each leaf, find the one-for-one swap of the 12 endings that makes its word list match the pooled word list of its writing style best. Use a standard best-matching method on a 12-by-12 table of gains.
  4. Apply that swap to the other half of the same folded sheet, and score the gain in shared word types.
  5. Apply the same swap to a leaf from a different sheet in the same gathering and style, and score that too.
  6. Also check the "sum stays, split moves" pattern. For each pair of endings that get swapped, their combined share should stay steady from sheet to sheet while the split between them changes.
  7. Print, for each sheet, the swap found, the gain on the other half of its own sheet, and the gain on other leaves.
- **What a hit would look like, and the chance test:** A swap learned on one leaf helps the other half of its own sheet clearly more than it helps other leaves. The swapped pairs show the steady-sum pattern. Pay for the search's freedom with two comparisons. The first is fake sheets: two random leaves from different sheets in the same gathering and style, 1,000 draws. The second is text whose words are shuffled across the two leaves of each sheet. Fix the pass mark in advance.
- **What would kill it:** A swap learned on one leaf helps the other half of its own sheet no more than it helps any other leaf of the same style.
- **How sure, out of 100:** 8.

**2.**
- **Name:** Turning rings, set once per sheet.
- **What the system would be:** The writer uses three or four rings of sign groups drawn one inside another. Each ring holds beginnings, middles or endings, and is laid flat or cut as turning discs. Ramon Llull's turning figures were widely copied in the 1400s, and folio 57 verso looks like one drawn flat. To write one piece of content, the writer reads straight across the rings at a marked spot. The rings are turned to a new start for each sheet. The key is the order of groups on each ring plus each sheet's turn.
- **What changes and where:** The turn changes by sheet, possibly by line. Words with fixed slots (beginning, body, ending) are what such rings would make.
- **Where the key might be hiding in the book itself:** The rings of folio 57 verso. The order of groups on each ring would come from the 17-sign string. Each sheet's turn may be marked in the columns of folio 66 recto.
- **How a program would try it:**
  1. Cut each word into beginning (q, o, ch, sh, d, y, l, r, s, or none), middle and ending.
  2. Count beginning-by-ending pairs on each sheet.
  3. Search, with about 100,000 random-swap steps, for a circular order of beginnings and of endings that turns the pooled count table into a diagonal band. A band means pairs keep a steady distance around the rings.
  4. For each leaf, find the shift that fits the band best.
  5. Print each leaf's shift and whether the two halves of a sheet agree.
- **What a hit would look like, and the chance test:** The two halves of one sheet agree on the shift far more often than halves of different sheets, and the band is clear. Pay for the search's freedom by running the whole search again, order-finding included, 200 times. Each time, deal each word's ending out at random among the words of the same sheet. That keeps each sheet's counts but breaks the pairing.
- **What would kill it:** No circular order gives a band beyond the reshuffled runs.
- **How sure, out of 100:** 5.

**3.**
- **Name:** The single-sign columns as line settings.
- **What the system would be:** The writer turns a disc or picks a table row for each line, and notes the setting in the margin. Alberti's cipher disc of 1467 also used one marker sign to show a new setting. The key is the disc or table plus the noted sign for each line.
- **What changes and where:** The setting changes by line. That fits the line being a real unit and the tie stopping at the line end.
- **Where the key might be hiding in the book itself:** The left-margin single signs beside the text lines of folio 66 recto (y, o, s, sh, d, f, x, …). The single signs that sit between lines on folio 75 verso (s, l, l, o, r, s) and folio 76 recto (s, d, q, s, o, l, k, r, s).
- **How a program would try it:**
  1. Do one careful reading of the photographs to record which text line each margin sign sits beside, done by two counters working blind.
  2. For each marked line, take its first sign, its commonest sign and its ending counts.
  3. Before looking at the scores, fix a small set of rules: the margin sign equals the first sign; the margin sign sits a fixed number of steps from the first sign along the 17-sign order; the margin sign is the commonest sign in the line.
  4. Score each rule. Then shuffle the margin signs among the lines of the same page 10,000 times and score again.
  5. Print the real score against the shuffles.
- **What a hit would look like, and the chance test:** One rule beats 99.9% of shuffles, using a multiple-test correction for the small number of rules. The shuffles are the chance test.
- **What would kill it:** The photographs show the column is not beside its lines (for example, it is a separate list), or no rule beats the shuffles. Warning: there are only about 45 marked lines, so only a strong rule can show up.
- **How sure, out of 100:** 6.

**4.**
- **Name:** The 17-sign ring as the order on a turning alphabet.
- **What the system would be:** The string written four times round the ring is the sign order on a disc. The writer steps a known number of places along it for each line, paragraph or sheet. The key is the ring order plus the step rule.
- **What changes and where:** The setting changes by line, paragraph or sheet. The steps do not repeat with a fixed period, so this escapes the period ruling. The plain-letter ruling still means this step must sit on top of a scheme that turns one piece of content into several signs.
- **Where the key might be hiding in the book itself:** Folio 57 verso, read as o l d r v x k m f/p v t r y c with its variants. Folio 66 recto, the other half of the same sheet and sharing its two unique signs, may hold the step list.
- **How a program would try it:**
  1. Number each ring sign by its place on the ring.
  2. For every line, take the first sign that is on the ring. Only o, l, d, r, k, t, y, f, p and m are common in running text.
  3. Work out the step from line to line within a paragraph, from paragraph to paragraph, and from sheet to sheet.
  4. Score how bunched the steps are: the share taken by the commonest step.
  5. Repeat with 100,000 random orders of the same ring signs.
  6. Print the rank of the real order for each of the three units.
- **What a hit would look like, and the chance test:** The real order lands in the top 0.1% for one unit, with the same winning step across sections. The random orders are the chance test.
- **What would kill it:** The real order ranks near the middle on all three units.
- **How sure, out of 100:** 4.

**5.**
- **Name:** A two-part grid code with row headings reshuffled each sheet.
- **What the system would be:** A square table. Each plain letter is written as a row group (the word's beginning) plus a column group (its ending). The row and column headings are reshuffled for each sheet. The key is the grid plus each sheet's heading order. This escapes the many-spellings ruling only if that test used one fixed table. Pooling across sheets would blur a table that changes per sheet, so this version must be tested inside sheets.
- **What changes and where:** The headings change by sheet.
- **Where the key might be hiding in the book itself:** The single-sign columns of folio 66 recto read as heading lists. The first line of each sheet.
- **How a program would try it:**
  1. For each sheet, count beginning-by-ending pairs.
  2. Sort each sheet's row totals and column totals by size.
  3. Compare the sorted shapes across sheets, and also the unsorted ones.
  4. Fit the sorted shape to letter-count shapes of Latin, Italian, German, Czech and Occitan.
  5. Print how far apart the sheets are when sorted and when unsorted, plus the best-fitting language.
- **What a hit would look like, and the chance test:** Sorted shapes agree across sheets much better than unsorted ones. Run the same steps on fake sheets, and on a known text enciphered with a per-sheet grid planted by the project, to show the test can find one.
- **What would kill it:** Inside a sheet, most beginning-and-ending pairs never occur. A two-part letter code fills most of its common cells, so a mostly empty table rules this out.
- **How sure, out of 100:** 3.

**6.**
- **Name:** The paragraph's opening sign as a marker for the paragraph.
- **What the system would be:** The first word of a paragraph, with its tall `p`, `f`, `t` or `k` sign, says which column or table to use for that paragraph, like a marker group in later ciphers. The key is what each opening sign stands for.
- **What changes and where:** The setting changes by paragraph. It fits `p` and `f` crowding into first lines.
- **Where the key might be hiding in the book itself:** The first word of each paragraph.
- **How a program would try it:**
  1. Label each paragraph by its opening tall sign.
  2. Work out the ending and beginning counts of the rest of the paragraph.
  3. Within each sheet, measure whether paragraphs with the same opening sign are more alike than paragraphs with different ones.
  4. Shuffle the labels among paragraphs of the same sheet 10,000 times and measure again.
  5. Print the real score against the shuffles.
- **What a hit would look like, and the chance test:** The real score beats 99.9% of shuffles, with the sheet held fixed. The shuffles are the chance test.
- **What would kill it:** There is no effect once the sheet is held fixed.
- **How sure, out of 100:** 5.

**7.**
- **Name:** The ring labels as day numbers.
- **What the system would be:** The 30 figures on a ring page are the days of a sign. Each label is a number written in a number code made of sign groups. The labels of folio 70 verso part 2 look like changes rung on one word (otaly, otal, otald, otaldar, otaldy). The key is the table of number groups.
- **What changes and where:** The table is the same across ring pages. Each page's starting point may differ.
- **Where the key might be hiding in the book itself:** The ring labels themselves.
- **How a program would try it:**
  1. List each open ring page's labels in ring order.
  2. Measure the spelling distance between neighbouring labels and between random pairs.
  3. For each pair of ring pages, try all 30 starting points and both directions (60 ways to line them up). Score how alike label k on one page is to label k on the other.
  4. Keep the best line-up for each pair.
  5. Print the best line-ups and whether one line-up fits all pages.
- **What a hit would look like, and the chance test:** One line-up fits all pages, or a sign grows steadily round the ring. Pay for the 60 line-ups by shuffling labels within each page 10,000 times and keeping the best of 60 each time.
- **What would kill it:** No line-up beats the shuffles, and neighbouring labels are no closer than random pairs.
- **How sure, out of 100:** 5.

**8.**
- **Name:** The margin stars as a setting or a counter.
- **What the system would be:** Each star marks a step in a setting: a new row, or one of two settings shown by star type. The key is what each star type stands for.
- **What changes and where:** The setting changes at each star. There are 268 stars against 232 paragraphs, and the stars keep a steady pace on folios 108 verso, 111 recto and 111 verso. That suggests a unit smaller than a paragraph.
- **Where the key might be hiding in the book itself:** Star type. The photographs show stars with a red centre and plain stars, with and without tails. Also star position by line.
- **How a program would try it:**
  1. Record each star's line and type, with two counters working blind.
  2. Test whether text features after each star (ending counts, first word) differ by star type, with the page held fixed.
  3. Test whether stars beside solid text fall at lines where the text changes more than at other lines.
  4. Print both results against the controls.
- **What a hit would look like, and the chance test:** Star type or star position goes with a change in the text. Pay for it by moving stars to random lines on the same page, keeping the count, 10,000 times.
- **What would kill it:** Neither star type nor star position goes with anything in the text.
- **How sure, out of 100:** 3.

**9.**
- **Name:** A new setting at each line start, shown by the line's own first sign.
- **What the system would be:** The same as idea 3, but the setting marker is the line's first sign inside the text, not a margin sign. This is Alberti's use of a marker sign. It must sit on top of a scheme that writes one piece of content as several signs, because the text is too easy to guess for a plain letter-for-sign code.
- **What changes and where:** The setting changes by line.
- **Where the key might be hiding in the book itself:** The first sign of each line.
- **How a program would try it:**
  1. For each line, take its first sign.
  2. Measure how much the first sign predicts the beginnings and endings in the rest of the line.
  3. Shuffle first signs among lines that hold the same place in a paragraph on the same sheet, and measure again.
  4. Print the real score against the shuffles.
- **What a hit would look like, and the chance test:** A clear link beyond what the line's place already explains. The shuffles are the chance test.
- **What would kill it:** There is no link once place in the paragraph and sheet are held fixed.
- **How sure, out of 100:** 3.

**10.**
- **Name:** Labels and captions as each page's keyword.
- **What the system would be:** A drawn thing's label, or a page's one caption, is the keyword that sets the swap list for nearby text. This builds on the finding that labels turn up on their own page a little more than chance. The key is the rule from keyword to swap list.
- **What changes and where:** The keyword changes by page or by drawing.
- **Where the key might be hiding in the book itself:** The labels, and single captions such as folio 65 recto's three words.
- **How a program would try it:**
  1. Take out the label words from the text first, so the known word-level effect cannot count.
  2. Test whether the signs in a page's labels are over-used in that page's text, compared with its section.
  3. Repeat with labels taken from another page of the same section.
  4. Print the real result against the swapped-label results.
- **What a hit would look like, and the chance test:** The page's own labels clearly beat labels from other pages of the same section.
- **What would kill it:** There is no sign-level link once the label words are taken out.
- **How sure, out of 100:** 3.

## 3. A key for each page?

A key for each sheet is better supported than a key for each page, and it can only be a mild one.

For it: the two leaves of one sheet share spelling habits. In the strokes section, the page spelling leans are in the ink. The line and the paragraph are real units. Folios 66 recto, 75 verso and 76 recto have single signs placed in the margin beside lines. Folio 57 verso has a ring that looks like a disc.

Against it: a setting that changed each page would make the two leaves of a sheet differ, which is the opposite of what was found. The commonest words appear on nearly every page, so any setting cannot reshape the whole alphabet. At most it shifts a few word forms. The herbal pictures give each page one plant and almost no labels, so there is little room on the page for a written setting.

Where a setting would most likely sit:
- The first line of a sheet's first page, the line with the `p` and `f` signs. This is the most likely place.
- The margin sign columns.
- A count of something drawn. This is the least likely, because the recipe-row picture counts showed no strong link.

The best single test is the one in idea 1. Learn a swap list on one leaf, then score it on the other half of the same sheet against leaves from other sheets in the same style. Then check that the swapped pairs keep a steady combined share. A one-for-one swap leaves that sign; a gradual habit change does not.

## 4. Cribs

None of these is a claimed match. They are places to test.

1. Folio 67 recto, part 1. Twelve short ring words close the page: otaldy, otoky, seeaiir, ykees ary, sosaiir, oteey dar, yto daiir, sheosam, ykeeody, okeol sal, okeey sar, dalary. Guess: month or sign names in order. Test all 12 starting points in both directions.
2. Folio 67 recto, part 2. Words beside the 6 dark and 6 pale moons. Guess: two kinds, such as waxing and waning, or day and night. Test whether the dark-moon words share a part that the pale-moon words lack.
3. Folio 70 verso part 1 (two fish), folio 70 verso part 2 and folio 71 recto (dark and pale ram), folio 73 recto (a crawling creature) and folio 73 verso (an archer). Guess: the sign's name in the book-script word nearest the centre figure. Test with a per-page code. The earlier test ruled out only one shared code across all pages.
4. The same ring pages, all 30 ring labels. Guess: day numbers 1 to 30. Test label k against label k across pages (idea 7).
5. The 29-star wheel on the folio 68 star pages. Guess: 29 or 30 day-names or star names. Test the 29 labels in ring order for a counting pattern.
6. Folio 68 recto. The labels beside the drawn sun face and the crescent moon. Guess: "sun" and "moon". Test the label touching each figure, and whether the two share a part with the matching labels on folio 67 recto.
7. Folio 75 verso. Ten jars, each holding two words. Guess: a shared second word (such as "jar" or "water") with ten different first words, or the numbers 1 to 10. Test the ten second words for sameness.
8. Folio 65 recto. One three-word caption on a whole-page plant: otaim dam alam. Guess: the plant's name. Test it as a name under a per-page code.
9. Folio 57 verso. The 17-sign ring written four times. Guess: an alphabet or the numbers 1 to 17 in order. Test whether the variants between the four copies (f against p, I against c) behave like letter variants.
10. Folio 86 verso, parts 3 to 6. Four text blocks laid out as quarters around a circle. Guess: the four directions, seasons or elements. Test the first words: tchedy, opos, pcheypchdar, pshdal.

## 5. If it is not a cipher

The procedure I find most likely is copy-and-change: each new word is copied from one just written nearby and altered a little, one sheet written in one sitting. Each sitting has its own altering habits. This would give the sheet effect, the repeat of the word just before, and line-sized units.

Test: under copy-and-change, a word's closest relative should sit earlier in writing order far more often than later. Under the sheet-swap cipher, there is no such one-way lean. Measure that lean against real texts and planted ciphers of the same shape.

## 6. The one thing to do first

Run the transfer test from idea 1 on the half of the open pages kept for exploring, with the pass mark fixed in advance. Learn each leaf's best swap of the 12 commonest endings. Score it on the other half of the same folded sheet, and on leaves from other sheets in the same gathering, style and scribe. Then check whether the swapped pairs keep a steady combined share from sheet to sheet.

I'd run this first for three reasons. It builds on the project's strongest lead, the sheet. It runs in minutes on a laptop. And it is the one test that tells "a setting changed at each sheet" (a one-for-one swap, combined share steady) apart from "the writer's habits drifted between sittings" (no swap pattern). The project cannot yet tell those two apart.

If it passes, it should then go into the frozen test on the held-back leaves.