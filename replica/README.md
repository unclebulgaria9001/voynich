# A made-up copy of the whole book

**This is not a reading.** Every word in it is invented. It has the shape of the manuscript, filled with made-up remedies, so we can see what different kinds of writing would do.

**Open it:** [the made-up copy](https://unclebulgaria9001.github.io/voynich/replica/)

The idea came from a reader, 28 December 2026. AI wrote it, and no person has checked it.

## What is real and what is invented

| Real | Invented |
|---|---|
| The order of the lines and labels on 218 pages, and how many words each one has | Every sentence and every label |
| Which kind of drawing a label sits beside | What the label says |
| The leaf, the gathering (a bundle of folded leaves), the scribe and the writing style | How each scribe spells |
| The plant on 33 pages, where at least two people named the same one ([PLANT-NAMES.md](../PLANT-NAMES.md)) | The plant on the other plant pages, picked by chance |

The 4 sealed leaves are left out. The manuscript's own words were not read to make this.

## The thesaurus

`thesaurus.txt` holds 145 ideas, such as *wound* or *boil*, each with up to four words in English, Latin, Italian and German. So every word has three sides:

1. **Meaning:** the idea, such as *wound*.
2. **Word for it:** wound, cut or sore.
3. **Spelling:** the good one, or one of 30 wrong ones.

Press a word on the page and slide it along each side. You can change that one place, or that idea on every page.

The words are turned one by one, so the grammar is rough. The old words come from an AI's knowledge, not from a dictionary, and accents are left off. Some will be wrong.

## What the levers show

We put the same made-up text into code, and gave each book to the frozen finder from [Round 48](../ROUND48-RESULT.md). There were three books for each row. The manuscript scores -1.2 and 1.0 and has about 8,000 different words.

| Code words for each thing | Spelt loosely | Scribes have favourites | Scores | Different words |
|---|---|---|---|---|
| 1 | never | no | 100 to 102 | 146 |
| 4 | half the time | no | 32 to 34 | 8,400 to 8,600 |
| 4 | half the time | yes | 37 to 41 | 8,200 to 8,400 |
| 12 | half the time | no | 8 to 10 | 11,200 |
| 12 | half the time | yes | 27 to 32 | 10,500 to 10,600 |
| 12 | 3 times in 4 | no | 1.5 to 1.8 | 15,000 to 15,100 |

All 14 rows are in `scores.json`.

- **A small private language is easier to see, not harder.** When these books have about as many different words as the manuscript, they score over 30. The manuscript scores about 1.
- **Scribes with their own favourites make it easier still.** Each scribe's part repeats itself more.
- **To hide, it needs 12 words for everything and bad spelling 3 times in 4.** Then it has nearly twice as many different words as the manuscript.

**This does not rule the idea out.** Our text is made from about 25 stock sentences, so it repeats far more than a person would. That pushes the scores up. A fair test needs a small stock of words used in natural sentences. **Done on 29 December 2026:** in natural sentences it can hide from this finder ([WORD-GRAPH.md](../WORD-GRAPH.md)).

## Run it again

```
python -I src/replica.py build
python -I src/replica.py score
```

The scoring needs the made-up books in `data/outside/fakebooks`.
