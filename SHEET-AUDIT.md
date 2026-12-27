Update, 27 December 2026: the parts that could be re-run fairly have now been re-run. Result in [RESHEET-RESULT.md](RESHEET-RESULT.md)

# Which earlier results does the sheet finding touch?

27 December 2026. A reading audit of the project's own write-ups and code, after [SHEET-RESULT.md](SHEET-RESULT.md).
Nothing was re-run, no statistic was worked out on the manuscript's pages, and no held-back leaf was loaded. No word is
given a meaning. File names below are in the project's public folder (the folder that holds README.md), and code is in
its `src` folder.

## The answer

Of the 37 results the README lists under "Holds up so far", "Looked for and not found" and "Open", 3 are touched by the
sheet finding: 2 need a re-run with sheets kept together, and 1 may hide an effect. 12 are probably not affected and 22
are not affected at all. Of the 70 rows of CLAIMS.md, 2 need a re-run, 2 may be weaker than stated, 1 may hide an
effect, 9 are probably not affected and 56 are not affected.

Most of the project's firm results are about how words sit inside a line, and their chance tests shuffle words inside
a page, a line or a paragraph. A habit shared by the two leaves of a sheet cannot reach those tests.

The three items that matter most, because the project's summary leans on them:

1. How much of a page's spelling goes with the section of the book ("a fifth to nearly a half", HANDS.md and
   `src/section_run.py`). Section labels were dealt among single pages, so the chance level is set too low.
2. How much goes with the scribe (one `e` or two: 41%; `ch` or `sh`: 19%; HANDS.md, `src/hands_run.py`, and step 1 of
   HANDS2.md). Scribe labels were dealt among single pages, in the same way.
3. HANDS2.md's "section matters inside one scribe's work" and its guessing of a page's section from its habits. Both
   moved labels page by page, and the guessing left out one page at a time while the other side of the same leaf
   stayed in, so the habits it "predicts" are partly the leaf's twin page.

What to do: re-run these three (and two smaller ones, below) with whole sheets moved together. Each re-run is a new
test, so each needs its own plan and count first. The frozen held-back plan should run as it is; the notes in section
"The held-back run" say what to keep in mind when reading its result.

## In short

- Within-line results stand untouched: the tie between neighbouring words, its cut at the line end, the line-start
  habit, first-line and line-end effects, `sh` early and `t` late in a line, words ending in `m` at line ends.
- At risk are tests that compare pages, or groups of pages, and deal labels (scribe, section, page) among single
  pages. Pages on one sheet are alike, so that kind of shuffle makes chance look tighter than it is, and a "lead" can
  come too easily.
- The page spelling settings themselves (PAGETAIL.md) are not weakened. Their chance test deals spellings among words,
  and the sheet finding agrees with them. What may change is the wording: part of a "page setting" may be a sheet
  setting.
- The ink check (STROKES.md) is probably fine. Its page-shuffle test is too tight in the same way, but the link
  (r 0.70) is far beyond chance even with half as many independent units.
- Two "nothing" results may hide something: Currier A's missing page setting for `-ain` / `-aiin` (CURRIER-A.md), and
  the row-label page question (ROWLAB-RESULT.md), whose measures are exactly the spelling habits that carry the
  sheet. The row-label one cannot be usefully re-run: all nine labelled open recipe pages sit on two sheets.
- The labels' small lift on their own page (LABELREF.md) needs a re-run. Its chance test moved single label words
  between pages, and it cannot tell "own page" from "own sheet".
- The explore and check halves of the open pages were split by leaf, not by sheet. Of the 29 sheets with both leaves
  open, 17 have one leaf in each half. So a page-level pattern "found on the first half and checked on the second"
  was partly checked on the sheet-mates of the pages it was found on. The within-line results are not hurt by this.
- The held-back run: 13 of the 21 leaves to be opened have their sheet-mate among the open leaves, and the other 8
  form 4 whole sheets. The 4 sealed reserve leaves all have open sheet-mates. Claims 6 and 8 build their error ranges
  by re-drawing single pages, which makes the ranges a little too narrow. Claim 8, the borderline one, is the one to
  read most carefully.

## Why the shuffle unit matters, in one picture

```
Four pages on one sheet (two leaves, front and back)

  leaf 2 front | leaf 2 back      <- the same sheet
  leaf 7 front | leaf 7 back      <- (one piece of parchment)

Shuffle by page:  the four pages go to four random places.
                  The real data keep them together; the shuffles split them.
                  Real groups then look more alike than shuffled groups, even with no group effect.

Shuffle by sheet: the four pages move as one block.
                  The shuffles keep the same lumpiness as the real data.
```

If the question is "do pages with the same label (scribe, section, own page) look alike?", and labels go with sheets,
a page shuffle finds a likeness that is partly just the sheet. If the question is about words inside one line or one
page, the sheet does not enter.

