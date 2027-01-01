# What our code does: cut, peel, try keys, compare

*AI wrote this page and the code. No person has checked it.*

**Our search engine looks for hidden structure in the Voynich manuscript's signs, and checks whether what it finds is more than luck.** It cuts the text into pieces in every way we could think of, takes away one layer of pattern at a time, tries keys, and then compares the book with 20 copies that have no message.

It has **not** read the book. It gives no word a meaning. It prints figures only, never text. Nothing here is solved.

## A few words first

- **Sign:** one written character of the manuscript. Inside the code each sign is only a plain number (0, 1, 2 and so on).
- **Bits of surprise:** how hard the next piece is to guess. Fewer bits left means more of the text is explained.
- **Layer:** one kind of pattern, such as "which signs are common" or "each piece leans on the one before". Peeling a layer means taking that pattern away and seeing what is left.
- **Key:** a table that turns signs into letters.
- **Twin:** a copy of the book with no message, made from the book's own sign habits. It has the same pages, lines and words per line, but its signs are drawn by chance from the book's own table of which sign follows which.
- **Odd and even pages:** every pattern is learned on one half of the pages (the odd ones) and checked on the other half (the even ones). So the code cannot score well by memorising the pages it is checked on.

## What it is for

Earlier work found that a message, if there is one, could only sit inside the words: at most two or three letters a word (see [OBJECTIVE.md](OBJECTIVE.md)). We also stopped trusting the spaces. So the engine treats the text as one long stream of signs and asks: is there a way of cutting this stream into pieces, and a key for those pieces, that explains the book better than chance?

The engine is built so that the same search runs on known answers, on the book, and on twins, with the same settings every time.

## The steps

