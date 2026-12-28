# The cipher attack bank

*Started 27 December 2026 (UTC). A growing set of code tools, one for each way a famous cipher was
actually broken, plus the rule that each tool must prove itself on a fake before it touches the real
book. Code lives in `src/attacks/`. This page is both the guide and the record.*

## Why this exists

We asked how the hard codes of the last hundred years were opened, and the same recipe came back every
time: find a spot where the hidden words are forced (names or labels), allow a realistic kind of code
(almost always one letter written as several signs), and let a computer grind through guesses, graded
by how much each guess looks like a real language. This bank turns that recipe into tools we can point
at the manuscript, one careful step at a time.

## The one rule

**A tool is not trusted until it has failed loudly on a fake and then found a planted answer.** We make
books whose answer we already know, throw the tool at them, and only let it near the real pages once it
recovers what we planted. This is the project's rule, and it is exactly what the Copiale team did:
they "confirmed that our computer attack does in fact work on a synthetic homophonic cipher before
applying it to the real text."

Alongside it, the project's usual rules still hold: publish the plan and the pass marks before any run
on real pages; wait the agreed time for comments; run once; the only verdicts are **lead**, **nothing**
or **cannot tell**; never give a word a meaning; never load a held-back leaf.

## Where each tool comes from

| Real cipher, how it broke | The move | Our tool | Built? |
|---|---|---|---|
| Egyptian hieroglyphs | Royal names ringed as cribs | crib placement (`crib.py`) | planned |
| Linear B (Ventris) | Guessed heading words were place names; built a grid of shared consonant/vowel before any sound was known | grid builder (`grid.py`) | planned |
| Zodiac 408 (Harden) | Guessed the text starts "I" and holds "kill" — a crib dragged through | crib placement (`crib.py`) | planned |
| Zodiac 340 (2020 team) | Searched the read-order (transposition) first, then a homophonic solver (AZdecrypt, simulated annealing) | read-order search (`transpose.py`) + the homophonic solver | solver built and proven (broke real Zodiac 408, 98%); read-order planned |
| Copiale (Knight and others) | Guessed the language, treated the roman letters as do-nothing nulls, fit a homophonic map by computer | null finder (`nulls.py`) + the homophonic solver | solver built and proven; null finder planned |

## What is in the bank now

- **`score.py`** — the graders. A character n-gram model says how much a string looks like a chosen
  language; a name-list grader counts how many names from a list turn up in a decoded string (the
  "cartouche" score). Trained on the project's own language corpora in `data/`.
- **`fakes.py`** — the known-answer maker. Turns a plain text into one of four codes (plain, homophonic,
  homophonic-with-nulls, transposed), and hands back the true key so a solver can be graded.
- **`solve_homophonic.py`** — the engine that broke Zodiac 340 and Copiale. Guesses which letter each
  sign stands for, scores the whole decoded text, and climbs to a better guess by greedy sweeps with
  many random restarts. Several signs may stand for one letter (that is what "homophonic" means). Word
  gaps are kept and never changed, because the manuscript shows word gaps too.
- **`solve_homophonic.rs`** — the fast version of the same engine, in plain Rust (no outside libraries).
  It holds the language model in number arrays instead of large Python tables, so it fits on a
  small-memory laptop and tries 10 to 100 times more guesses per second. This is the version that broke
  the real Zodiac 408. How to build and run: `src/attacks/native-breaker.md`.
- **`selftest.py`** — proves the engine on fakes.

### Proof so far (run `python -I src/attacks/selftest.py`)

Trained on Latin travel prose, a 500-letter held-out slice enciphered and then solved:

| Fake kind | Letters recovered | Reading |
|---|---|---|
| plain (one sign per letter) | 100% | the engine finds a plain code exactly |
| homophonic (one letter, several signs) | 81% | it works on the Zodiac-340 / Copiale kind |
| homophonic + nulls | 47% | drops off — this is why a **null finder** is needed next |
| transposed (signs read in a scrambled order) | 5% | fails — this is why a **read-order search** is needed next |

The two failures are the point: they show, on known answers, exactly which tools the bank still needs,
before any of this goes near the real pages.

**And on a real solved cipher:** the fast engine broke the actual **Zodiac 408** on 27 December 2026
(UTC) — 98% of the letters, and it reads back ("i like killing people ..."). Zodiac 408 was cracked by
hand in 1969, so this is a known-answer test, not a new result. The English grader, five- and
six-letter-run scoring and fifty fresh starts did it. The lessons are in the next section.

## What breaking Zodiac 408 taught us

Four things made it work, and all four are worth keeping:

1. **Fast code, not slow code.** The Python engine ran out of memory and was too slow to try enough
   guesses. The Rust version (`src/attacks/solve_homophonic.rs`) holds the language model in plain number
   arrays and runs many more guesses in the same time. On a small-memory laptop this was the difference
   between stuck and solved.

