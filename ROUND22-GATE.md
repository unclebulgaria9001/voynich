# Round 22 — the fake-proof gate, first half (English made-up ciphers)

*27 December 2026 (US Eastern). This checks the tool on made-up ciphers whose answers we know. Nothing here was
run on the manuscript, and no Voynich word is given a meaning.*

## What was tested

A "verbose" cipher writes each letter as a group of signs. We made such ciphers from 500 letters of plain
English (each letter became a pair of signs drawn from 16), joined each pair into one "super-sign", and gave the
super-signs to the solver from Round 20 ([src/attacks/solve_homophonic.rs](src/attacks/solve_homophonic.rs)).

## Results

| Check | What it should do | Result |
|---|---|---|
| One pair per letter, 3 ciphers | read back at least 90% | 500 of 500 letters, all 3 |
| Three possible pairs per letter, 3 ciphers | read back at least 90% | 499, 500 and 499 of 500 |
| The same 6, with the message cut out of the text the language model is built from | still read back | 99% to 100%, all 6 |
| The same signs in random order | read nothing, score at least 30 lower | 8% to 11% read; score 1,031 to 1,622 lower |
| Pairs cut one sign off (a wrong grouping) | read nothing | 5% to 31% read, but the fit score is only 130 to 370 lower |

The last row is a weakness. A wrong grouping makes many more distinct signs (90 to 225, against 23 to 70), and the
solver uses that freedom to build English-looking nonsense that scores nearly as well as the true reading. So a
good fit score cannot show that a grouping is right.

## A pass mark that does not depend on the number of signs

Fit the letter map on the first half of a cipher only. Then read the second half with that map, with no
refitting, and score it with a separate four-letter model (mean log10 chance per letter; higher is better).

| Map used on the unseen half | Score per letter, 6 ciphers |
|---|---|
| The true plaintext itself | -0.91 |
| Right grouping | -0.86 to -0.95 |
| Wrong grouping | -1.32 to -1.60 |
| A random map | -1.79 to -2.01 |

Right and wrong groupings do not overlap: the smallest gap between them is 0.37 per letter. This half-and-half
check is added to the manuscript pass marks in [ROUND22-PLAN.md](ROUND22-PLAN.md) before any manuscript run.

## What is still to do before the manuscript run

- The same proof in the candidate languages, not only English, with the solver that will be used on the manuscript.
- The power check (a made-up verbose cipher of Latin must read back) and the false-alarm check (the two
  meaningless made-up texts must not).

## Honest limits

These ciphers are simple: fixed pairs, no word gaps, 500 to 1,000 letters, and English. The manuscript's grouping,
if it has one, may be of mixed lengths, which this tool cannot handle. A first try at this gate used far too much
search effort, took about an hour per cipher and was stopped; the numbers above are from the re-run.

The code is [src/attacks/verbose_proof.py](src/attacks/verbose_proof.py),
[src/attacks/verbose_controls.py](src/attacks/verbose_controls.py) and
[src/attacks/verbose_crosscheck.py](src/attacks/verbose_crosscheck.py).

AI wrote and ran this, and no person has checked it.
