# Round 16: the gut read, blind and then with pictures

**Complete.** Nothing here is a finding. It is a record of what eleven AI models felt the text was saying, checked
against the typed text where it could be, and a short list of leads. Each lead still needs a test planned in advance.

## What was asked, and why

A reader of the project asked a plain question: has anyone simply asked what they think the text says? Every earlier
round asked something narrow and countable. This one asked for intuition, clearly marked as intuition, and then
checked whatever could be checked.

It was done in two halves, so the gap between them would show how much of any "reading" comes from the pictures.

| Half | What the models got | What they were asked |
|---|---|---|
| Blind | The typed text of the 171 open pages, numbered 1 to 171, with no page names, section names or pictures | Where the text breaks, what each stretch feels like, which pages do not fit, the job of the twenty commonest words, a gut read, what to test next |
| Sighted | 27 contact sheets with all 161 photographs of the open pages, with page names, beside the full typed text with page names | What each part is saying, one page read closely from each part, the twenty commonest words, words that go with kinds of drawn thing, a gut read, what to test next |

The photographs on the sheets are small: layout and drawings can be seen, words cannot be read off them. No model was
given the project's results. Held-back leaves were left out of both halves.

## Who answered

All are Claude models.

| Model | Blind | Sighted |
|---|---|---|
| Fable 5.2 | yes | yes |
| Fable 5 | yes | yes |
| Opus 5.5 | yes | yes |
| Opus 4.8 | stopped by an automatic filter | yes |
| Opus 4.7 | stopped by an automatic filter | yes |
| Opus 4.5 | yes | yes |
| Opus 4.1 | yes | yes |
| Sonnet 5.5 | yes | yes |
| Sonnet 4.6 | yes | yes, but without the typed text (it says the text dropped out of its working memory) |
| Sonnet 4.5 | could not be reached | could not be reached |
| Haiku 5.5 | yes | yes |
| Haiku 4.5 | yes | yes, with page names often on the wrong things |

Nine answered blind and eleven with pictures. Six of the nine blind models said they recognised the book; eight of the
eleven sighted models named it from the library bookplate on the first sheet.

## The blind half

Full tally: [ROUND16-BLIND.md](ROUND16-BLIND.md).

The headline: the models' breaks follow the writing style much better than the picture subject. Of their 119 breaks, 93
fall exactly on a switch between the book's two writing styles (style A and style B, known as Currier A and B), where
random breaks would land on about 13. Every subject change they found is also a style change. Subject changes with no
style change got almost no votes.

| What was asked | What the panel said |
|---|---|
| Where the text breaks | On style changes, 7 times chance for exact hits; also beats chance on subject, scribe and gathering (a bundle of folded sheets), but only where those sit on style changes |
| Pages that do not fit | All nine named f57v (a wheel among plant pages) and f66r (no picture; columns of single words and signs), the two halves of one sheet |
| What the stretches feel like | entries under headings (plants), labels in rings (sky), a chant or litany (bathing), a long list of short items (starred text) |
| Common words | at least 6 of 9: `daiin`, `ol`, `or`, `ar` joining words; `aiin` an ending; `chol`, `chedy`, `shedy` content words |
| Gut read | 6 of 9 real language underneath (3 plain, 2 in a wordy code, 1 letter swap), 3 made by a procedure |
| Where to look next | five ideas named by 3 or more, all already tested here or queued |

## The sighted half

Full tally: [ROUND16-SIGHTED.md](ROUND16-SIGHTED.md).

The headline: with pictures, the models agree closely on what each part of the book is doing, and almost all of that
agreement could come from the pictures and from memory of how this book is usually described. When they said something
exact about a page, they were right more often than wrong, mostly on what can be read off the typed text. No word
turned out to go with a kind of drawn thing, beyond what the writing style and being a label already explain.

### What each part is doing (7 or more of 11 agree)

| Part | Agreed view | Models agreeing |
|---|---|---|
| Plants | describes the plant, most say starting with its name | 11 |
| Sky wheels | each short word names one star, figure or division of time | 10 |
| Bathing | instructions or the steps of a process | 10 |
| Fold-out | labels and captions on a map or diagram | 9 |
| Jars and plant parts | labels name ingredients; paragraphs say how to prepare them | 11 |
| Starred text | separate short entries, such as recipes, remedies or rules | 10 |

They split on the odd pages (f57v, f58r, f58v, f66r): five call the f57v ring a key or alphabet, five call f66r an
index or word list. Sureness was low except for the jar pages and the sky labels.

### Pages read closely, checked

Most chosen: f88r and f103r (9 models each), f2r (7), f75r (5), f78r (4). On f2r, f88r and f103r the models agree on
what every piece is for (name, description, use; labels then instructions; one entry per star). That plan is the plan of
a European herbal and recipe book, which every model knows.

| Model | Right | Partly | Wrong |
|---|---|---|---|
| Fable 5.2 | 21 | 2 | 6 |
| Fable 5 | 12 | 3 | 4 |
| Opus 5.5 | 16 | 5 | 3 |
| Opus 4.8 | 3 | 2 | 1 |
| Opus 4.7 | 3 | 2 | 8 |
| Opus 4.5 | 2 | 3 | 4 |
| Opus 4.1 | 18 | 4 | 0 |
| Sonnet 5.5 | 9 | 3 | 2 |
| Sonnet 4.6 (pictures only) | 2 | 2 | 8 |
| Haiku 5.5 | 5 | 1 | 1 |
| Haiku 4.5 | 0 | 0 | 2 |
| All | 91 | 27 | 39 |

