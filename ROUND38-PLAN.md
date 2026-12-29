# Round 38: does the message finder see a message in the manuscript?

Status: published
Plan id: ROUND38
Seed: 20261238

*Written 28 December 2026, after a trial on made-up books. The finder has not been run on the manuscript. The programs will not start before this page and [the plan for the second copy](ROUND38-SECOND-COPY-PLAN.md) are published. AI wrote this, and no person has checked it.*

## The question

The [message finder of Round 36](ROUND36-FINDER.md) says "message", "no message" or "cannot tell" about a book of strange words. It passed its test on sealed made-up books. Here it is run once on the manuscript, on two typed copies made by different people.

This serves both goals: to read the book, or to show there is no message. It cannot do either alone. It tells us which road to put work into.

## The rule, fixed now

| Verdict | Rule |
|---|---|
| **lead** | Both copies say "message", and at least one of them from the running text. If both rest on hidden channels, it must be the same channel, and neither copy may be marked as unlike the training books |
| **nothing** | Neither copy says "message", and the middle of the two scores is under the finder's own limit for "no message" (0.53) |
| **cannot tell** | Anything else |

No verdict is given, and no figure is shown, until both copies are done.

## The trial

329 sealed books of Round 36, whose answers are open now, were each typed twice with mistakes (3 signs, 3 spaces and 3 paragraph marks in 100). 1 word in 100 was made unreadable.

**The rule was changed once, on made-up books only.** The first rule asked both copies to see the message in the same way. On the first set it found only 40 of 87 messages. The rule above was chosen on that set, then checked on a second set of other books.

| | First set, rule chosen here | Second set, rule checked here |
|---|---|---|
| Books with a message | 87 | 82 |
| of these: lead | 50 | **51** |
| of these: cannot tell | 33 | 26 |
| of these: nothing, which is wrong | 4 | 5 |
| Books with no message | 80 | 80 |
| of these: lead, which is wrong | 0 | **0** |
| of these: cannot tell | 40 | 46 |
| of these: nothing | 40 | 34 |

The second set was stopped twice because the computer ran short of memory, and carried on from the books already saved.

Both sets together, by kind of message:

| Kind | Books | Lead | Cannot tell | Nothing |
|---|---|---|---|---|
| Message in filler, 100% | 14 | 14 | 0 | 0 |
| Sign groups, spaces real | 14 | 14 | 0 | 0 |
| Syllables | 7 | 7 | 0 | 0 |
| Word code | 14 | 14 | 0 | 0 |
| Message in filler, 50% | 14 | 12 | 2 | 0 |
| Shortened | 7 | 5 | 2 | 0 |
| Sign groups, spaces ignored | 14 | 10 | 4 | 0 |
| Many signs, copying clerk | 14 | 9 | 5 | 0 |
| List over lines | 14 | 8 | 6 | 0 |
| Odd order | 7 | 3 | 4 | 0 |
| Message in filler, 25% | 14 | 4 | 10 | 0 |
| Message in filler, 10% | 14 | 1 | 10 | 3 |
| Set places, a word for a letter | 3 | 0 | 1 | 2 |
| Set places, a word for a word | 4 | 0 | 4 | 0 |
| Spelling choice, every 1 | 4 | 0 | 4 | 0 |
| Spelling choice, every 2 | 4 | 0 | 2 | 2 |
| Spelling choice, every 4 | 7 | 0 | 5 | 2 |

By kind of writer with no message:

| Kind | Books | Lead | Cannot tell | Nothing |
|---|---|---|---|---|
| Copy and change | 20 | 0 | 9 | 11 |
| Far-run copier | 20 | 0 | 13 | 7 |
| Fitting writer | 20 | 0 | 8 | 12 |
| Line maker | 20 | 0 | 15 | 5 |
| Shuffled real book | 20 | 0 | 10 | 10 |
| Skribe | 20 | 0 | 14 | 6 |
| Table writer | 20 | 0 | 8 | 12 |
| Topic writer | 20 | 0 | 9 | 11 |

