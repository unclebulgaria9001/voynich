# Returns plan: do uncommon words come back far away? (DRAFT, NOT RUN)

*Written 28 December 2026 (UTC). DRAFT, NOT RUN. Nothing on this page was measured on the manuscript's text. The
manuscript was used only for its layout (how many pages, words on each page, which pages share a folded sheet,
section and Currier language of each page) and for a plain word-count list used to build made-up texts. No word is
given a meaning.*

## The question

Does an uncommon word come back at a distance, the way a topic word does in a real book (used in one place, then
again many pages later in a separate clump), or do its uses only sit near one home, the way copied or habit-made
words do? A real book about plants or recipes should show returning words. Text made by copying nearby words, or by
a habit that drifts sheet by sheet, should not. This is the test asked for in section 3 of
[REVIEW-2026-12-28.md](REVIEW-2026-12-28.md). It replaces the flawed Round 21 attempt
([ROUND21-RESULT.md](ROUND21-RESULT.md), see the correction at its top).

```
  pages of the book, in order  ->

  [1] comes back (topic word)
      . . x x x . . . . . . . . . . . . . . . x x . x . . . .
          \___/                                \_____/
          home                    gap           second home
                          (10 pages or more, no folded sheet shared)

  [2] stays near home (copied or habit-made word)
      . . . . . x x x x . x . . . . . . . . . . . . . . . . .
                \_______/
                  home     (a stray use far away is a "leak", not a second home)

  [3] spread evenly (common little word)
      . x . . x . . x . . . x . . x . . . x . . x . . . x . .
      (no home at all)
```

## The statistic, exactly

All of it is in `src/returns_core.py`. The text is laid on the manuscript's pages in book order. Only paragraph
lines count (labels, rings and radii are left out).

1. **Merge the page spelling choices first.** In the manuscript's alphabet, four spelling choices vary by page and by
   folded sheet (claim 4 and test H1a in [HELDBACK-RESULT.md](HELDBACK-RESULT.md)). Each word is set to the first
   form of each: `-aiin` written `-ain`; two `e` before `-y` or `-dy` written as one; the first `t` written `k`; the
   first `sh` written `ch` (the definitions of `src/pagetail_run.py`).
2. **Uncommon words** are word forms used 5 to 30 times in the text being tested.
3. **One home.** For each word, every run of pages that starts and ends on a page holding the word is tried as its
   "home": the word has one rate of use inside the run and another outside it. The best fit is the home. (This is
   the scan statistic used for finding disease clusters, Kulldorff 1997.)
4. **Second home.** A second run is allowed only if it is at least 10 pages away from the home on both sides, none of
   its pages is on a folded sheet that any home page is on, it holds at least 2 uses, and both runs are denser than
   the rest of the book. The gain in fit from adding it is R (natural log scale).
5. **A word returns** when R is 4 or more.
6. **Returning share** = the share of uncommon words that return.
7. **Expected share** = the same share when each word's uses are drawn again, 10 times, from its own one-home model
   (its home rate inside its home, its leak rate everywhere else).
8. **The figure: excess = returning share minus expected share.** Zero means "no more second clumps than one home
   plus scattered leaks would give".

How this improves on the sketch in the review, and why:

- **Pages, not sheets, as the unit, with sheets as a guard.** The open pages make only 46 folded sheets (Currier B:
  19, the star pages: 6), too few to find clumps on. So clumps are found on pages, and a second clump may not share
  any folded sheet with the first. A word sitting on the two leaves of one sheet (far apart in page order) therefore
  never counts as returning.
- **The "shuffle inside each sheet" reference was dropped.** With the sheet as the guard, shuffling words inside a
  sheet changes nothing the statistic can see, so it would always give the same answer as the text itself. Each
  word's own one-home model takes its place: it keeps how clumpy that word is and asks only whether there is a second
  clump. This is the "one home region plus leak" model the brief suggested.
