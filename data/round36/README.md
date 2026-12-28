# Round 36: made-up books

- `training/`: 400 books. Their answers are in `training_answers/answers.jsonl` and may be used freely.
- `sealed/`: 480 books with names that say nothing, in shuffled order. Half hold a message. Their answers are kept elsewhere and must not be opened by whoever builds the finder.
- `fingerprints.json`: SHA-256 fingerprints of every book, of the sealed answers and of the programs.

One line of a book file: page name, line number, words, with a tab between. The page shape is the manuscript's own (paragraph lines only). No page of the manuscript is copied. But the word shapes come from text-makers that learned from it, so many single words are also words of the manuscript.

Program: `src/round36_books.py`. What each kind is: `ROUND36-BOOKS.md` (draft in `drafts/`).

AI made these, and no person has checked them.
