## 1. What I looked at
I looked at all 27 contact sheets. I read the findings in section (b) and all of the typed text.

## 2. Ten ideas for finding a key

1.
- **Name:** A swap card that changes with each sheet
- **What the system would be:** The writer has one fixed way of writing (signs and word shapes). They also keep a small card listing about ten pairs of signs that look or work alike, for example the two tall looped signs `k` and `t`, `p` and `f`, `ch` and `sh`, `a` and `o`, `e` and `o`, and `l` and `r`. Before writing a flat sheet, they tick some pairs, and on that sheet every ticked pair is written the other way round. The key is the list of pairs plus the ticks for each sheet.
- **What changes and where:** It changes once per sheet. This is the simplest system that gives "the two leaves of a sheet share spelling habits". It does not repeat every so many signs, so the ruling on repeating keys does not touch it. It also does not give several signs for one common letter, so the homophonic ruling does not touch it either.
- **Where the key might be hiding in the book itself:** The first word of the first page of each sheet. The red marks in the left margin of f1r, which show in the photograph beside the starts of paragraphs. Or nowhere at all, if the writer kept it in their head.
- **How a program would try it:**
  1. Take the book's sheets within one section and one writing style.
  2. For each sheet, try all 1,024 tick patterns over 10 sign pairs.
  3. For each pattern, rewrite the sheet and measure how close its word list and its two-sign pairs come to the rest of the same section and style (a standard distance between two frequency lists).
  4. Keep the best pattern and how much it helped.
  5. Then test the patterns against each other. If sheet A needs swaps S_A and sheet B needs S_B, then A should match B best under the swaps in exactly one of S_A or S_B. Print, for each sheet, its best pattern, its gain, and how many three-sheet groups fit together this way.
- **What a hit would look like, and the chance test:** Real sheets gain more than 95% of fake sheets, and the patterns fit together across three-sheet groups more often than the fake ones. A fake sheet is two leaves from the same gathering, section and style that are not on one sheet. The fake sheets get the same 1,024 tries, so the search's freedom is paid for. A second control is a made-up text whose habits drift slowly with no swaps.
- **What would kill it:** Real sheets gain no more than fake ones. That would mean the sheet effect is a change in how often signs are used, not signs trading places.
- **How sure, out of 100:** 12

2.
- **Name:** A table picked by the first sign of each line
- **What the system would be:** The writer has a small table with several rows. At the start of each line, the first sign written picks a row. Within the line, each word's beginning is chosen from that row according to how the word before it ended. That is what makes neighbouring words lean on each other. At the end of the line the writer stops and starts again from the top. The key is the table.
- **What changes and where:** It changes by line. This fits the fact that the tie between neighbouring words stops at the line end. The nine ciphers with memory that were ruled out (first half only) carried their memory straight across the text. This one starts again every line, and it makes a new prediction: the first sign of a line changes the tie inside that line.
- **Where the key might be hiding in the book itself:** The first sign of each line. The `p` and `f` signs crowded into first lines of paragraphs could be stronger row choices.
- **How a program would try it:**
  1. Label each line by its first sign, or by the kind of tall sign in its first word.
  2. Build the tie table (how the end of one word goes with the start of the next) separately for each label.
  3. Measure how much better the tie is predicted once the label is known, over and above the page.
  4. Print the tables for each label and the gain.
- **What a hit would look like, and the chance test:** The gain is above 99% of runs where the labels are shuffled among lines of the same page. It must show up in both halves of the open pages.
- **What would kill it:** Splitting by the first sign of the line adds nothing beyond the page.
- **How sure, out of 100:** 10

