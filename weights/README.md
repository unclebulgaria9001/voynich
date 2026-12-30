# The word model

**For AI, read this first:** [model.json](model.json). It explains itself.

**For people:** https://unclebulgaria9001.github.io/voynich/weights/ . The [big map](https://unclebulgaria9001.github.io/voynich/graph/) links here.

It shows how the common words of the Voynich manuscript behave, and which stand beside each other. Nobody can read this book, and no word is given a meaning. Words are numbers, and word 1 is the commonest. This is a description, not a test. AI made it, and no person has checked it.

## Two branches: one word or two

Spaces in this book are not steady. Two words side by side may be one word with a loose space in it. So the graph is given twice.

| Branch | Links between the 150 commonest words | Links that luck gives |
|---|---|---|
| **two**: every space as typed | 68 | about 3 |
| **one**: the pairs that lean to one word are joined | 39 | about 3 |

The drop from 68 to 39 comes partly from how pairs were picked, so it is not evidence by itself.

197 pairs also stand joined somewhere and side by side 3 times or more. Each has three possible signs of one word:

- **together**: side by side clearly more than chance
- **narrow**: the middle gap is at least 0.2 of a small letter's height under the page's middle gap, from 5 gaps or more
- **unsure**: the typist doubted at least a quarter of the spaces, and at least 2

Two or three signs lean to one word (36 pairs). No sign, with 5 gaps or more measured, leans to two (8 pairs). For the other 153 we cannot tell. "One" means one word **or** a favourite pair: 35 of the 36 have the sign "together", and a favourite pair gives that sign too ([Round 56](../ROUND56-RESULT.md)). A leaning is not a finding: [on made-up books](../ROUND54-STOPPED.md) narrow gaps also came from favourite pairs.

## Letters with flair

Some letters have a long bar, extra curls or a doubled loop. The last part of `model.json` says which words open paragraphs, how their first letter is drawn, and what each word becomes when a tall first sign is taken off.

- Two AI lookers, each alone, agree on 308 of 579 paragraphs: 74 stretched, 10 with extra curls, 1 doubled, and the rest plain or not tall. For 237 there is no usable record yet.
- 263 first words become another listed word without their tall sign. That does not prove the sign is decoration: other words of the same length do it about as often ([OPENER.md](../OPENER.md)).
- The shape goes with the letter, so we could not test it apart ([FLAIR-PROOF.md](../FLAIR-PROOF.md)).
- 105 words are typed with a rare sign.

**What it could be:** 25 readings from published research are listed, each with evidence for and against, how strong it is, and a link. An AI read them. The figures of the four main ones were checked against the sources. None shows a message.

We dropped two measures that did not work: the size of a word's ink, and counts of long tails at line ends.

## What counts as a link

The pair is seen 5 times or more, and at least 3 steps more than chance. A step is the square root of the chance count plus one. Chance is worked out inside each page. The marks were chosen by hand.

An earlier version, public for about an hour on 29 December 2026, gave 73 links. It had dropped unreadable words and so made a few false neighbours.

## Files

| File | What it is |
|---|---|
| `weights/model.json` | The whole model: a guide, both graphs, and every doubtful pair |
| `weights/word_weights.csv` | Twelve sides of the 828 words used 5 times or more |
| `weights/flair.json` | Every paragraph's first letter, every rare sign, and fancy letters in top lines |
| `weights/flair_ideas.json` | The 25 readings from research |
| `weights/index.html` | The page for people. Built, do not edit |
| `weights/page.html` | Its layout |

`src/word_weights.py` reads the book and writes the figures. `src/word_page.py` builds the page and does not read the book. `src/flair_words.py` makes the flair record from the lookers' own files, which are not in this repository. Self-checks: `tests/test_word_model.py`.

The typed copy is by [Zandbergen and Landini](https://www.voynich.nu/transcr.html). Gap widths were measured from [Ryan Allen's glyph map](https://ryanallen.com/voynich) (CC BY 4.0). The pages kept back for a last test are left out.

## How likely each word is

`weights/likelihood.json` has the likelihood of each of the 828 words, and for each link how likely the second word is after the first. It is worked out from the published figures here by `src/word_likelihood.py`, which opens no typed copy. The ten commonest words hold 12.5% of the text. No common word is followed by one particular word more than 16% of the time.
