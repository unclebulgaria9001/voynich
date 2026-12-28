---
name: mystery-text-cipher-tests
description: Cheap classical-cipher checks on a mystery text that need no built texts - index of coincidence, a repeating key (period scan, repeats and their spacing), sign count against known alphabets and syllabaries, signs that spell one letter several ways, and a solver where one exists. Use after mystery-text-first-look gives "no early exit" and its pointers suggest a cipher, before any structure or fitting work.
---

# Mystery text: cipher tests

## Purpose

Rule classical ciphers in or out with tests that take minutes, before spending hours on structure or text-makers.
Every "no" here must come with proof that the test would have said "yes" (a planted cipher of the same kind).

## What you need

- `results/any_<name>.json` from the first look (its pointers), the explore half of the text.
- Planted controls: your own enciphered shelf text of the same length and shape, made with `src/controls.py`
  (`substitution`, `homophonic`, `verbose`) or a few lines of your own code for Vigenère, autokey, columnar
  transposition, Playfair.

## Steps

1. **Read the sign count** from the first look. About 20-35 signs: letter ciphers are possible. 36-100: compare with
   known syllabaries (Linear B has about 90 sound signs); letter ciphers are unlikely unless several signs spell one
   letter. Over 100: word signs; skip to `mystery-text-structure`.
2. **Repeating key.** A key that repeats every N signs shows as a peak in the index of coincidence (IoC) when the
   text is cut into N columns, and as repeats whose spacings share a factor (the Kasiski test).
   - Scan N = 2 to 120 signs, 2 to 40 words, and lines and pages, against a shuffle of the same text.
   - Template: `src/period_common.py` and `src/period_book.py` in the Voynich project (Voynich-specific loading;
     swap `load_half` for `any_loader.load(file, "explore")` and `glyphs` for `list`).
   - First plant a Vigenère cipher of a shelf text with a known period and make sure the scan finds it.
   - If a period is found, split the text into columns and run the first-look solver on each column.
3. **Several signs for one letter (homophonic).** Signs with similar neighbours and complementary counts. The
   first-look solver already allows several signs to one letter when there are more signs than letters; rerun it on
   a larger sample (`SOLVER_WORDS`) and more restarts if the pointer "partly read" appeared.
   - **Use the fast engine for this** (`src/attacks/solve_homophonic.rs`, built with `rustc -O`): it tries far more
     guesses and fits a small-memory laptop. It broke the real Zodiac 408 at 98%, so it is proven on a known answer.
   - **Four levers decide a homophonic solve** (learned on Zodiac 408 — details in `ATTACK-BANK.md`):
     fast code; grade on five- and six-letter runs only (three- and four-letter runs make it fill the page with
     common fragments like "the"/"there" instead of the real words); many fresh starts (about fifty, not six — the
     right answer sits in a small valley most starts miss); and the found-vs-true score check below.
   - **To tell a grader problem from a search problem:** on a planted fake, print the score of the reading the
     solver found next to the score of the true reading. Found score higher than true means the grader is wrong
     (fix the grader). Found score lower means the grader is fine and the search is too weak (more starts, more
     guesses).
4. **One letter written with several signs (verbose cipher).** Low h2 (the next sign is easy to guess), long words,
   signs that sit in fixed places in a word. Fit `controls.verbose` texts (1 to 3 signs a letter) to the same shape
   and compare the frozen measures. Template: `src/verbose_make.py`, `src/verbose_run.py`, and the power check
   `src/verbose_power_run.py` (do not run the full fit on a small computer).
5. **Transposition.** Letter counts match a language but words do not read: try columnar transposition with key
   lengths 2 to 20, scoring with the shelf letter triples (the same scoring as the first-look solver).
6. **Stateful ciphers** (Playfair, Bifid, autokey) are not covered by any script here. Say so in the write-up as
   "not tested", never "ruled out".

## Pass marks and stop conditions

- A cipher kind is **ruled out** only if its planted version was found at least 16 times in 20 at this length,
  and the text was not.
- **STOP with a verdict** if a solver reads the text back (50% of words in a word list, and 30 points above the
  same solver on shuffled signs): "<cipher kind>: reads back".
- Otherwise hand on: which cipher kinds are ruled out, which are not tested, and the pointers.

## What to write down

For each test: how many settings were tried (a row each in `TRIED.csv`), the planted-cipher result, the text's
result, the shuffle null.

## Common mistakes

- Saying "no repeating key" without having found a planted one.
- Forgetting that a key hidden under a later step (for example a verbose step) can hide a period from the scan.
- Treating "our version of this cipher does not fit" as "no cipher of this family fits". Say exactly what was built.
- Believing a homophonic reading because it scores well. The solver always produces a reading and it always looks
  confident. On a real text with no answer key you cannot tell a true reading from good-scoring nonsense, and the
  wrong language makes the best-scoring reading the wrong one. A reading counts only if it passes the STOP marks
  above (reads a word list back, well clear of the shuffled-sign null), not because it looks like words.
- Tuning the solver against the answer. Picking settings by watching how much of a known answer comes back is
  teaching to the test; it does not carry to a text with no answer. Tune on fakes, freeze, then run once.

## Ethics and safety

Respect each source's licence, keep the held-back part closed, report failures with their planted-control power,
no meanings for words, never say "solved".