2. **Grade on long runs of letters (five and six in a row), not short ones.** Graded on three- and
   four-letter runs, the computer cheated: it filled the page with the commonest English fragments
   ("the", "there", "here"), because that scored well, instead of the real message. Grading only on
   five- and six-letter runs makes the real message the best-scoring answer, so the search has something
   true to climb towards.

3. **Try many fresh starts.** The right answer sits in a small valley that most random starts miss. Six
   to eight starts never found it; about fifty did. Because the fast code is cheap to run, fifty starts
   costs little. This single change turned 35% into 98%.

4. **A way to tell which problem you have.** On a fake, where you know the answer, print the score of the
   reading the computer found next to the score of the true reading. Found score **higher** than the true
   one means the grader is wrong — it rewards the wrong thing, so fix the grader. Found score **lower**
   means the grader is fine and the search is too weak — give it more starts and more guesses. This one
   check saves hours.

### The honest caution (why this does not mean we can read the manuscript yet)

Breaking Zodiac 408 shows the engine can break **a one-letter-several-signs code of a known language**.
It does **not** show the manuscript is that. Two things we had for Zodiac we do **not** have for the
manuscript:

- **We knew the language was English**, so we knew which grader was the right one. We do not know the
  manuscript's language, so we do not know which grader to trust. The wrong language makes the
  best-scoring reading the wrong reading.
- **We had the answer to check against.** We knew we had won because we could read it and count the
  letters we got right. The manuscript has no answer key, so even if the engine lands on the truth we
  cannot prove it, and if it lands on good-scoring nonsense we cannot rule it out.

Because of the second point the engine can always produce a reading, and it will always look confident.
So "is this even a code of a known language?" must be settled first (see the `mystery-text-cipher-tests`
skill and the cipher-or-not work) before any reading is believed.

### Proving the engine on its own, without peeking (the frozen-blind test, planned)

While breaking Zodiac we used the known answer to tune the engine — we watched how many letters we were
getting right and changed settings until it climbed. That tuning is the part that does **not** carry over
to the manuscript, where there is no answer to tune against. To show the engine stands on its own: tune
it only on **fakes** (where knowing the answer is fair, because we made them), **freeze every setting**,
then run it on Zodiac 408 **once**, looking at the answer only at the very end. If the frozen engine
still breaks it, that is honest proof the method — not our answer-peeking — did the work. Not yet done.

## How to use it (the workflow)

1. **Pick a target.** Our best "name tags" are the labels: zodiac sign and month names, the star-wheel
   counts, the pharmacy-jar words, the plant labels. Our label tests so far ruled out only the simplest
   one-sign-per-letter code; the homophonic case is open.
2. **Pick the attacks** from the bank that fit, and the language(s) to grade against.
3. **Prove the whole chain on fakes** built to look like the target (right length, right label pattern),
   with pass marks fixed in advance: the power (how often it finds a planted answer) and the false-alarm
   rate (how often it "finds" one in a fake with nothing there).
4. **Publish the plan** with those marks, wait the agreed time, then **run once** on the real pages.
5. **Report** in verdict words only, with a separate recount, and count the test in the ledger.

## Still to build

- The **frozen-blind Zodiac test** — tune on fakes only, freeze, run on Zodiac 408 once without peeking
  (see the section above). The clean proof the method stands on its own.
- `crib.py` — crib placement and dragging (hieroglyphs, Linear B, Zodiac 408).
- `grid.py` — the consonant/vowel grid from word structure, using our own slot findings (front, middle,
  end), before any sound is guessed (Linear B).
- `nulls.py` — find and strip do-nothing signs; our tall opener sign is the first suspect (Copiale).
- `transpose.py` — search read-orders that make the text look more like a language (Zodiac 340).
- A real-page scorer tuned to the manuscript's own sign set, and a name-list builder for the labels.

## Sources

- Zodiac 340, 2020 solution: the solving team's paper, https://arxiv.org/abs/2403.17350v1 ; VT News,
  https://news.vt.edu/articles/2021/04/the-new-cryptographers.html
- Zodiac 408, the Harden guesses: History.com, https://www.history.com/articles/the-zodiac-ciphers-what-we-know
- Copiale cipher: the 2011 paper, https://aclanthology.org/www.mt-archive.info/10/BUCC-2011-Knight-2.pdf ;
  overview, https://en.wikipedia.org/wiki/Copiale_cipher
- Linear B and Ventris's grid and place names: Cambridge Classics,
  https://www.classics.cam.ac.uk/system/files/documents/process.pdf ;
  https://en.wikipedia.org/wiki/Linear_B
- Language corpora used by the graders are the project's own in `data/` (see their own notes for source).

AI wrote and ran this, and no person has checked it.