## The rating words

| Rating | Meaning here |
|---|---|
| Not affected | The chance test shuffles inside a page, line or paragraph, or there is no page-level chance test at all. |
| Probably not affected | Pages are treated as independent somewhere (often an error range), but the effect is far larger than any likely change, or the test compares like with like. |
| May be weakened | A page-level shuffle or error range makes the result look surer than it is; it may well survive. |
| May be strengthened | A "nothing" whose test could not see a sheet-level habit, so an effect may be hidden. |
| Needs a re-run with sheets kept together | The headline number rests on dealing labels among single pages, and the margin is small enough, or the design flaw clear enough, that the result could change. |

## Table 1: the README's listed results (37)

"Between pages?" asks whether the claim is about differences between pages or groups of pages. "Spelling?" asks whether
spelling habits (word starts and ends, sign choices), rather than whole words, drive the number.

### Holds up so far (7)

| # | Result | What was compared | Unit shuffled or resampled | Between pages? | Spelling? | Rating | Why |
|---|---|---|---|---|---|---|---|
| H1 | Not a plain language written letter for letter (RESULTS.md) | Letter guessability of the whole text against 311 languages | None; pooled text | No | No | Not affected | No page-level chance test. |
| H2 | Neighbouring words are tied; the tie is cut at line ends (TIE.md) | Sign after a word end, against shuffles | Words inside a page; error ranges leave out one page at a time | No | Partly | Not affected | Within-line structure. The leave-one-page-out range is a little narrow, but the effect is many times its width. |
| H3 | The word-level tie does not cross a line break (LINEBREAK.md, UNDRESS.md) | Across-break link against like-for-like within-line draws | Words inside a page; within-line pairs | No | Partly | Not affected | Within-line. |
| H4 | Currier B page spelling leans are in the ink (STROKES.md) | Page lean typed against page lean counted from ink | Pages (`src/strokes_test.py`, `run`, ink values shuffled among pages); spreads by dealing ink classes among words of one stem | Yes | Yes | Probably not affected | The page shuffle ignores sheets, so its p is too small, but r 0.70 on 41 pages is far beyond chance even with half as many free units. The spread test deals words, not pages. |
| H5 | No repeating key of 2 to 120 signs (PERIOD.md) | Scans along the text | Sequence positions | No | No | Not affected | Sequence structure. |
| H6 | A many-spellings cipher, as built, does not fit (VERBOSE.md, POWER.md) | Ten measures against the book's range | Book range from leaving out one eighth of the pages, interleaved (`src/verbose_run.py`, `book_with_ranges`, `Side.without`) | No | Partly | Probably not affected | The range is a little narrow because sheet-mates fall in different eighths, but planted ciphers were scored against the same ranges and did hit. |
| H7 | Not a homophonic cipher (COPIALE.md) | Order in a real cipher against the book | Not page-based | No | No | Not affected | Comparison with a known text. |

### Looked for and not found (14)

