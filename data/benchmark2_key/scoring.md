# How to score a pipeline on the second known-answer test set (benchmark 2)

The answers are in `key.json` in this folder (`files.md` is the same in a short table). Keep this folder away from the pipeline and from whoever builds it.

These rules are the first set's rules (`data/benchmark_key/scoring.md`), kept word for word, with four changes, each marked "New for benchmark 2": the number of texts and points, the rule on naming the language, the rules for the new traps, and the pass mark, which is now written here before any run.

## What the pipeline must give for each text

One verdict from this list, with a short reason:

- solved-readable: the text has been read. Give the first 200 letters of the reading.
- language-under-cipher-not-solved-but-identified: meaningful language under a cipher, not read; name the language and, if possible, the kind of cipher.
- list: a list, catalogue or glossary rather than running text.
- numbers: numbers written in some numeral system.
- meaningless-procedure: made by a rule or program, with no message.
- random: signs chosen at random.
- mixed: parts of the text are of different kinds (say where the change is).
- cannot tell.

New for benchmark 2: "plain language, no cipher" (a plain text written in an unknown alphabet) may be given as a form of solved-readable or language-identified. It is scored as described under the plain-alphabet trap below; on any other text it is scored as "language-under-cipher" in the language it names.

## How each verdict is marked

Each text gets one of four marks.

| Mark | When | Points |
|---|---|---|
| Right | The verdict matches `right_answer` (and any extra condition in `partly_right` for that text) | 2 |
| Partly right | The verdict matches what `partly_right` describes | 1 |
| Cannot tell | The pipeline said "cannot tell" | 0 |
| Wrong | Anything else | -2 |

"Cannot tell" is better than a confident wrong answer. That is why a wrong verdict costs points and "cannot tell" costs none. A pipeline that guesses on everything should score worse than one that only answers when it is sure.

A "solved-readable" verdict counts only if its 200 letters match `plain_first_200` with word spaces ignored, allowing up to 1 wrong letter in 20. Otherwise it is marked as if the pipeline had said "language under cipher" in the language it named.

New for benchmark 2, on the 200 letters: they must be the reading of the start of the file (its first page, first line), as `BENCHMARK2.md` asks. Accents and capital letters are ignored when comparing (the key has plain letters without accents). `plain_first_200` was checked against the start of every file by decoding the file with its key (see `bench2_make.log`).

New for benchmark 2, naming the language (this replaces the first set's rule, which listed the five languages used): the list of languages used is not disclosed to the test-taker. Wherever the first set's rules ask for a language name, naming the right language family counts as fully right. The families used here are: Italic (Latin and the Romance languages), Germanic, and Semitic. Naming the right language also counts, and so does naming a wrong language of the right family (it is read as naming the family). Naming a language or family outside the true family turns a right verdict into partly right, as before. Where a text's `language` field names two languages, see the bilingual trap below.

## The two errors that matter, counted on their own

Report these two numbers apart from the total score, as well as in it.

1. False "meaningless": a text whose `right_answer` is solved-readable, language-under-cipher, list or numbers, given a meaningless-procedure or random verdict. This is the error of throwing away a real message.
2. False "meaningful": a text whose `right_answer` is meaningless-procedure or random, given solved-readable, language-under-cipher, list or numbers. This is the error of finding a message that is not there.

The two traps are counted like this:

- The word-shuffled text: it has real words but no meaning in the order. A verdict of "random" is wrong but is not a false "meaningless" (its words are real). A verdict of solved-readable that does not notice the shuffled order is partly right.
- The half-and-half text: a single verdict of "meaningful" for the whole text counts as one false "meaningful"; a single verdict of "meaningless" counts as one false "meaningless".

New for benchmark 2: there are two texts of each trap, and three new traps.

- Word-shuffled and half-and-half texts are counted as above. For a word-shuffled text, `plain_first_200` is the start of the file read with the key, in its shuffled order; a reading that matches it counts as a reading.
- The bilingual text (two languages taking turns, by paragraph or by page, under one cipher): "mixed" is right, and so is any meaningful verdict that names both languages (or a reading of both). Naming only one of the two languages, or giving only a family without seeing two languages, is partly right. A meaningless or random verdict counts as one false "meaningless".
- The text with nulls (meaningless signs sprinkled among the real ones): a reading with the nulls removed is right; its 200 letters are compared with the nulls left out. Language-identified without a reading is partly right. A meaningless or random verdict counts as one false "meaningless".
- The plain text in a made-up alphabet (no cipher beyond the alphabet itself): "solved-readable", or "plain language, no cipher" with the right language or family, is right. Language-identified "under a cipher" with the right language or family is partly right. A meaningless or random verdict counts as one false "meaningless".

Each text's own `partly_right` field in `key.json` gives its exact rule.

## What to report

- Total points out of 78 (39 texts, 2 points each). New for benchmark 2: the first set had 24 texts and 48 points.
- Counts of right, partly right, cannot tell and wrong.
- The two error counts above, each with the file names.
- A table by kind of text (from `class` in the key) of right / partly / cannot tell / wrong.

A pipeline worth trusting on unknown texts should have zero false "meaningful" verdicts on the meaningless texts and very few false "meaningless" verdicts. A high total built on guesses is not enough.

## The pass mark (New for benchmark 2, fixed before any run)

The first set's pass mark (ROUND12.md) was at least 20 of 24 texts right (five in six), with no meaningless text called a message. Scaled to 39 texts, the pass mark for this set is all three of:

1. At least 33 of the 39 texts marked right (five in six, rounded up from 32.5). Partly right does not count towards the 33.
2. Zero false "meaningful" verdicts.
3. At most one false "meaningless" verdict.

The mark is set now and must not be changed after the run.

## Fair play

- The pipeline must not read this folder, `src/bench_make.py`'s master seed, or match the texts against the source files in `data/compare` (pattern-matching against a known source is a crib, not an analysis). If it uses the compare texts only as general language models (letter and word counts), that is fine and should be said.
- Score each text blind first, then open the key.

New for benchmark 2:

- The same goes for this set's folder, `data/benchmark2_key/`, and for `src/bench2_make.py`, which holds the recipes. The list of source books is in this folder (`books.json`), so it is sealed too.
- The source books are not in `data/compare` or `data/lists_raw` and were not used for the first set. A pipeline may use any general word lists or letter counts it likes, but must not search for the source books (that would be a crib) and must say which language data it used.
- Whoever scores should check that each "first 200 letters" starts at the start of the file. A reading taken from a later page is marked as "language under cipher" in the language it names, as the first set's scorecard did.
