# Round 15: the whole book held in mind at once, then a relay

**Complete.** The plan is below as it was written, and the results are at the end. Nothing here is a finding: it is a list of leads, and each one still needs a test planned in advance.

*Added 27 December 2026:* the "39 drawn pieces and 39 piece labels" below is one reader's count and should not be read as firm. A third
count with fixed rules has since been made. It found only 2 of 31 rows that pair one for one, closer to the two earlier
counters ([BLINDCOUNT.md](BLINDCOUNT.md)).

## The idea

Every earlier round asked a narrow question. This one asks a single reader to take in everything about the open pages together and say what stands out: the pictures, the descriptions, what older catalogues say, the full typed text and the word list.

No one reader can hold all 161 photographs at full size, so it is done in two steps.

## Step 1: one reader, the whole book

One AI model (Claude Fable 5.2) loads, in one go:

- the description of every open page ([PAGES.md](PAGES.md));
- what the outside sources say about each page;
- the full typed text of every open page, line by line;
- the whole word list with the pages each word is on ([WORDS.md](WORDS.md));
- every open-page photograph, small, on 27 sheets of six, and the important ones at full size.

It writes a ranked list of what it noticed. For each item it must say how surprising it is against a plain comparison, what could explain it away, and the test that would settle it. It must also list what it looked for and did not see, and state exactly how much it managed to load.

## Step 2: a relay through the book at full size

Fresh copies then go through the book one section at a time, each looking at every photograph in its section at full size with the typed text beside it. Each is handed the notes of those before it.

| Pass | Pages |
|---|---|
| 1 | Plant pages, folios 1 to 25 |
| 2 | Plant pages, folios 25 to 57 |
| 3 | Sky wheels and star pages, folios 57 to 73 |
| 4 | Bathing pages, folios 75 to 84 |
| 5 | The big fold-out, the late plant pages and the recipe pages, folios 85 to 102 |
| 6 | The starred text pages and the covers |

A last copy reads all the notes and ranks what survived.

## The guard against agreeing with yourself

A reader handed someone else's idea tends to agree with it. So each pass must mark every lead it inherits as "supported here", "contradicted here" or "cannot tell from these pages", naming the pages, and must list pages that go against the lead. A lead that collects agreement with no pages named is flagged.

## Rules

- Open pages only. Held-back leaves are not loaded or looked at.
- No word is given a meaning, a sound or a translation.
- Whatever comes out is a list of leads. Each one still needs a plan and a pass mark, published before any run, before it can be called a result.

## Results

The relay is finished. Six readers looked at all 161 photographs of the open pages at full size, with the typed text beside them, and checked 49 leads between them. Eleven leads (some merged) held up in every pass that could check them, and six were contradicted.

None of it is a finding, and none of it says what any word means. Every lead still needs its own plan and pass mark, published before any run.

The one thread through the round: the mix of words on a page goes with where and when the page was made (its sheet, its leaf, its stretch of the book), and mostly not with what is drawn on it.

The full notes are in [RELAY-NOTES.md](RELAY-NOTES.md), and the first whole-book look is in [WHOLE-LOOK.md](WHOLE-LOOK.md). The quick counts are in `src/relay_pass*_checks*.py` and `src/wholelook_checks.py`, with their numbers in `results/relay_pass*_checks*.json` and `results/wholelook_checks.json`. The enlarged cut-outs the readers made for counting are not published, because the photographs belong to the library.

### Step 1: the whole look ran out of room

The single reader held the 161 picture descriptions, the outside catalogue summaries and a word profile of each of the 171 open pages. It could not hold the full typed text or the full word list. It saw 12 pages small, on 2 of the 27 sheets of six, and no photograph at full size.

So it was not the one-mind read that was planned. It gave 8 leads from 8 quick checks, and those became leads 1 to 8 of the relay.

### How much each pass saw

