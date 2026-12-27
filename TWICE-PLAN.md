Run on 27 December 2026 (UTC): result in [TWICE-RESULT.md](TWICE-RESULT.md)

# The plants come twice: plan, proof on fake pages, and fixed pass marks

Plan written 27 December 2026.

**This is a plan. Nothing has been run on the real comparison.** No score has been worked out on any real early
plant page, late plant page or recipe page. The only facts about those pages used here are their layout: which open
pages fall in each group, their leaf, their folded sheet, their writing style and hand as tagged in the typed text,
and how many words of running text each has. Those are in `results/twice_structure.json`. The file that allows the
run, `results/twice_go.txt`, has not been created.

## The answer

Only part of the question can be tested, and that part is worth one cheap run as a lead, not as a finding.

In short:

- The question: the whole-plant pages come back late in the book (folio 87 on). Do these late plant pages read
  differently from the early ones, and is their text closer to the recipe pages' text? No word is given a meaning.
- The late plant pages in the same writing style as the recipe pages are 10 pages on only 2 folded sheets. That is
  the real sample size: 2.
- "Read differently" cannot be answered. On fake pages, no version of that test reached the power bar (best: 38% at
  the strong setting, against a bar of 60%). Its answer is "cannot tell", and the real run does not compute it.
- "Closer to the recipe pages" can be tested in one way only: by word beginnings and endings (word form). Whole
  words and word length missed the power bar and are not run.
- So the real run has 1 counted test, plus 3 nearness checks that can only block a "lead", never make one.
- On fake pages the word-form test found a planted recipe lean 96.5% of the time when 6 in 10 words carried recipe
  beginnings or endings, 67% at 4 in 10, and 21% at 2 in 10. It also found 81% of a planted recipe vocabulary at
  4 in 10 words.
- With nothing planted, it gave a false "lead" in 14 of 1,000 fake books (1.4%).
- Writing style and hand are held the same by design: all three groups are Currier A (one of the book's two writing
  styles) and scribe 1. A change of style alone gave a false "lead" 0% of the time.
- Nearness is the weak spot. Fake books where neighbouring pages share words over a long stretch of the book gave a
  false "lead" 6.5% of the time, even with the nearness check. Pages that simply differ, in a way unrelated to the
  recipe pages, gave 9%.

My judgement: worth one run, because it is cheap (about a minute) and well powered for a strong effect. But with only
2 sheets, and nearness not fully controlled, a "lead" would only say "look closer", and a "nothing" rules out only a
strong shared word form.

## What happens next