3.
- **Name:** A setting word at the start of each paragraph
- **What the system would be:** The first word of each paragraph (the one with the tall `p`, `f`, `t` or `k` sign) is a setting word taken from a short list. It tells the reader which version of the spelling rules the paragraph uses, much like an indicator group (a group at the head of a message saying which key it uses). The key is the list of setting words and what each one changes.
- **What changes and where:** It changes by paragraph, nested inside the sheet. On the starred pages, a star could mark a change of setting rather than a paragraph. That would explain 268 stars against 232 paragraphs, and the stars keeping a steady pace beside solid text on f108v, f111r and f111v.
- **Where the key might be hiding in the book itself:** The first word of each paragraph, and the margin stars on f103r to f116r.
- **How a program would try it:**
  1. Group paragraphs by the tall sign in their first word and by that word's ending.
  2. For each paragraph, measure its spelling profile: the `k`/`t` mix, the `edy`/`aiin` mix and the `ch`/`sh` mix.
  3. Test whether the group predicts the profile once the page and the sheet are allowed for.
  4. On the starred pages, look for points where the profile changes, and check whether stars sit at those points.
- **What a hit would look like, and the chance test:** The group predicts the profile better than 99% of shuffles of the group labels within each page. The change points line up with stars better than with the same number of randomly placed marks.
- **What would kill it:** Paragraph starts show no profile change beyond normal line-to-line wobble.
- **How sure, out of 100:** 9

4.
- **Name:** The ring of 17 signs on f57v as the order of a disc
- **What the system would be:** The 17-sign string written four times round the ring on f57v is the order of signs on a turning disc. To set a sheet, the writer turns the disc a set number of steps and writes each sign as the one that many steps further on. Signs not on the disc stay as they are. The key is the disc order (written on the page) and the number of steps for each sheet. The four copies differ (the ninth sign is `f` in two copies and `p` in two), which may mean four settings.
- **What changes and where:** It changes by sheet, as in idea 1, but the swaps are no longer free: the ring fixes them, so there is much less search freedom.
- **Where the key might be hiding in the book itself:** The ring on f57v. Also f66r, the other half of the same sheet, which shares two signs seen nowhere else.
- **How a program would try it:**
  1. For each sheet, try all 17 turns of the ring order as a substitution.
  2. Score each turn by how close the rewritten sheet comes to the rest of its section and style.
  3. Repeat with 1,000 random orders of the same signs.
  4. Print the best turn per sheet and where the ring order ranks among the random orders.
- **What a hit would look like, and the chance test:** The ring order gives a bigger best-turn gain than 99% of the random orders. The random orders are the price of the search.
- **What would kill it:** The ring order does no better than random orders.
- **How sure, out of 100:** 5

5.
- **Name:** The columns of single signs as line-by-line settings
- **What the system would be:** On f66r the photograph shows a column of words and single signs in the left margin, each beside a line of text. On f76r and f75v, single signs (`s`, `d`, `q`, `o`, `l`, `k`, `r`) sit beside particular lines. Each marginal sign could be the setting used for the line next to it. The key is what each sign changes.
- **What changes and where:** It changes by line, on these pages at least.
- **Where the key might be hiding in the book itself:** The marginal signs themselves.
- **How a program would try it:**
  1. Using the photographs, match each marginal sign to the line beside it.
  2. Check whether the sign turns up in that line's first word.
  3. Check whether the sign changes the line's mix of signs or its tall sign.
  4. Print the sign-to-line table.
- **What a hit would look like, and the chance test:** The link is stronger than in 99% of runs where the marginal signs are shuffled among lines of the same page. There are few lines, so only a strong link can show; a "nothing" result is weak.
- **What would kill it:** No link at all, with the signs re-checked against the photographs.
- **How sure, out of 100:** 6

6.
- **Name:** Ring labels as serial numbers in an ordered code list
- **What the system would be:** The writer has a code list laid out as a grid of word beginnings by word endings (for example `o`/`ok`/`ot`/`y` beginnings against `-eey`/`-al`/`-ar`/`-dy` endings). A number or a day is written as one cell of the grid. Days 1 to 30 then march through the grid in order. The key is the grid order.
- **What changes and where:** It is the same for the whole book (labels only).
- **Where the key might be hiding in the book itself:** The labels round the rings: 30 figures on each side of f73, the 29 stars and 29 labels on one wheel, and the 12 rim words on f67r1.
- **How a program would try it:**
  1. Split each label into a beginning, a middle and an ending using the book's usual word grammar.
  2. For each ring, read the labels in order round the ring.
  3. Count how often a neighbour changes exactly one part, and whether the changes run in a steady order.
  4. Print the ring with each step marked.
