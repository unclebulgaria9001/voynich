# Does Currier A work the same way as Currier B?

Exploratory. No decoding. Open pages only. Currier A and Currier B are the book's two writing styles ("languages"),
first told apart by Prescott Currier in 1976. Almost every result on this site so far was measured on Currier B.

*Correction, 27 December 2026:* read "three clear exceptions" below as three apparent ones. They come from about 140 comparisons with no
correction for running many, and Currier A is mostly one section and one scribe, as the caveats on this page say.

## The short answer

**Mostly yes, with three clear exceptions.** The line works as a unit in both styles: the tie between neighbouring
words, the special dressing of the first word and first line, the drift of spellings along a line, and the way
once-only words relate to their page all show up in Currier A as well.

The three places where Currier A really behaves differently, even after allowing for its smaller size:

1. **Currier A has no clear page setting for the word ending.** In Currier B a page leans to `-ain` or `-aiin` and
   unrelated words on the page follow. Currier B cut down to Currier A's size still shows this; Currier A does not.
2. **Currier A has no extra near copies from the lines above.** Currier B has a small excess over chance; Currier B
   cut to A's size still shows it in 99.5% of 2,000 draws; Currier A's excess is a third of B's, below every draw.
3. **Words ending in m are much less tied to the line end in Currier A.** In B about 8 in 10 such words end their
   line; in A under half do. This held inside the herbal section alone and on a second transliteration.

Two more were already known: the tie between neighbouring words is about half as strong in A, and on a paragraph's
first line A puts p or f in place of t or k, where B adds it on top ([SWAP.md](SWAP.md)).

For a Currier A text-maker this means: keep the line machinery of the Currier B maker, but drop the page ending
setting, drop extra copying from the lines above, weaken the line-end pull on m words, swap (not add) p and f on the
first line, and give each page more of its own words.

## How this was done

- **Step 1.** Every result file that already reports Currier A was read (no heavy script was re-run).
- **Step 2.** Four tests that had been run on B only were copied into new scripts and run on A: the once-only word
  test, the drift of spellings along a line, 24 counted claims from the second blind reading, and the section and
  page-order tests on the four spelling settings.
- **Step 3.** For each result that was "not shown" in A, Currier B was cut down to A's size many times and the same
  test was run on each cut. If B's own effect survives most cuts, A was big enough to show a B-sized effect.
- Currier A has 84 open pages and 8,227 words of paragraph text; Currier B has 66 pages and 18,714 words. A is mostly
  herbal pages (71 of 84) and nearly all one scribe (82 of 84 pages are hand 1).

New programs (in `src/`): `a_once_run.py`, `a_margin_run.py`, `a_claims_run.py`, `a_settings_run.py`,
`a_power_run.py`, `a_power_linebreak.py`, `a_check_run.py`. Numbers: the matching `results/a_*.json` files.

## 1. Result by result, Currier B against Currier A

"Same" means the same kind of effect is found in both. "Different" means A clearly differs, even at its own size.
"A too small to tell" means B cut to A's size would usually miss B's own effect too.

