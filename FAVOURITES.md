# Do Voynich pages lean on their own favourite words?

26 December 2026. Exploratory, first ("explore") half of the open leaves only. No decoding was tried and no word was
given a meaning. The held-back leaves were never loaded. The second half was not touched: it has been used several
times before, so **there is no clean confirming set, and every result here is exploratory.**

## The answer

The lean on favourite words is nothing special (first half only). Voynich pages do lean on a few words of their own
more than chance, but by about as much as ordinary prose does: 1.26 times a random deal of the section's words in
Currier B, inside the prose range of 1.04 to 1.56.

What is unusual is the word just before (first half only). In Currier B a word repeats the word just before it 1.45
times as often as in a shuffle of the same page. No real text we tried goes above its own shuffle: they give 0.01 to
0.75 of it. The published copy-and-change sample gives 0.92, and the project's own text-makers give 1.9 to 2.7.
Currier A shows no such effect (0.94).

This leans towards a process that copies nearby words, but it does not show one. **The measure has not been run on
verbose-cipher or code-book texts**, which might also make neighbour repeats. That is the next check.

Limits to keep in mind (all set out under Caveats):

- The stand-in texts are narrow: one English herbal of 1653 and one English recipe roll of about 1390.
- One null (the page-set keep) was changed after the planted test showed it was faulty. The plan file still has the
  old wording.
- Two checks (the "second look") were added after seeing results.
- Tests drawn against 1,000 shuffles cannot reach a small corrected value, and that includes the 1.45 result
  (corrected p 0.09).
- There is no clean confirming set: the second half has been used before.
- The 1.45 does not match the 1.32 in [WORDCODE.md](WORDCODE.md), and I'm not sure why.
  *Found, 27 December 2026:* the two count different pairs. This page counts neighbours inside a line only. WORDCODE.md
  also counts the last word of a line with the first word of the next, where repeats hardly ever happen.
  An earlier count shuffled each line and not the page, and found the repeat at about chance on all open pages
  ([RESULTS.md](RESULTS.md)). So part of the 1.45 may be the same words gathering in one line.
- *Added 27 December 2026:* the sheet test later found the two leaves of one sheet more alike in spelling habits. This page
  found no more shared top words on a sheet. Both can be right, because they measure different things
  ([SHEET-RESULT.md](SHEET-RESULT.md)).
- Tests: 123 in one family; 90 pass at the raw level and 33 after the Holm correction (a standard way of allowing for
  many tests).

The lead from [LINEMAKER5.md](LINEMAKER5.md) is half right (first half only). A real Currier B page does have a more
lopsided word list than any made page: the chance that two places on a page hold the same word is 0.0066 in the
book against 0.0028 to 0.0031 in the makers. But the book is not unusual next to real texts, where the same figure
runs from 0.0027 to 0.030.

The favourites do not explain the repeats of the word just before (first half only). Against a random deal of the
section's words, Currier B repeats the word before 1.83 times as often. About 1.26 of that comes from lopsided pages,
and the remaining 1.45 is about order: copies sit closer together than a shuffle of the same page gives
(1.26 × 1.45 ≈ 1.83).

The key question, answered plainly (first half only):

| Kind of known text | Leans on favourites as hard as the book? | Repeats the word before as often? |
|---|---|---|
| Prose (Latin, Italian, German, Hebrew) | Yes, the book is inside their range | No, far less |
| Verse (Finnish) | Harder than the book | No, less |
| Plant list (1753 catalogue) | Harder than the book | No, almost never |
| Herbal, one plant a page (1653 English) | Less, on these counts (see the second look) | No, almost never |
| Recipes (about 1390) | Less | No, almost never |
| Copy-and-change sample (published) | Harder than the book | Nearly as often, but not above its own shuffle |
| Text makers 2 and 5 | Less (pages too flat) | As often, and far above their own shuffle |
| Latin in a cipher with several spellings a word | About the same | Too few cases to say |

## Words used here

- Favourites: a page's five commonest words. "Own favourites": the five words most over-used on the page compared
  with their share of the section.
