## 1. What I looked at

I saw all 27 sheets. I read your findings in full. I scanned the typed text and checked particular pages against the photographs, but I did not read all 171 pages word by word.

## 2. Does the text look salted?

Short answer: something changes from sheet to sheet, and the line and the paragraph are real units. I see no clear sign of a page-level or word-level setting. A plain explanation also fits: different sittings, inks or scribes. I'm not sure the data can tell that apart from a deliberate salt.

| Unit | For | Against | Chance (out of 100) that a setting is reset or changed here |
|---|---|---|---|
| Sheet | Leaf f26r/f26v is an island of `-edy` words (`qokedy`, `cheedy`, `ytedy`) inside a run of `daiin chol chor` leaves (f25v, f27r). Leaves f39r to f40v are full of `okar`, `qokar` and `ar aiin`, then f41r to f43v switch to `qokedy`, `qotedy` and `chedy`. f58r and f58v are both `-al` and `-am` heavy (`otalam`, `qokaly`, `dalar`). f55r and f56r differ sharply (`okar or aiin` against `chol chor kchol`). | Ten or more leaves (f75r to f84v) all read `qokain / qokeedy / shedy / qol`, with little change between them. The early plant leaves are alike over a long run. I can't see which leaves share a sheet, so I can't check the pairs myself. | 60. Some of that is surely "one sitting", so I'd put the chance of a deliberate salt at about 20. |
| Page (front or back of one leaf) | Nothing clear. | Front and back of one leaf look alike: f33r/f33v, f39r/f39v, f58r/f58v, f75r/f75v, f76r/f76v. A setting that changed on every page would split them. | 15 |
| Paragraph | The first word of a paragraph is its own class. On bathing and star pages it is almost always `p-`: `pol-`, `pch-`, `psh-` on f76r, f77r, f79r, f79v, f103r, f104r. Other lines start with `s`, `q`, `d`, `y`, `o`, `l`. This matches your finding that `p` and `f` crowd into the first line. On f103r the first words are `pchedal`, `pocharal`, `podar`, `polchedy`, `pcheam`, `pcholkchdy`. Page-first words start with `t`, `k`, `p` or `f` nearly every time (f1r `fachys`, f2r `kydainy`, f3r `tsheos`). | On f76r about ten paragraphs begin `po-` or `pch-`, yet every body reads `qokeedy / shedy / chedy`. The body does not flip when the opening word changes. | 45 |
| Line | The tie between neighbouring words stops at the line end, `m` words sit at line ends, and lines on f26r differ in how dense the `-edy` words are. Margin signs sit beside lines on f66r, f75v and f76r. | A fixed rule such as "line starts and ends are special" gives the same effects with no changing setting. | 40 for a setting that changes per line. 80 that the line is a real unit. |

## 3. Eight ways a salt could have worked in the 1400s

I'm not sure how common changing-table ciphers were before about 1460. The cipher disc is known from the 1460s, so ideas 5 and 7 would be late. The scores are my chance that this is the actual mechanism. They add up to well under 100 because "no salt" stays likely.

### 1. Word-to-word carry-over, reset at each line

- Fixed part: one substitution table.
- Changing part: each word's setting is the last sign of the word before it. At a line start the setting comes from the first sign of the line or from the margin sign.
- How it is chosen and recovered: the reader just looks at the word before. A fixed start word or the margin sign covers the first word of a line.
- Prediction: the word-pair table (last sign of a word, first sign of the next) is strong inside lines, and its shape shifts from one sheet to the next. Line-first words use only a few first signs.
- Program test:
  1. Build the pair table inside lines for each leaf.
  2. Compare tables across leaves.
  3. Group lines by first sign or margin sign and compare their tables.
- Chance test: shuffle word order inside each line, and shuffle which words start lines. Use the best score over all groupings tried.
- Would kill it: the tables are the same on every sheet, and line-first words are no narrower than chance.
- Chance: 14.

### 2. First word of a paragraph is a setting word, not text

- Fixed part: one table.
- Changing part: the row, set per paragraph by its first word.
- How it is chosen and recovered: the scribe opens each paragraph with a code word. The reader reads that word and picks the row. Your first-line finding fits this.
- Prediction: first words are rare elsewhere and follow their own sign rules. Paragraphs whose first words share a start (`pol-` against `pch-`) differ in their body spelling when the page is held fixed.
- Program test:
  1. Group paragraphs by the first two signs of the opening word.
  2. Measure ending and beginning profiles of the lines below.
  3. Compare groups within the same page.