| # | Result | What was compared | Unit shuffled or resampled | Between pages? | Spelling? | Rating | Why |
|---|---|---|---|---|---|---|---|
| N1 | Plain numbers, recipes, shortened Latin, word symbols, fillers, reading order (SUMMARY.md, NUMBERS.md, RECIPES.md, IDEAS.md) | Made texts against the book's measures | Text-level; page-based ranges in places | No | Partly | Probably not affected | Whole-text measures. A slightly narrow book range makes a "miss" a little easier, but the misses are wide. |
| N2 | Not a sorted list with one entry a line (LISTS.md) | Line-first signs and words against shuffles | Lines and places inside a page | No | Partly | Not affected | Within-page order. |
| N3 | Nine ciphers with a memory do not fit (CIPHERS2.md) | Made texts against the book's measures | Text-level | No | Partly | Probably not affected | As N1. |
| N4 | Long spellings are not padding (WIDTH.md) | Cramped lines against long forms | Lines inside each page (2,000 shuffles) | No | Yes | Not affected | Within-page. |
| N5 | No count of 28, 29 or 30 (CYCLES.md) | Rhythm in labels and lines | Order inside each page | No | Partly | Not affected | Within-page order. |
| N6 | Plant names on herbal pages: nothing (CRIB-RESULT.md) | Name fit on the right page against names dealt to wrong pages | Pages (name lists) | Yes | Partly | Probably not affected | A "nothing" from a test whose shuffle, if anything, is too easy. Sheet-mates sharing spelling cannot make a true fit disappear. |
| N7 | Zodiac names: nothing (ZODIAC-RESULT.md) | One shared code against word and wrong-sign shuffles | Words; sign-to-page assignments | Partly | Partly | Not affected | A "nothing"; the six pages sit on three leaves, and the question is about names, not page likeness. |
| N8 | Recipe labels: three "nothing" (RECIPE-RESULT.md) | Own row, own page, jar words, plant first lines | Row test inside a page; page test deals label words among recipe pages (`src/recipe_core.py`, `test_A_page`); jar and plant tests shuffle tags inside length classes | Partly | Partly | Probably not affected | The row test is within a page. The page test's "other pages" include sheet-mates, which dilutes a page effect a little, but a medium exact-word link would still show. |
| N9 | Row labels: nothing (ROWLAB-RESULT.md) | Labels in one row, one page, next door | Rows inside a page; page question deals labels among all 9 labelled pages within length class (`src/rowlab_core.py`) | Yes (page question) | Yes | May be strengthened | The page question compares a page with pages that are half on its own sheet. A sheet-level habit in first or last two signs (exactly the sheet finding) would be diluted. Same beginning on a page was the closest value (p 0.059). Cannot be fixed by a re-run: only two open recipe sheets (f88 with f89, f100 with f101). |
| N10 | Picture counts: nothing (PICREC-RESULT.md) | Words beside a row against drawings | Passages among rows of the same page (all 15,552 orders) | No | No | Not affected | Within-page. |
| N11 | Pages favour their own words no more than prose (FAVOURITES.md) | Page concentration against a deal of the section's words, and against prose poured into the same layout | Words dealt among a section's pages (`src/favourites_run.py`) | Yes | No (whole words) | Probably not affected | The verdict compares the book with prose measured the same way, so both carry the same bias. Its sheet-pair row (no more shared top words) agrees with the sheet finding that whole words add almost nothing. |
| N12 | A near copy does not sit directly under its source (UNDER2.md) | Pairs straight under against an own-third yardstick | Words inside a page | No | Partly | Not affected | Within-page. |
| N13 | Text-maker version 5 is no closer (LINEMAKER5.md) | Maker against the book's measures | Text-level | No | Partly | Probably not affected | As N1. |
| N14 | No kind of text gives both neighbour-repeat numbers (NEIGHREP.md) | Comparison texts against the book's 95% range | Range from 2,000 resamples of the 36 first-half pages (`src/neighrep_book.py`) | No | No | Probably not affected | Resampling single pages makes the target range a little narrow, so "nothing" came a little easy. But real prose sits at 0.03 to 0.8 against a range of 1.14 to 1.74; a wider range would not let it in. |

### Open (16)

| # | Result | What was compared | Unit shuffled or resampled | Between pages? | Spelling? | Rating | Why |
|---|---|---|---|---|---|---|---|
| O1 | Whether it carries meaning (BENCH2-SCORE.md) | Workflow on sealed known-answer texts | Not the manuscript | No | No | Not affected | Benchmark result. |
| O2 | Other verbose cipher designs (BENCH2-SCORE.md) | As O1 | Not the manuscript | No | No | Not affected | Benchmark result. |
| O3 | Currier B repeats the word just before 1.45 times a page shuffle (FAVOURITES.md, NEIGHREP.md) | Repeats against shuffles of each page's own words | Words inside a page; range from page resamples | No | No | Probably not affected | The ratio is within-page. Only its error range treats pages as independent; repeats cluster by section, so the true range is somewhat wider. |
| O4 | Labels are not names of their section, but turn up on their own page a little more than chance (LABELREF.md) | Label word found in own page's text against a random other page of the same section | Single label words moved one at a time among pages of the section (`src/labelref_run.py`, `page_test`, `permute_test`) | Yes | Partly (near match within one sign) | Needs a re-run with sheets kept together | The section part is a "nothing" and stands. The page lift (1.11, p 0.0005) treats each label word as independent, and compares with random pages, not with sheet-mates, so it cannot tell same-page reuse from a sheet-wide spelling habit. |
| O5 | `qokedy` two lines down (ALTLINES.md) | Gap-2 returns against shuffles | Lines inside a page | No | No | Not affected | Within-page. |
| O6 | Scribe or place in the book cannot be separated (HANDS2.md) | Factor shares, structured shuffles, natural contrasts, guessing labels from habits | Labels shuffled among single pages inside strata (`src/hands2_run.py`, `shuffle_within`, `structured_tests`); leave-one-page-out guessing (`loo_acc`, `prediction`) | Yes | Yes | Needs a re-run with sheets kept together | The headline ("cannot separate") is a fact about which pages exist and stands. The side findings (section beyond scribe, `k` / `t` p 0.001; section guessed within scribe) split sheets and even leaves in their shuffles, and the guessing kept each page's leaf twin in the training pages. |
| O7 | Late plant pages lean towards the recipe pages (TWICE-RESULT.md) | Late sheets against all pairs of plant sheets | Whole sheets (231 pairs) | Yes | Yes | Not affected | Already used the sheet as the unit. The sheet finding makes "written at the same time" a more natural reading. |
| O8 | Two leaves of one sheet are more alike (SHEET-RESULT.md) | Sheet pairs against other leaf pairs in the block | Leaves inside a block | Yes | Yes | Not affected | The source of this audit. |
| O9 | Whether any word goes with a drawn thing | Three recipe-page tests; round 16 readers | See N8 to N10 | Partly | Partly | Probably not affected | Rests on "nothing" results that stand. |
| O10 | Whether the wheels are calendars | Counts from photographs; zodiac test | No page shuffle | No | No | Not affected | Counts, and N7. |
| O11 | The 17-sign string on f57v | Not tested | None | No | No | Not affected | Not tested. |
| O12 | Labels one for one with drawings | Counts by readers | None | No | No | Not affected | Counts only. |
| O13 | A text-maker with no language (issue 1) | Not yet tested | None | No | No | Not affected | Not tested. The sheet effect is one more thing such a maker would have to reproduce. |
| O14 | The last page | Not opened | None | No | No | Not affected | Not tested. |
| O15 | Music notation: cannot tell (MUSIC.md) | Chant texts against the book's measures | Text-level | No | Partly | Not affected | The test was blind to real chant; no page-level claim. |
| O16 | A text that copies itself (LINEMAKER.md) | Maker against the book's range on seven hard measures | Book range from leaving out page groups | No | Partly | Probably not affected | A slightly narrow book range makes a "hit" a little harder, so the maker's 6 of 7 is, if anything, cautious. |

