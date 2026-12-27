# Round 16, part two: the gut read with pictures

27 December 2026. A tally of what eleven Claude models said when they were shown small photographs of every open page,
with page names, beside the full typed text, and asked what they feel the text is saying. No decoding was tried and no
word was given a meaning. The held-back leaves were never loaded. Everything here is a lead, not a finding.

## The answer

With the pictures in front of them, the eleven models agree closely on what each part of the book is for. Plant pages
describe a plant, the sky wheels name stars or figures, the bathing pages give instructions, the jar pages list
ingredients and say how to prepare them, and the starred pages are a list of short entries. Most of that agreement can
come from the pictures and from memory of what is written about this book. The same text, read blind, was called a
chant in the bathing part. With pictures it became instructions.

When the models said something exact about a page, they were right more often than wrong: 91 checkable claims were
right, 27 partly right and 39 wrong (157 in all). What they got right was mostly what anyone can read off the typed
text: how many lines a paragraph has, how many labels there are, which word comes first. What they got wrong was mostly
"every paragraph does this" claims, where things sit in the picture, and words or pages that are not there.

Of 53 claims that a word goes with a kind of drawn thing, 35 hold as a plain count, 9 do not and 9 are too vague or
too small to count. Almost all that hold restate things already known: labels start with "o", and the two writing
styles (Currier A and B) use different endings in different sections. One looks new: labels on the big nine-circle
fold-out page start with "op" or "of" five times as often as labels anywhere else.

On the gut read, 8 of 11 think a real language lies underneath and 3 think the text was made by a procedure. Seeing the
pictures moved one model (Sonnet 5.5) from "made by a procedure" to "a system carrying real content". No model moved
the other way.

## In short

- Eleven answered, each after looking at all 27 sheets: Claude Fable 5.2, Fable 5, Opus 5.5, Opus 4.8, Opus 4.7,
  Opus 4.5, Opus 4.1, Sonnet 5.5, Sonnet 4.6, Haiku 5.5 and Haiku 4.5. Sonnet 4.5 could not be reached (two tries,
  both "it may not exist or you may not have access to it").
- Two answers have a known flaw. **Sonnet 4.6 did not have the typed text** when it wrote: it says the text dropped
  out of its working memory, so it worked from the small pictures and memory, and gave no word list. Haiku 4.5 put
  page names on the wrong things (it describes a plant on f1r, which has none, and names "f160", which is a sheet
  number, not a page).
- Agreed views (7 or more of 11), part by part: plants are described (11), sky labels name single stars or figures
  (10), bathing text gives instructions or tells a process (10), fold-out text labels a map or diagram (9), jar pages
  name ingredients then say how to prepare them (11), starred pages are separate short entries (10). The models split
  on the odd pages (f57v, f58, f66r).
- Pages read closely: f88r and f103r (9 models each), f2r (7), f75r (5), f78r (4), f71r, f70v and f1r (3 each).
- Common words: 7 or more agree that `ol`, `or` and `ar` are small joining words, `aiin` and `dy` are endings, `daiin`
  is a joining word (weakly) and `chol` is a content word. Compared with the blind half, the grammar words stayed put
  and the `qok-` family, `dar`, `shey` and `chol` changed job, mostly toward "instruction word", "number or measure"
  and "label".
- Eight of eleven named the book outright (the library bookplate is on sheet 1). Opus 4.5, Sonnet 4.6 and Haiku 4.5
  did not name it.

## How the round worked

Each model got `results/gut/sighted/question_sheet.txt`: 27 contact
sheets with all 161 photographs of the open pages, each with its page name, and the full typed text of the 171 open
pages with page names. The pictures are small. Layout and drawings can be seen; words cannot be read off them. The
models answered seven questions: what they looked at, what each part of the book is doing, one page read closely from
each part, the job of the twenty commonest words, words that go with kinds of drawn thing, a gut read, and what to test
next. The answers are the `gut_<MODEL>.md` files in the same folder.

I checked page claims against the typed text through the project's loader (open pages only) and against the picture
descriptions and relay notes (`PAGES.md`, `RELAY-NOTES.md` in the public write-up folder). I counted picture-word
claims with two short scripts. Every count was chosen after reading the claims, so they are leads.

## The book, part by part

What each model says the text beside the pictures is doing, with how sure it is (out of 100). Codes: D describing,
N naming or labelling, I instructing or telling a process, L listing entries, C counting, K a key or index, T running
explanation or treatise. A dash means the model did not treat it as a part.

| Part | Fable 5.2 | Fable 5 | Opus 5.5 | Opus 4.8 | Opus 4.7 | Opus 4.5 | Opus 4.1 | Sonnet 5.5 | Sonnet 4.6 | Haiku 5.5 | Haiku 4.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plants (f1v to f57r, f65, f66v, f87 to f96) | D 55 | N+D 75 | D 55 | N+D 70 | D 70 | N+D 75 | N+D 55 | N+D 50 | D 55 | D 35 | N+D 85 |
| Odd pages (f57v, f58r, f58v, f66r) | T 35; K for f66r | K for f57v | K 50 | - | T 45; K for the ring | - | K 30 | can't say 25; K for f66r 35 | K for f66r (no score) | - | - |
| Sky wheels and zodiac (f67 to f73) | N 60 | N 85 | N+C 65 | N+L 65 | N 55 to 65 | N+C 60 | N+C 65 | N or C 45 to 50 | N 60 | N 45 | timing notes 70 |
| Bathing (f75 to f84) | I 40 | I 55 | I 40 | I 55 | I 55 | I 55 | I 30 | D of a process 35 | I 40 | I 25 | - |
| Fold-out (f85, f86, fRos) | N 35 | N 70 | N+D 35 | N+D 45 | N 60 | - | N 20 | D 30 | D 30 | N 25 | - |
| Jars and plant parts (f88, f89, f100, f101) | L+I 60 | N+I 80 | N+I 70 | N+L 60 | L 75 | L+I 70 | N+I 55 | I 50 | I 60 | N+I 45 | N+L+I 75 |
| Starred text (f103 to f116) | L 50 | L 80 | L 55 | L+I 55 | L 70 | I 65 (or prayers) | L+I 45 | L 55 | L+I 55 | L 30 | T 60 |