- Same-word chance: the chance that two different places on one page hold the same word. It is exactly how often the
  word just before would repeat if the page's words were shuffled. It is the plainest measure of a lopsided page.
- Section deal: the section's words dealt out at random to its pages, keeping every page's size and line lengths
  (10,000 deals for the book). This keeps the section's vocabulary and removes anything page-specific.
- Page-set keep: every word stays on exactly the pages it is on, and every page keeps its size; only the spare
  copies move between pages that already hold the word (1,000 draws). If a word's favouring were only "this word
  belongs to these pages" (topic words), this would keep it.
- Shuffle: the words of one page put in random order on the same page (1,000 times). This keeps the page's word list
  and removes order.
- Families: near-twin spellings, one sign apart. Each word joins its most common one-sign neighbour, with no chains.
  Currier B's 2,597 different words make 2,059 families.

All choices were written in `results/favourites_plan.json` before any result was seen. Two things were changed after
a check (see Caveats).

## First, a planted answer (first half only)

Currier B text after one section deal (so it has no favourites of its own) was given favourites on purpose: on each
page, a share of the word places overwritten by k chosen words. A second plant copied a word from 1 to 3 places back.

| Planted (first half only) | Top-1 share, z against the section deal | Same-word chance, z | Repeat of word before, against shuffle |
|---|---|---|---|
| Nothing | 0.4 | 1.3 | 1.00 |
| 1 favourite, 2% of places | 2.7 | 7.9 | 0.96 |
| 1 favourite, 5% | 16 | 41 | 0.94 |
| 3 favourites, 5% | 1.5 | 11 | 1.06 |
| 3 favourites, 10% | 11 | 45 | 1.08 |
| 5 favourites, 10% | 5.3 | 28 | 1.08 |
| Copy from 1-3 back, 2% | 0.1 | 3.2 | 2.43 |
| Copy from 1-3 back, 5% | 1.0 | 6.4 | 4.19 |

