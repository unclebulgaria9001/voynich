# Round 51: do the two halves of the book have the same word map?

Status: published
Plan id: ROUND51
Seed: 20261251

*Written 29 December 2026, after a trial on made-up books and before any look at the book. AI wrote this, and no person has checked it.*

## The question

Take the 100 commonest words of the book. Draw a line between two words when they stand side by side more often than chance. That is a word map.

Now deal the pages out into two halves and draw a map of each. If the words mean something, a word should keep the same neighbours in both halves, so the maps should be alike. No word has to be read.

This test can look at a kind of message that [Round 48](ROUND48-RESULT.md) had to leave open: a word code that lists every word.

## The rule, fixed now

| | Verdict for the covered kinds |
|---|---|
| Both typed copies are under their mark | **nothing** |
| Anything else, or fewer than 400 pairs of common words in a half | **cannot tell** |

There is no "lead" in this round. One kind of writer with no message also gives halves that are alike.

## How the score is made

1. The pages are dealt in turn to two halves, inside each writing style.
2. Each half is cut to the same number of word pairs, drawn at random. A book with few pairs would score low by noise alone. The largest number in the table below that the book has is used.
3. For each pair of words we work out how far it lies from chance. "Chance" already knows how common each word is, and how often a word that ends in one sign stands before a word that starts with another.
4. The score says how alike the two maps are: 0 is not at all, 1 is the same. It is the mean of five draws.

**Step 3 matters.** In this book the last sign of a word goes with the first sign of the next. In a self-check with no message, that habit alone gave a score of 0.42. With step 3 it gave 0.00.

## The marks

Each mark is 0.8 of the lowest score of any covered book in the first 464 made-up books. Then 151 books that had never been scored were opened. The marks hold if at most 3 in 100 covered books fall under them.

| Pairs in each half | Mark | Covered books | Lowest of them | Books with no message under the mark | New covered books under the mark |
|---|---|---|---|---|---|
| 400 | 0.023 | 212 | 0.028 | 132 of 158 | 0 of 32 |
| 700 | 0.036 | 206 | 0.045 | 116 of 135 | 0 of 27 |
| 1000 | 0.065 | 163 | 0.081 | 90 of 102 | 0 of 18 |
| 1500 | 0.068 | 87 | 0.084 | 26 of 28 | 0 of 3 |

## The made-up books

Each book is shown at the largest number of pairs it has. 23 books had fewer than 400 pairs and are left out. The word codes with a listed number of words are written from 27 old texts in many languages.

| Kind of message | Books | Lowest | Highest | Under the mark | Covered |
|---|---|---|---|---|---|
| Word code: 1,000 words listed, 1 in 4 misspelt | 27 | 0.38 | 0.65 | 0 | yes |
| Word code: every word listed, one code word each | 27 | 0.32 | 0.67 | 0 | yes |
| Word code: 1,000 words listed, four code words each | 27 | 0.27 | 0.64 | 0 | yes |
| List over lines | 20 | 0.26 | 0.45 | 0 | yes |
| Word code: 1,000 listed, four code words each, 1 in 4 misspelt | 27 | 0.15 | 0.55 | 0 | yes |
| Message in filler, 100% | 20 | 0.14 | 0.37 | 0 | yes |
| Word code | 20 | 0.13 | 0.38 | 0 | yes |
| Syllables | 10 | 0.12 | 0.34 | 0 | yes |
| Word code: 300 listed, four code words each, half misspelt | 27 | 0.08 | 0.45 | 0 | yes |
| Sign groups, spaces real | 19 | 0.07 | 0.42 | 0 | yes |
| Sign groups, spaces ignored | 20 | 0.07 | 0.26 | 0 | yes |
| Many signs, copying clerk | 20 | 0.07 | 0.25 | 0 | no |
| Shortened | 7 | 0.03 | 0.17 | 0 | no |
| Message in filler, 50% | 20 | 0.01 | 0.40 | 2 | no |
| Odd order | 10 | 0.01 | 0.33 | 2 | no |
| Spelling choice, every 2 | 5 | 0.00 | 0.10 | 4 | no |
| Spelling choice, every 1 | 5 | 0.00 | 0.08 | 4 | no |
| Set places, a word for a letter | 4 | 0.00 | 0.24 | 2 | no |
| Message in filler, 25% | 14 | 0.00 | 0.14 | 10 | no |
| Spelling choice, every 4 | 10 | -0.00 | 0.14 | 7 | no |
| Set places, a word for a word | 6 | -0.01 | 0.05 | 5 | no |
| Message in filler, 10% | 10 | -0.01 | 0.03 | 8 | no |

