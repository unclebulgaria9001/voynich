# Gerard proving ground: what our "nothing" results do and do not rule out

Built and run on 27 December 2026, on a book that can be read: John Gerard's Herball, 1633 edition, as typed by the
Text Creation Partnership. Nothing new was run on the manuscript's pages, and no held-back leaf was touched.

## The answer

Our tests can see a real link between pictures and words, but only some kinds of link. On plain Gerard, where the
answer is known to be yes, every test found it. Then I disguised the book step by step.

The three recipe-page "nothing" results therefore rule out some writing systems and not others:

- They rule out labels written as plain words, as words in a one-to-one word code, or as words with changing endings,
  repeated in the text beside them. A test the size of the manuscript's found those 76 to 100 times in 100.
- They do **not** rule out labels spelled with several signs for one letter (homophones), labels cut short to 3
  letters, or labels that are catalogue numbers. At the manuscript's size the label test found those 0 to 7 times
  in 100.
- The row test (do labels in one row look alike?) held up under every disguise, so its "nothing" says the most: the
  manuscript's rows do not behave like Gerard's groups of plants that share a name.
- The picture-count test (more drawings, more text?) found Gerard's very strong link only 60 times in 100 at the
  manuscript's size. Its "nothing" is weak evidence.

What you need to do: treat the label "nothing" as "no plain or word-coded names", not as "no names". The planned
tests for "a page showing a thing has a word for it" and "alike pictures share words" work on Gerard, but the second
one only just: even here, where the link is certain, the effect is small.

One flaw turned up in the project's own label test. Its chance test moves labels one at a time. When the same label
word repeats inside a unit, that makes chance look too tidy, and a true "nothing" can pass. It changes none of the
manuscript's verdicts (they were all "nothing"), but any future label "lead" should be checked with the safer chance
test described below.

## In short

- The book: 854 chapters, 2,784 captioned woodcuts, 619 chapters with 2 or more woodcuts, 645,385 words of running
  text and 24,725 words of captions.
- Plain Gerard: 82.8% of first-word labels turn up in their own chapter's text, against 2.8% by chance. The manuscript
  figure was 2.9% (3 of 105), against 2.8% by chance.
- Disguises that the label test survives at manuscript size: a word code (100 in 100) and random endings (76 in 100).
- Disguises that hide the link from it: homophones (0 in 100), labels cut to 3 letters (7 in 100) or 4 letters (28 in
  100), and catalogue numbers (0 in 100).
- Shuffling the text among chapters (a true "nothing") gave "lost" on every link test, as it should.
- The rarity test (claim B) is not a link test: it said "found" at every step, including the true "nothing".
- In a text of 6,720 words, 92% of Gerard's first-word labels never appear. In the manuscript, 67% of labels never
  appear (96 of 143). Gerard's captions are rarer words than the manuscript's labels, not commoner.
- The planned picture tests: "a drawn thing has a word" was found in Gerard except under homophones and the true
  "nothing". "Alike pictures share words" was found except under homophones, random endings and the true "nothing".

## Rules fixed before any test was run

(Only this heading was changed, from a title to a section heading.)

Written 27 December 2026, after the book was parsed (counts only) and before any statistic was worked out on it.
The results are added below this section later; this section is not changed after the first test runs.

## The label word of a caption (three declared forms)

A caption is the printed text under one woodcut, for example "1 Gramen pratense. Medow Grasse." Words are runs of
letters, lower-cased, spelled as printed (u for v, i for j and so on are left alone). Numbers are not words.

A content word is a word of 3 or more letters that is not on this short list of small words:
the, and, with, his, her, its, that, which, this, for, from, are, was, our, their, into, called, other, also, or, of,
in, to, by, as, at, on, is, de, et, cum, sive, seu, vel, aut, aliis, quae, qui, quod, siue, alia, alius, alter.

- L1, first word: the caption's first content word (in Gerard this is usually the first word of the Latin name).
- L2, rarest word: the caption's content word that is least frequent in the whole book (captions and running text
  together); a tie goes to the earlier word.
