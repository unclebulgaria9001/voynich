# Round 36: a finder for hidden messages

*28 December 2026. AI wrote this, and no person has checked it. The finder was built and tested on made-up books and old printed books only. No page of the manuscript was read, and no word is given a meaning.*

## The grade on the sealed books

**The finder passed all three marks.** It was graded once, after its answers and the marks were public.

| Question | Mark | Result |
|---|---|---|
| Does it tell a message from no message, among books with the same kind of words? | 0.80 or more, low end above 0.70 | **0.95** (0.93 to 0.97). Simple counts: 0.70 |
| False alarms, 240 books with no message | at most 12 | **12, right at the limit** |
| Message books called "no message", of 240 | at most 12 | 8 |

It called 203 of the 240 message books "message".

| Kind of message | Sealed books | Found | Wrongly "no message" |
|---|---|---|---|
| List over lines | 20 | 20 | 0 |
| Message in filler, 100% | 20 | 20 | 0 |
| Odd order | 10 | 10 | 0 |
| Set places, a word for a word | 6 | 6 | 0 |
| Shortened | 10 | 10 | 0 |
| Sign groups, spaces ignored | 20 | 20 | 0 |
| Sign groups, spaces real | 20 | 20 | 0 |
| Spelling choice, every 1 | 5 | 5 | 0 |
| Spelling choice, every 2 | 5 | 5 | 0 |
| Syllables | 10 | 10 | 0 |
| Word code | 20 | 20 | 0 |
| Message in filler, 50% | 20 | 19 | 0 |
| Many signs, copying clerk | 20 | 18 | 0 |
| Set places, a word for a letter | 4 | 2 | 1 |
| Spelling choice, every 4 | 10 | 4 | 2 |
| Message in filler, 10% | 20 | 7 | 4 |
| Message in filler, 25% | 20 | 7 | 1 |

- **It is blind to thin messages.** When a quarter or less of the book is message, or only every fourth choice of spelling carries it, about 2 in 3 are missed.
- The false alarms come from writers who copy short runs from far back (5 of 30), writers who fit each word to the last (3), our line maker (2), and one each from the table and topic writers.
- So it may be run once on the manuscript (Round 38). "No message" there would only speak about the kinds found in 8 books of 10 or more. "Message" would be a lead, and not proof.

Figures: `results/round36_finder/grade.json`.

## The answer from the training books

The finder sees most hidden messages, and it does so far better than simple counts. On training books it had not learned from, it found 172 of 200 message books and raised 5 false alarms in 200 books with no message.

It has real blind spots. It misses many messages that are thin, such as one hidden in a book that is mostly filler. It is also fooled by one kind of writer with no message.

Outside our own workshop it is weaker. On open fake books made by other programs, and by our own line maker without the new dressing, it raised 5 false alarms in 20. It also missed all 5 books of one real cipher.

So its answer about the manuscript would be a lead to follow, **not proof**.

## What it does

The finder reads a book of made-up words and gives one of three answers: "message", "no message" or "cannot tell". It does not say how the book was made, and it does not read the message.

It looks in two ways. The stronger one counts.

1. Running text. In a text that says something, some words tend to come before others, even with other words in between. The finder learns this order on three quarters of the sheets. Then it checks whether the last quarter runs the same way.
2. Hidden channels. A channel is a place where a message could hide, such as the first sign of each line, or whether a word is long or short. The finder tries a fixed list of 66 channels and keeps the best one.

Next-door words are left out of the first way. A writer with no message may fit each word to the last one, and that would look like order.

### What was taken out first

Page spelling, line starts and line ends are taken out by comparing each word with words from the same page and the same place in the line. The link between next-door words is taken out as well.

### Paying for many tries

If you look in 66 places, one will look odd by luck. So the best channel of a book is compared with the best channel of books with no message. It is also compared with the best channel of 100 shuffled books, searched in the same way. The stricter limit counts.

## How well it works on training books

Each book was scored by a finder that had learned without its group. We did this twice: once leaving out whole old texts, and once leaving out whole kinds of word.

The last two columns give the chance that a message book scores above a book with no message made of the same kind of words. 0.5 is a coin toss and 1 is perfect. The finder is first, simple counts second.

