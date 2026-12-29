# The key-search engine

This program looks at a book written in unknown signs and asks one question: is there a readable message in it? It is
built to say "no reading" when there is none.

**It has not been run on the manuscript.** Everything below comes from made-up books and from one old cipher that was
solved long ago.

## How it works

```
 book ──► half the lines ──► try many keys, keep the best ──► lock the key
      └─► the other half ─────────────────────────────────► how well does it read?
                                                                  │
 the same book, scrambled ──► exactly the same work ──────────────┤ compare
                                                                  ▼
                                             better by the pass mark: "reading"
                                             if not:                  "no reading"
```

1. **Learn the language.** The program reads old books and notes which letter tends to follow which. The table covers
   runs of 3 to 5 letters. A run it never saw always costs points, so rare junk is never rewarded.
2. **Find a key on half the lines.** It starts from many random keys, makes small changes, keeps the good ones, and
   gets stricter as it goes ("slow cooling").
3. **Lock the key and read the other half.** The key cannot be changed any more.
4. **Do the same to scrambled copies.** Each copy gets exactly the same number of tries. A reading counts only if the
   real book beats every copy by a fixed pass mark.

### The two scrambles

| Scramble | What it keeps | What it breaks |
|---|---|---|
| Pairs | word lengths, line shapes, how often and where each word comes back, copied runs, first and last signs of words, which sign follows which | any order that needs three signs or more |
| Backward | everything about the order of signs, except its direction | the direction |

### The score

The score is "gain over habit". For each word (or line, when spaces mean nothing) the program asks whether the key
explains it better than the book's own habit of putting one sign after another. A word the key cannot explain is put
down to habit and does no harm. That is why filler words do not hide a message.

The pass marks are in `src/margins.rs`. They were set on made-up books only: about twice the largest lead of any book with
no message, or of any wrong reading. Short texts need higher marks.

## What it searches for

| Name | The kind of code |
|---|---|
| `one`, `one-run` | one sign for each letter; spaces real, or ignored |
| `several`, `several-run` | several signs for each letter; spaces real, or ignored |
| `groups`, `groups-run` | a group of 1 to 3 signs for each letter; the groups are learned along with the key |
| `parts` | each written word is one letter, or a front and a back for two letters, as in the Naibbe cipher |
| `no-vowels`, `no-endings` | shortened words, then signs for letters |
| `syllables`, `pairs` | a sign for a consonant with its vowel, or for each two letters |
| `designs/*.txt` | keys built as key makers of the 1400s built them: extra signs for vowels, empty signs, signs for doubled letters and letter pairs, code words |

A design is a small table you can edit. Mixed languages are written `langs=latin+italian`.

It does **not** search for word codes, for a message in the choice of spelling, or for a message in set places.

## How to use it

Build it (Rust, nothing to download):

```
cargo build --release --offline
cargo test --offline
```

The book is a plain text file: one line of the book on each line, with spaces between words.

```
finder search book.txt langs=latin,italian,german designs=designs out=answer.json
```

The answer holds numbers only. **Decoded text is never written** unless you add `show-text=yes`, which is for made-up
books. Every search is also added to a list (`log=`) with the number of keys it tried. More keys mean more lucky hits,
so nothing may be left out.

Run `finder` with no words after it to see every setting. Some useful ones:

- `habits=habits/look-alike.txt` undoes known writing habits first, the same way for the book and its scrambles.
- `pins=file` takes some word meanings as given.
- `stream=yes` reads a plain run of signs with spaces between them; `cut=5` reads one run of characters, five to a sign.
- `gpu=yes` uses an NVIDIA graphics card. Without one the program carries on with the processor.
- `change=0,0.35` (with the `proof` command) dresses a share of the message words with scribe's habits before the
  search, to test how much word-change a code survives. The share applies to the message words only; the scrambles
  get the same freedom.

### Names of drawn things as hints

```
finder names book.tsv bank=names.tsv things=pages.tsv
```

Here the program looks for a key under which many pages hold a name of their own drawing. Names are hints: a good match
adds points, and a page with no match loses nothing. Names from memory, and guesses made by only one person, count for
less. Names under five letters are not used, because they would match by luck everywhere.

The check is the same search with the same names dealt to the **wrong** pages, inside the same part of the book. The key
is found on half the pages. It must do better than every wrong dealing on the other half, and those pages must also read
as language.

## The graphics card

The card runs thousands of searches at once. It uses whole numbers only and takes the same steps as the processor, so
the two must agree exactly; `finder gpu-check` tests that. Each run on the card lasts about 0.15 seconds, so the screen
does not freeze. At 82 C the program waits until the card is back to 76 C.

## What it can and cannot find