- Chance test: shuffle the opening-word class among paragraphs on the same page. Use the maximum over all groupings tried.
- Would kill it: body habits are the same for every opening-word class, and the opening words occur in bodies at ordinary rates.
- Chance: 12.

### 3. A small menu of settings (a key sheet)

- Fixed part: a short list of settings, about 4 to 17.
- Changing part: each sheet takes one entry from the list.
- How it is chosen and recovered: folio 57 verso (f57v) shows the 17-sign string four times round a ring, with small changes between copies (`f` becomes `p`, `I` becomes `c`). f66r has a column of single signs. These could be the list, and a sheet would name its entry.
- Prediction: leaves fall into a few clumps rather than drifting smoothly. The same clump recurs on leaves far apart (the `-edy` island f26, then f33 and f34, f41 to f43).
- Program test:
  1. For each leaf, build a profile of word endings and beginnings.
  2. Remove section and scribe.
  3. Fit 1 to 20 clumps and pick the best by BIC (a score that penalises extra clumps).
- Chance test: simulate smooth drift along the folio order with the same word counts, and refit.
- Would kill it: one smooth drift fits as well, or the clumps follow page order only.
- Chance: 10.

### 4. A margin sign per line

- Fixed part: one table.
- Changing part: the row for each line.
- How it is chosen and recovered: the lone sign beside the line (the columns on f66r, f75v, f76r) is the setting, and the reader looks left.
- Prediction: the margin sign predicts the line's first sign, last sign, or `-edy` and `-ain` rate.
- Program test: tabulate margin sign against those features on the three pages (about 100 lines).
- Chance test: shuffle margin signs among lines on the same page.
- Would kill it: no link, or the margin signs repeat the next line's first sign by habit only.
- Chance: 8. Power is low because there are only three pages.

### 5. First sign of the sheet sets the disc turn

- Fixed part: a disc alphabet.
- Changing part: its starting turn, per sheet.
- How it is chosen and recovered: the first sign of the first word (the tall looped sign, sometimes with a bar over it) is the index mark. The reader sets the disc to it.
- Prediction: leaves with the same first sign, or first two signs, share spelling habits even on different sheets.
- Program test:
  1. Group leaves by the first word's first sign, then by the first two signs.
  2. Compare spelling similarity between same-sign leaves on different sheets and different-sign leaves.
  3. Keep section and scribe fixed.
- Chance test: shuffle first-sign labels among leaves inside the same section and scribe. Take the maximum over the choices tried.
- Would kill it: the effect vanishes once sheet is fixed.
- Chance: 8.

### 6. Calendar order

- Fixed part: one table.
- Changing part: the setting steps round a list of 12, 29 or 30 as pages go by.
- How it is chosen and recovered: a count of leaves from a marked start. The wheels give the numbers: 12 moons on f67r, 29 stars on one wheel, 30 figures on f73.
- Prediction: leaf-by-leaf spelling summaries repeat at distance 12, 29 or 30, but not at 11, 13, 28 or 31.
- Program test: take one spelling number per leaf in folio order and compute autocorrelation at those lags.
- Chance test: shuffle leaf order inside each section, and pay for the lags tried.
- Would kill it: no repeat at those lags.
- Chance: 5. The original leaf order may be scrambled, and I'm not sure.

### 7. Place of the leaf in its nest

- Fixed part: one table.
- Changing part: the row, set by how far the leaf sits from the centre fold of its gathering.
- How it is chosen and recovered: the scribe wrote sheet by sheet before nesting. The reader counts leaves from the fold.
- Prediction: leaves at the same depth in different gatherings are alike.
- Program test: compare same-depth leaf pairs across gatherings with different-depth pairs.
- Chance test: shuffle depth labels within each gathering.
- Would kill it: your own check pointed to the sheet itself rather than depth, for the plant leaves.
- Chance: 5. I can't see the gathering layout myself.

### 8. A number counted off the drawing

- Fixed part: one table.
- Changing part: the row, set by a count of leaves, roots, petals or stars.
- How it is chosen and recovered: the reader counts the same thing on the picture.
- Prediction: pages with the same count share word endings.
- Program test:
  1. Two blind counters count one pre-chosen item.
  2. Group pages by the count.
  3. Compare spelling profiles.
- Chance test: shuffle counts among pages in the same section and scribe. Pay for the three or four items tried.
- Would kill it: counters disagree, or there is no link.
- Chance: 4. Your picture-count test on the recipe pages found nothing, and readers of the text alone barely notice a change of subject.

