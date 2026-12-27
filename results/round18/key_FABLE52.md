## 1. What I looked at

I saw all 27 of the 27 sheets and read the findings and all the text. The photographs are small, so I could not check counts myself and I use the project's counts.

## 2. Ten ideas for finding a key

### 1
- **Name:** The first sign of a line is that line's setting.
- **What the system would be:** The writer turns each line of content into words with a table that has several columns. Before each line they pick a column and write its mark as the line's first sign, joined onto the first word. The key is the table plus what each mark means. The text suggests this: lines open with `dshedy`, `sshedy`, `yshedy`, `lshedy`, `tshedy`, and `shedy` alone is a common word.
- **What changes and where:** The setting changes every line, which fits the tie stopping at the line end. The table itself could be fixed for a sheet, which fits the sheet lead.
- **Where the key might be hiding in the book itself:** The first sign of every line. Folio 66 recto may show the same marks written apart: about 31 single signs in the margin beside 32 lines.
- **How a program would try it:**
  1. Drop each paragraph's first line.
  2. For every other line, split off the first sign when the rest is a word seen elsewhere.
  3. Describe the rest of the line: share of `k` against `t`, length of `e` runs, share of each ending (`dy`, `aiin`, `ol`, `ar`, `al`).
  4. Measure how much the first sign tells you about those numbers.
  5. Check whether the first signs repeat with a fixed gap of 1 to 10 lines.
  6. Print the measure, the chance spread and the best gap.
- **What a hit would look like, and the chance test:** The first sign predicts the rest of the line better than 99% of runs where first signs are shuffled among lines of the same page. Run the same thing on wrapped prose and on the text-maker's output.
- **What would kill it:** The first sign tells nothing about the rest of its line beyond the first word.
- **How sure, out of 100:** 28.

### 2
- **Name:** The margin columns are settings written out.
- **What the system would be:** On a few pages the writer noted the setting for each block of lines in the margin, as a working aid. The key is the meaning of each margin sign.
- **What changes and where:** By line on folio 66 recto, and by block of two to five lines on folios 75 verso and 76 recto.
- **Where the key might be hiding in the book itself:** Folio 76 recto has nine margin signs (`s d q s o l k r s`). Folio 75 verso has six (`s l l o r s`). Folio 66 recto has the long column and 15 margin words. Folios 57 verso and 66 recto lie side by side on one face of the opened sheet, if leaf 57 is the first leaf of the pair.
- **How a program would try it:**
  1. A person records from the photographs which line each sign sits beside.
  2. The program describes each block as in idea 1.
  3. It compares blocks with the same sign against blocks with different signs.
  4. It tries a fixed list of about 20 simple links (margin sign equals the line's first sign, last sign, commonest sign, or the next line's first sign).
  5. It checks whether the column is a steady walk round the folio 57 verso ring.
  6. It prints each link with its chance value.
- **What a hit would look like, and the chance test:** Same-sign blocks are more alike than 99% of runs with the signs shuffled among blocks, after correcting for the 20 links. There are only about 46 blocks, so only a strong effect can show.
- **What would kill it:** The alignment shows the signs do not sit one to a line or block, or no link beats the shuffle.
- **How sure, out of 100:** 18.

### 3
- **Name:** The ring on folio 57 verso is a disc, and its order makes the tie.
- **What the system would be:** A disc with rings of signs (such discs were in use from the early 1300s). After each word, the writer steps a fixed number of places round the ring from the word's last sign to choose how the next word starts. The key is the ring order and the step.
- **What changes and where:** The ring is one for the book. The step could be set for each sheet. The walk restarts on each line.
- **Where the key might be hiding in the book itself:** The 17-sign string, written four times. The second ring lists `aiin`, `ar` and `dar` as single items, which hints that those groups are one unit each.
- **How a program would try it:**
  1. Give each ring sign a place from 0 to 16. Try each choice for the repeated signs, and treat `f` and `p` as one place.
  2. For each pair of neighbouring words inside a line, compute the step from last sign to first sign.
  3. Measure how far the steps pile up on a few values, beyond what the signs' own frequencies give.
  4. Repeat for each sheet.
  5. Print the pile-up score and the favoured step.
