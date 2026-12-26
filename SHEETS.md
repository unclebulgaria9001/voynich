# Do the page spelling settings go with the section, the place in the book, or the folded sheet?

Exploratory. No decoding. Open pages only. Currier B first (one of the book's two writing styles), then Currier A.

## The short answer

**Section against place in the book: we cannot tell them apart.** In Currier B each section is one or two long runs
of pages, so "which section" and "how far into the book" carry almost the same information. A smooth drift along
the book explains about as much as section does, and neither adds clearly to the other.

**The folded sheet: a weak sign that it matters, not proof.** In Currier B the two leaves of one folded sheet
(conjugate leaves) agree on their settings more than other pairs of leaves in the same gathering, even though they
sit further apart in reading order. The planned test gives p 0.06, so it is not clear of chance by itself. A check on
ranks gives p 0.01.

**Gathering joins: no answer.** Only one join in Currier B (and two in Currier A) has the same section on both sides
with both pages present. Nothing could have been seen.

**One firm fact about sheets:** the coarse setting, Currier A or Currier B, is shared by the two leaves of a sheet
every time (27 of 27 pairs), against 82% for other leaf pairs in the same gathering.

## Why this was checked

[PAGETAIL.md](PAGETAIL.md) found that each Currier B page leans one way on four two-way spelling choices (`-ain` or
`-aiin`, one e or two, first gallows k or t, first bench ch or sh). [HANDS.md](HANDS.md) found that this follows the
section of the book far more than the scribe, and that the agreement between the two sides of a leaf mostly goes
away once section is allowed for. The model panel ([ROUND11.md](ROUND11.md)) asked for three tests: do the two
leaves of one folded sheet agree, do settings jump where one gathering ends and the next begins, and is the cause
the writing or a source that drifted.

A gathering (quire) is a stack of folded sheets sewn together. Each folded sheet (bifolio) makes two leaves, one in
the first half of the gathering and one in the second half. So the two leaves of one sheet are far apart in reading
order, unless the sheet is the middle one. If sheets were written flat, before folding, the two leaves of a sheet were
written at about the same time. Reading order would then not predict agreement, but the sheet would.

## What was done

1. A table of which leaves share a sheet and which gathering each is in, for all 116 leaf numbers:
   `data/structure/bifolios.tsv`, made by `src/structure_build.py`, with its source in
   `data/structure/README.md` (the quire pages of voynich.nu). For every open page it agrees with the gathering and
   sheet tags in the transliteration. Leaves with fold-out panels are marked and left out of the sheet tests.
2. Section against place in the book. The trend is a smooth curve (a cubic) in leaf number. Null tests: section
   labels moved as whole runs of pages; pages shuffled inside their section. 2,000 shuffles each.
3. Sheet test. Each section's mean is taken out of each page's rate; a leaf's value is the mean of its pages.
   Conjugate pairs are compared with other pairs of leaves in the same gathering. Null: leaves shuffled inside their
   gathering, all four settings moving together, 5,000 times.
4. Gathering joins: inside one section, the jump in rate from the last page of a gathering to the first page of the
   next, against the jump from a back page to the next front page inside a gathering.

Pages with 15 or more cases of a choice are used, each page weighted equally. Sections with fewer than 4 usable pages,
and the "text only" pages (which are not a section by content and are spread over several gatherings), are left
out. Program: `src/sheets_run.py`. Numbers: `results/sheets.json`.

## Section against place in the book (Currier B)

Shares of the page-to-page variation. Pages: 46 for the first two settings, 57 for the last two. Sections used:
herbal, balneological, stars.

| Setting | Smooth trend alone | Section alone | Both | Section beyond trend (chance) | Trend inside sections (chance) |
|---|---|---|---|---|---|
| `-ain` / `-aiin` | 24% | 31% | 33% | 12% (0.66) | 4% (0.49) |
| one e / two e | 47% | 47% | 49% | 4% (0.33) | 3% (0.76) |
| k / t | 7% | 3% | 9% | 2% (0.84) | 6% (0.44) |
| ch / sh | 32% | 35% | 41% | 14% (0.34) | 9% (0.24) |

"Chance" is the share of shuffles that did as well. A degree-5 curve gives the same picture.

**Reading.** The trend and the section explain nearly the same thing. What section adds beyond the trend is no more
than random relabelling of the runs adds. In Currier B there are only four runs of same-section pages (herbal,
balneological, herbal again, stars), so this null has only a dozen distinct arrangements: the test cannot separate
the two at all, whatever the truth. Inside one section, page order adds little. Two straight-line drifts inside a
section look like more than chance: ch / sh falls through the stars pages (r −0.50, chance 0.03), and `-aiin` falls
through the Currier B herbal pages (r −0.54, chance 0.06). These are 2 of 12 such checks.

## The sheet test (Currier B)

28 leaves, 10 conjugate pairs: f33+f40, f34+f39, f57+f66, f75+f84, f77+f82, f78+f81, f104+f115, f106+f113,
f107+f112, f108+f111. None is the middle sheet of its gathering as first made, though f108 and f111 now face each
other because the middle sheet is lost. Conjugate leaves are on average 6.4 leaf numbers apart; other same-gathering
pairs 4.2.

| Setting | Conjugate pairs: r | Other same-gathering pairs: r | Two sides of one leaf: r |
|---|---|---|---|
| `-ain` / `-aiin` | 0.11 (9 pairs) | −0.16 | 0.62 (20 pairs) |
| one e / two e | 0.54 (8) | −0.12 | 0.15 (20) |
| k / t | 0.21 (10) | −0.13 | 0.27 (25) |
| ch / sh | 0.27 (10) | −0.10 | 0.57 (25) |
| Mean of the four | **0.28, chance 0.06** | | 0.40 |

The "other pairs" values are below zero partly by construction: taking out a section mean inside a small group
pushes members apart. The shuffle allows for that (its mean for conjugate pairs is 0.03).

- Conjugate minus other pairs: 0.41, chance 0.06.
- With ranks instead of values: mean conjugate r 0.36, chance 0.01.
- Leaving out any one pair: mean conjugate r between 0.24 and 0.37.
- Taking out a straight-line effect of how deep a sheet sits in its gathering: 0.25, chance 0.08.
- Keeping the "text only" pages as a section: 0.25, chance 0.06.
- Same face of the sheet (for example f33r with f40v, printed side by side on the flat sheet) against the other
  face (f33r with f40r): no steady difference in any setting.

**How big an effect could this test see?** Simulated with the same pairs: if each setting had a true conjugate r of
0.3, the test would reach p 0.05 about 36% of the time; at 0.5, 78%; at 0.7, nearly always. That treats the four
settings as unrelated, which they are not quite, so the real power is somewhat lower. A sheet effect as strong as the
two-sides-of-a-leaf effect (about 0.4) would be missed roughly half the time.

**Reading.** All four settings point the same way, conjugate leaves agree more than other leaves of the same
gathering, and they do so although they are further apart in reading order. That leans toward the sheet as a unit of
writing, not reading order. But the planned test is at p 0.06, there are only 10 pairs, and about 60 p-values were
computed in this study, so it is a lead, not a finding.

## Gathering joins

| Language | Join pairs usable | Result |
|---|---|---|
| Currier B | 1 (f40v to f41r) | Jumps of 0.5 to 1.1 page spreads, like the jumps inside gatherings (0.4 to 0.9) |
| Currier A | 2 (f16v to f17r, f24v to f25r) | k / t: 1.25 against 1.23 inside; ch / sh: 0.45 against 1.01 |

Most joins are lost to held-back leaves, missing leaves, a change of section or a change of language. **With one or
two pairs, only a jump several times the usual size could have shown up.** None did, but this is no evidence either
way.

## Currier A

Currier A barely has page settings ([PAGETAIL.md](PAGETAIL.md)), and two of the four choices are too rare on A pages
(10 to 26 usable pages; 1 or 2 conjugate pairs).

- Section against trend: nothing separable (herbal and pharmaceutical only; one e / two e has 10 pages).
- Sheet test, 37 leaves, 13 conjugate pairs (4 of them middle sheets, which are neighbours in reading order): mean
  conjugate r 0.34, chance 0.03, but it rests on k / t (r 0.54) and ch / sh (0.14) only. Taking out the depth of the
  sheet in its gathering drops it to 0.19, chance 0.14. In Currier A the leaf value does go with sheet depth (r about
  0.3 for three settings), so part of the conjugate agreement may be "outer sheets against inner sheets".
- One unplanned result: for k / t, pages on the same face of a sheet agree (r 0.62) and pages on opposite faces do not
  (0.05), chance 0.045. One of eight face checks, not seen in Currier B, so probably chance.
- Power: a true conjugate r of 0.5 would be seen 63% of the time.

## Language by sheet

Counting every open leaf whose pages are all one language: the two leaves of a sheet share their Currier language in
27 of 27 pairs. Other pairs of leaves in the same gathering share it in 125 of 152 (82%). If conjugate pairs matched at
82%, all 27 matching would happen about 1 time in 200. This is very likely already known to specialists (mixed
gatherings in the herbal section are made of whole A sheets and whole B sheets); I'm not sure who first wrote it down.

## What each result favours

| Question | Favours |
|---|---|
| Section or place in the book? | Cannot tell: in Currier B they are nearly the same thing |
| Drift with page order inside a section? | Mostly no; two possible drifts out of 12 checks |
| Do the two leaves of a sheet agree beyond section? | Leans to the writing (sheets written as units), weakly: p 0.06 |
| Same face of the sheet? | Cannot tell; no steady pattern |
| Jumps at gathering joins? | Cannot tell: one or two usable joins |
| Language A or B by sheet? | The sheet is a unit of writing for the coarse setting: 27 of 27 |

"Source material that drifted" fits the data only if the source was itself laid out sheet by sheet with the
manuscript, or the copying followed the parchment sheets rather than the reading order. A source that drifted in
reading order would make neighbouring leaves agree and conjugate leaves (far apart) disagree; Currier B shows the
opposite lean.

## A side note on HANDS.md

With the "text only" pages and fold-out panels left out, the two sides of one leaf agree more, once section is taken
out, than HANDS.md reported: `-ain` / `-aiin` r 0.62 (HANDS.md: 0.24), ch / sh 0.57 (0.52), k / t 0.27 (0.24),
one e / two e 0.15 (0.17). The difference comes from the "text only" pages and fold-out panels. For example f76r, a
"text only" page inside the balneological gathering, was compared in HANDS.md with the mean of the other "text only"
pages, most of them on the big fold-out sheet, while its other side, f76v, was compared with the balneological
mean. I have not checked which single pair matters most. So the same-leaf link beyond section may be real for `-ain` / `-aiin` as well as ch / sh.

## Caveats

- Few pages: 46 to 57 Currier B pages, 10 conjugate pairs, 1 usable gathering join. Many held-back leaves fall in
  just the places that matter (f31, f36, f42, f44 to f51, f80, f83, f99, f102, f105, f114, f116).
- The bound order is today's order. Some sheets may have been bound in a different order from the one they were
  written in, which would blur all order-based tests.
- The sheet table comes from one researcher's description of the quires (two typings of it agree). Quire 8's lost
  middle, the f85 / f86 sheet and quire 19 are the least certain; fold-out leaves were left out.
- Hand and gathering overlap (each gathering here has mostly one scribe). Shuffling leaves inside a gathering
  allows for that, but it cannot separate "same sheet" from anything else that two conjugate leaves share, such as
  being written as a pair for some reason of content.
- About 60 p-values were computed across both languages (listed in `results/sheets.json`). No correction for this
  is made. One transliteration.

## Sources and credit

- **Quires and sheets:** voynich.nu quire description, https://www.voynich.nu/descr.html , the visual collation
  https://www.voynich.nu/layout.html , and the per-quire pages such as https://www.voynich.nu/q13/index.html and
  https://www.voynich.nu/q20/index.html (full list in `data/structure/README.md`).
- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **Hand of each page:** Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich
  Manuscript", *Manuscript Studies* 5(1), 2020, as carried in the transliteration file.
- **Currier's two "languages":** Prescott Currier's 1976 observations, described at https://www.voynich.nu .

AI wrote and ran this, and no person has checked it.