| Pass | Pages | Photographs seen at full size | Typed pages read | Quick checks |
|---|---|---|---|---|
| Whole look | All open pages | None (12 pages seen small) | None in full; a word profile of all 171 | 1 program, 8 checks |
| 1 | Plant pages, front cover to folio 25 recto | 41 of 41 | 39 (about 3,300 words) | 2 programs, about 12 counts |
| 2 | Plant pages, folios 25 verso to 57 recto | 40 of 40 | 40 (about 3,750 words) | 2 programs, about 20 counts |
| 3 | Sky wheels and star pages, folios 57 verso to 73 | 16 of 16 | 25 (about 3,500 words); 3 of them had no photograph in the reader's list (70r1, 70r2, 71v) | 2 programs, about 30 counts |
| 4 | Bathing pages, folios 75 to 84 | 16 of 16 | 16 (about 5,400 words of paragraphs and 117 label words) | 3 programs, about 45 counts and 3 shuffles |
| 5 | The big fold-out, the late plant pages and the recipe pages, folios 85 to 101 | 23 of 23 | 33 (the nine-circle page was missing from the list and was printed separately) | 2 programs, 10 shuffle tests and plain tallies |
| 6 | Starred text pages, folios 103 to 115, with the back cover and edges | 25 of 25 | 18 (8,726 words on 873 lines) | 2 programs: star, colour and near-repeat checks, with shuffles |
| All | | 161 of 161 | 171 | 13 programs published (pass 4's third was a short one-off and was not kept) |

### Every lead, ranked

Each lead is in one plain sentence. "Raised by" is where it came from. The next three columns count only the passes after that, and say whether each pass supported the lead, contradicted it, or could not tell (usually because its pages had nothing to check).

The final groups: group 1 is supported by two or more passes and contradicted by none; group 2 is mixed, or seen by one pass only; group 3 is contradicted; group 4 could not be checked in this relay.

| Lead | In one sentence | Raised by | Supported by passes | Contradicted by passes | Could not tell | Group |
|---|---|---|---|---|---|---|
| 1 | On folios 108v, 111r and 111v the margin stars stop matching the paragraphs, and the word mix changes there too | Whole look | 6 (the stars) | 6 (the word change, in part) | 1 to 5 | 2 |
| 2 | The late plant pages (folio 87 on) use a few common words at about the rate of the recipe pages | Whole look | 1, 2, 5 | None | 3, 4, 6 | 1, with 37 |
| 3 | Folios 58r and 58v are typed as style A, but their word mix sits closer to style B | Whole look | 3 (in part) | 3 (in part) | 1, 2, 4, 5, 6 | 2 |
| 4 | On the bathing pages the word mix follows the sheet, and so do the pools | Whole look | 4 (in part) | 4 (in part) | 1, 2, 3, 5, 6 | 2 |
| 5 | Style B plant pages come in two kinds of word mix | Whole look | 2 | 5 (mildly) | 1, 3, 4, 6 | 2 |
| 6 | Labels start with the sign "o" far more often than running text does | Whole look | 3, 4, 5 | None | 1, 2, 6 | 1 |
| 7 | The two pages with creature-like drawings have the most of the book's commonest word | Whole look | None | 1, 2, 3, 4, 5 | 6 | 3 |
| 8 | Folio 67r shows twelves, not the sixteen and ten in our own page description | Whole look | 3 | None | 1, 2, 4, 5, 6 | 2 |
| 9 | Label words are rare, and are not reused in the text beside them | Earlier work | 1, 2, 3, 5; also 4 for "rare" | 4 and the nine-circle page, for "not reused" | 6 | 1 for "rare"; 2 for "not reused" |
| 10 | No word is written on any recipe jar | Earlier work | 5 | 4 (words inside the jars on 75v) | 1, 2, 3, 6 | 2 |
| 11 | The pages the story round could not fit (25v, 66r, part of the fold-out) | Earlier work | None | None | All six | 4 |
| 12 | Words containing "e" go by gathering (later read as: by sheet) | Pass 1 | 2 (in part) | 3, 4, 5 (as "sheet"); 6 mixed | None | 2 |
| 13 | Words ending in "m" come in whole sheets | Pass 1 | 2, 3 | 4; 6 mixed | 5 | 2 (its line-end half is in group 1, with 39) |
| 14 | Short closing lines use rare words, as labels do | Pass 1 | 5 (weakly) | 2, 6; 4 weakly | 3 | 3 |
| 15 | A paragraph that does not start with a tall sign is usually not set apart on the page | Pass 1 | None | 2, 3, 5, 6; 4 mixed | None | 3 |
| 16 | A separate "g" stroke ends lines on leaf 23 | Pass 1 | None (3 "in spirit") | None | 2, 4, 5, 6 | 2 |
| 17 | The two kinds of style B plant page go by leaf (lead 5 sharpened) | Pass 2 | None | None | 3, 4, 5, 6 | 2 |
| 18 | Pages by scribe 5 are heavy in words containing "eo" | Pass 2 | 4 | 3 (in part), 5 | 6 | 3 |
| 19 | Style A plants stand at the right with a column of text on the left; style B plants are centred | Pass 2 | 3, 5 | None | 4, 6 | 1 |
| 20 | Oversized first signs are only on style A pages | Pass 2 | None | 4, 5, 6; 3 weakly | None | 3 |
| 21 | Two rare signs occur only on 57v and 66r, the two halves of one sheet | Pass 3 | None | None | 4, 5, 6 | 2 |
| 22 | Leaf 58 stands out for words ending in "al" and "ar" | Pass 3 | 4, 6; 5 found three pages that come close | None | None | 1 |
| 23 | In the zodiac, leaf 73 differs from leaves 70 and 71 in both words and drawing | Pass 3 | None | None | 4, 5, 6 | 2 |
| 24 | Writing in rings begins like labels do | Pass 3 | 5 | None | 4, 6 | 1 |
| 25 | The moon wheel (67r2) is heavy in words starting with "y" | Pass 3 | None (4 and 6 support its warning about line starts) | None | 4, 5, 6 | 2 |
| 26 | The same odd numbers (17, 39, 8) come back on different wheels | Pass 3 | None | None | 4, 5, 6 | 2 |
| 27 | On the bathing pages the kind of picture goes by sheet, and the finer cases point both ways | Pass 4 | None | None | 5, 6 | 2 |
| 28 | On the sheet of leaves 77 and 82, pages with matching pictures have matching words | Pass 4 | None | None | 5, 6 | 2 |
| 29 | The two pages that make one picture across the fold (78v and 81r) have the most alike text | Pass 4 | 6 | None | 5 | 1, with 38 and 47 |
| 30 | Pages of single labelled figures have few "ot" and "ok" words in their paragraphs | Pass 4 | None | None | 5, 6 | 2 |
| 31 | Under the roof on 84r, each bay has as many label words as figures | Pass 4 | 5 (in kind) | None | 6 | 2 |
| 32 | The words inside the jars on 75v are a family of their own (many start with "d") | Pass 4 | None | 5 | 6 | 3 |
| 33 | The number and length of paragraphs go with the kind of picture | Pass 4 | 5 (in part) | None | 6 | 2 |
| 34 | Labels almost never start with "q" | Pass 4 | 5 | None | 6 | 1 |
| 35 | In style B, paragraphs often open with a word starting "pol" | Pass 4 | 5 (weakly), 6 | None | None | 1 |
| 36 | Two more columns of single signs stand on the facing pages 75v and 76r | Pass 4 | None | None | 5, 6 | 2 |
| 37 | Words containing "eo" split the late style A pages from the early ones | Pass 5 | 6 | None | None | 1, with 2 |
| 38 | On the fold-out, the two text-only panels are a pair apart from the rest of their sheet | Pass 5 | 6 (in kind) | None | None | 1, with 29 |
| 39 | A word ending in "m" is nearly always the last word of its line in style B | Pass 5 | 6 (and 1 and 4 under lead 13) | None | None | 1 |
| 40 | The two recipe sheets differ in jar, jar word and kind of drawing all at once | Pass 5 | None | None | 6 | 4 |
| 41 | Jar words are used once more often than plant-piece labels, and their length explains much of it | Pass 5 | None | None | 6 | 2 |
| 42 | On four recipe pages every drawn piece has exactly one label | Pass 5 | None | None | 6 | 2 |
| 43 | Margin stars keep a steady pace down the page, whatever the paragraphs do | Pass 6 | No later pass | | | 2 |
| 44 | On ordinary starred pages, a star inside a paragraph usually stands at a line that starts with a tall sign | Pass 6 | No later pass | | | 2 |
| 45 | Equal totals hide mismatches: three paragraphs have no star | Pass 6 | No later pass | | | 2 |
| 46 | How the stars are painted goes by page and follows nothing in the text | Pass 6 | No later pass | | | 2 |
| 47 | One heavy stretch of words runs from 108r across the fold into the top of 111v | Pass 6 | No later pass | | | 1, with 29 |
| 48 | Lines start with "y" often, and most of all the last line of a paragraph | Pass 6 | No later pass | | | 2 |
| 49 | Near-repeats are mostly the page's small stock of words, not closeness on the line | Pass 6 | No later pass | | | 2 |
| No number | Plants stand on a drawn ground strip only on style B pages | Picture checker in the whole look | 1, 5 | 2 (in part: 30v) | 3, 4, 6 | 2 |

Lead 47 is in group 1 only as part of the facing-pages lead (29); seen alone it rests on one pass.

### The top group, each with a fair test

Each test would be fixed in advance, with its pass mark published before any run.

1. Labels start with "o" (lead 6): compare real labels with made-up labels drawn from the same page's text and matched for length.
2. Labels almost never start with "q" (lead 34): the same test as lead 6, with "starts with q", counted once over every label in the book.
3. Label words are rare (lead 9, first half): compare labels with text words of the same length, section by section, shuffling the "label" and "text" tags.
4. Writing in rings begins like labels (lead 24): take label words out of the ring text first, then compare rings with paragraph lines on the same pages by shuffling whole lines.
5. Style A plants at the right, style B plants centred (lead 19): two counters who do not know the style mark every plant page "text in a left column" or not; compare with style afterwards.
6. The late plant pages read like the recipe pages, best taken with words containing "eo" (leads 2 and 37): score every style A page in book order, and say in advance whether the share should climb step by step or jump once; shuffle whole sheets.
7. Leaf 58 stands out for "al" and "ar" endings (lead 22): place leaf 58 among all pages of the same length; the pass mark is "outside every sample of the same length".
8. "pol" opens paragraphs in style B (lead 35): compare first words of paragraphs with first words of other lines and with all words, by style, shuffling words inside each page.
9. A word ending in "m" ends its line in style B (lead 39, with the line-end half of 13): on text pages with no drawings, count line-final against not, against the same words shuffled inside each paragraph; do style A separately on the photographs, where drawings break lines.
10. Pages facing each other across a fold have the most alike text (leads 29, 38 and 47): fix the likeness measure, and take the list of facing pairs from the plan of the sheets alone; compare each facing pair with the pair on the other face of the same sheet, shuffling pages within sheets.

### What was contradicted, and what killed it

This is the evidence that the relay corrects itself: leads raised by one reader were knocked down by later readers who looked at other pages.

- Creature drawings and the commonest word (lead 7). The other side of each leaf, with no creature, is high too (25r and 37r are both in the top ten). Other creature pages are low (53r has none of the word; 79v, with four animals and a fish, has none in 355 words). It follows the leaf, not the drawing.
- Short closing lines use rare words (lead 14). Pass 2 found 2 rare words in 12, and pass 6 found 16 in 100 against 15 in 100 for ordinary lines.
- A paragraph without a tall first sign is not set apart (lead 15). Pass 2 saw on the photographs that several of these do open with a large tall sign that the typed text hides. On the starred pages 25 of 26 such paragraphs have their own star.
- "eo" as a mark of scribe 5 (lead 18). Scribe 4's ring text reaches 30 in 100, and scribe 1's late plant and recipe pages average 25 to 26.
- Oversized first signs only on style A (lead 20). They open paragraphs on six style B bathing pages, on 95v1 and on 113r and 115v.
- The jar words on 75v are a family of their own (lead 32). On the recipe jars only 1 of 19 jar words starts with "d", and a shuffle found no difference from the plant labels.

Parts of other leads fell the same way. "Words with 'e' go by gathering" became "by sheet" and was then contradicted as "sheet" by three passes (lead 12). The word-change half of lead 1 turned out to belong to a stretch of writing, not to the star mismatch (lead 47). "No word on a jar" fails on the bathing pages (lead 10). One style A page, 30v, has a ground line under its plant.

### Firm counts worth having on record

These are counts the readers were sure of, made on the photographs, often on enlarged pieces. They are counts, not tests.

- Folio 67 recto is twelve throughout. The left wheel has 12 points, 12 rays, 12 starry petals and 12 wedges with a word. The right wheel has 12 moon faces (6 dark and 6 pale, not in strict turn), 12 wedges and 12 red outer words. The typed text has 12 labels for each. Our own page description's sixteen, ten and fourteen were wrong. The centre star of the right wheel has 8 rays.
- On the wheels, labels nearly always equal the drawn things, ring by ring: 29 stars and 29 labels on 68r1; 29 figures on the fish page (70v2); 15 on each goat page (70v1, 71r); 30 on each of 73r and 73v. Two do not match: on 67v1, 12 rim words sit against 17 star fields, and on 68r2 only 24 of about 59 stars have a word. Both 67v1 and 68v2 have 39 stars (each good to about one).
- The starred pages have 268 stars against 232 paragraphs, on 873 lines. On 15 pages the two counts differ by at most 2. The three pages 108v, 111r and 111v have 16, 17 and 19 stars against 7, 6 and 8 paragraphs: 31 extra stars at the usual spacing beside long unbroken blocks. The star counts equal the older catalogue's on all 18 pages, though the reader had read the catalogue once, so this was not a blind count.
- On four recipe pages (88v, 89r1, 89v1 and 100v) the reader counted 39 drawn pieces and 39 piece labels, one each, row by row. 100r has 16 plants and 17 labels; 101r has about 29 plants and no label at all. This disagrees with the two separate counters of the picture-count test, who found the labels in a row equal to the drawings with a word in only 6 of 22 groups ([PICREC-RESULT.md](PICREC-RESULT.md)). The reader did not see their files, so the cause is not known; it may be whether a root and its leaf count as one piece or two. This stays open until a third count settles it.
- None of the 27 recipe jars has writing on it or in it. On the bathing pages it is different: on 75v each of 10 jar shapes has two words written inside it (21 words), and words also sit on the band of a bowl (77v), inside a pipe (82r) and under two arches (82v).
- Labels count figures on two bathing pages. Under the roof on 84r the seven bays hold 2, 2, 2, 2, 1, 1 and 1 figures and 2, 2, 2, 2, 1, 1 and 1 label words. On 75v each of the 10 jars holds 2 words and is joined by a line to 1 of 10 women. The crowded pools have no label per figure.

### The thread: where and when a page was made, more than what is drawn

Again and again, a page's mix of words went with its place in the making of the book. The two sides of one leaf agree. Pages that face each other across a fold, and were probably written while they lay side by side, are the most alike (78v with 81r on the bathing pages, 108v with 111r on the starred pages). The late style A pages differ from the early ones as a stretch of the book. Sheets by one scribe in one style still swing from one mix to another.

What is drawn mostly did not carry its words with it. Creature pages, platform pages, chain pages and jar words each split across the word mixes, and no word or family of words went with one kind of drawn thing across sheets. The habits that held up are about where a word stands: labels, rings, line ends and paragraph starts.

There are exceptions, and they are noted here so the thread is not overstated:

- 78v and 81r make one picture across the fold and have the most alike text of all 120 pairs on the bathing pages. But they are also one sheet, facing, so picture and sitting cannot be told apart there.
- On the sheet of leaves 77 and 82, the pages pair up by matching picture, not by leaf (lead 28). One sheet, one pass.
- Pool pages on two different bathing sheets are about as alike as pages of one sheet, and on one pool sheet the page with the barrels (78r) is the odd one out (lead 27).
- On the bathing pages the kind of picture itself goes by sheet, so "follows the sheet" and "follows the picture" are mostly the same statement there.

### Limits

- One model family. All six readers and the whole look were Claude Fable 5.2. They may share blind spots and habits of seeing.
- The readers were not blind. Each was handed the earlier notes, so agreement between passes is weaker evidence than it sounds.
- The measures were chosen after looking, and most counts had no shuffle or pass mark. Expect some leads to fade.
- Every lead needs a plan with a pass mark, published before any run, before it can be called a result.
- Picture counts are one reader's, by eye. The picture halves of leads 4, 27 and 33, and the counts in 8, 26, 31 and 42, wait on two counters working separately.
- None of it says what any word means.

### Tests that came out of the round

- The plants-come-twice test checked lead 2 (also raised by round 14), with its plan published first: [TWICE-PLAN.md](TWICE-PLAN.md). Its result was a lead, on two sheets, with "written at the same time" not ruled out: [TWICE-RESULT.md](TWICE-RESULT.md). Lead 37 was noted while that test waited to run; it did not shape the test.
- The sheet test checked the sheet half of the top group, with its plan published first: [SHEET-PLAN.md](SHEET-PLAN.md). Its result was a lead: the two leaves of one sheet are more alike in their spelling habits than leaves on different sheets, with gathering, section, style and scribe held fixed. The readers' own measures were too weak to count, and this is not independent of the readers, who had seen these leaves: [SHEET-RESULT.md](SHEET-RESULT.md). Pages facing each other across a fold were not part of the planned test.
- The other top-group leads, and a third count of labels against drawings on the recipe pages, are in [BACKLOG.md](BACKLOG.md).

AI wrote this, and no person has checked it.