| Result | Currier B | Currier A | A text behind it | Verdict |
|---|---|---|---|---|
| Page leans to `-ain` or `-aiin`, and stems on a page move together ([PAGETAIL.md](PAGETAIL.md)) | r 0.65 (z 8.5); page spread z 34 | r 0.13 (z 0.9); spread z 2.7 | 29 pages, 1,111 words with the choice | **Different** (see step 3) |
| Page leans to one e or two | r 0.48 (z 8.1) | r 0.22 (z 1.1) | 13 pages, 675 words | A too small to tell |
| Page leans to k or t | r 0.41 (z 8.3); spread z 15 | r 0.20 (z 1.7); spread z 10 | 81 pages, 2,767 words | Spread same; moving together too small to tell |
| Page leans to ch or sh | r 0.48 (z 7.9); spread z 25 | r 0.34 (z 3.9); spread z 6.7 | 83 pages, 3,610 words | Same, a little weaker |
| Settings go with the section of the book ([HANDS.md](HANDS.md)) | One e / two e 46% and ch / sh 37%, also with whole sheets kept together; -ain / -aiin 32% and k / t 22% cannot be told from pages on one sheet being alike | k / t 25%, also with whole sheets kept together (chance 0.0033, [RESHEET-RESULT.md](RESHEET-RESULT.md)); others not clear | Herbal 71 pages against pharmaceutical 10 | k / t clear in A, cannot tell in B; the rest A too small to tell |
| Two sides of a leaf agree, section allowed for | ch / sh r 0.52 (chance 0.002); others weak | ch / sh r −0.05; k / t r 0.13 | 40 to 42 leaf pairs | Different for ch / sh (moderate); rest same (weak in both) |
| Settings follow the scribe ([HANDS.md](HANDS.md)) | Mostly not | Cannot be tested | 82 of 84 pages are one hand | Cannot be tested |
| Near copies from the 3 lines above, beyond chance ([NEARCOPY.md](NEARCOPY.md)) | 1.04 times chance (z 5.7) | 1.01 times (z 1.3) | 84 pages, 7,152 words | **Different** (see step 3) |
| Near copies do not sit under their source ([UNDER.md](UNDER.md)) | Close 19.2% (near) and 18.4% (far), random 16% | 20.4% and 21.2%, random 18.5% | 2,494 near pairs | Same |
| Tie between neighbouring words, inside a line ([TIE.md](TIE.md)) | 0.25 bits (range 0.23 to 0.28) | 0.14 bits (0.11 to 0.18) | 40 pages, 3,308 words (second half) | Same kind; **A about half as strong** |
| The sign-level tie stops at the line end | Line end tie −0.06 of the inside value | −0.30 of the inside value | 933 line ends | Same |
| The word-level link stops at the line break ([LINEBREAK.md](LINEBREAK.md)) | 24% crosses; below 99.5% of draws | Cannot tell (within-line link itself not clear) | 1,015 breaks | A too small to tell (see step 3) |
| A line avoids the first sign of the line above ([LINESTARTS.md](LINESTARTS.md)) | 0.67 times chance | 0.45 times chance | 767 line pairs | Same (stronger in A) |
| Paragraph's first word gets a tall sign ([OPENER.md](OPENER.md)) | 87% start with one; z 21 | 85%; z 13 | 166 paragraphs | Same |
| First line packed with p and f ([SWAP.md](SWAP.md)) | 0.17 per word against 0.01 | 0.20 against 0.01 | 247 first-line p or f words | Same |
| The p replaces a t or k, or is added ([SWAP.md](SWAP.md)) | Added: tall signs per word rise 0.51 to 0.65 | Replaces: 0.45 to 0.49, t and k fall 0.43 to 0.29 | 247 words | **Different** (already known) |
| Dressing undone, the line is still a fresh start ([UNDRESS.md](UNDRESS.md)) | Yes | Not run | Too few breaks | A too small to tell |
| Once-only words have a commoner relative on their own page (new: `a_once_run.py`) | 34% against 22% on another page | 27% against 15% | 84 pages, 1,872 once-only words | Same |
| The commoner relative comes first on the page (new) | 68.6%; random order 67.7% | 59.7%; random order 62.4% | 506 cases | Same (no order effect in either) |
| `t` commoner late in a line, `sh` early (new: `a_margin_run.py`) | r +0.13 and −0.15 (both p 0.0005) | r +0.10 and −0.11 (both p 0.0005) | 1,869 and 2,585 words | Same |
| `-aiin` or two e pile up at the right margin | No | No (r −0.03 and +0.02) | 706 and 532 words | Same |
| Narrow letters and long forms, strokes in the ink ([WIDTH.md](WIDTH.md), [STROKES.md](STROKES.md)) | Measured | Not measured | Glyph-map and stroke tools are set up for B | Not tested |

PAGETAIL.md gives "r" for how strongly different word stems on a page lean the same way, and "z" for how far a value
stands above shuffles (above about 3 is clear).

## 2. The counted claims, on the real text

These are the claims from the second blind reading ([BLIND4.md](BLIND4.md)) that need only the real text. There they
were counted on 15 Currier B sheets; here on all of Currier A and all of Currier B. Because some depend on how much
text there is, B was also cut to A's size (8,227 words) 200 times; the range is the middle 95% of those cuts. The
last column repeats the comparison inside the herbal section only, with both cut to 2,063 words, so the section
cannot explain it. Program `src/a_claims_run.py`, numbers `results/a_claims.json`.

