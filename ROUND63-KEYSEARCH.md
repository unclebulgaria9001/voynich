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

The pass mark was: every book with Latin must beat every book without by at least 0.3. The gap was 1.7. See the corrections below for what is wrong with that mark and with "key found".

In the 20 books with Latin, 1,349 of 1,480 spellings came out as the right letter (91%). The whole table was right in 15 books.

## Corrections, 30 December 2026

A review by a Claude Fable model found four faults in this page. All four were right. The figures below are recounted.

1. **"More search time did not help" was not a test.** The search stops by itself, so the extra time was never used; the second run gave the same figures to the last digit. Why a quarter fails is given below instead.
2. **"Key found" was too generous.** A book has two tables, one for each writing style. We counted a book as found if either table came out. The count below is by table.
3. **The pass mark moved.** In the code it was "0.3 above the best book without a message". Where every such book came out "all silent" that bar fell far below zero. The count below uses a fixed mark: the held-back pages must score at least +0.3.
4. **The mark and the first result were published together,** so we cannot show the mark came first. It is fixed from here on.

Also: "no false alarms in 200" was 232 searches of 112 different books.

## The panels, counted by table with a fixed mark

The search has two more first guesses than in the first panel. Made-up books only. In every panel the search was told the right cut of the word.

| Panel | Tables found, of all tables | Books with both tables found | Books without a message over the mark |
|---|---|---|---|
| Half the words | 39 of 40 | 19 of 20 | 0 of 40 |
| The letter sits in the front and ending | 23 of 24 | 11 of 12 | 0 of 32 |
| The whole word carries the letter | 24 of 24 | 12 of 12 | 0 of 32 |
| The 40 commonest words silent | 24 of 24 | 12 of 12 | 0 of 32 |
| Nine spellings for each letter | 7 of 24 | 0 of 12 | 0 of 32 |
| **A quarter of the words** | **1 of 24** | 0 of 12 | 0 of 32 |
| **A tenth of the words** | **0 of 24** | 0 of 12 | 0 of 32 |

"Found" means the pages set aside score +0.3 or more. It does not mean every spelling is right: at a half, 24 of 40 tables came out with no wrong spelling.

**For this first search the limit is a half, with few spellings.** With nine spellings for each letter, or at a quarter, it mostly fails. A second search, below, reaches a quarter.

