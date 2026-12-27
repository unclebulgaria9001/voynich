# Blind counts of the plant pages, and a third count of the recipe pages

27 December 2026. Counts made from the page photographs only. No typed text was used, no word is given a meaning, and
no photograph of a held-back leaf was used.

## The answer

Some things drawn on the plant pages can be counted steadily, and some cannot. Two counters, working apart with the
same fixed rules, gave the same number of plants, flowers, stems and text blocks on most pages. For leaves, root parts,
root tips and the places where a stem divides, they gave different numbers on about half the pages.

What you need to do: use plants, flowers, petals, stems and text blocks as settings in later tests if needed. Do not use
leaf or root counts, or branch points: about half the pages disagree, so a test built on them would mostly measure the
counters.

A third counter also counted the recipe pages again, with rules that ask which short writing belongs to which drawing.
It found 138 drawings and 124 short writings in 31 rows, but only 2 rows where each drawing clearly has its own
writing, one for one.

## What was counted

- 91 photographs of the open plant pages (and a few open pages near them), shown one at a time. One photograph is the
  fold-out with folios 94 verso and 95 recto, which both counters split into three panels, so there are 93 page
  records in all.
- Two counters, each a separate Claude Opus session. Each worked alone and saw only its list of photographs and the
  rules. Neither saw the typed text, our results or the other's counts.
- The rules were fixed before any counting: [results/blindcount/RULES.md](results/blindcount/RULES.md). They name
  15 counts for the main plant drawing on each page, each with a confidence ("sure", "about" or "rough").
- The writing on the photographs was not covered. The counters were told not to read it.

## How often the two counters agree

Each row is one of the 15 counts. "Same number" is the share of the 93 page records where both counters gave exactly
the same number. "Within one" is the share where they differ by at most 1.

The fold-out panels were named differently by the two counters ("panel 1, left page" against "panel 1 of 3, left"),
so those three were matched by panel order: left, middle, right. Every other page has the same name in both files.

| What was counted | Pages | Same number | Within one |
|---|---|---|---|
| Separate plants | 93 | 96% | 97% |
| Leaves | 93 | 47% | 66% |
| Leaflets on a typical compound leaf | 93 | 93% | 94% |
| Lobes on a typical leaf | 93 | 86% | 88% |
| Flowers or flower heads | 93 | 79% | 89% |
| Petals on a typical flower | 93 | 72% | 80% |
| Fruits or berries | 93 | 95% | 96% |
| Main stems | 93 | 86% | 93% |
| Places where a stem divides | 93 | 46% | 73% |
| Main root parts | 93 | 47% | 68% |
| Root tips | 93 | 42% | 69% |
| Paint colours | 93 | 88% | 100% |
| Blocks of writing | 93 | 79% | 95% |
| Lines of writing | 93 | 69% | 86% |
| Other drawn things (animals, faces, jars) | 93 | 98% | 100% |

The script is [results/blindcount/agree.py](results/blindcount/agree.py) and its output is
[results/blindcount/agree.json](results/blindcount/agree.json). It has no random part, so it gives the same numbers
every time.

## What this means

- Steady enough to use: separate plants, flowers, petals, stems and blocks of writing. Petals are the weakest of these
  (72% the same, 80% within one).
- Not steady enough: leaves, main root parts, root tips and places where a stem divides. The counters gave different
  numbers on about half the pages, and even "within one" is only 66% to 73%.
- In between: lines of writing (69% the same, 86% within one).
- Many pages have no compound leaves, no clear lobes, no fruits and no other drawn things, so both counters wrote 0
  (leaflets on 85 of 93 pages, fruits on 86, lobes on 76, other things on 89). That makes those four counts look
  steadier than they would be on pages where such things are drawn.

## Limits

- Both counters are the same model family (Claude Opus). They may make the same mistakes in the same places, so
  agreement here is an upper limit on how reliable the counts are. Two counters of different kinds, or people, could
  agree less.
- Agreement says the counts can be repeated. It does not say they are right.
- The writing was visible on the photographs, though the counters were told not to read it.
- A photograph sometimes shows part of a page only (folios 90 verso and 95 verso have part-page photographs).

## The third count of the recipe pages

