# Round 16, part one: the blind gut read

27 December 2026. A tally of what nine Claude models said when they were shown the typed text with no pictures, no page
names and no section names. No decoding was tried and no word was given a meaning. The held-back leaves were never
loaded. These are leads only.

## The answer

The models' breaks follow the writing style much better than the picture subject. Most of all they follow the switch
between the book's two writing styles, style A and style B (known as Currier A and B), which almost always goes with a
change of scribe. Of the panel's 119 breaks, 93 fall exactly on a change of writing style, where random breaks would
land on about 13.

Every subject change the models found is also a change of writing style. The four subject changes that come with no
style change got almost no votes. The seven style changes inside the plant pages, with no subject change, got five to
eight votes each.

Six of the nine models said outright that they recognised the manuscript. So this agreement may come partly from
memory. It is not independent evidence.

## In short

- Nine models answered: Claude Fable 5.2, Fable 5, Opus 5.5, Opus 4.5, Opus 4.1, Sonnet 5.5, Sonnet 4.6, Haiku 5.5 and
  Haiku 4.5. Opus 4.8 and Opus 4.7 were stopped by an automatic filter and gave no answer. Sonnet 4.5 gave no answer
  because the tool could not reach that model ("it may not exist or you may not have access to it", twice).
- Breaks: the panel beats chance on subject, writing style, scribe and gathering (a bundle of folded sheets sewn
  together). It does best on writing style. A run of missing or held-back leaves on its own makes no break the models
  can see.
- The two Haiku models do worst: they are close to chance on style, and only 5 of their 10 and 5 of their 7 breaks
  land exactly on a true boundary of any kind. The seven others land 88 to 93 in every 100 of theirs on one (a
  random break would land on one about 26 times in 100).
- Pages that do not fit: all nine named page 80 (f57v, a wheel page among the plant pages) and page 85 (f66r, a
  page with no picture, which the earlier story round also could not fit). These two pages are the two halves of
  one folded sheet. Eight named page 83 (f65r, a single line) and page 123 (the big fold-out rosette page).
- Seven of nine picked out pages 81 and 82 (leaf 58) as heavy in words ending in "al" and "ar". This agrees with the
  relay's lead on leaf 58.
- Common words: at least 6 of 9 agree that `daiin`, `ol`, `or` and `ar` are small joining words, that `aiin` is an
  ending or a split-off tail, that `chol`, `chedy` and `shedy` are content words, and (weakly) that `dar` is a small
  joining word. All nine treat the `qok-` words as one family of forms, but they do not agree on its job.
- Gut read: 6 of 9 think a real language lies underneath (3 written plainly, 2 disguised by a wordy code, 1 in a
  simple letter swap). The other 3 think the text was made by a procedure, with little plain meaning. The newer
  models lean to "made by a procedure"; the older ones lean to real language and are a little more sure.
- Five suggestions were named by 3 or more models. All five have been tested in this project already, at least in
  part, or are on the to-do list.

## How the round worked

Each model got the same sheet: the typed text of the 171 open pages in page order, numbered 1 to 171, with no page
names, section names or pictures. It answered six questions: where the text breaks, what each stretch feels like,
which pages do not fit, the job of the twenty commonest words, a gut read, and where to look next. The sheet is
`results/gut/blind/question_sheet.txt`; the answers are the
`gut_<MODEL>.md` files beside it.

A break "between page n and page n+1" is scored at position n. There are 170 possible positions.

I compared the breaks with five kinds of true boundary, worked out from the key file and the project's structure
files. Labels used below:

- Subject: the picture subject of the page, grouped as plants, sky and wheels, bathing, the fold-out, recipes (jars
  and plant parts) and starred text. Pages with no picture go with their neighbours.
- Style: writing style A or B. Pages with no style marked (mostly the wheel pages) count as a third value.
- Scribe: the scribe number in the project's structure files.
- Gathering: the bundle of folded sheets the page belongs to.
- Gap: a place where leaves are missing between two neighbouring open pages, either lost from the manuscript or held
  back by this project for later checks. The models could not see these gaps.

"Near" means on the boundary or within one page of it.

The chance baseline puts the same number of breaks at random among the 170 positions, 10,000 times (seed 20261227).
"Share as good" is the share of random draws that do at least as well. The script is
`results/gut/blind/tally.py` and its counts are in
`tally.json` in the same folder. I read each model's breaks by hand. Fable 5 described the style switches inside the
plant pages as one item; I counted each switch it named, which gives it 22 breaks. Sonnet 4.6's vague
"between 86 and 93" I counted as 86.