- **What a hit would look like, and the chance test:** Neighbours share structure more than in 99% of random reorderings of the same ring, and more than labels from other rings put in random order. The zodiac-name test tried names under a plain code. This test uses only order, so it escapes that ruling.
- **What would kill it:** Neighbouring labels are no more alike than random pairs.
- **How sure, out of 100:** 7

7.
- **Name:** A spelled-out code whose groups depend on position in the word
- **What the system would be:** Each plain letter is written as a group of signs. Each letter has three forms: one for the start of a word, one for the middle and one for the end. That makes the text easy to guess, gives words their fixed shape, and makes single labels begin with "start" forms such as `o` far more often. The key is the table of letters against their three forms.
- **What changes and where:** It is the same for the whole book. Idea 1 could sit on top of it. The spelled-out cipher ruled out "as we built it" had one form per letter wherever it fell in the word; this design is different, and the project's own benchmark says other designs cannot yet be detected.
- **Where the key might be hiding in the book itself:** The single-sign columns on f66r, f75v and f76r could be the start forms written alone.
- **How a program would try it:**
  1. Cut each word into units (for example `qo`, `k`, `ee`, `dy`), with each unit tagged by its slot.
  2. Treat each (unit, slot) as one symbol.
  3. Run a standard hill-climbing letter solver against letter-pair statistics for Latin, Italian and German.
  4. Print the best score and the top 20 words it produces.
- **What a hit would look like, and the chance test:** The real text scores above 99% of controls: the same solver run on the units shuffled within lines, and on a made-up text with the same unit counts. It must be judged against the Copiale result, where 91% was still only "partly read".
- **What would kill it:** The real text scores no better than the shuffled controls in any of the three languages.
- **How sure, out of 100:** 6

8.
- **Name:** A shared code list plus a short list for each sheet
- **What the system would be:** Most words come from a code list shared by the whole book. Each sheet also has its own small extra list for the things that sheet deals with. That would explain the mix of heavy reuse and many words used only once. The key is the shared list plus the extra list for each sheet.
- **What changes and where:** The extra list changes by sheet.
- **Where the key might be hiding in the book itself:** The labels. 96 of 143 recipe labels never occur in running text, which fits words from a sheet's own list.
- **How a program would try it:**
  1. Take the rare words (used 2 or 3 times in the book).
  2. Ask whether their repeats fall on the same sheet more often than chance.
  3. The two leaves of one sheet sit far apart in reading order, so a same-sheet excess cannot come from neighbouring pages.
  4. Print the rate per section and style.
- **What a hit would look like, and the chance test:** The same-sheet rate is above 99% of fake sheets. A second control is leaves on neighbouring sheets of the same gathering, which stand for "written at about the same time".
- **What would kill it:** Rare words come back on neighbouring sheets just as often as on the same sheet.
- **How sure, out of 100:** 6

9.
- **Name:** A day-of-the-month setting taken from the ring labels
- **What the system would be:** Each sheet is written on a set day. The setting for that day is the label for that day on a ring page, and it is written at the head of the sheet. The key is the ring of labels.
- **What changes and where:** It changes by sheet.
- **Where the key might be hiding in the book itself:** The 30-label rings (f70v to f73v), matched against the first words of pages and paragraphs on text sheets.
- **How a program would try it:**
  1. For each sheet, take the first words of its pages and paragraphs.
  2. Count exact matches, and matches with one sign different, against the ring labels.
  3. Print the matches.
- **What a hit would look like, and the chance test:** More matches than against a control set of equally rare running-text words with the same lengths. The recipe-label test did not try the zodiac ring labels.
- **What would kill it:** The match rate equals the control.
- **How sure, out of 100:** 4

10.
- **Name:** A setting taken from a drawn count
- **What the system would be:** The number of leaves or flowers drawn on the sheet's first page, taken modulo a small number (the remainder after dividing), sets a turn of the tall signs. The key is the rule that turns the count into a setting.
- **What changes and where:** It changes by sheet.
- **Where the key might be hiding in the book itself:** The plant drawings.
- **How a program would try it:**
  1. Get blind counts of leaves, flowers and roots for each herbal sheet, from two counters working separately.
  2. Correlate the count's remainder (dividing by 2 to 6) with the sheet's `k`/`t` and `p`/`f` lean.
  3. Print the best correlation for each divisor.