| Kind of message | Books | Found, new text | Found, new words | Wrongly "no message", new words | Finder / counts, new text | Finder / counts, new words |
|---|---|---|---|---|---|---|
| Word code | 20 | 20 | 20 | 0 | 1.00 / 0.67 | 1.00 / 0.75 |
| Sign groups, spaces real | 20 | 20 | 20 | 0 | 1.00 / 0.35 | 1.00 / 0.29 |
| Sign groups, spaces ignored | 20 | 20 | 20 | 0 | 1.00 / 0.65 | 1.00 / 0.53 |
| Syllables | 10 | 10 | 10 | 0 | 1.00 / 0.71 | 1.00 / 0.76 |
| List over lines | 20 | 20 | 20 | 0 | 1.00 / 0.72 | 1.00 / 0.62 |
| Odd order | 10 | 10 | 10 | 0 | 1.00 / 0.51 | 1.00 / 0.45 |
| Set places, a word for a word | 5 | 5 | 5 | 0 | 1.00 / 0.89 | 1.00 / 0.51 |
| Set places, a word for a letter | 5 | 4 | 5 | 0 | 0.99 / 0.64 | 1.00 / 0.59 |
| Many signs, copying clerk | 20 | 16 | 16 | 0 | 0.99 / 0.54 | 0.99 / 0.46 |
| Shortened | 10 | 5 | 6 | 1 | 0.95 / 0.27 | 0.95 / 0.40 |
| Message in filler, 100% | 10 | 10 | 10 | 0 | 1.00 / 0.80 | 1.00 / 0.89 |
| Message in filler, 50% | 10 | 9 | 9 | 0 | 0.97 / 0.72 | 0.97 / 0.53 |
| Message in filler, 25% | 10 | 4 | 3 | 1 | 0.82 / 0.89 | 0.83 / 0.37 |
| Message in filler, 10% | 10 | 4 | 4 | 4 | 0.74 / 0.85 | 0.74 / 0.46 |
| Spelling choice, every 1 | 6 | 6 | 6 | 0 | 1.00 / 0.50 | 1.00 / 0.47 |
| Spelling choice, every 2 | 8 | 7 | 7 | 0 | 0.92 / 0.49 | 0.98 / 0.39 |
| Spelling choice, every 3 | 6 | 2 | 2 | 3 | 0.67 / 0.49 | 0.57 / 0.53 |
| All | 200 | 172 | 173 | 9 | 0.95 / 0.63 | 0.95 / 0.50 |

The last row compares with all 200 books with no message, not only those with the same words.

Three kinds do not clearly beat simple counts: filler with a 25% message, filler with a 10% message, and a spelling choice used only every third time. Many of these groups have only 5 to 10 books, so the figures are rough.

### Less message, less seen

| Share of the book that is message | Found, new text | Found, new words |
|---|---|---|
| 100% | 10 of 10 | 10 of 10 |
| 50% | 9 of 10 | 9 of 10 |
| 25% | 4 of 10 | 3 of 10 |
| 10% | 4 of 10 | 4 of 10 |

### Books with no message

| Kind of writer | Books | False alarms, new text | False alarms, new words | Rightly "no message", new words |
|---|---|---|---|---|
| Copy and change | 25 | 1 | 1 | 16 |
| Far-run copier | 25 | 0 | 0 | 10 |
| Fitting writer | 25 | 0 | 0 | 20 |
| Line maker | 25 | 0 | 1 | 14 |
| Shuffled real book | 25 | 1 | 0 | 15 |
| Skribe | 25 | 2 | 2 | 16 |
| Table writer | 25 | 0 | 0 | 12 |
| Topic writer | 25 | 1 | 0 | 14 |
| All | 200 | 5 | 4 | 117 |

The aim was at most 1 false alarm in 20, and at most 1 message book in 20 called "no message". Over all books both held. They do not hold for each kind: 4 of the 10 books with 10% message were called "no message" in the new-words test.

## Which ideas worked

