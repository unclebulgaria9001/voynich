# What we are trying to find

*31 December 2026. AI wrote this. No person has checked it. Nothing here is met today.*

**We are looking for one of three things: the key, the rules, or the language.** "None" and "cannot tell" stay allowed answers for each.

| Target | In plain words | What it would count as |
|---|---|---|
| **1. The key** | Which signs stand for which letters, and how to read them off | A reading, if it passes every check in [SOLVED.md](SOLVED.md): the key works on pages it was not made from, and people who know the language can read the result |
| **2. The rules** | How the text was put on the page: how signs make a word, what a line does to its words, how one word leans on the next | A stop on the way. It tells us where a key could be, and where it could not |
| **3. The language** | Which language lies under the writing, even before there is a key | A clue, never a reading. It tells the key search which letters to expect |

The order of work is rules, then language, then key, because each one narrows the next:

```
 1. the rules        2. the language        3. the key           4. the check
 undo each layer ->  read the ripple   ->   fit letters to   ->  two keys, from odd and from
 of writing habit    that is left           the signs            even pages, must agree
```

## The techniques, and what each is for

| Technique | Finds | Where it stands |
|---|---|---|
| **Key search.** A search over tables that turn word parts into letters | The key | Proved on made-up books. Running on the manuscript as Round 65 ([plan](ROUND65-PLAN.md)). Next with shortened Latin, Round 70 |
| **Ripple.** One letter changes the odds of the next few, fading with distance | The key, the language | Helps to find letters, but also "finds" letters in books with no message ([Rounds 68 to 76](ROUNDS68-76.md)) |
| **Undo the layer first.** Take away the grouping, then look for the ripple | The rules | On made-up books: 52 of 60 messages seen, against 15 on the raw words. Not yet safe enough: Round 74, second version |
| **Sort by step.** Compare only words written under the same rule | The rules, the key | Designed, Round 75 |
| **Two keys must agree.** Work the key out twice, from odd and from even pages | The check on a key | Designed, Round 75 |
| **Join look-alikes.** Treat near-twin words as one word, then see if word order comes back | The rules, the language | Being built, Round 76 |
| **Skip one.** Does a word return two places on more than next door? | The rules | Planned, Round 78 |
| **Fill the line.** Were short words picked when the line was nearly full? | The rules | Planned, Round 79 |
| **Label chain.** Was each label made by changing the one before? | The rules | Planned, Round 80 |
| **A graph of every book.** The same figures for each book we can read, for old ciphers and for the manuscript | What it is most like | 55 readable books, 48 made-up books that borrow nothing from the manuscript, and a real cipher book of the 1600s are in hand |
| **A contest between programs.** Which program tells a message from none, in books by makers it never saw? | Whether any method can be trusted | Round 73. The first entry failed on unseen makers |

Every technique is proved on made-up books first. None goes to the manuscript before its marks are published.

## A look at the layers in the book (exploration, not a finding)

An AI model (Fable 5.2) read the whole book through our logged reader and counted about 1,800 figures. With so many, about 90 look special by luck alone. It was asked how many layers of structure it could see, in the order it would undo them.

| Layer | What it does | More like |
|---|---|---|
| 1. Signs build a word | One sign strongly gives away the next | A cipher step or a writing habit: it cannot tell |
| 2. Style, section, sheet, page | The choice of words shifts from place to place | A habit |
| 3. Line ends and paragraph starts | First and last words differ from the rest | A habit |
| 4. The tie to the next word | The end of a word changes the start of the next | A habit |
| 5. Nearby reuse | Words come back within a few places, then fade | A habit |

- With all five taken away, about half of what a word holds is still not explained. A message could be there, or free choice.
- It saw no wheel, no table that comes round, and no rules taking turns: repeats bunch nearby and fade, with no steady distance. This agrees with [PERIOD.md](PERIOD.md).
- One small thing to test: in the second writing style a word returns two places on more often than next door (1.56 against 1.20 times chance). Most of it goes away when chance is worked out inside the line, so it may only mean that a line has its own words.

A layer of structure is not a layer of cipher. Habits of writing make layers too.

## How wheels and tables are solved, and where this book stops us

1. Find the size of the wheel: repeats that keep coming at the same distance.
2. Deal the text into piles by that size. Each pile then has one simple table.
3. Solve each pile from how common its signs are and from which follow which.
4. Line the tables up against each other.
5. Check the key on text that was not used.

The book stops us at step 1: no steady distance shows. That leaves no wheel, a wheel that starts again or moves unevenly, or silent words that throw the count off.

## Working backwards from the book (exploration, half done)

The project owner's point: our made-up books pass our tests, but the manuscript is like none of them. So an AI model (Fable 5.2) started from the manuscript. It learned each layer on the odd pages and measured on the even pages, in bits for each word. The second half of this work, which looks at what is left, is not done yet.

| Layer taken away | Takes | Left |
|---|---|---|
| Nothing: any sign as likely as any other | | 39.6 |
| How common each sign is | 16.3 | 23.3 |
| The sign before | 10.6 | 12.8 |
| The two signs before | 1.26 | 11.5 |
| A list of the words on the odd pages | 0.001 | 11.5 |
| Style, section and page | 0.15 | 11.4 |
| Place in the line, paragraph start | 0.20 | 11.2 |
| The tie to the word before | 0.10 | 11.1 |
| Nearby reuse | 0.02 | 11.05 |

- **The rule for which sign follows which takes 28 of the 39.6 bits. All the other layers together take under half a bit.**
- A list of known words adds nothing to that rule, and 17 in 100 words on the even pages never come on the odd pages. We have not yet checked how ordinary books do on this figure.