(z: how many null spreads above the null's average.) The measures find planted favourites, the same-word chance most
keenly, and stay quiet with none. Planted favourites at random places do not raise the repeat count against the
shuffle; planted copying raises it strongly. So the two kinds of cause can be told apart by these measures.

## 1. How lopsided is a page? (first half only)

Book, mean over pages. In brackets: the section deal, then the page-set keep.

| Measure (first half only) | Currier B | Currier A |
|---|---|---|
| Share taken by the top word | 0.046 (0.038; 0.041) | 0.067 (0.057; 0.059) |
| Top 3 words | 0.108 (0.095; 0.101) | 0.141 (0.123; 0.130) |
| Top 5 words | 0.156 (0.139; 0.148) | 0.192 (0.172; 0.184) |
| Same-word chance | 0.0066 (0.0053; 0.0058) | 0.0082 (0.0060; 0.0072) |
| Top family | 0.105 (0.093; 0.098) | 0.137 (0.120; 0.126) |
| Top 3 families | 0.239 (0.225; 0.232) | 0.294 (0.276; 0.285) |
| Top 5 families | 0.321 (0.307; 0.315) | 0.384 (0.363; 0.377) |

Every row is above both nulls, in both Currier languages (z 4 to 23). Against the section deal all 14 pass the
Holm correction (adjusted p 0.012). Against the page-set keep the raw p is 0.001, the smallest 1,000 draws can give,
so Holm cannot go below 0.09 there, though z is 4 to 16.

What it means: pages pile copies onto a few words of their own, and this is not just "some words live on some
pages", because keeping each word's pages removes only about half of the excess.

By section (same-word chance against the section deal; against the page-set keep):

| Section (first half only) | Pages | Against section deal | Against page-set keep |
|---|---|---|---|
| B balneological | 6 | 1.20 | 1.15 |
| B cosmological | 4 | 1.38 | 1.06 |
| B herbal | 14 | 1.44 | 1.09 |
| B stars | 8 | 1.26 | 1.18 |
| B text only | 4 | 1.24 | 1.09 |
| A herbal | 35 | 1.47 | 1.17 |
| A pharmaceutical | 6 | 1.13 | 1.06 |

All sections lean, the herbal ones most against the section deal.

## 2. Do copies come in bursts? (first half only)

Against the shuffle of each page's own words.

| Measure (first half only) | Currier B, book | B shuffled | Ratio | Currier A, book | A shuffled | Ratio |
|---|---|---|---|---|---|---|
| Repeats the word just before (in a line) | 0.0096 | 0.0066 | 1.45 | 0.0077 | 0.0082 | 0.94 |
| Repeats one of the 3 words before | 0.0275 | 0.0193 | 1.43 | 0.0234 | 0.0232 | 1.01 |
| Repeats one of the 10 words before | 0.0766 | 0.0592 | 1.29 | 0.0732 | 0.0653 | 1.12 |
| Gaps between copies of 3 words or less | 0.075 | 0.053 | 1.42 | 0.101 | 0.100 | 1.01 |
| Mean log gap between copies (lower = closer) | 3.47 | 3.64 | z −11 | 2.90 | 3.00 | z −3.7 |

Currier B: copies sit closer together than in a shuffle on every count (z 3.5 to 11). Currier A: only a weak
lean over 10 words, none next door.

The B burst is not spread evenly. It is in the balneological (1.56), stars (1.60) and cosmological (2.11) pages; the
B herbal (1.00) and text-only (1.01) pages show none. In Currier A neither section shows it (herbal 0.97,
pharmaceutical 0.58).

Splitting Currier B's repeat count: against the section deal it is 1.83 (adjusted p 0.012). The shuffle explains
1.26 of that (the lopsided pages), and 1.45 is left for order (1.26 × 1.45 ≈ 1.83).

## 3. Are a page's favourites its own? (first half only)

Mean number of shared words between the top 5 of two pages (0 to 5), book against the section deal.

| Pair of pages (first half only) | B pairs | B top 5 | B own top 5 | A top 5 | A own top 5 |
|---|---|---|---|---|---|
| Next page in the book (not the same leaf) | 14 | 1.50 (1.97) | 0.64 (0.25) | 1.50 (1.99) | 0.25 (0.29) |
| Other side of the same leaf | 39 | 2.05 (2.29) | 0.36 (0.24) | 2.12 (2.08) | 0.38 (0.25) |
| Same folded sheet | 14 | 1.21 (1.95) | 0.36 (0.25) | 2.08 (2.02) | 0.33 (0.29) |
| Same scribe hand | 221 | 1.25 (1.63) | 0.38 (0.26) | 1.61 (1.97) | 0.27 (0.28) |
| Same section | 146 | 1.32 (2.02) | 0.25 (0.23) | 1.60 (2.07) | 0.26 (0.29) |
| Any two pages | 630 | 1.07 (1.43) | 0.30 (0.27) | 1.54 (1.93) | 0.26 (0.28) |

(The leaf row has more pairs than leaves because fold-out leaves carry several pages.)

Pages share fewer top words than dealt pages do: each page puts its own words where the section's common words would
be. That passes Holm for same hand, same section and any two pages in B, and for same section and any two pages in A.
The two sides of one leaf drop least.

The "own favourites" of the next page overlap more than chance in Currier B (0.64 against 0.25, raw p 0.014), and
those of the same hand a little (raw p 0.006). Neither survives Holm (0.58 and 0.27). A hint at most that a page's
special words carry over to the next page.

## 4. Where do favourites stand? (first half only)

Copies of a page's top-5 words, against the shuffle.

| Measure (first half only) | Currier B | Shuffled | Currier A | Shuffled |
|---|---|---|---|---|
| Of pairs of copies of one favourite, share in the same line | 0.036 | 0.025 | 0.073 | 0.067 |
| Share that are the first word of a line | 0.059 | 0.108 | 0.073 | 0.131 |
| Share that are the last word of a line | 0.060 | 0.108 | 0.133 | 0.131 |
| Share in the first line of a paragraph | 0.134 | 0.182 | 0.115 | 0.176 |

In B, favourites gather in the same line (z 5.9), which is the burst from part 2 seen another way. In both languages
they avoid the start of a line and the first line of a paragraph, at about half to two-thirds of the shuffled rate.
The plan tested only for more favourites in those places, so these two "fewer" results are not counted as tests. They
fit what [LISTS.md](LISTS.md) and the line-start write-ups already found: line-first words are a different stock.

## 5. One exact word, or look-alikes taking turns? (first half only)

| Measure (first half only) | Currier B | Shuffled | Currier A | Shuffled |
|---|---|---|---|---|
| Next-door pair is the same word | 0.0096 | 0.0066 | 0.0077 | 0.0082 |
| Next-door pair is one sign apart (not the same) | 0.041 | 0.029 | 0.050 | 0.035 |
| One-sign look-alike among the 3 words before | 0.101 | 0.082 | 0.112 | 0.095 |
| Of a page's top family, share held by its commonest spelling (median) | 0.33 | | 0.36 | |

Both. In B the extra lopsidedness is mostly one exact word: the top word's excess over the section deal is 0.0085,
and merging look-alikes raises it only to 0.012. But look-alikes also sit next to each other more than chance, in A
and B alike (1.42 and 1.44 times the shuffle, z 7.0 and 5.5). In Currier A only the look-alike neighbours stand out,
not exact repeats.

## The book against each kind of text (first half only)

Each text was poured into the first half's own page and line sizes. Ranges are over stretches or seeds; the page
spread is the 10th to 90th percentile over pages of each page's same-word chance divided by its section-deal average.

Currier B layout (36 pages, 9,416 words):

| Text (first half layout only) | Same-word chance | Against section deal | Against page-set keep | Page spread | Repeat of word before | Against shuffle |
|---|---|---|---|---|---|---|
| **Book, Currier B** | 0.0066 | 1.26 | 1.14 | 0.67 to 1.91 | 0.0096 | 1.45 |
| Prose, 4 texts, 8 stretches | 0.0033 to 0.0141 | 1.04 to 1.56 | 1.01 to 1.16 | about 0.6 to 3.0 | 0.0002 to 0.0024 | 0.02 to 0.32 |
| Verse, 2 stretches | 0.0027 to 0.0030 | 1.92 to 2.24 | 1.03 to 1.05 | about 1.0 to 9.5 | 0.0014 to 0.0023 | 0.51 to 0.75 |
| Plant list, 1 stretch | 0.0112 | 1.50 | 1.06 | 0.97 to 2.06 | 0.0001 | 0.01 |
| Herbal, run on, 2 | 0.0149 to 0.0164 | 1.03 to 1.05 | 1.01 to 1.03 | about 0.8 to 1.6 | 0.0002 to 0.0004 | 0.02 |
| Herbal, one plant a page, 2 | 0.0140 to 0.0160 | 1.03 to 1.04 | 1.01 to 1.03 | about 0.7 to 1.4 | 0.0001 to 0.0002 | 0.01 to 0.02 |
| Recipes, 1 | 0.0303 | 1.03 | 1.02 | 0.77 to 1.25 | 0.0004 | 0.01 |
| Copy-and-change sample, 1 | 0.0100 | 1.40 | 1.12 | 0.79 to 1.94 | 0.0092 | 0.92 |
| Text maker 2, 3 seeds | 0.0028 to 0.0030 | 1.06 to 1.10 | 1.02 to 1.03 | about 0.7 to 1.7 | 0.0061 to 0.0076 | 2.0 to 2.7 |
| Text maker 5, 3 seeds | 0.0029 to 0.0031 | 0.98 to 1.02 | 1.03 to 1.05 | about 0.6 to 1.3 | 0.0059 to 0.0079 | 1.9 to 2.6 |
| Latin, several spellings a word, 1 | 0.0005 | 1.32 | 1.10 | 0 to 2.12 | 0.0017 | 3.2 (few cases) |

Currier A layout (44 pages, 4,919 words; no makers, which are Currier B only):

| Text (first half layout only) | Same-word chance | Against section deal | Against page-set keep | Page spread | Repeat of word before | Against shuffle |
|---|---|---|---|---|---|---|
| **Book, Currier A** | 0.0082 | 1.35 | 1.14 | 0.55 to 2.62 | 0.0077 | 0.94 |
| Prose, 8 stretches | 0.0039 to 0.0128 | 1.08 to 1.70 | 1.00 to 1.06 | about 0.5 to 2.9 | 0.0002 to 0.0023 | 0.02 to 0.31 |
| Verse, 2 | 0.0037 to 0.0047 | 2.42 to 3.21 | 1.00 to 1.01 | about 1.1 to 7.0 | 0.0012 to 0.0028 | 0.31 to 0.58 |
| Plant list, 2 | 0.0121 to 0.0125 | 1.54 to 1.59 | 0.97 | about 0.7 to 2.9 | 0.0000 to 0.0002 | 0.00 to 0.02 |
| Herbal, run on, 2 | 0.0158 to 0.0163 | 1.09 to 1.12 | 1.02 to 1.04 | about 0.6 to 1.7 | 0.0000 to 0.0005 | 0.00 to 0.03 |
| Herbal, one plant a page, 2 | 0.0124 to 0.0141 | 1.04 to 1.10 | 1.00 to 1.03 | about 0.7 to 1.7 | 0.0000 to 0.0005 | 0.00 to 0.04 |
| Recipes, 2 | 0.0294 to 0.0302 | 1.01 to 1.02 | 0.98 to 0.99 | about 0.7 to 1.3 | 0.0002 to 0.0007 | 0.01 to 0.02 |
| Copy-and-change sample, 2 | 0.0098 to 0.0129 | 1.37 to 1.74 | 1.05 to 1.13 | about 0.8 to 3.0 | 0.0082 to 0.0103 | 0.79 to 0.83 |
| Latin, several spellings a word, 1 | 0.0006 | 1.63 | 1.02 | 0 to 3.89 | 0.0014 | 2.3 (few cases) |

Where the book falls (first half only):

- Same-word chance, plain: inside the prose range in both layouts. Above verse and the makers, below the herbal,
  recipes, list and copy-and-change sample.
- Against the section deal: inside the prose range in both layouts. Above the herbal, recipes and makers; below
  verse, the list and the copy-and-change sample.
- Against the page-set keep: in B, near the top of the prose range (only one German stretch is higher, 1.16 against
  1.14). In A, just above every text tried (1.14 against at most 1.13, the copy-and-change sample). A mild sign that
  the book piles spare copies onto page favourites a little more than most texts.
- Page spread: inside the range of every real text except the recipes and herbal, whose pages vary less.
- Repeat of the word before, plain: outside every real text (at most 0.0024 against 0.0096 in B and 0.0077 in A).
  Only the copy-and-change sample and the makers reach it.
- Repeat of the word before, against its own shuffle: in B, outside every real text and above the copy-and-change
  sample, but below the makers. In A, above every real text and a little above the copy-and-change sample.

The "verbose" cipher on disk spells each Latin word one fixed way, so it gives the same numbers as plain Latin and is
not shown. The CIPHERS2 cipher texts are not on disk (only their scores), so they could not be used.

## A second look, not in the plan (first half only)

The herbal result was a surprise: pages about one plant each lean on favourites no more than run-on text. The likely
reason is that a page's top words in English are "the", "of" and "and", which swamp the plant's own words. So the
same-word chance was counted again with each text's 50 commonest words left out (1,000 section deals; Currier B
layout; `src/favourites_check.py`).