All of this is on made-up books: old Latin, Italian and German texts hidden in codes by this same program. That makes
it an easy test. A real writer would make mistakes and choices the program does not know about.

"Read" means the kept-back half was read right. Filler means words that carry no message.

Each line below covers 32 tests: Latin and German, 2,000 to 100,000 signs, 0 to 50% filler (the 1400s designs marked
"Latin" had 9 tests each, up to 20,000 signs). Each search was run
on its own kind of book only; a real search has to try them all.

| Search | Read right | Where it stops |
|---|---|---|
| `one`, `one-run` | 99.9 to 100% | not reached |
| `several`, `several-run` | 95 to 100% | not reached |
| `no-vowels`, `no-endings` | 94 to 100% | not reached |
| `syllables` | Latin 92 to 100%; German 81 to 91% up to 5,000 signs, 96 to 98% from 20,000 | short German books are read in part |
| `groups` | Latin 92 to 99%; German 65 to 95% up to 5,000 signs, 98 to 99% from 20,000 | the same |
| `groups-run` | 95 to 99% from 20,000 signs, except German with 50% filler: 86% | at 2,000 and 5,000 signs most tests fail |
| `pairs` | Latin 97 to 99% from 20,000 signs; German 32 to 82% | fails at 2,000 signs, and in some Latin tests at 5,000. German is never read well |
| design: several signs a letter | 98 to 100%, once 89% | not reached |
| designs: usual 1400s and Simonetta (Latin) | 98 to 100% | not reached |
| design: full 1400s | 97 to 100% from 20,000 signs | short books with 50% filler: 18 to 63% in the worst tests |
| `parts`, processor | fails in 31 of 32 tests | |
| `parts`, graphics card | 93 to 96% with no filler, from 20,000 signs (Latin) | **fails with only 10% filler** |

### Front-and-back words with filler

The `parts` search reads front-and-back words well with no filler (93 to 96% from 20,000 signs, graphics card), but
breaks as soon as filler is added, even 10%. This was looked into properly this round, and it still cannot be done:

- The filler words here are a clerk's copies of words written a little earlier. The search finds a key that fits the
  many copied words and scores better on the language test than the true key, yet reads nothing. The copies make a
  trap.
- The cut of the words into fronts and backs survives the filler (two thirds of the words were still cut in two at
  50% filler), so the fault is in the key search, not the cut.
- Three fixes were tried: leaving out words that copy a recent word, breaking the running text at them, and scoring
  each different word once instead of every time it appears. Each either made no difference or broke the no-filler
  case as well, because a clerk's copy cannot be told from an honest repeat of a common word without the key, and the
  search needs the unbroken run of words for its letter-run score.

So `parts` with filler is left unsolved.

### How much word-change a code survives

Real writing changes the coded words. To test this, a share of the message words were given one or two scribe's
habits with the `change=` setting: a repeated stroke added at the start, inside or end of a word, or one sign written
as a fixed look-alike. The share was raised from none to 65%. On Latin books of 20,000 signs, with five scrambles and
no filler, every code kind tested was still read at every share up to 65%, the kept-back reading only a little less
right (share of pieces read right):

| Code kind | none changed | 35% changed | 65% changed |
|---|---|---|---|
| one sign a letter | 1.00 | 0.98 | 0.97 |
| several signs a letter | 1.00 | 0.98 | 0.97 |
| groups of signs | 0.99 | 0.95 | 0.93 |
| no vowels written | 1.00 | 0.96 | 0.91 |
| syllables | 1.00 | 0.97 | 0.95 |

So no breaking share was reached between none and 65% for these kinds; the pass mark was always cleared. One caution:
these are mild changes (added strokes and one fixed swap). The training books are dressed far harder, with the shapes
of whole words changed, so this curve is not a promise about them.

### A plain stream of signs

With `stream=yes` or `cut=5` the input can be a run of signs, such as the first sign of every line.

| Search | Shortest stream where a planted key is still found |
|---|---|
| one sign for each letter | 200 signs: 17 of 18 found. 100 signs: 5 of 18 |
| several signs for each letter | 1,000 signs: 17 of 18 found. 500 signs: 11 of 18. 300 signs: 1 of 18 |
| groups of signs for each letter | not found at 1,000 signs or less |

There was no clear difference between Latin, Italian and German; six streams for each is too few to tell.

### False readings

| Books with no message | Runs | Called a reading |
|---|---|---|
| used to set the pass marks (so this proves little) | 412 | 0 |
| new books, other kinds of maker | 256 | 1 |
| 16 more new books, after the mark that failed was raised | 64 | 0 |
| with the graphics card, about 64 times more keys | 14 | 0 |
| streams that hide a message, new ones, read wrongly but called a reading | 135 | 0 |

The one false reading was `parts` on a 20,000-sign book. Its mark was 0.07 and is now 0.15.