- **The full-shuffle reference is still reported** (column "shuffled" in the results files) but does not enter the
  verdict, because almost every text, with or without a message, beats it.

## The texts used for the proof

Made by `src/returns_texts.py`, scored by `src/returns_proof.py`, read by `src/returns_decide.py`. Every text is cut
to the size of the sample being tested and poured onto the manuscript's own pages in order.

**With a message.** Every book in `data/compare/` long enough for the sample (the `.train` copies left out): 29 books
at full size, 33 to 46 for the smaller samples. Herbals, recipe and medical books among them:
`latin_0077_plants_pliny.txt`, `greek_0065_plants_dioscorides.txt`, `german_1350_plants_megenberg-bavarian.txt`,
`german_1550_plants_roesslin.txt`, `german_1611_plants_mattioli.txt`, `italian_1568_plants_mattioli.txt`,
`french_1557_plants_dodoens.txt`, `french_1393_recipes_menagier.txt`, `czech_1877_recipes_trivaldova.txt`,
`latin_0030_medicine_celsus.txt`, `latin_1521_medicine.txt`, `spanish_1545_medicine_sevillana-medicina.txt`, and for
the smaller samples also `latin_1070_herbal_verse.txt`, `french_1771_plants_rousseau.txt`,
`latin_1753_catalogue.txt`, `french_1490_recipes_taillevent.txt`, `italian_1350_recipes_cucina14.txt`,
`latin_0400_cookery.txt`, `greek_0400bc_medicine_hippocrates.txt` and others. The other books (chronicles, law,
verse, a novel, a grammar, philosophy, scripture) are in other languages again: Arabic, Catalan, Czech, Finnish,
French, German, Greek, Hebrew, Italian, Latin, Occitan, Spanish, Venetian. Sources are listed in
[SOURCES.md](SOURCES.md).
Each book was scored plain; with sheet-by-sheet spelling habits planted (four common letters written in a variant
form at a rate that belongs to the sheet), with and without the merge; enciphered by a simple letter-for-sign swap
(which keeps words, so it scores exactly as plain, as a check); and enciphered by a homophonic cipher (each letter
written as one of up to three sign groups chosen at random each time, after `src/attacks/group_dict_hard_maker.py`).

**With no message.** Six makers, six seeds or stretches each, each with the manuscript's four spelling habits planted
sheet by sheet at strength 0, 1 (the page spread reported for Currier B in `results/pagetail.json`, less what chance
gives) and 2, each scored with and without the merge:
the copy-and-change maker (`src/controls.py`, `self_copy`, after Timm and Schinner); the line maker, version 5 full
(`src/line5_make.py`); the two outside fakes `voynich-like-markov.txt` and `voynich-like-volvelle.txt`
(`data/outside/karolrybak_voynichese/corpus/`); a text drawn word by word from the manuscript's word counts; and a
text whose word rates wander slowly along the book with no topics. The published copy-and-change sample
(`data/timm_schinner/generated_text.txt`) is only 10,900 words long, so it was used for the smaller samples only.

**Planted returns.** The word-count text and the line maker, with habits planted and merged, and then 2%, 5%, 10% or
20% of their uncommon words moved into two far-apart clumps on different sheets. Ten repeats each.

**Halves.** Books alternate by file name, makers by seed, planted texts by repeat. The pass marks were fixed on the
first half only; the error rates below are on the second half, which played no part in fixing them.

## The proof: real books against no-message texts

The figure is the excess (returning share minus expected share), merge on, as the real run would use it. Ranges are
lowest to highest over both halves. "Copy-and-change" is the project's maker; the published sample is shown apart.

