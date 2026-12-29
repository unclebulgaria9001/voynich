# Round 53: is the rest made by words that stand now as one, now as two?

Status: published
Plan id: ROUND53
Seed: 20261253

*Written 29 December 2026, after a trial on made-up books and before these figures were worked out for the book. AI wrote this, and no person has checked it.*

## The question

[Round 52](ROUND52-RESULT.md) took the known habits out of the word maps of the book's two halves. A little likeness was left: 0.072 and 0.063.

One plain habit was not on the list: **unsteady spaces.** Say a writer uses `ab`, `cd` and `abcd`. If he sometimes leaves a gap in `abcd`, then `ab` and `cd` stand side by side more often than chance. That looks like word order, and it is not.

So we leave out every pair whose joined form is also a word of the book, and see whether the rest goes away.

## The rule, fixed now

"Without" is Round 52's last score, at 1,500 pairs in each half, with those joined pairs left out. "Deal" is the same score with as many other pairs left out, picked by chance among pairs about as common. It guards against a score that falls only because pairs were left out.

| What a typed copy shows | It says |
|---|---|
| Without is under **0.035**, and deal is not | **lead**: unsteady spaces make most of the rest |
| Without is **0.045** or more | **nothing**: unsteady spaces do not make most of it |
| Anything else, or the score with all pairs is outside 0.045 to 0.11 | **cannot tell** |

Both typed copies must say the same. If not, the verdict is **cannot tell**.

**Neither answer speaks for or against a message.** A person writing real words can have unsteady spaces too, as in "to day" and "today". A lead would mean that the rest needs no word order. Nothing would mean that the rest is still not explained.

## The trial

The books come from an unfinished no-message writer (`src/round46_make3.py`), with the page shape of the manuscript. How strong each habit is was drawn at random.

- **Split words only:** he sometimes writes a word with a gap in it, where both pieces are words he already uses.
- **A little true word order only:** no gaps, but favourite pairs of common words come together more often. This stands for a thin message, or for a clerk with favourite pairs.

Only books whose score with all pairs is 0.045 to 0.11, like the manuscript's, are counted.

| Made-up books | Books | lead | cannot tell | nothing |
|---|---|---|---|---|
| Split words only, first 60 | 46 | 42 | 4 | 0 |
| A little true word order only, first 60 | 33 | 0 | 2 | 31 |
| Both, first 60 | 37 | 1 | 10 | 26 |
| Split words only, 60 fresh | 41 | 36 | 5 | 0 |
| A little true word order only, 60 fresh | 37 | 0 | 8 | 29 |
| Both, 60 fresh | 39 | 2 | 4 | 33 |

The marks were fixed on the first 60 of each kind. The fresh books were made afterwards. No kind was taken for the other.

## Limits

- **"Nothing" does not mean there are no split words.** Books with both habits mostly get "nothing".
- In the manuscript many words are built from the same parts, so a joined pair may be a word by accident. The deal guards against that only partly.
- The favourite pairs in the trial have no link to how words look. A habit that ties words by their shape could be taken for split words.
- One typed copy marks unsure spaces and here they count as spaces. The other does not mark them.
- We know the scores of Round 52 for the book. The three figures here were not looked at.
- The two copies are two typings of one book, not two pieces of evidence. The pages are not fresh.
- Only paragraph text is used. The 4 sealed leaves (8, 48, 49 and 51) are left out.

## The run

`python -I src/round53_run.py --first-copy-once` reads `ZL3b` through `src/book.py`. Then `--second-copy-once` reads `IT2a` under [the second plan](ROUND53-SECOND-COPY-PLAN.md) and gives the verdict. No figure is shown before both are done, and no word or pair is stored.
Together they add 1 test and 16 reported figures to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round53.py`. The trial: `src/round53_trial.py`, with every score in `results/round53/trial.json`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round53_run.py` | `58d9abd2c5781e3c796b03dfa21eb840ae3f63ad2cc07cbb01095b8bcf255c9f` |
| `src/round53_joined.py` | `9929a2d1b02183391935951f7f71ccf1031dddefa6ab0b75f372bd3b753fa969` |
| `src/round53_trial.py` | `b783f8fe90a913899f24e87787210b16bbbb7b1d1e74f1939cf793fd16488a7f` |
| `results/round53/check.json` | `17fa5f89743f8dcc8ca180064913915eb34367ed9a66d1f9cb57c79e81d56cba` |
| `results/round53/trial.json` | `72a3d4f6e9fda4394702b424da6bcb0571f9e70c41968f1471ada6225a8126a9` |
| `src/round52_strips.py` | `5398dd850232201a25996f7929471bb4f09fa2885d94574cd85cda4fa752b4a9` |
| `src/round46_make3.py` | `257bbe1e1d41588f56a831fe1010ef26ce20e34e63cef791ed466aa4b8f59cf8` |
| `src/round46_make.py` | `2d78b71eb3345f7292bea3e0cd6858091e8c339f229467fb9abe43c83a7c300b` |
| `src/round51_proof.py` | `251af17a2481edaa66de3c42ac2896179aff333a6145ddeba625782e93267e5b` |
| `src/round48_books.py` | `2d30ae85dfd7bc5d18bc72801999e1690fd303372f57954d1c6f76f2a4c58857` |
| `src/round36_finder_text.py` | `124481622222f3d0605add0dbcbca742109f65d31be8961683e7833a214b5044` |
| `src/round34_core.py` | `1907fffad1ffb0b59bd27b2e94906b917092816666472780af2f78c1086d6784` |
| `src/round38_run.py` | `3197e19574c6e9d4ca0ec70ce1ad649ccb5f9a684976ef8e702c3f592cfbe839` |
| `src/round38_second.py` | `327a62534a0d2d88ca00b73aa91106b971a24ab115fed66cbeef4c045a959bea` |
| `src/round38_core.py` | `fe98b55c1d18c9fe143cb5271544bc6c13e41ba57219dc624f8474bbe69ba8ba` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `ZL3b`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copies: [Zandbergen and Landini, and Takahashi](https://www.voynich.nu/transcr.html).
- The steps before this one: [Round 52](ROUND52-PLAN.md) and the [review of Round 51](ROUND51-REVIEW.md).
