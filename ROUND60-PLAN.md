# Round 60: does a word, or its first or last sign, stand for a letter?

Status: published
Plan id: ROUND60
Seed: 20261260

*Written 29 December 2026, after a trial on made-up books and before these figures were worked out for the manuscript. AI wrote this, and no person has checked it.*

## The question

Maybe each word hides one letter. The whole word could be a code word for it. Or only the first sign, or the last sign, could count, and the rest be filler.

Letters leave a mark that is hard to hide: vowels and consonants tend to take turns. So a letter says something about the letter **two places on**, and not only about its neighbour. Writers with no message mostly tie a word to its neighbour. So we look two apart.

## What we count

**Order two apart**, for three things: the whole word, its first sign, and its last sign.

1. We count which values stand two apart in a line. The first and last word of each line are left out, as lines have habits of their own there.
2. We take off what chance gives, by mixing the words. A word only changes places with words of the same page, the same half of that page, and the same part of the line (its first two inner words, last two, or either half of the middle).
   So a sign that likes line ends, or the top of a page, does not count as order.
3. We also take off what the ties between neighbours hand on by themselves.
4. We do this for two halves of the pages, and see how far the halves agree. Words that look nearly the same are not counted as a pair.
5. Each run of three words is counted once in each half, however often it comes back. So set phrases weigh little.

## The rule, fixed now

| Order two apart | Mark |
|---|---|
| whole word | 1.1 |
| first sign | 4.3 |
| last sign | 5.6 |

- Both typed copies over the mark: **lead**.
- Both at or under it: **nothing**.
- One over and one under: **cannot tell**.

**A lead would not mean a message.** It would mean real order between words two apart. A pattern with no meaning can make that too, such as lists of words that take turns, or signs that hang on the exact column. We would look for such a plain cause first.

What we expect: "nothing", three times. That is what our writers with no message give.

## What an outside check changed

A second AI, working alone, tried to break our first rule, and did. Nothing had been run on the manuscript. It found books with no message over the marks:

- signs that change along the line, near line ends or down the page (at the stronger setting, nearly all of them)
- set phrases that keep coming back (up to 12 books in 12)

It also found that we had claimed too much for messages in half the book. So we changed how words are mixed, added step 5, set new marks, and tested again.

## The trial

**The marks** sit just above the highest of 500 made-up books with no message: 180 by nine writers, 240 with place habits and 80 with set phrases. They were fixed before the books below were made.

**500 new books with no message, of the same kinds: 1 was over a mark** (a first sign, in a book with set phrases).

**Two kinds of no-message book do pass the marks.** They have real order in them, so this test cannot tell them from a message. They were not used for the marks:

| Real order, no message | Over a mark, of 20 |
|---|---|
| first sign changes in columns, middling | 3 |
| first sign changes in columns, strong | 20 |
| last sign changes in columns, middling | 0 |
| last sign changes in columns, strong | 16 |
| first sign, 2 lists by turns, middling | 10 |
| first sign, 2 lists by turns, strong | 20 |
| first sign, 3 lists by turns, middling | 7 |
| first sign, 3 lists by turns, strong | 20 |
| last sign, 2 lists by turns, middling | 0 |
| last sign, 2 lists by turns, strong | 10 |
| last sign, 3 lists by turns, middling | 3 |
| last sign, 3 lists by turns, strong | 15 |

**Books with a message**, 20 new ones of each kind, over any mark, for a message in all, half and a quarter of the pages:

| Kind | Latin in full | Real clerks' Latin | Other languages |
|---|---|---|---|
| a word for each letter, 1 code word | 20, 17, 1 | 20, 16, 0 | 20, 20, 1 |
| a word for each letter, 3 code words | 20, 9, 0 | 17, 0, 0 | 20, 14, 0 |
| first sign, a sign for each letter | 20, 20, 14 | 20, 16, 2 | 20, 20, 14 |
| first sign, letters share 12 signs | 20, 9, 0 | 13, 0, 0 | 20, 11, 0 |
| last sign, a sign for each letter | 20, 20, 17 | 20, 17, 2 | 20, 20, 17 |
| last sign, letters share 12 signs | 18, 0, 0 | 2, 0, 0 | 17, 2, 0 |

A first trial also hid a word for each letter with as many code words as the book has words. No such book passed the first, easier marks, so we left them out here.

Real clerks' Latin (with every shortening sign kept) is harder to see than Latin in full. The clerks' books come from two texts only, so they are not 20 separate checks.

## What "nothing" would rule out, and what not

It would speak against a word, a first sign or a last sign standing for a letter **through the whole book**, in the kinds that show in at least 18 of 20 books above. In half of the book, it would speak only against the few kinds that still show that well.

It would **not** speak against:

- **a word for each letter with very many code words for each.** None of those books showed, in any language. This is the biggest hole.
- letters that share 12 signs, in half of the pages or less, or in shortened Latin
- a last sign shared by letters of another language, even in the whole book (17 of 20)
- three code words for each letter in shortened Latin (17 of 20)
- a message in a quarter of the pages, in most forms
- a letter at some other place in the word, or letters with empty words mixed in (the check found them harder to see)
- letters put in another order first

## Other limits

- The trial changed first or last signs in books by our no-message writer. Those made-up books have more different words than the manuscript.
- Two words with a drawing between them count as neighbours.
- A line needs at least five words to give a pair.
- The mixing uses a fixed start number of its own (60), the same as in the trial.
- We tried other counts in the trial and dropped them because they saw less. That was done on made-up books only.
- The two copies are two typings of one book. Only paragraph text is used. The 4 sealed leaves (8, 48, 49 and 51) are left out. The other pages have all been used before.
- A word with an unreadable sign becomes a gap. An unsure space counts as a space.
- Page style and page order are taken from the layout of the first copy.

## The run

`python -I src/round60_run.py --first-copy-once` reads `ZL3b` through `src/book.py`. Then `--second-copy-once` reads `IT2a` under [the second plan](ROUND60-SECOND-COPY-PLAN.md) and gives the verdicts. No figure is shown before both are done, and no word is stored.
Together they add 3 tests and 48 reported figures to the [ledger](TESTS-LEDGER.md). Only the three with a mark can give a verdict. Self-checks: `tests/test_round60.py`. The trial: `src/round60_two_apart.py`, `src/round60_check.py` (the first rule, now dropped) and `src/round60_place.py` (the rule used), with the tables in `results/round60/`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

- `src/round60_run.py` 971efaef30a6f334a8fbadd4001f003e1724aad583a699aee57716915f960c00
- `src/round60_two_apart.py` d3771cc6d15d76c78dbbde9e5be52227bf29830d867b73f2ffe4d17794cdef3c
- `src/round60_check.py` 2f5c4f52c926ff5d694ed4aab80bdecdc3c0eca55e16d0591bc3f800cf6ce2ee
- `src/round60_place.py` b1d54be47be8c00af6d961cccfa03ad121fa08f5198a232774e4f213a539b551
- `results/round60/place_marks.json` f6a8b9daa2327cb8b406392bfbc5abaa533da3c1628f73f824974370cb1f927f
- `results/round60/place_rule.json` 33410f716d4957118b8363755421e862ef54db2deee813d2c2c632ee7d642dbb
- `src/round36_books.py` 8d78fa0dd41dd8616c45f1a3680cf9e07d97d5cfec3ea50b0f603a6a904c4f0d
- `src/round36_dress.py` e95962f2d25bcd9ee51e8b45b7dfb7804ed62c3126f7185af9e06a731fa92568
- `src/round36_finder_text.py` 124481622222f3d0605add0dbcbca742109f65d31be8961683e7833a214b5044
- `src/round46_make.py` 2d78b71eb3345f7292bea3e0cd6858091e8c339f229467fb9abe43c83a7c300b
- `src/round46_make3.py` 257bbe1e1d41588f56a831fe1010ef26ce20e34e63cef791ed466aa4b8f59cf8
- `src/round46_make4.py` a1761ad78bc8c25373573b4c7c70bd2dcc2c8ee672f86c1f47d3003ca6a310f0
- `src/round46_make5.py` b079cf28ffa5b8ab9298108235e6f371d3137f37834a106c7309add265502737
- `src/round34_core.py` 1907fffad1ffb0b59bd27b2e94906b917092816666472780af2f78c1086d6784
- `src/round34_books.py` 6ea475bb63b89c11a030399112f56de62dbdf9b5cdee3fdf6862638fb61f45e1
- `src/round48_books.py` 2d30ae85dfd7bc5d18bc72801999e1690fd303372f57954d1c6f76f2a4c58857
- `src/round55_hide.py` d3d17e518651bb0f5679a5a3bd99f82f7348807651232c1136f2cccc05d8a75e
- `src/round56_pairs.py` 4410af11ef79bbc87c7e000d0d340861361479c84c960ae224a711114788fa50
- `src/round38_run.py` 3197e19574c6e9d4ca0ec70ce1ad649ccb5f9a684976ef8e702c3f592cfbe839
- `src/round38_second.py` 327a62534a0d2d88ca00b73aa91106b971a24ab115fed66cbeef4c045a959bea
- `src/round38_core.py` fe98b55c1d18c9fe143cb5271544bc6c13e41ba57219dc624f8474bbe69ba8ba
- `src/round38_proof.py` 4148c1fdf5e4958e5fcabaa09323b96fd4dbe4e1918567981fd457af8a3cbb01
- `src/book.py` 78c2d4d6bd090fc89b642c65899ee94880978f78c57c48643fc5ab121ee89ce0
- `src/loader.py` e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b
- `src/runlog.py` 9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd
- `data/outside/fakebooks/layout.json` d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b
- the typed copy `ZL3b` bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc
