# Round 30: far word pairs

Status: published
Plan id: ROUND30

*Written 28 December 2026, after a trial on made-up and ordinary books. This figure has never been worked out on the manuscript. The program will not start before this page is published.*

## The answer first

**The test can say something useful in one direction only.**

- A "nothing" would count against plain language, word codes and one kind of cipher. Every such book in the trial scored high.
- A "lead" would **not** show a message. Copying short runs of words from far back gives a lead. So does a writer with no message who has a strong habit of which word goes after which.
- "Nothing" would still leave open a message that is at least half filler, and a cipher that changes its tables from sheet to sheet.

## The question

Take two words that stand side by side. Does the same pair, in the same order, come back far away in the book more often than chance?

In a real book it does ("of the", "take the root"). In text made by copying and changing nearby words, it should not.

```
   page 12                          page 87, on another folded sheet

   ... take | the root ...          ... take | the root ...
       \________/                       \________/
     the same two words, in the same order, 75 pages apart
```

## What is counted

1. Every two neighbouring words on a page, in paragraph text. Pairs of the same word, or of words one letter apart, are left out.
2. A pair counts each time it is used, if it is also on a page at least 10 pages away and on another folded sheet.
3. The words are then shuffled 200 times and counted again. The score is how many spreads (standard deviations, the usual wobble of the shuffled counts) the real count is above the shuffled average.

**First score.** In the shuffle, a word stays on its page. It can only go where the old word had the same first and last letter. So the habits of a page, and the known link between the end of one word and the start of the next, are held still.

**Harder score.** The same, but the first two and last two letters must match.

"Letter" means a letter of the typed copy, so "ch" counts as two.

The shuffle does **not** hold a word's place in the line, or a link between whole words. Pairs that run over a line end are counted too.

## The pass marks

| Verdict | Rule |
|---|---|
| nothing | the first score is 5.3 or less |
| lead | the first score is 12.4 or more, and the harder score is 4.0 or more |
| cannot tell | anything else |

The first two marks came from the [outside review](GRAPH-REVIEW-2026-12-28.md) (section 7), which read them off our first trial. That trial used made-up and ordinary books only. The rule for keeping or changing them was written down before this wider trial (`results/round30/rule.txt`).

**The harder score was added later**, after most of the trial books had been scored. We had looked for a no-message book that gives a lead without copying, and found one (see "What else gives a lead"). The 4.0 was set on half of the books and checked on the other half.

## The trial

There were 909 books, each cut to the shape of the open pages: 159 pages and 27,455 words. Some makers wrote fewer words, and short books were cut to the pages they fill.

### Books with a message

| Kind of book | Books | First score: lowest, middle, highest | nothing | cannot tell | lead |
|---|---|---|---|---|---|
| Real book, plain (12 languages) | 29 | 23.3, 39.8, 111.6 | 0 | 0 | 29 |
| Real book, spelling changes from sheet to sheet | 29 | 12.7, 31.3, 78.1 | 0 | 6 | 23 |
| The same, also written sheet by sheet | 29 | 12.0, 31.2, 77.7 | 0 | 8 | 21 |
| Shorter real book | 12 | 19.8, 31.8, 49.5 | 0 | 2 | 10 |
| Recipe book (20 places in 2 books) | 20 | 44.2, 51.3, 59.9 | 0 | 0 | 20 |
| Dictionary with short meanings | 20 | 27.4, 32.1, 36.5 | 0 | 0 | 20 |
| Bare word list | 20 | 0, 0, 0 | 20 | 0 | 0 |
| Word-for-word code | 29 | 28.2, 58.0, 121.8 | 0 | 0 | 29 |
| Word code, 3 codes for each word | 29 | 14.0, 44.5, 100.9 | 0 | 0 | 29 |
| Shorthand, a word always shortened the same way | 29 | 8.8, 24.0, 48.0 | 0 | 29 | 0 |
| Shorthand, shortened in 3 ways at random | 29 | 10.2, 20.5, 40.0 | 0 | 28 | 1 |
| Naibbe cipher, the published text of Pliny | 5 | 14.8, 16.2, 18.7 | 0 | 0 | 5 |
| A cipher like it, built by us | 29 | 18.2, 35.2, 47.2 | 0 | 0 | 29 |
| The same, new tables for each folded sheet | 29 | -1.3, -0.2, 2.2 | **29** | 0 | 0 |
| Letter cipher, 3 sign groups for each letter | 29 | 0.4, 10.2, 19.1 | 5 | 18 | 6 |
| Real book, 25% filler | 29 | 7.7, 18.2, 55.4 | 0 | 11 | 18 |
| Real book, 50% filler | 29 | 1.6, 5.3, 23.3 | **16** | 11 | 2 |
| Real book, 75% filler | 29 | -0.7, 1.0, 3.6 | **29** | 0 | 0 |

The 5 Naibbe books are 5 starting places in one text of 34,000 words, so they count as about one book.

### Books with no message

| Kind of book | Books | First score: lowest, middle, highest | nothing | cannot tell | lead |
|---|---|---|---|---|---|
| The skribe, learned from the whole book | 20 | 1.1, 3.7, 5.1 | 20 | 0 | 0 |
| The skribe, odd leaves to even leaves (12,103 words) | 20 | -0.2, 2.1, 4.0 | 20 | 0 | 0 |
| The markelov copying program (5,651 words) | 20 | -1.9, 0.5, 2.2 | 20 | 0 | 0 |
| Our line maker | 5 | 2.3, 3.1, 3.7 | 5 | 0 | 0 |
| Our line maker, taught by skribe books | 20 | -0.2, 1.8, 3.7 | 20 | 0 | 0 |
| Copying and changing nearby words | 20 | -2.4, 0.2, 1.4 | 20 | 0 | 0 |
| Copying in the manner of Timm and Schinner | 20 | -0.9, 1.3, 3.0 | 20 | 0 | 0 |
| Their published sample (10,741 words) | 1 | 1.9 | 1 | 0 | 0 |
| Words drawn by how common they are | 20 | -0.9, 0.4, 1.7 | 20 | 0 | 0 |
| Two outside made-up texts | 40 | -1.5, 0.2, 2.4 | 40 | 0 | 0 |
| Real book with all its words shuffled | 29 | -1.6, -0.1, 1.5 | 29 | 0 | 0 |

No fair no-message book gave a lead: 0 of 215. The line maker of our first trial (a later version, 4 books) scored 3.4 to 5.3. So "nothing" sits close above the best line makers.

### What else gives a lead

These books have no message either. They are not counted as fair, because the first two kinds break the test on purpose.

| Kind of book | Books | First score: lowest, middle, highest | nothing | cannot tell | lead |
|---|---|---|---|---|---|
| Copier that also copies runs from far back, 0.5% | 20 | 0.0, 1.9, 4.5 | 20 | 0 | 0 |
| The same, 1% | 20 | 2.0, 4.2, 6.3 | 15 | 5 | 0 |
| The same, 2% | 20 | 5.3, 8.4, 13.1 | 1 | 18 | 1 |
| The same, 5% | 20 | 13.1, 18.6, 28.8 | 0 | 0 | **20** |
| Skribe book with far runs laid over it, 0.5% | 20 | 4.3, 6.7, 8.0 | 4 | 16 | 0 |
| The same, 1% | 20 | 7.3, 9.5, 11.6 | 0 | 20 | 0 |
| The same, 2% | 20 | 12.1, 14.8, 17.8 | 0 | 1 | **19** |
| The same, 5% | 20 | 27.1, 31.0, 37.2 | 0 | 0 | **20** |
| Writer with 100 pet phrases, used at 1% of places | 20 | 0.7, 2.8, 4.3 | 20 | 0 | 0 |
| Writer who fits letters to letters, best of 2 words | 20 | 3.0, 6.2, 7.9 | 7 | 13 | 0 |
| The same, best of 4 words | 20 | 10.3, 17.0, 20.2 | 0 | 20 | 0 |
| Writer who fits whole words, best of 4 | 20 | 23.5, 26.6, 30.6 | 0 | 0 | **20** |

- The percentage is how often a run of 2 to 4 words starts. At 2%, about 5 words in 100 sit in copied runs. At 5%, about 13 in 100.
- The "best of 4" writer passed 12.4 in 19 of 20 books. The harder score stops that writer. It cannot stop one who fits whole words.
- **This is a real risk here.** We already know that the first word of a pair tells more about the next word than its last letter does ([TIE.md](TIE.md)). A writer with no message could do that.

## What each verdict would mean

**Nothing** counts against:

- a plain language written word for word, also with spelling that changes by sheet;
- a code with one or three codes for each word;
- shorthand written word for word, as we built it;
- a cipher of the Naibbe kind that keeps the same tables through the book;
- recipes with set phrases;
- copying runs from far back at 5% or more.

**Nothing** does not touch:

- a message that is half filler or more;
- a cipher that changes its tables by sheet or page, or that makes nearly every word different;
- a letter cipher with several groups for each letter (5 of 29 came out as "nothing");
- a bare list of words;
- no message at all. It would fit that idea, but not prove it.

**Lead** means only that particular words go together across the book, more than our makers of near copies can do. Language, a cipher, far copying and a strong habit of fitting words all do that. It is not a sign of a message.

**Cannot tell** is a likely answer.

## What we already know that is close to this

A related figure is already public for the same open pages: do words that share a line share one again in other parts of the book? The book scored 0.078 ([RESULTS.md](RESULTS.md), measure M9). We worked out that figure for some of the trial books:

| Kind of book | Lowest, middle, highest |
|---|---|
| Real book, plain | 0.116, 0.310, 0.775 |
| Naibbe cipher, the published text | 0.034, 0.061, 0.089 |
| Real book, 50% filler | -0.028, 0.043, 0.279 |
| Copying and changing nearby words | -0.018, 0.015, 0.062 |

So the book is already below every plain book here. It is inside the range of the cipher and of a half-filler book, and a little above the copiers. This does not give the new answer away, but it is not a fresh start either.

## What the answer would change in `model/evidence.csv`

A new finding, "far-apart word pairs", takes the place of F82 as the source.

| Verdict | Rows |
|---|---|
| nothing | "counts against", medium: a real language (LA), code book (CI.CB). "Counts against", weak: shorthand (SH), recipes (TH.REC). "Rules out a narrow form", medium: a cipher with a group of signs for each letter (CI.VRB), only with tables that stay the same. "Says nothing either way": no message (NM), padding (TH.PAD), several signs for each letter (CI.HOM). |
| lead | "counts against", medium: copying nearby words (NM.CC), only as built with no far copying. "Counts against", weak: our line maker (NM.LM). "Says nothing either way": LA, CI and NM. |
| cannot tell | no row changes |

## The run

- `src/round30_run.py` reads the open pages, paragraph text only, through `src/book.py`. Held-back pages are not read.
- It checks the plan, the marks and the fingerprints first. It runs once and keeps numbers only, in `results/round30_results.json`.
- It was tried with made-up books in place of the manuscript (`tests/test_round30.py`).

**Counting the tests:** this adds 1 test on the manuscript (one verdict from two scores). The books of the trial are counted apart.

## Limits