- L3, all words: every content word of the caption, each counted as a label.

A caption with no content word gives no label. The label is chosen on the plain text; each degradation then changes
that same word.

The head word of a caption (used to say which woodcuts show "the same kind of plant" in tests e and f) is its L1 word.

## Units

- Chapter: one `<div type="chapter">`. Its labels are its captions' label words, in printed order. Its text is all
  running text in the chapter, without the chapter title, the section headings, the captions, marginal notes, or
  untyped words.
- Printed page: the stretch between two page breaks. Its labels are the captions on it; its text is the chapter text
  on it.
- Block: 3 chapters with at least one woodcut, next to each other in book order (the stand-in for a manuscript page
  with 2 to 4 rows; each chapter plays a row).

## The tests and their pass marks

| Test | Question | Statistic and chance test | Pass mark |
|---|---|---|---|
| a, A_chap | Do a chapter's labels turn up in that chapter's text more than in other chapters' text? | `recipe_core.test_A_page` with chapters as pages: share of labels found (exact word) in their own chapter's text; labels dealt among all chapters | Holm over the recipe plan's 7 tests |
| a, A_row | The manuscript's row form | `recipe_core.test_A_row`: chapters are rows, blocks are pages; labels dealt among the chapters of the same block | the same |
| a, A_page | The manuscript's page form | `recipe_core.test_A_page` with printed pages | the same |
| b, B_unseen and B_atmost1 | Are labels rarer than running text? | `recipe_core.test_B`: labels from the odd-numbered chapters (in book order), running text from the even-numbered chapters; control words a fixed random sample of 5,000 words of the odd chapters' text; matched by length class | the same |
| c, ROWLAB | Do labels in one chapter share beginnings, endings or spelling more than labels in other chapters? | `rowlab_core.run_all` unchanged (rows = chapters, pages = blocks; letters play the signs). Because that code compares every pair, it runs on blocks drawn at random (fixed seed) until about 500 labels | Holm over its 9 tests |
| d, PICREC | Does a chapter with more woodcuts have more text? | The picrec Q1 statistic (inside each block, correlation of woodcut count with the logarithm of the word count, times the number of chapters, added over blocks); 10,000 random rearrangements of word counts inside blocks, plus the page-position guard | p at most 0.05 and below the guard's p |
| e, a drawn thing has a word | For each plant kind (a head word in captions of 3 or more chapters): is there a word in its chapters' text and rare elsewhere? | The PICWORD family E statistic: for each word, share of the kind's chapters with it minus share of other chapters with it; best over all words; averaged over kinds. Chance test: every kind's chapter set moved together by the same random offset in chapter order (199 offsets), which keeps runs of neighbouring chapters together, as the manuscript test keeps sheets together | p at most 0.0125 |
| f, alike pictures share words | Are pairs of chapters whose captions share head words more alike in words? | The PICWORD family F statistic: rank correlation, over pairs of chapters at least 5 apart, between head-word overlap (shared over either) and word overlap (shared distinct words over either, on samples of up to 400 words). Chance test: head words moved by a random offset in chapter order (199 offsets) | p at most 0.0125 |

Shuffles: 2,000 for the recipe and row tests (the smallest possible p, 0.0005, is under every Holm mark), 10,000 for
d. Fixed seed 20261227.

"Found" means the test passes its pass mark. "Lost" means it does not.

## Manuscript-sized draws

Gerard is far bigger than the manuscript's recipe pages. So tests a (row form), b, c and d are also run on 100 random
draws the size of the manuscript tests (7 blocks for a and c, 143 labels with 6,720 words of running text and 1,280
control words for b, 6 blocks for d, using `picrec_core.Q1` itself), with 999 shuffles each, and the share of draws
that pass is reported.

## Degradation steps

Each step is applied to the whole book, captions and text, unless it says otherwise. Random choices use the fixed seed.

