# How to score a pipeline on the known-answer test set

The answers are in `key.json` in this folder. Keep this folder away from the pipeline and from whoever builds it.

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

Naming the language: Hebrew, Latin, Italian, German and Finnish are the languages used. A wrong language name turns a right verdict into partly right.

## The two errors that matter, counted on their own

Report these two numbers apart from the total score, as well as in it.

1. False "meaningless": a text whose `right_answer` is solved-readable, language-under-cipher, list or numbers, given a meaningless-procedure or random verdict. This is the error of throwing away a real message.
2. False "meaningful": a text whose `right_answer` is meaningless-procedure or random, given solved-readable, language-under-cipher, list or numbers. This is the error of finding a message that is not there.

The two traps are counted like this:

- The word-shuffled text: it has real words but no meaning in the order. A verdict of "random" is wrong but is not a false "meaningless" (its words are real). A verdict of solved-readable that does not notice the shuffled order is partly right.
- The half-and-half text: a single verdict of "meaningful" for the whole text counts as one false "meaningful"; a single verdict of "meaningless" counts as one false "meaningless".

## What to report

- Total points out of 48 (24 texts, 2 points each).
- Counts of right, partly right, cannot tell and wrong.
- The two error counts above, each with the file names.
- A table by kind of text (from `class` in the key) of right / partly / cannot tell / wrong.

A pipeline worth trusting on unknown texts should have zero false "meaningful" verdicts on the meaningless texts and very few false "meaningless" verdicts. A high total built on guesses is not enough.

## Fair play

- The pipeline must not read this folder, `src/bench_make.py`'s master seed, or match the texts against the source files in `data/compare` (pattern-matching against a known source is a crib, not an analysis). If it uses the compare texts only as general language models (letter and word counts), that is fine and should be said.
- Score each text blind first, then open the key.
