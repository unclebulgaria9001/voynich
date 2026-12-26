# Which leaves share a folded sheet

`bifolios.tsv` lists all 116 leaf numbers of Beinecke MS 408 with the gathering (quire) each is in, the folded sheet
(bifolio) it belongs to, the other leaf of that sheet (`conjugate`), its position in the quire, and whether it is
open, held back by this project, or missing. Made by `src/structure_build.py`.

- Columns: `folio`, `quire` (1 to 20), `bifolio` (`q13s2` = quire 13, second sheet from the outside),
  `sheet_in_quire`, `position_in_quire` (1 = first leaf of the quire), `leaves_in_quire` (as first made, lost
  leaves counted), `conjugate`, `status` (open / held back / missing), `foldout` (leaf wider than one page), `note`.
- Source: the quire description pages of voynich.nu, https://www.voynich.nu/descr.html , the visual collation
  https://www.voynich.nu/layout.html and the per-quire pages (for example https://www.voynich.nu/q02/index.html ,
  https://www.voynich.nu/q06/index.html , https://www.voynich.nu/q08/index.html ,
  https://www.voynich.nu/q13/index.html , https://www.voynich.nu/q19/index.html ,
  https://www.voynich.nu/q20/index.html ). Each leaf's "opp" link there names the other leaf of its sheet. Read on
  2026-12-26. Only facts (leaf numbers and their grouping) were taken; no text or images were copied.
- Check: for every open page, the quire letter and sheet number carried in the Zandbergen-Landini transliteration
  header (https://www.voynich.nu/transcr.html) agree with this table. Both come from the same researcher's work, so
  this is a check on typing, not an independent second opinion.
- Pairings for quires 1, 3, 4, 5 and 7 follow the standard nesting (four sheets, outermost first) that voynich.nu
  describes for a standard quire; quire 8's lost centre, quire 19 (f102 has several panels) and the f85/f86 sheet
  are the least certain. Foldout leaves are marked and left out of the sheet tests.
- The bound order is today's order. Some researchers think some sheets were bound in a different order from the one
  they were written in; this table does not try to undo that.
- Held-back leaves appear here as structure only. Their text is never loaded.
