# Round 63, the first working model: a book that hides Latin

**29 December 2026.** Made-up books only. The manuscript was not read, and nothing here is a reading of it. AI did this work. No person has checked it.

## What it is

A program writes a book in the made-up style of the manuscript, with the habits of [our writer with no message](src/round46_make3.py). But some of the words carry a Latin letter. Their middle and ending stand for that letter, by a table. When the scribe needs a letter, he goes on thinking of words by his usual habits until one says it. The other words say nothing. The Latin is [Pliny's book on plants, Celsus on medicine](SOURCES.md) and one trial text.

With the table, the Latin reads back with no wrong letter in all 17 books that hold a message.

## How close is it?

83 published habits of the manuscript were measured. "Close" means inside a gap that was set earlier.

| Share of words that carry a letter | Books | Latin letters in each | Habits that are close |
|---|---|---|---|
| None | 6 | 0 | 77 of 83 |
| A quarter | 4 | about 6,500 | 71 |
| A half | 5 | about 15,500 | 73 |
| Three quarters | 4 | about 23,300 | 55 |
| Nearly all | 4 | about 25,000 | 53 |

Thirty books were planned. The run was stopped when the laptop was short of memory, so 23 were made.

- Up to about half the words can carry Latin, and the book keeps most of its habits.
- Past that it goes wrong. Word order grows too strong, the same word comes twice running too seldom, and split words get too rare.

## What it does not show

- **It does not show that the manuscript holds a message.** A book with none fits a little better.
- The habits were chosen and the writer was tuned for a book with **no** message. The message was added on top and not yet tuned.
- The 83 habits are not 83 separate facts. Many have one cause.
- The groups are small, 4 to 6 books.
- Hiding letters by choosing among ordinary-looking words is an old idea. We do not say a scribe did this.

## The Naibbe cipher, looked at again

We ran our own version of the [Naibbe cipher](https://github.com/greshko/naibbe-cipher) (Michael A. Greshko, [Cryptologia 2025](https://doi.org/10.1080/01611194.2025.2566408)), with its published table.

- **It works.** By its own reading rule, 99.3% of the 34,764 words of its published Pliny text have one reading, and it is the right one. The rest have two.
- 23 of the 83 habits are close. **That is not a fair race:** our writer was tuned on these habits, and that cipher was not. It has no rules for lines, pages or labels, and its maker does not claim it is the real method.
- Its table is made of words and half-words of the manuscript, so some of the likeness was put in.

## Next

Both writers, with and without a message, get the same tuning on half of the habits. Then each says beforehand what the other half will be. The plan is published before the manuscript is touched.

Figures: [results/round63/first_model.json](results/round63/first_model.json). Code: [src/round63_make.py](src/round63_make.py), [src/naibbe_check.py](src/naibbe_check.py).
