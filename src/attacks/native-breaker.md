# The native homophonic breaker

`solve_homophonic.rs` is the fast version of the homophonic engine. Plain Rust, no outside libraries.
It holds the language model in number arrays (a dense table for five-letter runs, a lookup for
six-letter runs) instead of large Python tables, so it fits on a small-memory laptop and tries far more
guesses per second than the Python engine.

## What it does

Reads a code as a list of sign numbers, grades each guessed reading with a language model built from
plain text, and climbs to a better reading by simulated annealing (many single-sign changes and
two-sign swaps), with a greedy tidy-up pass and many fresh starts. It keeps the best reading found.

## How to build and run

```
rustc -O -o solver2.exe solve_homophonic.rs
solver2.exe <corpus.txt> <cipher_ids.txt> <plain.txt> [iters] [restarts] [seed] [w6] [lam] [t0] [t1]
```

- `corpus.txt` — plain text in the language you are grading against (the model is built from it).
- `cipher_ids.txt` — the code, one line, sign numbers separated by spaces (0, 1, 2, ...).
- `plain.txt` — the known answer, used **only at the end** to print how many letters were recovered.
  For a real unknown text this is just a copy of the ciphertext placeholder; the score it prints is then
  meaningless and must be ignored.
- Defaults: 8,000,000 guesses a start, 12 starts, six-letter weight 1.0, letter-mix penalty 0.3,
  start/end temperature 150 / 0.5.

## The known-answer test it passed

On 27 December 2026 (UTC) it broke the real **Zodiac 408** cipher — a cipher solved by hand in 1969, used
here as a text whose answer we already know:

```
solver2.exe big_en.txt z408_cipher.txt z408_plain.txt 5000000 50 7 1.0 0.3 40 0.1
-> recovered 401/408 = 98%, reads back ("i like killing people ...")
```

The settings that mattered are written up in `../../ATTACK-BANK.md` under "What breaking Zodiac 408
taught us". The honest limits (unknown language, no answer key) are there too, and they are why a break
here does not yet mean the manuscript can be read.
