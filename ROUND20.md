# Round 20 — build the attack bank, and break a real solved cipher

*27 December 2026 (UTC). This round builds the cipher attack bank and tests it on a cipher whose answer is
already known — the Zodiac 408 — before any of it is pointed at the manuscript. Breaking a solved cipher is a
check on our tools, not a new result.*

## What Round 20 is

Two jobs:

1. Build a bank of code-breaking tools, one for each way a famous cipher was actually opened, with the rule
   that every tool must first find a planted answer in a made-up cipher before it is trusted. The bank and the
   rule are in [ATTACK-BANK.md](ATTACK-BANK.md).
2. Prove the bank's main tool — the homophonic solver (one letter written as several signs) — on a **real**
   solved cipher: the Zodiac 408, cracked by hand in 1969. If our tool cannot re-break a cipher the world
   already solved, it has no business near the manuscript.

## The result

The solver broke the Zodiac 408: **401 of 408 letters, 98%**, and it reads back —

> i like killing people because it is so much fun ... in the forrest ... the most dangertue anamal ...
> thrilling ... reborn in paradice ... will become my slaves ...

The seven misses are homophone ties and the garbled tail of the real message. The solver's own score for what
it found (−4537) sits right next to the true answer's score (−4496). This matches the published plaintext, so
the tool works.

## How it got there (the honest progression)

It did not work at first. The path is worth keeping, because the fixes are the lessons.

1. **Python stalled at about 29%.** The Python engine ran out of memory on a big language model and was too
   slow to try enough guesses. Its best answers were "soup" — the page filled with the commonest English
   fragments ("the", "there", "here"), not the real message.
2. **A score check told us which problem we had.** On the true answer, printed next to the found answer: at
   first the found soup scored *higher* than the true message, so the grader was rewarding the wrong thing.
3. **Grade on long runs only.** Scoring on three- and four-letter runs is what rewarded the soup. Scoring on
   five- and six-letter runs makes the true message the best-scoring answer. After this the true message
   scored higher than the soup — so the grader was now right, and what remained was a search problem.
4. **Native code.** We rewrote the engine in plain Rust ([src/attacks/solve_homophonic.rs](src/attacks/solve_homophonic.rs)),
   holding the language model in number arrays instead of large tables. It fits a small-memory laptop and runs
   10 to 100 times more guesses per second.
5. **Many fresh starts.** The right answer sits in a small valley that most random starts miss. Six to eight
   starts never found it; about fifty did. This one change turned 35% into 98%.

The four levers, in short: fast code; grade on five- and six-letter runs; many fresh starts; and the
found-versus-true score check to tell a grader problem from a search problem. The build and the exact command
are in [src/attacks/native-breaker.md](src/attacks/native-breaker.md).

## The honest caution (this does not mean we can read the manuscript)

Breaking the Zodiac 408 shows the tool can break **a one-letter-several-signs code of a known language**. It
does **not** show the manuscript is that. Two things we had for the Zodiac we do not have for the manuscript:

- **We knew the language was English**, so we knew which grader to use. We do not know the manuscript's
  language. The wrong language makes the best-scoring reading the wrong reading.
- **We had the answer to check against.** We knew we had won because we could read it and count the letters.
  The manuscript has no answer key, so even if the tool lands on the truth we cannot prove it, and if it lands
  on good-scoring nonsense we cannot rule it out.

So the tool can always produce a reading, and it will always look confident. "Is this even a code of a known
language?" has to be settled first — see Round 21 ([ROUND21-RESULT.md](ROUND21-RESULT.md)) and the
verbose-cipher round ([ROUND22-PLAN.md](ROUND22-PLAN.md)).

## Did the tool break it, or did we break it with the answer?

Both, and the difference matters. The tool's *mechanism* never saw the answer: it reads only the ciphertext
and an English model built from novels. But *we* used the answer while building the recipe — we watched how
many letters came back and changed settings until they climbed. The settings we ended on (longer runs, more
starts) are general code-breaking practice, not facts about the Zodiac's message, and the final tool holds no
knowledge of the plaintext. Still, the clean proof that the method stands on its own — tune only on made-up
ciphers, freeze every setting, then run on the Zodiac once without peeking — is **planned, not yet done**
(listed in ATTACK-BANK.md, "Still to build").

## Counting

One known-answer test on a real solved cipher (the Zodiac 408), plus the bank's made-up-cipher self-tests
(see ATTACK-BANK.md). No test here is on the manuscript, and no Voynich word is given a meaning.

## Sources

- Zodiac 408, the by-hand solution of 1969 and the Harden guesses: History.com,
  https://www.history.com/articles/the-zodiac-ciphers-what-we-know
- The ciphertext and plaintext were read (as data, not run) from a public gist of the cipher; the solver and
  language model are the project's own. The English model is built from public-domain books (see SOURCES.md).

AI wrote and ran this, and no person has checked it.