1. (i) Plain: spelling as printed.
2. (ii) Word code: every distinct word replaced by its own random code word of the same length (one-to-one).
3. (iii) Endings: in every word of 4 or more letters, the last 2 letters are replaced by an ending drawn at random,
   each time, from: none, e, s, es, en, ed, y, ie.
4. (iv) Homophones: every letter has 3 signs; each time a letter is written, one of its 3 signs is chosen at random.
5. (v) Short labels: label words cut to their first 4 letters (v4) or first 3 letters (v3); the text keeps full words.
6. (vi) Catalogue numbers: each woodcut's label replaced by its number in a running count through the book (0001 to
   2784), which the text never uses. Tests e and f keep their kinds, because in the manuscript the kind would come
   from the picture, not the label.
7. (vii) True nothing: chapter texts shuffled among chapters (and page texts among pages); captions stay.

---

Results follow below.

## The book, as parsed

`src/gerard_parse.py` read the typed file as data only (it refuses any file that declares entities) and saved a
compact copy at `data/herbal/gerard1633_parsed.json`, outside the download folder (the downloaded XML file itself is
not included in this public copy).

| What | Count |
|---|---|
| Chapters | 854 |
| Chapters with at least one woodcut | 844 |
| Chapters with 2 or more woodcuts | 619 |
| Chapters with 5 or more woodcuts | 184 |
| Captioned woodcuts inside chapters | 2,784 (3 of them with an empty caption) |
| Page breaks in the file | 1,742 |
| Printed pages with chapter text or woodcuts | 1,632 |
| Printed pages with at least one woodcut | 1,335 (967 with 2 or more) |
| Words of running text in chapters | 645,385 |
| Words in captions | 24,725 |
| Labels under each rule | first word 2,781; rarest word 2,781; all words 18,796 |

These match the earlier count made when the book was chosen, a working note not published here (2,788 captions in the whole file; 4 of them are on the title
page, not in a chapter). The 281 blocks of 3 neighbouring chapters hold 843 chapters.

## Results on plain Gerard

Every test, on the whole book, rule L1 (first word) unless named. "By chance" is the average over the shuffles.

| Test | What was measured | Gerard | By chance | p | Verdict by the manuscript plan's pass mark |
|---|---|---|---|---|---|
| a. Label in own chapter's text | Share of labels found in their own chapter | 0.828 | 0.036 | 0.0005 | lead |
| a. Row form (chapters inside a block of 3) | The same, labels moved only inside the block | 0.829 | 0.507 | 0.0005 | lead |
| a. Page form (printed pages) | Share of labels found on their own printed page's text | 0.499 | 0.018 | 0.0005 | lead |
| a. Rule L2 (rarest word), own chapter | as above | 0.508 | 0.004 | 0.0005 | lead |
| a. Rule L3 (all words), own chapter | as above | 0.641 | 0.169 | 0.0005 | lead |
| b. Labels never in running text | Share of labels never seen in the even-numbered chapters' text | 0.310 | 0.188 | 0.0005 | lead |
| b. Labels seen at most once | as above | 0.453 | 0.267 | 0.0005 | lead |
| c. Same beginning in a chapter | Pairs of labels in one chapter with the same first two letters | 0.720 | 0.364 | 0.0005 | lead (row question) |
| c. Same beginning in a block, different chapters | as above, page question | 0.203 | 0.027 | 0.0005 | lead (page question) |
| c. Next-door labels | Same last two letters, neighbours minus other pairs | 0.052 | 0.000 | 0.07 | nothing (neighbour question) |
| d. More woodcuts, more text | Picrec statistic over 281 blocks | 423.7 | -0.1 | 0.0001 | lead (page-position guard p 0.0069, larger) |
| e. A drawn thing has a word | Mean best gap over 62 plant kinds | 0.926 | 0.789 | 0.005 | lead |
| f. Alike pictures share words | Rank correlation over 352,380 pairs of chapters | 0.033 | 0.004 | 0.005 | lead |

Notes on the table:

- The row form of test a has a high chance value (0.507) because neighbouring chapters are often about the same kind
  of plant and share its name. The link still stands out clearly.
