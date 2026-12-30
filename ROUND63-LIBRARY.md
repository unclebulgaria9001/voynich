# Round 63, a library of made-up books

**30 December 2026.** Made-up books only. The manuscript was not read for this page. Nothing here is a reading of it. AI did this work. No person has checked it.

## What is in it

574 books in the look of the manuscript.

| Books | How many |
|---|---|
| A starting book, and every single change to it, six times each | 174 |
| Mixes of all the choices, taken by chance | 300 |
| No message, by five versions of our own writer | 100 |

The scribe starts from the Latin letter and picks one of its few spellings. The number of spellings follows real clerks' keys of about 1395 to 1430. The choices are the text (plants, medicine, recipes, two in clerks' shorthand), how many words speak, spellings for each letter, letters or pairs, which part of the word carries the letter, split words, joined words, and which pages are only cover.

**Every book with a message reads back with its key and no wrong letter.**

## How close each kind comes

83 published habits of the manuscript. "Miss" is the mean squared distance in allowed gaps: lower is closer. Nothing was tuned here.

| Kind | Letters hidden | Close, of 83 | Miss |
|---|---|---|---|
| No message, our best writer (tuned on these habits) | 0 | 76 | 0.41 |
| Latin in a quarter of the pages, in one block | about 3,500 | 72 | 0.52 |
| Latin in half of the pages | about 8,000 | 63 | 0.77 |
| The starting book: half of all words speak | about 16,300 | 53 | 1.43 |
| The same with the letters shuffled: nothing to read | about 16,400 | 47 | 1.71 |
| Nine spellings for each letter | about 16,500 | 40 | 2.76 |
| Nine words in ten speak | about 30,000 | 33 | 3.10 |

- The more Latin, the worse the match, in this first form.
- Books with few speaking pages come close partly because most of the book is then written by our no-message writer.
- The starting book beats its shuffled twin by a little. Six books each is too few to lean on that.
- **A fault we found:** the table took the scribe's commonest words, so in books where few words speak, those common words became rare. The figures for a tenth and a quarter of the words are too bad for that reason. It is mended for the next step.

## A clue that failed

Latin seldom doubles most letters. So a word's middle and ending, if it stands for such a letter, should seldom follow itself. We set the pass mark before the trial: 15 of 20 books with Latin in half the words, and at most 1 false alarm in 20. It caught **14 of 20**, with 1 false alarm. It fails, so it is not used on the manuscript by itself. If the commonest words say nothing, it caught 1 of 20.

## Next

A loop of small regressions moves the scribe's settings towards the manuscript's published habits. It starts from the anchors: common words, labels, line and paragraph habits, neighbouring words. Word order and repeated words are kept out of the loop and looked at once at the end.

Figures: [results/round63/library.json](results/round63/library.json). Code: [the scribe](src/round63_scribe.py), [the measuring](src/round63_measure.py), [the failed clue](src/round63_double.py), [the loop](src/round63_loop.py). The Latin texts are named in [SOURCES.md](SOURCES.md).

**Update, 30 December 2026.** The loop has run: Latin in half the words went from a miss of 0.71 to 0.31, and a book with no message reaches the same. The search for a key, proved on made-up books, is in [ROUND63-KEYSEARCH.md](ROUND63-KEYSEARCH.md).