| Idea | Result |
|---|---|
| Order of words with a gap | Works. The running-text score is built on it |
| Classes of words | The best single score, at a gap of two words. Used |
| Hidden channels | Needed for spelling choices and set places, which running text cannot see. Used |
| Topics that change through the book | No use alone. Writers with no message can have topics too. Not used |
| Order that a next-word writer lacks | Works, and it is why next-door words are left out. Used |

## How short a message each channel can show

We planted messages of growing length in 6 books with no message. The table gives the shortest length that was seen in at least 5 of the 6, and in every longer test. The step from one length to the next was a doubling, so these are rough.

"Letters" means letters of the plain text. For channels made of whole words, each word usually stands for a word, so the counts are large.

| Channel | Shortest seen, letters | Most that fits, letters | Seen at the fullest |
|---|---|---|---|
| First word of each line | 12,570 | 12,570 | 6 of 6 |
| Second word of each line | 12,006 | 12,006 | 6 of 6 |
| Third word of each line | 11,118 | 11,118 | 6 of 6 |
| Last word of each line | 12,198 | 12,198 | 6 of 6 |
| Last word but one of each line | 12,070 | 12,070 | 6 of 6 |
| Every 2 words, from word 1 | 32,933 | 32,933 | 6 of 6 |
| Every 5 words, from word 1 | 15,635 | 15,635 | 6 of 6 |
| Every 10 words, from word 1 | 10,828 | 10,828 | 6 of 6 |
| Words of 2 signs | 1,602 | 3,239 | 6 of 6 |
| Words of 3 signs | 1,602 | 6,645 | 6 of 6 |
| Words of 4 signs | 6,404 | 11,806 | 6 of 6 |
| Words of 5 signs | 14,744 | 14,744 | 6 of 6 |
| Words of 6 signs | 11,260 | 11,260 | 6 of 6 |
| Words of 7 signs | 6,404 | 8,132 | 6 of 6 |
| Words that start with a tall sign | 6,740 | 6,740 | 6 of 6 |
| Words that start with ch or sh | 9,687 | 9,687 | 6 of 6 |
| Words that start with o or q | 22,432 | 22,432 | 6 of 6 |
| Words with no tall or bench sign | 1,602 | 12,670 | 6 of 6 |
| Lines read there and back | 55,470 | 55,470 | 6 of 6 |
| Down the columns | 6,404 | 79,503 | 6 of 6 |
| Bottom up, over the line ends | 64,150 | 64,150 | 6 of 6 |
| First sign of each line | 1,600 | 3,997 | 6 of 6 |
| Second sign of each line | 1,600 | 3,925 | 6 of 6 |
| Last sign of each line | 1,600 | 3,997 | 6 of 6 |
| First sign of each word | 6,400 | 26,191 | 6 of 6 |
| Last sign of each word | 26,191 | 26,191 | 6 of 6 |
| First sign of each paragraph | 724 | 724 | 5 of 6 |
| First sign of the second word of each line | 1,600 | 3,973 | 6 of 6 |
| K or t, every 1 | 1,600 | 3,341 | 6 of 6 |
| K or t, every 2 | 800 | 1,727 | 6 of 6 |
| K or t, every 3 | 800 | 1,182 | 6 of 6 |
| K or t, every 4 | 400 | 889 | 6 of 6 |
| Ch or sh, every 1 | 1,600 | 3,138 | 6 of 6 |
| Ch or sh, every 2 | 800 | 1,510 | 6 of 6 |
| Ch or sh, every 3 | 400 | 1,050 | 6 of 6 |
| Ch or sh, every 4 | 400 | 815 | 6 of 6 |
| E or ee, every 1 | 779 | 789 | 5 of 6 |
| E or ee, every 2 | not reliably seen | 369 | 4 of 6 |
| E or ee, every 3 | not reliably seen | 302 | 3 of 6 |
| E or ee, every 4 | not reliably seen | 110 | 0 of 6 |
| Ain or aiin, every 1 | not reliably seen | 906 | 4 of 6 |
| Ain or aiin, every 2 | 400 | 458 | 5 of 6 |
| Ain or aiin, every 3 | not reliably seen | 304 | 3 of 6 |
| Ain or aiin, every 4 | not reliably seen | 226 | 0 of 6 |
| Y or dy, every 1 | 800 | 1,116 | 5 of 6 |
| Y or dy, every 2 | 552 | 552 | 6 of 6 |
| Y or dy, every 3 | not reliably seen | 300 | 3 of 6 |
| Y or dy, every 4 | not reliably seen | 303 | 3 of 6 |
| Word length odd or even, every 1 | 1,600 | 6,832 | 6 of 6 |
| Word length odd or even, every 2 | 800 | 3,416 | 6 of 6 |
| Word long or short (5 signs or more), every 1 | 1,600 | 6,832 | 6 of 6 |
| Word long or short (5 signs or more), every 2 | 800 | 3,416 | 6 of 6 |
| Word with or without a tall sign, every 1 | 1,600 | 6,832 | 6 of 6 |
| Word with or without a tall sign, every 2 | 800 | 3,416 | 6 of 6 |
| Word starts with o or q, or not, every 1 | 1,600 | 6,832 | 6 of 6 |
| Word starts with o or q, or not, every 2 | 800 | 3,416 | 6 of 6 |
| Word ends in y or not, every 1 | 1,600 | 6,832 | 6 of 6 |
| Word ends in y or not, every 2 | 800 | 3,416 | 6 of 6 |
| First word of each line odd or even | 400 | 799 | 5 of 6 |
| Number of words in the line odd or even | not reliably seen | not tested | not planted |