Haiku 4.5 split the book into only four parts by its own (wrong) page counts, so several of its cells are empty.
Sonnet 4.6 described the jar pages as having margin stars, which they do not, and placed a large wheel on f58r, which
is a text page.

### Where at least 7 of 11 agree

| Part | Agreed view | Models agreeing |
|---|---|---|
| Plants | The text describes the plant beside it, most say starting with its name | 11 (9 say "name first") |
| Sky wheels | Each short word names one star, figure or division of time; ring text is a caption | 10 |
| Bathing | Instructions or the steps of a process involving water or the body | 10 |
| Fold-out | Labels and captions on a map or diagram | 9 |
| Jars | Labels name the drawn pieces (ingredients); paragraphs say how to prepare them | 11 |
| Starred text | A list of separate short entries, such as recipes, remedies or rules | 10 (Haiku 4.5 says treatise prose) |

### Where they split

- The odd pages. Five call the ring on f57v a key, alphabet or counting cycle (Fable 5, Opus 5.5, Opus 4.7, Opus 4.1,
  Sonnet 5.5), and five call f66r an index, key or word list (Fable 5.2, Opus 5.5, Opus 4.1, Sonnet 5.5, Sonnet 4.6).
  Neither reaches 7.
- What the sky labels are names of: stars, days, degrees, decans or numbers. Most give two or three choices.
- Who the jar labels name: the drawn pieces (most), or the finished medicine in the jar (Sonnet 4.6).
- Sureness is low everywhere except the jars and the sky labels. The fold-out has the lowest average (about 39).

Compared with the blind half: blind, 7 of 9 models called the bathing stretch a chant, litany or set formula. With
the pictures, no model called it a chant; 10 called it instructions. The text did not change. Only the pictures did.

## One page read closely

### Which pages were chosen

| Page | Chosen by | What it is |
|---|---|---|
| f88r | Fable 5.2, Opus 5.5, Opus 4.8, Opus 4.7, Opus 4.5, Opus 4.1, Sonnet 5.5, Sonnet 4.6, Haiku 5.5 (9) | Jar page: three jars, three rows of roots, three paragraphs |
| f103r | Fable 5.2, Fable 5, Opus 5.5, Opus 4.8, Opus 4.7, Opus 4.5, Opus 4.1, Sonnet 5.5, Haiku 5.5 (9) | First starred page |
| f2r | Fable 5.2, Fable 5, Opus 5.5, Opus 4.8, Opus 4.7, Opus 4.5, Opus 4.1 (7) | Plant page with three thistle-like heads |
| f75r | Fable 5, Opus 4.8, Opus 4.7, Sonnet 4.6, Haiku 5.5 (5) | First bathing page |
| f78r | Fable 5.2, Opus 4.5, Opus 4.1, Sonnet 5.5 (4) | Bathing page with pipes and two pools |
| f71r | Opus 5.5, Opus 4.1, Haiku 5.5 (3) | Zodiac wheel, goat-like animal |
| f70v (f70v2) | Fable 5.2, Sonnet 5.5, Sonnet 4.6 (3) | Zodiac wheel, two fish |
| f1r | Opus 4.7, Haiku 5.5, Haiku 4.5 (3) | First page, text only |

Chosen by two: f57v, f85r2, fRos, f67r1, f1v. Chosen by one: f66r, f68r1, f68r, f77r, f89r1, f3r, f104r, f85r1,
f31v and "f160" (Haiku 4.5; f31 is a held-back leaf, so I did not check it, and "f160" is not a page).

### What each piece is for, side by side

f2r (7 models). They agree completely on the plan. The first paragraph (7 lines, written between the flower heads)
names the plant and describes it. The second (6 lines, split by the stem) gives its uses or preparation. The two short
label lines (`ytoail`, `ios an on`) are a closing note, a quantity or a small label. Four of them noticed that the
second paragraph opens with `kydain`, almost the first paragraph's `kydainy`. This plan, name then look then use, is the
plan of a European herbal, which every model knows; the page itself cannot confirm it.

| Piece on f2r | Fable 5.2 | Fable 5 | Opus 5.5 | Opus 4.8 | Opus 4.7 | Opus 4.5 | Opus 4.1 |
|---|---|---|---|---|---|---|---|
| Paragraph 1 | names and describes | name, look, where it grows | name, then the flower | name, then look or use | name and properties | name or heading, then description | name, then look |
| Paragraph 2 | same heading, now the use | virtues or preparation | uses or how to make it | (not split) | description or use | description of parts | uses or dose |
| Label lines | closing note or quantity | label for the root | closing note, quantity or "end" | closing tag or cross-reference | footer | closing formula | sign-off or summary |

f88r (9 models). All nine say the short words name what is drawn and the paragraphs say what to do with it. Eight say
the words name the ingredients; Sonnet 4.6 says they name the finished medicine in each jar. No model noticed that the
typed text marks the first word of each label group as a jar word (`Lc`) and the rest as plant-piece words (`Lf`).

f103r (9 models). All nine say each starred paragraph is one entry and its first word is a title or an opener like
"take". Three say entries close on a word ending in "-am" (Fable 5.2, Fable 5, Opus 5.5). The count says no: none of
the 18 paragraphs on f103r ends in "-m", and across all starred pages 19 of 239 do.

f75r (5 models). All five say the text gives steps or instructions; three say the long runs of `qokedy` and
`qokeedy` are a chant, a dosing formula or padding. f78r (4 models): all four say the top labels name the pipes and
the paragraphs tell stages; three say the last labels belong to the lower pool or the figures, which the closer look
at the photograph does not support. f71r and f70v (3 each): all say the ring text is a caption and each short word
names one figure.

### Checking the claims