| Text, 50 commonest words left out (first half only) | Same-word chance against section deal |
|---|---|
| Book, Currier B | 1.36 |
| Herbal, one plant a page | 1.42 |
| Herbal, run on | 1.53 |
| Recipes | 1.56 |
| German prose | 1.34 |
| Italian prose | 1.93 |
| Latin prose | 2.27 |
| Hebrew prose | 2.52 |
| Copy-and-change sample | 2.78 |
| Plant list | 3.51 |
| Verse | 3.65 |
| Text maker 2 | 1.20 |
| Text maker 5 | 1.00 |

Now the herbal leans as expected, and the book sits at the low end, with German prose, above only the makers. So the
book's favourites are mostly among its common words, not its rarer ones. A text with a topic on each page would show
its lean most in the rarer words. This points a little away from "a topic per page".

A second follow-up asked whether the page spelling settings of [PAGETAIL.md](PAGETAIL.md) (each page leaning to
`-ain` or `-aiin`, one e or two, k or t, ch or sh) make the favourites. Folding the four choices into one spelling
each barely moves the lean: same-word chance against the section deal 1.26 to 1.21 in B and 1.35 to 1.31 in A. So
no.

## What this does not show

Heavy favourites fit two quite different texts: a text with a topic on each page, and a meaningless process that
copies nearby words. Which measures here can separate them?