| Sample (words, pages) | Real books | Copy-and-change | Published copy sample | Line maker | Markov fake | Wheel fake | Word-count text | Wandering-rate text |
|---|---|---|---|---|---|---|---|---|
| Whole book (27,455 words, 159 pages) | 0.05 to 0.23 | 0.21 to 0.26 | too short | -0.07 to -0.04 | 0.04 to 0.07 | -0.08 to -0.04 | -0.08 to -0.04 | -0.04 to 0.00 |
| Currier A (8,227, 84) | 0.00 to 0.23 | 0.19 to 0.25 | 0.18 | -0.06 to 0.01 | 0.00 to 0.11 | -0.06 to 0.00 | -0.08 to 0.00 | -0.05 to 0.00 |
| Currier B (18,714, 66) | 0.02 to 0.20 | 0.16 to 0.23 | too short | -0.06 to -0.01 | 0.01 to 0.07 | -0.04 to 0.00 | -0.05 to -0.02 | -0.03 to -0.02 |
| Plant pages (8,376, 96) | 0.01 to 0.25 | 0.14 to 0.25 | 0.18 | -0.09 to -0.01 | 0.02 to 0.08 | -0.07 to 0.00 | -0.09 to -0.01 | -0.08 to 0.00 |
| Star pages (9,479, 20) | -0.01 to 0.05 | 0.02 to 0.07 | 0.02 | -0.01 to 0.00 | -0.01 to 0.01 | -0.01 to 0.00 | 0.00 | -0.01 to 0.01 |
| Bathing pages (4,850, 15) | 0.00 to 0.02 | 0.00 to 0.03 | 0.04 | 0.00 | 0.00 to 0.01 | 0.00 to 0.01 | 0.00 to 0.01 | 0.00 to 0.01 |
| Jar pages (1,507, 10) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Note: at the time of writing, 11 of the 80 whole-book planted-return texts were still running; every one of the
69 finished was below the no-message top mark. Run `src/returns_decide.py` again when they end.

Other things the proof showed:

- **The merge matters.** With sheet-by-sheet spelling habits planted and the merge left off, the no-message figures
  rose by about 0.02 to 0.05 (the highest at full size from 0.26 to 0.29). With the merge on, the planted habits
  made no difference at all. That last part is a check that the code works, not a finding: the habits were planted
  on exactly the four choices the merge undoes. Spelling habits we do not know about would not be undone.
- **The homophonic cipher is invisible to this test** (-0.04 to 0.09 at full size). When each letter can be written
  several ways, a word is spelled differently each time and no word can come back. A letter-for-sign swap scores
  exactly as the plain book, as it should.
- **Planted returns were never found above the no-message top mark** at full size, Currier A, plant pages or bathing
  pages, even at 20% of uncommon words (whole book, 20%: 0.04 to 0.09, against the copy-and-change top of 0.26). On
  the star pages, where the marks are lower, 10% planted was found 9 times in 10 and 20% every time.
- **Against the makers that do not copy**, real books do stand apart at full size: every real book scored 0.05 or
  more, every line-maker, wheel and word-count text -0.04 or less. Only copy-and-change (and, on smaller samples, the
  Markov fake) reaches the real-book range.

## Do they separate? No.

**Real books and no-message texts overlap in every sample.** The copy-and-change texts score as high as the real
books, or higher, everywhere. The reason is plain once seen: in copy-and-change, a word form dies out and is later
made again by the same small change of a similar word somewhere else, and is then copied a few times there. That is a
second clump, far away, with no message behind it. So "words come back far away" is not a sign of a message when the
text could have been made by copying and changing.

## Pass marks, fixed from the proof (fix half only)

Whole book: highest no-message 0.263, lowest no-message -0.075; lowest real book 0.049, highest real book 0.202.

- "Lead": the figure is above 0.263 and between 0.049 and 0.202. No figure can do both, so "lead" is impossible.
- "Nothing": the figure is between -0.075 and 0.263. Not allowed, because planted returns were never found 8 times in
  10 at any strength tried.
- "Cannot tell": anything else.

