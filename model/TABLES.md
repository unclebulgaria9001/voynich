# The first layer: what is on each page, without the words

These tables describe the book as an object: its sheets, leaves, pages, photographs, typed lines and blocks. They hold
no word and no letter of the manuscript. They are a tool, not evidence, and building them tests nothing.

**Any count made on `lines.tsv` or `blocks.tsv` is a test and needs a published plan.** They show how the text is laid
out: which line ends a paragraph, how long a paragraph is, where a title stands. That is evidence, even without words.

`src/model_build.py` makes them and `src/cards.py` makes the page cards. Do not edit them by hand. Building again from
the same inputs gives the same files.

## The files

| File | One row is |
|---|---|
| manifest.json | (one file) every input and its fingerprint, the build number and time, and the row counts |
| sheets.tsv | a folded sheet |
| leaves.tsv | a leaf, missing ones included |
| pages.tsv | a page, or one panel of a fold-out |
| photos.tsv | a photograph in the library's set, including those we have not fetched |
| lines.tsv | a typed line |
| blocks.tsv | a paragraph, ring, spoke, label or outside note |
| scribe_spans.tsv | a run of words by one scribe, only on a page where the scribe changes |
| ink.tsv | the place of a word on a photograph. **This file stays on our machine** and is kept out of version control |
| cards/ | one short card for each page, and `cards/INDEX.md` with one line per page |

## To get the words, or the number of words in a line

Use `src/book.py`. It is the one door: it asks for everything, assumes nothing, and writes each read in
`logs/reads.log`. A words table is left out on purpose, because a plain file can be read without a record. The number of
words in each line is left out for the same reason; the door gives it in "places" mode.

- Every read needs an open run (`src/runlog.py`). Each run leaves one file in `runs/`.
- A real test needs a plan that says `Status: published` and `Plan id: ...`. It can run once, with one set of settings.
- Plans run before 28 December 2026 are listed in `runs/old_runs.json`, and the guard refuses them too.
- Each line of `logs/reads.log` ends with a fingerprint of itself and the line before, so a missing line shows.
- `logs/reads.log` is in world time (UTC). `logs/heldback_access.log` is in UTC where a time ends in `+00:00`. Its older
  lines are in the local time of the machine, five hours behind.

## Names

| Thing | Example | Note |
|---|---|---|
| Sheet | `q13s2` | `second_code` holds the typed copy's own code (`M2`) |
| Leaf | `f85` | the library's folio number |
| Page | `f85r2` | the typed copy's page name |
| Photograph | `image-154` | its place in the library's list, where the first image is 0 |
| Line | `f1r.12` | the line number in the ZL 3b typed copy |
| Block | `f1r.B11` | the number of its first line |
| Word place | `f1r.12.w3` | the third smallest piece, cut at every space, sure or unsure. `w3-4` is two pieces joined |

A name is never used again for something else. The build stops if a name from the last build has gone.

## Things to know about the columns

- **Leaves.** `leaf` is the library's number. `loader_leaf` is our loader's name. They differ only for folios 85 and 86,
  which the loader joins. The rosettes page `fRos` is the back of 85 and the front of 86, so its `leaf` holds both.
- **Release dates.** A held-back leaf gets the date of the first planned run that opened it. An earlier test (round 21)
  read some of these leaves by mistake from an outside copy, so the date does not prove that a leaf was unread before it.
- **bound_order** is the order of the typed copy, which follows today's binding. It is not the order of writing. Pages
  with no typed text have no number.
- **section_zl, style_zl, scribe_zl** are the typed copy's tags. They are other people's judgement.
- **photos.pages_shown** is empty when a fold-out side has several photographs and we have not checked which panel is on
  which. `how_known` says so.
- **row_mark** is the typed copy's sign for where a line sits:

| Sign | Meaning in the format guide |
|---|---|
| `@` | not related to the item before, or hard to describe; always used for the first item on a page |
| `+` | below the item before (the usual case) |
| `*` | at the left margin of the next line down, when the item before was not at the margin |
| `=` | on the same line as the item before, after some white space |
| `&` | like `=`, but along a circle |
| `~` | like `=`, but not well lined up |
| `/` | to the right of, and above, the item before |
| `!` | the text is not really in the manuscript (only the other typed copy, IT2a, uses it) |

- **shares_row_with** is filled for `=`, `&` and `~`.
- **text_line_no** counts rows of paragraph text on the page, not labels. A title on the same row gets the same number.
- **drawing_breaks** counts places where a drawing cuts the line. **drawing_breaks_uneven** counts those among them where
  the two halves also do not line up (`<~>` in the typed copy; the plain kind is `<->`).
- **is_ring.** The first word of a ring is the typist's choice, so "first" and "last" mean nothing there.
- **hand_kind** is `outside` for writing the typed copy marks as extra (kind Lx). All other lines are `main`.
- **in_default_load** is `no` for what the loader leaves out unless asked: loose text, and page f116v.
- **Paragraphs** are the typist's reading. A label typed between two lines of a paragraph is its own block, so the line
  numbers of a paragraph can have gaps.
- **last_ordinary_line** is the last line of the plain kind (P0). It is empty if the block has none. `last_line_kind` is
  the kind of the real last line, so a title (Pt) at the end shows there.
- **is_last_on_page** is filled for paragraphs only.
- A ring, spoke or label that takes two typed lines makes two blocks, because the typed copy does not join them.

## About ink.tsv

- The places come from the Voynich glyph map by Ryan Allen, ryanallen.com/voynich, licence CC BY 4.0. Its word boxes
  come from the Voynichese project. We have not checked whether those terms let us publish this table.
- Our copy of the map has the open leaves only.
- Most places were made by a machine and checked by nobody. Always say which `trust` levels a test used.
- `match` compares the line, the place and the word itself: `same`, `differs`, or `none` (no such place).
- The map joins words at unsure spaces, so one row can cover several pieces.
- `map_holdout` is about the map maker's own training. It has nothing to do with our held-back leaves.

## Credits

The typed copy is by René Zandbergen and Gabriel Landini (ZL 3b), https://www.voynich.nu/transcr.html , and its marks
are explained in the format guide, https://www.voynich.nu/software/ivtt/IVTFF_format.pdf . Scribe numbers follow Lisa
Fagin Davis. The sheet table follows voynich.nu. Photographs: Beinecke Rare Book and Manuscript Library, Yale.