- In test c the row effect comes mostly from repeated head words: five kinds of plantain in one chapter all start
  "Plantago". With the rarest word (L2) the row question is still a lead (0.293 against 0.100).
- In test e, 47 of the 62 kinds have a word that is in every one of their chapters and in under 10 in 100 of the other
  chapters. For 29 kinds the best word is the head word itself.
- In test f the effect is small even here, where it is certain: pairs of chapters that share a head word share 17.7
  in 100 of their words, against 16.3 for pairs that share none.

## The main product: which disguises hide the link

Each column is one disguise applied to the whole book, then every test run again. The steps are defined in the rules
section below. "Found" means the test passed its pass mark.

### On the whole book (rule L1, first word)

For test a, this table uses the safer whole-text chance test (see "A flaw found"); the original chance test gave the
same verdicts for rule L1.

| Test | Plain | Word code | Random endings | Homophones | Labels cut to 4 letters | Labels cut to 3 letters | Catalogue numbers | Text shuffled (true nothing) |
|---|---|---|---|---|---|---|---|---|
| a. Label in own chapter | found | found | found | found | found | found | lost | lost |
| a. Row form | found | found | found | found | found | found | lost | lost |
| a. Page form | found | found | found | found | found | found | lost | lost |
| b. Labels are rare words | found | found | found | found | found | found | found | found |
| c. Labels in one chapter alike | found | found | found | found | found | found | found | found |
| c. Labels in one block alike | found | found | found | found | found | found | found | found |
| c. Next-door labels alike | lost | found | lost | lost | found | lost | found | lost |
| d. More woodcuts, more text | found | found | found | found | found | found | found | lost |
| e. A drawn thing has a word | found | found | found | lost | found | found | found | lost |
| f. Alike pictures share words | found | found | lost | lost | found | found | found | lost |

On the whole book, test a survives homophones and short labels only because there are 2,781 labels: the effect is
tiny. Under homophones 0.6 in 100 labels are found in their own chapter (0.02 in 100 by chance). With labels cut to
3 letters, 3.2 in 100 are found (1.9 by chance).

### At the manuscript's size (share of 100 draws found)

This is the table that matters for the manuscript, because its tests had about 100 labels and 17 to 20 rows.
First number: rule L1 (first word); second: rule L2 (rarest word). Test d does not use labels, so it has one number.

| Test | Plain | Word code | Random endings | Homophones | Labels cut to 4 letters | Labels cut to 3 letters | Catalogue numbers | Text shuffled (true nothing) |
|---|---|---|---|---|---|---|---|---|
| a. Row form (7 blocks of 3 chapters) | 1.00 / 1.00 | 1.00 / 1.00 | 0.76 / 0.76 | 0.00 / 0.00 | 0.28 / 0.14 | 0.07 / 0.00 | 0.00 / 0.00 | 0.02 / 0.00 |
| b. Labels are rare words (143 labels) | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.48 / 0.21 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| c. Labels in one chapter alike (7 blocks) | 0.99 / 0.85 | 0.97 / 0.82 | 0.99 / 0.80 | 0.81 / 0.51 | 1.00 / 0.82 | 1.00 / 0.80 | 0.75 / 0.75 | 0.99 / 0.86 |
| c. Labels in one block alike | 0.49 / 0.28 | 0.37 / 0.07 | 0.54 / 0.18 | 0.23 / 0.07 | 0.56 / 0.13 | 0.53 / 0.13 | 1.00 / 1.00 | 0.49 / 0.27 |
| d. More woodcuts, more text (6 blocks) | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.06 |

How to read the two "true nothing" cells that are high:

- Test b fires with the text shuffled because it never asks about a link. It only asks whether labels are rarer
  words than running text. That stays true however the text is moved.
- Test c fires with the text shuffled because it looks only at the labels, not at the text. Gerard's captions in one
  chapter really do share a name, whatever the text does.

Test e and f were run on the whole book only. I did not run them at the size of the manuscript's groups.

### What this means for each kind of writing system