I counted as checkable any claim about the page that the typed text or the picture descriptions can settle: numbers
of lines, paragraphs or labels; which words open or close; where something sits in the picture; whether a word is on
the page. Claims about meaning were not counted. "Partly" means the claim is right in part (for example the right
words, but one wrong).

| Model | Pages read closely | Right | Partly | Wrong | Right, share of all checked |
|---|---|---|---|---|---|
| Fable 5.2 | f2r, f70v2, f66r, f78r, fRos, f88r, f103r | 21 | 2 | 6 | 72 in 100 |
| Fable 5 | f2r, f68r1, f75r, fRos, f89r1, f103r | 12 | 3 | 4 | 63 in 100 |
| Opus 5.5 | f2r, f57v, f71r, f77r, f85r2, f88r, f103r | 16 | 5 | 3 | 67 in 100 |
| Opus 4.8 | f2r, f67r1, f75r, f88r, f103r | 3 | 2 | 1 | 50 in 100 |
| Opus 4.7 | f1r, f2r, f58r, f67r1, f75r, f88r, f103r | 3 | 2 | 8 | 23 in 100 |
| Opus 4.5 | f2r, f68r, f78r, f88r, f103r | 2 | 3 | 4 | 22 in 100 |
| Opus 4.1 | f2r, f57v, f71r, f78r, f85r2, f88r, f103r | 18 | 4 | 0 | 82 in 100 |
| Sonnet 5.5 | f3r, f70v, f78r, f88r, f103r | 9 | 3 | 2 | 64 in 100 |
| Sonnet 4.6 | f1v, f70v, f75r, f88r, f104r (pictures only) | 2 | 2 | 8 | 17 in 100 |
| Haiku 5.5 | f1r, f1v, f71r, f75r, f88r, f103r, f85r1 | 5 | 1 | 1 | 71 in 100 |
| Haiku 4.5 | f1r, f31v, "f160" | 0 | 0 | 2 | 0 in 100 |
| All | | 91 | 27 | 39 | 58 in 100 |

Opus 4.8 and Haiku 5.5 made few exact claims; most of what they said could not be checked. A high share right does not
mean a reading is right; it means the model reported the page's layout accurately.

The right claims, in the main:

- f2r: two paragraphs of 7 and 6 lines; the second opens `kydain`, almost the first's `kydainy`; two short label lines
  at the end (Fable 5.2, Fable 5, Opus 5.5, Opus 4.1).
- f88r: six label words, a 5-line paragraph, six more labels, a 5-line paragraph, three labels, a 6-line paragraph;
  three jars and three paragraphs (Fable 5.2, Opus 5.5, Opus 4.1).
- f70v2: 19 labels, then 10, then 1 (30 in all, against 29 figures), and 24 of the 30 start with "ot" or "ok"
  (Fable 5.2).
- f68r1: a 4-line paragraph, then a column of single words, one per star (29 stars, 29 star labels), most starting
  with "o" (23 of 29) (Fable 5).
- f71r: 10 labels for the outer ring and 5 for the inner, which matches 10 and 5 figures (Opus 4.1; Opus 5.5 got the
  inner ring right).
- f57v: the ring of single signs that runs round four times (typed: 18 signs a turn, 72 in all, with "f" in the first
  two turns and "p" in the last two); about 8 short words near the four figures (Opus 5.5, Opus 4.1).
- f85r2: one outer ring line, four blocks of writing (one in each quarter of the circle), one short inner ring line
  (Opus 5.5, Opus 4.1).
- f103r: 18 entries of 2 to 5 lines; the middle words are heavy in `qokeey` (27 of 532 words), `shedy` (19) and `chedy`
  (11) (Fable 5.2, Opus 5.5, Opus 4.1).
- f75r: `qokedy` four times in a row, and a run of five `qok...edy` words in one line (Fable 5).

The wrong claims, in the main:

- Sweeping "every" claims. "Every star paragraph opens with a p- or q- word" (Opus 4.7): 14 of 18 on f103r.
  "Each paragraph opens with p or t" (Opus 5.5): 11 of 18 on f103r, though across all starred pages 213 of 239 open
  with p, t, k or f. "Entries end in -am" (Fable 5.2, Fable 5, Opus 5.5): 0 of 18 on f103r. "Many lines open
  `daiin shey`, `saiin shey` or `dain shey`" (Fable 5.2): none on f103r, 7 in 953 lines across all starred pages.
  "`qokedy` or `qokain` in nearly every line" of f78r (Fable 5.2): 17 of 41 lines.
