# Outside review of Round 51 (the two-halves word map)

*29 December 2026. Written by one AI model (Claude Fable 5.2), started fresh. No person has checked it. Nothing was run on the manuscript. No word is given a meaning and no manuscript word is printed. For the book the only verdict words are lead, nothing and cannot tell.*

File names are in this repository. The two small test programs of the review are in `results/round51/review`.

## Short answer

1. **The verdict "cannot tell" is right, and the rule was applied as written.** But the write-up says more than the test shows. The score of 0.14 is not yet a fact about word order. I could make 0.14 and more on made-up text with no message and no word order at all.
2. The likeliest cause is dull: each half mixes the two writing styles and several sections, and "chance" was worked out for the whole half at once. Words that belong to one style then look like they attract each other.
3. The next step should be one made-up-text round that strips the dull causes one at a time, then one run on the book that reports the score after each strip.
4. My guess: about 8 in 10 that the 0.14 comes from habits with no message. About 2 in 10 that some of it is real word order.

## What I checked myself, and what I only reasoned

**Read in full:** ROUND51-PLAN.md, ROUND51-RESULT.md, ROUND51-SECOND-COPY-PLAN.md, the five result files in `results/round51`, `src/round51_trial.py`, `src/round51_signs.py`, `src/round51_proof.py`, `src/round51_run.py`, WORD-GRAPH.md, ROUND48-RESULT.md, LOOSE-CODE.md, ROUND30-RESULT.md, ROUND34-RESULT.md, NEARCOPY.md, KNOWN.md, CORRECTIONS.md, ROUND44-REVIEW.md, NEXT-ROUNDS.md.

**Read in part:** LINESTARTS.md (top and the "how sure" table), BACKLOG.md (first table and the last three), `src/round36_books.py` (the fitting writer and the topic writer only), `src/round48_books.py` and `src/word_weights.py` (tops), the first lines of `results/word_roles`, `results/word_match` and `results/small_language`.

**Counted myself:** every figure I quote from `results/round51/trial.json` (615 made-up books).