- **What a hit would look like, and the chance test:** The best correlation is above 99% of runs with the counts shuffled among sheets, with all 5 divisors and 3 counts paid for.
- **What would kill it:** Nothing beyond chance, or the counters disagree with each other.
- **How sure, out of 100:** 2

## 3. A key for each page?
Yes, a setting for each sheet is possible, and it is the best-supported version. A setting for each page is less likely.

For it:
- The two leaves of a sheet share spelling habits even with section, style and scribe held fixed.
- The first line of a paragraph is special.
- The line is a unit that starts afresh.
- Some pages carry marginal single signs beside lines (f66r, f76r, f75v).
- f1r has red marks in its left margin, visible in the photograph.

Against it:
- There is no repeating key.
- Writing style and scribe change spelling more than the sheet does.
- "Written in one sitting" explains the sheet effect without any key.
- Readers given the text alone barely notice changes of subject.

Where a setting would sit, from most to least likely:
1. The first word of the sheet's first page or paragraph.
2. The `p` and `f` signs in first lines.
3. Marginal signs.
4. A label.
5. A drawn count, which is least likely because counts vary page by page while the effect is by sheet.

The best single test: an unfolded sheet has two sides. [passage about a held-back leaf removed] If the sheet was written flat in sittings, the pages on the same side should match each other better than pages on opposite sides. A setting for the whole sheet predicts all four pages match equally well. This test has no free choices to pay for.

## 4. Cribs

| Page | Guess | Words to test against |
|---|---|---|
| f67r1 | 12 months, or the numbers 1 to 12, in order | The 12 short labels from `otaldy` to `dalary`, read round the rim |
| Star wheel with 29 stars and 29 labels | Days 1 to 29 of a moon month | Its 29 labels, in order round the wheel |
| f73r and f73v | Days 1 to 30, split across two rings | The 30 figure labels on each side, and whether day 1 falls in the same place |
| f70v, f71r, f73r, f73v | The sign that the central animal suggests | The word beside the central animal, against the ring labels and the first word of the outer ring text |
| f67v2 | Four quarters, directions or seasons | The labels at the ends of the four arms of the cross |
| f68v1 | A count of 8, against the eight-petalled blue centre | The 8 short label lines, from `dair apeeety dy` to `oteodain sam` |
| f68v2 | A count of 12 | The 12 two-word labels, from `otey dalar` to `choteey dary`, against the sectors drawn |
| f75v | A list or count of ten | The ten pairs of words inside the ten vessels |
| f88r, f89r | Words meaning "root" and "leaf" | Labels beside roots against labels beside leaves, grouped by kind of part across pages, not by row |
| f57v | An alphabet or number order | The ring of 17 signs against the order of signs in the inner ring text |

On f88r and f89r, the earlier row-label test grouped labels by row. This test groups them by kind of plant part, so it asks a different question. In every row of the table, I'm not sure the guess is right; these are places to test, not matches.

## 5. If it is not a cipher
The most likely procedure is copying and changing. In one sitting per flat sheet, the writer makes each new word by copying a recent word with a small change.

The test is the sides-of-the-sheet test from section 3, extended to distance. Copying predicts that likeness fades with distance in writing order, and that pages on the same side of the flat sheet are more alike. A key for each sheet predicts the same likeness on all four pages, with a sharp step at the edge of the sheet.

## 6. The one thing to do first
Run the sides-of-the-sheet test first. [passage about a held-back leaf removed] Use the same spelling-habit measure as the sheet test, with section, style and scribe held fixed, and judge the result against fake sheets.

It has no settings to search, so there is no freedom to pay for. It also uses the strongest lead the project has. Its answer decides between "written in sittings" and "a setting for each sheet", and so decides whether ideas 1, 4, 8 and 9 are worth running at all. Fix the pass mark in advance, run it on the exploring half, and add it to the held-back plan.