# Could the text be a list?

Follow-up, 26 December 2026. Exploratory. No decoding was tried. Only the first ("explore") half of the open
leaves was used. The second ("check") half and the held-back leaves were never loaded.

## The answer

Mostly no. The book's lines do not behave like the entries of a dictionary, a glossary, a sorted catalogue or
an inventory.

- A dictionary or a sorted catalogue puts lines that start alike next to each other. The book does the
  opposite: a line starts with the same sign as the line above about half as often as chance (others found
  this first; see "What was known before").
- Headwords are used once each. In the book about half of all line-first words come back as line-first
  words elsewhere. In a real glossary 1% to 2% do.
- An inventory repeats one marker word ("item") at the head of every line. The book has no such word. Its
  most place-bound words stand in one place in at most about 4% of lines.
- On the ten frozen measures, none of the list texts we built lands nearer the book than texts we already
  had. The one real list we already held, the 1753 plant catalogue, was the farthest of the seven texts scored in follow-up 8.

Still open: a list in a cipher that hides headwords and markers. Also open: a list whose entries run over
several lines, so that a line is not an entry. Our tests are weak there. See "What is still open".

## How sure

| Statement | How sure | Why |
|---|---|---|
| It is not a list sorted or grouped by first sign, one entry a line | About 19 in 20 | Lines that follow each other share a first sign less than chance (0.07 against 0.12 in A, 0.09 against 0.14 in B). A sorted glossary scores near 1.0, and an alphabetical herbal index 0.6 to 0.9. |
| It is not a glossary with one unique headword at the start of each line | About 9 in 10 | 46% (A) and 56% (B) of line-first words come back as line-first, against 2% in a real glossary. A cipher that gives a word several spellings would make headwords more unique, not less. |
| It is not an inventory with a set word at each line start | About 9 in 10 | No word is near that. The made-up inventory has "item" first in 100% of lines. |
| Paragraph-first words act a little like headings | Weak, Currier B only | In B they are seen elsewhere less often than like words (39% against 57%). But with the first sign taken off they are ordinary words, and 23% come back as paragraph-first words. |
| No list text we built is nearer the book than texts we already had | Sure, for these texts | Both Currier languages, every layout and cipher. |

## What was done

Part 1 (`src/lists_book.py`, `src/lists_book_extra.py`) looked straight at the book. Currier A and Currier B
were kept apart, using paragraph lines only. Every number was set against a shuffle that keeps everything
else the same (1,000 shuffles for the first test, 200 for the rest). The same tests were run on texts whose
answer we know:

- a real glossary, one entry a line;
- the same glossary run on into the book's line lengths;
- a made-up inventory, one entry a line;
- a real herbal index, one entry a line;
- Latin prose run on into the book's line lengths.

Part 2 (`src/lists_run.py`) built four list texts:

| Text | What it is | Real or made up |
|---|---|---|
| Glossary | Old English headword plus its first gloss (at most 6 words), every 6th entry of a dictionary of 1916, so it stays in alphabetical order. About 18,000 words. | Real |
| Bare word list | The headwords alone, one word an entry, every 2nd entry of the same dictionary | Real |
| Herbal index | The general index of Culpeper's Complete Herbal (1850 printing): plant names and other names, complaints, remedies; page numbers cut. About 2,800 words. | Real |
| Inventory | "item" plus a run of 2 to 6 words from a random place in the Latin travel book of 1484 | **Made up.** It has the shape of an inventory, not its words. |

The fifth list is the 1753 plant catalogue we already held. It was measured again here, and its numbers came
out the same as in follow-up 8.

Each text was laid out two ways, as in the numbers and recipes tests:

- run on into the book's own line lengths ("the book's lines");
- one entry a line, on pages about as full as the book's ("its own lines").

Each layout was measured plain, and in the many-signs cipher with one and with two code groups a letter
(three keys each). The scoring is the same as in follow-ups 5 and 8. "Distance" is the gap from the book over
the ten frozen measures, counted in spreads. A "hit" is a measure within half a spread of the book. The herbal
index is small, so for it the book was cut to the same size, and the yardstick was worked out again on the
cut pages.

