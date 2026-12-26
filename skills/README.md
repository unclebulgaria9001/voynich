# Mystery-text skills: the Voynich method, for any undeciphered text

These are Claude Code skills that take a new mystery text (a cipher, an unread script, a made-up script) through the
same rounds this project used on the Voynich manuscript, in a better order, and stop at the first clear verdict.

The first two skills run on any text today, and three smoke tests show the early stop works. **The later skills
are written instructions; most of their scripts are still tied to the Voynich transcription** and need adapting
(see "What is generic today").

## The skills

| Skill | What it does |
|---|---|
| `mystery-text-run-all` | The conductor: runs the others in order and stops at the first decisive verdict |
| `mystery-text-intake` | Puts the text in one format, records source and licence, sets aside a held-back part, writes the plan first |
| `mystery-text-first-look` | Quick exits (random, plain language, simple substitution solved, letters moved inside words), then the basic measures |
| `mystery-text-cipher-tests` | Cheap classical-cipher checks: coincidence, repeating key, sign count, several signs per letter, transposition |
| `mystery-text-structure` | Describes how the text is built: word slots, line as a unit, line edges, near copies, page settings |
| `mystery-text-kind-of-text` | Lists, verse, numbers, recipes, shortened writing and more, built in the text's own shape |
| `mystery-text-cribs` | Known words and picture labels, with a "do labels act like names?" gate and a wrong-pairing test |
| `mystery-text-maker` | A text-maker with no message: fit on one half, guess, score on the other, then once on the held-back part |
| `mystery-text-blind-reading` | Real against made text, re-lettered, read blind by several AI models; their claims are then counted |
| `mystery-text-panel-round` | One brainstorm round with a panel of AI models, only at decision points |
| `mystery-text-write-up` | Rules for every results page |

Changes from the proposed set, and why:

- The proposed "cipher tests" skill is split in two. Cheap classical checks that need no built texts
  (`mystery-text-cipher-tests`) belong early, before structure. Tests that build whole texts of a kind (numbers,
  lists, recipes, shortened writing, memory ciphers) are dearer and are best chosen from the structure findings, so
  they became `mystery-text-kind-of-text`, after structure.
- Cribs got their own skill (`mystery-text-cribs`). It is the only route that could give meaning, it needs its own
  guard (the wrong-pairing test), and it only applies when there are pictures, labels or names.

## How to install

1. Copy the folders in `skills\` into a project's `.claude\skills\` (for one project) or into `~/.claude/skills/`
   (for every project). Each folder holds one `SKILL.md`. Claude Code picks them up by name.
2. Copy the scripts the first two skills need into the project, keeping the same layout:
   `src\any_loader.py`, `src\any_first_look.py`, `src\measures.py`, `src\controls.py`, `src\loader.py` and the
   shelf texts `data\compare\*.train.txt`. Make an empty `results\` folder. You need Python 3.11 and numpy.
3. In Claude Code, say "run the mystery-text skills on `<file>`", or name one skill.

## A worked example: point it at a new text

Say you have a typed transcription of a short cipher, `zodiac.txt`, or a longer script such as the Rohonc Codex.

1. Intake. Put it in the plain format: one written line per line; `#page <name>` (or a blank line) between pages;
   words split on spaces. For a syllable transcription like `KU-RO`, use `--signs sep:-`. Record the source and
   licence. Then set aside the held-back part, once, before reading anything:

       python -I src/any_loader.py setaside data/mytext/rohonc.txt --share 0.2 --seed 11
       python -I src/any_loader.py describe data/mytext/rohonc.txt

2. Write the plan: the steps from the table below, a guess and a pass mark for each, dated.

3. First look, on the explore half:

       python -I src/any_first_look.py data/mytext/rohonc.txt --which explore

   It prints a verdict and writes `results/any_rohonc.json`. If it says STOP (random, plain language, a substitution
   that reads back, letters moved inside words), check it a second way and write it up. You are done.

4. If it says "no early exit", follow `mystery-text-run-all`: cipher tests, then structure, and so on.

## The order of the rounds, and when to stop

At each step, run the test with the best chance of a decisive verdict for its cost (time, money and held-back
data), and stop at the first decisive verdict.

| Step | Skill | Typical cost | Verdicts that end the run | Hands to the next step | Held-back part? |
|---|---|---|---|---|---|
| 0. Intake: format, licence, size, set aside the held-back part, predictions | intake | Free | Licence forbids use; signs cannot be told apart | Clean file, split, plan, size class | Sets it aside only |
| 1. Random or near-random? | first-look | Seconds | Random | Order information | No |
| 2. Plain language, simple substitution (solve it), letters moved inside words | first-look | Seconds to a minute | Plain language; substitution that reads back; transposition inside words | Pointers: sign count, coincidence, unsureness about the next sign, "partly read" | No |
| 3. Cheap cipher checks: coincidence, repeating key, repeats and spacing, sign count, several signs per letter, transposition | cipher-tests | Minutes to an hour | A classical cipher that reads back | Kinds ruled out (with planted-cipher power) and kinds not tested | No |
| 4. Structure, no fitting; key findings checked against images or a second transcription | structure | Minutes a test, a day in all | Behaves like a natural language in an unread script (go to step 6 only) | List of habits, with sizes | No (explore half, then check half) |
| Panel round, optional | panel-round | A few dollars | None | Next tests, ordered | No |
| 5. Kind of text against built texts, ordered by step 4 | kind-of-text | Hours a kind | Behaves like a list, numbers, verse ... (confirm once on the held-back part) | Kinds ruled out as built | Only to confirm a stop verdict |
| Panel round, optional | panel-round | A few dollars | None | | No |
| 6. Cribs, only with pictures, labels or names | cribs | Minutes (gate) to hours | Labels do not act like names; or a reading that passes (one final go) | | Only the one final go |
| 7. Text-maker | maker | Hours to days | A no-message maker can make this; or not explained | Misses | Yes, once |
| 8. Blind reading with step 7, panel round at the end | blind-reading, panel-round | A few dollars each | None (leads only) | Claims to count | No |

Texts under about 1,000 signs (the Dorabella cipher, a Zodiac cipher): steps 0 to 3 only, plus the label gate if
there are labels. "Too short to tell" is an honest verdict.

Why this order, in short:

- Steps 1 and 2 take seconds and end the run for random filler, plain languages and simple substitutions. A text
  that reads back needs no held-back data: reading it is its own proof.
- Describing the structure costs little and decides which built texts are worth making in step 5.
- The held-back part is spent last, once, by the step that needs it most.
- Money goes on AI models only at decision points.
- Every "no" carries a planted positive: a test that could not have said "yes" proves nothing.

Where the Voynich project's own order was wasteful, in hindsight:

- Its first big job (15 kinds of fake with a rule-made spacing, thousands of settings, hours of computer time)
  came before the cheap structure tests; the later finding that the line is a unit would have changed it.
- Its step 2 (labelling texts by their nearest neighbours) could not pass for plain language, because a simple
  substitution has exactly the same measures as its plain text. That was foreseeable without running it.
- The planted-cipher power check came in round 7, after "no cipher" results were already written.
- The check against the page images (the book's habit or the typist's?) came in round 10, after a text-maker had
  been built on that finding.
- The first blind reading asked 149 items before a small pilot showed whether readers could pass its qualifying
  task. They could not, so most of the run said nothing.
- Panel rounds came after nearly every step (eleven rounds); several proposed tests that had already been run.
- Text-maker versions 3 and 4 did not beat version 2.
- Number and recipe tests ran before the structure findings that pointed at lists and line-by-line texts first.

## What is generic today, and what still needs adapting

Generic, and tested on texts other than the Voynich manuscript:

- `src/any_loader.py`: reads any plain UTF-8 text (pages, lines, words, signs as characters, separated, or from a
  sign list; optional section, scribe, style, sheet and picture labels; picture-label lines). It returns the same
  `Page` and `Line` shapes as `src/loader.py`, with each sign coded as one character so the frozen measures count
  signs. It sets aside the held-back part and logs every request to open it or the check half.
- `src/any_first_look.py`: the four quick exits, the pointers and the ten frozen measures, on any text loaded that
  way. It imports `measures.py` and changes nothing in it.
- `src/measures.py` and `src/controls.py` were already generic (pages, lines, words in; numbers or made texts out).
- The skills' instructions, marks and rules.

Still tied to the Voynich transcription. Almost every later script loads pages with `loader.load()` or
`ideas_common.load_half()`, splits words with the Voynich sign rule (`glyphs`), and splits the book by its two
writing styles (Currier A and B). Many also name Voynich signs directly (`-ain`/`-aiin`, `ch`/`sh`, `k`/`t`, `p`/`f`,
`qo`, `y`).