## The true boundaries

| Kind | How many | Where (break after page n) |
|---|---|---|
| Subject | 11 | 79, 80, 82, 86, 104, 120, 127, 129, 135, 149, 153 |
| Style | 19 | 40, 42, 50, 54, 60, 68, 74, 76, 78, 79, 80, 82, 84, 86, 104, 127, 141, 147, 153 |
| Scribe | 24 | the style changes except 82, plus 64, 66, 122, 123, 169, 170 |
| Gathering | 17 | 12, 26, 38, 50, 64, 68, 78, 86, 96, 100, 102, 104, 120, 127, 139, 149, 153 |
| Gap | 20 | 10, 12, 18, 28, 50, 56, 66, 68, 82, 96, 102, 104, 114, 118, 139, 149, 153, 157, 163, 169 |

These overlap a great deal. Style and scribe share 18 of their places. Seven of the 11 subject changes are also style
changes. Only 44 of the 170 positions have any true boundary at all.

## Break scores

Each cell: near hits (the average for random breaks; the share of random draws as good).

| Model | Breaks | Subject | Style | Scribe | Gathering | Gap |
|---|---|---|---|---|---|---|
| Fable 5.2 | 15 | 6 (2.5; 0.02) | 13 (4.1; 0.00) | 14 (5.0; 0.00) | 8 (4.3; 0.03) | 4 (5.0; 0.81) |
| Fable 5 | 22 | 9 (3.8; 0.004) | 19 (6.1; 0.00) | 20 (7.4; 0.00) | 9 (6.4; 0.14) | 5 (7.4; 0.92) |
| Opus 5.5 | 15 | 8 (2.5; 0.001) | 14 (4.1; 0.00) | 13 (5.0; 0.00) | 7 (4.3; 0.09) | 4 (5.0; 0.81) |
| Opus 4.5 | 8 | 2 (1.4; 0.41) | 5 (2.2; 0.04) | 6 (2.7; 0.02) | 3 (2.3; 0.41) | 1 (2.7; 0.97) |
| Opus 4.1 | 15 | 6 (2.6; 0.02) | 14 (4.1; 0.00) | 15 (5.0; 0.00) | 7 (4.3; 0.10) | 4 (5.0; 0.81) |
| Sonnet 5.5 | 17 | 6 (2.9; 0.05) | 14 (4.7; 0.00) | 14 (5.7; 0.00) | 7 (4.9; 0.18) | 5 (5.7; 0.73) |
| Sonnet 4.6 | 10 | 6 (1.7; 0.002) | 9 (2.8; 0.00) | 9 (3.3; 0.001) | 5 (2.9; 0.12) | 3 (3.4; 0.72) |
| Haiku 5.5 | 10 | 5 (1.7; 0.01) | 5 (2.8; 0.10) | 6 (3.4; 0.08) | 3 (2.9; 0.59) | 2 (3.4; 0.90) |
| Haiku 4.5 | 7 | 3 (1.2; 0.10) | 4 (2.0; 0.10) | 3 (2.4; 0.44) | 2 (2.0; 0.65) | 3 (2.4; 0.44) |
| Panel, near | 119 | 51 (20.3; 0.00) | 97 (32.8; 0.00) | 100 (39.8; 0.00) | 51 (34.2; 0.0005) | 31 (39.9; 0.97) |
| Panel, exact | 119 | 42 (7.7; 0.00) | 93 (13.3; 0.00) | 93 (16.8; 0.00) | 38 (11.9; 0.00) | 29 (14.0; 0.00) |

"0.00" means no random draw did as well in 10,000.

Read as "times chance" for exact hits, the panel is 7.0 times chance on style, 5.5 on subject, 5.5 on scribe, 3.2 on
gathering and 2.1 on gaps. The gap figure comes only from gaps that sit on other changes (see below).

### True boundaries that most models found

At least 5 of the 9 models put a break on, or within one page of, these:

| Kind | Found by 5 or more | Not found |
|---|---|---|
| Subject (11) | 7: after pages 79, 80, 82, 86, 104, 127, 153 | 120 (bathing to fold-out, 4 models), 129 (plants to recipes, 2), 135 (recipes to plants, 0), 149 (plants to recipes, 0) |
| Style (19) | 15: 40, 42, 50, 54, 60, 78, 79, 80, 82, 86, 104, 127, 141, 147, 153 | 68 (4 models), 74 (2), 76 (1), 84 (4) |
| Scribe (24) | 16 | mostly scribe changes where the style stays the same: 64, 66, 169, 170 (0 models each) |
| Gathering (17) | 6: 50, 78, 86, 104, 127, 153 | 11, all inside a run of one subject and one style |
| Gap (20) | 4: 50, 82, 104, 153 | 16, including every gap that has no other change with it |

The most-voted break positions were after page 40 (8 models, f25v to f26r), after page 79 (8, f57r to f57v), after
page 127 (7, the fold-out to the late plant pages), and after pages 50, 54, 104 and 147 (6 each).

### Which kind of boundary do the breaks follow?

Writing style, as far as this round can tell. The clearest tests are the places where the kinds come apart:

- Style changes inside the plant pages, with no subject change: after pages 40, 42, 50, 54, 60, 141 and 147. They got
  8, 5, 6, 6, 5, 5 and 6 votes. After page 40 is a style and scribe change with no subject, gathering or gap change,
  and it is joint top with 8 votes.
- Subject changes with no style change: after page 120 (bathing to fold-out, 2 exact votes), 129 (plants to recipes,
  0), 135 (recipes to plants, 0) and 149 (plants to recipes, 0). The models did not see the recipe pages begin or
  end.
- Gaps alone: none of the eight gaps that come with no other change got more than one vote. The longest held-back
  run (eight leaves, f44 to f51, after page 68) got 4 votes, and it also has a style, scribe and gathering change.
- Scribe against style: they coincide in 18 places, so they cannot be told apart. The six scribe changes with no
  style change got almost no exact votes (only the two around the fold-out rosette page got 2 each). The one style
  change with no scribe change (after page 82) got 4. This hints at style over scribe, but the numbers are tiny.
- Gathering: the panel beats chance, but only because 7 of the 17 gathering changes sit on style changes. The 11
  that do not were found by nobody.

Layout plays a part too. At the panel's breaks, the average number of words per line jumps by 3.4 between the two
pages, against 2.0 across all positions (no random draw was as high). Some breaks are pure layout: after pages 121,
123, 124 and 152, where line length changes sharply and nothing else does. But the strongest style breaks have almost
no layout jump: 0.4 after page 40, 0.1 after page 141, 0.0 after page 86. Those breaks come from the mix of words.

### What the models called each stretch

Most models gave a similar map of kinds of text. This is the common picture, with the true subject beside it:

| Pages | What most models said | True subject |
|---|---|---|
| 1 to 79 | one entry per page, like a description under a heading (5 models); running prose (4); in two alternating "dialects" (6) | plants, styles A and B taking turns |
| 80 to 86 | a mixed bag: a key or alphabet row (80), dense "al" and "ar" prose (81 to 82), a column of single signs (85) | one wheel page, leaf 58 (starred paragraphs), two plant pages, a page with no picture, one plant page |
| 87 to 104 | labels around diagrams, text in rings (6 models; three said memory may have leaked here) | sky and wheels |
| 105 to 120 | a chant, litany or set formula, with words repeated side by side (7) | bathing |
| 121 to 127 | labels and long lines, then prose | the fold-out |
| 128 to 153 | entries with lists of names on top, in the older style, with a short stretch of the newer style (142 to 147) | plants, recipes, plants, recipes |
| 154 to 171 | a long list of short items, such as recipes, remedies or rules (6) | starred text |

The last row is worth a warning. "Recipes" is the usual name in writing about this book for the starred section, so
that answer may come from memory, not from the text.

## Pages that do not fit

| Page number | Page name | Named by | What it is |
|---|---|---|---|
| 80 | f57v | 9 of 9 | A wheel page among the plant pages, with rings of single signs repeated four times. Sheet partner of f66r |
| 85 | f66r | 9 of 9 | A page with no picture: a column of single words, then a column of single signs. The story round could not fit it either |
| 83 | f65r | 8 | A plant page with one line of text ("otaim dam alam") |
| 123 | fRos | 8 | The big fold-out rosette page: many labels, long ring lines, rare signs |
| 97 | f70r1 | 5 | A wheel page that opens with a long run of one sign |
| 41 | f26r | 5 | The first style B plant page, after 40 pages of style A |
| 153 | f101v | 5 | The last recipe page, with many unreadable marks, just before the starred text |
| 107 | f76r | 3 | A page with no picture in the bathing section, with single signs at the line starts |
| 44 | f27v | 3 | A plant page with odd sign clusters |
| 88 | f67r2 | 3 | A wheel page made almost entirely of labels |
| 42 | f26v | 3 | The second style B plant page |

