# Round 36: made-up books to train and test a message finder

*28 December 2026. This page is about made-up books only. No page of the manuscript was measured, and no word is given a meaning.*

## The answer

**We can give books a good part of the manuscript's habits and still read a hidden message back in full.** All 440 books with a message read back with every letter right, from the files on disk and the key alone.

**The dressing is not perfect, in two ways.** Some habits came out weaker than in the manuscript. And simple counts can still tell message books from the others a little better than chance: about 0.7, where 0.5 is chance and 1 is perfect.

A finder must beat that 0.7 clearly. If it does not, it may have learned our workshop and not the message.

## What was made

| | With a message | Without | Answers |
|---|---|---|---|
| Training set | 200 | 200 | open |
| Sealed set | 240 | 240 | kept apart until the finder's own answers are fixed |

Each book has 34,161 words, laid on the manuscript's own page shape. The two sets use different old books, keys, random numbers and settings. The sealed books are named `book_001` to `book_480` in shuffled order.

## The kinds with a message

| Kind | How it is written | Training | Sealed |
|---|---|---|---|
| Word code | Common words have a code word each. Rare words are written in coded parts | 20 | 20 |
| Message in filler | The same code, as 100%, 50%, 25% or 10% of the book | 10 each | 20 each |
| Several signs a letter | Two letters to a word, 2 to 4 ways to write each. The clerk likes words he has just written | 20 | 20 |
| Spelling choice | The message sits only in which of two tall signs is used, five choices to a letter | 20 | 20 |
| Set places | Only the first, last or every few words count | 10 | 10 |
| Odd order | Lines read bottom up, right to left, in columns and so on | 10 | 10 |
| Sign groups, spaces real | One or two letters to a word. No word runs over the end of a plain word | 20 | 20 |
| Sign groups, spaces ignored | The same, but the plain text's spaces are dropped | 20 | 20 |
| Shortened, or syllables | First and last letter of each word, or a code word for each part of a word | 10 each | 10 each |
| List over lines | Entries with fixed fields that run over line ends | 20 | 20 |

## The kinds with no message

There are 25 of each in the training set and 30 in the sealed set: our line maker, the skribe, copy and change, a copier of short runs from far back, a writer who fits each word to the last, a writer with topics, and a real book with its words shuffled.

We added an eighth: a writer who joins word fronts and backs from a table. Without it, the letter ciphers would have stood out.

## The dressing

One program dresses every book, and it is not told whether there is a message. Books of the spelling choice kind also hand it the choices it must keep.

It sets page and sheet spelling, line starts, paragraph openers, line ends, doubled words, small slips of one sign, and the link between one word and the next inside a line. It also steers how many different words a book has and how soon a word comes back.

The writer checks each word with the reader's own rules before putting it down. If a habit would make a word unreadable, he leaves the habit out. That is why some habits are weaker than they should be.

## Where a habit and a message pull against each other

- **One letter one sign group, one plain word one written word: cannot be dressed.** In 13 old books the next letter came out at 2.8 to 3.2 on our guessing scale (higher is harder to guess). The manuscript has 2.1. So in our "spaces real" kind a plain word may take several written words.
- **Long word lists weaken the habits.** With code lists of about 2,300 to 3,300 words, the link between neighbours was 0.04 to 0.09 in our trials. With 1,300 to 2,100 it was about 0.17 (the manuscript has 0.20). Other settings changed too, so this is not a clean comparison.
- **Heavy shortening reads back only as shortened text.** It keeps 33 to 46% of the plain letters. The rest is lost before the cipher starts.
- **The spelling choice holds little.** A whole book carries about 1,100 to 4,200 letters.
- **Not tried:** a message in the first sign of each line. It would fight the habit of avoiding the sign above. In our books the whole first word carries the message.

## How close to the manuscript

Middle value of 72 books with a message and 64 without, all from the training set.