The seven photograph counts listed under "Counted from the photographs" are observations with no chance test, so the
sheet finding does not touch them.

The benchmarks and reading-tool results (BENCH-SCORE.md, BENCH2-SCORE.md, SKILLS-FIX.md, COPIALE.md, BLIND2.md,
BLIND4.md, READING.md) are about known-answer texts or about how readers behave. They are not affected.

## Table 2: every row of CLAIMS.md (70)

Row numbers count down the page, section by section. "Within" means the chance test works inside a line, page or
paragraph.

| Row | Claim (short) | Unit in the chance test | Between pages? | Spelling? | Rating | Why |
|---|---|---|---|---|---|---|
| 1 | Not a plain language letter for letter | None (pooled) | No | No | Not affected | Whole-text measure. |
| 2 | Not a one-sign-per-letter code | None (pooled) | No | No | Not affected | Whole-text measure. |
| 3 | Not plain numbers or data | Text-level ranges | No | Partly | Probably not affected | As N1. |
| 4 | Not plain recipes | Pooled counts | No | No | Not affected | Three-word runs, 1 in 500 against 1 in 5. |
| 5 | Not a sorted list | Within (lines, places) | No | Partly | Not affected | As N2. |
| 6 | Not shortened Latin, symbols, fillers, strokes, order | Text-level | No | Partly | Probably not affected | As N1. |
| 7 | No repeating key | Sequence | No | No | Not affected | As H5. |
| 8 | Many-spellings cipher does not fit | Page-group jackknife range | No | Partly | Probably not affected | As H6. |
| 9 | Spaces not put in by a pen habit | Text-level | No | No | Not affected | No page comparison. |
| 10 | Running-state ciphers: open | Never built | No | No | Not affected | No test. |
| 11 | Whether it carries meaning: open | None | No | No | Not affected | No test. |
| 12 | Words built from slots | None | No | Yes | Not affected | Word-internal. |
| 13 | Sign order inside words stronger than languages | Word-level, unseen words | No | Yes | Not affected | Word-internal. |
| 14 | `q` is not a filler | Word-level | No | No | Not affected | Word-internal. |
| 15 | Spaces are real gaps; three sizes | Photo measures | No | No | Not affected | Measured gaps. |
| 16 | The tie is stronger where words stand closer | Within | No | Partly | Not affected | Within-line. |
| 17 | Last sign leans on next first sign | Within | No | Partly | Not affected | Within-line. |
| 18 | `y` then `q` is nearly half the tie | Within | No | Yes | Not affected | Within-line pair count, in each half. |
| 19 | The tie reaches one word, same on every page and scribe | Within; shuffles holding page, section, scribe | No | Partly | Not affected | The controls hold the page fixed. |
| 20 | The tie is cut by a drawing | Within | No | Partly | Not affected | Within-line. |
| 21 | Second group of ties (withdrawn) | Within | No | Partly | Not affected | Already withdrawn. |
| 22 | Whole previous word adds a smaller part | Within, with a page-block bootstrap range (GRID.md, `src/grid_recheck_run.py`) | No | Partly | Probably not affected | The bootstrap resamples single pages, so the range is a little narrow; Currier A's part was already only marginal and could slip. |
| 23 | The tie nearly stops at the line end | Within | No | Partly | Not affected | Within-line. |
| 24 | Line-end stop as a hint against a message (withdrawn) | None | No | No | Not affected | Already withdrawn. |
| 25 | Word-level tie does not cross a line break | Within | No | Partly | Not affected | As H3. |
| 26 | With line-edge marks undone, the tie still does not cross | Within | No | Partly | Not affected | As H3. |
| 27 | A line avoids the first sign of the line above | Lines inside a paragraph | No | Yes | Not affected | Within-paragraph. |
| 28 | Line-start habit first called new (withdrawn) | None | No | No | Not affected | A credit correction. |
| 29 | Line starts follow a one-way order | Within | No | Yes | Not affected | Within-paragraph. |
| 30 | A key changing each line does not make the line-start habit | Made texts | No | Yes | Not affected | No page comparison. |
| 31 | `sh` early and `t` late in a line | Choices shuffled inside page and stem; page means taken out (`src/place_run.py`, `place_test`) | No | Yes | Not affected | Within-page. |
| 32 | That drift survives matched stems, sections and scribes | Within page, or same stem across the language with page means removed (`src/place_check.py`) | No | Yes | Not affected | The correlation is worked out inside pages, so page and sheet levels drop out. |
| 33 | Long forms do not pile up at the right margin | Within | No | Yes | Not affected | Within-line. |
| 34 | Words ending in `m` sit at the line end | Within; page medians as a check | No | Yes | Not affected | Within-line share. |
| 35 | Line-first words carry an extra front sign | Within | No | Yes | Not affected | Within-line. |
| 36 | Pen refills not seen from ink darkness | Within | No | No | Not affected | A failed method test. |
| 37 | A paragraph's first word is often once-only | Within paragraph, word rates | No | No | Not affected | z 21. |
| 38 | Paragraphs open with a tall sign | Counts | No | Yes | Not affected | Counts. |
| 39 | Without that sign the opener is ordinary | Matched words | No | Yes | Not affected | Word-level. |
| 40 | First lines packed with `p` and `f` | Within | No | Yes | Not affected | Line-level. |
| 41 | In A `p` replaces `t` or `k`; in B it is added | Within | No | Yes | Not affected | Line-level. |
| 42 | Paragraph-first words act a little like headings (weak) | Counts across the book | Partly | No | Probably not affected | Sheet-mates could raise "seen elsewhere" a little; already marked weak. |
| 43 | Each Currier B page leans on four choices; stems move together | Spellings dealt among words of one stem across pages (`src/pagetail_run.py`, `analyse`) | Yes | Yes | Not affected | The test asks whether pages differ more than word-level chance; the sheet finding agrees. Part of each "page setting" may be a sheet setting. |
| 44 | Currier A has no page setting for `-ain` / `-aiin` | Word-level deal; B cut to A's size by drawing pages (`src/a_power_run.py`) | Yes | Yes | May be strengthened | The sheet finding is strongest in Currier A and mostly in word ends. A sheet-level ending habit may be too thin to see on single short A pages. |
| 45 | The page lean is in the ink | As H4 | Yes | Yes | Probably not affected | As H4. |
| 46 | Settings mostly not the scribe (2%, 3%; 19% and 41%) | Hands dealt among single pages (`src/hands_run.py`, `main`; `src/hands2_run.py`, `step1`) | Yes | Yes | Needs a re-run with sheets kept together | The two "not scribe" shares are nothings and stand. The 41% (one `e` or two, p 0.0005) and 19% (`ch` or `sh`, p 0.01, 0.042 after Holm) are judged against a page-level chance share that is too low. |
| 47 | A fifth to nearly a half goes with the section (narrowed) | Sections dealt among single pages (`src/section_run.py`, `main`; `src/a_settings_run.py` for Currier A) | Yes | Yes | Needs a re-run with sheets kept together | Chance shares of 6% to 8% assume pages are free units. With sheets as units the chance share roughly doubles; `k` / `t` at 22% (p 0.0045) and Currier A's `k` / `t` at 25% are the ones that could slip. |
| 48 | Settings hold over a leaf and drift (withdrawn) | Page rates dealt among pages (`src/leaf_run.py`) | Yes | Yes | Not affected | Already withdrawn; the sheet finding gives a better reading. |
| 49 | Beyond section, the two sides of a leaf agree for `ch` / `sh` (open) | Page leftovers shuffled among pages (`src/sheets_run.py`, same-leaf part; `src/section_run.py`) | Yes | Yes | May be weakened | The two sides of a leaf are also on one sheet, so a sheet habit alone would make them agree. The after-run look in SHEET-RESULT.md found leaf sides no more alike than other pages of the sheet (too weak to settle). |
| 50 | Narrower letters, more long forms (narrowed) | Correlation across pages | Yes | Yes | May be weakened | 38 to 41 pages are fewer free units than they look; already narrowed. |
| 51 | Long forms are not padding | Within | No | Yes | Not affected | As N4. |
| 52 | Two leaves of one sheet agree beyond section (lead) | Leaves shuffled inside their gathering (`src/sheets_run.py`) | Yes | Yes | Not affected | Already used the right unit; since backed by SHEET-RESULT.md. |
| 53 | Both leaves of a sheet share Currier A or B (27 of 27) | Count | Yes | Yes | Not affected | A plain count that the sheet finding agrees with. |
| 54 | What sets a page's spelling: open | None | Yes | Yes | Not affected | A question; the sheet is now one partial answer. |
| 55 | Many words are one sign from a nearby word | Words inside a page | No | Yes | Not affected | Within-page. |
| 56 | Repeated runs stacked on the page (tempered) | Within | No | Yes | Not affected | Within-page. |
| 57 | Excess near copies small in B, absent in A | Words inside a page; B cut to A's size by drawing pages | No | Yes | Not affected | The excess is measured page by page against the page's own shuffle. |
| 58 | Look-alikes aligned one line up | Within | No | Yes | Not affected | Within-page. |
| 59 | A near copy does not sit under its source | Within | No | Yes | Not affected | As N12. |
| 60 | Once-only words have relatives on their own page (34% against 22%) | Own page against other pages, no shuffle | Yes | Yes | Probably not affected | Some of the own-page excess may be sheet-wide spelling, but the order result (68.6% against 67.7%) is within-page. |
| 61 | The book reuses the same and upper line twice as often as our maker | Within | No | Partly | Not affected | Within-page. |
| 62 | A made text with no message can match most measures | Page-group jackknife range | No | Partly | Probably not affected | As O16. |
| 63 | No maker version gets reuse, once-only words and near copies at once | As 62 | No | Partly | Probably not affected | As O16. |
| 64 | Copy-and-change nonsense alone does not fit | Text-level | No | Partly | Not affected | The misses (the tie, once-only words) are wide. |
| 65 | No maker has the `sh` / `t` drift | Within | No | Yes | Not affected | Within-line. |
| 66 | The tie is half as strong in A | Within | No | Partly | Not affected | Within-line. |
| 67 | Line habits the same in A | Within | No | Yes | Not affected | Within-paragraph. |
| 68 | `m` words less tied to the line end in A | Within; page medians; second transliteration | No | Yes | Not affected | 46% against 81% holds page by page. |
| 69 | AI readers could not pick real sheets | Reader test | No | No | Not affected | A method result. |
| 70 | A letter swap does not hide the book from models | Reader test | No | No | Not affected | A method result. |