## What each verdict would mean

- **A lead** would mean the order of the words looks more like a text that says something than like our books with no message. It would not be a reading, and it would not be proof. A writer who fits each word to the last two fooled the finder in 10 of 12 books, so that reason would have to be ruled out next.
- **Nothing** would count only against the kinds of message that this trial mostly found. It would say little about thin messages, messages in set places, and messages in a choice of spelling. The trial shows those are mostly missed.
- **Cannot tell** is a likely answer. It came out for 145 of the 329 trial books.

## Limits

- **The finder learned from books we made.** On fake books from other makers it raised 5 false alarms in 20 (Round 36). All 5 came from hidden channels.
- The manuscript will probably be marked as unlike the training books. In the trial, 321 of 329 books were, once typed with mistakes. So the mark says little by itself.
- The two copies are two typings of one book. They are not two pieces of evidence.
- The pages are not fresh. Many tests have been run on them.
- Only paragraph text is used. Labels, circles and the 4 sealed leaves (8, 48, 49 and 51) are left out, and so are words with an unreadable sign.

## The run

`python -I src/round38_run.py --first-copy-once` reads `ZL3b` through `src/book.py`. Then `--second-copy-once` reads `IT2a` under the second plan and gives the verdict. Together they add 1 test and 10 reported figures to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round38.py`. The trial: `src/round38_proof.py`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round38_run.py` | `3197e19574c6e9d4ca0ec70ce1ad649ccb5f9a684976ef8e702c3f592cfbe839` |
| `src/round38_core.py` | `fe98b55c1d18c9fe143cb5271544bc6c13e41ba57219dc624f8474bbe69ba8ba` |
| `src/round38_proof.py` | `4148c1fdf5e4958e5fcabaa09323b96fd4dbe4e1918567981fd457af8a3cbb01` |
| `src/round36_finder.py` | `7b4a6e057e97c460fdc2adc67bb29ff378e88a0c119d0bd9d45d292dfa650731` |
| `src/round36_finder_text.py` | `124481622222f3d0605add0dbcbca742109f65d31be8961683e7833a214b5044` |
| `src/round36_finder_order.py` | `4816d44c6c7137a3cc4e50abba7f8607e61814fdd2d220e0a04107374b72e63a` |
| `src/round36_finder_channels.py` | `8a08b8343b43cf2d0e7658195a88a614e88e3c98017009fd296330153f43be1d` |
| `src/round36_finder_habits.py` | `830678aa1628d40ab6ef013485f87452d35b165907eedaeb7058055927bff773` |
| `src/round36_dress.py` | `e95962f2d25bcd9ee51e8b45b7dfb7804ed62c3126f7185af9e06a731fa92568` |
| `results/round36_finder/limits.json` | `dcc062c7b2aa167f96ef4f7dc7a4a041639d23fe867ace79f335c227a6bbca05` |
| `src/round34_books.py` | `6ea475bb63b89c11a030399112f56de62dbdf9b5cdee3fdf6862638fb61f45e1` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `results/round38/books_0.jsonl` | `c9f784d970a742a5cb7371e84f8864800e50a2031b6e9b4dd1c28ccbed72b294` |
| `results/round38/books_1.jsonl` | `e7c43e254e166494b606e125d6f0177d5df4c53c2de5c70c8b84433720891ef7` |
| `results/round38/proof.json` | `e5d505d3fde1e5a9906f2f3b0c79293d3327ce3f0ce226f2935e128a8f064adf` |
| `ZL3b-n.txt`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copies: [Zandbergen and Landini, and Takahashi](https://www.voynich.nu/transcr.html).
- Everything the finder was built from is listed in [ROUND36-FINDER.md](ROUND36-FINDER.md) and [SOURCES.md](SOURCES.md).