| If the manuscript's labels were... | Would our label test (a) have seen it? | Would the row test (c) have seen it? |
|---|---|---|
| Plain words, repeated in the text beside them | yes | yes, if a row's labels share a name |
| Words in a one-to-one word code | yes | yes, if they share a code word |
| Words whose endings change from place to place | mostly (76 in 100) | yes |
| Spelled with several signs for one letter, chosen freely (homophones) | no | often (51 to 81 in 100) |
| Shortened to 3 or 4 letters while the text spells them out | rarely (0 to 28 in 100) | yes |
| Catalogue numbers that the text never repeats | no | yes, if the numbers run in order (75 in 100) |

## Comparison with the manuscript's numbers

| Number | Manuscript (open recipe pages) | Gerard, plain, manuscript-sized | Gerard, plain, whole book |
|---|---|---|---|
| Labels found in their own row's text | 3 of 105 (0.029), chance 0.028 | first word 0.82, rarest word 0.51 | first word 0.83, chance 0.51 inside a block |
| Labels never in running text | 96 of 143 (0.67), in 6,720 words | first word 0.92, rarest word 0.98, all words not run | first word 0.07, rarest word 0.29, all words 0.06 (in 645,385 words) |
| Labels seen at most once | 112 of 143 (0.78) | not kept | first word 0.45, rarest word 0.78 (half the book) |
| Row question, same beginning | 0.087, chance 0.095 | found in 99 of 100 draws | 0.720, chance 0.364 |
| More drawings, more text | p 0.49 and 0.14 (two counters) | found in 60 of 100 draws (median p 0.023) | p 0.0001 |

What the comparison shows:

- The manuscript's labels behave like Gerard's only after a disguise. Its labels turn up beside their own row no more
  than chance (0.029 against 0.028). Gerard's do so at 0.83 in plain spelling, at 0.006 under homophones, and at 0.032
  against 0.024 with labels cut to 3 letters. The manuscript sits where the homophone, short-label and catalogue-number
  versions of Gerard sit, and far from the plain, word-code and changing-ending versions.
- The share of labels never seen depends mostly on how much running text there is. In a 6,720-word stretch, as in the
  manuscript test, 92 in 100 of Gerard's first-word labels never appear. In the whole book only 7 in 100 never appear.
  So the manuscript's 67 in 100 is not unusually high. If anything its labels are less rare than Gerard's captions in
  the same amount of text. That is the opposite of what "labels are names" would suggest on its own, though I'm not
  sure how much to make of it, because the manuscript's running text is from other sections and Gerard's is from
  other chapters of the same kind of book.
- The row question gave a clear "lead" in Gerard under every disguise, and "nothing" in the manuscript. In Gerard it
  fires because kinds of one plant are drawn together and share a name. So the manuscript's rows are not groups that
  share a written name in that way, unless its rows are not groups of related things at all.

What the comparison does not show:

- Gerard is an easy case. It is printed, in English and Latin, written over a century after the manuscript. Each
  woodcut shows one plant kind, the captions are several words long, and the text names the plants on purpose.
- It does not show that the manuscript uses homophones, short labels or catalogue numbers. It shows only that those
  systems, and others not tried, are not ruled out by our "nothing" results.
- The disguises are simple and made by me. A real writing system could mix them, or work in ways I did not try.
- The manuscript's rows were tied to its text by typing order, which a later count found to be right for passages but
  often wrong for which label sits by which drawing. Gerard's units are clean. Real uncertainty in the manuscript's
  units makes its tests weaker than Gerard's draws suggest.

## A flaw found in the label test's chance test

The recipe label test (claim A) deals label words one at a time among units. In Gerard, many label words repeat
inside one unit: 37 in 100 first-word labels repeat a word already on their printed page.

Words that repeat move together in the real book, but one by one in the shuffle. So the shuffle looks tidier than
real chance. With the text shuffled (a true "nothing"), the page form with all caption words passed (p 0.0005).