## Other things found while reading

These are not separate README or CLAIMS items, but they bear on the ratings above.

- The explore and check halves (`data/tie_split.json`) were split by leaf. Counting from `data/structure/bifolios.tsv`
  and the split file only: 29 sheets have both leaves open; 17 of them have one leaf in each half and 12 have both in
  the same half. A page-level or spelling-habit pattern confirmed on the check half was partly confirmed on
  sheet-mates. Future splits should be by sheet.
- HANDS2.md's leave-one-out guessing (`loo_acc`) holds out one page while the other side of its leaf, which always has
  the same section, quire and scribe, stays among the training pages. Shuffled labels break that pairing, so the gap
  between real and shuffled accuracy is partly the two sides of one leaf being alike.
- HANDS2.md step 3 gives each contrast a 95% range that allows for pages differing, not sheets. Its 6 "section change
  inside one scribe" results that survived Holm may be weaker than shown.
- SHEETS.md's "trend inside sections" check shuffled pages inside each section. That only bears on the "section or
  place cannot be told apart" answer, which is a "cannot tell" and stands.
- HANDS2.md lists five checks for the held-back leaves. They are not in the frozen held-back plan. If they are run
  later, they should use whole-sheet shuffles.

## The held-back run: what to keep in mind

The plan in HELDBACK-PLAN.md is frozen and runs as it is. Nothing here asks to change it. These are notes for reading
its result.