Channels that take every third, fourth, sixth, seventh, eighth or ninth word were also tested. They were seen only when full. All 66 are in `results/round36_finder/channel_reach.json`.

We also made 48 whole books with a message in one of 12 channels. The finder said "message" for 47 and named the right channel for 46.

## What it cannot see

- A message in these channels is not reliably seen even when the channel is full: e or ee, every 2; e or ee, every 3; e or ee, every 4; ain or aiin, every 1; ain or aiin, every 3; ain or aiin, every 4; y or dy, every 3; y or dy, every 4.
- Whether a line has an odd or even number of words is on the list, but we did not test it.
- A message in a place that is not on the list, and that does not show in the running text.
- A thin message. At 25% or less of the book, most are missed.
- A cipher that hides order well. The Naibbe cipher turns real text into words with many choices for each letter. None of its 5 books was called "message", and one was called "no message".

So "no message" may only be read as: no message of the kinds this finder sees well, at a good length. It never means the book is empty.

## What can fool it

A writer who looks two words back. The finder takes order beyond the next word as a sign of a message. A writer who fits each word to the last two, with no message at all, also makes such order.

| New writer with no message | False alarms |
|---|---|
| Two words back | 10 of 12 |
| Place in line | 2 of 12 |
| Fitter with topics | 0 of 12 |

Books from outside our workshop. These checks were made after the limits were set.

| Books | Is there a message? | Said "message" |
|---|---|---|
| The skribe program, whole books | no | 3 of 5 |
| The skribe program, half books | no | 0 of 5 |
| Our line maker, without the new dressing | no | 2 of 5 |
| The markelov copying program | no | 0 of 5 |
| Naibbe cipher | yes | 0 of 5 |
| Plain old books in several languages | yes | 15 of 15 |

All five false alarms came from the hidden channels, not from the running text. If a book is flagged as outside the training books, a "message" that rests only on a hidden channel should be treated as "cannot tell" until someone has looked into that channel.

## The flag "outside what I was trained on"

The finder measures fourteen habits of a book, such as word length and how often words come back. If any one lies clearly outside the range of the training books, the flag goes up. The flag does not change the answer.

The manuscript is known to differ from our books in five habits, so we expect its flag to be up. All 40 outside books were flagged too, and that is where the finder did worst.

## Limits of this test

- The finder and the books come from one workshop. It uses the book maker's own rule for which spellings count as the same word. That helps it here, and may not help on the manuscript.
- The training figures are a little kind. We looked at the training results several times while building, and changed the scoring when it gave false alarms. The leave-out tests do not undo that.
- The 266 extra books are not a fresh test. We looked at them once, then corrected a fault in one new writer and changed two scoring details. After that the finder found 116 of 134 message books, with 4 false alarms in 96 books of the known kinds. With the three new writers added it was 16 in 132.
- The list of channels was fixed before any was scored. How they are scored was changed afterwards: some now leave out next-door words, and the yes-or-no channels take out a longer link.
- The ranges of the sealed books' settings can be read in the maker's program, and we saw them. We did not see any sealed answer.