I checked it a second way, with 10 different text shuffles (`src/gerard_check_vii.py`,
`results/gerard_check_vii.json`). The chapter form gave p at or under 0.05 in 3 of 10 shuffles for both rules, where
a fair test would do so about 1 time in 20. The p values spread out to both ends (0.002 to 0.99), the mark of a chance
test that is too narrow.

The fix is a chance test that hands each unit another unit's whole text, keeping each unit's labels together
(`src/gerard_unitnull.py`, `results/gerard_unitnull.json`). With it, the true "nothing" is "lost" under every rule and
form, and every other verdict on rules L1 and L3 stays the same. Two cells of rule L2 change: the page form with
labels cut to 3 letters goes from found to lost, and the row form under homophones goes from lost to found.

This does not change any manuscript verdict, because the manuscript's label tests all said "nothing". But a future
label "lead" from the old chance test could be a false alarm if labels repeat inside a unit. At the manuscript's size
the old chance test gave a false "lead" in 2 of 100 true-nothing draws, under the 5 in 100 allowed, so the effect is
small at that size.

## Limits

- One book, and an easy one. Its link is printed and planned, so these results show what the tests can see at best.
- The label rules, the block of 3 chapters, the 5-chapter gap in test f, the list of small words and the disguises are
  my choices, fixed before running. Other reasonable choices would give somewhat different numbers.
- Some kinds in tests e and f are not plants ("author", "arbor"), because the head word was taken mechanically.
- The row test runs on about 500 labels drawn from the book (the project's code compares every pair of labels, so the
  whole book is too big for it).
- Tests e and f use 199 offsets, so their smallest possible p is 0.005, under their pass mark of 0.0125 but not by
  much. Test e under homophones missed by a little (p 0.015).
- The control words for test b are a sample of 5,000, not every word, to keep memory low.
- I ran about 430 tests on Gerard (45 at each of 8 steps on the whole book, 72 for the safer claim A test, plus the
  manuscript-sized draws and two checks). None was on the manuscript. The manuscript's test count does not change.
- The parse places woodcuts where the typed file puts them (often at the end of a description), so their printed page
  is right but their exact place on the page is not known.

## Files

| What | Where |
|---|---|
| Parser | `src/gerard_parse.py` |
| Parsed book (made from the CC0 typed text; the downloaded XML file itself is not included here) | `data/herbal/gerard1633_parsed.json` |
| Shared code (labels, disguises, tests d, e, f) | `src/gerard_core.py` |
| Whole-book run, one step at a time | `src/gerard_run.py`, results in `results/gerard_step_<step>.json` |
| Manuscript-sized draws | `src/gerard_size.py`, results in `results/gerard_size_<step>.json` |
| Safer chance test for claim A | `src/gerard_unitnull.py`, `results/gerard_unitnull.json` |
| Checks | `src/gerard_check.py` (the light versions give the same numbers as the project's code), `src/gerard_check_vii.py` |
| Tables | `src/gerard_table.py`, `results/gerard_table.json`, `results/gerard_parse.json` |

The project's own code was used unchanged: `recipe_core.test_A_row`, `test_A_page` and `test_B`, `rowlab_core`
(`LabelSet`, `run_all`, `verdicts`) and `picrec_core.Q1`. Only their internal batch sizes were lowered at run time to
save memory, which does not change any number (checked in `results/gerard_check.json`).

## Sources and credit

- Gerard, J., and Johnson, T., The herball or Generall historie of plantes (London: Adam Islip, Joice Norton and
  Richard Whitakers, 1633). Typed text by the Text Creation Partnership (EEBO-TCP Phase I), text A01622,
  https://github.com/textcreationpartnership/A01622 . Released under Creative Commons 0 1.0 Universal (CC0, "no rights
  reserved"); the TCP asks for credit, given here with thanks.
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733 .
- The manuscript numbers come from the project's RECIPE-RESULT.md, ROWLAB-RESULT.md and PICREC-RESULT.md, on the typed
  text by Zandbergen and Landini, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .

AI wrote and ran this, and no person has checked it.