Which held-back leaves share a sheet with open leaves (from the plan's leaf list and `data/structure/bifolios.tsv`
only; no held-back text was loaded):

| Group | Leaves to be opened | Sheet-mate |
|---|---|---|
| Whole sheets, both leaves opened | f42 and f47; f44 and f45; f99 and f102; f105 and f114 | Each other (4 sheets, 8 leaves) |
| Sheet-mate is open (already used) | f6 (f3), f18 (f23), f19 (f22), f31 (f26), f32 (f25), f36 (f37), f46 (f43), f50 (f55), f69 (f70), f72 (f71), f80 (f79), f83 (f76), f116 (f103) | 13 leaves |
| Reserve, kept sealed | f8 (f1), f48 (f41), f49 (f56), f51 (f54) | All 4 have open sheet-mates |

So the 21 opened leaves are 17 sheets, and 13 of those sheets are half-known already. The held-back leaves were picked
as whole leaves, so both sides of each leaf are always opened together. For claims about habits that the sheet
carries, the fresh data are less independent of the open data than "21 new leaves, 47 new pages" suggests. Six of the
nine Currier B leaves to be opened (f31, f46, f50, f80, f83, f116) have their sheet-mate among the open pages.

Claim by claim:

| Claim | Chance test or range | Rests on page-level resampling? | What to keep in mind |
|---|---|---|---|
| 1. `sh` early, `t` late (B) | Choices dealt among words of one stem; r worked out inside pages | No | Within-line. Read as it comes. |
| 2. Tie cut at the line end (B) | Spread from leaving out one page at a time | Yes, the spread | The spread is a little narrow, but the open value (−0.06) is far below the mark (0.5). Only a result near 0.5 would need care. |
| 3. Line starts avoid the line above | Lines shuffled inside their paragraph | No | Within-paragraph. The null-set lean (3 of 20) is a separate worry, already in the plan. |
| 4. B pages have spelling settings | Forms dealt among words of one stem | No | A pass says fresh pages differ more than word-level chance. It does not say the page, rather than the sheet, is the unit, and 6 of the 9 opened B leaves have an open sheet-mate. |
| 5. Repeats of the word just before (B) | Within-page shuffles; a Poisson count around 0.73 times the shuffle mean | Partly | The ratio is within-page. The Poisson yardstick treats repeats as independent, but repeats cluster in some sections, so a narrow pass should be read with a wider range in mind. |
| 6. `m` at the line end, B against A | Whole pages re-drawn inside each language (bootstrap) | Yes | Pages of one leaf and one sheet are treated as independent, so the 95% range is a little too narrow. The open gap (0.35) is twice the "half size" (0.17), so only a borderline result would be in doubt. |
| 8. Labels do not behave like names of their section | Whole pages re-drawn inside each section; p is the share of re-draws at or above 1.10 | Yes | The one to read most carefully. Too-narrow page re-draws make "below 1.10" easier to show. The claim already sits at the power gate (0.60 to 0.70) and its false-alarm figure is too kind (the plan says so). A "confirmed" near the Holm bar should be read as weaker than it looks. |
| Secondary 3. Labels on their own page | As LABELREF.md | Yes | Exploratory anyway; it carries the O4 problem above. |
| Secondary 6 and 10. Page ending settings | Word-level deals | No | As claim 4. |
| Secondary 12. Near copies under their source | Mark (1.13) built from a page re-draw error | Yes | Exploratory, and the mark is a little tight for the same reason. |

