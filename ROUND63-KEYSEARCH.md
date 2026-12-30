# Round 63, a search for the key, proved on made-up books

**30 December 2026.** Made-up books only. The manuscript was not read for this page. Nothing here is a reading of it, and nothing here says the manuscript holds a message. AI did this work. No person has checked it.

## The result

A search can find the key in made-up books that hide Latin, and it finds nothing in made-up books that hide nothing.

| 60 made-up books | Key found | Score on pages the search never saw: low, middle, high |
|---|---|---|
| 20 with Latin hidden in half the words | 20 of 20 | +0.55, +0.63, +0.73 |
| 20 by the same scribe, the letters shuffled first | 0 of 20 | -1.67, -1.38, -1.21 |
| 20 with no message, by two of our own writers | 0 of 20 | -1.46, -1.33, -1.07 |

The score is in bits for each letter read out. Above zero, the letters read out look like Latin. Below zero, they look like noise.

**The pass mark was set before the run:** every book with Latin must beat every book without by at least 0.3. The gap was 1.7.

In the 20 books with Latin, 1,349 of 1,480 spellings came out as the right letter (91%). The whole table was right in 15 books.

## The harder panels

Run later on 30 December 2026, with a search that has two more first guesses (the word parts that tell most about their neighbours). Made-up books only.

| Panel | Books with Latin where the key was found | False alarms in books without |
|---|---|---|
| Half the words, the first panel again | 20 of 20 (1,443 of 1,480 spellings right) | 0 of 40 |
| The letter sits in the front and ending | 12 of 12 | 0 of 32 |
| The whole word carries the letter | 12 of 12 | 0 of 32 |
| The 40 commonest words silent | 12 of 12 | 0 of 32 |
| Nine spellings for each letter | 9 of 12 | 0 of 32 |
| **A quarter of the words** | **1 of 12** | 0 of 32 |
| **A tenth of the words** | **0 of 12** | 0 of 32 |

**The limit today is a half.** At a quarter the search says "all silent" for 11 books of 12. Five times the search time gave the same 1 of 12, so time is not the cause. In every panel the search was told the right cut of the word.

## What it does not show

- **Nothing about the manuscript.** The search has not been run on it. A plan with pass marks will be published first.
- **One shape of lock only.** The letter sits in the middle and ending of a word, and half the words carry one. Other shapes are not tried yet.
- **Half the words only.** At a quarter and at a tenth it fails (see "The harder panels").
- **Our own scribe.** The books come from our own program, [src/round63_scribe.py](src/round63_scribe.py). A real clerk may have worked another way.

## How the search works

The program is [src/round63_keysearch.py](src/round63_keysearch.py).

1. **Set a third of the pages aside.** The search never sees them.
2. **Cut each word down to its middle and ending.** Each common one gets a guess: one of 20 letters, or "silent".
3. **Start in two stages.** First take the 40 (or 80) commonest ones as letters and solve those alone. A start from chance fails; we tried it.
4. **Improve.** One at a time, each takes whichever letter (or "silent") scores best, until nothing helps. The score counts every word in the book: the letters read out are scored as Latin, and silent words are charged by how common they are.
5. **Judge once, on the pages set aside.** Only the letters read out are scored, with a Latin model built from four other Latin books. The hidden text is never one of them.

The true key is used only to count how many letters came out right. The search does not see it.

## The fit that goes with it

A second program, [src/round63_loop.py](src/round63_loop.py), tunes the scribe so its books look more like the manuscript on 55 published habits. A step is kept only if new books come nearer.

| Kind of book | Miss at the start | Miss after the loops |
|---|---|---|
| Latin in half the words | 0.71 | 0.31 at its best (loop 10), 0.35 at loop 12 |
| No message | | 0.31 (loop 10) |

Lower is closer. **A book with no message fits just as well as a book with Latin.** So the fit does not say which the manuscript is. It only gives the key search a lock shape worth trying. The other kinds are still running.

## What four reviews said

We gave the plan, the code and the results to four AI models and asked seven questions. One of them, Claude Fable, also ran its own trials on the made-up books.

| Model | In short |
|---|---|
| GPT (OpenAI) | Would not answer on finding a key. Found faults in how the fit was scored; the two worst are mended. |
| Gemini (Google) | A key can be found if silent words use their own shapes. If the same shapes are sometimes silent by chance, it cannot, at any length. |
| Grok (xAI) | Common letters can be found. Do not trust a score the scribe can win: judge only on pages held back. |
| Claude Fable (Anthropic) | Ran it: the key came back in made-up books at a half. At a quarter its first way got 0 of 4 tables; a second way got 5 of 6. |

**Where they agree:** judge a key only on pages the search never saw, and prove the search on made-up books first. This page is that proof, for one shape and one size.

**Two faults they found in our fit, not yet mended:** for the no-message kind, three settings are tuned but never reach the writer; and the rule for keeping a step has no margin for chance.

## Is the method new?

**Mostly not.** The engine is a known one. What we added is the unit it works on and how it is set up.

| Part | Who had it first |
|---|---|
| Guess a key, score the text read out against a language, keep improving ("hill climbing"), for ciphers with several signs for a letter | Long known. A standard account: Dhavare, Low and Stamp, [Efficient cryptanalysis of homophonic substitution ciphers](https://www.tandfonline.com/doi/abs/10.1080/01611194.2013.797041), Cryptologia, 2013 |
| A solver with a "silent" choice, judged on held-back text, proved on planted ciphers, with marks fixed beforehand, for this manuscript | The [voynich-testbench](https://github.com/Frostbyrne/voynich-testbench) by Frostbyrne. We found it on 30 December 2026, after our run, and have read only its front page |
| The search works on one part of a word, each part may become a letter or silent in the same search, and the first guesses come from the commonest parts and from those that tell most about their neighbours | Ours, as far as one short search shows. We are not sure nobody did it before |

**What the testbench found matters for us.** With ciphers of the Naibbe kind planted, its search found nothing when it had to work out the cut of the words blind, and about half when the cut was given. It says the hard part is the cut, not the many spellings. Our proof gives the search the right cut, so it is the easier case. On the manuscript the cut is a guess, one of a short list.

It also reports that 208 planned tests on the manuscript showed no sign of a language. We have not checked that work.

## Next

1. A better search for a quarter of the words, or the plain statement that a quarter is out of reach.
2. A published plan with pass marks.
3. One run on the manuscript: two thirds searched, one third held back.
4. A key is not believed on its score alone. Made-up books written with a found key must still give what the manuscript gave on our earlier tests, and the text read out must pass them too.

The words for the outcome stay the same: a lead, nothing, or cannot tell.

## Sources

- The count of spellings for each letter follows clerks' keys of about 1395 to 1430; see [SOURCES.md](SOURCES.md).
- The idea of a scribe who picks among spellings owes much to the [Naibbe cipher](https://github.com/greshko/naibbe-cipher) by Michael A. Greshko.
- Reviews: GPT, Gemini, Grok and Claude models, asked on 29 and 30 December 2026.
