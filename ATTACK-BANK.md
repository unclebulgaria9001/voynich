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
| Zodiac 340 (2020 team) | Searched the read-order (transposition) first, then a homophonic solver (AZdecrypt, simulated annealing) | read-order search (`transpose.py`) + the homophonic solver | solver built; read-order planned |
| Copiale (Knight and others) | Guessed the language, treated the roman letters as do-nothing nulls, fit a homophonic map by computer | null finder (`nulls.py`) + the homophonic solver | solver built; null finder planned |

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