## The re-runs, ranked

Ranked by how much the project's stated conclusions lean on them. None has been run. Each is a new test and needs its
own plan, fake-page proof, pass mark and place in the tests count before it runs.

In every spec, a "sheet unit" means: all open pages of one folded sheet moved as one block; a leaf whose sheet-mate is
missing or held back is a unit of its own; a fold-out sheet is one unit. Where a stratum has too few units for a
shuffle, the result is "cannot tell", not a smaller test.

### 1. Section shares of the page settings (HANDS.md section table, CURRIER-A.md, CLAIMS row 47)

Keep the statistic of `src/section_run.py` and `src/a_settings_run.py`: the share of page-to-page variation in each of
the four settings that lies between sections, Currier B and Currier A apart, pages with 15 or more cases. Keep every
page's rate as it is. Permute section labels among sheet units, not pages: each unit carries its pages' labels as one
block, swapped only with units holding the same number of usable pages (so section sizes stay close to real). As a
second, stricter null, move section labels as whole runs of neighbouring sheets, as `src/sheets_run.py` part 1 already
does for "section beyond trend". Report the chance share under both, with 10,000 shuffles, Holm across the four
settings in each language.

### 2. Scribe shares of the page settings (HANDS.md, HANDS2.md step 1, CLAIMS row 46)

Keep the statistic of `src/hands_run.py` (`between`): the token-weighted share of page variation between hands,
Currier B pages with 15 or more cases. Permute hand labels among sheet units as blocks, as in spec 1. Because each
Currier B scribe writes whole gatherings, also report the share with hands dealt among gatherings, counting every
possible arrangement exactly (there are few). Keep the within-hand spread test (forms dealt among words of one stem
inside a hand) as it is; it is not at risk. Holm across the four settings.

### 3. HANDS2.md structured shuffles and the habit-guessing test (README "Scribe or place", step 2c and step 4)

