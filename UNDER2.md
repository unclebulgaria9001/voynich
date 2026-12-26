# Does a near copy sit directly under the word it copies? Settling UNDER.md against GEOMETRY.md

26 December 2026. No decoding was tried and no word is given a meaning. The held-back leaves were never loaded.

## The answer

A near copy does not sit directly under the word it copies. This is exploratory, on the first half of the open pages
only.

Look-alike words on the line above do line up a little: about 1.17 times what chance gives. But they line up just as
much when the look-alike is five lines up as when it is one line up. And once each word's usual part of the line
(start, middle or end) is allowed for, what is left is small and not significant (1.06 to 1.07 times chance).

The method can see real copying. When 2% of words were planted as copies of the word straight above, it caught them
clearly. So any real straight-down copying is well under one word in 50.

What this means: the line above shares a few more words than lines further up, and some words have a favourite part
of the line. Together these make look-alikes line up a little. Nothing is left over that points to the writer looking
up and copying the word just above. UNDER.md was right. GEOMETRY.md's counts are real, but its strictest yardstick did
not do what its write-up says.

Limits, in short:

- Exploratory, first half only. Step 1 reproduced both old tests' numbers on all open pages.
- 68 tests were run in step 2. 18 have a raw p under 0.05; 2 pass after Holm correction (a standard fix for running
  many tests), and both fail the own-third yardstick.
- A pass mark for a possible held-back check (ratio under 1.10) was written after seeing these results. It must be
  fixed again in the held-back plan before it is used.
- The own-third yardstick only partly allows for place habits finer than a third of a line.
- Only about a third of lines (586 of 1,645) have pixel places, so the photograph check is thin.

## Why the two write-ups disagreed

GEOMETRY.md says its strictest yardstick moves each word "to another slot of the same line-third (start, middle,
end)". The code (`src/geometry_run.py`, function `third`) does something else. It uses the third of the page (top,
middle or bottom rows), so words are moved between lines. That yardstick breaks two things at once:

- which words share a line with which (the line just above shares more words than lines further off),
- and where in the line a word likes to sit.

So GEOMETRY.md's 1.28 (Currier B) and 1.13 (Currier A) measure "look-alikes are on the line above, in about the same
part of the line". They do not measure "directly under". Its fade with distance was a raw count. Fewer words have
eight lines above them than one, so that count falls with distance even with no copying at all.

UNDER.md asked the right question: is the closeness any bigger for a source just above than for one far above? It
found no difference. That comparison is the control that GEOMETRY.md lacked. This run finds the same thing with a
different measure and stricter yardsticks.

## Step 1: the two old tests side by side

Both headline numbers were reproduced exactly with fresh code (`src/under2_repro.py`, `results/under2_repro.json`),
on all open pages as the old tests used.

| | UNDER.md | GEOMETRY.md |
|---|---|---|
| Pages | All open pages that have word boxes in the glyph map | All open pages |
| Lines | Paragraph text only | Paragraph text only |
| Signs | The glyph map's own reading, where `ch` counts as two signs | The typed text split by the loader, where `ch` is one sign |
| Near copy | One sign changed, added or dropped; the copy has 3 or more signs. Exact repeats kept apart | Same word or one sign away, lumped together; both words have 2 or more signs |
| Above | 1 to 3 lines up, against 6 to 10 lines up | Each gap from 1 to 8 lines; headline is 1 line up |
| Sideways place | Middle of the word's box on the photograph, in pixels; "close" = within 150 pixels | Start of the word, counted in signs from the left; "aligned" = within 2 signs |
| What was counted | Every pair (word, source) | Each word once if it has any aligned look-alike on that line |
| Yardstick (what chance would give) | Box places dealt at random among the words of each line. Keeps which words are on which line | Words moved to slots of the same length anywhere in the same third of the page (top, middle, bottom). Moves words between lines |
| Headline | Currier B, one sign away: 19.2% close against 16.3% by chance for sources 1 to 3 up, and 18.4% against 15.7% for 6 to 10 up. Same gain near and far | Aligned look-alikes one line up: 1.28 times chance in B (z 8.5), 1.13 in A (z 3.0) |
| Reproduced | Yes: every observed share exactly, chance shares within 0.001; z 8.0 and 8.2 (old 7.2 and 8.0; the random draws differ) | Yes: 898 and 378 words; 1.281 (z 8.5) and 1.136 (z 3.2) |

Two extra checks on the old GEOMETRY count, all open pages:

- With a yardstick that swaps words only inside their own line (same length, columns kept), B drops from 1.28 to 1.19
  (z 7.5) and A from 1.14 to 1.06 (z 1.7). So part of the old excess was just "the line above shares more words".
- Counted per word that has a line that far above, the fade from 1 line to 5 to 8 lines is 1.25 (B) and 1.19 (A),
  not 1.55 and 2.32. Currier A pages are short, so its raw count fell fastest.