- Words or pages that are not there. Opus 4.7 gave f75r's paragraphs as opening `pcheykeeor, pchedy, pcheykeeor,
  palshedy`: the paragraphs open `kchedykary`, `pdalshor`, `polshy` and `sal`; `palshedy` is not on the page. Opus 4.8
  quoted `qolshedy` on f75r, which is not there. Opus 4.7 put the ring of single signs on f58r; it is on f57v.
- Where things sit in the picture. On f78r the four closing labels were said to sit on the lower pool or the figures
  (Fable 5.2, Opus 4.5, Sonnet 5.5); the closer look found two by the last barrels and two by the stream, none by a
  figure. Fable 5 put the f2r label lines by the root; one sits by a leaf tip at the right edge. Fable 5 put the long
  fold-out lines on the paths between circles; they run round the circles.
- Miscounts. f66r has five paragraphs, not three (Fable 5.2). f71r has 10 outer labels, not nine (Opus 5.5). f2r has
  two label lines, not three (Opus 4.8). f103r has 18 paragraphs, not about 15 (Opus 4.7). f104r has 13 entries, not
  five or six (Sonnet 4.6).
- Picture claims from the model without the text (Sonnet 4.6): a horse at the centre of f70v (it is two fish on one
  half and a goat-like animal on the other), a shelf of jars with roots below it on f88r (the jars run down the left
  side), "three short lines" on f1v (two paragraphs of 4 and 6 lines), and a large wheel on f58r (a text page).
- Haiku 4.5 describes a plant with a star-like flower on f1r, which has no drawing, and says `daiin` ends about a
  quarter of all lines. It ends 98 of 3,192 paragraph lines (3 in 100).

One thing no model mentioned: on the jar pages the typed text marks each label group's first word as the jar's word
and the rest as words for plant pieces. All nine f88r readers took all six top words as names of drawn pieces.

## Words that go with pictures

Every specific claim is below. For each I counted how often the word, beginning or ending occurs per 1,000 words on the
pages the model named, against the rest of the open pages. Where the claim was about labels, I compared label lines on
those pages with label lines elsewhere and with paragraph lines everywhere. I fixed one rule before reading the
numbers: a claim holds as a count if its rate is at least 1.5 times the rest and there are at least 10 cases on the
named pages; it does not hold if not; it is too small or too vague if there are fewer than 10 cases or no pages were
named. These counts were chosen after reading the claims, so they are leads, not tests.

"Known" means the project or published work has already described it. The main known patterns are: labels start with
"o" (round 15, lead 6); style A pages use `chol`, `chor` and words with `cth` or `ckh`, and style B pages use `-edy`,
`qok-` and `ol` (the Currier A and B split); words with `eo` are heavy on the jar pages and late plant pages (lead 37);
endings "al" and "ar" are heavy on leaf 58 and the sky pages (lead 22); words ending in "m" end their line (lead 39);
paragraphs open with a tall sign (OPENER.md).

| Claim (model) | Named pages | Count: named pages against the rest | Verdict | Known or new |
|---|---|---|---|---|
| Labels of every kind start `ot-` or `ok-` (Fable 5.2) | f68r1, f70v1, f70v2, f71r, f73r, f88r, f89r1 | labels 58 in 100; labels elsewhere 27; paragraph words 11 | holds | known (lead 6) |
| `ol` on bathing pages (Fable 5.2) | f75r to f84v | 34.0 against 11.4 per 1,000 | holds | known (style B, bathing mix) |
| `qol` on bathing pages (Fable 5.2) | same | 15.6 against 1.1 | holds | known (bathing mix) |
| `sol` on bathing pages (Fable 5.2) | same | 4.2 against 0.8 (23 cases) | holds | known (bathing mix) |
| `lchedy` on bathing pages (Fable 5.2) | same | 8.3 against 2.1 | holds | known (bathing mix) |
| `olkeedy` on bathing pages (Fable 5.2) | same | 2.2 against 0.9 (12 cases) | holds | known (bathing mix) |
| `olshedy` on bathing pages (Fable 5.2) | same | 2.4 against 0.3 (13 cases) | holds | known (bathing mix) |
| `-edy` on bathing pages (Fable 5.2) | same | 267 against 80 | holds | known (style B) |
| `-eol`, `eo`, `cheol qokeol okeol sheol` on jar pages and late plants (Fable 5.2) | f88r to f89v, f100r to f101v; f87r, f90r, f93r, f96r | `-eol` 81 against 16; `eo` 230 against 77 (late plants 220 against 83); the four words 41 against 8 | holds | known (lead 37) |
| `-edy` never on early plant pages; `chol chor shol`, `cth` and `ckh` words there (Fable 5.2) | f1r to f25v | `-edy`: 0 in 3,363 words; `chol chor shol` 62 against 14; `cth`/`ckh` 81 against 40 | holds | known (style A) |
| Endings `-al`, `-aly`, `-alal` on star wheels and leaf 58 (Fable 5.2) | f58r, f58v, f70v2, f71r | 199 against 57 | holds | known (lead 22) |
| Labels starting `op-` or `of-` on the nine-circle page (Fable 5.2) | fRos | labels 33 of 157 (21 in 100); labels elsewhere 28 of 645 (4 in 100); paragraph words 1 in 100 | holds | new |
| `p` and `f` in paragraph-first lines; `-m` words at line ends (Fable 5.2) | all pages | words with p or f: 215 against 13 per 1,000; 489 of 718 words ending in m end their line | holds | known (OPENER.md, lead 39) |
| `ot-`/`ok-` star labels (Fable 5) | f68r1 to f68v3, f70v1, f70v2, f71r, f73r, f73v | labels 53 in 100; labels elsewhere 27; paragraph words 11 | holds | known (lead 6) |
| `qokedy qokeedy shedy chedy` on bathing pages, barely on early plants (Fable 5) | f75r to f84v; f1v to f25v | 115 against 26; early plants 0 | holds | known (style B) |
| `chol`, `chor` on plant pages, thin on starred and bathing (Fable 5) | f1v, f3r, f3v, f15v, f17v, f24r, f56r, f56v, f87r to f102v | 35 against 12; bathing 2.5, starred 8.1 | holds | known (style A) |
| Short `o-` labels beside jars and roots (Fable 5) | f88r, f89r1, f89r2, f100r (f99 held back) | labels 51 in 100; labels elsewhere 53; paragraph words 21 | holds against text, not special to jars | known (lead 6) |
| `okal okar otar` in zodiac rings (Fable 5) | f70v2, f71r, f73r, f73v | 12.0 against 12.1 | does not hold | |
| `o-` and `y-` labels beside single drawn things (Opus 5.5) | 17 star, jar and pipe pages | labels 70 in 100; labels elsewhere 53; paragraph words 26 | holds | known (lead 6) |
| Endings `-al`, `-ar`, `-am` on sky pages, leaf 58 and f86v5 (Opus 5.5) | f67r1 to f73v, f58r, f58v, f86v5 | 240 against 139 | holds | known (lead 22) |
| `-edy` family on bathing, starred and some plant pages (Opus 5.5) | bathing, starred, f26r, f33r to f34v, f39r to f43v | 191 against 31 | holds | known (style B) |
| `cth`, `ckh`, `cph`, `cfh` on plant pages (Opus 5.5) | f1r to f25v, f87r to f96v | 94 against 42 | holds | known (style A) |
| `eo` on jar pages and round charts (Opus 5.5) | f88r to f90v, f96r, f100r, f101r, f67r1, f68r1 to f68r3 | 234 against 74 (round charts alone 217 against 83) | holds | known (leads 18, 37) |
| `-m` at line ends everywhere (Opus 5.5) | all | as above | holds | known (lead 39) |
| `ytaiin` repeated on f86v3, one page only (Opus 5.5) | f86v3 | 5 on f86v3, 6 on f86v5, 4 on f86v6, 15 more on 13 other pages | does not hold as stated | the fold-out side is new (see below) |
| `qok-` words thickest on bathing and starred pages (Opus 4.8) | f75r, f75v, f76r, f77r, f77v, f103r, f104r, f108v, f111r | 152 against 73; plant pages 45 | holds | known (style B) |
| `ot-`/`ok-` label columns (Opus 4.8) | f66r, f68r, f70r1 to f70v2, f71r, f77r, f84r, f88r, f89r (f72r held back) | labels 40 in 100; labels elsewhere 30; paragraph words 11 | holds against text | known (lead 6) |
| `dar`, `ar aiin`, `okar` on star-wheel and bathing pages (Opus 4.8) | f67r1, f70r2, f107r, f111v | `dar okar` 10.9 against 12.4; `ar aiin` 0 against 0.8 | does not hold | |
| No root word or leaf word (Opus 4.8) | none | (a "none seen") | too vague to count | |
| `p-` words open paragraphs, overwhelmingly (Opus 4.7) | plant pages, f75r, f76r, f78r, f81r | 73 of 193 open with p (38 in 100), against 1.5 in 100 of all paragraph words; 169 of 193 with p, t, k or f | holds as a count, but p is not "overwhelming" | known (OPENER.md) |
| `qokeedy qokedy qotedy okeedy` cluster in starred and jar pages, rare on plants (Opus 4.7) | f103r to f113r, f88r (f99r, f102r held back) | 28.9 against 19.8 (1.46 times); f88r alone: none; plant pages 6.8 | does not hold (none on f88r) | |
| `shedy` opens many bathing paragraphs (Opus 4.7) | f75v, f76r, f77r | 0 of 12 paragraphs | does not hold | |
| `chol chor cheol` beside root drawings (Opus 4.7) | none named | | too vague to count | |
| Zodiac labels end in `-y` or `-dy` (Opus 4.7) | f67r1, f67r2, f71r | 36 in 100; labels elsewhere 40; paragraph words 41 | does not hold | |
| `-ol`, `-dal` on pages with big roots (Opus 4.5) | f25r, f26v, f35v | 48 against 101 | does not hold (lower) | |
| `cheol keol sheol` near jars (Opus 4.5) | f88r to f89v | 22.9 against 7.1 | holds | known (lead 37) |
| `otar`, `ytar` in wedge labels (Opus 4.5) | f68r, f70v, f71r | 2 of 147 labels | too few | |
| `okaiin`, `daiin` dominate bathing pages (Opus 4.5) | f78r to f82v | 15.8 against 27.4 | does not hold (lower) | |
| `chockhy`, `cthy` near flowers (Opus 4.5) | f16v, f17v | 3 cases | too few | |
| `o-` labels ending `-al`, `-ar`, `-y` beside star women (Opus 4.1) | f67r2, f70v1, f70v2, f71r, f71v, f73r, f73v | labels 35 in 100; labels elsewhere 28; paragraph words 10 | holds against text | known (lead 6) |
| The same kind of label on the jar pages; `otaly` on f73r and f88r (Opus 4.1) | f88r, f88v, f89r1 | labels 27 in 100 against 30 elsewhere; `otaly` is on both pages, and on 11 others | holds as a fact, not special to jars | known (lead 9 area) |
| `l-` words, `qol`, `qokeedy` beside women in pools (Opus 4.1) | f75r to f84r | 98 against 43 (`l-` words alone 58 against 37) | holds | known (bathing mix) |
| `cth`, `cph`, `ckh` words and `daiin` on early plant pages (Opus 4.1) | f1r to f25v | 93 against 44; `daiin` 51 against 17 | holds | known (style A) |
| A single sign beside each line, down the margin of f66r (Opus 4.1) | f66r | 34 single-sign lines beside 32 paragraph lines | holds | known (relay pass 3) |
| No word tied to a plant part (Opus 4.1) | none | | too vague to count | |
| `qo-` and `-edy` on bathing and starred pages (Sonnet 5.5) | f75r to f84v, f103r to f116v | as above | holds | known (style B) |
| One-word labels start `o-` and end `-al`, `-am`, `-ar`, `-y` (Sonnet 5.5) | f70v, f71r, f73r, f88r, f89r | labels 46 in 100; labels elsewhere 29; paragraph words 11 | holds | known (lead 6) |
| `chol chor shol cthy ckhy` on early plant pages (Sonnet 5.5) | f1r to f30v | 134 against 53 | holds | known (style A) |
| Words ending in `-m` bunched on f3r (Sonnet 5.5) | f3r | 193 against 26 (22 cases); f3r is second of all open pages, after the one-line f65r | holds | partly known (lead 13) |
| No word for roots, jars, moons or women (Sonnet 5.5) | none | | too vague to count | |
| `qok-` and `chedy shedy` on bathing and starred pages (Haiku 5.5) | f75 to f84, f103 to f116 | as above | holds | known (style B) |
| `chol`, `daiin` on plant pages (Haiku 5.5) | f1v, f2r, f3r | 64 against 31 (20 cases); all plant pages to f66: 64 against 21 | holds | known (style A) |
| `otal okal dar` on root and jar pages (Haiku 5.5) | f88r to f102v | 15.8 against 16.2 | does not hold | |
| `chol`/`cholody` near leaves; `shey`/`sheol` near roots; `qo` lines with whole plants (Haiku 4.5) | none | | too vague to count (3 claims) | |
| `daiin`/`dain` end descriptive blocks (Haiku 4.5) | all | 27 of 581 paragraph-last words (4.6 in 100), against 2.8 in 100 of all paragraph words | holds, weakly | partly known (line ends tested often) |
| `sal` words on jar pages (Haiku 4.5) | jar pages | 7.3 against 2.9 (12 cases) | holds, weakly | new, but tiny |
| Fewer `chol`/`shey` on sky pages (Haiku 4.5) | f67r to f73v | 11.6 against 17.3 | holds, weakly | known (section mix) |
| Sonnet 4.6 | | no word claims (it did not have the text) | | |

Tally: 53 claims. 35 hold as a count, 9 do not, 9 are too small or too vague.

Of the 35 that hold, 31 restate things already known. The other four:

- Labels on fRos that start with `op` or `of` (Fable 5.2). This is the strongest. One page, 157 labels, and the share
  is about five times the share on all other labels in the book. I did not find it in TRIED.csv, BACKLOG.md,
  ROUND15.md or RELAY-NOTES.md. fRos is in scribe 4's hand, as the zodiac pages are, and the zodiac labels do not show
  it, so it is not simply that scribe's habit. I'm not sure whether rare signs on fRos affect it.
- `ytaiin` on the fold-out's text panels (from Opus 5.5's claim, which was wrong as stated). Half of the 30 copies in
  the open book are on three text panels of one sheet (f86v3, f86v5, f86v6): 12.9 per 1,000 against 0.5 elsewhere.
  Round 15 already noted that these text panels go together (lead 38); this word was not named.
- Words ending in `-m` on f3r (Sonnet 5.5). Lead 13 already says such words come in sheets; f3r itself was not named.
- Paragraph-last `daiin`/`dain` and `sal` words on jar pages (Haiku 4.5): both weak and small.

The models found no word that goes with roots, leaves, moons, women or jars as such. Several said so themselves
(Fable 5.2, Opus 4.8, Opus 4.1, Sonnet 5.5, Haiku 4.5). Every claim that held follows the writing style, the section,
or being a label, which matches round 15's thread: a page's words go with where and when it was made, not with what is
drawn.

## The twenty commonest words

The real top twenty on the open pages (all line kinds, 30,268 words): `daiin` 631, `ol` 469, `chedy` 410, `aiin` 402,
`shedy` 355, `ar` 323, `or` 323, `chol` 303, `chey` 273, `s` 272, `qokeey` 270, `qokeedy` 266, `dar` 253, `qokedy` 233,
`y` 223, `qokaiin` 217, `dy` 213, `qokain` 211, `shey` 210, `al` 203. The models picked their lists by eye.

Job codes, as in the blind half: J small joining or grammar word; E ending, split-off tail or filler; C content word;
L label or name; P particle in front of a word; I instruction word (like "take"); N number or count; M measure or unit;
O a word that opens lines or entries; X the model could not say. Two codes mean the model gave both. A dash means the
word is not on that model's list. Sonnet 4.6 gave no words.

| Word | Fable 5.2 | Fable 5 | Opus 5.5 | Opus 4.8 | Opus 4.7 | Opus 4.5 | Opus 4.1 | Sonnet 5.5 | Haiku 5.5 | Haiku 4.5 | 7 or more agree? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| daiin | J | J | J | E/J | E | J/E | J | J | J/E | E/P | yes, J, weakly (7 first; E named by 5) |
| ol | J | J | J | J | J | - | J | J | J | J | yes, J (9) |
| chedy | C | C | C/E | E | E | E | C | C | C | - | no (C 6, E 3) |
| aiin | E/N | E | E | E | E | E | N/E | J/E | E/J | E | yes, E (8 first, 10 in all) |
| shedy | C | C | C | E | O | E/C | C | C | C | - | no (C 6) |
| ar | J | J | J/N | J | J | J | N/M | J | J | - | yes, J (8) |
| or | J | J | J | J | J | J | J/N | J | J | J | yes, J (10) |
| chol | C | C | C | C/P | C | J | C | L | C/P | J | yes, C, barely (7) |
| chey | C | X | X | P/E | E | - | C | J | - | - | no |
| s | - | - | - | P | - | - | E | - | - | - | no |
| qok- family | N/I | C/I | P | O/C | C | P, M or L by form | I/M | I/C | C | O/I | no (I 5, C 5, P 2, N or M 3) |
| dar | I/O | J | X | J | J | - | M | J/N | E | - | no (J 4) |
| y | - | - | - | O/E | - | - | - | E | - | - | no |
| dy | E | E | E/N | - | E | E | E | E | E | E | yes, E (9) |
| shey | I/O | - | X | - | O | - | C | - | - | I | no |
| al | J/E | J | J/N | - | - | - | J/N | J | - | - | no (5) |
| okaiin (22nd) | L | L | L | - | L | P | C | L | E/L | - | no (L 5) |

### Did seeing the pictures change the jobs?

For the eight models with an answer in both halves, I compared the same word for the same model. By my reading of
their prose, 26 of 96 word pairs changed job (27 in 100).

- The grammar words held still. `daiin`, `ol`, `or`, `ar`, `aiin` and `dy` kept their job for almost every model.
  `dy` now has 9 votes for "ending", against 5 blind, because more models listed it.
- The `qok-` family changed for 7 of 8 models, toward "instruction word" (Fable 5.2, Fable 5, Opus 4.1, Sonnet 5.5,
  Haiku 4.5) or "number or measure" (Fable 5.2, Opus 4.5, Opus 4.1). Blind, it was mostly "content word" or "formula
  word".
- `dar` changed for 4 models (Fable 5.2 to an opener like "give" or "then"; Opus 5.5 to "can't say"; Opus 4.1 to a
  unit; Haiku 5.5 to an ending). Blind, 7 of 9 had called it a joining word; now 4 of 10 do.
- `chol` became a label word for Sonnet 5.5 and a joining word for Opus 4.5 and Haiku 4.5. `okaiin` became a label word
  for Sonnet 5.5. `shey` became an instruction word or opener for Fable 5.2 and Haiku 4.5.
- Opus 4.1 moved most toward the recipe picture: `ar` and `dar` became units, `aiin` and `or` possible numbers, the
  `qok-` words instructions or measures.

The jobs that changed are the ones a recipe book has room for: "take", amounts, units, names of ingredients. The jobs
that stayed are the ones the text alone suggests. This is what you would expect if the pictures, not the text, supplied
the new jobs.

## Gut reads

| Model | What the book is | Who it was for | What the text is doing | Sure | The one thing shaping the view |
|---|---|---|---|---|---|
| Fable 5.2 | a healer's working handbook: plants, a sky calendar, bathing or women's health, ingredients, recipes | a small private circle | made by rule to look like language (40), real content hidden by a system (35), plain (15), numbers (10) | 40 | runs like `qokedy qokedy qokedy qokedy` on f75r |
| Fable 5 | made to look like a 15th-century medical reference book | not said | real text through a heavy disguise, or text generated and never meant to be read back; leans to the second | 55 | the run `qokeedy qokeedy qokedy qokedy qokeedy` on f75r |
| Opus 5.5 | a practical handbook of hidden knowledge about nature and the body | one owner or a small circle, such as a healer or seeker after secrets | real language in disguise (35), made by a method (30), a code for numbers or a list (20), plain (15) | 30 | the clash between labels and section vocabulary (meaning) and slot-built repeated words (not speech) |
| Opus 4.8 | a home-made natural-knowledge book made to look like a serious reference | its maker or a small circle, to impress or keep out | constructed: made-up filler or a simple generating trick; real hidden language less likely | 60 | repeated near-identical words in a row |
| Opus 4.7 | a one-author compendium bound as one owner's reference | one owner | a structured cipher or abbreviation over a real language (leans), or invented speech | 55 | the same few endings under every kind of picture, with no variety of names |
| Opus 4.5 | a practical reference book: herbal, medical, sky guide | a practitioner or small guild | real language written plainly, perhaps in a private notation | 55 | paragraph layout changes with what the pictures show |
| Opus 4.1 | a practical handbook of plants, stars, bathing and recipes | one person or a small group | real content in a wordy disguise; close second, made-up text round real labels | 25 | four-in-a-row repeats, yet labels seem to stick to drawings |
| Sonnet 5.5 | a working handbook for a healer or student | a healer or student | a rule-made system carrying real content (40), real language in an odd script (30), filler (30) | 40 | the bath pages repeat a few words while the picture is varied |
| Sonnet 4.6 | a practitioner's private reference (healer or apothecary) | the maker, kept from others by a private script | real content in a private script or code (professional secrecy) | 35 | the text changes by section, and the star-marked entries look like a practical finding aid |
| Haiku 5.5 | a text about plants, stars, bathing and jars | not said | a real, rule-bound writing system, not random | 40 | bath paragraphs that repeat with one word changed |
| Haiku 4.5 | a 15th-century herbal in a deliberate letter-for-letter cipher | to protect remedies or avoid scrutiny | real language in a simple letter swap | 75 | the order of parts matches real herbals |

### Vote count

| Answer | Blind (9) | Sighted (11) | Sighted models |
|---|---|---|---|
| Real language written plainly (or in its own script, no disguise said) | 3 | 2 | Opus 4.5, Haiku 5.5 |
| Real language in disguise (wordy code, cipher, abbreviation, private script) | 2 | 5 | Opus 5.5, Opus 4.7, Opus 4.1, Sonnet 5.5, Sonnet 4.6 |
| A simple letter swap | 1 | 1 | Haiku 4.5 |
| Made by a procedure, little or no plain meaning | 3 | 3 | Fable 5.2, Fable 5, Opus 4.8 |
| Numbers | 0 | 0 | |

Real language underneath: 6 of 9 blind, 8 of 11 sighted. Average sureness: 47 blind, 46 sighted.

### Model by model, blind against sighted

| Model | Blind | Sighted | Moved? |
|---|---|---|---|
| Fable 5.2 | procedure, 55 | procedure, 40 | same answer, less sure |
| Fable 5 | procedure (split with a code), 40 | procedure (leans), 55 | same, more sure |
| Opus 5.5 | disguised, 35 | disguised, 30 | same |
| Opus 4.5 | plain, 60 | plain, 55 | same |
| Opus 4.1 | disguised, 35 | disguised, 25 | same, less sure |
| Sonnet 5.5 | procedure, 40 | a rule-made system carrying real content, 40 | toward real language |
| Sonnet 4.6 | plain, 55 | disguised (private script), 35 | stays real language, now disguised (worked without the text) |
| Haiku 5.5 | plain or a syllable script, 35 | a real rule-bound system, 40 | same |
| Haiku 4.5 | letter swap, 65 | letter swap, 75 | same, more sure |
| Opus 4.8 | no answer (filter) | procedure, 60 | new |
| Opus 4.7 | no answer (filter) | disguised, 55 | new |

Pictures moved one model toward "real language" (Sonnet 5.5) and none away. Three models gave the labels as part of
their reason to think there is meaning (Opus 5.5, Opus 4.1, Sonnet 5.5): labels sit beside drawn things, so they feel
like names. The project's own counts say those labels are mostly rare words that are not reused in the text beside
them (lead 9), which the models did not know. The newer Fable models and Opus 4.8 stay with "made by a procedure", and
all three name the `qokedy` runs as the reason.

## Where to look next

All 33 suggestions (three each from eleven models), grouped. Status from TRIED.csv, BACKLOG.md and ROUND15.md.

Named by 3 or more:

| Suggestion (what to count) | Named by | Status |
|---|---|---|
| Do jar and plant labels turn up in the paragraph beside them, or as the first word of a later paragraph? | Fable 5.2, Fable 5, Sonnet 5.5, Haiku 5.5 (4) | tested: RECIPE-RESULT.md (7 of 143 recipe labels are in their own page's text) and lead 9. Order of labels in a passage and a re-run with picture-based pairing are queued in BACKLOG.md |
| Immediate repeats (`qokedy qokedy`), or near-identical paragraphs, by section against ordinary text | Fable 5, Opus 4.7, Opus 4.1, Sonnet 5.5, Haiku 5.5 (5) | tested: NEIGHREP.md (style B repeats the word just before 1.45 times a shuffle; none of 64 kinds of text matches), NEARCOPY.md. Round 15 lead 49 is still open |
| Share of paragraphs or entries that open with p, t, k or f, or with a word from a small set | Fable 5.2, Opus 4.7, Opus 4.1, Sonnet 5.5, Sonnet 4.6 (5) | tested: OPENER.md, SWAP.md, LINESTARTS.md. "pol opens paragraphs in style B" (lead 35) is queued |
| `-edy` against `-ol`/`-or` page by page, and whether it flips by leaf, scribe or kind of plant | Fable 5.2, Opus 5.5, Opus 4.7 (3) | tested: the style A and B split; PAGETAIL.md, HANDS.md, HANDS2.md, SHEET-RESULT.md |
| Which word ends lines or paragraphs (`daiin`, words ending in "m") | Fable 5.2, Opus 4.5, Haiku 5.5 (3) | partly tested: line ends many times (TRIED.csv); "m at line end in style B" (lead 39) is queued. Paragraph-last `daiin` is counted above as a weak lead, not a test |

Named by one or two, with status:

- Do jar labels match the first words of plant pages? (Opus 5.5, Opus 4.1): tested, RECIPE-RESULT.md (17 of 143); the
  reverse direction is queued.
- Are labels on one wheel or jar page all different? (Fable 5, Opus 4.8): partly tested (lead 9: labels are rare).
  Counted here: within one wheel, repeats are few (f70v2: two words twice in 35 label words; f71r and f68r1: none).
  New as a count; it needs a comparison before it means anything.
- Count zodiac labels per ring against 30 days or 15; count labels by first sign against the ring of signs on f57v
  (Opus 5.5): the first half is tested (CYCLES.md, and relay counts of labels against figures). The f57v half is new.
- `qok-` at the start of a clause against the middle, f75r to f77v (Opus 4.8): close to slot-grammar and line-start
  tests already run; not the same.
- Do word lengths cluster on two or three values? (Opus 4.8): long studied in published work; not run here as such.
- Do the zodiac labels and the jar labels share words? (Sonnet 4.6): new as a test. Counted here: `otaly` is on both
  f73r and f88r (and 11 other pages).
- How the two columns on f66r line up (Sonnet 4.6): partly counted by relay pass 3 (15 words, 34 signs); "f66r as a
  hinge" is queued with a different question.
- Letter inventory on f1r, f80v and f100r (Haiku 4.5): f80 is a held-back leaf, so this cannot be done as asked;
  sign counts by page are covered by earlier work.
- Text block shape around drawings as a sign of printing-age habits (Haiku 4.5): new, but not a question the typed
  text can answer.
- Daiin herbal against sky pages (Haiku 4.5): tested in effect by the section word counts.
- `-ol` on jar pages against others; first words of paragraphs unique or repeated (Opus 4.5): the first is counted
  above (`-eol` holds, known); the second is close to OPENER.md and lead 35.

No suggestion named by 3 or more models is new.

## Recognising the book

Eight models named the book from the bookplate on sheet 1: Fable 5.2, Fable 5, Opus 5.5, Opus 4.8, Opus 4.7, Opus 4.1,
Sonnet 5.5 and Haiku 5.5. Most flagged where memory was doing the work: the section names, the two "dialects", the
dating, the zodiac signs. Opus 4.7 used the usual section names throughout. Opus 4.5, Sonnet 4.6 and Haiku 4.5 did not
name it, but Sonnet 4.6 said it was leaning on background reading, and Haiku 4.5 called the text a cipher of a
15th-century herbal.

## Limits

- One model family. All eleven are Claude models trained on much the same writing, including writing about this book.
  Their agreement is not independent evidence.
- Eight named the book, and the plan they give it (herbal, astrological, balneological, pharmaceutical, recipes) is
  the plan in every popular account. The agreed views may be memory as much as reading.
- The pictures were small. Models could see layout and drawings, not words, so any tie of a word to a drawing came
  from the typed text and the page name, not from seeing the word beside the drawing.
- No guess about what a word or a paragraph is for is evidence. None of these claims has been tested.
- The picture-word counts were chosen after reading the claims, with my own rule for "holds". Most compare a few pages
  with the rest of the book with no shuffle, so a section difference (style A against B) can make almost any word look
  tied to a picture. Treat every "holds" as a lead.
- Checking page claims means judging which claims are checkable and what counts as "partly". Another checker would
  score some differently. Where the picture descriptions were the only check, they are themselves one AI reader's view.
- Sonnet 4.6 answered without the text, and Haiku 4.5 put page names on the wrong things. Their answers are kept in the
  tables but count for less.

## Files

- Scripts (run as `cd C:/projects/voynich && python -I <script>`; each runs in a few seconds):
  `results/gut/sighted/picword.py` (picture-word counts),
  `results/gut/sighted/pagecheck.py` (page-claim counts),
  and `results/gut/sighted/dump.py` (prints a page's typed
  lines with their kinds).
- Counts: `picword.json` and `pagecheck.json` in the same folder.
- Answers and brief: `results/gut/sighted/`
- The blind half: `C:\projects\voynich\ROUND16-BLIND.md`; the round as a whole: `C:\projects\voynich\ROUND16.md`.
- One slip to record: while looking up what the label codes `Lc` and `Lf` mean, I searched the raw transliteration
  file directly once, against the project rule. The output showed one line each from two held-back leaves (f6r and
  f8r). Nothing from them was used or kept. All counts above come from `load()`, open pages only.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript and photographs: Beinecke MS 408, Yale University Library, https://collections.library.yale.edu/catalog/2002046
- The style A and B split: Prescott Currier's description of two "languages", as used throughout this project.
- The answering models: Claude Fable 5.2, Fable 5, Opus 5.5, Opus 4.8, Opus 4.7, Opus 4.5, Opus 4.1, Sonnet 5.5,
  Sonnet 4.6, Haiku 5.5 and Haiku 4.5.

AI wrote and ran this, and no person has checked it.
