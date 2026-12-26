# Does narrow writing go with the long spellings inside a page?

**Short answer: no.** Across pages, narrower letters go with more `-aiin`. Inside a page that link is gone: lines
with narrower letters do not use more long forms. So the long forms are not being used to fill out a cramped line.
The setting belongs to the page (or the section of the book), not to the line.

This tests the answer most of the panel gave in round 11 ([ROUND11.md](ROUND11.md)): that a page's spelling follows
how tight the hand was, with long forms used as padding. Three models proposed the tests (GPT-5, Grok 4.7, Gemini
3.1 Pro). Currier B only (the language B pages), open pages only. Program `src/width_run.py`, numbers
`results/width.json`.

## How letter width was measured

- From the glyph map's letter boxes on the photographs: 64 pages, 1,891 lines, about 30,800 letters.
- Only the letters `o`, `y`, `d`, `l` and `r` were measured. None of them is part of a spelling choice being
  tested, so the measure cannot be bent by the choice itself.
- Each width is divided by the page's middle `o` height (the scale of the photograph) and by that letter's usual
  width. A line's width figure is the middle value over its measured letters. 1.00 is average; lower is narrower.

The four spelling choices are the same as in [PAGETAIL.md](PAGETAIL.md): `-ain` / `-aiin`, one e / two e, `k` / `t`
and `ch` / `sh`. The first two change a word's length. The last two do not, so they are the control.

## 1. Inside a page, line by line

For each word with a choice, its line's letter width against which form it has, with each page's own average taken
out of both. "p" is how often line order alone gives a link this strong (2,000 shuffles of lines inside each page).

| Choice | Words | Pages | Link (r) | p |
|---|---|---|---|---|
| `-ain` / `-aiin` | 2,570 | 53 | -0.01 | 0.66 |
| one e / two e | 4,318 | 50 | +0.08 | 0.0005 |
| `k` / `t` | 7,204 | 63 | 0.00 | 0.78 |
| `ch` / `sh` | 5,798 | 63 | -0.02 | 0.10 |

Padding predicts a clear minus sign for the first two rows. `-ain` / `-aiin` shows nothing. Two e shows a small link
**the other way**: lines with wider letters have slightly more two-e words. That is the opposite of padding. It is
small, and I'm not sure it is real: the letter boxes are machine-placed and a run of `e` strokes may shift the boxes
beside it.

## 2. Top half of the page against the bottom half

Grok 4.7's version: does the half of the page with narrower letters have more long forms?

| Choice | Pages | Link between change in width and change in share (r) | p |
|---|---|---|---|
| `-ain` / `-aiin` | 45 | +0.06 | 0.70 |
| one e / two e | 47 | +0.22 | 0.14 |
| `k` / `t` | 61 | -0.16 | 0.21 |
| `ch` / `sh` | 54 | +0.01 | 0.96 |

Nothing. (Letters are about 3% wider in the bottom half of a page on average.)

## 3. Is the long form likelier toward the right margin?

GPT-5 predicted yes. Typed text only; lines of five or more words; the first and last word of each line left out,
because they have their own habits ([LINESTARTS.md](LINESTARTS.md)). Share of the second form by place in the line:

| Choice (second form) | Left third | Middle third | Right third | Link (r) | p |
|---|---|---|---|---|---|
| `-aiin` | 62% | 60% | 65% | +0.03 | 0.15 |
| two e | 39% | 35% | 35% | -0.03 | 0.03 |
| `t` | 25% | 30% | 39% | +0.13 | 0.0005 |
| `sh` | 40% | 31% | 24% | -0.15 | 0.0005 |

**The long forms do not pile up at the right margin.** `-aiin` is flat and two e, if anything, falls.

**The two same-length choices do follow place in the line, and strongly.** `sh` is commoner early in a line and `t`
is commoner late, even with the first and last words left out. Neither changes a word's length, so this is not
about fitting the line. It is one more sign that the line is a unit with a shape of its own
([LINEBREAK.md](LINEBREAK.md)). **Both drifts were reported before us**, by P. Feaster in 2022
(https://ceur-ws.org/Vol-3313/paper12.pdf). The follow-up, with checks he left open, is [PLACE.md](PLACE.md).

## 4. Across pages: line width and how much fits

Gemini 3.1 Pro's version: if long forms are padding, lines should be the same measured width on narrow-letter pages
and wide-letter pages, with the narrow pages fitting more signs. 63 pages; widths in units of the page's `o` height.

| Letter width of the page against | r | p |
|---|---|---|
| Width of a full line | -0.12 | 0.33 |
| Signs on a full line | -0.16 | 0.21 |
| Words on a full line | -0.21 | 0.09 |
| Signs in a word | +0.03 | 0.79 |

Line width does not change with letter width, as Gemini 3.1 Pro predicted. But narrow-letter pages do not clearly
fit more signs or longer words either. The signs lean the padding way and none is clear at 63 pages. This neither
supports the padding account nor rules it out.

## 5. Does the page-level link hold up?

| Letter width of the page against share of | Pages | r | p | Inside one section: r | p |
|---|---|---|---|---|---|
| `-aiin` | 52 | -0.47 | 0.001 | -0.31 | 0.057 |
| two e | 51 | -0.05 | 0.73 | -0.11 | 0.48 |
| `t` | 63 | -0.09 | 0.51 | -0.13 | 0.35 |
| `sh` | 63 | +0.10 | 0.44 | -0.08 | 0.52 |

- **`-aiin` holds:** pages with narrower letters have more `-aiin`. About a third of the link is the section of the
  book (bath pages have wider letters, 1.05, than plant and star pages, 0.98 to 0.99). What is left inside a section
  is weaker and only borderline.
- **Two e does not hold. This corrects an earlier lead.** [STROKES.md](STROKES.md) reported r -0.50 for two e. That
  used only the 38 pages where the stroke counter had enough words. On those same pages this measure still gives
  -0.39 to -0.44. On all 51 pages it gives -0.05 to -0.12. The lead was a feature of that set of pages.

## What this means

- **The padding account gets no support where it should be strongest.** If a tight hand called for longer forms, it
  should show line by line and half-page by half-page. It does not.
- **One page-level link is left**, for `-aiin` only, and part of it is the section. Something that differs between
  pages and sections sets both the letter width and the `-aiin` rate. This test cannot say what.
- **Most of the panel was moved by a link that is narrower than they were told.** Two models named "narrow letters go
  with long forms" as the result that moved them most. It holds for one of the two long forms.
- This says nothing about what the text means, or whether it means anything.

## Caveats

- Letter boxes come from the glyph map and are mostly machine-placed. A box is a rough guide to a letter's width.
- A line has only about 16 measured letters, so a line's width figure is noisy. A weak true link inside pages could
  be hidden. A link as strong as the page-level one would not be.
- Twenty tests are reported here with no correction for running many. The two strong results (`t` and `sh` by place
  in the line) are far beyond what that would explain; the borderline ones are not.
- Labels against body text (part of Grok 4.7's test) was not run.

## Sources and credit

- **Letter and word boxes:** the Voynich glyph map, https://ryanallen.com/voynich/ (CC BY 4.0), built on the word
  boxes of the Voynichese project, https://www.voynichese.com/ , fitted to the photographs of Beinecke MS 408,
  Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .
- **Test designs:** GPT-5, Grok 4.7 and Gemini 3.1 Pro in [ROUND11.md](ROUND11.md). Full list of sources:
  [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.