Thirty more pages were named by one or two models each (listed in `tally.json`).

Compared with the earlier rounds:

- f66r (page 85), a story-round misfit, was named by all nine.
- f25v (page 40), another story-round misfit, was named by none as a misfit. But the break just after it was the
  panel's joint strongest (8 votes). So the models felt a change there too, though they put it on the next page,
  where the style switches.
- The story round's part of the fold-out, f86v (pages 124 to 127), was not named. Its neighbour, the rosette page
  fRos (page 123), was named by eight.
- Pages 80 and 85, the two pages all nine named, are the two halves of one folded sheet: the outer sheet of
  gathering 8 (f57 with f66). Round 15's lead 21 already noted that two rare signs occur only on these two pages.
  The inner sheet of the same gathering holds pages 81 to 84 (f58 with f65), so the models' "mixed bag" from 80 to
  85 is gathering 8's two outer sheets.
- Leaf 58 (pages 81 and 82): seven of nine models picked it out for words ending in "al" and "ar" and for very long
  lines (Fable 5.2, Fable 5, Opus 5.5, Opus 4.5, Opus 4.1, Sonnet 5.5, Sonnet 4.6). This agrees with the relay's lead
  22.

## The twenty commonest words

The models did not count anything. They picked these by eye, so the lists differ. Job codes in the table:

- J: a small joining or grammar word, like "and", "the" or "of".
- E: an ending, a split-off tail or a filler.
- C: a content word, like a noun or a verb.
- F: a formula word, part of a repeated set phrase.
- L: a label or naming word.
- P: a particle that stands before a noun, like "the".
- A dash means the word is not in that model's list. Two codes mean the model gave both, first one first.

| Word | Fable 5.2 | Fable 5 | Opus 5.5 | Opus 4.5 | Opus 4.1 | Sonnet 5.5 | Sonnet 4.6 | Haiku 5.5 | Haiku 4.5 | 6 or more agree? |
|---|---|---|---|---|---|---|---|---|---|---|
| daiin | J | J | J | J | J | J | J | J | J | yes, J (9) |
| ol | J | J | J | J | J | J | J | J | - | yes, J (8) |
| or | J | J | J | J | J | J | J | J | - | yes, J (8) |
| ar | J | J | J | J | J | J | - | - | J | yes, J (7) |
| aiin | E | E | E | E | E | E | J/E | E | E | yes, E (8) |
| chol | C | C | C | C | C | C | C | C | C | yes, C (9) |
| chedy | C | C | E/C | C | C | C | C | F | C | yes, C (7) |
| shedy | C | C | E/C | C | C | C | C | F | C | yes, C (7) |
| dar | J | J | L | J | J | J | J | J | C | yes but weak, J (7, sure 20 to 65) |
| al | J/E | - | J | - | J/E | - | J | - | J | no (5) |
| dy | E | E | E | - | E | E | - | - | - | no (5) |
| chor | C | C | C | - | C | - | - | - | - | no (4) |
| s | - | E | E | - | E | E | - | - | - | no (4) |
| chey | C/J | J | E | - | C | J | - | - | C | no, mixed |
| shey | C/J | J | J | C | C | J | J | - | C | no, mixed |
| okaiin | L | L | L | P | C | C | - | E | C | no, mixed |
| qok- family (qokeey, qokeedy, qokedy, qokain, qokaiin) | F | C | F | P/C | C | C | P/C | F | C | no: C 4, F 3, P 2 |

All nine treat the `qok-` words as forms of one stem, and five say the `qo-` front is an added piece rather than part
of the word. They do not agree on what the family does.

The "sure" figures were low for most models (20 to 60 out of 100). Opus 4.5, Sonnet 4.6 and Haiku 4.5 gave higher
ones (55 to 85).

On recognising the book: Fable 5.2, Fable 5, Opus 5.5, Opus 4.1, Sonnet 5.5 and Sonnet 4.6 said outright that this is
the Voynich manuscript in the usual typed alphabet. All six said they tried to go by the text alone and could not
promise to keep memory out.