The earlier recipe-page counts, behind [PICREC-RESULT.md](PICREC-RESULT.md), left open whether each drawn piece has one
label. One round 15 reader counted 39 drawn pieces and 39 piece labels on four pages (88 verso, the first part of 89
recto, 89 verso part 1 and 100 verso; [RELAY-NOTES.md](RELAY-NOTES.md), lead 42). The two earlier blind counters found
the number of typed labels in a row equal to the number of drawings with a word beside them in only 6 of 22 rows.

So a third counter (also a Claude Opus session, working alone, photographs only) counted the ten open recipe page
parts again, row by row. For each drawing it noted the nearest short writing and whether that writing is clearly the
drawing's own; for each row it said whether drawings and writings pair one for one.

Its totals, checked from the file
([results/blindcount/counter_three_recipe.json](results/blindcount/counter_three_recipe.json)) by `agree.py`:

| What | Count |
|---|---|
| Page parts | 10 |
| Rows of drawings | 31 |
| Drawings | 138 |
| Short writings beside drawings | 124 |
| Drawings with a writing clearly their own | 62 |
| Rows where the numbers of drawings and writings are equal | 6 |
| Rows the counter judged one for one | 2 (both on folio 100 verso) |

One whole page part (folio 101 recto) has 29 drawings and no writing beside any of them.

### What agrees with earlier counts

- The number of drawings. Counter one found 139 drawings in 31 rows, and the third counter 138 in the same 31 rows; they
  gave the same number in 26 of 31 rows, and were never more than one apart. Counter two (which did not count one
  photograph) gave the same number as the third counter in 21 of 29 rows, also never more than one apart.
- On the four pages of lead 42, the third counter found 38 drawings, close to the round 15 reader's 39 pieces and
  counter one's 39.
- The total of short writings, 124, is the same as the number of piece labels in the typed text of these pages (124,
  as counted in [RELAY-NOTES.md](RELAY-NOTES.md)). The counter did not see the typed text. Equal totals do not mean the
  writings fall in the same rows.
- Folio 101 recto has no writing beside its drawings, as both earlier counters found.

### What does not agree

- On the four pages of lead 42, the third counter saw 47 short writings beside 38 drawings, not 39 and 39. It judged
  only 2 of those 11 rows to pair one for one.
- Across all 31 rows, the numbers of drawings and writings are equal in 6 rows, and pair one for one in 2. That is much
  closer to the earlier blind counters' "6 of 22" than to "every drawn piece has exactly one label".
- Counter one marked 94 drawings as having a word beside them, and counter two 92. The third counter marked 62 as having
  a writing clearly their own. The rules differed: "a word beside it" is looser than "clearly its own", so these
  numbers are not a disagreement about what is on the page as much as about how sure one can be.

What the numbers show, and no more: on most rows there are more short writings than drawings, and many writings sit
between two drawings. A one-for-one pairing of label and drawing is seen on very few rows by the blind counters. The
round 15 reader's 39 and 39 rests on a different way of counting (by eye, with the typed labels beside it).

## Files

| What | Where |
|---|---|
| The counting rules for the plant pages | [results/blindcount/RULES.md](results/blindcount/RULES.md) |
| Counter one's plant-page counts | `results/blindcount/counter_one_part_1.json`, `counter_one_part_2.json` |
| Counter two's plant-page counts | `results/blindcount/counter_two_part_1.json`, `counter_two_part_2.json` |
| The third recipe-page count | `results/blindcount/counter_three_recipe.json` |
| The agreement script and its output | `results/blindcount/agree.py`, `results/blindcount/agree.json` |
| The earlier recipe-page counts | `results/blindcount/counter_one.json`, `counter_two.json` ([PICREC-RESULT.md](PICREC-RESULT.md)) |

Local folder names in the count files were cut to the photograph's file name before publishing; nothing else in them
was changed.

## Sources and credit

- Manuscript photographs: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046
- The typed piece-label count used for comparison comes from the Zandbergen-Landini transliteration,
  https://www.voynich.nu/transcr.html , as counted in [RELAY-NOTES.md](RELAY-NOTES.md).
- Counted by Claude Opus sessions.

AI made these counts and wrote this, and no person has checked it.