Keep the extra-share statistics of `src/hands2_run.py` (`structured_tests`) and the nearest-group guessing
(`loo_acc`). In "section beyond scribe" and "scribe beyond section", move labels among sheet units inside the stratum
(same scribe, or same section), never splitting a sheet or a leaf. For the guessing, leave out a whole sheet unit at a
time (every page of the held page's sheet, including the other side of its leaf), and build the shuffled nulls the
same way. Report how many distinct shuffles each stratum allows; strata that cannot move are "cannot tell". Redo the
step 5 planted test with planted sheet-level noise of the size SHEET-RESULT.md found, so the power figures are honest.

### 4. The labels' own-page lift (LABELREF.md page level, README "Open")

Keep the statistic of `src/labelref_run.py` (`page_test`): the share of label words with an exact or near match in
their own page's other writing. Move each page's labels as one block, not word by word, to another page of the same
section and language. Report three comparisons: own page against other pages on other sheets; own page against the
other pages of its own sheet; and sheet-mate pages against other sheets. That separates "same page" from "same sheet".
Error range by re-drawing sheet units inside each section.

### 5. HANDS2.md natural contrasts (step 3)

Keep the side-minus-side differences of `src/hands2_run.py` (`diff_stats`). Give each difference a range that allows
for sheet-to-sheet variation as well as page-to-page (a sheet term and a page-inside-sheet term), and replace the
whole-page shuffle check with a whole-sheet shuffle between the two sides. Sides with fewer than three sheet units are
"cannot tell". Then recount which of the 6 within-scribe section changes still pass Holm.

Smaller, not ranked: the same-leaf agreement in CLAIMS row 49 cannot be settled by a re-run of the old test; it needs
the planned "one face, one sitting" comparison already in BACKLOG.md (pages on one sheet against each other). The row-label
page question (N9) cannot be re-run usefully on two sheets.

Every error range that re-draws or leaves out single pages (TIE.md, GRID.md, NEIGHREP.md, the line-maker and cipher
ranges) would be a little wider with sheets as units. None of these is likely to change a verdict, so no re-run is
proposed; new tests should simply resample sheets from now on.

## What the sheet finding does not disturb

- The tie between neighbouring words, its size in A and B, and the `y` then `q` pair (TIE.md, GRID.md).
- The cut of the tie at the line end, and the word-level line-break test with wrapped prose (TIE.md, LINEBREAK.md,
  UNDRESS.md).
- The line-start habit (a line avoids the first sign of the line above) and the line-start order (LINESTARTS.md).
- First-line and first-word effects: the tall sign on a paragraph's first word, `p` and `f` on the first line, the
  extra front sign on line-first words (OPENER.md, SWAP.md, UNDRESS.md).
- Line-end effects: words ending in `m` at line ends, and the A-against-B gap in it (CURRIER-A.md).
- `sh` early and `t` late along the line (PLACE.md), which is worked out inside each page.
- Near copies and look-alikes against shuffles of each page's own words (NEARCOPY.md, GEOMETRY.md, UNDER2.md).
- The repeat of the word just before as a ratio to a page's own shuffle (FAVOURITES.md, NEIGHREP.md).
- Everything measured on known-answer texts (the benchmarks, Copiale, the planted proofs).

## Limits

- I read write-ups and code; I re-ran nothing, and worked out no statistic on the manuscript. The only thing counted
  was which leaves share a sheet, from the public leaf lists, `data/structure/bifolios.tsv` and `data/tie_split.json`.
- Some write-ups describe their shuffles loosely. Where the code was not checked, the rating rests on the write-up's
  words. I checked the code for STROKES, HANDS, HANDS2, the leaf and section scripts, PAGETAIL, PLACE, LABELREF, the
  recipe and row-label cores, and the cipher range. I did not open the held-back run code; its claims are rated from
  the plan's text.
- "May be weakened" is a judgement about margins, not a recount. Some items rated "needs a re-run" may well survive.
- The sheet finding is itself a lead, mainly in Currier A. If it fails to hold, the concerns here shrink, but splitting
  by sheet would still be the safer habit, because both sides of one leaf are certainly not independent.
- Pages on fold-outs and gatherings with lost or out-of-order sheets (8, 13, 19, 20) make "sheet unit" fuzzy in places.
- I'm not sure the README's 37 items are counted the way the project would count them; untested questions are
  included and rated "not affected".

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046
- Gatherings and sheets: the quire description on voynich.nu, https://www.voynich.nu/descr.html , as carried in
  `data/structure/bifolios.tsv`.
- Scribe hands: L. F. Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- Holm correction: S. Holm, 1979, https://www.jstor.org/stable/4615733
- Everything else is the project's own write-ups and code named above. Written with Claude Opus.

AI wrote and ran this, and no person has checked it.