**What any maker of this text must do:** build words by a rule that looks two signs back and starts again at each word; keep making new words; let the last sign lean on the next word inside a line; treat the first and last word of a line differently; drift by style and section; repeat a word next door about 9 times in 1,000.

**What it must not do:** carry word order; have a wheel or a fixed distance between repeats; draw from a fixed list of words; carry the tie over a line end.

| Kind of maker that fits | What it says about a figure nobody has counted |
|---|---|
| A writer with no message who goes sign by sign from a small table | New words are no nearer to old words than the table's own words are |
| Copy a nearby word and change one sign | New words sit one sign from an earlier word on the same page far more often than the table gives |
| A cipher that spells each letter as a short run of signs, with spaces that do not mark words | With the spaces taken out, what is left ripples one to three runs on, the same on odd and even pages, and across line ends |
| A language written with heavy shortening (the weakest fit) | What is left clumps by page in the middle of a word, not at its ends |

These four are written down before they are counted. Each will be counted once, on the second typed copy, under a published plan. A code with one word for each word, and a wheel, do not fit.

**Where a message could be.** Not in word order, in the choice among known words, in line ends or in the tie: together these hold under half a bit a word. Only in the 9 to 11 bits a word that the sign rule leaves, which is room for two or three letters a word at most. So the next search fits keys to runs of signs with the spaces ignored (Round 72), and searches that trust the spaces move down the list.

**What it cost.** Both halves of the first typed copy have now been looked at for these figures, so they cannot be tested there again.

## The second half of the peel: what is left (exploration)

About 700 figures were counted, so about 35 would look special by luck.

**In every readable book a list of words helps to foresee the text. In the manuscript it does not.**

| Figure | 46 readable books | The manuscript |
|---|---|---|
| Bits a word that a word list takes beyond the sign rule | 0.14 to 1.97 | 0.001 |
| Gain from looking a third sign back | 0.9 to 3.9 | -0.01 |

- **The ordinary-looking word counts are made by the sign rule alone.** Words drawn at random from the rule give 17.0 new words in 100 on unseen pages; the manuscript has 17.3. The share of words used once is 0.70 against 0.69. So these counts are no sign of a real stock of words.
- **What is left ripples one word far and no further,** mostly in the second writing style. It clumps by page and by line.
- **It sits evenly in the whole word:** first sign 2.8 bits, last sign 2.2, length 1.9, middle 2.0. A line of 8.4 words has about 93 bits left.
- **New words lean towards copying:** 76 in 100 are one sign away from a word on the other pages, against 67 for the rule alone.
- **The nearest readable books** on the word-list figure are two texts in shortened Latin, Hebrew and Syriac: writing that leaves letters out. Shortening was rated the weakest fit above. It is now open.

## A second model's view (Gemini 3.1 Pro, 31 December 2026)

A second AI model was given everything: the whole typed text, the number graph of the book, this map and all the figures above. It could not run programs, so its own numbers are estimates.

**Where the two models agree**

- The text was made sign by sign or run by run, not word by word. It has no stock of words.
- There is no wheel and no code with one word for each word.
- A message could only be inside the words, two or three letters a word at most.
- Three kinds of maker still fit: a walk through a small table of signs (no message), copying a nearby word and changing a sign (no message), and a cipher that writes each letter as a run of two to four signs with spaces that only dress the page (a message).

**What the second model added**

- A test for the cipher: with the spaces taken out, the step from the end of a line to the start of the next should look like a step inside a word.
- A test for copying: words two places apart should share a beginning more often than neighbours do.
- A criticism: the first count treated every one-sign change as equally likely, so it under-counts what copying explains. If a fair count of copying takes all that is left, that speaks for no message.
- A second criticism: spaces that the typists were unsure of were counted as sure, which may make the tie between words look stronger than it is.

**Three of its claims are guesses, with no count behind them:** that 15 to 20 in 100 words at line ends are padded or cut to fit, that the tall first letters of paragraphs are decoration, and that labels carry no meaning.

## What both models recommend, in order

1. **Stop trusting the spaces.** Treat the text as one stream of signs, find the runs that act as units, and search for a key on those (Round 72).
2. **Count copying fairly**, with likely changes weighted more than unlikely ones.
3. **Check on made-up books whether a cipher with dress-up spaces can give the "word list adds nothing" figure at all** (Round 81, running). If it cannot, that leans towards no message.
4. **Keep going round the loop**: take away a layer, look at what is left, choose the next layer from that, until what is left is noise or looks like a language (running).
5. **Drop**: tests of word order, joining look-alike words, and wheels.

## Going round the loop: 24 turns on the book (exploration)

About 1,770 figures were counted on the book in two loops, so about 90 would look special by luck. Each turn took its idea from what the turn before left over.

| Layer taken away | Bits of surprise left in a word |
|---|---|
| Each sign leans on the two before it | 11.5 |
| The space is a sign like any other | 11.2 |
| Habits of the style, the page so far and recent signs | 10.8 |
| Signs that act alike, so memory reaches further | 10.77 |
| Line starts, line ends and first lines of paragraphs | 10.65 |
| Copying a nearby word, every change weighted | 10.63 |
| All other turns together | about 10.6 |

What the loops found is listed at the top of [README.md](README.md). In short: the unit is the single sign; the spaces are real boundaries; no language is nearer than noise from the book's own sign table; and what is unexplained is word order inside a line, about a quarter of a bit a word. Whether that is meaning or a writer's habit is the open question.

![What we know, and what we try next](docs/what-we-know.png)

