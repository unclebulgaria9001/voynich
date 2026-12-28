# A better pass mark: does a reading lose score when its words are shuffled?

*27 December 2026 (US Eastern). Tool-building only. Everything here was measured on ordinary books and on made-up
ciphers. Nothing was run on the manuscript, and no Voynich word is given a meaning.*

## Why we need it

Round 22 ([ROUND22-RESULT.md](ROUND22-RESULT.md)) failed because its pass mark could be fooled: the manuscript's
words are so regular that a letter map fitted on one half carries over to the other half with no language behind
it. Texts with no meaning passed too.

## The idea

After fitting a letter map, score the reading in its real word order. Then put the same words in 200 random
orders and score each (same map, no refitting). A true reading has sensible joins between one word and the next,
so the real order should beat nearly all the shuffles. A text with word shapes but no sentences should land
anywhere among them. Because a reading is compared with its own shuffled copy, regular word shapes cannot raise
the result.

The result is given as how far the real order stands above the shuffled copies, counted in units of their own
spread ("sd"). Above about 3 is clear.

## What was measured

**1. Real books, first settings** (4-letter runs, 1,500 letters, model and test from the same book): clear in seven
of nine languages (French 14.3, Arabic 14.9, Greek 13.6, Italian 11.4, Hebrew 10.6, German 7.0, Finnish 6.6), weak
in Latin (2.9) and Czech (1.9), where word order is loose.

**2. Sharpening it for Latin.** Three changes, all of which helped: longer letter runs (6, not 4), a model that
knows where words end and begin, and more text. Same-book Latin went from 1.4 to 10.7 (6,000 letters).

**3. A fair Latin test**: the model built from three books (about 500,000 words: the Templar trial records,
Augustine's Confessions, one volume of a travel journal) and tested on four books it never saw.

| Test book | 1,500 letters | 3,000 letters | 6,000 letters |
|---|---|---|---|
| Travel journal, another volume | 5.7 | 7.8 | 11.1 |
| Caesar, Gallic War | 6.1 | 7.7 | 9.4 |
| Medicine (Galen in Latin) | 4.3 | 5.1 | 6.9 |
| Recipes (Apicius) | 3.0 | 4.3 | 6.8 |

From 3,000 letters up, the real order beat all 200 shuffles in every book.

**4. Made-up ciphers that keep their word gaps** (pairs of signs, three possible pairs per letter; first settings).
"True" is a cipher of real text. "Shuffled" is a cipher of the same text with its words shuffled first, so it has
the same word shapes and no sentences.

| Language | True cipher | Cipher of word-shuffled text |
|---|---|---|
| Latin | 3.4, beats 200 of 200 | 0.0, beats 104 of 200 |
| Italian | 12.0, beats 200 of 200 | -0.7, beats 50 of 200 |
| French | 13.0, beats 200 of 200 | 0.9, beats 166 of 200 |
| German | 9.5, beats 200 of 200 | 0.3, beats 126 of 200 |

It fires on a true reading and stays quiet on text with no sentences. That is the case the Round 22 mark got wrong.

**5. List-like text is the weak spot.** A list reads the same in any order. With the general model, recipes scored
only 1.5 to 2.9 and a medieval herbal in verse scored below zero. The kind of book in the model matters: adding
Pliny's plant books lifted the same unseen texts to 2.7 to 3.8 (recipes), 2.8 to 4.2 (herbal), 5.7 to 7.9 (a plant
catalogue) and 5.8 to 8.4 (medicine) at 3,000 to 6,000 letters.

## Where this leaves the pass mark

Settings to use: 6-letter runs, a model that knows word gaps, at least 3,000 letters in the checked half (6,000
where there is enough text), and a model built from the right kind of book. If the hidden text is recipes or a
herbal, the model should be built from recipes and herbals. More such books, in each candidate language, are being
collected.

## Honest limits

- Not yet proved with the sharper settings on made-up ciphers; step 4 used the first settings.
- Not yet proved on ciphers with groups of mixed length, which is the next tool.
- A pure list of names would still slip past it.
- It needs word gaps to be real. If the manuscript's spaces are not word breaks, it does not apply.
- Many settings were tried on the way. They were chosen on ordinary books and made-up ciphers, never on the
  manuscript; the settings will be fixed in a plan before any manuscript run.

The proof script is [src/attacks/wordorder_proof.py](src/attacks/wordorder_proof.py).

AI wrote and ran this, and no person has checked it.