- Order inside the page. Copying makes copies sit close together, beyond a shuffle of the same page. A topic page
  makes the page lopsided but not bursty. Every real text we tried repeats its neighbour less than its own shuffle.
  The planted test shows the measure works. Currier B is bursty (1.45 next door, 1.29 within ten words); Currier A
  is not next door. This leans towards the copying side for B, but only in some sections. A real text with a habit
  of doubling words, a verbose cipher, or a code that writes different words the same way could also do it. We have
  not run the measure on such texts; that is the next check.
- Which words are favoured. A topic page favours its rarer words. The second look shows the book's lean among rarer
  words is weak, at the low end of real texts. This also leans away from "a topic per page", weakly.
- Carry-over to the next page. A topic often runs over a page turn. The book's own favourites carry over a little in
  B, but this does not survive the correction.

So the measures here can separate the two causes in principle, and for Currier B they lean, weakly, towards a
process that copies nearby words over a topic-per-page text (first half only). They lean; they do not show it. They
do not show that the text is meaningless. A copying habit could
sit on top of a real text, and our own benchmark ([BENCH-SCORE.md](BENCH-SCORE.md)) shows these tests cannot tell a
code-book message from a meaningless text.

## How sure

| Statement (first half only) | How sure | Why |
|---|---|---|
| Book pages are more lopsided than a section deal gives | Sure | All 14 concentration rows pass Holm, in A and B |
| The book is not unusually lopsided for a real text | Fairly sure | Inside the prose range on the plain and dealt counts, in both layouts |
| The makers' pages are too flat | Sure | 0.0028 to 0.0031 against the book's 0.0066, every seed |
| Currier B's extra repeats of the word before are about order, not only favourites | Fairly sure | 1.45 against the shuffle, z 3.5, raw p 0.001, but Holm 0.09 because 1,000 shuffles cannot go lower; four burst counts agree; not yet compared with verbose-cipher or code-book texts |
| No real text we tried repeats its neighbour as the book does | Sure for these texts | 0.01 to 0.75 of their shuffle; the book 1.45 (B) and 0.94 (A) |
| The book's favourites are not a topic per page | Weak | Only the unplanned second look and the burst count point this way |