## The sealed books

**Status: graded.** This page, the finder's answers and the marks below were published first, in commit 89fcfd8.

### The marks, fixed now

| Question | Mark |
|---|---|
| Does it tell a message from no message, among books with the same kind of words? | 0.80 or more (0.5 is a coin toss), and the low end of the range (95 in 100) above both 0.70 and what simple counts get |
| False alarms | at most 12 of the 240 books with no message |
| Message books called "no message" | at most 12 of 240 |

The finder passes if all three are met. If it passes, it may be run once on the manuscript, on both typed copies, after a plan of its own (Round 38). A "no message" there would only speak about the kinds of message found in 8 sealed books of 10 or more.

The grading program is `src/round36_grade.py`. It runs once.

The fingerprint of the finder's 480 answers is `6d6d56ea6cf26abdeb29a40f1baa6c30c3b258b57bcc11f27bca9df0ddb1253b`.

The finder was frozen first. Then it scored the 480 sealed books once. Its answers are in `results/round36_finder/sealed_answers.json`, with the score, the flag and the best channel for each book. The helper that built the finder never opened the true answers.

Fingerprints (SHA-256, a code that changes if a file changes) of the frozen files:

| File | Fingerprint |
|---|---|
| `src/round36_finder.py` | `7b4a6e057e97c460fdc2adc67bb29ff378e88a0c119d0bd9d45d292dfa650731` |
| `src/round36_finder_text.py` | `124481622222f3d0605add0dbcbca742109f65d31be8961683e7833a214b5044` |
| `src/round36_finder_order.py` | `4816d44c6c7137a3cc4e50abba7f8607e61814fdd2d220e0a04107374b72e63a` |
| `src/round36_finder_channels.py` | `8a08b8343b43cf2d0e7658195a88a614e88e3c98017009fd296330153f43be1d` |
| `src/round36_finder_habits.py` | `830678aa1628d40ab6ef013485f87452d35b165907eedaeb7058055927bff773` |
| `src/round36_dress.py` | `e95962f2d25bcd9ee51e8b45b7dfb7804ed62c3126f7185af9e06a731fa92568` |
| `results/round36_finder/limits.json` | `dcc062c7b2aa167f96ef4f7dc7a4a041639d23fe867ace79f335c227a6bbca05` |

They were written at 2026-12-28 20:54:58 UTC, before any sealed book was opened.

## Room for the key search

A separate program that searches for keys is being built. Its score can be added as a third way of looking. The place for it is described at the top of `src/round36_finder.py`. It is empty now. Adding it would make a new finder, which would need a new test.

## Credit

| What we used | Source |
|---|---|
| Finding the strongest patterns in a big table quickly | [Halko, Martinsson and Tropp](https://arxiv.org/abs/0909.4061) |
| Grouping words by the company they keep | [Brown and others, 1992](https://aclanthology.org/J92-4003/) |
| Finding the best path through a run of choices, used when a letter's start may slip | [Viterbi, 1967](https://doi.org/10.1109/TIT.1967.1054010). We know the method from general knowledge and did not open the paper |
| Looking at word order in the manuscript | [Reddy and Knight, 2011](https://aclanthology.org/W11-1511/). We checked the title and authors only |
| Words that gather by topic in the manuscript | [Montemurro and Zanette, 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0066344) |
| The skribe program | [Quim Quadrada](https://github.com/quimqu/voynich-scribe) |
| The Naibbe cipher | [Michael A. Greshko](https://github.com/greshko/naibbe-cipher) |
| Writing words from a table | [Rugg, 2004](https://doi.org/10.1080/0161-110491892755) |
| Copying and changing earlier words | [Timm and Schinner, 2020](https://doi.org/10.1080/01611194.2019.1596999) |
| The markelov copying program | [Zenodo record 25258611](https://doi.org/10.5281/zenodo.25258611) |
| Page shape of the made-up books | [The Zandbergen and Landini copy](https://www.voynich.nu/) |
| Old books | Listed in `SOURCES.md` of this project |
