# Round 59: could one sign stand for one letter, if we cut the signs another way?

Status: published
Plan id: ROUND59
Seed: 20261259

*Written 29 December 2026, after measuring old books and before these figures were worked out for the manuscript. AI wrote this, and no person has checked it.*

## The question

In a simple cipher each letter gets its own sign. It has long been known that the manuscript's signs are too easy to guess for that. But the answer hangs on what we call one sign. Is `ch` one sign, or two? Is `iin` one, or three? So we ask again, with the signs cut in five ways.

A first draft of this plan was changed before it was published. A second AI, working alone, counted all 46 old books again and got the same figures. But it found one-sign ciphers that broke the first rule. The biggest hole was signs that change shape at the start or end of a word, as medieval letters did. So there is now a second figure.

## What we count

- **Left**: how hard a sign is to guess when the sign before it is known, divided by how hard it is with nothing known. It is the part of the guessing that is still left. The words of a line are run together.
- **Left at its place**: the same, but both guesses also know where in its word the sign stands. Signs that take their own shape at the start or end of a word can't lower it. It needs the spaces to be real.

A low figure means that signs follow each other in fixed ways. Both hang only a little on how many different signs there are. So each way of cutting can be set beside old books.

## The five ways of cutting

| Name | What counts as one sign |
|---|---|
| every typed letter | each letter of the typed copy |
| benches whole | also `ch`, `sh`, `cth`, `ckh`, `cph`, `cfh` |
| benches and runs whole | also a run of `i` with the letter that closes it, and a run of `e` |
| and common pairs whole | also `qo`; `o` or `a` with `l`, `r`, `m`, `n` or a run of `i`; and `dy` or `yy` with any `e` before it |
| tall signs taken out of benches | as the third, but `cth` is `t` and `ch` |

## The old books

46 books in 14 languages, 14 of them Latin. Two are **real clerks' Latin of the 1100s to 1300s, with every shortening sign kept** (from [CREMMA Medii Aevi](https://github.com/HTR-United/cremma-medieval-lat), free of rights).

| How the book was written | Copies | Left | Left at its place |
|---|---|---|---|
| One sign for each letter, in 8 plain ways | 334 | 0.808 to 0.967 | 0.633 to 0.910 |
| of these, clerks' Latin as written | 2 | 0.875 and 0.881 | above 0.681 |
| Own shapes, or an empty sign, at the start or end of words | 184 | **0.598** to 0.879 | 0.633 to 0.926 |
| Letters of each word in alphabetical order | 46 | 0.683 to 0.816 | 0.639 to 0.745 |
| Two signs together for each letter | 92 | 0.621 to 0.696 | 0.629 to 0.721 |
| Three signs together for each letter | 46 | 0.517 to 0.582 | 0.540 to 0.616 |

The 8 plain ways are: as it is; without vowels; some letters sharing a sign; spare signs for the vowels; spare signs for all letters; one empty sign; several empty signs; and, for Latin, shortened by a simple rule.

**The first figure tells groups of signs from plain letters, but own shapes fool it. The second is not fooled by shapes, but it sees only strong cases.** So we use both.

## The rule, fixed now

| What a typed copy shows | It says |
|---|---|
| Left is **0.788** or more | **cannot tell**: a plain letter cipher stays possible with this cutting |
| Left is under 0.788 | **nothing, if signs keep their shape everywhere in a word** |
| The same, and left at its place is under **0.613** | **nothing**, also if signs change shape at the start or end of a word |

Latin is judged by itself too, with its own mark for the second figure: **0.661**.

"Nothing" is about the ways of writing in the table, on ordinary running text. It is not about every letter cipher. The marks are the lowest old book, less 0.02. The two typed copies are judged apart, and the weaker answer counts.

**"Cannot tell" is no sign of a message.** Gluing signs that often stand together lifts the figure of any text.

**How often the marks were wrong on a book they had not seen:** never for the first (334 copies). For the second, one short German recipe book fell under in all 4 copies, and one shortened Latin copy did under the Latin mark. Many copies come from the same books, so these are not 334 separate checks.

