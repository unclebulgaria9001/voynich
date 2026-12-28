# Round 22 — the verbose-cipher run: the result

*Run once on 27 December 2026 (US Eastern; 28 December, 02:56 to 03:06 UTC), by the plan in
[ROUND22-PLAN.md](ROUND22-PLAN.md), which was published first (commit 1b1515b). No decoded text was printed or
kept, and no Voynich word is given a meaning.*

## The answer

The result is **"cannot tell"**.

Many manuscript runs reached the pass mark of 0.5, but so did the controls that have no meaning. By the plan's
fixed rule that is "cannot tell", not a lead. The honest reading is plainer than that: **the pass mark does not
work on text like this**, so this run tells us nothing about whether the manuscript is a verbose cipher.

## What was run

The idea tested: each letter is written as a fixed group of signs. For each of five ways to group the signs and
each of nine languages, a letter map was fitted on the first 1,500 groups and the next 1,500 were read with it.
The score runs from 0 (a random map) to 1 (real text of that language). Pass mark 0.5.

- 90 runs on the book (Currier A and B, 5 groupings, 9 languages).
- 45 control runs in Latin, Italian and German on three texts that cannot hold a hidden message in these
  languages: a text made by a published copy-and-change method, a chain mimic of Currier A, and Currier A with
  its words in random order.

## The numbers

| | Runs at 0.5 or more | Highest score |
|---|---|---|
| Manuscript, all 9 languages | 57 of 90 | 0.88 (Arabic) |
| Manuscript, without Arabic (which failed the gate) | 47 of 80 | 0.83 (Hebrew) |
| Controls with no meaning | 9 of 45 | 0.59 |

Three things show the passes are not readings:

1. **The controls pass too.** Currier A with its words shuffled scores 0.59 in Latin with pairs from the word
   start; the real Currier A scores 0.59 on the same run. Shuffling the words destroys any sentence, so that
   score cannot come from one.
2. **The manuscript "passes" in nearly every language at once**: Hebrew in 9 of 10 runs, French 8, Finnish 8,
   Latin 6, Greek 6, Czech 5, German 4, Italian 1. A text cannot be a cipher of all of these.
3. **The scores follow the language, not the grouping.** Languages written with few vowels (Hebrew, Arabic) score
   highest everywhere, on the manuscript and in the gate's wrong-grouping check.

Latin, Italian and German side by side (score for Currier A, Currier B, then the three controls: shuffled words,
chain mimic, copy-and-change fake):

| Grouping | Latin | Italian | German |
|---|---|---|---|
| Pairs from word start | 0.59, 0.61 / 0.59, 0.55, 0.51 | 0.37, 0.44 / 0.39, 0.37, 0.37 | 0.51, 0.64 / 0.53, 0.41, 0.50 |
| Pairs from word end | 0.62, 0.58 / 0.56, 0.58, 0.47 | 0.39, 0.51 / 0.41, 0.32, 0.39 | 0.60, 0.57 / 0.50, 0.43, 0.46 |
| Pairs across words, start 0 | 0.45, 0.53 / 0.37, 0.40, 0.37 | 0.21, 0.31 / 0.26, 0.26, 0.23 | 0.34, 0.45 / 0.36, 0.43, 0.34 |
| Pairs across words, start 1 | 0.45, 0.56 / 0.44, 0.43, 0.40 | 0.19, 0.32 / 0.22, 0.24, 0.21 | 0.34, 0.46 / 0.35, 0.34, 0.38 |
| Threes from word start | 0.42, 0.48 / 0.39, 0.38, 0.53 | 0.26, 0.37 / 0.30, 0.23, 0.43 | 0.32, 0.32 / 0.26, 0.27, 0.34 |

Currier B is a little above the controls in most rows (by about 0.02 to 0.16), but the controls were all built
from or compared with Currier A, so that gap has no fair yardstick and we draw nothing from it.

## Why the pass mark failed

The gate ([ROUND22-GATE.md](ROUND22-GATE.md)) checked wrong groupings only on made-up ciphers whose signs had no
word structure. The manuscript, and anything that copies its habits, has very regular words: the same few sign
groups come back in the same places. A map fitted on one half then carries over to the other half simply because
the same groups repeat, and the solver has pointed them at common letter runs. That raises the score with no
language behind it. The gate did not test for this. The controls in the run did, which is what they are for.

## What we take from it

- Nothing was learned about the manuscript's meaning. The fixed-group idea is neither supported nor ruled out.
- The next pass mark must be a margin over the manuscript's own word-shuffled copy (and over the meaningless
  fakes), run the same way, not a fixed number. On this run the real Currier A does not beat its shuffled copy.
- The gate for the next tool must include a made-up text with word structure and no meaning.
- Tools for groups of mixed length are being built and proved on made-up ciphers
  ([ATTACK-BANK.md](ATTACK-BANK.md)).

## Counting

90 counted runs on the book, 0 leads. The 45 control runs and the gate's made-up ciphers are not tests on the
book. The floor in [TESTS-LEDGER.md](TESTS-LEDGER.md) rises by 90.

The code is [src/attacks/verbose_ms.py](src/attacks/verbose_ms.py) and
[src/attacks/verbose_lang.py](src/attacks/verbose_lang.py). The full list of 135 scores is in
[results/round22_run.txt](results/round22_run.txt).

AI wrote and ran this, and no person has checked it.
