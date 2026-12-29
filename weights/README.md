# The word model

**Open it:** https://unclebulgaria9001.github.io/voynich/weights/

It shows how each common word of the Voynich manuscript behaves, and which words stand beside it. It is the second graph of this project. The [big map](https://unclebulgaria9001.github.io/voynich/graph/) links here.

Nobody can read this book, and no word is given a meaning. Words are numbers, and word 1 is the commonest. This is a description, not a test. AI made it, and no person has checked it.

## What it shows

- **Twelve sides of each word.** For example: how common it is, whether it opens or closes lines, whether it comes back soon, and whether it leans to writing style A or B.
- **Which words stand side by side.** We checked the 150 commonest words. 73 pairs stand together clearly more than chance. Shuffling the words inside each page gives about 3.
- **Loose spaces.** 45 of the 73 pairs are also written as one word somewhere in the book. So many of these links may be one word split by a loose space. We did not work out how many would be joined by accident. [Round 53](../ROUND53-RESULT.md) tested this in another way.

## What counts as a link

The pair is seen 5 times or more, and at least 3 steps more than chance. A step is the square root of the count that chance expects, plus one. Chance is worked out inside each page. These two marks were set before the count and not changed after.

## Files

| File | What it is |
|---|---|
| `weights/index.html` | The page. Built, do not edit |
| `weights/page.html` | Its layout |
| `weights/word_weights.csv` | The 828 words used 5 times or more, by number |
| `weights/links.json` | The 73 links, by number, with the times seen and the times chance gives |

`src/word_weights.py` reads the book once and writes the figures. `src/word_page.py` builds the page and does not read the book.

The typed copy is by [Zandbergen and Landini](https://www.voynich.nu/transcr.html). The pages kept back for a last test are left out.