## 4. Candidate salts you can actually see

| What | Where | Unit it would set | How to test |
|---|---|---|---|
| First word of the page | Every plant page, for example f1r `fachys`, f2r `kydainy`, f3r `tsheos`, f9r `tydlo`, f10r `pchocthy` | Leaf | Group by first one or two signs, compare spelling across sheets |
| First sign with a bar or flourish over it | f9v, f10v, f14v, f20v, f21r, f106v | Page or paragraph | Compare with unmarked first signs |
| First word of each paragraph | f75r, f76r, f79r, f79v, f103r, f104r | Paragraph | Page-matched shuffle (idea 2) |
| Star in the margin (268 against 232 paragraphs) | f103r to f116v, also f58r and f58v | Paragraph | Star colour (red or ochre) and number of points against the opening word class |
| Lone word or list at the top of the text | f41v `keeredal`, f57v `dairal`, f77r, f77v, f82v, f84r | Page | Do these words predict the page's endings? |
| Column of single signs beside lines | f66r, f75v, f76r | Line | Idea 4 |
| 17-sign string four times round a ring | f57v | Sheet (f57v with f66r) | Compare the four copies, and the signs shared with f66r (`x` and others) |
| Count of stars, rays, petals, figures on a wheel | f67r (12), f67v and f68r (stars), f73r and f73v (30) | Wheel | Do wheel-label endings follow position round the ring? |
| Count of leaves, roots, flowers | Any plant page, for example f3r, f20r, f39v | Page | Idea 8 |
| Number of jars and roots per row | f88r, f100r, f101v | Row | Does the row's label class change with the count? |
| Label next to a figure | Zodiac f70v to f73v (`otal-`, `otar-`, `okar-` families), f68r | Figure and the text near it | Does the second sign of a label cycle round the ring? |
| Later page numbers in the corner, small numbers lower right | f16v, f17v, f24v, f40v | None (probably a later hand) | Use as a control, not a setting |
| Flower colour | f9v, f10r, f21v | Page | Quick extra check |
| Position in the gathering and front or back of the leaf | All | Leaf | Idea 7 |

## 5. Undoing a salt without knowing it

### Method A: find the sign-for-sign swap between sheets

1. Take each leaf or sheet and keep the word types with their counts.
2. For every pair (A, B), search for the swap of signs that makes B's word list most like A's.
   - Start with the cheapest swap: slide the order of the signs round (about 20 to 25 slides). This is the "disc turn" case.
   - Then try general swaps, using hill-climbing or simulated annealing (a search that sometimes accepts worse steps).
3. Score = overlap of word frequencies after the swap, compared with the score before the swap.
4. Chance test: for each pair, make 200 fake pairs by splitting a pool of words at random between two units, then run the same search. This pays for the freedom of the search.
5. Count pairs that beat chance at p below 0.01, and compare with the count among shuffled sheet labels.
6. Closure check: swap(A to B) followed by swap(B to C) should equal swap(A to C). A chain of consistent swaps is hard to get by luck.
7. Before trusting it, plant a known salt in fake text and check the search finds it, as you did for repeating keys.

### Method B: compare units by features a swap cannot change

1. For each unit, compute facts that stay the same under any sign swap:
   - word shapes (`qokedy` is "six different signs"; `chedy` is "five different signs");
   - how many word types differ from another by one sign;
   - repeat counts of the same word nearby.
2. Compare units on those, and also on raw spelling.
3. A salt predicts that raw spellings differ across sheets while the swap-proof facts match.
4. Calibrate: apply a random sign swap to a unit and confirm raw distance rises while the swap-proof distance stays put.
5. Chance test: shuffle sheet labels inside section and scribe, then compare the ratio (raw distance divided by swap-proof distance) for same-sheet pairs against different-sheet pairs.

## 6. The one thing to do first

Run idea 2: group the paragraphs by how their first word begins (`pol-`, `pch-`, `psh-`, `pcho-`, and so on) and test whether the lines below differ in their word endings. Do it with the page held fixed, by shuffling the opening-word class among paragraphs on the same page. Take the maximum over every grouping you try, and report that. It uses text you already have and needs no new counting. About 232 starred paragraphs plus the plant paragraphs give enough data. Explore on the exploring half, then spend the confirming half once, and say plainly that it is no longer fresh. If this is flat, drop ideas 2 and 5 and move to the pair table by line (idea 1). If it shows something, Method A can then tell you whether the changing part works like a sign swap.