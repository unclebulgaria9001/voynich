# Round 48: what does the finder say about the running text alone?

Status: published
Plan id: ROUND48
Seed: 20261248

*Written 28 December 2026, after a trial on made-up books. AI wrote this, and no person has checked it.*

## The question

The [message finder](ROUND36-FINDER.md) looks in two places: the running text, and 17 hiding places such as the first sign of each line. In [Round 38](ROUND38-RESULT.md) the hiding places rang and the
score of the running text was not written down. An [outside review](ROUND44-REVIEW.md) pointed out that this left the plainest kinds of message neither found nor ruled out.

This round writes that score down. It serves the second goal: to show there is no message, at least of the kinds a finder can see.

**We are changing our mind openly.** The Round 38 page said we would not run the finder again to find this out. The user of this project agreed to do it, after the review.

## The rule, fixed now

The higher of the two copies decides.

| Score on both copies | The four plain kinds | The other covered kinds |
|---|---|---|
| under 0.53 | **nothing** | **nothing** |
| under 5.0 | **nothing** | **cannot tell** |
| 5.0 or more on either copy | **cannot tell** | **cannot tell** |

- **The four plain kinds:** a word code, sign groups with real spaces, a list over lines, and a book full of message.
- **The other covered kinds** are marked "yes" in the table below.
- **There is no "lead" in this round.** The manuscript has habits our made-up books lack, and a habit can ring the finder ([Round 47](ROUND47-RESULT.md)).

## What we already know

The finder reports only its highest score. In Round 38 that was 9.7 on the first copy and 11.1 on the second, from a hiding place. So the running text is under those figures. That alone already leaves out the list over lines, whose lowest score in the trial is 24.

## The trial

The manuscript copies nearby words much more than the books the finder learned from. A clerk who is learning also makes mistakes. Either might push the score down and hide a message. So 329 made-up books were changed in
three ways, and typed twice each with typing mistakes:

- **copying:** 1 word in 10 replaced by a near copy of one of the last ten words. That gives 9.2 near copies in 100 above chance; the manuscript has 8.9.
- **twice the copying:** 1 word in 5.
- **mistakes:** the same copying, and then 1 word in 10 with two signs changed at random.

The mark of 5.0 was chosen on the first 167 books, together with its check: at most 1 score in 20 under it. Then the other 162 books were opened. There it was **0 of 84**. The mark of 0.53 is the finder's own.
A kind is covered by it if at most 1 score in 10 falls under it.

Both sets together. Each book gives three scores, and each score is the higher of its two typings.

| Kind of message | Books | Lowest | Highest | Under 5.0 | Under 0.53 | Covered by 0.53 |
|---|---|---|---|---|---|---|
| List over lines | 14 | 24.4 | 55.9 | 0 of 42 | 0 of 42 | yes |
| Book full of message | 14 | 6.0 | 19.9 | 0 of 42 | 0 of 42 | yes |
| Sign groups, spaces real | 14 | 5.7 | 28.7 | 0 of 42 | 0 of 42 | yes |
| Word code | 14 | 6.2 | 19.8 | 0 of 42 | 0 of 42 | yes |
| Many signs for a letter, copying clerk | 14 | -0.1 | 4.3 | 42 of 42 | 3 of 42 | yes |
| A tenth message | 14 | -1.1 | 2.8 | 42 of 42 | 13 of 42 | no |
| A quarter message | 14 | -1.3 | 6.6 | 41 of 42 | 8 of 42 | no |
| Half message, half filler | 14 | 0.3 | 7.4 | 36 of 42 | 2 of 42 | yes |
| Set places or odd order | 14 | -1.2 | 13.6 | 34 of 42 | 19 of 42 | no |
| Shortened words or syllables | 14 | -0.5 | 19.3 | 19 of 42 | 3 of 42 | yes |
| Sign groups, spaces mean nothing | 14 | -0.3 | 16.8 | 31 of 42 | 2 of 42 | yes |
| Message hidden in a choice of spelling | 15 | -1.1 | 2.6 | 45 of 45 | 24 of 45 | no |

| Kind of writer with no message | Books | Lowest | Highest | Under 5.0 | Under 0.53 | |
|---|---|---|---|---|---|---|
| Copy and change | 20 | -1.8 | 1.8 | 60 of 60 | 41 of 60 | - |
| Far-run copier | 20 | -1.5 | 2.6 | 60 of 60 | 27 of 60 | - |
| Fitting writer | 20 | -1.8 | 2.6 | 60 of 60 | 32 of 60 | - |
| Line maker | 20 | -1.2 | 1.8 | 60 of 60 | 42 of 60 | - |
| Shuffled real book | 20 | -2.0 | 2.0 | 60 of 60 | 35 of 60 | - |
| Skribe | 20 | -1.5 | 2.7 | 60 of 60 | 39 of 60 | - |
| Table writer | 20 | -1.1 | 2.5 | 60 of 60 | 34 of 60 | - |
| Topic writer | 20 | -1.9 | 2.6 | 60 of 60 | 32 of 60 | - |

## Limits

- "Nothing" would speak only of messages made in the ways we made them, in a book of this size. It would not cover a thin message, set places, or a choice of spelling.
- The finder is jumpy: a small change to a book can move its score. That is why the higher copy decides.
- The manuscript has other habits, such as those at line starts, that these books lack. We do not know which way they move this score.
- The two copies are two typings of one book, not two pieces of evidence. The pages are not fresh: many tests have been run on them.
- Only paragraph text is used. Labels, circles, words with an unreadable sign and the 4 sealed leaves (8, 48, 49 and 51) are left out.

## The run

`python -I src/round48_run.py --first-copy-once` reads `ZL3b` through `src/book.py`. Then `--second-copy-once` reads `IT2a` under [the second plan](ROUND48-SECOND-COPY-PLAN.md) and gives the verdict. No figure is shown before both are done.
Together they add 1 test and 2 reported figures to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round48.py`. The trial: `src/round48_books.py` and `src/round48_marks.py`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round48_run.py` | `6debab7566ad13463a063aac02d2cced8e2cf655938b4514307da1aa2b3ba623` |
| `src/round48_books.py` | `2d30ae85dfd7bc5d18bc72801999e1690fd303372f57954d1c6f76f2a4c58857` |
| `src/round48_marks.py` | `11a8b3b914926d3e0b8b4e90b658359a3e2d1b91382ff80dc18c35bb725bef14` |
| `results/round48/proof.json` | `ee3c25fca56f2b2079d2dbd16941f23e7c76058a457e0d335ed6ef04248058be` |
| `results/round48/books_0.jsonl` | `42b08b50b900331596e3300e48a46b52384699aff8686ec5d736836b45a84357` |
| `results/round48/books_1.jsonl` | `d7505d034e7c9d48377e7fbfa0dfb0185fbde2e1b8ae94b0b1fd3a627135f36f` |
| `src/round34_core.py` | `1907fffad1ffb0b59bd27b2e94906b917092816666472780af2f78c1086d6784` |
| `src/round38_second.py` | `327a62534a0d2d88ca00b73aa91106b971a24ab115fed66cbeef4c045a959bea` |
| `src/fakebooks_read.py` | `4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475` |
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
| `ZL3b`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copies: [Zandbergen and Landini, and Takahashi](https://www.voynich.nu/transcr.html).
- Everything the finder was built from is listed in [ROUND36-FINDER.md](ROUND36-FINDER.md) and [SOURCES.md](SOURCES.md).