![What our code does, in six steps: the book's signs come in, held in memory only; cut the text every way; peel layers and re-pick the best cuts after each layer; try keys on the best cuts; compare with 20 twins; anything that stands out goes to a published plan and one run on the second typed copy](docs/engine-1-overview.png)

1. **The book's signs come in.** Each sign becomes a plain number. The text goes straight from the reader into the engine through a pipe. It is held in memory only and never written to disk.
2. **Cut the text every way.** The engine cuts the stream of signs into pieces in about 136,000 different ways (see the next picture).
3. **Peel layers, and re-pick the best cuts after each layer.** It takes away one layer of pattern at a time. After each layer it ranks the cuts again and keeps the best 48.
4. **Try keys on the best cuts.** It tries to fit a key for Latin, shortened Latin, Italian and German.
5. **Compare with 20 twins.** Every twin goes through the very same steps.
6. **Anything that stands out** gets a short plan with pass marks, published first. Then it gets one run on the second typed copy of the book, which has not been explored.

### Step 2: the ways of cutting

![The same strip of signs cut six ways: at the spaces as written; with no spaces in pieces of two; after a marker sign; at the tall signs; at only the wide gaps; and where the next sign is hardest to guess. Below, the other choices combined with these, about 136,000 combinations for each book](docs/engine-2-cuts.png)

A cut is where one piece ends and the next begins. The main ways of cutting are:

- at the spaces as the scribe wrote them;
- with no spaces at all, in pieces of one, two or three signs;
- after a marker sign (one of the 8 commonest signs), or before it;
- at the tall signs;
- only at the widest gaps, or only at the spaces the typists were sure of;
- where the next sign is hardest to guess;
- a cut the engine learns for itself.

Each way of cutting is combined with other choices: whether a line end breaks a piece or lines run on; whether the first sign of each line, or the first line of each page, is kept or dropped; all words, or only the hard or easy ones; the word order as written, reversed, with neighbours swapped, or in a repeating pattern; and both writing styles together or each alone.

That gives about 136,000 combinations for each book. Two choices that give exactly the same pieces are counted once.

A cut cannot win just by making big pieces. Every piece is paid for sign by sign, and a dropped sign is paid for too.

### Step 3: peel and re-pick

![Three rounds side by side. In each, six cuts are ranked by bits of surprise left. After a layer is peeled, one cut moves up (solid arrow) and one moves down (dashed arrow). The best 48 are kept. It stops when peeling stops helping, then keys are tried on the final top 10 and the top 3 of each round](docs/engine-3-peel.png)

1. Each cut starts with one layer taken away: how common each piece is.
2. Each round, every cut in the best 48 tries two moves: peel one more layer, or switch to a nearby way of cutting while keeping its layers. A few cuts picked at random are also kept, so the search does not get stuck.
3. Everything is ranked again. A cut can move up or down, because the best way to cut what is left can differ from the best way to cut the raw text.
4. It stops when peeling stops helping (the saving is very small twice running), or after 12 rounds.

The layers it can peel are: how common each piece is; the piece before; the two pieces before; groups of pieces that act alike; drift by page and writing style; drift by sheet of parchment; place in the line; and copying a nearby piece.

### Step 4: keys

Keys are tried on the final top 10 cuts, and on the top 3 of every round, so a key that only shows at an early round is not missed. Two kinds of key are fitted: one piece for each letter, and each letter as a run of one to three pieces.

Each key is also tried against a scrambled copy of the same language, to see if the real language does any better. And a second key is fitted on the even pages alone: if the two keys do not agree, the first one means little.

## What it can and cannot find

We first ran it on made-up books where we know the answer.

It found:

- the Borg cipher, a real cipher book from the 1600s;
- a made-up cipher that writes each letter as a run of signs;
- words re-ordered by a fixed rule.

It did not yet find:

- content hidden in half the words, with filler in between;
- a template (a card with holes that picks out some words on the page).

So those two parts are being reworked. Until they find their made-up answers, a blank result on the book says nothing about those two hiding places.

## How luck is paid for

![The book's best score as one tall marker beside 20 twin markers. Left: the book stands clear of every twin, worth a planned run. Right: the book sits among the twins, nothing there](docs/engine-4-twins.png)

A search this big always finds something that looks special. So the book and 20 twins go through exactly the same search, with the same settings and the same stopping rule. Each of the 21 gets one best score.

If there is no message, the book beats all 20 twins by luck only about 1 time in 21. If the book sits among the twins, there is nothing there.

## What happens to anything that stands out

Even a clear win is not a reading. It only earns a test:

1. A short plan is written and published first. It says exactly what will be run and what counts as a pass.
2. Then the plan is run once, on the second typed copy of the book. That copy has not been explored, so it is a fair test.

## Speed

- About 136,000 ways of cutting for each book.
- About 25,000 cuts a minute.
- Keys change at 6 to 7 million key changes a second on each processor thread.
- 14 of the computer's 16 processor threads are in use, at low priority, in one process.
- The graphics card was tested. It was slower for this job, so it is kept in reserve.

## What is coming next

1. **Templates:** a card with holes laid on the page, either the same card for every page, or a few cards with a key choosing which card goes on which page.
2. **A key in word order:** a key that works on the order of the words, not only on the signs inside them.
3. **A stronger no-message writer:** twins with the habit built in that the end of one word steers the start of the next. If twins with that habit score like the book, the habit says nothing about a message.

## The code

The engine's code is in this repository's `src` folder:

- [src/round72_engine.rs](src/round72_engine.rs): the engine itself, written in Rust.
- [src/round72_chunks.rs](src/round72_chunks.rs): the learned cut, the sign surprise and the key fits, used by the engine.
- [src/round72_chunks.py](src/round72_chunks.py): builds the engine, writes the language tables, and makes the twins.
- [src/round72_grid.py](src/round72_grid.py): compares a book with its twins round by round, and runs the made-up books.
- [src/round72_real.py](src/round72_real.py): feeds the book in from memory and starts the run at low priority.

The pictures are drawn by [tools/diagram/make_engine.py](tools/diagram/make_engine.py).

## The first run on the book, 1 January 2027

The book did not beat one of its 20 copies with no message, and no key saved anything over using no key. The figures, and what this run could not see, are at the top of [README.md](README.md). On the book the engine tried about 136,000 distinct ways of cutting (a made-up test book of the same size gave about 187,000), at about 36,000 a minute. Nine tenths of the two hours went on cutting and counting; trying keys took about one minute in all.