Two weak points stay:

- A reading can be only partly right. Look at the size of the lead, not only at "reading".
- With the graphics card far more keys are tried. Only 14 empty books were checked that way, so the marks are less
  certain there.

### The harder training books

The training set of Round 36 holds books made by another program, dressed up with the manuscript's own habits. Fourteen
books that hide a message were searched, one for most kinds and levels of code, with 7 searches each on the first 20,000
signs. **None was read.** Word codes, spelling choices and set places are not searched for at all, so those were bound to
fail. The message in filler, the sign groups and the shortened text should be within reach one day, and were missed.

The likely reason is the dressing: about two thirds of the words are changed after the code is made. In one book the
changes were undone with the help of the answer, so that 95% of the words were right, and `parts` still did not read it.
So undoing the habits better is not enough alone. **A "no reading" from this program does not show that a book is empty.**

The marks were then frozen and run once on the held-back even-numbered training books: fourteen that hide a message
(one for most kinds and levels) and eight with none. Two of the fourteen crossed the reading line, a set-places book
and a shortened book, both by a small lead (0.07 to 0.11) and with a search that does not match the book's real code,
so neither is a true reading. One of the eight empty books, a table-writer, was wrongly called a reading, by `groups`
at a lead of 0.085. That is above the long-book `groups` mark of 0.03, so this mark is a little too low for long books
and should be raised using more planted empty books, not these held-back ones. Honesty note: a few even-numbered books
were already used when the marks were first set, so the even set is not perfectly clean.

### Names of drawn things

In Latin herbals of 20,000 signs, right names stood out from wrongly dealt ones when 25% of the pages had a right name,
for `several` and `groups` (two tests each). With 10% it worked in both tests for `several` and in one of two for
`groups`. `no-vowels` worked at 50%; less was not tried. `parts` found no key, so it found no names. With no right names
there was never a false alarm. In herbals of 2,000 to 4,000 signs, 25% was not enough.

In all these tests the key could be found **without** the names. So this shows that a true link is noticed. It does not
show that names help to find a key that could not be found otherwise.

### Key beside the text

`finder beside text.tsv` takes passages with a word written beside each (`text <tab> side word`). It asks whether a passage
reads better with its own side word as the key than with the side word of another passage. The word can be used in three
ways. The tests used Latin passages of 30 to 80 words with 25% filler, two to six books for each size.

| How the word is used | Passages needed |
|---|---|
| repeated under the text | 6 were enough (about 300 words), all letters right |
| as the start of the alphabet | 10 for all letters right; with 6 the link was seen and about two thirds of the letters were right |
| to pick one of three tables | 20 to see the link, with 61 to 100% of the letters right. With 6, there was a **false link**, so a much higher mark is used below 20 |

So 20 to 45 passages are enough for a plain code of this kind. If the text were also changed by habits, it would need
more, and that was not tried.

The marks were then checked on fresh books (new seeds, passages of 6, 10, 20 and 45, 25% filler). No empty book was
ever given a link: zero false links in 32 trials. Real links came back as expected: the repeated word at 6 passages
and up, the alphabet start from 10, and the table pick, the hardest way, only at 45. So the marks hold on new books.

### Speed

Other work was running on the machine, so these are rough. The text has about 4,000 signs.

| Solver | Keys tried each second |
|---|---|
| the project's Python solver, one process | 10,000 to 28,000 |
| this program, 10 threads | 1.4 to 3.7 million |
| this program, graphics card (RTX 5060) | 10 to 17 million |

A text of 20,000 signs is about 3 times slower. The group searches work in another way and do not use the card.

### The Zodiac 408

The search read 402 of its 408 signs right in 2.7 seconds on the processor.

## Where the ideas come from

- Finding a key by small changes and slow cooling, scored by letter runs: this project's own solver for the Zodiac 408
  (`src/attacks/native-breaker.md`).
- Smoothing of the letter tables: I. H. Witten and T. C. Bell, 1991, https://doi.org/10.1109/18.87000
- Learning groups and key together: K. Knight, A. Nair, N. Rathod and K. Yamada, "Unsupervised Analysis for Decipherment
  Problems", 2006, https://aclanthology.org/P06-2065/
- Words made of a front and a back: M. A. Greshko, "The Naibbe cipher", 2025,
  https://doi.org/10.1080/01611194.2025.2566408
- The key design `simonetta-1474`: Cicco Simonetta's rules, https://www.gutenberg.org/ebooks/28227
- The Zodiac 408: https://www.history.com/articles/the-zodiac-ciphers-what-we-know

All five links were checked on 28 December 2026. The Naibbe cipher page refuses automatic checks, but it is the address this
project already uses.

AI wrote and ran this, and no person has checked it.