1. This plan is published before anything is run on the real pages.
2. Only after the owner says yes is the file `results/twice_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/twice_real.json` and refuses to run a second time.
4. The result is read with the fixed rules in "The possible reports".
5. One row is added to `TRIED.csv` (the project's list of everything tried) with the count: 1 counted test and 3
   nearness checks.

## The frozen command

From the project's top folder (`C:\projects\voynich`):

```
python -I src/twice_real.py
```

The script refuses to start in any of these cases:

- `results/twice_go.txt` does not exist;
- `results/twice_real.json` already exists;
- the planted proof (`results/twice_planted.json`) or the frozen plan (`results/twice_plan.json`) is missing;
- any file in the table below has changed since the plan was written;
- the groups, sheets or word counts it finds differ from the plan.

I checked the first refusal: with no go file it printed "REFUSED" and stopped with exit code 1 before loading any
page.

The SHA-256 fingerprints (SHA-256 is the Secure Hash Algorithm with 256 bits; a fingerprint changes if even one
character of the file changes). The run checks all four before it loads anything:

| File | SHA-256 |
|---|---|
| `src/twice_real.py` (the run script) | `a51d0513bd5149ed5730161efd6fd1873723fde73bb054cd6be3cccae06544b6` |
| `src/twice_core.py` (groups, scores, chance test, nearness check, Holm, reading rules) | `e380e4c3fcbad938136ae6eec237387e04339b1640faa477e2fc9eb73e26b7b8` |
| `src/loader.py` (the page loader, open pages only) | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `results/twice_planted.json` (the proof; it names the counted test and its power) | `af742728fd3203bd0dff44d25bd1267f51fbb7b918125de09ecf7523598dd194` |

The loader is the same file the recipe, zodiac and row-label plans fingerprinted.

## The groups

Everything below is open pages only (`loader.load()`); no held-back leaf was loaded or counted. Text used: running
text only (lines the typed text marks as paragraph text). Labels are left out. A word with an unreadable sign is
dropped.

| Group | Pages | Sheets | Words | Style and hand |
|---|---|---|---|---|
| Early plant pages | 61 pages, f1v to f56v | 20 | 4,891 | Currier A, scribe 1 |
| Late plant pages | f87r, f87v, f90r1, f90r2, f90v2, f90v1, f93r, f93v, f96r, f96v | 2 (f87 with f90; f93 with f96) | 852 | Currier A, scribe 1 |
| Recipe pages | f88r, f88v, f89r1, f89r2, f89v2, f89v1, f100r, f100v, f101r, f101v | 2 | 1,490 | Currier A, scribe 1 |

A sheet here is one folded sheet of two leaves, from the quire (gathering) and bifolio tags in the typed text.

Left out, and why:

| Pages | Why |
|---|---|
| Late plant pages f94r to f95v1 (6 pages) | Currier B and scribe 3. No recipe page is Currier B, and no early plant page is by scribe 3, so any difference would be tied to style and hand. Cannot be tested |
| Early Currier B plant pages (f26, f33, f34, f39 to f41, f43, f55, f57r) | Different writing style from the recipe pages |
| f65r, f65v, f66v | Neither early nor late; no style tag, or Currier B |

The hand labels are those carried in the typed text, from one published hand study (see "Sources and credit").

## How text is compared

Three ways of comparing text were planned ("families"):

| Family | What a word gives |
|---|---|
| Words | the whole word |
| Word form | its first two signs and its last two signs (signs counted the project's usual way, `ch`, `sh`, `cth`, `ckh`, `cph`, `cfh` as one sign) |
| Length | its length in signs, in classes 1 to 2, 3, 4, 5, 6, 7, 8 or more |

For each family, a reference text becomes a frequency table (0.5 added to every count, so nothing has a frequency of
zero). Two scores per page:

- Lean towards the recipe pages: for each word feature, how much more common it is in the recipe reference than in the
  early-plant reference (on a log scale), averaged over the page. Features seen in neither reference are skipped.
  Higher means more recipe-like.
- Closeness to the early plant pages: how common the page's features are in the early-plant reference, averaged (on a
  log scale). Lower means it reads less like the early pages.

Why features seen in neither reference are skipped: otherwise a page full of words foreign to both groups would drift
towards "no lean", which looks more recipe-like than a plant page. That would turn "just different" into "closer".

The nearness rule: no reference ever holds a page whose leaf number is within 5 of the page being scored. So f87 and
f90, which wrap round the recipe leaves f88 and f89 in one gathering, are compared only with f100 and f101; f96 only
with f88 and f89; f93 only with f100 and f101. Early pages are compared with early pages at least 6 leaves away.

Every reference is a random sample of exactly 579 words (the smallest pool any page has: f100 with f101), drawn 20
times; scores are averaged over the draws. A sheet's score is the word-weighted average of its pages.

## The counted test, frozen

| Test | Question | The number measured | The chance test (null) |
|---|---|---|---|
| Q2_form | Is the late plant text closer to the recipe text, in word beginnings and endings? | Average lean of the 2 late sheets minus average lean of the 20 early sheets | The "late" label given to every possible pair of the 22 sheets, each pair once (231 pairs). p = share of pairs that do at least as well as the real late pair |

The test is one-sided. With one counted test, Holm at 0.05 is simply p at most 0.05: the real late pair must rank in
the top 11 of 231 pairs.

The nearness checks (3, one per family; only `gate_form` matters for the counted test):

| Check | What it asks | Chance test | Effect |
|---|---|---|---|
| gate_words, gate_form, gate_length | Among early plant pages, are pages 6 to 14 leaves apart more alike (cosine of feature counts, a standard closeness measure from 0 to 1) than pages 30 or more leaves apart? | The order of the first 7 gatherings shuffled, all 5,040 orders | If p is 0.05 or less, nearness reaches past the 5-leaf rule, and that family can give no "lead", only "cannot tell" |

The checks are not corrected for several tests, so they trip easily. That can only make a "lead" harder.

Fixed settings: real seed 20261241; 20 reference draws; 579 words a draw; 5 leaves left out either side; power bar
0.6.

## Why only one test is counted

Six candidate tests were planned: each family for each question. Before freezing, the proof on fake books (below)
judged each on its own plant at the strong setting, with Holm over all six. Only tests that reached 0.6 were kept;
the real run computes nothing else.

| Candidate | Its own plant | Power at strong (Holm over all six) | Kept? |
|---|---|---|---|
| Q2_form (closer, word form) | recipe word forms | 72.5% | yes |
| Q2_words (closer, whole words) | recipe vocabulary | 53.5% | no |
| Q2_length (closer, length) | recipe length profile | 2.5% | no |
| Q1_form (reads differently, word form) | a change of writing style | 38.0% | no |
| Q1_words | the same | 12.5% | no |
| Q1_length | the same | 1.0% | no |

With only Q2_form kept, its power at strong rose to 96.5%.

This choice was made on fake books only. It means the "read differently" question gets "cannot tell", and the
"closer" question is tested through word form only. Whole-word sharing is still partly seen: the word-form test found
a planted recipe vocabulary 81% of the time at 4 in 10 words.

## The possible reports

The real run saves counts, scores and p values only, never a word.

- Closer to the recipe pages (Q2): "lead" if Q2_form has p at most 0.05 and gate_form did not trip; "cannot tell" if
  Q2_form has p at most 0.05 but gate_form tripped; "nothing" otherwise.
- Reads differently (Q1): "cannot tell", set now by the proof. Nothing is computed for it.

## What a "lead" would and would not mean

A "lead" would mean: the 2 late plant sheets lean towards the recipe pages' word beginnings and endings more than
almost every pair of early plant sheets does, with style and hand the same and no page compared with text within 5
leaves of it.

It would not mean that any word has been read, that the late plant pages are about the same thing as the recipe
pages, or that the story the AI models told is true.

Plainer explanations it cannot rule out:

- Nearness over a long stretch. The late plant pages sit 7 to 14 leaves from the recipe pages they are compared with;
  early pages sit 31 or more away. If the scribe's habits drifted over time, pages written near each other would
  share forms whatever they show. The check catches only part of this: on fake books with long-range nearness it
  tripped about half the time, and 6.5% still gave a false "lead".
- Something else that sets these 2 sheets apart. Two sheets are two units; one odd sheet can carry a result.
- A known gap. Earlier work found the recipe pages use the first tall sign `t` less than plant pages do (see
  "Overlap"). If the late plant pages share that habit, the word-form test will show it. That would be a lead about
  one spelling habit, not about content.

## What a "nothing" would and would not mean

A "nothing" would rule out only what the proof could see: late plant pages where about 4 in 10 words or more carry
recipe-page beginnings or endings (found 67% of the time at 4 in 10, 96.5% at 6 in 10), or about 4 in 10 words taken
from recipe-page vocabulary (81%).

It would not rule out:

- weaker sharing (2 in 10 word forms: found 21% of the time; 2 in 10 words: 27%);
- a closer word-length profile (that test had almost no power and is not run);
- any link through labels, pictures or meaning;
- anything about the late Currier B plant pages (f94, f95), which are not tested.

## Traps designed against

| Trap | What could go wrong | What the design does | Proof |
|---|---|---|---|
| Writing style (Currier A or B) | Late pages differ only because of style | All three groups are Currier A | A planted style change (Currier A words put into Currier B stand-ins) gave a false "lead" 0% to 1.5% of the time |
| Hand | Late pages by another scribe | All three groups are scribe 1 by the typed text's tags; the scribe 3 pages are left out | Not plantable separately; held the same by design |
| Nearness (same gathering) | f87 and f90 wrap round f88 and f89 | No reference within 5 leaves | Short-range nearness: false "lead" 0.5% |
| Nearness (long range) | Habits drift over many leaves | The nearness check blocks a "lead" when early pages show it | Long-range nearness: false "lead" 6.5% (check tripped 47% of the time) |
| "Just different" | Less plant-like looks more recipe-like | Features foreign to both references are skipped | Unrelated difference: false "lead" 9% at 4 in 10 words, 5% at 2 in 10 |
| Commoner words | Late pages use more common words | The lean compares recipe with plant frequency word by word | False "lead" 5.5% |
| Page length | Short pages score differently | Fake books copy every real page's word count; references all 579 words | Built into every fake case |
| Too few units | Pages on one sheet are not independent | The chance test moves whole sheets | With nothing planted, 1.4% false "lead" |

## The planted proof

Fake books copy the real structure exactly: the same page names, leaves, sheets and running-word counts. No word of
any early plant, late plant or recipe page was read.

The fake text is real Voynich text from outside the pages under test, all open pages:

| Role in the fake book | Taken from |
|---|---|
| Plant pages (early and late) | the Currier B star pages, 8,699 words |
| Recipe pages | the Currier B bathing pages, 4,845 words |
| Third source (for "other" and for nearness) | the Currier B text-only and round-diagram pages, 3,081 words |
| Currier A source (for the style plant) | the only open Currier A pages outside the groups, f1r, f58r and f58v |

Each fake page is a run of consecutive words starting at a random place, so a page holds together like a real page
and fake pages share nothing with their neighbours unless nearness is planted.

What was planted (always on the late pages only, except the nearness sets, which touch every page):

| Fake set (plain name) | Code name | What is planted | Strong / medium / weak |
|---|---|---|---|
| Recipe vocabulary | `vocab` | each word swapped for a recipe stand-in word with this chance | 0.4 / 0.2 / 0.1 |
| Recipe word forms | `form` | each word of 3 or more signs gets recipe stand-in beginnings and endings, each with this chance | 0.6 / 0.4 / 0.2 |
| Recipe length profile | `length` | each word swapped for a plant word with a recipe-like length | 0.6 / 0.4 / 0.2 |
| Unrelated difference | `other` | each word swapped for a third-source word | 0.4 / 0.2 / 0.1 |
| Style only | `language` | each word swapped for a Currier A word from outside the groups | 0.4 / 0.2 / 0.1 |
| Commoner words | `common` | each word swapped for one of the 20 commonest plant stand-in words | 0.4 |
| Short-range nearness | `near_short` | on every page, 3 in 10 words come from the third source laid along the book, within 3 leaves of the page | one setting |
| Long-range nearness | `near_long` | the same, within 12 leaves | one setting |
| Nothing | `null` | nothing planted | 1,000 cases |

200 cases a cell, 1,000 with nothing planted: 4,600 fake books in all. Each fake book ran the same code as the real
run (`twice_core.run_all`), with the frozen rules.

### Power: how often the "closer" question was called a "lead"

| Fake set | Strong | Medium | Weak |
|---|---|---|---|
| Recipe word forms (own plant) | 96.5% | 67.0% | 21.0% |
| Recipe vocabulary | 81.0% | 27.0% | 5.5% |
| Recipe length profile | 0.5% | 0.5% | 1.5% |

### False alarms: fake sets where the answer should be "nothing"

| Fake set | Cases | False "lead" | Nearness check tripped (word form) |
|---|---|---|---|
| Nothing planted | 1,000 | 1.4% | 3.9% |
| Style only, strong / medium / weak | 200 each | 0% / 1.0% / 1.5% | 2.5% to 5.5% |
| Unrelated difference, strong / medium / weak | 200 each | 9.0% / 5.0% / 2.5% | 1% to 3% |
| Commoner words | 200 | 5.5% | 3.5% |
| Short-range nearness | 200 | 0.5% | 65% |
| Long-range nearness | 200 | 6.5% | 47% |

A fair test would give about 5% at the 0.05 mark with nothing planted; this one gives 1.4%, because the chance test
has only 231 pairs and moves whole sheets. Three sets go above 5%: unrelated difference at strong (9%), long-range
nearness (6.5%) and commoner words (5.5%). In the first, I'm not sure it is a true false alarm: the text-only and
round-diagram pages may share more word forms with the bathing pages than the star pages do, which would make the
planted pages really closer to the recipe stand-in.

The "read differently" question had no counted test, so it was never called a "lead" (0% in every set).

### Choices made on fake books before freezing

All of these were made on fake books, before freezing and before any real score. Pilot files are kept outside the
project, in the session's scratch folder, and are not part of the proof.

- The first version scored closeness to the recipe pages as a plain average, plus a two-part rule. On 30 fake books
  a strong recipe vocabulary was found only 13% of the time, because how common a page's words are swamped the
  score. It was replaced by the lean with unseen features skipped (found 67% in the same small pilot).
- A cosine closeness was tried for "reads differently" and did worse (0% against 23% on 30 fake books), so the log
  score was kept.
- The style-only plant was added after the first pilot, to check style head-on.
- The rule "only tests that reach the power bar are counted" was written before the full proof; the proof then
  picked Q2_form.
- The plant strengths were fixed in the code before the full proof and not changed after it.

## Overlap with earlier work

I searched `TRIED.csv`, CYCLES.md, STATUS.md and the write-ups for Currier, hand, section, neighbour, nearness and
the late plant leaves. No earlier test split the plant pages into an early and a late run, or compared either run
with the recipe pages. So the answer is not already known. What is known, and overlaps:

- HANDS2.md, row 16: scribe 1's plant pages against scribe 1's recipe pages differ in the first tall sign (`t`
  against `k`), by about 19 points, passing a correction for many tests. CURRIER-A.md: in Currier A the `k` or `t`
  lean goes with the section (plant against recipe, 25% of page-to-page variation). PLACE.md: `t` is 36% to 54% in
  Currier A plant pages against 22% in recipe pages. Those tests lumped early and late plant pages together. The
  word-form test here will partly see this same habit (`k` and `t` sit in the first two signs of many words). Declared
  as a partial overlap: a lead here could be this known habit, found to sit in the late pages.
- HANDS.md, SHEETS.md, HANDS2.md: page spelling habits go with the section, the place in the book and, weakly, the
  folded sheet; section and place cannot be told apart in Currier B. This is why nearness and the sheet are built
  into the design.
- FAVOURITES.md and NEIGHREP.md: neighbouring pages share favourite words a little (Currier B), and neighbouring
  words repeat. More reason for the nearness rule.
- RECIPE-RESULT.md, claim D: recipe label words do not turn up in plant pages' first lines more than chance
  (nothing). Labels, not running text; partial overlap in pages only.
- BRAINSTORM.md and CROSS-MODEL.md proposed, but did not run, a test of whether shared vocabulary follows subject or
  place in the book. This plan is a narrow form of that idea.
- FINDINGS-2026-12-27.md, section 5, lead 1, is the source of the question. The story round was not a test.

## Honest limits

- Two sheets. The late Currier A plant pages are on 2 folded sheets, and the chance test has only 231 possible
  pairs. Everything rests on those two.
- Nearness is only partly controlled. The 5-leaf rule removes the nearest pages; the check covers longer reach only
  about half the time. Long-range nearness gave 6.5% false leads on fake books.
- The proof uses Currier B text as stand-ins. How different the star and bathing pages are is not how different the
  real plant and recipe pages are. If the real groups differ more, power is higher; if less, lower. I'm not sure
  which.
- Word length and whole words could not be tested with enough power, and "reads differently" not at all.
- The hand labels are one published judgement; other scholars count the scribes differently.
- The groups use the typed text's section tags. f87 to f96 are tagged as plant pages and f88, f89, f100, f101 as
  recipe pages; a page tagged wrongly would sit in the wrong group.
- The strengths (2, 4 and 6 in 10 words), the 5-leaf rule, the 6-to-14 and 30-leaf distances, and two signs for
  beginnings and endings were my choices. Other reasonable choices would give a slightly different test.
- Test count on the real book: 0 so far. When run: 1 counted test and 3 nearness checks.

## Files

- Plan and fingerprints: `results/twice_plan.json` (written by `src/twice_plan.py`, which also checks that the run
  script's page reader gives the same groups and counts on stand-in pages built from the structure file).
- Structure: `results/twice_structure.json` (by `src/twice_structure.py`; names, tags and counts only).
- Code: `src/twice_core.py`, `src/twice_real.py` (the one real run, not run), `src/twice_plant.py` (fake books and the
  proof), `src/twice_planted_summary.py`.
- Planted proof: `results/twice_planted.json` (summary) and 23 part files `results/twice_planted_<set>_<strength>_<start>.json`.
  Run log: `logs/twice_plant.log`.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Line kinds: the IVTFF transcription format, https://www.voynich.nu/software/ivtt/IVTFF_format.pdf .
- Hand of each page: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich
  Manuscript", Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- The story round that raised the question: the project's FINDINGS-2026-12-27.md, section 5.

AI wrote and ran this, and no person has checked it.