On the untouched check half these marks called 28 of 28 real-book texts "nothing" and 0 "lead"; of 54 no-message
texts, 0 "lead", 48 "nothing" and 6 "cannot tell". Currier A: 0 of 40 real books "lead"; Currier B: 0 of 32; plant pages: 0
of 40; star pages: 0 of 40; bathing pages: 0 of 44. A test that calls every real book "nothing" cannot judge the
manuscript.

## Recommendation: DO NOT RUN

The real run below is written down so the plan is complete, but the proof says it should not be done in this form,
in any sample. That is a useful result: the review's "one test to run next" cannot tell a message from
copy-and-change at the manuscript's size.

Which samples are big enough, setting the overlap aside: the whole book, Currier A, Currier B and the plant pages hold
200 to 600 uncommon words each and are big enough to measure. The star pages (6 sheets, 20 pages) and bathing pages
(5 sheets, 15 pages) are too small for the 10-page gap and the no-shared-sheet rule: almost no word can have a second
clump at all. The jar pages (2 sheets, 10 pages) are far too small: every text scores 0.

## What would be run on the manuscript (if a later version passes its proof)

`src/returns_ms.py`, once, written and NOT RUN. It refuses to start unless a published, non-draft `RETURNS-PLAN.md`
exists and it is given `--once`. It reads text only through `loader.load()` (open pages, paragraph lines), checks the
pages and word totals against the proof's layout, applies the merge, and scores only the samples whose proof said
"run": at most 6 (whole book, Currier A, Currier B, plant pages, star pages, bathing pages), so at most 6 tests on
the book. With this proof it would score none.

## What each verdict would and would not show

- "Lead" would show uncommon words come back in separate far-away clumps more than any no-message maker tried can
  make. It would not show what the words mean, which language, or that there is a cipher.
- "Nothing" would show the words come back no more than text made without a message does. It would not rule out a
  message hidden by a cipher that respells words, or one with very few returning topics.
- "Cannot tell" says the proof's marks do not reach that far.

## Limits

- The copy-and-change maker used here (`self_copy`) changes most of the words it copies. Gentler settings might score
  lower, but the published sample (0.18 on the samples it covers) is in the same place, so this is not just one
  setting.
- Six seeds per maker and 29 full-length books; the ranges could widen with more.
- The 10-page gap, the cut of 4 for a return and the 5-to-30 band were set before the proof and not tuned. A different
  choice might do better, but would need a new proof on fresh seeds.
- The search for a second home is greedy, so it can miss the best pair of clumps.
- One idea was tried quickly and dropped: counting whether returning words share the same pair of places (topics
  come back together). With the simple shuffle used it did not separate anything, and no figure from it is used.
- A possible next step, untested: ask whether the first use in a second clump has a one-sign-different word just
  before it. Copy-and-change remakes a word from a near neighbour; a topic word coming back need not.

## Sources and credit

Real books: the `data/compare/` files named above, credited in [SOURCES.md](SOURCES.md). Outside fakes:
`data/outside/karolrybak_voynichese/corpus/voynich-like-markov.txt` and `voynich-like-volvelle.txt` (see that
folder's notes). Copy-and-change: T. Timm and A. Schinner (2020), "A possible generating algorithm of the Voynich
manuscript", Cryptologia 44(1), and their published sample `data/timm_schinner/generated_text.txt`. The scan
statistic: M. Kulldorff (1997), "A spatial scan statistic", Communications in Statistics: Theory and Methods 26(6).
Sheet table: `data/structure/bifolios.tsv` (from voynich.nu). Transliteration used only for layout and word counts:
Zandbergen and Landini, through `src/loader.py`.

## Files

`src/returns_layout.py`, `src/returns_core.py`, `src/returns_texts.py`, `src/returns_proof.py`,
`src/returns_decide.py`, `src/returns_ms.py` (not run). Results: `results/returns/` (`layout.json`,
`wordcounts.json`, `proof_*.jsonl`, `decision.json`).

AI wrote this plan and ran the proof, and no person has checked it.