- Fable 5.2 and Opus 5.5 each marked the stretch of wheel pages as a place where memory of the pictures may have
  leaked in. Opus 5.5 also said its word ranking may come from remembered counts.
- Opus 4.1 said remembered published counts may have shaped its word list and its use of "labels".
- Fable 5 kept section names out entirely.
- Sonnet 4.6 flagged one stretch, but elsewhere used words like "herbarium", "astrological" and "pharmaceutical-style",
  which echo the book's usual section names.
- Opus 4.5, Haiku 5.5 and Haiku 4.5 did not say whether they recognised it.

## The gut reads

| Model | What it thinks the book is | What it thinks the text is doing | Sure (out of 100) | The one thing that shaped its view |
|---|---|---|---|---|
| Fable 5.2 | a handbook in parts: entries, ringed diagrams, a chant-like part, a closing list of recipes or rules | made by a system that builds language-like words, perhaps with thin real meaning | 55 | words change shape with their place on the page, and runs like `qokedy qokedy qokedy qokedy` |
| Fable 5 | a real book plan with sections, labels and entries | made by a person following a procedure: a code that wrecks word shape, or a made-up-language routine; real hidden language second | 40 | runs of the same or nearly the same word |
| Opus 5.5 | a practical reference book: entries, labelled diagrams, instructions | slightly more likely a real message in padded disguise (a wordy code or shorthand) than words built by a rule | 35 | the `qokedy` runs and the sharp switch between the two styles |
| Opus 4.5 | a practical manual or encyclopedia | real language written plainly, in an unknown script | 60 | a few very common words that act like grammar words |
| Opus 4.1 | an illustrated reference book in sections | real language heavily disguised by a wordy code; made to look like language second | 35 | the same word three or four times in a row, and how regularly words are built |
| Sonnet 5.5 | an instruction or entry book | made by a procedure, or a heavily structured code-like text | 40 | near-repeated words side by side, and endings changing from stretch to stretch |
| Sonnet 4.6 | a book with ritual or recipe parts | real language written plainly (lost, minority or invented) | 55 | `qokal`, `qokar` and `qokain` seem to fill the same slot before nouns, like grammar cases |
| Haiku 5.5 | not said beyond formulas and lists | real language written plainly, or a writing system for syllables | 35 | the repeated run `qokeedy qokedy chedy shedy` |
| Haiku 4.5 | a novel, letter, diary or manual | real language in a simple letter-for-letter swap, likely English | 65 | how often `daiin` appears |

Vote count on what the text is doing:

| Answer | Votes | Models |
|---|---|---|
| Real language written plainly | 3 | Opus 4.5, Sonnet 4.6, Haiku 5.5 |
| Real language in disguise (a wordy code) | 2 | Opus 5.5, Opus 4.1 |
| A code (a simple letter swap) | 1 | Haiku 4.5 |
| Made by a procedure to look like language, little or no plain meaning | 3 | Fable 5.2, Fable 5 (split with "a code"), Sonnet 5.5 |
| Numbers | 0 | |

Newer against older: the five newest models (version 5 and up) split 3 for "made by a procedure", 1 disguised, 1
plain, with an average sureness of 41. The four older models (version 4) all chose a real language underneath (2
plain, 1 disguised, 1 letter swap), with an average sureness of 54. The three models that did not say they recognised
the book (Opus 4.5, Haiku 5.5, Haiku 4.5) all chose plain language or a letter swap. With one model family and nine
answers, this is a pattern to note, not a finding.

Some answers describe the text wrongly. Haiku 4.5 says the text shrinks to single letters per line after page 120
and that pages 131 to 171 are almost all single words. In fact most lines on page 171 have 9 to 13 words. It also says the
text is likely English in a letter swap, which the project's earlier tests do not support. Haiku 5.5 put no breaks
at all in pages 1 to 79, missing the style switches every larger model saw. Opus 4.5 says the signs "v" and "x" are
found nowhere but page 80; "x" also occurs on 12 other pages, most often page 123.

## Where to look next

