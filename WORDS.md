# The word list: every word on the open pages, and which pages it is on

This is a reference table, not a test. It lists every distinct word typed from the open pages, how often it occurs, and the pages it is on. No word is given a meaning.

## In short

- 171 open pages, 30,268 words, 6,871 different words.
- 4,784 of the different words (7 in 10) occur only once.
- 4,812 are on one page only. 367 are on ten or more pages.
- 5,157 occur in one section of the book only.
- 316 occur only as labels beside drawings, never in ordinary text.
- The most common word, written "daiin" in the standard letters, occurs 631 times on 156 of the 171 pages.

## The files

| File | What is in it |
|---|---|
| [data/words/word_index.csv](data/words/word_index.csv) | One row for each word: how often it occurs, how many pages it is on, how often as a label and how often in other text, which sections, the first page it appears on, and every page with its count (written `f1r:7`, meaning 7 times on folio 1 recto) |
| [data/words/word_by_page.csv](data/words/word_by_page.csv) | One row for each word on each page: the page, its section, the word, times on that page, times in all open pages. Sort or filter by page to see a page's own words |
| [data/words/pages.csv](data/words/pages.csv) | One row for each open page: its section, its Currier language (the two writing styles, A and B, named after the researcher who first described them), its number of words and of label words |
| [data/words/stats.json](data/words/stats.json) | The numbers above |

GitHub shows these files as tables you can search. They also open in any spreadsheet program.

## How to read a word

The words are written in EVA (the European Voynich Alphabet), the standard way of typing the manuscript's signs with ordinary letters. The letters are stand-ins for shapes: "daiin" does not mean the word was said that way. Our typed copy is the Zandbergen-Landini transliteration (see [SOURCES.md](SOURCES.md)).

Page names are written as in that copy: `f1r` is folio 1 recto (the front of leaf 1), `f1v` is its verso (the back). To see a page, find it in [PAGES.md](PAGES.md).

## Limits

- Open pages only. The 25 held-back leaves are not in the list, and are never loaded by the program that makes it.
- A "word" is whatever sits between two spaces in the typed copy. Where the spaces are is sometimes a judgement by the people who typed it.
- Doubtful readings are kept as typed.
- Section names are the usual ones from the typed copy (herbal, pharmaceutical for the recipe pages, balneological for the bathing pages, and so on).

Made by `src/word_index.py`. AI wrote and ran this, and no person has checked it.