That is 140 list texts measured, on the first half only.

## Part 1: direct checks on the book

### a. Are line-first words sorted?

"Same first sign" is the share of lines on a page that start with the same sign as the line above. "Rise" is
how steadily first signs go up a page under the best order of signs a search could find. The search was run
again on every shuffle, so the lift a search gives on its own is already in the shuffle number.

| Text | Same first sign (shuffle) | Rise, best order (shuffle) |
|---|---|---|
| Book, Currier A | 0.068 (0.123), below chance, p 0.002 | 0.166 (0.115), p 0.01 |
| Book, Currier B | 0.091 (0.141), below chance, p 0.002 | 0.116 (0.081), p 0.01 |
| Glossary, own lines | 0.998 (0.97 to 0.99) | 1.000 (0.03 to 0.11) |
| Herbal index, own lines | 0.62 to 0.91 (0.42 to 0.75) | 0.18 to 0.46 (0.13 to 0.15) |
| Latin prose in the book's lines | 0.07 to 0.08 (the same) | the same as shuffled |

- A sorted list puts like starts together. The book keeps them apart.
- There is a small rise under the best order. Most of it is the paragraph's first line, which opens with a
  tall sign. With paragraph-first lines left out, the rise in A is not above chance (0.141 against 0.123,
  p 0.25). In B a small part is left (0.153 against 0.120, p 0.03). That matches the known one-way order of
  line starts (`LINESTARTS.md`), and it is a tenth of the herbal index's lift.
- The two fixed orders tried (first signs by how common they are, and the EVA alphabet) gave nothing a
  dictionary would show. In both languages, the line below leans a little toward a more common first sign.

### b. Are line-first words unique, like headwords?

The share of words in a place that come back in the same place somewhere else. The shuffle moves words inside
their line, so every word keeps its count.

| Text | Line-first (shuffle) | 2nd place (shuffle) | Last place (shuffle) |
|---|---|---|---|
| Book, Currier A | 0.46 (0.49) | 0.57 (0.49) | 0.46 (0.49) |
| Book, Currier B | 0.56 (0.60), p 0.03 | 0.67 (0.60) | 0.56 (0.60) |
| Glossary, own lines | 0.01 to 0.02 (0.17) | 0.59 to 0.66 (0.27) | 0.19 (0.27) |
| Inventory, own lines | 1.00 (0.51 to 0.55) | 0.41 to 0.44 | 0.33 to 0.41 |

- Glossary headwords almost never come back. The book's line-first words come back about as often as any
  word. In B they come back slightly less often than chance.
- Line-first words are seen only once in the whole text more often than chance (A 38% against 29%, B 32%
  against 20%). That fits the known extra first sign on line-first words. It is far from a glossary's 94%.

### c. Do lines have a fixed shape?

The book's line lengths are set by the page width, so their spread says little. It is 0.28 of the mean in B
and 0.50 in A, counting short last lines. The made-up inventory's spread is 0.29, and the glossary's 0.46.

The words most bound to one place, against a within-line shuffle (words used 30 times or more):

| Text | Word, place | Share of its uses there (shuffle) | Share of all lines with it there |
|---|---|---|---|
| Book, Currier B | `am`, last | 0.84 (0.10) | 3.1% |
| Book, Currier B | `saiin`, first | 0.66 (0.11) | 2.3% |
| Book, Currier B | `daiin`, first | 0.35 (0.10) | 3.8% |
| Book, Currier A | `dy`, last | 0.40 (0.12) | 3.2% |
| Book, Currier A | `chor`, second | 0.33 (0.13) | 3.6% |
| Inventory (made up) | "item", first | 1.00 (0.19) | 100% |
| Glossary, own lines | "to", second | 0.95 to 0.96 (0.20) | 20% to 26% |

