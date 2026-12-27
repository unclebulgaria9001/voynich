# Blind counts from the page photographs

This folder holds counts made from the page photographs only, by AI counters who did not see the typed text, our
results or each other's counts. No photograph of a held-back leaf was used. The write-up for the newer counts is
[BLINDCOUNT.md](../../BLINDCOUNT.md).

## The plant pages (27 December 2026)

Two counters, each a separate Claude Opus session, counted 15 things on 91 photographs of open plant pages (93 page
records, because one fold-out photograph was split into three panels). The rules were fixed before any counting:
[RULES.md](RULES.md).

- `counter_one_part_1.json`, `counter_one_part_2.json`: counter one.
- `counter_two_part_1.json`, `counter_two_part_2.json`: counter two.
- `agree.py`: works out how often the two agree, exactly and within one, for each of the 15 counts. Run it with
  `python -I results/blindcount/agree.py`; it writes `agree.json`. No random part.

Result in short: plants, flowers, petals, stems and text blocks are steady enough to use; leaves, root parts, root tips
and branch points are not (about half the pages disagree). Both counters are the same model family, so agreement is an
upper limit on reliability. Local folder names in the `file` fields were cut to the photograph's file name before
publishing.

## A third count of the recipe pages (27 December 2026)

- `counter_three_recipe.json`: a third counter (a Claude Opus session) counted the ten open recipe page parts row by
  row: drawings, short writings, which writing is nearest each drawing, and whether a row pairs one for one. Totals:
  31 rows, 138 drawings, 124 short writings, 62 drawings with a writing clearly their own, 2 rows one for one. The
  comparison with the earlier counts is in [BLINDCOUNT.md](../../BLINDCOUNT.md).

## Two separate counts of the pictures on the open recipe pages (earlier)

Two AI models (counter one: Claude Opus; counter two: Claude Sonnet) each counted jars, rows, drawings, labels and text blocks from the page photographs. Each saw only the photographs: not the typed text, not our results, and not the other's counts. Neither was asked to read the writing, and the writing was not covered.

The counting rules were fixed before either looked:

1. Jars: the tall container drawings, counted top to bottom, and whether a word is written on each.
2. Rows: each horizontal band of small plant-part drawings, the jar it sits beside, and the number of separate drawings (parts joined by a drawn stem count as one).
3. Each drawing: its kind, colours, whether a word is beside it, and a short phrase for its shape.
4. Text blocks: each block of several lines, its number of lines, and the jar and row it sits by.
5. Repeats: pairs of drawings that look like the same drawing, with a confidence.
6. A confidence for every count.

Files: `counter_one.json`, `counter_one_notes.md`, `counter_two.json`, `counter_two_notes.md`. The comparison is in [FINDINGS-2026-12-27.md](../../FINDINGS-2026-12-27.md). No photograph of a held-back leaf was used.

AI made these counts, and no person has checked them.