Right, in the main: line, paragraph and label counts, which word opens a paragraph, labels matching figures on the
wheels. Wrong, in the main: "every paragraph opens with p" or "entries end in -am" (none of the 18 entries on f103r
ends in "-m"); words that are not on the page; where labels sit in the picture; miscounts. No model noticed that the
typed text marks the first word of each jar-page label group as the jar's word.

### Words that go with pictures

53 claims: 35 hold as a plain count, 9 do not, 9 are too vague or too small. 31 of the 35 restate known things (labels
start with "o"; style A and B words by section; "eo" on the jar pages; "al" and "ar" on leaf 58 and the sky pages;
words ending in "m" end lines). Claims that failed include `okal okar otar` in the zodiac rings (same rate as
elsewhere), `daiin` and `okaiin` on the bathing pages (lower, not higher) and `shedy` as a bathing paragraph opener (0
of 12).

### The twenty commonest words

At least 7 of 11 agree: `ol`, `or`, `ar` are joining words; `aiin` and `dy` are endings; `daiin` a joining word
(weakly); `chol` a content word (barely). Against the blind half, by the same model: about one job in four changed.
The grammar words stayed put. The `qok-` family, `dar`, `shey` and `chol` moved toward "instruction word", "number or
measure" and "label", the jobs a recipe book has room for.

### Gut reads

| Answer | Blind (9) | Sighted (11) |
|---|---|---|
| Real language written plainly | 3 | 2 |
| Real language in disguise | 2 | 5 |
| A simple letter swap | 1 | 1 |
| Made by a procedure | 3 | 3 |

Pictures moved one model toward real language (Sonnet 5.5, from "made by a procedure" to "a system carrying real
content") and none away. Sureness stayed about the same (average 47 blind, 46 sighted). Three models named the labels
beside drawings as a reason to think there is meaning.

## What the gap shows

The text was the same in both halves. What changed was the pictures and the page names, and these are the things that
moved.

- The bathing pages went from "a chant or litany" (7 of 9 blind) to "instructions" (10 of 11 sighted). Nothing in the
  text supports one over the other; the pictures of women in pools and pipes did.
- The starred pages were already "recipes or rules" blind, but writing about this book calls them that, so memory may
  have done the work in both halves.
- Word jobs changed only where a recipe picture offers a job: "take", amounts, units, ingredient names.
- Where a model said something exact and checkable, the typed text was what made it right. The picture-tied claims (what
  sits next to what) went wrong more often, partly because the pictures were small.
- The word-to-picture claims that held all follow the writing style, the section, or being a label. None follows a
  drawn thing as such. This matches round 15's thread: a page's words go with where and when it was made.

So most of any "reading" here comes from the pictures and from memory of the book, not from the text. The text's own
contribution is its layout and its two writing styles, both already known.

## Leads worth a planned test

Each would need a plan and a pass mark published before any run.

1. Labels on the nine-circle fold-out page (fRos) start with `op` or `of` far more often than other labels: 33 of
   157 (21 in 100), against 28 of 645 labels elsewhere (4 in 100). New. A fair test: compare fRos labels with labels
   on the other wheel pages in the same hand, and with made-up labels drawn from fRos's own ring text, matched for
   length; check first that rare signs do not explain it.
2. `ytaiin` is concentrated on the fold-out's three text panels (15 of the 30 copies in the open book). New as a word;
   it fits round 15's lead 38 (those panels go together). A fair test belongs inside lead 38's planned test, not on its
   own.
3. The within-wheel repeat count (few labels repeat on one wheel) could join the queued "labels are rare words" test
   (lead 9) as one extra measure, with a made-up-label control.

Everything else the models suggested is already tested or already queued (see the sighted tally).

## Limits

- One model family. All eleven are Claude models trained on much the same writing, including writing about this book.
  Their agreement is not independent evidence: it may be one shared memory read out many times.
- Every model has read about this book, and most said they recognised it. The usual section names and the usual story
  of the book (herbal, stars, baths, pharmacy, recipes) could have shaped every answer.
- Agreement between models is not evidence that a reading is right.
- No guess about what a word, a label or a paragraph means is evidence of anything. Nothing here gives any word a
  meaning.
- The contact-sheet pictures were small. Words could not be read off them, so no model could see which word sits beside
  which drawing except through the typed text.
- The counts in both halves were chosen after reading the claims. They are plain counts with no shuffle and no pass mark
  set in advance. They are leads only.
- Checking claims, and coding the models' prose into jobs and votes, was done by hand by one AI reader. Another reader
  would code some differently.
- Two sighted answers are weak: Sonnet 4.6 had no typed text, and Haiku 4.5 put page names on the wrong things. Two
  models answered only the sighted half.

## Files

- Blind half: [ROUND16-BLIND.md](ROUND16-BLIND.md); its script and counts in
  `results/gut/blind/`
- Sighted half: [ROUND16-SIGHTED.md](ROUND16-SIGHTED.md); its scripts and counts in
  `results/gut/sighted/`
- Briefs and answers: `results/gut/blind/` and
  `results/gut/sighted/`

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript and photographs: Beinecke MS 408, Yale University Library, https://collections.library.yale.edu/catalog/2002046
- The answering models: Claude Fable 5.2, Fable 5, Opus 5.5, Opus 4.8, Opus 4.7, Opus 4.5, Opus 4.1, Sonnet 5.5,
  Sonnet 4.6, Haiku 5.5 and Haiku 4.5.

AI wrote and ran this, and no person has checked it.