## Caveats

- **First half only.** The second half was not touched; it has been used several times, so there is no clean
  confirming set. Every result is exploratory.
- Two things were changed after a check, both before the book results were read for meaning. The page-set keep first
  let spare copies move across sections; on planted text with no favourites it was not quiet (z 5.7), because it moved
  section-common words into other sections. It was fixed to stay inside each section, as the section deal does, and
  then it was quiet (z −0.9). The book was run again after the fix. The plan file still shows the first wording.
  The two "second look" checks were added after seeing the herbal result; they are not in the plan.
- The plan tested "more" favourites at line and paragraph starts; the book has fewer. Those two results are reported
  but not counted.
- Tests: 123 book tests in one Holm family (74 for the two languages, 49 by section). 90 have raw p under 0.05; 33
  pass Holm at 0.05. Every test drawn against 1,000 draws (page-set keep, shuffle) has a smallest possible p of
  0.001, so with 123 tests Holm cannot go below about 0.09 for them, even at z 15. Besides these: 47 comparison-text
  runs, 18 planted settings and 17 second-look rows, all descriptive and outside the Holm family.
- Comparison texts use 1,000 section deals, 200 page-set draws and 200 shuffles each.
- Running texts were poured into the book's page sizes, so their topics do not change at a page turn. Only the
  "one plant a page" herbal lines its pages up with its entries.