| Claim | Currier A | Currier B | B at A's size | Inside the herbal section |
|---|---|---|---|---|
| Share of q signs that start their word | 99.3% | 99.5% | 99.2% to 99.8% | Same |
| p or f words outside a paragraph's first line, per 1,000 words | 5.9 | 11.7 | 9.1 to 14.4 | A lower (4.7 against 19.9) |
| p or f words on a paragraph's first line, per 1,000 words | 177 | 198 | 180 to 222 | A lower (183 against 251) |
| Words ending in m that are not last in their line | 54% | 19% | 13% to 25% | A higher (53% against 31%) |
| How much likelier an m word is to end its line than any word | 3.4 times | 7.5 times | 7.0 to 8.1 | A lower (3.2 against 6.3) |
| Share of a line's words also in the line above | 5.6% | 6.5% | 5.7% to 7.3% | Ranges overlap |
| Different words per 1,000 words | 327 | 222 (all of B) | 270 to 304 | Ranges overlap (457 against 442) |
| Different words in a page's first 80 words | 66.7 | 65.3 | 63.7 to 67.1 | Same |
| Share of words used once | 23% | 15% (all of B) | 19% to 21% | Ranges overlap |
| Same word twice in a row, per 1,000 pairs | 7.9 | 9.9 | 7.7 to 11.6 | Same |
| Of those doubles, share that are a top-10 word | 57% | 49% | 31% to 57% | Ranges overlap |
| Of those doubles, share that are a rare word | 3.6% | 0.6% | 0% to 3.8% | Same |
| A word comes back later in its line, per 1,000 words | 28.7 | 33.0 | 29.0 to 36.9 | Ranges overlap |
| Two lines in a row end with the same word, per 1,000 | 12.8 | 6.7 | 2.3 to 11.4 | Ranges overlap |
| Two lines in a row start with the same word, per 1,000 | 1.0 | 5.7 | 2.2 to 9.6 | Ranges overlap |
| Line-first word starts with two of y, d, s, per 1,000 | 14.6 | 3.0 | 0 to 5.8 | Ranges overlap |
| Neighbouring words one sign apart, per 1,000 pairs | 51 | 40 | 36 to 44 | A higher (58 against 42) |
| Words of 1 to 3 signs | 36% | 24% | 23% to 26% | A higher (39% against 29%) |

What this says:

- **The rules the book keeps hold in A too.** q starts its word, two tall signs never stand side by side, and p and f
  stay on the paragraph's first line, even more strictly in A than in B.
- **Reuse inside a page is the same.** A page's first 80 words hold about 66 different words in both styles; the
  same word twice in a row, mostly a common word, is about as frequent; reuse from the line above is close.
- **A's larger word stock is across pages, not inside them.** Over the whole text A has more different words and
  more once-only words than B of the same size, but inside the herbal section the gap closes. So it is mostly that
  herbal pages each have their own words, not that A reuses less.
- **The m ending is the one rule that clearly weakens in A** (checked a second way below).
- Line-first words starting with two of y, d and s are commoner in A (also on a second transliteration), but inside
  the herbal section the ranges overlap, so this may be the section.
- Neighbours one sign apart are commoner in A, but A's words are shorter, and short words are more often one sign
  apart. I'm not sure this is more than word length.

## 3. Was Currier A big enough to tell?

Programs `src/a_power_run.py` and `src/a_power_linebreak.py`; numbers `results/a_power.json` and
`results/a_power_linebreak.json`.

**Page settings.** Each cut takes as many B pages as A has (at most 65), each trimmed to the word count of an A page,
100 cuts, 100 shuffles each. "Found" means z of 3 or more, as in PAGETAIL.md.

| Setting | B at A's size: page spread found | B at A's size: stems move together found | B at A's size: r (middle 95%) | Currier A's r | Reading |
|---|---|---|---|---|---|
| `-ain` / `-aiin` | 100% of cuts | 65% | 0.25 to 0.69 | 0.13 | **A is below B's whole range: different** |
| one e / two e | 32% | 0% | −0.38 to 0.59 | 0.22 | A too small to tell |
| k / t | 99% | 41% | 0.11 to 0.50 | 0.20 | Too small to tell; A sits low in B's range |
| ch / sh | 100% | 60% | 0.18 to 0.50 | 0.34 | Same |

Inside A's herbal pages alone, the spread of page rates is still clear for k / t (z 5.7) and ch / sh (z 5.3), but not
for `-ain` / `-aiin` (z 1.4). So A does have some page-to-page swing in the two same-length choices, beyond its
section. It does not have the ending setting.

**Near copies.** Each B page's near-copy count minus its own shuffled average (200 shuffles a page), then B pages
drawn until A's word count, 2,000 times. Currier A's own z from the same numbers is 1.27 (1.34 in the original run).

| | Extra near copies per word | z | Found (z 2 or more) |
|---|---|---|---|
| Currier B, all | 0.017 | 5.7 | yes |
| Currier B cut to A's size | 0.011 to 0.023 | 2.4 to 5.1 | 99.5% of draws |
| Currier A | 0.005 | 1.3 | no |

A B-sized effect would have been found in Currier A almost every time. A's excess is lower than every B draw.

**The line break.** Random B pages until A's number of line breaks (1,015), 30 cuts, the same like-for-like
comparison as [LINEBREAK.md](LINEBREAK.md) with fewer shuffles.