- **What a hit would look like, and the chance test:** The ring order scores above 99% of 10,000 random orders of the same signs, and one or two steps carry most of the tie.
- **What would kill it:** The ring order scores in the middle of the random orders.
- **How sure, out of 100:** 12.

### 4
- **Name:** The first tall sign of a paragraph is a four-way setting.
- **What the system would be:** Each paragraph opens with `p`, `t`, `k` or `f`. That sign picks one of four tables or modes. In the first line, `p` and `f` are dressed-up forms of `k` and `t` (`qopchedy` beside `qokchedy`). The key is what the four signs select.
- **What changes and where:** By paragraph. This fits `p` and `f` crowding into first lines.
- **Where the key might be hiding in the book itself:** The first sign of each paragraph and of each page.
- **How a program would try it:**
  1. Record each paragraph's first sign.
  2. In lines two onward, count `k` against `t`, and the endings.
  3. Test whether the first sign predicts those counts.
  4. In first lines, swap `p` for `k`, then for `t` (and the same for `f`). Count how many swapped words appear in the same paragraph's body.
  5. Print which swap wins for each paragraph.
- **What a hit would look like, and the chance test:** The first sign predicts the body better than 99% of shuffles of first signs among paragraphs on the same sheet. The swap recovers more body words than a dummy swap (`k` for `t`) does on body lines.
- **What would kill it:** The first sign is unrelated to the body, and swapped words match nothing.
- **How sure, out of 100:** 20.

### 5
- **Name:** One card of spellings for each sheet.
- **What the system would be:** The writer has a table giving several allowed spellings for each unit of content. For each sheet they work from one card or column. The key is the table and which card each sheet used.
- **What changes and where:** By sheet, which is the sheet lead itself. The setting cannot change the whole alphabet, because the same common words (`daiin`, `ol`, `chedy`) run through the book. It can only shift choices between near-twin spellings.
- **Where the key might be hiding in the book itself:** Possibly the first line of the sheet's first page. I'm not sure it is written down at all.
- **How a program would try it:**
  1. List pairs of words that differ by one small change (`e` or `ee`, `k` or `t`, `ol` or `or`, `ch` or `sh`).
  2. For each sheet, compute its preference in each pair family.
  3. Fit two models: a few fixed cards (1 to 8) that sheets pick from, or a smooth drift through the book.
  4. Score both on left-out pages.
  5. Print the best number of cards and which sheets share one.
- **What a hit would look like, and the chance test:** The card model beats the drift model, and the same card returns on sheets far apart. Compare with a made-up book where preferences drift smoothly.
- **What would kill it:** Preferences change smoothly with place in the book and never return. That would point to one sitting after another.
- **How sure, out of 100:** 22.

### 6
- **Name:** The two writing styles are two keys for one system.
- **What the system would be:** Currier A and Currier B put the same kind of content through two tables. The plant pages exist in both styles, so they work like the same subject written twice. The key is the small set of rewriting rules between the two.
- **What changes and where:** By scribe or by run of gatherings.
- **Where the key might be hiding in the book itself:** Nowhere on a page. It would be recovered by comparing plant pages in the two styles.
- **How a program would try it:**
  1. Take the 300 commonest words of each style's plant pages.
  2. From a fixed menu of about 500 rules (swap one sign group for another at the start, middle or end of a word), pick up to six that make the most A words equal B words of similar rank.
  3. Print the rules and the share of text matched.
- **What a hit would look like, and the chance test:** The matched share is well above the same search against B with its words scrambled (keeping length and frequency), and near the match between two random halves of A.
- **What would kill it:** The best rules match no more than the scrambled version.
- **How sure, out of 100:** 15.