- The book does have words that like the line end or the line start. In B, 6 words are more bound to a place
  than any word in 95% of shuffled texts; in A, 3 are. That habit is known.
- None of them marks entries. The most bound word sits in its place in at most about 4% of lines. A list
  marker sits in every line, or in a large share.

### d. Do paragraph-first words act like headings?

The comparison is words from other places with the same first sign and the same length in signs.

| | Currier A | Currier B |
|---|---|---|
| Paragraph-first words | 90 | 189 |
| Seen anywhere else in the text (like words) | 36% (38%) | 39% (57%), p 0.01 |
| With the first sign taken off, the rest is a word in the text (like words) | 58% (63%) | 68% (68%) |
| Come back as a paragraph-first word | 14% | 23% |

- In B, paragraph-first words are more one-off than like words. That agrees with follow-up 8, where they
  repeated less than chance.
- But they are not set apart from the body. Take off the first sign and they are ordinary words. A heading
  that names a new thing would not usually be an ordinary body word plus one sign. In A there is no
  difference at all.

## Part 2: list texts on the ten frozen measures

The bar is the nearest text we already had. Middle key shown for cipher rows.

| | Currier A (4,919 words) | Currier B (9,416 words) |
|---|---|---|
| The bar | published copy-and-change sample, 2.38, 5 hits | the same, 1.51, 5 hits |
| Glossary, best | 2.82, 4 hits (own lines, one-group cipher) | 1.82, 2 hits (book's lines, one-group cipher) |
| Bare word list, best | 2.85, 4 hits | 1.92, 3 hits |
| Inventory (made up), best | 2.69, 4 hits (book's lines, plain); 6 hits at 2.70 (one-group cipher) | 1.65, 4 hits (book's lines, plain); 5 hits at 1.71 (one-group cipher) |
| Plant catalogue 1753, best | 2.90, 0 hits | 1.98, 1 hit |

Herbal index, with the book cut to its size (about 2,700 words in A, 2,600 in B):

| | Currier A | Currier B |
|---|---|---|
| The bar | published copy-and-change sample, 3.64, 5 hits | the same, 1.44, 5 hits |
| Herbal index, best | 4.30, 2 hits (own lines, plain) | 1.84, 2 hits (own lines, plain) |

- No list text beats the bar, in either Currier language, in any layout or cipher.
- The plant catalogue is again far off (3.9 to 4.2 in A, 2.8 to 3.1 in B, plain). Only the made-up inventory
  one entry a line, plain, in A is farther (4.75). It has a very
  strong tie between words (0.40 to 0.53 against the book's 0.13 to 0.26) and far too many repeated pairs.
- The made-up inventory in the book's lines and the one-group cipher gets the most hits (5 to 6 of ten). It
  still misses the same hard four as every language text: the tie between words, the space rule, split
  words and near copies. Its hits come from its Latin words, not from being a list. The Latin travel book
  alone in that cipher was already at 2.69 to 2.71 with 4 hits.
- One entry a line gives a tie that stops at the line end, as in the book. In the glossary in B the number
  is -0.50, against the book's -0.13. This matches what verse and one-step-a-line recipes showed before. It
  says lines could be units. It does not point to lists in particular.
- A bare word list one word a line cannot be the book's layout at all. The book's lines hold 8 to 9 words.

## What is ruled out, what is open, what was not tested

Ruled out, for plain text and for any cipher that keeps one spelling for each word:

- a dictionary or glossary, sorted or grouped by first sign, one entry a line;
- a headword list where each line starts with a new headword;
- an inventory or register whose lines start with a set word;
- the five list texts built here, as close matches on the ten measures.

What is still open:

- A list in a cipher with many spellings for each word. Unique headwords would stay unique, so test (b) still
  speaks against that. But sorting and "item"-like markers could be hidden.
- A list sorted by something we cannot see (by meaning, by place on the page, by the picture). Our sorting
  test only looks at first signs.
- Entries longer than a line, for example a paragraph per entry with its heading as the first word. Test (d)
  says paragraph-first words in B are somewhat one-off, but are ordinary words plus a first sign.
- A list with a marker at line ends, not starts (`am` in B is the nearest, at 3% of lines).

What could not be tested here:

- A real inventory without amounts. We found no public-domain one quickly, so the inventory is made up.
- A medieval Latin glossary. The glossary used is an Old English dictionary of 1916, which is the right form
  (headword, short gloss) but neither medieval nor in Latin.
- A names-only catalogue large enough for the full book. The herbal index has only about 2,800 words.

## What was known before

No new web search was run for this follow-up, beyond finding the sources. What is known from earlier
write-ups here:

- Lines avoid the first sign of the line above. This was described on the Voynich Ninja forum in 2024 and
  measured by several projects in 2026 (`LINESTARTS.md`). Test (a) uses it as evidence against sorting. That
  use may be new here; I'm not sure.
- Words that favour the line end (`am`, `dy`) or the line start (`daiin`, `saiin`) are long known in the
  study of this book.
- The 1753 plant catalogue was measured in follow-ups 5, 6 and 8.

## Caveats

- First half only. These numbers have not been checked on the second half. No claims were written in
  advance, so this is exploring, not a test.
- About 30 numbers on the book were each set against a shuffle. A single p near 0.03 could be luck (B
  line-first words coming back slightly less often than chance, and the rise left in B).
- The lowest p a test with 200 shuffles can give is about 0.01.
- The book's line lengths are set by the page, so line shape says little about entries.
- Line-first words carry a known extra first sign. That alone can make them look more one-off than other words.
- The distance used for "nearest" is crude, as in follow-ups 5 and 8.
- The glossary mixes two languages (Old English headwords, English glosses). The inventory is built from
  Latin prose, so its words are not inventory words.
- Only two cipher kinds were tried, with three keys each.

## Files

| File | What it is |
|---|---|
| `src/lists_make.py` | Builds the four list texts |
| `src/lists_book.py` | Part 1: sorting, headwords, line shape, paragraph-first words |
| `src/lists_book_extra.py` | Second look: paragraph-first lines left out; share of lines with each place-bound word |
| `src/lists_run.py` | Part 2: the ten frozen measures, first half only |
| `results/lists_book_explore.json` | Part 1 results, book and control texts |
| `results/lists_book_extra_explore.json` | The second look |
| `results/lists_measures_explore_{A,B}_{main,small}.json` | Part 2, every text, every layout and cipher |
| `results/lists_measures_explore_summary.txt` | Part 2 summary |
| `data/lists_raw/pg31543.txt`, `data/lists_raw/pg49513.txt` | The two downloaded books, unchanged |

## Sources and credit

- Typed text of the manuscript: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- The manuscript: Beinecke MS 408, Yale University, https://collections.library.yale.edu/catalog/2002046
- J. R. Clark Hall, A Concise Anglo-Saxon Dictionary (2nd edition, 1916), Project Gutenberg ebook 31543,
  https://www.gutenberg.org/ebooks/31543 (downloaded from https://www.gutenberg.org/cache/epub/31543/pg31543.txt).
  Public domain in the USA; used under the Project Gutenberg licence.
- Nicholas Culpeper, The Complete Herbal (1850 printing), Project Gutenberg ebook 49513,
  https://www.gutenberg.org/ebooks/49513 (downloaded from https://www.gutenberg.org/cache/epub/49513/pg49513.txt).
  Public domain in the USA; used under the Project Gutenberg licence.
- The 1753 plant catalogue, the Latin travel book of 1484 and the other comparison texts are those already in
  `data/compare`; see `SOURCES.md`.
- The published copy-and-change sample: Timm and Schinner, as in earlier write-ups (`SOURCES.md`).
- The line-start habit: the Voynich Ninja forum thread of 8 August 2024, https://www.voynich.ninja/thread-4343.html,
  and the projects listed in `LINESTARTS.md`.

AI wrote and ran this, and no person has checked it.