| Scripts | Used by | What changing them takes |
|---|---|---|
| `period_common.py`, `period_book.py` | cipher-tests (repeating key) | Small: swap the loading for `any_loader.load`, signs for `list`. The scan itself is generic |
| `verbose_make.py`, `verbose_run.py`, `verbose_power_run.py` | cipher-tests, kind-of-text | Medium: the sign pool is drawn from Voynich signs; fitting is heavy |
| `tie.py`, `grid_run.py`, `linebreak_run.py` | structure (the tie, the line break) | Small to medium: loading, signs, and dropping the A/B split |
| `linestarts_*.py`, `opener_run.py`, `nearcopy_run.py`, `geometry_run.py`, `under_run.py`, `stacking_run.py`, `once_run.py` | structure (line edges, near copies) | Medium: loading, signs; some use paragraph and label kinds from the Voynich file format |
| `swap_run.py`, `pagetail_run.py`, `place_run.py`, `hands_run.py`, `sheets_run.py` | structure (page settings, place in line, scribes, sheets) | Large: built around named Voynich sign pairs. A generic version must first find candidate pairs (two forms that swap in otherwise equal words) on the explore half |
| `strokes_run.py`, `width_run.py`, `ink_run.py` | structure (checks against images) | Large: tied to Yale's page photographs and Voynich letter shapes |
| `numbers_*.py`, `recipes_*.py`, `lists_*.py`, `ideas_*.py` | kind-of-text | Medium: loading and the A/B layout; the built texts and their measures are mostly generic |
| `labelref_run.py` | cribs (label gate) | Medium: labels come from the Voynich file's label lines; `any_loader` gives `@label` lines as kind `L0` |
| `line_make*.py`, `line_run.py` | maker | Large: its parts are the Voynich habits; a new text needs its own parts from step 4 |
| `blind_*.py`, `read2_*.py` | blind-reading | Medium, and they call outside AI models: not included in these skills |
| Panel round tooling | panel-round | Not in this project's `src/`; the skill describes the process only |

## Smoke tests: does the early stop work?

The marks were fixed in `src/any_first_look.py` before any of these runs. Each text is 12,000 words cut 30 lines
to a page, with 20% held back (`src/any_smoke_make.py`); the runs used the open pages. Results are in
`results/any_*.json`, gathered in `results/any_smoke_summary.json` (`src/any_smoke_check.py`).

