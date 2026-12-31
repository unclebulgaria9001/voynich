# Rounds 68 to 76: made-up books first

*31 December 2026. AI did this work. No person has checked it. The results here come from books we made ourselves or can read. They say how good our tests are, not what the manuscript is. The one part that looks at the manuscript is marked.*

## Done

### Round 68: odds from look-alike words

The project owner's idea. Each word part is matched to look-alikes in made-up books where its job is known. That gives odds for each letter, and those odds change the odds of its neighbours, like ripples. To pass, it had to give a better first guess than ours in at least 9 of 12 books by each maker it had not learned from, with a quarter of the words carrying the message.

| Left-out maker | The part alone | With its neighbours | With ripples |
|---|---|---|---|
| Second maker | 0 of 12 | 0 of 12 | 10 of 12 |
| Old-style keys | 0 of 12 | 1 of 12 | 5 of 12 |
| Our scribe | 0 of 12 | 0 of 12 | 2 of 12 |

**It did not pass.** The ripples are the part that helped. But in books with no message they wrongly marked about 115 of 161 word parts as carrying letters, more than the part alone did (64). So ripples can help to find letters, but cannot say whether there is a message.

### Round 74: undo the layer first, then look for the ripple

Also the project owner's idea. If words are grouped or a wheel turns with each word, the ripple between letters is still there, but hidden. So we undo each of 97 possible layers, and see which gives the strongest ripple. It needs no language.

| How the message was hidden | Right layer named | Needed |
|---|---|---|
| One letter in each word | 12 of 12 | 9 |
| Every second or third word | 12 of 12 | 9 |
| In the change from word to word | 8 of 12 | 9 |
| A wheel that turns with each word | 5 of 12 | 9 |
| A random half of the words | 5 of 12 | 9 |
| False alarms, books with no message | 2 of 20 | at most 1 |

**It did not pass.** Still, 52 of 60 message books went over the mark once a layer was undone, against 15 on the words as they stand. All wheels of 2 to 6 places were named, and none of 8 to 24. In books with one letter in each word, nearly all the useful evidence is two words away. Places 4 to 6 add almost nothing.

A weak point: wheels and skipped words were tried only on the word cut that the maker used.

### Round 76: join look-alike words, then measure word order

If a word has several loose spellings, word order is hidden. We planted loose spelling in readable books, joined the look-alikes, and asked whether at least half of the lost order came back.

| Spellings of each word | Books passed | Needed |
|---|---|---|
| 2 | 10 of 12 | 9 |
| 4 | 11 of 12 | 9 |
| 8 | 7 of 12 | 9 |

**It did not pass,** and it is too easy to fool. It also flagged 10 of 12 ordinary books with no loose spelling, and 6 of 12 cipher books where each letter is a word. In a made-up script full of look-alikes only 3, 2 and 1 of 12 passed. There were no false alarms in 20 books with no message. It is not used on the manuscript.

### Round 73: a contest between programs

Two AI models each wrote one program that says how sure it is that a made-up book hides a message. Each was scored once on 60 hidden books, 24 of them by makers that were not in the practice set. The figure is how often a message book gets a higher number than a book without: 0.5 is luck.

| On the hidden books | Opus 5.5 | Fable 5.2 | Needed |
|---|---|---|---|
| Makers it had seen | 0.99 | 0.90 | 0.90 |
| Makers it had not seen | 0.86 | 0.38 | 0.80 |
| False alarms | 3 of 30 | 4 of 30 | at most 1 |
| Message books found | 26 of 30 | 5 of 30 | |

**Nobody won.** The better program fits letters to words so that pairs look like Latin, and Latin has to beat 14 made-up languages. All three of its false alarms came from one kind of no-message maker, the same kind that fooled the other program. The hidden set is now used up: a new entry needs new hidden books.

### A look at the manuscript beside 55 other books (exploration, no verdict)

We made the same kind of graph for the manuscript as for 55 books we can read, and an AI model (Fable 5.2) compared 242 figures. The manuscript was like none of them. Its word counts are ordinary. Its signs give away the next sign far more, the same word comes twice in a row more often (9.2 in 1,000 words; the other books reach 4.9), and word order matters less. No language stood out. Most of the other books are printed or edited texts, and none is a real old cipher, so this shows what is odd and not why.

## Running or next

| Round | What we ask | State |
|---|---|---|
| **65** | Is there a fixed table that turns word parts into Latin letters? | The run on the manuscript is going now: [ROUND65-PLAN.md](ROUND65-PLAN.md) |
| **69** | Is the message in the change from one word to the next? | Trial on made-up books, nearly done |
| **70** | The Round 65 search with Latin shortened as clerks wrote it | Built. Starts on made-up books when Round 65 ends |
| **71** | One word in each line, at a fixed place | Planned |
| **72** | Runs of signs, with the spaces ignored | Planned, and now first in line: see [OBJECTIVE.md](OBJECTIVE.md) |
| **73** | A contest: which program can tell a book with a message from one without, by makers it never saw? | Done: nobody won |
| **74, second version** | Undo the layer first, with short wheels, words compared only at the same step of the wheel, and a stricter mark | Planned, on fresh books |
| **75** | Does the ripple under the layer name a language, or lead to a key? "None" is an allowed answer. Keys worked out from odd and from even pages must agree | Designed |
| **76** | If look-alike words are loose spellings of one word, does joining them bring back word order? | Done: not passed |

Beside these, we are making a set of made-up books that borrow nothing from the manuscript, and a list of real old cipher texts to compare with.

None of these goes to the manuscript before it passes on made-up books and its marks are published.
