# Two separate counts of the pictures on the open recipe pages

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