| Kind of writer with no message | Books | Lowest | Highest | Under the mark |
|---|---|---|---|---|
| Fitting writer | 30 | 0.02 | 0.37 | 3 |
| Skribe | 30 | 0.01 | 0.08 | 29 |
| Far-run copier | 29 | -0.01 | 0.03 | 29 |
| Copy and change | 30 | -0.01 | 0.03 | 30 |
| Topic writer | 28 | -0.01 | 0.04 | 26 |
| Shuffled real book | 30 | -0.02 | 0.04 | 30 |
| Table writer | 30 | -0.02 | 0.07 | 27 |
| Line maker | 30 | -0.02 | 0.05 | 30 |

## What each answer would mean

- **Nothing:** if the book were one of the covered kinds, its two maps should have been alike, and they were not. That does not say there is no message at all.
- **Cannot tell:** the maps are alike enough to leave the covered kinds open. It would **not** be a sign of a message.

## Limits

- **Thin messages, messages in a choice of spelling, and set places can score as low as nonsense.** They are not covered.
- **A code that makes up new words as it goes** was not tried here ([LOOSE-CODE.md](LOOSE-CODE.md)).
- We saw the scores of the first books before we chose which kinds to call covered. Only the last set was new.
- We chose the numbers of pairs after seeing that too few made-up books had 2,000 or more.
- The manuscript has habits our made-up books lack. A habit that ties whole words together would push the score up, which can only lead to "cannot tell".
- The two copies are two typings of one book, not two pieces of evidence. The pages are not fresh: many tests have been run on them.
- Only paragraph text is used. The 4 sealed leaves (8, 48, 49 and 51) are left out. A word with an unreadable sign is a gap.

## The run

`python -I src/round51_run.py --first-copy-once` reads `ZL3b` through `src/book.py`. Then `--second-copy-once` reads `IT2a` under [the second plan](ROUND51-SECOND-COPY-PLAN.md) and gives the verdict. No figure is shown before both are done, and no word or map is stored.
Together they add 1 test to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round51.py`. The trial: `src/round51_trial.py`, with every score in `results/round51/trial.json`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round51_run.py` | `c454f6d3ed33cfdd3946a660192b42ed601f67e2305a69332f497ff468348e60` |
| `src/round51_trial.py` | `eab2c65455508b23517fbcbaf80b0b2d88c7bdafaf9793ec78d3b91ffb91bf8c` |
| `src/round51_signs.py` | `26477d41e63b31eb00cf5bf9c592466ee9d6045c5abb0a2bad7f8b8d75964a65` |
| `src/round51_proof.py` | `251af17a2481edaa66de3c42ac2896179aff333a6145ddeba625782e93267e5b` |
| `results/round51/marks.json` | `01b6e886ebcad1849819b03887f9d76dbffa0ca6efedcdc025b9aa337f1b67d9` |
| `results/round51/check.json` | `01c45332e72bb36f56415e826867b591b05ff7c485c15c53d5f004bdb7a8a772` |
| `results/round51/trial.json` | `581ede4685820c9a1ca0608a6632990acfa1d968e2d2953f3bfe1a25c59c674c` |
| `src/round48_books.py` | `2d30ae85dfd7bc5d18bc72801999e1690fd303372f57954d1c6f76f2a4c58857` |
| `src/round34_core.py` | `1907fffad1ffb0b59bd27b2e94906b917092816666472780af2f78c1086d6784` |
| `src/round38_run.py` | `3197e19574c6e9d4ca0ec70ce1ad649ccb5f9a684976ef8e702c3f592cfbe839` |
| `src/round38_second.py` | `327a62534a0d2d88ca00b73aa91106b971a24ab115fed66cbeef4c045a959bea` |
| `src/round38_core.py` | `fe98b55c1d18c9fe143cb5271544bc6c13e41ba57219dc624f8474bbe69ba8ba` |
| `src/round34_books.py` | `6ea475bb63b89c11a030399112f56de62dbdf9b5cdee3fdf6862638fb61f45e1` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `ZL3b`, the typed copy | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |

## Sources

- The typed copies: [Zandbergen and Landini, and Takahashi](https://www.voynich.nu/transcr.html).
- The old texts and the makers of made-up books are listed in [SOURCES.md](SOURCES.md).
- The idea of comparing word maps came from the user of this project.