| Figure | Manuscript, as published | With a message | Without |
|---|---|---|---|
| Different words | 7,915 (in 32,284) | 8,247 | 8,282 |
| Words seen once | 71% (ours: 69%) | 70% | 68% |
| Word length, in signs | 4.80 | 4.64 | 4.63 |
| Spread of word length | 1.71 | 1.78 | 1.79 |
| How hard the next letter is to guess | 2.11 | 2.38 | 2.38 |
| Link between neighbouring words | 0.199 | 0.168 | 0.162 |
| The same link over a line end, as a share | about 0 | -0.03 | -0.04 |
| Same word twice running | 0.90% | 0.67% | 0.68% |
| Line avoids the first sign above (1 = no habit) | 0.55 | 0.49 | 0.48 |
| Line starts with d, s or y | 48% | 47% | 46% |
| Paragraph starts with a tall sign | 93% | 91% | 92% |
| `pol` opens paragraphs, over chance | 0.062 | 0.057 | 0.053 |
| **Page spelling score** | 21.1 | **11.1** | **10.8** |
| **Sheet partners alike** | 1.32 | **0.48** | **0.49** |
| **Line ends in m** | 15.9% | **5.0%** | **4.7%** |
| **Near copies of the last ten words** | 0.089 | **0.007** | **0.009** |
| **Look-alike earlier on the page** | 64.5% | **50%** | **50%** |

The five figures in bold are clearly too weak. Single books vary a good deal around the middle.

## Can simple counts tell them apart?

We trained two simple programs on word lengths, signs, reuse and numbers of different words. 0.5 is chance and 1 is perfect. Each book was scored by a program that had not seen it.

| Test | Straight-line program | Trees |
|---|---|---|
| All training books | 0.66 | 0.70 |
| Taught on training, scored on sealed | 0.70 | 0.67 |
| Word code, against no-message books with the same kind of words | 0.67 | 0.72 |
| Several signs a letter, same | 0.69 | 0.68 |
| Sign groups, spaces real, same | 0.55 | 0.56 |
| Sign groups, spaces ignored, same | 0.73 | 0.54 |
| Shortened, same (16 books) | 0.44 | 0.58 |
| Syllables, same (18 books) | 0.43 | 0.44 |
| **List over lines, same** | **0.79** | **0.85** |

Two earlier trial versions scored 0.87 to 0.92 (straight line) and 0.80 to 0.90 (trees). To bring it down:

- The no-message writers now take their words from a cipher of another old book.
- Every book gets doubled words at one rate.
- Reuse is steered to one level.
- The mix of word stocks is balanced between the two sides.

**One kind set against all the no-message books still scores 0.74 to 0.96.** Each way of writing leaves its own mark. So a finder must not be judged by how well it knows one kind from the whole pile. It should be judged against the no-message books with the same kind of words, which the answer files name.

Some no-message writers also stand out from all message books: the skribe (0.97 to 0.99), the table writer (0.91 to 0.98) and our line maker (0.95).

## Limits

- The dressing was adjusted several times while looking at the training figures, so those are a little kind. The sealed set was scored once, as a whole.
- "Reads back in full" is for a reader who has the key, the rules and the book's word list. A finder has none of these.
- For the line maker and the skribe, 4 in 5 books had their words swapped for others, because their own words gave them away. That also removes most of their look-alike words.
- The books have one style of writing throughout. The manuscript has two (Currier A and B), and only some spelling rates differ here. There are no labels or ring texts.
- The program is public, so a finder could learn our maker's quirks. The settings differ between the sets, but the maker is the same.
- A finder that passes here has passed on books that lack part of five habits.

## Files

- Programs: `src/round36_books.py`, `src/round36_dress.py`, `src/round36_check.py`. Tests: `tests/test_round36_books.py`
- Fingerprints of every book and of the sealed answers: `data/round36/fingerprints.json`. The books themselves are not here (242 MB), and the sealed answers stay out until the finder's answers are fixed
- Results: `results/round36/tells.json`, `results/round36/tells_carry_over.json`, `results/round36/closeness.json`

## Sources and thanks

- [Quim Quadrada's skribe](https://github.com/quimqu/voynich-scribe): the program, many of the published figures above, and the rules for word fronts.
- [Michael A. Greshko's Naibbe cipher](https://github.com/greshko/naibbe-cipher): the idea of writing two letters as the front and back of a word. Our tables are our own.
- [Gordon Rugg](https://doi.org/10.1080/0161-110491892755): the table idea. [Torsten Timm and Andreas Schinner](https://doi.org/10.1080/01611194.2019.1596999): copy and change.
- The page shape and our line maker rest on the typed copy by [René Zandbergen and Gabriel Landini](https://www.voynich.nu/).
- The old books are listed with links in [SOURCES.md](SOURCES.md), except one: Celsus, On Medicine (`latin_0030_medicine_celsus`, used in the sealed set). We kept no record of where our copy came from. The [Perseus Digital Library](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.02.0141) (W. G. Spencer's edition) opens with the same words, but we are not sure ours came from there. Our copy is not in this repository.

AI wrote and ran this, and no person has checked it.