| Suggestion (what to count) | Named by | Already tested here? |
|---|---|---|
| The share of words ending in "-edy" against "-ol" or "-or" on each page, and whether it flips at the breaks | 5: Fable 5, Opus 5.5, Opus 4.1, Sonnet 5.5, Haiku 4.5 | Yes. This is the style A and B split, which this round's own key confirms; see also PAGETAIL.md, SHEETS.md, HANDS2.md, CURRIER-A.md |
| How often a word is followed by the same word, or one sign different, by stretch, against a shuffle | 4: Fable 5, Opus 5.5, Opus 4.1, Sonnet 5.5 | Yes. NEIGHREP.md: style B repeats the word just before 1.45 times as often as a shuffle; style A does not; none of 64 kinds of text tried matches. Round 15 lead 49 is still open |
| Which words end lines (words ending in "m", or `daiin`), against chance | 4: Fable 5.2, Opus 5.5, Opus 4.5, Haiku 5.5 | Partly. Line ends have been tested many times (TRIED.csv). The "m at line end in style B" test is on the to-do list (BACKLOG.md, round 15 lead 39) |
| The first sign of a paragraph's first word (p, t, k, f) against other lines, and whether dropping it leaves a common word | 3: Fable 5.2, Opus 5.5, Sonnet 5.5 | Yes. OPENER.md (the tall first sign works like a decorated capital), SWAP.md (in style A the p mostly stands in for t or k), LINESTARTS.md |
| One-word label lines: how many start with o, ot, ok or y against paragraph text, and whether they appear in the same page's text | 3: Fable 5.2, Fable 5, Opus 4.1 | Partly. LABELREF.md and RECIPE-RESULT.md tested labels in their own page and passage. "Labels start with o" and "labels almost never start with q" are on the to-do list (BACKLOG.md, round 15 leads 6 and 34) |

Named by two models each, and not found in TRIED.csv, BACKLOG.md or ROUND15.md:

- The number of different words in a stretch of fixed length, for the formula-like pages against the early plant
  pages (Sonnet 4.6, Haiku 5.5).
- Which word roots take the `qo-` front and which take `o-` or nothing, and what share of all words start with `qo-`
  (Opus 4.5, Sonnet 4.6). The project's slot-grammar tests are close to this, but not the same.
- The rare signs on page 80 (f57v): are they on that page alone, and do they match the commonest signs? (Opus 4.5,
  Haiku 4.5). Round 15 lead 21 already found two rare signs only on f57v and f66r.

## Limits

- One model family. All nine are Claude models, trained on much of the same writing, including writing about this
  book. Their agreement is not independent evidence. It may be one shared memory read out nine times.
- Six models said they recognised the text. The others may have too. Memory of the book's sections, its two styles
  and its usual section names (such as "recipes" for the starred pages) could have guided where they looked. The
  breaks that match style changes are exactly what writing about the book describes.
- A guess about what a common word does is intuition only. No model counted anything, and no word has a known
  meaning.
- The breaks can follow things visible in the typed lines without any meaning: page length, line length, columns of
  single words, single-sign lines. Breaks do sit where line length jumps. The style breaks are an exception, but even
  they can be seen from spelling alone, which says nothing about content.
- The true boundaries overlap a lot. Subject, style, scribe, gathering and gaps often fall in the same place, so most
  hits cannot be credited to one kind. Only the few places where they come apart (listed above) can separate them,
  and there are not many.
- I read each model's breaks and word jobs by hand from its prose. Another reader could code a few of them
  differently, especially the word jobs.
- The chance baseline treats all 170 positions as equally likely. Real readers would favour places where the layout
  changes, so a fairer baseline would be stricter. The style result is large enough that this is unlikely to undo
  it, but I'm not sure by how much it would shrink.
- Nine answers is a small panel, and three models gave no answer.

## Files

- Script: `results/gut/blind/tally.py` (run with
  `python -I tally.py`; one run of about a minute)
- Counts: `results/gut/blind/tally.json`
- Answers and key: `results/gut/blind/`
- Structure: `C:\projects\voynich\data\structure\bifolios.tsv`, `C:\projects\voynich\results\sheet_structure.json`,
  and `C:\projects\voynich\src\loader.py` (open pages only)

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, Yale University Library, https://collections.library.yale.edu/catalog/2002046
- The answering models: Claude Fable 5.2, Fable 5, Opus 5.5, Opus 4.5, Opus 4.1, Sonnet 5.5, Sonnet 4.6, Haiku 5.5
  and Haiku 4.5.

AI wrote and ran this, and no person has checked it.