- The stand-in texts are narrow. The herbal is one English herbal of 1653, not a medieval one, and the recipes are
  one English roll of about 1390. The one-plant-a-page pages take only the first part of each long entry.
- No verbose-cipher or code-book text was run through these measures. Either might also repeat neighbours. That is
  the next check.
- The makers were made fresh (3 seeds each), because no maker text was on disk.
- Families join words one sign apart without chains. Other family rules would give other numbers.
- One transliteration, with uncertain spaces split.
- The Currier B repeat ratio here (1.45) matches LINEMAKER5.md (0.0096 against 0.0067) but is higher than
  WORDCODE.md's 1.32. I'm not sure why; WORDCODE.md's chance figure was counted a different way.
  (The reason has since been found; see the note under "The answer".)

## Files

All in `C:\projects\voynich`.

- `results/favourites_plan.json`: every choice, written before the results. (Note added 26 December 2026: this file
  still has the first wording of the page-set keep, which let spare copies move across sections. That null was
  changed to stay inside each section after the planted test showed it was faulty; see Caveats. The file itself was
  left as it was.)
- `src/favourites_run.py`: the measures, the three nulls, the plant, the comparison texts and the summary.
- `src/favourites_check.py`: the two second-look checks.
- `results/favourites_book_B_explore.json`, `results/favourites_book_A_explore.json`: the book.
- `results/favourites_plant_explore.json`: the planted test.
- `results/favourites_compare_<group>_<B|A>_explore.json`: the comparison texts.
- `results/favourites_maker_texts_B_explore.json`: the made texts used.
- `results/favourites_summary_explore.json`: all 123 book tests with raw and Holm-adjusted p.
- `results/favourites_check_explore.json`, `results/favourites_fold_explore.json`: the second looks.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke Rare Book and Manuscript Library, MS 408, https://collections.library.yale.edu/catalog/2002046
- Sheets and gatherings: the quire pages of voynich.nu, as recorded in `data/structure/README.md`; see
  [SHEETS.md](SHEETS.md).
- Scribe hands: as tagged in the transliteration, from published handwriting research; see [HANDS.md](HANDS.md).
- Copy-and-change sample: Timm and Schinner (2019), "A possible generating algorithm of the Voynich manuscript",
  Cryptologia, https://doi.org/10.1080/01611194.2019.1596999 ; sample text from
  https://github.com/TorstenTimm/SelfCitationTextgenerator (MIT licence).
- Comparison texts (all already on disk): Felix Fabri, https://www.gutenberg.org/ebooks/58528 ; Matteo Villani,
  https://www.gutenberg.org/ebooks/69898 ; Endres Tucher, https://www.gutenberg.org/ebooks/48689 ; the Guide for the
  Perplexed in Ibn Tibbon's Hebrew, https://www.sefaria.org/Guide_for_the_Perplexed ; Kalevala,
  https://www.gutenberg.org/ebooks/7000 ; Linnaeus, Species Plantarum, https://www.gutenberg.org/ebooks/20771 ;
  Nicholas Culpeper, The Complete Herbal, https://www.gutenberg.org/ebooks/49513 ; The Forme of Cury,
  https://www.gutenberg.org/ebooks/8102 . Details in [SOURCES.md](SOURCES.md), [LISTS.md](LISTS.md) and
  [RECIPES.md](RECIPES.md).
- The correction for many tests: Holm (1979), "A simple sequentially rejective multiple test procedure",
  Scandinavian Journal of Statistics, https://www.jstor.org/stable/4615733
- The page-set keep is a swap shuffle of the kind described by Gionis, Mannila, Mielikäinen and Tsaparas (2007),
  "Assessing data mining results via swap randomization", https://doi.org/10.1145/1297332.1297338
- The lead tested here and the text makers: [LINEMAKER5.md](LINEMAKER5.md); the repeat count:
  [WORDCODE.md](WORDCODE.md); the page spelling settings: [PAGETAIL.md](PAGETAIL.md); the cipher texts:
  [CIPHERS2.md](CIPHERS2.md). That neighbouring repeats are common in this script was noticed by others before; we
  have not traced who measured it first.

AI wrote and ran this, and no person has checked it.