| | Within-line link at this size | Across the break | Line-break loss found |
|---|---|---|---|
| Currier B cut to A's size | +0.029 to +0.048 (all 30 cuts) | −0.008 to +0.027 (10% to 90% of cuts) | 15 of 30 cuts (18 of 30 at a looser rule) |
| Currier A | +0.016 | +0.007 | no |

So A really is too small for this test: even B at A's size finds the loss only half the time. One thing is clear,
though: **A's within-line word-level link is weaker than B's** (+0.016, below all 30 B cuts). That fits the weaker
sign-level tie in A, and it is why the A test has so little to work with.

**One e / two e and the section test** cannot be rescued by more counting: A has only 13 pages with enough two-e
cases, and only 10 pharmaceutical pages against 71 herbal ones.

## 4. A second look at the m ending

Program `src/a_check_run.py`, numbers `results/a_check.json`. The m result was the biggest surprise, so it was
counted again two other ways: page by page (so a few pages cannot drive it), and on a second transliteration.

| | Currier A | Currier B |
|---|---|---|
| m words that end their line, whole text | 46% | 81% |
| The same, middle page (pages with 5 or more m words) | 36% (15 pages) | 84% (32 pages) |
| The same on the Takahashi transliteration | 49% | 81% |
| Line-first word starting with two of y, d, s, per 1,000 (Takahashi) | 13.7 | 3.0 |

Both hold. In Currier A an m word still ends its line more often than an ordinary word (about 3.5 times), but far less
reliably than in B.

## Where A and B clearly differ, and what it means for a Currier A text-maker

Beyond the known differences in word stock, the clear differences are:

| What | Currier B | Currier A | For a Currier A maker |
|---|---|---|---|
| Page ending setting (`-ain` / `-aiin`) | Strong; pages from 8% to 100% | None found; `-aiin` on about 84% everywhere | No page ending setting; use a fixed rate |
| Extra near copies from the lines above | Small but clear | None found | No copying from the lines above beyond what the word stock gives |
| m words end the line | 7.5 times likelier than any word | 3.4 times | A weaker pull of m words to the line end |
| p and f on the first line | Added on top of t and k | Put in place of t or k | Swap, do not add |
| Tie between neighbours | 0.25 bits | 0.14 bits | A weaker tie; the same kind (last sign to first sign, inside the line) |
| Word stock | Shared across many pages | More of each page's own words | Each page (or section) gets more of its own words; reuse inside a page as in B |

Things the Currier A maker can keep from Currier B: the line as a fresh start, the first-sign rule against the line
above (stronger in A), the tall sign on a paragraph's first word, p and f kept to the first line, `t` late and `sh`
early in a line, a mild page lean for ch / sh, and once-only words that are relatives of their own page's words.

This says nothing about meaning. A weaker page setting and no near-copy excess fit a text written with fewer
page-level habits; they do not say what the text is.

## How many tests

About 140 comparisons are reported here: 16 for the drift along a line (8 of them B, as a check), 24 counted claims
each in three comparisons, about 20 section and page-order tests, about 16 in the page-setting size check, the
near-copy and line-break size checks, the once-only test (2) and the second look (8). There is no correction for
running many tests. The clear differences above are far outside what that many tries would give by chance; the
borderline ones (one e / two e, the leaf links, the one-sign neighbours) are not, and I would not lean on them.

## Caveats

- One main transliteration (Zandbergen-Landini); only the m check and the line-start check were repeated on a second.
- Currier A is mostly one section and one scribe, and Currier B has four sections and four scribes. Some A-against-B
  differences may be differences between sections or scribes. The herbal-only column helps for the counted claims;
  it was not possible for most other tests.
- The size checks use fewer shuffles than the original tests (100 or 200 instead of 1,000), so their z values are
  rougher.
- In the size check for page settings, A has more pages than B for k / t and ch / sh (81 and 83 against 65), so the
  B cuts have fewer pages than A. That makes them slightly less able to find an effect, not more.
- Near copies are compared with a shuffle inside each page. A's pages are shorter, so its shuffle has fewer words to
  deal; I'm not sure this fully evens out.
- "A too small to tell" is not "A is the same as B". For one e / two e and the line break, A could hide a B-sized
  effect.

## Sources and credit

- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html (file
  https://www.voynich.nu/data/ZL3b-n.txt , CC0). Second transliteration for the check: the Takahashi file,
  https://www.voynich.nu/data/IT2a-n.txt , from the same site.
- **Manuscript:** Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 .
- **Currier A and B:** P. Currier, papers of 1976, https://www.voynich.nu/extra/curr_main.html .
- **Earlier tests re-used here:** see the result pages linked in the table. Full list of sources: [SOURCES.md](SOURCES.md).
- No new files were downloaded for this page.

AI wrote and ran this, and no person has checked it.