## What the no-message writer says beforehand

20 books by our no-message writer, cut in the same ways. This is the first forecast of Round 46.

| Cutting | Left | Left at its place |
|---|---|---|
| every typed letter | 0.61 to 0.67 | 0.57 to 0.62 |
| benches whole | 0.69 to 0.74 | 0.65 to 0.70 |
| benches and runs whole | 0.71 to 0.77 | 0.70 to 0.76 |
| and common pairs whole | 0.77 to 0.84 | 0.77 to 0.83 |
| tall signs taken out of benches | 0.71 to 0.77 | 0.70 to 0.76 |

So we expect "cannot tell" only for the common pairs, if at all.

## What this can not rule out

The outside check found these one-sign ciphers and texts below the mark. A verdict of "nothing" says nothing about them:

- two or three alphabets used in turn (down to 0.579; keys that repeat had their own test before)
- an empty sign after every letter, or after every vowel (0.617)
- very heavy shortening (0.734)
- text that repeats itself, such as a litany (0.506) or a list of 60 words (0.635)
- Latin mixed with another language (0.663) or full of Roman numerals (0.741)

Also:

- Other cuttings are possible. Five is not all of them.
- A group of signs for each letter is Round 63.
- The empty signs, spare signs and shortening are our own simple versions.
- Published work gives the manuscript's figures for the first way of cutting, so that verdict is no surprise. We have not worked out the others.
- The two copies are two typings of one book. Only paragraph text is used. The 4 sealed leaves (8, 48, 49 and 51) are left out. The other pages have all been used by earlier rounds.
- A word with an unreadable or rare sign is left out, and breaks its line in two. An unsure space counts as a space. The second copy lacks the big fold-out.

## The run

`python -I src/round59_run.py --first-copy-once` reads `ZL3b` through `src/book.py`. Then `--second-copy-once` reads `IT2a` under [the second plan](ROUND59-SECOND-COPY-PLAN.md) and gives the verdicts. No figure is shown before both are done, and no word is stored.
Together they add 10 tests (5 cuttings, each also for Latin) and 20 reported figures to the [ledger](TESTS-LEDGER.md). Self-checks: `tests/test_round59.py`. Every old-book figure is in `results/round59/books.json`.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round59_run.py` | `cd5b1dae3869015b2a1b27319470eae99dfd8d5d9ad1d5197f65c266dc1c2e88` |
| `src/round59_letters.py` | `e79b0017cfa0f46bc7786ad7191b9c46c3056bc7dec847a509f1e36c5fdf630a` |
| `results/round59/books.json` | `e319f87f5c3c2ae9e377171766bb2bf173ea08550ac361f26e9c4544e37967fc` |
| `results/round59/marks.json` | `a7bfc92fe9a0a67cd2e8d6c06d4a769ca356962b7537194eec47ea5f8619d55d` |
| `results/round59/forecast.json` | `5e66956e307023bac551e42218007808e870d07b4bc1f0c03e605246b597216b` |
| `src/round34_core.py` | `1907fffad1ffb0b59bd27b2e94906b917092816666472780af2f78c1086d6784` |
| `src/round38_proof.py` | `4148c1fdf5e4958e5fcabaa09323b96fd4dbe4e1918567981fd457af8a3cbb01` |
| `src/round38_run.py` | `3197e19574c6e9d4ca0ec70ce1ad649ccb5f9a684976ef8e702c3f592cfbe839` |
| `src/round38_second.py` | `327a62534a0d2d88ca00b73aa91106b971a24ab115fed66cbeef4c045a959bea` |
| `src/round38_core.py` | `fe98b55c1d18c9fe143cb5271544bc6c13e41ba57219dc624f8474bbe69ba8ba` |
| `src/book.py` | `78c2d4d6bd090fc89b642c65899ee94880978f78c57c48643fc5ab121ee89ce0` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| the typed copy `ZL3b` | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