- Our first plan for this test was stopped because far copying passes for a book. That is still true. What changed is that a lead is no longer read as a message.
- The marks belong to this size of text. The partial books (skribe odd, markelov, the sample) are smaller, so their low scores say less.
- The skribe programs and the word counts used by our copiers come from the real book. The makers knew its habits.
- We had 5 books from our own line maker, not 20. More would have meant reading the manuscript to teach it.
- The two outside texts are 200,000 words long, so their 20 books each overlap.
- The Naibbe-like cipher and the shorthand are our own builds, not the real thing. For most shorthand books the harder shuffle cannot move any word, so shorthand can hardly ever give a lead.
- 6 to 8 of 29 real books with changing spelling miss a lead because of the harder score.
- We use one typed copy and one way of splitting words.

## Sources

- The question and the first marks: [the outside review](GRAPH-REVIEW-2026-12-28.md). First trial: `results/pairs/`, described in [PROOFS-NOT-RUN.md](PROOFS-NOT-RUN.md).
- The skribe: [Quim Quadrada](https://github.com/quimqu/voynich-scribe). The copying program: [Andrey Markelov](https://doi.org/10.5281/zenodo.25258611).
- The Naibbe cipher: [Michael A. Greshko](https://github.com/greshko/naibbe-cipher), [the paper](https://doi.org/10.1080/01611194.2025.2566408).
- Copying and changing: [Timm and Schinner](https://doi.org/10.1080/01611194.2019.1596999), [their program's page](https://github.com/TorstenTimm/SelfCitationTextgenerator).
- The two outside made-up texts: [karolrybak/voynichese](https://github.com/karolrybak/voynichese).
- Measure M9 follows [Zhang and Sheng](https://arxiv.org/abs/2610.34499), credited in [KNOWN.md](KNOWN.md).
- The ordinary books, and the dictionary in `data/lists_raw` ([Project Gutenberg 31543](https://www.gutenberg.org/ebooks/31543)): [SOURCES.md](SOURCES.md).
- The typed copy: [Zandbergen and Landini](https://www.voynich.nu/transcr.html).

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round30_run.py` | `1aaa6717ddd3438445d67f1cc0a3fc170f6df2b3fe8440a75b7e3172831ff3a0` |
| `src/round30_core.py` | `62a18b4d80d40280bc2b298d141bb15c252a8d5e92d970ba56c5c372cc83d93e` |
| `src/round30_books.py` | `9a49af5fbb496507fbd74af70a325b6475aa1576fa3c2a943b768a30f2ff1a79` |
| `src/round30_proof.py` | `8d5f2071766a8fc37ce0c9e71335ad5e22f8eb23e804642985c6d49b930794ce` |
| `src/pairs_core.py` | `f66ba01ab192ef62ae7b7df488638747ded3429116b65661749dda72a4e4c6bb` |
| `src/pairs_texts.py` | `593ae18fb5911876ead7d0f148a1e4a426ecd423ef172dab5c61fb2fc7804c19` |
| `src/returns_texts.py` | `e2b2af69d5ec9d8260497ad4a55fb9d449eb2b4b49bb230e77a3f27fb4d2cbba` |
| `src/fakebooks_read.py` | `4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `data/outside/fakebooks/list.json` | `4dd20975ba5e3a75ef7e767a846f4b2524f06567512a39de4f95e9cd10684bc9` |
| `data/outside/fakebooks30/list.json` | `001a08800e371371e1b4020620c048b71871359cf1de5d52c88bbe82cc2c5bca` |
| `results/round30/rule.txt` | `d4bba283e4c6005675eee574b207aa347aa1e42fe0e8d8a2b9cfb32937ab8ae5` |
| `results/round30/proof.json` | `71d07edcf635835ba065193e75265bf5cb2c719241e36675bb100d092e9696df` |
| `results/round30/books.jsonl` | `735826e889b10d6464f25a1c41bdce1f7c6bb5c6bbceeaaba42c6d588480a4dd` |
| `results/round30/known.json` | `879deb32c55304583382b58d76e6073e6a2e3e3043613c100aae96f97b748b21` |
| the typed copy ZL3b | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

AI wrote this plan and ran the trial, and no person has checked it.
