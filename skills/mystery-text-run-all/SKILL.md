---
name: mystery-text-run-all
description: Conduct a whole study of a new undeciphered or mystery text (the Rohonc Codex, Linear A, Rongorongo, a cipher, a made-up script) - run the other mystery-text skills in the best order, cheapest and most decisive first, and stop at the first decisive verdict. Use when someone points at a new mystery text and asks what kind of text it is.
---

# Mystery text: run it all

## Purpose

Take a new mystery text from intake to a clear verdict for the least time, money and held-back data. At each step,
run the test with the best chance of a decisive verdict for its cost, and stop at the first decisive verdict. Many
texts end at step 1 or 2.

## What you need

The text and its licence, the project scripts (`src/any_loader.py`, `src/any_first_look.py`, `src/measures.py`,
`src/controls.py`, `src/loader.py`, and `data/compare/`), Python 3.11 with numpy. Money only for steps 8 (panel,
blind reading), and only with the user's yes.

## The order

| Step | Skill | Typical cost | Verdicts that end the run | Hands to the next step | Held-back part? |
|---|---|---|---|---|---|
| 0. Intake: format, licence, size, set aside the held-back part, write predictions | `mystery-text-intake` | Free (an hour of care) | Licence forbids use; text too damaged to split into signs | Clean file, split file, plan, size class | Sets it aside, never reads it |
| 1. Random or near-random? | `mystery-text-first-look` | Seconds | **Random** | Order information | No |
| 2. Plain language, simple substitution (solve it), letters moved inside words | `mystery-text-first-look` | Seconds to a minute | **Plain language**; **substitution that reads back**; **transposition inside words** | Pointers: sign count, coincidence, h2, "partly read" | No |
| 3. Cheap cipher checks: coincidence, repeating key, repeats and spacing, sign count against alphabets and syllabaries, several signs per letter, transposition; a solver where one exists | `mystery-text-cipher-tests` | Minutes to an hour | **A classical cipher that reads back** | Cipher kinds ruled out (with planted-cipher power), kinds not tested | No |
| 4. Describe the structure, no fitting: word slots, line as a unit, line starts and ends, the tie across line breaks, place in line, near copies, page and section settings; check the key findings against images or a second transcription | `mystery-text-structure` | Minutes per test, a day in all | **Behaves like a natural language in an unread script** (go to 6 only) | The list of habits, with sizes | No (explore half, then check half) |
| Panel round (optional) | `mystery-text-panel-round` | A few dollars, an hour | None (opinions) | The next tests, ordered | No |
| 5. Kind of text against built texts: lists, verse, numbers, recipes, shortened writing, memory ciphers, many-spellings ciphers, ordered by what step 4 showed | `mystery-text-kind-of-text` | Hours per kind | **Behaves like a <kind>** (confirm once on the held-back part) | Kinds ruled out as built | Only to confirm a stop verdict |
| Panel round (optional) | `mystery-text-panel-round` | A few dollars | None | | No |
| 6. Cribs, only with pictures, labels or names; label gate first; always against wrong pairings | `mystery-text-cribs` | Minutes (gate) to hours | **Labels do not behave like names** (crib route closed); a reading that passes (one go on the held-back part) | | Only the one final go |
| 7. Text-maker: fit on the explore half, publish the guess, score on the check half, then once on the held-back part | `mystery-text-maker` | Hours to days | **A no-message maker can make this**, or **not explained by this maker** | Misses, for the write-up | **Yes, once** |
| 8. Blind reading (with step 7) and a panel round at the end | `mystery-text-blind-reading`, `mystery-text-panel-round` | A few dollars each | None (leads only) | Claims to count | No |
| Every step | `mystery-text-write-up` | | | A results page per test | |

Size rule from intake: under about 1,000 signs, run steps 0 to 3 only (and the label gate if there are labels);
the later steps have no power on so little text, and "too short to tell" is an honest verdict.

## Steps

1. Run `mystery-text-intake`. Write the plan with the order above, the marks, and a guess for each step.
2. Run `python -I src/any_first_look.py <file> --which explore`. If the verdict says STOP, check it a second way,
   write it up, and end.
3. Follow the table. After each step, write one line in the plan: verdict, what it hands on, next step.
4. At each decision point (after 4, after 5, after 7) decide whether a panel round is worth its cost.
5. End with a summary page: the verdict, the steps run and skipped (and why), every failure, every caveat.

## Why this order

- Cheap, decisive tests first: steps 1 and 2 take seconds and end the run for random filler, plain languages and
  simple substitutions. A solved text needs no held-back data: reading it back is its own proof.
- Description before fitting: step 4 costs little and decides which built texts in step 5 are worth making.
- The held-back part is spent last, once, by the step that needs it most (the text-maker), or to confirm a stop
  verdict from steps 5 or 6.
- Money (models) only at decision points, where a choice of next test is actually open.
- Every "no" carries a planted positive: a test that could not have said "yes" proves nothing.

Where the Voynich project's own order was wasteful, in hindsight:

- Its first big job (a fit of 15 kinds of fake with a pen-habit space rule, thousands of settings, hours of
  computer time) came before the cheap structure tests. The later finding that the line is a unit would have
  changed how it was built.
- Its step 2 (labelling texts by their nearest neighbours) could not pass for plain language: a simple substitution
  has the same measures as its plain text. That was foreseeable without running it.
- The planted-cipher power check came in round 7, after several "no cipher" results were already written.
- The check against the page images (is a finding the book's or the typist's?) came in round 10, after a
  text-maker had been built on that finding.
- The first blind reading asked 149 items before checking, on a small pilot, that readers could pass the
  qualifying task; they could not, so most of the run said nothing.
- Panel rounds came after nearly every step (eleven rounds); several proposed tests already run.
- Text-maker versions 3 and 4 did not beat version 2; a "stop after two versions without a gain" rule would have
  saved them.
- Kind-of-text tests (numbers, recipes) ran before the structure findings that pointed at lists and line-by-line
  texts first.

## Pass marks and stop conditions

Each step's skill holds its marks. The run stops at the first verdict in the "verdicts that end the run" column.
"No early exit" is never a verdict on its own; it means go on.

## What to write down

The plan with its dated guesses, `TRIED.csv`, a results page per test, a closing summary, and which steps were
skipped and why.

## Common mistakes

- Running everything because the scripts exist. Stop when a verdict is decisive.
- Opening the held-back part to "check quickly". It is spent once.
- Reporting "we ran 30 tests and 3 passed" without saying how many would pass by chance.

## Ethics and safety

Respect each source's licence; do not publish others' images or text without the right to; keep the held-back part
closed until its one use; report failures; name no people beyond cited authors; no meanings unless a reading passed
a wrong-pairing test; never say "solved".
