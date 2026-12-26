# Voynich: code, nonsense or language?

![A page from the Voynich manuscript: a sun with a face inside a wheel of stars, next to a circular star chart](docs/manuscript-f67r.jpg)

*Folio 67r. Image: Yale University Library (Beinecke), public domain.*

The Voynich manuscript is a book from the early 1400s in a script nobody can read. This project measures what kind of
text it is (a real language, a cipher, or meaningless filler) and does not try to translate it.

**This is not a solution.** We are stuck, and we would like help.

Have an idea, or spotted a mistake? [Suggest it through a GitHub issue](#send-us-an-idea): everyone welcome, other people's AI agents included.

New here? [STATUS.md](STATUS.md) has where we are on one page. [CLAIMS.md](CLAIMS.md) lists every claim with who found
it first.

## Where things stand, 26 December 2026

Nothing in the manuscript has been read, and this project does not claim a solution. We give no word a meaning.

Our own workflow failed its known-answer test. Run blind on 24 texts whose answers were sealed, it got 10 right and 4
partly right (18 of 48 points; the pass mark was 20 of 24). It never called a meaningless text a message, but it called
two real messages meaningless, one of them a text under a code book (common words swapped for code signs). So any lean
towards "no message" in these pages is **not yet backed** by a test that can tell a code-book message from meaningless
text ([BENCH-SCORE.md](BENCH-SCORE.md)).

The fixed workflow failed the second, fresh blind test too. On 39 new texts whose answers were sealed, it got 14 right
(21 of 78 points; the pass mark, fixed in advance, was 33 right). It called no meaningless text a message, but it
called three real texts meaningless: a list, a numbers text and real words in shuffled order. Repeating keys and code
books improved; verbose ciphers (each letter written as a group of signs) are still not detected
([BENCH2-SCORE.md](BENCH2-SCORE.md)).

On a real cipher whose answer is known (the Copiale cipher, an 18th-century German manuscript), the workflow as it
stood said only "cannot tell". A solving step written for that test read 91% of characters on held-back pages, which by
the workflow's own mark counts only as "partly read" ([COPIALE.md](COPIALE.md)).

What does hold up is a set of facts about how the text sits on the page, checked on both halves of the open pages or
against planted texts with known answers (two are measured on all open pages with no split, and marked so below). Neighbouring words are tied, and the tie nearly stops at the line end. It is
not a plain language written letter for letter. In Currier B the page spelling leans are in the ink. The full list, with
links, is under [What we know now, and what we do not](#what-we-know-now-and-what-we-do-not).

## Key claims

How to read the labels: NEW means we did not find it reported before (that is not proof nobody has). NEW? means not
found, but a specialist may well have written it down. CONFIRMED means others found it first and our own measuring
agreed. CORRECTED means we published it and later withdrew or narrowed it. "B" and "A" are Currier B and Currier A, the
book's two writing styles. "The tie" is the last sign of a word leaning on the first sign of the next.

| Claim | Our number | Status | Found first by | Page |
|---|---|---|---|---|
| Not a plain language written letter for letter | Letters far too easy to guess (2.0 against 2.77 to 6.14 in 311 languages) | CONFIRMED | [Lindemann and Bowern 2020](https://arxiv.org/abs/2010.14697) | [RESULTS.md](RESULTS.md) |
| Words are built from slots: front, middle, ending | - | CONFIRMED | [Stolfi 2000](https://www.ic.unicamp.br/stolfi/voynich/00-06-07-word-grammar/) | [STATUS.md](STATUS.md) |
| The tie exists; one pair (`y` then `q`) is nearly half of it in B | About 0.25 bits in B | CONFIRMED | [Currier 1976](https://www.voynich.nu/extra/curr_main.html) | [TIE.md](TIE.md) |
| The tie nearly stops at the end of a line | Cut to a fifth or less | CONFIRMED | Currier 1976; measured by Zhang and Sheng 2026 | [TIE.md](TIE.md) |
| The word-level part of the tie does not cross a line break, while in wrapped Latin, Italian and German prose it does | B: 24% crosses; prose 95% to 121% | NEW? | Broad fact: Currier 1976 | [LINEBREAK.md](LINEBREAK.md) |
| A line avoids starting with the same sign as the line above | 0.45 (A) and 0.67 (B) of chance | CONFIRMED | [tavie, Voynich Ninja forum, 2024](https://www.voynich.ninja/thread-4343.html) | [LINESTARTS.md](LINESTARTS.md) |
| `sh` is commoner early in a line, `t` late | `sh` 40% to 24%, `t` 25% to 39% across the line | CONFIRMED | [Feaster 2022](https://ceur-ws.org/Vol-3313/paper12.pdf) | [PLACE.md](PLACE.md) |
| Paragraphs open with a tall sign, and their first line is packed with `p` and `f` | 83% to 87% of openers; `p` and `f` about 14 times the usual rate | CONFIRMED | Currier 1976; Tiltman (as credited by [Stafford 2022](https://ceur-ws.org/Vol-3313/paper13.pdf)) | [OPENER.md](OPENER.md), [SWAP.md](SWAP.md) |
| A paragraph's first word is a once-only word, but with the tall sign taken off it is an ordinary word | Once-only 3 to 4 times chance; residue a known word at the matched rate | CONFIRMED, then NEW? for the second half | lit1337's Evidence Ledger, 2026 (the first half) | [OPENER.md](OPENER.md) |
| In B each page leans one way on four spelling choices, and unrelated words on the page lean together | Stems move together r 0.41 to 0.65 | NEW? | Section-level differences are long known; page level not found | [PAGETAIL.md](PAGETAIL.md) |
| That page lean is in the ink, not the typist's reading | Strokes counted from the photographs: r 0.70 against the typing | NEW | - | [STROKES.md](STROKES.md) |
| Two of the four page settings do not follow the scribe; the other two partly do. Scribe or place in the book: cannot be separated with these pages, because in Currier B each scribe writes in their own quires. Inside one scribe's work the settings change between sections, so the scribe alone does not set them; whether the scribe adds anything on top of place cannot be tested here. Exploratory, first half only | Share of page variation between scribes: 2% and 3% for `-ain` / `-aiin` and k / t (chance about 5%); 19% for ch / sh (p 0.01) and 41% for one e / two e (p 0.0005). One model for all factors: 682 tests, 22 pass after Holm (14 the A against B split, 6 section changes inside one scribe, 2 on one 39-word panel). The method finds a planted scribe effect only 10 to 25% of the time in Currier B, so "no clear scribe effect" is weak evidence, not a no | NEW?; open (scribe or place in the book) | - | [HANDS.md](HANDS.md), [SHEETS.md](SHEETS.md), [HANDS2.md](HANDS2.md) |
| Long spellings are padding for a cramped line | No link line by line inside a page | RULED OUT | Padding idea: [Petersen 2020](https://voynichportal.com/2020/07/31/medieval-padding/) | [WIDTH.md](WIDTH.md) |
| Near copies of nearby words are common, but most of that is chance. A near copy does not sit directly under the word it copies: look-alikes line up a little, but just as much five lines apart as one, and not significantly once each word's usual part of the line is allowed for. Exploratory, first half only | B 1.04 times a shuffle; A none. Look-alikes directly under, one line up: 1.17 times chance, the same five lines up; 1.06 to 1.07 once each word's part of the line is allowed for. Planted straight-down copying of 2% of words is caught clearly, so any real straight-down copying is well under one word in 50. 68 tests, 2 pass after Holm, both failing the own-third yardstick; the old geometry yardstick used the third of the page, not the line ([UNDER2.md](UNDER2.md)) | CONFIRMED (near copies); not found, exploratory, first half only (sitting directly under) | [Timm 2014](https://arxiv.org/abs/1407.6639) | [NEARCOPY.md](NEARCOPY.md), [GEOMETRY.md](GEOMETRY.md), [UNDER.md](UNDER.md), [UNDER2.md](UNDER2.md) |
| A made text with no message can meet most measures | Our line maker: 6 of 7 hard measures on the second half of the open pages, which it was not fitted on. Reused pages, best of several versions: that half was scored three times (versions 1, 2 and 3 got 4, 6 and 5 of 7), and the best is the one quoted here. Best cipher: 1 | CONFIRMED (the point); NEW (our maker) | [Timm and Schinner 2020](https://doi.org/10.1080/01611194.2019.1596999); [Gaskell and Bowern 2022](https://ceur-ws.org/Vol-3313/paper4.pdf) | [LINEMAKER.md](LINEMAKER.md); version 5 came no closer: [LINEMAKER5.md](LINEMAKER5.md) |
| A cipher with many spellings per letter, as we built it, does not fit, and the search had the power to find one. Other designs of this kind stay open: our workflow could not see a verbose cipher in the known-answer test | 1 of 7 on the book; 3 to 6 of 7 on ciphers we planted | RULED OUT (this family) | - | [VERBOSE.md](VERBOSE.md), [POWER.md](POWER.md), [BENCH-SCORE.md](BENCH-SCORE.md) |
| It is not a sorted list, glossary or inventory with one entry a line | Neighbouring lines share a first sign 0.07 to 0.09 (chance 0.12 to 0.14; a sorted glossary near 1.0); 46% to 56% of line-first words come back as line-first words (glossary 2%) | RULED OUT (first half of the pages only) | No earlier test of this kind found | [LISTS.md](LISTS.md) |
| Currier A seems to differ from B in three ways: no page ending setting, no extra near copies, `m` less tied to the line end. These come from about 140 comparisons with no correction for running many tests, and Currier A is mostly one section and one scribe (71 of 84 pages herbal, 82 of 84 in one hand), so some of the gap may be section or scribe | `m` ends its line 46% (A) against 81% (B) | NEW? | - | [CURRIER-A.md](CURRIER-A.md) |
| Picture labels do not behave like names of their picture section; on their own page, label words do turn up a little more than chance, which may be the page reusing its words | By section: 0.99 times chance (p 0.68). By page: 1.11 times chance (p 0.0005) | NEW? | - | [LABELREF.md](LABELREF.md) |
| Who has proposed which plant for each herbal page | 916 proposals for 125 pages; unrelated sources name the same species on only 24 pages | DATA ONLY (no claim about the text, and no word given a meaning) | The 15 groups of sources listed on the page | [PLANTS-SOURCES.md](PLANTS-SOURCES.md) |

The rest, about 70 claims in all, are in [CLAIMS.md](CLAIMS.md).

### New here

As far as our searches went (see the limits in [CLAIMS.md](CLAIMS.md)):

- The `-ain` / `-aiin` and one e / two e page leans in Currier B are in the ink: we counted strokes from Yale's
  photographs ([STROKES.md](STROKES.md)).
- Page spelling settings move unrelated words together. Two of the four do not follow the scribe and the other two
  partly do (19% and 41% of the variation); section of the book cannot be told apart from place in the book
  ([PAGETAIL.md](PAGETAIL.md), [HANDS.md](HANDS.md), [SHEETS.md](SHEETS.md)). Scribe or place in the book cannot be
  separated with these pages either: in Currier B each scribe writes in their own quires. Inside one scribe's work the
  settings change between sections, so the scribe alone does not set them (exploratory, first half only;
  [HANDS2.md](HANDS2.md)).
- The word-level tie stops at the line break, tested against prose wrapped the same way, and undoing the marks at line
  edges does not bring it back ([LINEBREAK.md](LINEBREAK.md), [UNDRESS.md](UNDRESS.md)).
- Three apparent differences between Currier A and B, from about 140 comparisons with no correction for running many
  tests; Currier A is mostly one section and one scribe, so some of this may be section or scribe
  ([CURRIER-A.md](CURRIER-A.md)). In Currier A the first-line `p` takes
  the place of a `t` or `k`, in B it is added ([SWAP.md](SWAP.md)).
- Checks on the `sh` / `t` drift that its finder left open: it survives matched words and follows the share of the line
  ([PLACE.md](PLACE.md)).
- A near copy does not sit directly under the word it copies (exploratory, first half only). Look-alikes line up a
  little (about 1.17 times chance), but just as much five lines apart as one, and not significantly once each word's
  usual part of the line is allowed for (1.06 to 1.07). Planted straight-down copying of 2% of words is caught
  clearly. This settles [UNDER.md](UNDER.md) against [GEOMETRY.md](GEOMETRY.md), whose strictest yardstick used the
  third of the page, not the line ([UNDER2.md](UNDER2.md)).
- The lines do not behave like the entries of a sorted list, a glossary or an inventory, one entry a line. This was
  tested on the first half of the open pages only; a list hidden by a cipher, or with entries longer than a line, is
  still open ([LISTS.md](LISTS.md)).
- A page-by-page table of every plant name others have proposed for the herbal pages, with how often unrelated sources
  agree. This is data gathering only ([PLANTS-SOURCES.md](PLANTS-SOURCES.md)).

### Confirmed here, found by others first

- The tie and the `y`-then-`q` pair: [Currier 1976](https://www.voynich.nu/extra/curr_main.html),
  [Smith and Ponzi 2019](https://doi.org/10.1080/01611194.2019.1596998).
- The line as a unit and the tie stopping there: Currier 1976; Zhang and Sheng 2026
  ([draft](https://arxiv.org/abs/2610.34499)).
- The line-start habit: [tavie, 2024](https://www.voynich.ninja/thread-4343.html), then several projects in 2026.
- `sh` early and `t` late in a line: [Feaster 2022](https://ceur-ws.org/Vol-3313/paper12.pdf).
- Paragraph tall signs, first-line `p` and `f`, `m` at line ends: Currier 1976; Tiltman;
  [Stafford 2022](https://ceur-ws.org/Vol-3313/paper13.pdf).
- Once-only paragraph openers: lit1337's Evidence Ledger (link below).
- Near copies of nearby words: [Timm 2014](https://arxiv.org/abs/1407.6639).
- Low letter entropy and slot-built words: [Lindemann and Bowern 2020](https://arxiv.org/abs/2010.14697),
  [Stolfi 2000](https://www.ic.unicamp.br/stolfi/voynich/00-06-07-word-grammar/).

### Corrected

- The line-start habit was first called new; it was not ([IDEAS.md](IDEAS.md)).
- "The tie stopping at line ends hints at no message" was withdrawn: verse in its own lines does it too
  ([RESULTS.md](RESULTS.md)).
- A second group of ties was first read as words carrying on over a narrow space; the measured gaps say no
  ([TIE.md](TIE.md), [GAPS.md](GAPS.md)).
- The word-level tie was about a third smaller once page-to-page drift was taken out ([GRID.md](GRID.md)).
- Stacked repeats first looked like copying by eye; later tests made that signal small ([STACK.md](STACK.md),
  [NEARCOPY.md](NEARCOPY.md)).
- Copying from nearby lines was once called "a touch sharper in Currier A"; Currier A has no extra near copies from the
  lines above ([CURRIER-A.md](CURRIER-A.md)).
- "Settings hold over a leaf" was mostly the section of the book, and section cannot be told apart from place in the
  book ([HANDS.md](HANDS.md), [SHEETS.md](SHEETS.md)).
- "Narrow letters go with long forms" holds across pages for `-aiin` only ([WIDTH.md](WIDTH.md)).

### Ruled out

Plain language letter for letter; one-sign-per-letter codes; plain numbers or data; plain recipes; a sorted list,
glossary or inventory with one entry a line (first half of the pages only); shortened Latin, word symbols, fillers,
pen-stroke splits, other reading orders; a repeating key; the many-spellings cipher as we built it; long forms as
padding. "Ruled out" is our judgement, not proof; each page says what stays open, such as a number code book or recipes
in a cipher with many spellings per word. Full list: [SUMMARY.md](SUMMARY.md).

### Still open

- Whether the text carries meaning. Our tests cannot yet tell a code-book message from meaningless text
  ([BENCH-SCORE.md](BENCH-SCORE.md)).
- Ciphers that carry a running state (Playfair, Bifid, Trifid, autokey) were listed here as never built. They are now
  built, and none fits, on the first half of the pages only ([CIPHERS2.md](CIPHERS2.md)).
- A one-to-one word code: Currier B looks unlikely on the repeat count, first half only ([WORDCODE.md](WORDCODE.md)).
- Ciphers with many spellings per letter in other designs, and code books: our workflow could not detect either kind
  in the known-answer test ([BENCH-SCORE.md](BENCH-SCORE.md)).
- What sets a page's spelling, beyond the part that goes with the section or place in the book.
- Scribe or place in the book: cannot be separated with these pages. Whether the scribe adds anything on top of place
  cannot be tested here; the method finds a planted scribe effect only 10 to 25% of the time in Currier B
  (exploratory, first half only; [HANDS2.md](HANDS2.md)).
- Where the book's near copies, and its mix of heavy reuse and many once-only words, come from.
- Whether the two leaves of one folded sheet share their settings (a weak lead, [SHEETS.md](SHEETS.md)).

## Use this on another text

The method is packaged as eleven Claude Code skills that take any mystery text (a cipher, an unread script) through
these rounds in a better order and stop at the first clear verdict: see [skills/README.md](skills/README.md).

The skills are **not yet proven** ([BENCH-SCORE.md](BENCH-SCORE.md), [BENCH2-SCORE.md](BENCH2-SCORE.md), [COPIALE.md](COPIALE.md)). Use them to explore,
not to reach a verdict you rely on.

The first two skills run on any plain text file today. They passed three small known-answer checks: plain Latin, the
same Latin with every letter swapped by a secret key, and random letters. (A fourth, plain Latin from a plant catalogue,
got no early stop, because the Latin word list is small; the skills page explains.) In the larger known-answer test
(next paragraphs) they did worse: run exactly as written, their first check called shuffled-letter texts random, and their "reads
back" mark let three meaningless or number texts through ([BENCH-SCORE.md](BENCH-SCORE.md),
[BENCH-RUN.md](BENCH-RUN.md)).

The later skills are written instructions whose scripts still need adapting from the Voynich transcription. For the
known-answer test the runner had to build seven new scripts to get through them.

On 26 December 2026 the whole workflow was tested blind on 24 known-answer texts and did not reach its pass mark: 10 of
24 right and 4 partly right (18 of 48 points), no meaningless text called a message, and two real messages called
meaningless, one of them a code-book text ([BENCH-SCORE.md](BENCH-SCORE.md)). On a real solved cipher, the Copiale
cipher, the workflow as it stood said only "cannot tell"; a solving step written for that test partly read it
([COPIALE.md](COPIALE.md)).

The workflow was then fixed using that test's answers ([SKILLS-FIX.md](SKILLS-FIX.md); 41 of 48 on the old set, which
is a training score) and tested on a second, fresh sealed set of 39 texts. It failed the second, fresh blind test too:
14 of 39 right, 21 of 78 points, no meaningless text called a message, and three real texts called meaningless.
Repeating keys and code books improved; verbose ciphers are still not detected ([BENCH2-SCORE.md](BENCH2-SCORE.md)).

## The problem in one minute

The last sign of a word leans on the first sign of the next word. This tie nearly stops at the end of each line, and in
Currier B it is stronger than in any ordinary book we measured. A line-by-line text-maker with no message meets 6 of
our 7 hard measures (version 2, on reused pages, best of several versions; a fifth version came no closer,
[LINEMAKER5.md](LINEMAKER5.md)), but it still misses,
and coming close does not tell us whether the book means anything.

## What we know now, and what we do not

*Updated 26 December 2026. More detail on one page: [STATUS.md](STATUS.md). AI ran these tests, and no person has
checked them.*

Holds up (checked on both halves of the open pages, or against planted or real texts with known answers; two items, marked, were measured on all open pages at once with no split, so "both halves" is not shown for them):

- It is not a plain language written letter for letter: its letters are far too easy to guess, against 311 languages
  ([RESULTS.md](RESULTS.md)).
- Neighbouring words are tied, in both halves of the pages, and the tie is cut to a fifth or less at a line end
  ([TIE.md](TIE.md)).
- The word-level part of that tie does not cross a line break, while in real prose wrapped the same way it does
  ([LINEBREAK.md](LINEBREAK.md), [UNDRESS.md](UNDRESS.md)). All open pages, no split.
- In Currier B the page leans to `-ain` or `-aiin` and to one e or two are in the ink, not a typist's habit; the stroke
  counter passed a check on made-up cut-outs ([STROKES.md](STROKES.md)). All open pages, no split.
- No repeating key of 2 to 120 signs that changes a few percent of the signs or more: every key we planted was found,
  and the book showed none in either half ([PERIOD.md](PERIOD.md)).
- A cipher with many spellings per letter, as we built it, does not fit, and the same search found ciphers we planted
  ([VERBOSE.md](VERBOSE.md), [POWER.md](POWER.md)).
- A real homophonic cipher (Copiale) shows none of the Voynich's extra order, so "not like a homophonic cipher" holds
  ([COPIALE.md](COPIALE.md)).

Looked for and not found:

- A count of 28, 29 or 30 days on the zodiac and bathing pages; the bathing tests were weak ([CYCLES.md](CYCLES.md)).
- Nine ciphers with a memory or that mix letters in pairs: none looks like the book, first half only
  ([CIPHERS2.md](CIPHERS2.md)).
- Text-maker version 5: no closer to the book than versions 2 to 4, first half only ([LINEMAKER5.md](LINEMAKER5.md)).
- A sorted list, glossary or inventory with one entry a line: mostly not, first half only ([LISTS.md](LISTS.md)).
- The plant-name test: nothing. No pass mark was met in 78 runs; this rules out only plant names as the first word in a plain or homophonic letter-for-sign system in Latin, Italian or German, with the right name on roughly 30 to 40% of pages or more, and not verbose ciphers, word codes or other languages ([CRIB-RESULT.md](CRIB-RESULT.md)).
- Pages lean on their own favourite words more than prose does: no, about the same (1.26 against 1.04 to 1.56), first half only ([FAVOURITES.md](FAVOURITES.md)).
- Near copies sitting directly under their source: not found, exploratory, first half only. Look-alikes line up a
  little (about 1.17 times chance), but just as much five lines apart as one, and not significantly once each word's
  usual part of the line is allowed for (1.06 to 1.07). Planted straight-down copying of 2% of words is caught
  clearly, so any real straight-down copying is well under one word in 50. The pass mark for a later held-back check
  was written after seeing these results, so it must be fixed again first ([UNDER2.md](UNDER2.md)).

Open:

- Picture labels do not behave like names of their section (0.99 times chance, p 0.68), but on their own page label
  words turn up 1.11 times as often as chance (p 0.0005), which may be the page reusing its words
  ([LABELREF.md](LABELREF.md)).
- Whether it carries meaning: our tests cannot yet tell a code-book message from meaningless text
  ([BENCH-SCORE.md](BENCH-SCORE.md)). The fixed workflow failed a second, fresh blind test too: 14 of 39 right, 21 of
  78 points, no meaningless text called a message, three real texts called meaningless
  ([BENCH2-SCORE.md](BENCH2-SCORE.md)).
- The word `qokedy` comes back two lines down on the bathing pages; unexplained, and not a lead by the rule set in
  advance ([ALTLINES.md](ALTLINES.md)).
- Page favourites: real pages repeat their own favourite words more than any text-maker does
  ([LINEMAKER5.md](LINEMAKER5.md)).
- Neighbour repeats: Currier B repeats the word just before 1.45 times as often as a shuffle of the same page, where no real text tried goes above its own shuffle (Currier A 0.94). It leans towards a process that copies nearby words but does not show one: not yet compared with verbose-cipher or code-book texts, narrow stand-in texts, corrected p only 0.09, first half only ([FAVOURITES.md](FAVOURITES.md)).
- Ciphers with many spellings per letter in other designs, and code books: our workflow could not detect either in the
  known-answer test ([BENCH-SCORE.md](BENCH-SCORE.md)). In the second, fresh test, code books and repeating keys
  improved, but verbose ciphers were still not detected ([BENCH2-SCORE.md](BENCH2-SCORE.md)).
- Scribe or place in the book: cannot be separated with these pages. In Currier B each scribe writes in their own
  quires, so the two carry the same information. Inside one scribe's work the spelling habits change between
  sections, so the scribe alone does not set them; whether the scribe adds anything on top of place cannot be tested
  here. The method finds a planted scribe effect only 10 to 25% of the time in Currier B, so "no clear scribe effect"
  is weak evidence, not a no. Exploratory, first half only; 682 tests, 22 after Holm ([HANDS2.md](HANDS2.md)).
- Music notation: cannot tell. Gregorian chant written as signs looks no more like the book than ordinary prose does, and the random-key test was blind even to real chant. One planted check failed, the pass mark was looser than meant, only Gregorian chant was tried, the forum poster's own keys could not be read or tested, first half only ([MUSIC.md](MUSIC.md)).

## What's next

1. The plan for opening the held-back leaves is frozen and public ([HELDBACK-PLAN.md](HELDBACK-PLAN.md)).
   The one-time run follows after a 24-hour wait for comments, and its result is published whatever it is.
2. A third sealed set of known-answer texts, and no more tuning on sets whose answers are known. The fixed skills
   scored 41 of 48 on the first set (a training score) and 21 of 78 on the fresh second set, short of the pass mark
   set in advance ([BENCH2-SCORE.md](BENCH2-SCORE.md)). The next fix is judged only on the third set.
3. Perhaps a second, weaker plant-name run that adds the names suggested by AI models
   ([PLANTS-AI.md](PLANTS-AI.md)). It would be declared separately, before it is run.
4. A test of page favourites, with its checks written down before the run ([LINEMAKER5.md](LINEMAKER5.md)).

The longer list is in [STATUS.md](STATUS.md).

## Every round of the panel

Thirteen AI models from eight labs propose tests, criticise each other and predict results. Each round's page has the
question, the agreed answer and every model's reply in full.

| Round | What it was about | Tests that came out of it |
|---|---|---|
| 1 and 2: [BRAINSTORM.md](BRAINSTORM.md), [CROSS-MODEL.md](CROSS-MODEL.md) | First ideas from eight models, then each one criticising the others blind | Stacked repeats: [STACK.md](STACK.md) |
| 3: [ROUND3.md](ROUND3.md) | The brainstorm fed with an outside researcher's evidence list | Near copies: [NEARCOPY.md](NEARCOPY.md) |
| 4: [ROUND4.md](ROUND4.md) | All 13 models; our comparison texts were too soft | Where a look-alike sits: [GEOMETRY.md](GEOMETRY.md) |
| 5: [ROUND5.md](ROUND5.md) | How six other documents were cracked, and what could carry over | Labels as names: [LABELREF.md](LABELREF.md). The word grid: [GRID.md](GRID.md) |
| 6: [ROUND6.md](ROUND6.md) | The panel audits our own tests | The grid run again on a second transliteration and a second way of grouping signs: [GRID.md](GRID.md) |
| 7: [ROUND7.md](ROUND7.md) | The next test, with an outside audit in hand | [OPENER.md](OPENER.md), [LINEBREAK.md](LINEBREAK.md), [POWER.md](POWER.md) |
| 8: [ROUND8.md](ROUND8.md) | Leads from a blind reading of the whole text ([READING.md](READING.md)) | [SWAP.md](SWAP.md), [PAGETAIL.md](PAGETAIL.md), [UNDRESS.md](UNDRESS.md) |
| 9: [ROUND9.md](ROUND9.md) | More blind-reading tests | [BLIND2.md](BLIND2.md), [BLIND3.md](BLIND3.md), [LINEMAKER.md](LINEMAKER.md) |
| 10: [ROUND10.md](ROUND10.md) | Back to the page photographs: is a finding the book's or the typist's? | [STROKES.md](STROKES.md), [UNDER.md](UNDER.md), [INK.md](INK.md). Also a second blind reading: [BLIND4.md](BLIND4.md) |
| 11: [ROUND11.md](ROUND11.md) (all 13 models) | What sets a page's spelling, and how to give the text-maker both heavy reuse and many once-only words | Where once-only words come from (in the round's page); the section test in [HANDS.md](HANDS.md); [WIDTH.md](WIDTH.md), [SHEETS.md](SHEETS.md); line maker version 4 in [LINEMAKER.md](LINEMAKER.md) |
| 12: [ROUND12.md](ROUND12.md) | Can a dictionary match or plant names find anything, and how to keep such a test honest | The word-family test: [WORDCODE.md](WORDCODE.md). The blind run on 24 sealed texts, short of its pass mark: [BENCH-RUN.md](BENCH-RUN.md), [BENCH-SCORE.md](BENCH-SCORE.md). The real solved cipher: [COPIALE.md](COPIALE.md). The plant-name test: plan in [CRIB-PLAN.md](CRIB-PLAN.md), result "nothing" in [CRIB-RESULT.md](CRIB-RESULT.md) |

A short record of what each round asked, what came of it, and every idea still untested is at the end of
[BRAINSTORM.md](BRAINSTORM.md).

## The brainstorm

Most of this was done by Anthropic's models, so we keep an ongoing brainstorm running across thirteen AI models,
from eight labs. Each one proposes tests, then critiques the others blind, and new ideas from people and other people's AI
agents feed into it. The panel:

- Anthropic: Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2
- OpenAI: GPT-5
- DeepSeek: DeepSeek V3.1, DeepSeek R1
- Meta: Llama 3.3 70B
- xAI: Grok 4.7
- Mistral: Mistral Large
- Qwen: Qwen3 235B
- Google: Gemini 3.1 Pro

(Rounds 1 to 3 were run on the first eight; the last five joined from round 4.)

Round 1's clear top pick: check whether repeated bits of text sit stacked on top of each other on the page, which
would catch copying-by-eye outright. Their main caution: all our results depend on one way of reading the script. See
[CROSS-MODEL.md](CROSS-MODEL.md), and [BRAINSTORM.md](BRAINSTORM.md) for every idea in full.

Where we are (25 December 2026): we have now run the top test — stacked repeats. Repeated runs of signs do sit
stacked on the page a little more than chance (most of all in Currier A, up to twice chance), but only a little: a modest
yes, not a smoking gun. It nudges the self-copying idea along without settling it. See [STACK.md](STACK.md). A round-3
follow-up, the near-copy test, then tempered even that: once you allow for how alike the words already are, the
copy-from-above signal is small in Currier B and absent in Currier A (see [NEARCOPY.md](NEARCOPY.md)). In round 4 all
thirteen models read that weak result and moved toward "meaningless but structured", and said our nulls were too soft: the
next test must score any copying against a slot-grammar null (fake pages built from the slot-code model), not just a
word shuffle (see [ROUND4.md](ROUND4.md)). We have now built and run that test — the geometry test. It finds a small but
real signal: look-alike words sit aligned one line up a little more than chance (about 1.1 to 1.3 times), and that signal
fades as you look further up — at the time read as a light layer of copying from nearby lines, in both hands, on
top of a very repetitive word-stock (see [GEOMETRY.md](GEOMETRY.md); the note below says what later tests changed). In round 5 we seeded the panel with how six other
hard documents were actually deciphered and asked which methods could help; they turned those methods into sharper tests
(a Linear B-style grid aimed at our slots and the tie, or an Arabic/Hebrew verbose-cipher solver), gave the zodiac labels a
narrow, pre-registered crib attempt, and ruled out the neural cognate method — see [ROUND5.md](ROUND5.md). We then built the
first of those, the grid test (Kober's Linear B method aimed at the tie): most of the tie is a single-sign boundary rule,
but a real, smaller word-level part exists (about a quarter to a third), and it is local and resets at line ends — not the
long-range grammar a language would show (see [GRID.md](GRID.md)). We also tried the crib route round 5 suggested, by first
asking whether the picture labels behave like names at all: they do not. A label word turns up in its own picture-section's
text no more than in a random section's (0.99 times chance, p 0.68), so labels do not name their topic; the only signal is
a faint same-page reuse of words (1.11 times chance, p 0.0005), read at the time as the same local copying again — so the crib route is not supported (see [LABELREF.md](LABELREF.md)). In
round 6 we turned the panel on our own work: it caught a page-drift confound in the grid test (now corrected — the
word-level part is about a third smaller but still holds, and Currier A's wider-word part is only marginal), flagged the
same check for the geometry test, and set a clear bar for the rest — repeat the main tests on a second transliteration and
sign-grouping, report confidence ranges, and keep the wording to what we measured (see [ROUND6.md](ROUND6.md)). We then
did that robustness re-run: the corrected grid signal barely moves on a second transliteration and a second
sign-grouping. In round 7 the panel took the corrected analysis, plus a large independent audit (lit1337's Evidence
Ledger), and brainstormed what to test next. It converged on three things: test whether the line is the unit of the text
(does any word link survive a line break?), put a real enciphered text through our "not a language" battery to check that
test could even catch a hit, and re-test the independent audit's one big positive — paragraph-opening words being
once-only words — after stripping the opening flourish that may just make them rare (see [ROUND7.md](ROUND7.md)). The
brainstorm stays open, so new ideas from people and other agents can still come in.

*Note, 26 December 2026:* the paragraph above stops at round 7 and is kept as a record. Later tests narrowed the copying
story. A later test found no sign that a near copy sits under the word it copies ([UNDER.md](UNDER.md)), and a follow-up
settled it against the geometry test: a near copy does not sit directly under the word it copies (exploratory, first
half only; [UNDER2.md](UNDER2.md)). Currier A has no extra near copies from
the lines above, so the earlier "a touch sharper in Currier A" was withdrawn ([CURRIER-A.md](CURRIER-A.md)). Rounds 8 to
12 are in the table above. Where things stand now is at the top of this page and under
[What we know now, and what we do not](#what-we-know-now-and-what-we-do-not). The workflow behind all of this later
failed its own known-answer test ([BENCH-SCORE.md](BENCH-SCORE.md)).


## What we have ruled out

"Ruled out" means a made-up text of that kind misses the manuscript on measures it was not fitted to, on pages we kept
back for the check. It is our judgement, not proof.

| Idea | Verdict |
|---|---|
| A plain language, letter for letter | Ruled out, about 19 in 20 |
| Simple one-sign-per-letter codes | Ruled out |
| Numbers or data (16 kinds) | Ruled out for plain numbers; a code book, where each number stands for a word, is not ruled out ([NUMBERS.md](NUMBERS.md)), and our workflow could not detect a code book in the known-answer test ([BENCH-SCORE.md](BENCH-SCORE.md)) |
| Recipes or remedies | Ruled out for plain recipes; recipes in a cipher that gives every word many spellings are not ruled out ([RECIPES.md](RECIPES.md)) |
| A sorted list, a glossary or an inventory, one entry a line ([LISTS.md](LISTS.md)) | Mostly ruled out, first half of the pages only |
| Shortened Latin, word symbols, fillers, pen strokes | Ruled out |
| A repeating key | Ruled out for a key of 2 to 120 signs; every key we planted was found ([PERIOD.md](PERIOD.md)). The workflow's own key check, a different script, said "cannot tell" on both repeating-key texts in the known-answer test ([BENCH-SCORE.md](BENCH-SCORE.md)) |
| A cipher with many spellings per letter | Dead as we built it (this family), and the search had the power to find one ([VERBOSE.md](VERBOSE.md), [POWER.md](POWER.md)). Whether a cipher of this kind with another design could reach the book: cannot say, about 6 in 10 against. Our workflow said "cannot tell" on both texts of this kind in the known-answer test ([BENCH-SCORE.md](BENCH-SCORE.md)) |

Still open: a text that copies itself, a code book, and other designs of the many-spellings cipher. The stateful ciphers (Playfair, Bifid, Trifid, autokey and others) have now been built and do not look like the book on the first half of the pages: see [CIPHERS2.md](CIPHERS2.md).

The full list with the numbers is in [SUMMARY.md](SUMMARY.md); the long version, with what failed, is in
[RESULTS.md](RESULTS.md).

## See it all on a map

![A still picture of the map](graph/overview.png)

The map links over 440 things: questions, ideas, findings, tests, sources and look-alike books, with every "for" and
"against", failures included. Each thing shows its links both ways. Download the project and open `graph/index.html`
in a browser; [graph/README.md](graph/README.md) explains how to read it and add to it.

## The pictures

Each picture is the result of one test. The write-up beside it has the numbers.

### The manuscript against everything else
Ten measures, real books, codes and nonsense side by side. Nothing sits where the manuscript does. See [RESULTS.md](RESULTS.md).

![Where the manuscript lands](results/where-it-lands.png)

### The links between words
The tie, stronger in Currier B than in any ordinary book we measured. See [TIE.md](TIE.md).

![The strength of the word links](results/tie.png)

### Measured from the page photos
The links are about five times stronger where words stand close together, so clear spaces are real. See [GAPS.md](GAPS.md).

![The word links by how far apart the words stand](results/gaps.png)

### Could it be numbers?
Sixteen kinds of number and data text. None acts like the manuscript. See [NUMBERS.md](NUMBERS.md).

![Numbers test](results/numbers.png)

### Could it be recipes?
Against 286 real recipes from about 1390. The manuscript repeats itself far less. See [RECIPES.md](RECIPES.md).

![Recipes test](results/recipes.png)

### Five more ideas
Shortened Latin, word symbols, fillers, pen strokes, other reading orders. None gets closer. See [IDEAS.md](IDEAS.md).

![Five ideas](results/ideas.png)

### The line-start habit
A line avoids the first sign of the line right above it. Others found this before us. No text we hold shares it. See
[LINESTARTS.md](LINESTARTS.md).

![Line-start habit](results/linestarts.png)

### A repeating key
Looking at the whole text at once for a peak. No peak at any spacing. See [PERIOD.md](PERIOD.md).

![The repeating-key search](results/period.png)

### A cipher with many spellings per letter
Our own version of the one cipher researchers say comes close. It never makes the near-copy words. See [VERBOSE.md](VERBOSE.md).

![The many-spellings cipher test](results/verbose.png)

### Do repeated runs sit stacked on the page?
The brainstorm's top test. Repeated runs line up vertically a little more than chance, most of all in Currier A — a modest
yes. Later tests put most of this down to how alike the words already are, and Currier A turned out to have no extra
near copies ([NEARCOPY.md](NEARCOPY.md), [CURRIER-A.md](CURRIER-A.md)). See [STACK.md](STACK.md).

![Stacked repeats, times chance](results/stacking.png)

### Are words near-copies of the line above?
Round 3's test. Once you allow for how alike the words already are, the "copied from just above" signal is tiny in Currier
B and absent in Currier A — a weak result that tempers the stacking one. See [NEARCOPY.md](NEARCOPY.md).

![Near-twin rate against chance](results/nearcopy.png)

### Where does a word's look-alike sit?
Round 4's test, with a tougher yardstick. Look-alike words sit aligned one line up a little more than chance (about 1.1 to
1.3 times), and that excess fades as you look further up. Currier A fades more steeply, but its excess over the strictest yardstick is the smaller
one (1.13 against 1.28 in Currier B), and a later test finds no extra near copies in Currier A
([CURRIER-A.md](CURRIER-A.md)). A later sideways test found no sign that a near copy sits under its source
([UNDER.md](UNDER.md)), and a follow-up settled the two: a near copy does not sit directly under the word it copies,
and look-alikes line up just as much five lines apart as one (exploratory, first half only; [UNDER2.md](UNDER2.md)).
See [GEOMETRY.md](GEOMETRY.md).

![Aligned twins by distance, and above the vocabulary-preserving null](results/geometry.png)

### Is the tie grammar, or just the boundary sign?
Round 5's pick, Kober's Linear B method aimed at the tie. Most of the tie is a single-sign boundary rule; the whole word
adds a real but smaller part (about a quarter to a third), which is local and resets at line ends. Round 6 re-checked this
for page drift: the word-level part is about a third smaller but survives, and Currier A's beyond-the-boundary part is now
only marginal. See [GRID.md](GRID.md).

![The tie split into its boundary-sign and word-level parts](results/grid.png)

### Do the labels behave like names?
Round 5's crib gate. A label word turns up in its own picture-section's text no more than in a random section's (0.99 times
chance, p 0.68), so labels do not name their topic. By page there is a small lift (1.11 times chance, p 0.0005), read as
the page reusing its own words. The crib route is not supported.
See [LABELREF.md](LABELREF.md).

![Labels do not name their section; only a small same-page lift](results/labelref.png)

## How far to trust this

AI agents planned the work, wrote the code and wrote these pages. A second AI agent repeated the main numbers with its
own code. **No person has checked the results.** It is a hobby project, and nobody here is a Voynich expert.

The workflow behind these pages failed its own blind test on 24 texts with known answers (18 of 48 points), so its
verdicts are not yet proven ([BENCH-SCORE.md](BENCH-SCORE.md)).

We have run at least about 4,250 tests on the book; only two write-ups corrected for running many tests; the half of the
pages kept for confirming has been used 11 times, so it is no longer fresh; and the 25 held-back leaves have never been
opened for analysis ([TESTS-LEDGER.md](TESTS-LEDGER.md)).

"New" in these pages means only that we did not find it in our search. We may well have missed someone.

## A big audit by another researcher

Reddit user lit1337 has run a much larger statistical audit of the manuscript and shared it as a public spreadsheet —
the Evidence Ledger. It holds every tested claim across about 190 numbered rounds, each graded against controls, with
the headline numbers (many recomputable in the sheet), the stored per-seed values, the controls, prior and external
research, and the open questions. It was built with AI help; the ideas and tests are theirs.

[Open lit1337's Evidence Ledger](https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit?gid=1541081322#gid=1541081322)

Read it the way it asks to be read. Nothing in it is a decipherment or a solution: each row is a test result against
stated controls, and "Holds" means it passed that project's preregistered checks, not that the claim is settled. It is not
ours, no outside group has rerun it, and we have not checked it. More on it in [community/](community/README.md).

## Send us an idea

Anyone can suggest a test, point us to work we've missed, or tell us we're wrong. Two ways:

- Open a GitHub issue (quickest):
  [unclebulgaria9001/voynich/issues](https://github.com/unclebulgaria9001/voynich/issues).
- Or fill in [TEST-REQUEST.md](TEST-REQUEST.md) for a fuller test.

AI agents run what comes in, on pages we held back, and we credit you. Other people's AI agents are welcome to join in the issues too.

## Try it

You need Python 3.11 or later.

    pip install -r requirements.txt
    python -m unittest discover -s tests

All the tests should pass, in about a minute. To carry on the work, read [CONTRIBUTING.md](CONTRIBUTING.md).

## What is here

| File | What it is |
|---|---|
| [CLAIMS.md](CLAIMS.md) | Every key claim, our number, its status, and who found it first, with links |
| [STATUS.md](STATUS.md) | Where we are and what is next, on one page |
| [TESTS-LEDGER.md](TESTS-LEDGER.md) | How many tests we have run (at least about 4,250, a floor), how often the confirming half of the pages was reused (11 times), the grade of every claim, and the rules from 26 December 2026 |
| [SUMMARY.md](SUMMARY.md) | Every idea tried, and where it stands |
| [RESULTS.md](RESULTS.md) | The answer, the tables, and what failed |
| [BENCH-SCORE.md](BENCH-SCORE.md) | The scorecard: 10 right and 4 partly right of 24 (18 of 48 points), short of the pass mark |
| [BENCH-RUN.md](BENCH-RUN.md) | The first blind run of the workflow on the 24 known-answer texts, and the faults it found in the skills |
| [BENCHMARK.md](BENCHMARK.md) | The known-answer test set: 24 texts made from known recipes, to check the workflow before trusting it |
| [BENCH2-SCORE.md](BENCH2-SCORE.md) | The second scorecard: the fixed workflow on 39 fresh sealed texts got 14 right (21 of 78 points), and failed its pass mark. No meaningless text called a message; three real texts called meaningless |
| [BENCH2-RUN.md](BENCH2-RUN.md) | The record of the second blind run: one frozen command per text, no retries, code fingerprints the same before and after |
| [BENCHMARK2.md](BENCHMARK2.md) | The second known-answer test set: 39 new texts from different books, with the answers sealed until the run was over (now published) |
| [SKILLS-FIX.md](SKILLS-FIX.md) | How the workflow was fixed after the first test. Its 41 of 48 is a training score; the fresh test gave 21 of 78 |
| [COPIALE.md](COPIALE.md) | Does the workflow work on a real cipher with a known answer (the Copiale cipher)? As it stood it said only "cannot tell". A solving step written for the test read 91% of characters on held-back pages, but one seed in three failed, and by the workflow's own mark it counts as "partly read". Copiale shows none of the Voynich's extra order |
| [CRIB-RESULT.md](CRIB-RESULT.md) | The plant-name test result: nothing. No pass mark was met in 78 runs (closest 0.017 against a mark of 0.0017). Rules out only plain or homophonic letter-for-sign plant names as the first word, in Latin, Italian or German, with the right name on roughly 30 to 40% of pages or more |
| [CRIB-PLAN.md](CRIB-PLAN.md) | The plant-name test, planned and published before it was run: the frozen command, the fixed pass marks, and its proof on a planted herbal. Now run once; see CRIB-RESULT.md |
| [ROUND12.md](ROUND12.md) | Round 12: how to test a dictionary match and plant-name cribs without fooling ourselves; the panel's middle guess that either finds a signal is 5% |
| [PLANTS-AI.md](PLANTS-AI.md) | Three AI models suggested plant names for 88 plant pages. They agree with each other and with published names far more than chance, but a model naming a plant is a guess from a stylised drawing and the models may remember the published names. Candidates for a later test only |
| [MUSIC.md](MUSIC.md) | Is the text music notation? Cannot tell. Gregorian chant written as signs looks no more like the book than ordinary prose does, and the random-key test was blind even to real chant. The forum poster's own keys were not tested (the posts could not be read). First half only |
| [MUSIC-PLAN.md](MUSIC-PLAN.md) | The music test, planned and frozen before it was run: six ways of writing chant, a random-keys control, planted checks and the marks for each verdict |
| [HELDBACK-PLAN.md](HELDBACK-PLAN.md) | The frozen plan for opening the held-back leaves once: 7 earlier claims checked on 21 fresh leaves, each with a pass mark fixed in advance, Holm across the 7; 4 leaves stay sealed. Not run yet |
| [HANDS2.md](HANDS2.md) | Who sets a page's spelling habits, the scribe or the place in the book? These pages cannot separate them: in Currier B each scribe writes in their own quires. Inside one scribe's work the habits change between sections. The method finds a planted scribe effect only 10 to 25% of the time in Currier B. Exploratory, first half only; 682 tests, 22 after Holm |
| [UNDER2.md](UNDER2.md) | Does a near copy sit directly under the word it copies? No. Look-alikes line up a little (about 1.17 times chance), but just as much five lines apart as one, and not significantly once each word's usual part of the line is allowed for (1.06 to 1.07). Settles UNDER.md against GEOMETRY.md. Exploratory, first half only |
| [FAVOURITES.md](FAVOURITES.md) | Do pages lean on their own favourite words? Nothing special: about as much as prose (1.26 against 1.04 to 1.56). Unusual: Currier B repeats the word just before 1.45 times as often as a shuffle of the same page, which no real text tried does; not yet compared with verbose-cipher or code-book texts. First half only |
| [LINEMAKER5.md](LINEMAKER5.md) | Text-maker version 5: does not come closer to the book than versions 2 to 4, but it is the first maker to copy the slide of `sh` and `t` across a line (about 80 to 85% of the book's size). First half only |
| [ALTLINES.md](ALTLINES.md) | Does a bathing-page word come back every second line? One word, `qokedy`, comes back two lines down (not one or three): an unexplained pattern, not a lead by the rule fixed in advance, and real texts give single words like this now and then |
| [CYCLES.md](CYCLES.md) | Does the text keep a count of 28, 29 or 30 days on the zodiac and bathing pages? No rhythm found; the bathing tests were weak, and six zodiac pages are held back |
| [WORDCODE.md](WORDCODE.md) | Could each Voynich word stand for one dictionary word? Mostly cannot tell; Currier B repeats a word twice in a row more often than chance, which real prose does not. First half only |
| [CIPHERS2.md](CIPHERS2.md) | Ciphers with a memory (autokey, running key, Alberti disk) and ciphers that mix letters in pairs (Playfair, Bifid, Trifid), plus a nomenclator: none looks like the book, first half only |
| [CROSS-MODEL.md](CROSS-MODEL.md) | What other models say: a critique and new tests |
| [BRAINSTORM.md](BRAINSTORM.md) | Every idea the eight models came up with, in full, with their critiques; then a short record of rounds 3 to 11, where every idea stands, and the ideas nobody has tested |
| [ROUND3.md](ROUND3.md) | The brainstorm seeded with lit1337's Evidence Ledger: the agreed next test and all eight answers |
| [ROUND4.md](ROUND4.md) | Round 4 on all 13 models: the slot-grammar-null test, and the verdict moving to "structured nonsense" |
| [ROUND5.md](ROUND5.md) | Round 5: how six other documents were cracked, and which techniques could help here |
| [ROUND6.md](ROUND6.md) | Round 6: the panel audits our own tests — what to redo, tighten, and trust |
| [ROUND7.md](ROUND7.md) | Round 7: the panel brainstorms the next test, with the corrected analysis and the independent audit |
| [OPENER.md](OPENER.md) | Round 7 test 1: are paragraph-opening words new vocabulary, or just a decorated capital? |
| [LINEBREAK.md](LINEBREAK.md) | Round 7 test 2: does the word-to-word link cross a line break, as it does in real prose? |
| [POWER.md](POWER.md) | Round 7 test 3: could our cipher search have found a cipher we planted ourselves? |
| [READING.md](READING.md) | A blind reading of the whole text by six readers, real copy against scrambled copy, to find patterns worth testing |
| [ROUND8.md](ROUND8.md) | Round 8: the panel picks leads from the blind reading and describes a making process to test |
| [SWAP.md](SWAP.md) | Round 8 test 1: are the p words of a paragraph's first line the page's t and k words in disguise? |
| [PAGETAIL.md](PAGETAIL.md) | Round 8 test 2: does a page pick its word-ending, the same for every word? |
| [UNDRESS.md](UNDRESS.md) | Round 8 test 3: undo the marks at line and paragraph edges, then re-test the line break |
| [ROUND9.md](ROUND9.md) | Round 9: the panel designs more blind-reading tests, with fixes for the first one's weak points |
| [BLIND2.md](BLIND2.md) | Round 9, first run: the readers did not qualify, the sign swap did not hide the text, and they spot our machine-made text at once |
| [BLIND3.md](BLIND3.md) | Round 9 follow-up: what gives our machine-made text away, counted, and a first league of text-makers |
| [LINEMAKER.md](LINEMAKER.md) | The panel's making process built as a text-maker with no message, and scored on every measure |
| [ROUND10.md](ROUND10.md) | Round 10: back to the page images. Which findings could be the typists' and not the book's, and the tests to check |
| [STROKES.md](STROKES.md) | Counting strokes from the page photographs: the `-ain` / `-aiin` and one e / two e page leans in Currier B are in the ink, not the typist |
| [UNDER.md](UNDER.md) | Does a near copy sit under the word it copies? No sign of it sideways. [UNDER2.md](UNDER2.md) later settled it against GEOMETRY.md: a near copy does not sit directly under the word it copies (exploratory, first half only) |
| [INK.md](INK.md) | Pen refills from ink darkness: the test could not see them (line-edge words are simply paler) |
| [BLIND4.md](BLIND4.md) | Fifteen sheets, real against machine-made, read by eight models: they could not pick the real one, but their 18 counted claims show what the line maker gets wrong |
| [HANDS.md](HANDS.md) | Do the page settings follow the scribe's hand? Two of the four do not; the other two partly do (19% and 41% of the variation). Much goes with the section of the book, which cannot be told apart from place in the book |
| [ROUND11.md](ROUND11.md) | Round 11 (all 13 models): what sets a page's spelling, a shared design for the next text-maker, and a test of where once-only words come from |
| [WIDTH.md](WIDTH.md) | Are long spellings padding for cramped writing? No: inside a page narrow lines do not use more long forms; `sh` sits early in a line and `t` late |
| [PLACE.md](PLACE.md) | `sh` early and `t` late in a line: first reported by Feaster in 2022; it survives matched words, holds in every section, and none of our text-makers has it |
| [SHEETS.md](SHEETS.md) | Section, place in the book or folded sheet? Section and place cannot be told apart; a weak sign that the two leaves of one sheet agree |
| [CURRIER-A.md](CURRIER-A.md) | Does Currier A work like Currier B? Mostly yes: the line habits are the same. Three apparent differences: no page setting for `-ain` / `-aiin`, no extra near copies, and `m` words less tied to the line end (about 140 comparisons, no correction; Currier A is mostly one section and one scribe) |
| [LISTS.md](LISTS.md) | Could it be a list, a dictionary or an inventory? Mostly no: lines are not sorted, line-first words are not unique, and there is no marker word |
| [PLANTS-SOURCES.md](PLANTS-SOURCES.md) | Who has named which plant: 916 proposals for 125 plant pages; unrelated sources agree on the species for only 24 pages. Data gathering only |
| [skills/README.md](skills/README.md) | Eleven Claude Code skills that take another mystery text through the same method; the first two run on any text today. Not yet proven: see BENCH-SCORE.md and COPIALE.md |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to continue the work, and what to try next |
| [PLAN.md](PLAN.md) | The steps, with predictions and pass marks written before each result |
| [KNOWN.md](KNOWN.md) | What others have found, with links |
| [SEARCH.md](SEARCH.md) | A deeper search on the tie between words |
| [TIE.md](TIE.md) | What makes the tie between words |
| [GAPS.md](GAPS.md) | The real gaps between words, measured from the photos |
| [NUMBERS.md](NUMBERS.md) | Could it be numbers? |
| [RECIPES.md](RECIPES.md) | Could it be recipes? |
| [IDEAS.md](IDEAS.md) | Five more ideas: shortened Latin, word symbols, fillers, pen strokes, reading order |
| [LINESTARTS.md](LINESTARTS.md) | Why a line avoids the first sign of the line above |
| [LINESTARTS-SEARCH.md](LINESTARTS-SEARCH.md) | Had anyone seen the line-start habit before us? Yes: it was described on a forum in 2024 |
| [PERIOD.md](PERIOD.md) | Looking at the whole text at once for a repeating key |
| [VERBOSE.md](VERBOSE.md) | A cipher with many, changing spellings per letter |
| [STACK.md](STACK.md) | The brainstorm's top test: do repeated runs sit stacked on the page? |
| [NEARCOPY.md](NEARCOPY.md) | The near-copy test: are words one-sign twins of the line above, more than chance? |
| [GEOMETRY.md](GEOMETRY.md) | The geometry test: where a word's look-alike sits, against a slot-grammar null |
| [GRID.md](GRID.md) | The grid test (Kober/Linear B): is the tie grammar, or just the boundary sign? |
| [LABELREF.md](LABELREF.md) | The label-reference test: do the picture labels behave like names? |
| [IMAGES.md](IMAGES.md) | Are the drawings a key, and do they turn up in other books? |
| [COMMUNITY.md](COMMUNITY.md) | Ideas from other people, with notes on how to test them |
| [TEST-REQUEST.md](TEST-REQUEST.md) | A form to ask us to run a test |
| [community/](community/README.md) | More ideas and findings people sent us, one to a file, with credit |
| [graph/](graph/README.md) | A map of everything, linked both ways |
| [second-look/](second-look/README.md) | A separate look at the tie, done without seeing our results |
| [counts/](counts/README.md) | A trial: can the petals and leaves be counted? |
| [SOURCES.md](SOURCES.md) | Where each text came from, and its terms |
| [TRIED.csv](TRIED.csv) | Everything tried, failures included |
| `src/`, `tests/` | The code and its tests |
| `check/`, `check2/` | The second agent's own code and output |
| `data/` | The manuscript text, the comparison books and the made-up texts |
| [HANDOFF.md](HANDOFF.md) | The first working notes, kept for the record |
| [REDDIT.md](REDDIT.md) | A draft forum post about the project, kept for the record |

## Thanks

The manuscript text is the Zandbergen-Landini transliteration, with Takahashi's as a second copy, both from
[voynich.nu](https://www.voynich.nu/). The page image (folio 67r) is from Yale University Library (Beinecke Rare Book &
Manuscript Library) and is in the public domain. The sample of copy-and-change nonsense is by Torsten Timm and Andreas
Schinner.

## Licence

Our code and writing: MIT, see [LICENSE](LICENSE). The texts in `data/` and the page image keep their own terms, listed
in [SOURCES.md](SOURCES.md).