**Run myself, on made-up text only:** `results/round51/review/sim.py` and `levels.py`. They copy the scoring steps of Round 51 by hand (I did not import the project's code). Each row below is 3 to 5 made-up books of 200 pages.

**Only reasoned:** every chance figure, everything about what the manuscript would do, points 7 to 9 in section 1, and all of sections 3 to 7.

**Not opened:** the typed copies, `src/book.py`, `src/loader.py`, any answers folder, anything about the four sealed leaves.

## 1. Is Round 51 sound?

The run is sound. The reading of it is not. Faults, most important first.

| # | The fault | How I know |
|---|---|---|
| 1 | **"Chance" is worked out for a whole half, but a half is a mix of two writing styles and several sections.** Dealing pages "inside each writing style" keeps the halves balanced. It does not take the mix out. Words that are common in one style and rare in the other end up side by side more than the pooled chance expects, in both halves, with no word order at all. | Reproduced. See the table below: 0.07 to 0.20 from style alone, 0.15 from sections alone. With chance worked out inside each style or page it falls to 0.00. |
| 2 | **The "topic writer" could not test this.** By its code, the commonest 6 in 100 word forms are shared by all topics. If the list is in order of how common words are (I did not confirm this), topics never touch the 100 commonest words. Also none of its 30 books had 1,000 pairs, so it is missing from every row at the level that counts. | Read in `src/round36_books.py`; counted in `trial.json`. |
| 3 | **A word standing beside itself is counted.** Exact repeats raise the score. So does a word that simply clumps on some pages, with no repeating habit at all. | Reproduced: 0.03 to 0.09 from repeats, about 0.05 from clumping. With same-word pairs left out it is 0.01. |
| 4 | **"Stays the same through the book" is not shown.** The halves are every other page. The two sides of a leaf are in different halves. The test shows only that neighbouring pages are alike. | Read in `halves()` in `src/round51_proof.py`. |
| 5 | **The 1,500 level rests on very few books.** The mark (0.068) is 0.8 times the lowest of 3 books of the loosest word code. "The marks hold" was checked on 3 new covered books. The fitting writer's range (0.10 to 0.37) is 3 books. The mark hardly moves from 1,000 pairs (0.065) to 1,500 (0.068) though every score grows with pairs. | Counted in `trial.json`, `marks.json`, `check.json`. It does not change the verdict: the book is over the mark at all four levels. |
| 6 | **The made-up books are unlike the book in the very thing measured.** The book has 3,488 and 3,235 pairs of common words in a half. The made-up books have about 1,100 in the middle, and only 17 of 615 reach 3,000. So the book's common words are far more common than theirs, and the books compared at 1,500 pairs are an odd few. | Counted in `trial.json`. |
| 7 | **"0 is not at all, 1 is the same" misleads.** The score is mostly a measure of how much is signal and how much is counting noise. A made-up book whose halves follow exactly the same word habit scored 0.07 at 400 pairs, 0.20 at 1,500 and 0.35 at 6,000. So "0.14 against 0.32 for word codes" is not "less than half as alike". | Reproduced (`levels.py`). |
| 8 | **The result table leaves out message kinds that sit at the book's score.** At 1,500 pairs: many signs with a copying clerk 0.14 to 0.25 (9 books), a word for a letter in set places 0.10 and 0.24, spelling choice 0.10 and 0.14. | Counted in `trial.json`. |
| 9 | **The two copies were not dealt the same way.** The second copy drops the big fold-out before dealing, so from there on the turn flips for that style. I think this is true but I am not sure, because I did not open the page list. If so, 0.136 and 0.137 are two different deals. That is mildly good news (the deal does not matter much), but it is not "the same test on two typings". | Reasoned from `run_once()` in `src/round51_run.py`. |
| 10 | **Step 3 takes out one typed letter, not one sign.** In the typing alphabet some signs are two letters. So part of the plain sign tie is still in the score. The result page does list "more than one sign" as a cause. | Reasoned. A two-sign tie reproduced 0.05 to 0.36. |
| 11 | Small: pages with no style are dealt as style A. The first copy's score is written to a file before the second run, so "no figure is shown" depends on nobody opening it. | Read in the code. |

I found no arithmetic error and no bug that changes a number. The fitting step in `beyond_signs` does what the plan says.

**One doubt I tested and dropped.** I expected that dealing pages in turn (so each leaf is in both halves) would lift the score by itself. In my made-up books it did not: dealing whole leaves gave the same score.

### What made-up writers with no message scored (my runs, 1,500 pairs in each half)

| Made-up writer, no message | Lowest | Middle | Highest |
|---|---|---|---|
| Words drawn alone, with the one-sign tie | -0.01 | 0.00 | 0.01 |
| Two styles with different word rates, mild | -0.01 | 0.02 | 0.03 |
| Two styles, strong (a typical word is 4 times as common in one style) | 0.05 | 0.07 | 0.15 |
| Two styles, very strong | 0.14 | 0.20 | 0.41 |
| Five sections with different word rates, strong | 0.12 | 0.15 | 0.29 |
| Each page has its own word rates, strong (clumping) | 0.02 | 0.05 | 0.06 |
| Repeats the word before, 2 in 100 | 0.01 | 0.03 | 0.03 |
| Repeats the word before, 4 in 100 | 0.05 | 0.09 | 0.11 |
| Writes a look-alike of the word before, 5 in 100 | 0.03 | 0.06 | 0.08 |
| Writes a look-alike of the word before, 10 in 100 | 0.14 | 0.18 | 0.19 |
| Tie between the last two and first two signs, mild | 0.04 | 0.05 | 0.06 |
| The same, middling | 0.16 | 0.19 | 0.21 |
| 10 fixed pairs (a split word or a favourite pair), 1 time in 10 | 0.02 | 0.02 | 0.07 |
| The same, 3 times in 10 | 0.06 | 0.14 | 0.19 |
| 8 words that like the line start and 8 the line end, 10 times | -0.01 | 0.00 | 0.01 |
| **All of the above at once, each mild** | **0.22** | **0.25** | **0.33** |
| For comparison: a true habit between whole words | 0.18 | 0.21 | 0.23 |

Mild habits add up. Six mild ones together beat the book's 0.14 with room to spare.

## 2. Likely causes of 0.14 without a message

The chances say which single cause is the biggest part of the 0.14. They add to 100 and are my guesses.

| Rank | Cause | Chance | The made-up writer that tests it | The number that settles it on the book |
|---|---|---|---|---|
| 1 | Style and section mix inside a half | 30 | Words drawn alone on each page. Each style and each section has its own word rates, set to the rates measured in the book for the 100 commonest words | The same score with chance worked out inside each page. Under 0.05: this was it |
| 2 | A message or other real word order | 18 | See section 3 | Still over the mark after every strip in section 7 |
| 3 | A sign tie longer than one sign, on both sides | 18 | Words drawn alone, then fitted to the word before by a table of the last two and first two signs. The table is learned from the book's rare words only | The score with that table inside "chance". A fall of more than half: this was it |
| 4 | Repeats and clumping (a word beside itself) | 12 | Page word rates as in the book, plus repeats at the book's rate | The score with same-word pairs left out. Compare 0.14 with what is left |
| 5 | Split words: an unsure space that cuts one word into two common words | 8 | Join and split 10 to 30 common words at the rate the first typed copy marks spaces as unsure | The score with unsure spaces joined. Also: how much of the score sits in the 10 strongest pairs |
| 6 | Favourite whole-word pairs kept in the head (the fitting writer, whole-word kind) | 6 | The fitting writer, whole words, with the book's word rates | Nothing settles it by counting. It is a made-up grammar. See section 3 |
| 7 | A look-alike of the word before | 5 | Copy the word before with one sign changed, at 2, 5 and 10 in 100 | The score with pairs one sign apart left out. NEARCOPY.md found this habit weak, which is why it ranks low |
| 8 | Place in the line | 2 | Words with the book's measured leaning to first, second, last and next-to-last place | Chance worked out by place in the line. In my runs first and last place alone gave 0.00 |
| 9 | Mixture of scribes, or the deal itself | 1 | Leaves with their own word rates, dealt both ways | Whole leaves dealt against pages dealt. No difference in my runs |

Most likely no single cause does it. Causes 1, 3 and 4 together are my best guess.

## 3. If there is a message, what kinds fit all results at once?

The kinds must be invisible to the frozen finder (Round 48 score near 1), weaker than every strict word code in Round 51, between empty books and real books on far pairs (Round 30), and not sitting in the line starts (Round 47).

| Kind | Fits Round 48 | Fits Round 51 (0.14) | Fits Round 30 | Trouble |
|---|---|---|---|---|
| A loose word code or small private language: few plain words, about four spellings each | Yes, some books (LOOSE-CODE.md) | Yes: 0.08 to 0.45 | Likely | Needs a plain text with very few different words |
| Sign groups where the spaces mean nothing | Cannot tell | Just: 0.15 to 0.26 | 4 of 29 | The book is under the lowest of 8 books |
| Many signs for a letter, with a copying clerk | Cannot tell | Just: 0.14 to 0.25 | Yes | Finder missed all of this kind |
| Half message, half filler | Cannot tell | Yes: 0.01 to 0.40 at smaller sizes | 6 of 29 | Not tried at 1,500 pairs |
| Thin message, set places, spelling choice | Yes | Yes | Yes | They fit by being invisible. No test here can see them |

The best no-message writer is: page word rates by style and section, a sign tie of two signs, repeats, and a few favourite pairs.

**The one test that best separates them: does the tie between two words follow their spelling, or the words themselves?**

- A habit of the hand works by shape. It should treat any two words with the same endings and starts alike. So a rule learned on one set of words should predict the pairs of other words.
- A message works by word. Two words that look alike should keep different company.
- So: learn the sign tie on the rare words, take it out of the common-word map, also take out page, place and repeats, and see what is left. I call this the stripped score.

One thing no count can do: tell a message from a writer who keeps a table of favourite whole-word pairs in his head. That writer is a made-up grammar. The only argument against him is that a person cannot hold such a table for long.

## 4. The idea of weights on many sides, and comparing graphs

**What it can honestly tell us**

- Whether the book has words that behave like small joining words in old books: spread evenly, mixing with many next words, seldom doubled. In six old books "and", "or" and "but" were found by behaviour alone about half the time (WORD-GRAPH.md).
- Whether the book's graph has the same overall build as graphs of books with a message: a few hub words, clear groups, pairs that have a fixed order.
- It needs no reading and no key.

**What will fool us**

- Many of the weights are about layout, not meaning: line start, label, style, section. Two books laid out alike will look alike.
- The matching program always gives a match. Only the gap to shuffled text counts.
- Matching to another book fails even in the same language (12 of 61). So it cannot name a word in an unknown book, and must not be used to.
- Every cause in section 2 shapes the graph. A graph of the raw book is mostly a picture of styles and sections.
- Many numbers can be read off one graph. Picking the striking one afterwards finds patterns in anything.

**The smallest version worth running:** one number, fixed first. Of the 30 commonest words, how many have the small-word profile (even spread, many different next words, seldom beside itself, not tied to the line edge), with chance worked out inside each page? Set it beside old books and the no-message writers. This is Round 49. Draw the picture only after the verdict, as a description.

## 5. Should we train a model on the book?

**To fake the book: yes, but small, and as a measuring tool.**

- Use counting models, not a large network. The book has about 35,000 words. A large network would learn the pages by heart.
- What is learned: how well each kind of knowledge predicts pages it has not seen. First the signs inside a word. Then add the ending of the word before. Then the place in the line. Then the page. Last, which word the word before was. The gain from that last step is the amount of true word order, in plain units.
- This is the stripped score again, measured another way. If both agree, trust rises.

**To read made-up ciphers dressed like the book: no, not now.**

- It would learn to spot our own workshop's books. The first finder did: 5 false alarms in 20 on books made by others.
- A model that writes out a "reading" will write fluent text for anything.

**How to judge any such model so it cannot find messages in everything**

1. It must be allowed to answer "cannot tell".
2. Test it on empty books from makers it never saw, some made by other people. More than 1 false reading in 20: it fails.
3. A reading must work backwards: a short fixed rule must turn the reading back into the exact text.
4. The rule is fixed on some pages and tried on pages kept apart.
5. The rule plus the reading must be shorter than the best no-message description of the same pages.
6. The same search on shuffled pages must find nothing.

## 6. New questions

| # | Question | Cheapest test | What counts as an answer | Worth | Needs the manuscript |
|---|---|---|---|---|---|
| 1 | Is the map the same far apart as close by? | Score neighbouring leaves against each other, then gatherings far apart in the same style and section | A message keeps its score far apart. A local habit loses it | High | Yes |
| 2 | Does spelling predict the pairs? | The stripped score of section 3 | Left over under the mark: nothing for kinds that keep words whole | High | Yes |
| 3 | How many pairs carry the 0.14? | Leave out the 10 strongest pairs and score again. Report counts only, no words | Most of it in 10 pairs: split words or set phrases. Spread out: a broad habit | High, cheap | Yes |
| 4 | Does the map carry on across a line end? | Map of last word of a line to first word of the next, set against the map inside lines | Alike: running text wrapped into lines. Not alike: the line is the unit | Middle | Yes |
| 5 | Is there a map two words apart that the one-apart map does not explain? | Score pairs with one word between, after taking out what the one-apart map predicts | Yes points to grammar. No points to a chain habit | Middle | Yes |
| 6 | How high could the book score at all? | Split each half's pairs at random and score the two parts | Gives the ceiling. 0.14 near the ceiling means the halves agree fully | Middle, cheap | Yes |
| 7 | Do the two typed copies disagree where the score sits? | Score with unsure spaces joined, then split | A large change: the 0.14 is partly a typing choice | Middle | Yes |
| 8 | Can six mild habits, each at its measured size, hit 0.14 and the answers to 1 to 5 together? | Build that one writer on made-up text, write down its guesses first | It hits all: no message needed for this result. It misses some: those are the leads | High | No (sizes come from published counts) |

Each test on the book needs its own public plan and counts in the ledger.

## 7. The next three rounds

**Round 52: prove the strips on made-up books. No manuscript.**

- Strips, in fixed order: chance inside each page; same-word pairs out; chance by place in the line; the two-sign tie learned from rare words; pairs one sign apart out.
- Writers: each habit of section 2 alone, all together, and the covered message kinds.
- Pass marks: at least 19 in 20 all-habit empty books end under 0.03. At least 9 in 10 strict and loose word codes keep half their score or more. In my small runs a true word habit kept 0.18 of 0.21, and the all-habit writer fell from 0.25 to 0.08 with only the first two strips.
- If the fitting writer (whole words) cannot be told from word codes, say so in the plan. Then no "lead" is possible.

**Round 53: the stripped score on the book, once on each copy.**

- Report the score after each strip, at 1,500 and 3,000 pairs.
- Stripped score under the mark on both copies: **nothing**, for kinds that keep each word as one written form.
- Over every all-habit empty book on both copies, and still there far apart (question 1): **lead**, to be tried a second way before anyone reads anything.
- Anything else: **cannot tell**.

**Round 54: one no-message writer, guesses first (question 8, and Round 46).**

- Fix its settings from counts already published. Write down what it will score on the raw Round 51 score, each strip, across line ends and two words apart.
- Pass: it lands within the spread of its own 20 books on at least 5 of 6 figures. Then Round 51's 0.14 needs no message.
- Fail on the same figure on both copies: that figure is the next thing to study.

Round 49 (small words) can run beside these, with chance worked out inside each page.

## Limits of this review

- My made-up writer is simple: 2,000 words, 200 pages, lines of 9 words. The sizes of its habits are not fitted to the book, so my scores show what can happen, not what did.
- "Strong" and "mild" are my labels. Whether the book's style gap is mild or very strong decides cause 1, and I did not measure it.
- I ran few books for each row (3 to 5).
- One model wrote this. No person has checked it.
