# Round 50: does a message hide along a path?

Status: published
Plan id: ROUND50
Seed: 20261250

*Written 29 December 2026, after a trial on made-up books and before these figures were worked out for the book. AI wrote this, and no person has checked it.*

## The question

[Round 55](ROUND55-RESULT.md) left places where a message could still hide. Here we read the book along four of those paths, and ask if there is more order there than writing with no message would have:

- **every other word**, with nonsense between
- **down the columns**: the first words of the lines, then the second words, and so on
- **the first word of each line**
- **the choice of `k` or `t`** in words that have one of them

A fifth measure, **bursts**, asks if ordinary word order comes in clumps. It is there for the plain kinds of message.

## The rule, fixed now

Each path has a mark. It is the highest figure of 440 made-up books with no message, or their middle plus three and a half spreads if that is higher.

| Path | Mark |
|---|---|
| Every other word | 0.0538 |
| Down the columns | 0.0538 |
| First word of each line | 0.0431 |
| Bursts | 0.0855 |
| `k` or `t` | 0.0019 |

| What both typed copies show | It says |
|---|---|
| At or under the mark | **nothing** on that path |
| Over the mark | **lead** on that path |
| They differ, or there is too little text on the path | **cannot tell** |

**A kind of message is "ruled out"** if a path that catches it says nothing, and no path that catches it says lead.

## What the words mean here

- **"Ruled out" is narrow.** It means a code with one code word for each word (or one choice of `k` or `t` for each step), along this path, through the whole book, hidden the way our made-up books hide it. For the plain kinds it means the kind named in the table.
- **"Lead" is not "a message".** It means more order on this path than in any of our books with no message.
- **A lead for `k` or `t` would be weak.** A writer who takes over the `k` or `t` of the word before goes over the mark with no message (2 of 2 small tries at 12 in 100 words).

## The trial

| Made-up books, all new but one group | Books | Caught, or false alarm |
|---|---|---|
| No message, our writer | 60 | 0 |
| No message, our writer with an odd habit | 100 | 0 |
| No message, eight other methods (the same books as before, copied and split anew) | 100 | 0 |
| Message in every other word | 60 | 58 |
| Message down the columns | 60 | 60 |
| Message in the first word of each line | 60 | 57 |
| Message in the choice of `k` or `t` | 60 | 54, just enough |
| Eight plain kinds | 40 each | 37 to 40, by the best measure |

**The finder failed its first check:** 7 of 60 books with an odd habit were false alarms, and 6 were allowed. We dropped one measure and set the marks from all 440 books. The new rule was public (commit `e10091c`) before the books in this table were made. All figures: `results/round50/`.

## Limits

- **It misses looser hiding.** In a small try on two books each, it missed: two code words for each word, or often a new code word, in every other word; every third word; every other word in half of the book only; two code words in line starts; columns counted from the line end; `k` or `t` in every other such word.
- **Some places stay open whatever comes out:** a message in half, a quarter or a tenth of the book, a whole word for each letter, the loosest word codes, small languages of 300 words, rare words only, and signs with the spaces ignored.
- A message that is scrambled first leaves no order to find.
- The hidden texts are 27 old texts, mostly European.
- The first words of lines give few pairs, so that figure is the noisiest.
- We have seen other figures of this book, but not these. The two copies are two typings of one book, not two pieces of evidence.
- Only paragraph text is used. The 4 sealed leaves (8, 48, 49 and 51) are left out.

## The run

`python -I src/round50_run.py --first-copy-once` reads `ZL3b` through `src/book.py`. Then `--second-copy-once` reads `IT2a` under [the second plan](ROUND50-SECOND-COPY-PLAN.md) and gives the verdicts. No figure is shown before both are done, and no word is stored.
Together they add 5 tests to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round50.py`. An AI model that did not build the finder read it before the run and found no mistake that would flip a verdict; its fixes are in.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round50_run.py` | `e2edbb467cc783e41ab15cf3e78d8ecadb75d5cc4a5ae04f08cceda8c637072d` |
| `src/round50_paths.py` | `94a32dda435cd743f381932ad59d14cee63cd5c2fc478e16eaa398ec507cd24e` |
| `src/round50_trial.py` | `4d1cefb02e506f794a4398d45f9a2cde375bf620ceb4e3e73065cf9c5af22951` |
| `results/round50/first_check.json` | `63494b450a7b892ac1ffa4c7aa4a19b234bb2ec35fc55007f90e575770c2e696` |
| `results/round50/marks.json` | `3877505c9bb7cd34640626a0d38325d938ead337fcc34997af9eb552a3941472` |
| `results/round50/check.json` | `b0a381ca15e3bb0ec4e23ac412a444d759614ef3bdd300fde811da344c89ea96` |
| `results/round50/books.json` | `2766c07a94a6a67f7d4b71230c9a9be6374360368155966a213b573a77bebe29` |
| `src/round53_joined.py` | `9929a2d1b02183391935951f7f71ccf1031dddefa6ab0b75f372bd3b753fa969` |
| `src/round55_hide.py` | `d3d17e518651bb0f5679a5a3bd99f82f7348807651232c1136f2cccc05d8a75e` |
| `src/round55_fresh.py` | `2d52ccc4a4c7a9004b040db9a0d0e3b2d051abddcac3bbca428905c8f63d854d` |
| `src/round56_pairs.py` | `4410af11ef79bbc87c7e000d0d340861361479c84c960ae224a711114788fa50` |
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
| `src/book.py` | `78c2d4d6bd090fc89b642c65899ee94880978f78c57c48643fc5ab121ee89ce0` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `ZL3b`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copies: [Zandbergen and Landini, and Takahashi](https://www.voynich.nu/transcr.html).
- The steps before this one: [Round 55](ROUND55-RESULT.md) and [Round 56](ROUND56-RESULT.md).
