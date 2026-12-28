# The word cube: every page a layer, every word a peak or a dip

A picture you can turn, made on 28 December 2026 from [Round 37](../ROUND37-RESULT.md) of our tests. **It is a picture, not a test.** It gives no word a meaning and shows no word.

![Four pages as layers in a cube, with peaks and dips and callouts](overview.png)

## Open it

**Live page: https://unclebulgaria9001.github.io/voynich/cube/**

Or download `index.html` and open it in a browser. It still needs the internet, for the 3D drawing tool and the letters.

- Drag to turn it. The arrow keys turn it too, and plus and minus zoom.
- Choose the first page, and how many pages to stack: 1, 4, 10, 40 or all 218.
- White threads join the same word from page to page. Choose rarer label words, words used 2 to 5 times, or words used 6 to 50 times.
- Tap a peak to follow that one word through the whole book.
- Follow one of the 31 small-plant labels through the book.
- Jump to the four pages where a small-plant label stands twice.

## What the heights mean

| Height | What it is | Word places |
|---|---|---|
| White, tallest | A label of this very page, also in the page's own text. Taller when more of the page's labels are there | 131 |
| Pink, very high | The word also stands on a jar | 137 |
| High peak | The word also stands beside another drawing | 10,489 |
| Low peak | The word is used again, but is not a label | 18,590 |
| Dip | The word is used once in the whole running text | 4,814 |

Common label words get a slightly lower peak than rare ones. A tick box lowers the common ones to low peaks.

## Patterns to choose from

| Pattern | What stands out |
|---|---|
| Labels, words used again, words used once | The heights above |
| Tall signs | Words whose first tall sign is a `p` or `f` stand mostly in the first line of a paragraph: 1,302 of 1,562. This is a known habit. The choice between `t` and `k` is one of the hidden channels we want to test |
| Near copies, and words twice in a row | 546 word places stand next to the same word. 5,521 are one sign different from a word close by, and much of that is chance ([NEARCOPY.md](../NEARCOPY.md)) |
| First and last words of lines | Where each line and paragraph starts and ends |
| How long each word is | Most words keep close to one length |
| The two writing styles, A and B | Blocks of pages with different mixes of words, as [Prescott Currier](https://www.voynich.nu/extra/curr_main.html) saw |

These are pictures. None was compared with luck here.

## What it shows

- **Labels and text share many words.** Of 822 different label words, 373 also turn up in the running text. Many are simply common words.
- **No page has all its labels in its own text.** The best has half: 2 of 4 on page 83v, and 1 of 2 on page 81v. Over 37 pages it is 59 of 669 labels, and 0 of 36 jar words. [Round 37](../ROUND37-RESULT.md) tested this: about what luck gives.
- **Jar words hardly turn up.** 3 of 36 different jar words are in the text.
- **The bunching of small-plant labels is most likely luck.** Round 37 noticed that 31 of them seemed to gather on few pages (size 0.76).
  - One word made nearly all of it. It has 3 uses, 2 of them on one page.
  - Our score gave that one word 20, because a rare word's score is divided by a very small number. The next highest is 3.8.
  - Without it, the other 30 come out at 0.12.
  - 4 of 17 rarer small-plant labels have two uses on one page. So do 6 of 17 ordinary words used about as often.
- An AI review with 1,000 made-up books, none with a real tie, found 0.76 or more in 3 of every 100 books of shuffled words. After 18 looks, that is the size luck gives.

- **Threads are not proof of a message.** Any text uses its words again, long pages get more threads, and we did not compare them with luck.

The answer of [Round 37](../ROUND37-RESULT.md) stays the same: nothing.

## Does it move the goal?

Not by itself. It does not read the book, and it does not show that there is no message. It takes one false trail away.

## How it was made

- `src/round37_terrain.py`, `src/round37_picture.py` `src/round37_threads.py` `src/round37_patterns.py` and `src/round37_ownpage.py` read the pages through the project's one door, as a logged look, not a test. The 4 sealed leaves are left out.
- They save places and counts, never a word: `results/round37/terrain.json`, `places.json`, `threads.json`, `patterns.json` and `ownpage.json`.
- `cube/build.py` puts those into `cube/page.html` and writes `cube/index.html`.

## Sources

- The typed copy of the manuscript: Zandbergen and Landini, https://www.voynich.nu/transcr.html
- The manuscript: Beinecke Library, Yale, https://collections.library.yale.edu/catalog/2002046
- The 3D drawing tool: three.js, https://threejs.org (MIT licence)
- The letters: Atkinson Hyperlegible, Braille Institute, https://www.brailleinstitute.org/freefont

AI made this, and no person has checked it.