### 7
- **Name:** Each word is a number that points into a list.
- **What the system would be:** The writer keeps a numbered list of words or syllables. Each number is written as a word built in slots, like a tally: a start (`o`, `qo`, `y`), a tall sign, a run of one to three `e`, an ending, and a run of one to three `i`. The key is the slot values and the list.
- **What changes and where:** One number system for the book. The list could differ by section.
- **Where the key might be hiding in the book itself:** Labels in drawn order, where plain counting is likely: the 30-figure rings, the twelve moon words, the ten vessels.
- **How a program would try it:**
  1. Split every label into the slots.
  2. For each of about 200 fixed ways to turn slots into a number, compute how well value follows position round the wheel. Try every start point and both directions.
  3. Print the best assignment for each wheel.
- **What a hit would look like, and the chance test:** One assignment gives a rising count on several wheels, better than 99% of runs with label order shuffled inside each wheel. This differs from the "plain numbers" ruling because it treats whole words as numbers on ordered lists. I'm not sure exactly what the earlier numbers test and the day-count test covered; if they did this, drop it.
- **What would kill it:** No assignment orders any wheel better than shuffles.
- **How sure, out of 100:** 10.

### 8
- **Name:** The message is in the change from the word before.
- **What the system would be:** The writer keeps the last word in mind and writes the next as "same", "one more `e`", "swap `k` and `t`", "new ending" or "new word". The change carries the content. The key is the meaning of each change.
- **What changes and where:** Memory runs word to word and resets at the line start. This fits the tie, the line-end cut and the repeated words in Currier B. It differs from the nine memory ciphers ruled out because the memory is a whole word and it resets each line.
- **Where the key might be hiding in the book itself:** Nowhere obvious. It would be a rule kept in the head.
- **How a program would try it:**
  1. For each word after the first in a line, classify its change from the word before into about 12 kinds.
  2. Compute how ordered the stream of changes is.
  3. Print the frequency list of changes and pairs of changes.
- **What a hit would look like, and the chance test:** The stream is more ordered than 99% of runs with words shuffled inside lines, and looks like a small alphabet in use. Compare with the text-maker's output and a real coded text.
- **What would kill it:** The stream looks the same as the shuffled one.
- **How sure, out of 100:** 8.

### 9
- **Name:** `ok` and `ot` at the start of a label mark a two-way property.
- **What the system would be:** A label is a mark for the kind of thing, then an item word. The key is what `ok`, `ot` and the rarer starts stand for.
- **What changes and where:** The same across the wheel pages. `otaly`, `okeody` and `otedy` come back on several pages, which speaks against a key for each page in the labels.
- **Where the key might be hiding in the book itself:** Labels on folios 70 verso, 71 recto, 73 recto and 73 verso.
- **How a program would try it:**
  1. Two people, not seeing the labels, record for each figure: inner or outer ring, clothed or not, in a tub or not, which way it faces.
  2. The program cross-counts label start against each property.
  3. It prints each table with its chance value, corrected for the number of properties.
- **What a hit would look like, and the chance test:** One property goes with `ok` or `ot` in the same direction on most pages, beyond labels shuffled inside each ring.
- **What would kill it:** No property goes with the label start.
- **How sure, out of 100:** 12.

### 10
- **Name:** The margin stars count units that paragraphs hide.
- **What the system would be:** The content comes in numbered entries. Each star marks an entry, and the paragraph breaks are only layout. The key is where entries truly start, and maybe the kind of star.
- **What changes and where:** By entry. This fits 268 stars against 232 paragraphs.
- **Where the key might be hiding in the book itself:** The star column, above all folios 108 verso, 111 recto and 111 verso. The stars look like two kinds (dark centre, pale centre). I'm not sure at this size.
- **How a program would try it:**
  1. A person records each star's line and kind.
  2. The program computes the gaps between stars in lines.
  3. It compares lines beside a star with other lines: first sign, `p` and `f` rate, last word.
  4. It tests star kind against first sign.
  5. It prints the gaps and the differences.