What is left in B after the within-line swap (1.19) still lets words wander anywhere in the line. That is what step 2
tests.

## Step 2: one framework for both (first half only)

First half only: the 80 open pages in the "explore" leaves of `data/tie_split.json` (44 Currier A, 36 Currier B, 1,645
paragraph lines). The choices were fixed in `results/under2_plan.json` before this run.

For each word on a line and each look-alike on the line just above, I took the sideways distance between them, as a
share of the line's width (word middles, counted in signs). Then I asked: are there more pairs at about zero distance
than chance gives? Three yardsticks, each moving only the words of the line above among that line's own word places:

- (a) dealt at random anywhere in the line;
- (b) dealt at random but only within the word's own third of the line (start, middle, end), which allows for words
  that like the start or end of a line;
- (c) the line turned round by a random number of places, so neighbours stay neighbours.

Because the words of the line above are only moved around, the number of look-alike pairs is the same in the data and
in every draw. The test is only about where they sit. 2,000 draws each.

### The offset table (first half only, all four groups pooled, 5,364 pairs)

Data divided by chance, by sideways distance as a share of the line width. Above 1 means more pairs at that distance
than chance gives.

| Source line, yardstick | under 0.05 (directly under) | 0.05 to 0.15 | 0.15 to 0.25 | 0.25 to 0.35 | 0.35 to 0.5 | over 0.5 |
|---|---|---|---|---|---|---|
| 1 line up, (a) anywhere | 1.17 | 1.08 | 1.06 | 1.01 | 0.95 | 0.86 |
| 1 line up, (b) own third | 1.07 | 1.01 | 1.01 | 1.01 | 0.98 | 0.96 |
| 1 line up, (c) turned round | 1.20 | 1.09 | 1.07 | 1.02 | 0.94 | 0.84 |
| 5 lines up, (a) anywhere | 1.17 | 1.06 | 1.13 | 0.99 | 0.96 | 0.83 |
| 5 lines up, (b) own third | 1.06 | 0.99 | 1.06 | 0.98 | 0.99 | 0.94 |

Against (a) and (c) there is a gentle slope, not a spike: look-alikes tend to be in the same part of the line. The
slope is the same five lines up. Against (b) it is flat. A copy-from-just-above habit would give a spike at zero, one
line up only, and it would survive (b).

### By group (first half only; directly-under bin, one line up, share of line width)

| Group | Pairs | (a) ratio, z | (b) ratio, z | (c) ratio, z |
|---|---|---|---|---|
| Currier A, exact repeat | 336 | 1.15, 0.9 | 1.10, 0.8 | 1.19, 1.2 |
| Currier A, one sign away | 1,481 | 1.17, 2.4 | 1.10, 1.6 | 1.20, 2.7 |
| Currier B, exact repeat | 709 | 1.17, 1.5 | 1.07, 0.8 | 1.20, 1.8 |
| Currier B, one sign away | 2,838 | 1.17, 3.3 | 1.05, 1.1 | 1.20, 3.8 |

Only two of the 68 tests pass after Holm correction: Currier B, one sign away, against (a) and (c) (Holm p 0.034
each). Both fail against (b).

### The other cuts (first half only)

- Word number from the left or from the right instead of share of the line: no consistent zero peak. The groups that
  peak from the left do not peak from the right and the other way round. None passes after Holm.
- First or last word of a line against middle words, with yardstick (b): nothing in either.
- Lines of similar length against lines of different length (which makes "share of the line" a poorer guide):
  nothing that passes after Holm. The one raw hit (B, one sign away, unequal lines, p 0.011) goes the opposite way to
  what poorer alignment would give, and I'm not sure it means anything.
- Pixel places from the glyph map (586 of the 1,645 lines are covered): nothing, against (a) or (b).
- Source five lines up: the same small excess against (a) as one line up (pooled 1.17 both), and nothing against (b).
  This is UNDER.md's finding again.

### Planted answers: can the framework see a real copying habit? (first half only)

Each first-half page's words were shuffled across its lines (no copying, no place habits). Then copies were planted:
each word replaced, with chance q, by the word of the line above nearest straight up (model 1), or by any word of the
line above (model 2). Half the copies were exact, half had one sign changed. Pooled, yardsticks (a) and (b), 500 draws.

| Planted text | (a) ratio, z | (b) ratio, z |
|---|---|---|
| Shuffled, no copying | 1.04, 1.0 | 1.03, 0.8 |
| Copies straight down, q 2% | 1.32, 8.1 | 1.19, 5.8 |
| Copies straight down, q 5% | 1.87, 23 | 1.51, 17 |
| Copies straight down, q 10% | 2.59, 46 | 1.83, 31 |
| Copies from anywhere above, q 2% | 1.04, 1.0 | 1.02, 0.7 |
| Copies from anywhere above, q 5% | 1.02, 0.6 | 1.01, 0.4 |
| Copies from anywhere above, q 10% | 1.07, 1.7 | 1.06, 1.8 |