| Text | Expected | Verdict | The deciding numbers |
|---|---|---|---|
| (a) Plain Latin (Fabri's pilgrim journal, from `data/compare`) | Plain language | Plain language (Latin): stop | 82% of words found in the Latin word list (mark 50%) |
| (b) The same text, each letter swapped for another sign by one random key | Simple substitution | Substitution that reads back (Latin): stop | Solved text: 81% of words found; the same solver on shuffled signs: 0.7%. 25 of 26 signs put back right; the 26th never occurs in the 4,000 words the solver used (6 times in the whole text), so 99.99% of letters are right |
| (c) The same letters moved to random places (word lengths kept) | Random | Random or near-random: stop | Order information 0.0003 bits, against a mark of 0.148 (a quarter of the least ordered shelf language) |
| Extra: plain Latin from a different book (Linnaeus' 1753 plant catalogue) | Plain language | **No early exit (a miss)** | Only 23% of words found: a plant list, scored against a word list from one 1480s book. The solver reached 25% against a null of 0% |
| The open Voynich pages, first half, through `loader.load()` | No early exit | No early exit | Order information 1.57 bits (far from random); at most 2% of words found in any shelf language; best solver result 19% (Hebrew) against a null of 1.5%, under the mark; letters sorted: at most 8% |
| The same, Currier B only | No early exit | No early exit | Order 1.69 bits; at most 2% found; best solver 17% (German) against 5% |

Each run took 8 to 11 seconds, measures included.

What the extra test shows: the plain-language check is only as good as its word list, and the shelf has one book
per language. A real text in a known language with unusual words can pass through to later steps. After seeing
this, a pointer (never a verdict) was added: when 15% or more of words are found, the output says "partly read: try
a bigger word list of that language". The marks were not changed. For a new text, add a large general word list of
each likely language to the shelf before running.

What the Voynich run shows: the quick exits do not stop on it, as expected from this project's earlier results.
Its numbers on the first half of the open pages, for comparison with the project's own tables:

| Measure | All styles | Currier B |
|---|---|---|
| Unsureness about the next sign, in bits (M1) | 2.24 | 2.09 |
| The same on the five shelf languages | 2.99 to 3.48 | |
| The tie between neighbouring words, in bits (M3) | 0.19 | 0.26 |
| The tie across a line end, as a share of the tie (M4) | -0.08 | -0.02 |
| Share of different words seen once (M8) | 0.69 | 0.68 |
| Words one sign away from a recent word, above chance (M10) | 0.085 | 0.063 |

These agree with the project's earlier figures (the tie about 0.25 bits in Currier B, the tie stopping at the line
end, about 70% of words seen once).

How many tests: six first-look runs (four smoke texts, the Voynich first half twice), plus one repeat of (b) with
the same seed after a wording change in the verdict, which gave the same result.

## Known failures (26 December 2026)

The whole workflow was run blind on 24 texts with known answers and did not reach its pass mark: 10 of 24 right and 4
partly right (18 of 48 points). The scorecard, [BENCH-SCORE.md](../BENCH-SCORE.md), asks for five changes:

1. The skills need runnable checks for code books, verbose ciphers and repeating keys. Today they have none.
2. "Meaningless" must be harder to reach: a text of real words must not be called meaningless on word order alone.
3. A check for a text that changes kind part-way.
4. Word lists that do not come from the test books.
5. Run the test again after the fixes, on new texts, with the same pass mark.

The run's own notes, with each fault tied to a skill file and step, are in [BENCH-RUN.md](../BENCH-RUN.md). The skills
themselves have not been changed yet.

The fixed workflow ([SKILLS-FIX.md](../SKILLS-FIX.md), not yet put into these skill files) failed a second, fresh blind test of 39 texts too: 14 right, 21 of 78 points, no meaningless text called a message, three real texts called meaningless.
Repeating keys and code books improved; verbose ciphers are still not detected ([BENCH2-SCORE.md](../BENCH2-SCORE.md)).

A test on a real cipher with a known answer, the Copiale cipher, found more gaps: the workflow said only "cannot tell", a kind-of-text check named the wrong kind, and only a solving step written for the test read the text ([COPIALE.md](../COPIALE.md)).

## Caveats

- One book per shelf language, and the plain-language and solver checks lean on its word list (see the miss above).
- The solver uses letter triples and a simple hill climb with four restarts. It solved a 4,000-word sample easily;
  short texts (a few hundred signs) are much harder and may need more restarts or a better solver.
- With more signs than letters the solver may map several signs to one letter. That freedom finds some words in
  anything (19% on the Voynich pages), which is why the mark is 50% and the shuffled-sign null is required.
- The random check only looks at sign order. Words drawn at random from a fixed list are not "random" by this test.
- Only within-word letter moves are tested as transposition; a whole-text transposition is only flagged.
- The later skills have not been run on any new text. Their instructions come from what worked and failed on one
  manuscript.
- AI wrote and ran all of this, and no person has checked it.

## Sources and credit

- The method and every round: this project's pages (README, PLAN, RESULTS, the ROUND pages and the results pages
  they led to).
- Voynich typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, Yale University Library, https://collections.library.yale.edu/catalog/2002046
- Shelf texts (all public domain): Fabri's pilgrim journal, https://www.gutenberg.org/ebooks/58528 ; Villani's
  chronicle, https://www.gutenberg.org/ebooks/69898 ; Tucher's building-works book,
  https://www.gutenberg.org/ebooks/48689 ; the Guide for the Perplexed in Ibn Tibbon's Hebrew,
  https://www.sefaria.org/Guide_for_the_Perplexed ; the Kalevala, https://www.gutenberg.org/ebooks/7000 ;
  Linnaeus' plant catalogue, https://www.gutenberg.org/ebooks/20771
- Ideas the skills carry over from published work: Kober's method on Linear B (the grid test), the Kasiski test
  and the index of coincidence (Friedman) for repeating keys, Timm and Schinner (2020) for self-copying text, Rugg
  (2004) for the table-and-grille maker, Zhang and Sheng (2026) for the word-pair measure (M9).

AI wrote and ran this, and no person has checked it.