- **What a hit would look like, and the chance test:** Star lines differ from other lines on the three solid-text pages, beyond 99% of runs with star positions shuffled on the page.
- **What would kill it:** Stars are evenly spaced and unrelated to the text beside them.
- **How sure, out of 100:** 15.

## 3. A key for each page?

A setting for each sheet is possible. A full key for each page is unlikely.

For it:
- The sheet lead: something that shapes spelling was fixed one sheet at a time.
- Nearly every plant page opens with a one-off word starting with a tall sign.
- First lines are dressed differently, with `p` and `f`.
- The ring and the sign column share one sheet.

Against it:
- The same common words run through every page of a style, so no page changes the whole alphabet.
- Wheel labels reuse the same words across pages.
- No repeating key was found.
- The biggest change in the book follows scribe and style, not page.

Where it would sit: most likely the first word or first line of the page, less likely a count of something drawn. The plant itself is least likely, since spelling follows the sheet, not the picture.

The single best test:
1. On all sheets but one, learn a link from first-line features (which tall sign, `e` or `o` core, ending) to the spelling leanings of the rest of the page.
2. Predict the left-out sheet.
3. Compare with first lines shuffled among pages of the same gathering and style.

## 4. Cribs

These are places to test. None is a match.

1. Folio 67 recto, twelve moons. Guess: twelve months or signs. Test the twelve rim words (`otaldy` to `dalary`) for a run of four neighbours sharing an ending, as September to December do.
2. Folio 67 recto, six dark and six pale moons. Guess: a two-way mark. Test whether the six dark-moon words share a sign feature the pale ones lack.
3. Folio 70 verso, the page with two fish, 30 labels. Guess: days 1 to 30. Test the labels in ring order with idea 7.
4. Folios 70 verso and 71 recto, the two pages with a ram-like animal, 15 labels each. Guess: two halves of one 30. Test whether the second 15 continue the first or repeat them.
5. Folio 73 recto and verso, 30 labels each, both typed as 4, 16 and 10. Guess: the same count twice. Test label by label at the same position.
6. Folio 75 verso, ten vessels with two words each (the 20 words from `okshy` to `otoly`). Guess: 1 to 10, or amount and thing. Test first words of pairs against second words.
7. Folios 82 recto and 84 recto, twelve labels each. Guess: the same twelve as the moons. Test the three lists of twelve for the same order under any turn.
8. Folio 57 verso, four figures and four copies of the string. Guess: four. Test whether the two places where copies differ (`f` or `p`, and the last sign) split the quarters two and two.
9. The wheel with 29 stars and 29 labels. Guess: days of a moon month. Test its labels in order with idea 7.
10. Plant pages with blue flowers against those without. Guess: a colour word. Test for any word more common on blue-flower pages, shuffling pages inside each sheet group.

## 5. If it is not a cipher

The most likely procedure is self-copying: the writer makes each new word by copying a word already on the open sheet and changing it a little. This needs no tool and fits the repeats and the sheet lead. A card with holes over a table is first described in the 1500s, which is late.

The test: after removing each sheet's spelling leanings, compare the ranked list of common words across sheets. A cipher with a sheet setting should give matching lists. Self-copying should give lists that still differ sheet by sheet.

## 6. The one thing to do first

Run idea 1. It asks whether the first sign of a line tells you anything about the rest of that line, once the first word is set aside. It uses all the running text, needs no hand coding, and runs in seconds. Its chance test is clean: shuffle first signs among lines of the same page. It also bears on ideas 2, 4 and 5, because a line setting that works would give the margin columns and paragraph openers something to be checked against. Fix the pass mark before running, and run it on the exploring half first, because the confirming half is no longer fresh.