The framework tells the two apart and stays quiet on shuffled text. It passed the marks fixed in the plan. Even one
word in 50 copied straight down shows clearly against yardstick (b). In the real pages, (b) leaves about 40 extra
pairs directly under, out of 5,364, and the same share five lines up. The planted 2% gave about 155. So copying
straight down, if there is any, is well under one word in 50. I'm not sure how far under; the planted text has no
place habits, so it is only a rough guide.

## Which reading the data supports

- (i) No vertical alignment beyond "the line above shares words": nearly. The line above does share more words (28%
  of words have a look-alike one line up against 24% to 25% five lines up).
- (ii) A real peak directly under: not supported.
- (iii) An artefact of where words like to sit in a line, and of how position was measured: this explains what
  alignment there is. It is the same five lines up, and it is no longer significant when each word stays in its own
  third of the line. Known habits fit this, such as `sh` early and `t` late in a line ([PLACE.md](PLACE.md)).

This fits [LINEMAKER5.md](LINEMAKER5.md): the book's one-sign look-alikes in the three lines above (0.46) are almost
all there when a page's words are shuffled (0.45). The text makers' shortfall (0.38 to 0.39) is about the word-stock,
not about copying the word above.

## Suggested wording for the front page

Replace "unresolved" with:

> Near copies of nearby words are common, but most of that is chance. A near copy does not sit directly under the word
> it copies. Look-alikes line up a little (about 1.17 times chance), but just as much five lines apart as one, and
> not significantly once each word's usual part of the line is allowed for (1.06 to 1.07). Planted straight-down
> copying of 2% of words is caught clearly, so any real straight-down copying is well under one word in 50
> (exploratory, first half only: [UNDER2.md](UNDER2.md)). The geometry test's 1.13 to 1.28 is mostly "the line above
> shares a few more words", not "straight above".

Status: no longer open. A result with limits: exploratory, first half only. Not confirmed until a held-back check is
run.

## Counting the tests

- Step 1: 12 numbers reproduced (re-runs of old tests, not new tests) and 2 new tests (the within-line yardstick for
  A and B). Not part of the Holm family. The B one (z 7.5) would pass any correction.
- Step 2: 68 tests as fixed in the plan, Holm-corrected together. 18 have raw p under 0.05; 2 pass after Holm (both
  B, one sign away, against yardsticks (a) and (c); both fail against (b)).
- Planted checks: 14 runs, used to check the method only.

## What this does not show

- It does not show that nobody copied anything. Copying from a word further back, from memory or from another sheet
  would not show here.
- It says nothing about meaning, and it does not decide whether the text is a language, a cipher or neither.
- It does not show that the old GEOMETRY numbers are wrong as counts. They reproduce exactly. Only their reading as
  "straight above" is in doubt, and the write-up's description of its yardstick does not match its code.
- It is the first half only. The second half was already used by earlier work, so it cannot give a clean check.

## Caveats

- Exploratory. Everything in step 2 is on the "explore" leaves of `data/tie_split.json`. Step 1 used all open pages.
- Possible clean check: run `src/under2_run.py` unchanged on the held-back leaves, once, with the plan in
  `results/under2_plan.json`. A pass mark was suggested: "no peak" if the pooled directly-under ratio against
  yardstick (b) is under 1.10 and not significant. That mark was written after seeing these results and is not in the
  plan file, so it must be fixed again in a written held-back plan before the run. The run has not been done.
- "Share of the line" is counted in signs, not ink width. Pixel places were checked but cover only a third of the
  lines (586 of 1,645).
- Yardstick (b) cuts each line into thirds by word number. A habit tied to an exact spot, finer than a third, is
  only partly allowed for.
- The planted texts have no place habits, so they show the framework can see copying, not that (b) never hides some.
- Word boxes in the glyph map are mostly machine-placed.

## Files

- `src/under2_repro.py` and `results/under2_repro.json`: step 1, reproducing both old tests, plus the two extra checks.
- `results/under2_plan.json`: the plan, written before step 2.
- `src/under2_run.py` and `results/under2.json`: step 2 and the planted checks.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 .
- Word places: the Voynich glyph map, https://ryanallen.com/voynich/ (CC BY 4.0), built on the word boxes of the
  Voynichese project, https://www.voynichese.com/ .
- Place-in-the-line habits (`sh` early, `t` late): P. Feaster, 2022, https://ceur-ws.org/Vol-3313/paper12.pdf , as
  followed up in [PLACE.md](PLACE.md).
- Near copies in the text: Timm 2014, https://arxiv.org/abs/1407.6639 (as cited on the front page).
- The two tests reconciled here: [UNDER.md](UNDER.md) and [GEOMETRY.md](GEOMETRY.md), with [LINEMAKER5.md](LINEMAKER5.md).
- Written and run with Claude Opus.

AI wrote and ran this, and no person has checked it.