**Why a quarter fails** (the review's measurements on the same made-up books): the score is sound, since the true key beats "all silent" in 24 of 24 tables. The first guess is the fault. At a half, the 40 commonest word parts are 80 to 88 in 100 true spellings. At a quarter the guess is 44 in 100, and the search cannot climb out. The second kind of first guess, which the same review had proposed, holds almost no true spellings and is withdrawn.

## A quarter now works, for one cut of the word (second search, 30 December 2026)

A second search, [src/round63_keysearch2.py](src/round63_keysearch2.py), keeps the score and the judging of the first and changes only the first guess. Made-up books only. It was built on 16 fresh books and then run **once** on the test books.

| Test, counted by table, fixed mark +0.3 | Tables found | Books with at least one table | Books without a message over the mark |
|---|---|---|---|
| A quarter of the words | **21 of 24** (was 1 of 24) | 12 of 12 | 0 of 32, all came back "all silent" |
| Half the words, to check nothing was lost | 16 of 16 | 8 of 8 | 0 of 8 |

Spellings right at a quarter: 770 of 877. 20 silent word parts were wrongly given a letter. The three tables it missed are all in writing style A, which has the fewer hidden letters (about 1,700).

**What changed.**
1. **The first guess comes from the fronts of words.** Our scribe adds the front of a speaking word by habit, whatever the letter. So a word part that carries a letter takes fronts in the same mix as all words do. The 40 parts whose fronts depend on them least hold 27 to 36 of the 37 true spellings.
2. **Many cheap tries** in place of four long ones. Each try keeps the best of 24 short solves and then polishes once.

**The catch, and it is a big one.** The new first guess leans on how *our* scribe builds a word: front chosen apart from the part that carries the letter. A real writer who chose whole words for each letter would break it. So this result says the search can reach a quarter in books of our own making. It does not yet say so for any other maker's book.

**Correction, added 30 December 2026.** The builder went back over its own report and made these points, which this page had left out:

- The search was changed three times while it was being built. The four versions found 5, 6, 7 and then 8 of the same 8 practice books with Latin. So the 8 of 8 is flattering. The fair figure is the single run on the test books, 12 of 12.
- The idea of using word fronts came from reading our own scribe's code, and was picked by checking it against the true keys of the practice books. The search does not use that knowledge while it runs, but the test books come from the same scribe. This is one more reason for the catch above.
- When told which words speak, the solving step found the full key in 3 of 4 first trials, not every time.

Three other ways were tried and failed: a hidden "speaks or not" state, slow cooling, and a Latin model that expects gaps. One book takes about 8 minutes.

## Harder tests: marks fixed before the run

Published on 30 December 2026 **before** any of these is run. The second search is frozen as it stands in this commit: no change to it during these tests. Made-up books only. Each test is run once. A table is "found" when its set-aside pages score +0.3 or more.

| Test | Books | Pass mark |
|---|---|---|
| A. A different maker: for each letter the writer picks a whole word from a list, and silent words come from our no-message writer. Latin in a quarter and in a half of the words | 12 and 12, with 12 and 12 letter-shuffled twins | At least 9 of 12 books with a table found, at each size; no twin over the mark |
| B. Harder empty books: the hidden letters are Latin written backwards (12), and fresh no-message books (20) | 32 | None over the mark |
| C. The cut of the word not told: all three cuts are tried and the search must choose by its fit score, never by the set-aside pages | 12 at a quarter, 4 of each cut | The right cut chosen and a table found in at least 10 of 12 |
| D. A tenth of the words | 12, with 12 twins | At least 9 of 12 books; no twin over the mark |
| E. Nine spellings for each letter, half the words | 12, with 12 twins | At least 9 of 12 books; no twin over the mark |

We expect A to fail: the new first guess leans on how our own scribe builds a word. Whatever comes out is reported.

## Harder tests: results (30 December 2026)

Counted from the result files; the code is [src/round63_harder.py](src/round63_harder.py). Every book has two tables, one for each writing style.

| Test | Result | Mark | Verdict |
|---|---|---|---|
| A. Another maker, a half of the words | 0 of 12 books found; 0 of 12 twins over the mark | 9 of 12 | **fail** |
| A. Another maker, a quarter | 0 of 12 books found; 0 of 12 twins over the mark | 9 of 12 | **fail** |
| B. Harder empty books | 0 of 32 over the mark (12 with Latin written backwards, 20 fresh no-message books) | none | **pass** |
| C. The cut of the word not told, a quarter | right cut and a table found in 5 of 12: middle and ending 4 of 4, front and ending 0 of 4, whole word 1 of 4 | 10 of 12 | **fail** |
| D. A tenth of the words | 0 of 12 books found; 0 of 12 twins over the mark | 9 of 12 | **fail** |
| E. Nine spellings for each letter, half the words | 5 of 12 books found (5 of 24 tables); 0 of 12 twins over the mark | 9 of 12 | **fail** |

**What this means.** The second search is proved for one kind of lock only: the middle and ending of a word carries the letter, about 37 spellings, in books by our own scribe. Away from that it nearly always answers "all silent". So a "nothing" from it would mean little, and it will not be run on the manuscript as it stands.

- **No false alarm in any test.**
- **A quarter is reached with the middle-and-ending cut only.** Not with the other two cuts, and not yet shown for another maker.
- **Another maker's book is missed at a quarter and at a half.** We said beforehand that we expected this. The first guess from word fronts leans on how our own scribe builds a word. At a half the other maker also has about 5 or 6 spellings for each letter, so that test mixes two difficulties.
- **"No false alarm" is weak evidence here.** In tests A and D the search also found nothing in books that do hold Latin. A search that is nearly always silent will not ring falsely either.
- **In test C no wrong cut was ever chosen.** The seven missed books were silent under all three cuts.

**Corrected the same day.** The first version of this table said "5 of 21 tables" for test E; it is 5 of 24, because three books' silent tables had been left out of the count. It also said "the floor is a quarter" without naming the cut, and it was dated a day late. A review by a Claude Fable model found all three.

## Why the second search fails, and what comes next

Measured by the review on made-up books, using the true key for diagnosis only. These are small trials and not a proof.

| Fault | What was seen | The mend, tried on fresh books |
|---|---|---|
| **The first guess leans on our own scribe.** It looks at the fronts of words | On the other maker's books it holds 10 to 15 true spellings in 40. A plainer guess, the commonest word parts, holds 32 | With the plain guess, books where the whole word carries the letter, at a quarter: 6 of 6 tables |
| **It solves only 40 word parts at first.** With nine spellings a letter, 100 to 143 carry one | One solve of 40 found 0 of 24 tables. One solve of 100 found 17 of 24 | Solving 100 and 140: 6 of 6 tables in the larger writing style, 0 of 6 in the smaller, 0 of 3 twins |
| **The front-and-ending cut at a quarter** | Still unsolved | 1 of 6 tables |

The third search was built from these. Its results are in the next section.

## The third search, results (31 December 2026)

Two first guesses, several sizes, a fixed number of tries and no clock. It reads each book 24 ways: six cuts of the word, two line orders, Latin forward or backward. All results are on made-up books, with a third of the pages set aside. AI made and checked this. No person has checked it.

| Books | Keys found, right way of reading, score over +0.20 |
|---|---|
| The full practice set, books by both makers | 76 of 78 |
| Ten kinds of key like those of about 1400, half of the words speaking | 40 of 40 |
| Four of those kinds, a quarter of the words speaking | 21 of 24 |

**A false alarm.** The first pass mark was +0.20, set from 46 no-message books, and none of 22 fresh ones went over. Then one no-message book in the practice set scored +0.223. It is a scrambled book made with the published [Naibbe cipher](https://github.com/greshko/naibbe-cipher). It fooled the reading that learns one or two parts of a word. So the first mark failed.

**The new mark is +0.25.** It comes from all 100 no-message books searched so far, by the same kind of rule. None of the 137 keys found rightly is lost. The rule was written after the false alarm was seen, so only fresh books can test it: none of 12 went over. The margin is thin: the highest scored +0.228, and a rough curve says about 1 book in 100 of the worst kind could still reach +0.25.

**Wrong signs in the typed text are the main limit.** The search was told the right way of reading here, so the real search will do no better.

| Wrong signs in 100 | Keys found, at the new mark |
|---|---|
| 0, 1 and 2 | 6 of 6 each |
| 3 | 4 of 6 (5 at the first mark) |
| 5 | 0 of 6 |

**Other limits.** With a quarter of the words speaking, a "no key" can be a miss: the true key was there in all three misses, and scored over the mark. Where a word part stands for two or three letters, only one of them is read. Programs: [src/round63_keysearch3.py](src/round63_keysearch3.py), [src/round63_keysearch3.rs](src/round63_keysearch3.rs) and [src/round63_recipes.py](src/round63_recipes.py).

## Could we tell which language it is?

Measured by the review on known texts, with no manuscript text. "Order" means that the letters before help to guess the next one.

**Order can be found without knowing the language.** In all nine languages tried, every sample of real text scored above every shuffled copy, from 2,000 letters up. But a text made with a table and a card with holes scored higher than real Latin. So order is not proof of a language.

**With the letters renamed, so that only habits are left, can the language family be named?** By family, at three lengths:

| Family | 2,000 letters | 5,000 letters | 20,000 letters |
|---|---|---|---|
| Romance, with Latin | 242 of 248 | 223 of 232 | 174 of 177 |
| Semitic | 52 of 53 | 49 of 50 | 43 of 44 |
| Germanic | 28 of 40 | 29 of 38 | 30 of 33 |
| Greek | 12 of 24 | 18 of 24 | 12 of 19 |
| Slavic | 0 of 16 | 1 of 16 | 6 of 16 |
| All, with the few Turkic samples | 345 of 392 | 321 of 365 | 265 of 289 |

The total looks like 9 in 10, but most samples are Romance. **Outside Romance it is about 7 to 8 in 10, and Slavic is mostly missed.** The exact language was right 73 to 82 times in 100. All of this is on clean letters; letters recovered by a search would have mistakes in them.

## A gap found on 30 December 2026: habit could look like a key

In the manuscript each word leans on the word before it. That habit runs through the whole book, so it also holds on the pages set aside. Our books without a message shuffle the letters or come from a no-message writer, and none was built to keep this habit in the word parts the search reads. A search could take the habit for a message.

**What we will add before the search is frozen:**

- **Empty books that keep the order of neighbours.** Each word part is drawn from the one before it. None may score over the mark.
- **The same kind of twin made from the manuscript's own words** in the real run. A key must beat every one of them.
- **An outside maker:** text from the published [Naibbe cipher](https://github.com/greshko/naibbe-cipher), beside our own second maker.

And a "nothing" will speak for this one kind of lock only: a part of a word stands for a letter, with few spellings. A review of our records by a Claude Fable model found this gap.

## Three more tests: backwards, shorthand, and no language at all

Marks published on 30 December 2026 **before** these are built or run. The idea is the project owner's: the search should not care which way the text runs, and should cope with clerks' shorthand. The search itself stays frozen; only the model of the hidden language changes. Made-up books only. Each test set is run once. A table is "found" at +0.3 or more on the set-aside pages.

| Test | Hidden text | What the search is given | Books | Pass mark |
|---|---|---|---|---|
| F. Either direction | Latin written backwards, at a half and at a quarter. Also forward Latin, to check nothing is lost | A forward and a backward Latin model. It keeps the one with the better fit score on the fitted pages, never the set-aside pages | 12 backwards at each size, 12 forward at a quarter | At least 9 of 12 books at each, with the right direction chosen |
| G. Shorthand | Clerks' Latin with its shortening signs, at a half and at a quarter | A model built from other shorthand Latin, never the hidden text | 12 at each size | At least 9 of 12 at a half. A quarter is reported; we expect it to fail |
| H. No language | Forward Latin, backwards Latin and shorthand, at a half | No model of any language. It learns letter habits from the fitted pages and is judged on whether they hold on the set-aside pages | 12 of each | At least 9 of 12 of each |

**Flukes.** More models means more tries. So for every test the same search, with the same number of tries, is also run on 32 books without a message (12 letter-shuffled twins and 20 no-message books). Pass needs none of them over the mark.

## Notes after a second review (30 December 2026)

A Claude Fable model reviewed the second search and the eight tests while they were running. No pass mark is changed. These notes are dated so the order is plain.

- **The quarter result is honest but it is a rate.** No leak and no tuning on the test books was found. Run again on four books with other random draws, style B was found 4 of 4 again; in style A one table was gained and one lost. Read "21 of 24" as "about 85 to 90 in 100, in books of our own making".
- **The time limit makes it wobble.** 240 seconds gives 13 to 36 tries, by how busy the machine is. For any run on the manuscript the number of tries will be fixed, not the seconds.
- **"0 of 32" supports only "fewer than 1 false alarm in 10".**
- **The word-front guess is an artefact of our scribe.** He writes a letter over the middle and ending of a habit word, so the front cannot depend on it. Under the "whole word" and "front and ending" cuts each word part has one front only, and the guess carries no information. We expect tests A and C to show this.
- **Tests B and F do not agree in wording.** Latin written backwards is a message. If the forward search fires on it in test B, that is a hit in the wrong direction, not a false alarm. Test B's mark stays as published, and its result will be read with this in mind.
- **"Backwards" in test F means the whole stream reversed.** Lines written right to left are a different thing and are not yet tested.
- **Test H needs a second condition:** every Latin book above all 32 empty books on its own scale.
- **Still missing:** empty books that keep the order of neighbours, a text by an outside maker, word parts that speak only sometimes, misread words, and a language other than Latin.

**The fit says nothing about how much of the text could carry a message.** Measured again on fresh books after the bug was mended: no message 0.23 to 0.28 from the manuscript's habits, a quarter 0.26 to 0.33, a half 0.34, three quarters 0.72. The first three cannot be told apart. Only "three quarters or more" fits worse.

## What it does not show

- **Nothing about the manuscript.** The search has not been run on it. A plan with pass marks will be published first.
- **One shape of lock only.** The letter sits in the middle and ending of a word, and half the words carry one. Other shapes are not tried yet.
- **A quarter at best, with one cut of the word, few spellings, and our own scribe.** A tenth, nine spellings for each letter and another maker's books all fail with the second search.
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
| A solver with a "silent" choice, judged on held-back text, proved on planted ciphers, with a plan committed first, word and half-word units, harder empty texts, and a run on this manuscript | The [voynich-testbench](https://github.com/Frostbyrne/voynich-testbench) by Frostbyrne. We found it on 30 December 2026, after our run |
| Cuts that follow our own model of the word, silent words charged in the same search, the figure "found at a half, lost at a quarter", and made-up books that copy the manuscript's habits | Ours, as far as we can tell. It is less than we first thought |

**What the testbench found matters for us.** With ciphers of the Naibbe kind planted, its search found nothing when it had to work out the cut of the words blind, and about half when the cut was given. It says the hard part is the cut, not the many spellings. Our proof gives the search the right cut, so it is the easier case. On the manuscript the cut is a guess, one of a short list.

It also reports that 208 planned tests on the manuscript showed no sign of a language. We have not checked that work.

## Next

1. Harder made-up tests for the second search: books by a different maker, empty books that keep the order of neighbours, the cut of the word not told, a tenth of the words, and nine spellings.
2. A published plan with pass marks.
3. One run on the manuscript: two thirds searched, one third held back.
4. A key is not believed on its score alone. Made-up books written with a found key must still give what the manuscript gave on our earlier tests, and the text read out must pass them too.

The words for the outcome stay the same: a lead, nothing, or cannot tell.

## Sources

- The count of spellings for each letter follows clerks' keys of about 1395 to 1430; see [SOURCES.md](SOURCES.md).
- The idea of a scribe who picks among spellings owes much to the [Naibbe cipher](https://github.com/greshko/naibbe-cipher) by Michael A. Greshko.
- Reviews: GPT, Gemini, Grok and Claude models, asked on 29 and 30 December 2026.

## Results of tests F, G and H (30 December 2026)

Each set ran once, on made-up books, against the marks published above. Counted twice from the result files: by the builder and again by the main session. A table is found at +0.3 or more on the set-aside pages. The choices fixed before each run are in `src/round63_models.py`.

| Test | Books found | Tables found | Mark | Books with no message over the mark | Verdict |
|---|---|---|---|---|---|
| F. Backwards Latin, half the words | 12 of 12, direction right in all | 24 of 24 | 9 of 12 | 0 of 32 | **Pass** |
| F. Backwards Latin, a quarter | 12 of 12, direction right in all | 22 of 24 | 9 of 12 | | **Pass** |
| F. Forward Latin, a quarter | 12 of 12, direction right in all | 22 of 24 | 9 of 12 | | **Pass** |
| G. Clerks' shortened Latin, half | 7 of 12 | 8 of 24 | 9 of 12 | 0 of 32 | **Fail** |
| G. Clerks' shortened Latin, a quarter | 0 of 12 | 0 of 24 | reported only | | As expected |
| H. No language given: forward Latin | 10 of 12 | 15 of 24 | 9 of 12 | 0 of 32 | Meets its mark |
| H. No language given: backwards Latin | 12 of 12 | 16 of 24 | 9 of 12 | | Meets its mark |
| H. No language given: shorthand | 8 of 12 | 12 of 24 | 9 of 12 | | **Fail**, by one book |

- **Test F passes.** The search does not care which way the hidden Latin runs, and picks the right direction from the fitted pages alone. Lines written right to left are a different thing and are still not tested.
- **Test G fails.** The search mostly found the right table, but the score stayed under the mark: the two shorthand texts write their signs differently, so a model made from one judges the other harshly. The fault is in the judge's model, not the search. It is still a fail.
- **Test H fails as a whole.** It needed all three sets, and shorthand missed by one book. The second condition, every book with a message above all 32 without, also fails for shorthand: its lowest book scored -0.042, and the best book with no message -0.018. Forward and backwards Latin meet both conditions.
- **No false alarm in any set** (0 of 32 each time). As noted above, that supports only "fewer than 1 in 10".
- Limits: the choices for G and H rest on 4 to 8 trial books, and F had no trial search, only a check of how the true table scores.

