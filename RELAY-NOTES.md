# Round 15 relay notes: six readers go through every open page

These are the running notes of the round 15 relay. Six copies of one AI model (Claude Fable 5.2) went through the open pages of the manuscript one section at a time. Between them they looked at all 161 photographs of the open pages at full size, with the typed text beside them. Each reader was handed the notes of the readers before it and added its own. The last part, "After six passes: what survived", ranks every lead. The short version is in [ROUND15.md](ROUND15.md).

**Everything here is a lead or an observation, not a finding.** No word is given a meaning, a sound or a translation.

The measures were chosen after looking. Every number comes from a quick count with no pass mark set beforehand, and each reader knew the earlier leads when it checked them. A lead needs its own plan and pass mark, published before any run, before it can count as a result.

How to read it:

- Leads 1 to 11 come from the first whole-book look ([WHOLE-LOOK.md](WHOLE-LOOK.md)) and earlier work. Each pass adds its own, numbered on: pass 1 has 12 to 16, pass 2 has 17 to 20, pass 3 has 21 to 26, pass 4 has 27 to 36, pass 5 has 37 to 42 and pass 6 has 43 to 49.
- Each pass gives one verdict line on every lead it was handed: "supported here", "contradicted here" or "cannot tell from these pages", with the pages named.
- Page names are the leaf (folio) number, then r for the front of the leaf (recto) or v for the back (verso). A sheet is one folded piece of parchment: two leaves, four pages. A gathering is a bundle of sheets sewn together. Style A and style B are the book's two writing styles (often called Currier A and B). Scribe numbers are the typed text's guess at five different hands.
- Letters in quotes, such as "eo", "ot" or "m", are stand-ins for shapes in the typed text (the EVA alphabet). They are not sounds.
- The quick counts are in `src/relay_pass*_checks*.py`, with their numbers in `results/relay_pass*_checks*.json`. Some of these programs read two working lists that are not published: `results/relay/pass_N_files.txt` (the photographs in each section) and `results/relay/pass_N_text.txt` (the typed text of those pages, printed with `src/loader.py`).
- The enlarged cut-outs the readers mention (folders `results/relay/scratch_3` to `scratch_6`) are not published, because the photographs belong to the library ([Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046)).
- Changed before publishing: a few sentences that made forecasts about the held-back leaves were cut or reworded, and each place is marked in square brackets. Apart from that and this header, which replaces the old one-line title, the notes are as the readers wrote them.

Sources: the typed text is the Zandbergen-Landini transliteration (https://www.voynich.nu/transcr.html); the manuscript is Beinecke MS 408 (https://collections.library.yale.edu/catalog/2002046). "The older catalogue" and "the catalogues" mean the voynich.nu page notes (https://www.voynich.nu/) and Jorge Stolfi's notes (https://ic.unicamp.br/~stolfi/voynich/work/Notes/073/desc25e1.txt), summarised, not quoted.

---

Running notes for round 15. Each pass appends a section. Leads are numbered; nothing here is a finding.

## Starting leads (from the first whole-book look, which ran out of room; all unproven)

Each quick number is in `results/wholelook_checks.json` (program `src/wholelook_checks.py`, both in the voynich project folder).

**1. Stars and paragraphs come apart on one sheet, and the words change there too.**
What I saw: the older catalogue (voynich.nu) counts 16, 17 and 19 margin stars on folios 108v, 111r and 111v. The typed text has 7, 6 and 8 paragraphs there. On the other 15 open starred pages the two counts differ by at most 2. The contact sheet shows the same: stars spaced evenly down the margin beside solid text. These pages, with 108r and 103r/v, are also heavy in one family of common words (12 to 17 in 100 words on five of them, against 3 to 6 on most others).
How surprising: the star mismatch is clear-cut (3 pages of 18). The word link is weaker: 111v is only 7 in 100, and 112r/v are 9 to 10 with no mismatch.
Trap: folios 108 and 111 are one sheet, so "same sheet, same sitting" explains both. The word family was chosen after seeing the profiles.
New? The mismatch is in the outside catalogue. The link to the word mix is not in our findings, as far as I can tell.
Test: fix the word family in advance; compare the three mismatch pages with the rest using a shuffle of whole sheets. Can be done with what we have, but with 9 sheets it can only give "lead" or "cannot tell".

**2. The plants that come back read like the recipe pages.**
What I saw: six common words together make up 2.3 in 100 words on the 61 first-run style A plant pages, 7.8 on the 10 second-run pages, and 6.5 on the 10 recipe pages. Nine of the ten second-run pages are above 4.5; only four of 61 first-run pages are above 5 (folios 24r, 52v, 54r, 54v).
How surprising: large gap, but I chose the six words after seeing which words topped the later pages.
Trap: the later plant pages and recipe pages share sheets and probably a scribe. This may be "who wrote it", not "what it is about".
New? It is backlog item "the plants come twice"; this is a first look, not the test.
Test: choose the words from the recipe pages only, then score both plant runs, with scribe held fixed. Can be done now.

**3. Folios 58r and 58v do not match their label.**
What I saw: they are typed as style A. Their word mix is closest to the fold-out circle pages (0.61), style B plant pages (0.58) and starred pages (0.54), and furthest from style A plant pages (0.42) and bathing (0.33). The pictures (three stars, one star, long paragraphs) also match no neighbour.
How surprising: moderate. One leaf, about 750 words.
Trap: the loader gives them the same scribe as the starred pages, so again scribe may explain it. Long text pages differ from short plant pages anyway.
New? The backlog asks "sky text or list"; the style mismatch is an added point.
Test: place the leaf among all pages by word mix, with page length matched. Can be done now.

**4. Bathing pages: the word mix follows the sheet, and so do the pools.**
What I saw: two short common words make 8 to 12 in 100 words on folios 78v, 81r and 81v, and 2 to 3 on 76v, 82r and 82v. Pages showing big pools average about 7; pages showing single women in tubes about 4.
How surprising: the page-to-page swing is big. The picture link is small and uncertain.
Trap: folios 78 and 81 are one sheet, 77 and 82 another. Outside writers already say this section's sheets are out of order.
New? Partly known outside. Our sheet work may already cover it.
Test: backlog item "bathing text against the chain of vessels", with sheet as the comparison. Needs the blind picture counts first.

**5. Two kinds of style B plant page.**
What I saw: folios 26r and 41r are heavy in the family from observation 1 (14 and 19 in 100) and light in another family (3 and 1). Folios 33r, 39v, 40r and 55v are the reverse (2 to 3 against 15 to 19).
How surprising: the spread is wide for pages of one section and style. Pages are short (about 100 words), so each number is rough.
Trap: scribe (41r has a different scribe from 33r) and sheet. But 26r and 33r have the same scribe.
New? I do not know. Test: same as observation 1, on plant pages.

**6. Labels start with one sign far more often than text does.**
52 in 100 label words against 21 in 100 paragraph words (802 label words). Well known outside; listed so nobody re-announces it. A fair test needs made-up labels as a control (already in the backlog).

**7. The two pages with a creature-like drawing have the two highest shares of the book's commonest word.**
Folio 25v (animal) 18 in 100 and folio 37v (human-shaped root, per the outside catalogue) 17 in 100, top two of 85 plant pages. I am not sure this is more than chance: I defined "creature-like" after seeing the numbers, and other pages with faces in roots are not high. Cheap to test once a blind counter lists such pages.

**8. Folio 67r and the count 12.** The catalogues say twelve points and twelve segments; the AI description said about sixteen and about ten. The counts in our own descriptions are too rough to test calendar numbers. The backlog's two-counter recount is needed first.

Also carried in from earlier work: (9) label words are rare and are not reused in the text beside them; (10) no word is written on any jar on the recipe pages, the words sit beside or under them; (11) the story round could not fit folio 25 verso (a small animal by the plant), folio 66 recto (a lying figure) or part of the folio 85 and 86 fold-out.

## Pass 1: Plant pages, folios 1 to 25 recto, with the front cover

Reader: Claude (Fable 5.2). Everything below is an observation or a lead, not a finding. No word is given a meaning or a sound.

### 1. Coverage

- Photographs seen at full size: **41 of 41** (front cover, inside front cover, and folios 1r to 25r as listed in `pass_1_files.txt`). None skipped.
- Text read: all of `pass_1_text.txt` (39 pages, about 3,300 words), line by line, beside each photograph.
- Also read: NOTES.md, WHOLE-LOOK.md, the 41 AI descriptions, and the outside catalogue entries for these pages.
- Quick checks run: 2 small programs, about 12 separate counts in all. Programs and numbers: `src/relay_pass1_checks.py`, `src/relay_pass1_checks2.py`, `results/relay_pass1_checks.json`, `results/relay_pass1_checks2.json` (voynich project folder). I chose most measures after reading the pages, so expect some to fade.
- Every page in this section is typed as style A, scribe 1. So "style" and "scribe" cannot explain differences inside this section, but sheet and sitting still can.

### 1a. Fresh-eyes line for each photograph

Counts of paragraphs and lines are from the typed text, checked against the photograph.

- Front cover: plain pale skin, stains, no writing, no drawing.
- Inside front cover: a printed library bookplate (crest, library name, a donor line) stuck on later paper; pencil notes above it and on it (a catalogue reference and the shelf mark) and a pencil number at top right. Nothing in the manuscript's own script.
- 1r: writing only. 4 paragraphs (5, 3, 10, 6 lines); each ends with a short word set far to the right. Three red ornate signs: two at the left margin beside the starts of paragraphs 2 and 3, one at the top right. A small pen bracket shape at the left before paragraph 4. Green leaf blots are the plant of 1v showing through.
- 1v: one plant, one flower, about 25 leaves painted green or tan in turn. 2 paragraphs (4 and 6 lines), each line split left and right of the stem. The text sits low, between the leaves and the root, not at the top.
- 2r: one plant, 3 flower heads, 7 leaves. 2 paragraphs (7 and 6 lines). The top paragraph is written in the gaps between the three flower heads; the lower one is split by the stem. One small word at the right edge beside a leaf tip (typed as a label).
- 2v: one big round leaf, one flower, a root row of lumps with dot faces. 2 paragraphs of 4 lines; the first is broken by the flower stalk, the second by the leaf stem. A small darker mark above the start of paragraph 2.
- 3r: plant on the right with striped red and green leaf bands. 4 paragraphs (10, 4, 3, 3 lines) in a column on the left; the last two cross the stem with one or two words on its right.
- 3v: plant on the right, 6 leaves (2 left, 4 right), 2 blue flowers, jointed root sweeping left. 2 paragraphs (6 and 8 lines) top left.
- 4r: bushy plant with small paired leaves, many small buds. 2 paragraphs (4 and 9 lines); the first is broken by buds. Tiny stacked letters on the stem near the root and one inside a bud, not in the manuscript's script as far as I can tell.
- 4v: plant on the right, one blue flower, three green star tufts. 2 paragraphs (6 and 8 lines); the first five lines each have one more word on the far side of the flower.
- 5r: text first (2 paragraphs, 4 and 3 lines, no gap between), whole plant below it.
- 5v: text first (1 paragraph, 6 lines), plant below. 5 red flowers. The stem makes a closed loop.
- 7r: eight-pointed star of leaves on a bare stem, two root arms. 2 paragraphs of 5 lines, the top one split by a leaf tip, the lower one by the stem.
- 7v: low rosette with blue-dotted leaves, two red leaves, four buds. 2 paragraphs (5 and 4 lines) at the top; the buds push into the last two lines.
- 9r: red-stemmed plant, teal frilly leaves, spike of red-and-white seed clusters. 2 paragraphs (5 and 4 lines) plus one centred closing line; each line carries on to the right of the spike.
- 9v: tall plant, 5 blue flowers. 2 paragraphs (4 and 8 lines); the first three lines of paragraph 2 are chopped into small pieces between the flowers.
- 10r: two tiers of leaves, one hanging blue flower, two red pods on the root. 2 paragraphs (5 and 7 lines); the second is split by the tall stalk.
- 10v: two drooping blue flowers. 2 paragraphs (3 and 4 lines) with no gap, all above the plant.
- 11r: round scaly head with small blue flowers, three stems, three crossed roots. 2 paragraphs (4 and 3 lines) above it.
- 11v: big scaly cone head, green and brown scales. 1 paragraph (6 lines) set low, split by the stem. Two small 8-like marks in the left margin (typed as a label).
- 13r: large patched leaves, bud cluster, cut white stumps on a red-brown root. 2 paragraphs (4 and 6 lines), no gap; the bud cluster breaks the last lines.
- 13v: two scaly cone heads on one root, three blue flowers on the left one. 2 paragraphs (5 and 5 lines): one top left, one low down in three pieces around the two stems.
- 14r: red-stemmed plant, one red flower, root like a rope ring. 2 paragraphs (7 and 6 lines), the second with four short pieces right of the root tubes. Hole in the right edge.
- 14v: two spiky fans, 9 small round heads with face-like marks (3 stalks of 3), root of six cut arms. 1 paragraph (9 lines) at the top; leaf tips break the last two lines.
- 15r: starburst flower, two long buds, leaves on bead strings, red root. 1 paragraph of 15 short lines, each split by the left bud.
- 15v: four round leaves, a bud with a comb of small clubs. 1 paragraph (12 lines) in a column on the left.
- 16r: star leaves, spray of red-and-white seed spikes, hairy root. 3 paragraphs (3, 5, 4 lines); a centred closing line under paragraph 1.
- 16v: five flowers and no leaves (one blue, four red). 2 paragraphs (6 and 7 lines) top left. A gathering mark at the lower right.
- 17r: fern-like leaves in pairs, 3 dark blue flowers, two red eye shapes in the root. 3 paragraphs (3, 3, 6 lines). One line in a different, later script at the very top.
- 17v: climbing plant that loops over the top and down the left side, about 16 berry clusters, 10 leaves. 1 paragraph of 23 lines inside the loop.
- 20r: text first (3 paragraphs, 4, 4, 5 lines), low bush below.
- 20v: plant with bands of narrow leaves and about 10 flower heads. 2 paragraphs (4 and 7 lines) at the top.
- 21r: text first (3 paragraphs, 3, 4, 5 lines), round bush below.
- 21v: six leaf branches, 8 blue and red flowers. 1 paragraph (8 lines) at the top.
- 22r: three blue buds, a fan of red bead chains, about 11 leaves. 4 paragraphs (3, 3, 3, 4 lines): two at the top, two beside the stem.
- 22v: big bud on top, 6 fan leaves (3 each side), thorny root. 2 paragraphs (5 and 10 lines) plus a centred closing line.
- 23r: two matching plants on one log-like root, 3 blue flowers each. 3 paragraphs (3, 2, 6 lines) across the full width; flowers break the last three lines.
- 23v: three leaf clumps, three blue flowers; the top flower sits inside the text. 2 paragraphs (5 and 7 lines).
- 24r: two twined stems, two white flowers with face-like centres. 1 paragraph of 19 short lines in a narrow column, plus a centred closing line.
- 24v: 9 comma-shaped leaves, 5 blue flowers. 2 paragraphs (5 and 11 lines). A gathering mark at the lower right.
- 25r: plain toothed leaves, red-brown buds at three joints. 1 paragraph (6 lines) at the top; its last line has a separate piece set to the right.

On all 38 plant pages the writing goes round the drawing and never over it, so the drawing was on the page first.

### 2. Verdict on every inherited lead

- **1 (stars and paragraphs on folios 108 and 111):** cannot tell from these pages. No starred pages here; no pages checked.
- **2 (returning plants read like recipe pages):** supported here, for the first-run half only. The six words make 2.3 in 100 on my 38 plant pages; folio 24r is the clear high page (8.2); 2r is at 5.0. Pages going against it: none. A caution: 24r is also one of the pages heavy in words ending in "m" (new lead 13), so its high score may be a habit of that sheet.
- **3 (folio 58):** cannot tell from these pages. No pages checked.
- **4 (bathing pages):** cannot tell from these pages. No pages checked.
- **5 (two kinds of style B plant page):** cannot tell from these pages (all style A). No pages checked.
- **6 (labels start with one sign):** cannot tell. Only 5 label words here (2r and 11v) and none starts with that sign. Too few to count either way.
- **7 (creature pages and the commonest word):** contradicted here, as far as this section can speak. Pages with face-like marks: 2v (8.2 in 100), 14v (9.3), 24r (2.7), 17r with eye shapes (0.0). The highest pages are 10v (14.0), 5v (12.5) and 11r (11.9), which have no creature-like part. Pages against: 24r, 17r, 10v, 5v, 11r.
- **8 (folio 67r and twelve):** cannot tell from these pages. No pages checked.
- **9 (label words are rare and not reused beside them):** supported in the main. Four of the five label words occur once in the open book. Against: on 2r the label word "an" is also in the paragraph on the same page. The marks on 11v may be a later owner's marks, not a label.
- **10 (no word on a jar):** cannot tell from these pages. No pages checked. On plant pages nothing in the manuscript's script is written inside a drawing (38 pages checked).
- **11 (pages the story round could not fit):** cannot tell from these pages. No pages checked.
- **Unnumbered lead (ground strip only on style B):** supported here. None of the 38 style A plant pages has a ground strip or platform. Nearest things: the root row along the bottom of 2v, the log root of 23r, the rope-ring root of 14r. I would not call any of them a ground strip.

### 3. New leads

**12. Words containing the sign "e" go by gathering (the bundle of sheets sewn together).**
What: the share of words with an "e" in them is 19.8 in 100 on the first gathering (folios 1v to 7v, 11 pages, range 9 to 32), 5.6 on the second (9r to 16v, 14 pages, range 0 to 12) and 15.0 on the third (17r to 24v, 12 pages, range 1 to 32). Inside the third, leaves 22 and 23 are low (1 to 10) and 17v, 20r, 21r are high (30 to 32).
How surprising: the two ranges for gatherings one and two barely touch. Shuffling pages between them never gave so big a gap in 50,000 tries; shuffling whole leaves (13 leaves) gave it 29 times in 50,000.
What could explain it away: same scribe and style throughout, so this looks like a habit that drifts with the sitting or the sheet, not with the plant. I picked the measure after noticing it while reading. I saw nothing in the drawings that marks the second gathering out.
Test: fix the measure, score every style A page, shuffle whole sheets. [Cut before publishing: a sentence about held-back leaves.]

**13. Words ending in "m" come in whole sheets.**
What: only 10 open pages of 40 words or more have 8 or more in 100 words ending in "m": 3r, 3v, 17r, 24r, 24v, 52r, 53v, 54r, 54v, 88r. Folios 17 and 24 are one sheet; so are 52 and 53. In this section the recto and verso of a leaf agree closely on this share (correlation 0.91 over 18 leaves) while pages that face each other across the opening do not (minus 0.05 over 15 pairs).
How surprising: most pages here have 0 to 3 in 100; 3r has 19. The leaf agreement rests mostly on three leaves (3, 17 and 24), and 17v is low (2.2), so it is less solid than 0.91 sounds.
What could explain it away: these words are four times as common at line ends as elsewhere here (36 of 457 line-end words against 44 of 2,347 others), and a plant that squeezes the text into a narrow column makes more line ends. I checked that: 15r, 15v and 17v are also narrow columns and are low (1.1, 0, 2.2), so layout alone does not do it. Sitting or sheet is the plain explanation. This overlaps lead 2: its odd first-run pages (24r, 52v, 54r, 54v) are on the same leaves.
Test: one fixed measure, shuffle whole sheets across all style A plant pages. [Cut before publishing: a sentence about held-back leaves.]

**14. Short closing lines use rare words, as labels do.**
What: nine short lines set to the right or centred close a paragraph (four on 1r, one each on 9r, 16r, 22v, 24r, 25r). Of their 19 words, 8 occur only once in the open book (42 in 100). In ordinary lines of this section it is 561 of 3,279 (17 in 100).
How surprising: about 3 would be expected, 8 seen; roughly a 1 in 100 event by a plain count. Small numbers.
What could explain it away: outside writers already call these "titles", so the observation is not new; the rare-word count may be. The last word of any paragraph might be rarer anyway. Three of the closing lines are made wholly of once-only words (16r, 22v, 1r's first).
Test: compare with the last two words of ordinary paragraphs across the whole book, same count, pass mark fixed first.

**15. A paragraph that does not start with a tall sign is usually not set apart on the page.**
What: 71 of 76 paragraphs on the plant pages here start with one of the four tall signs (well known outside). Of the five that do not (10r, 10v, 13r, 14r, 23r, each the second paragraph), four follow straight on with no gap and no larger first sign in the photograph (10r, 10v, 13r, 23r); only the short line before them suggests a break. On 1r the two paragraphs without a tall first sign are exactly the two with a red ornate sign in the margin beside them.
How surprising: not very; it is a caution about the typed paragraph marks more than a pattern in the text.
What could explain it away: the typist marking a break at any short line.
Test: two blind counters mark paragraph breaks from the photographs alone; compare with the typed marks. This matters for lead 1, which leans on typed paragraph counts.

**16. A separate "g" stroke at line ends on leaf 23.**
What: the typed text has a free-standing or tacked-on "g" 9 times on 23r and 23v (7 of them at a line end), and words ending in "g" close 15 of 457 lines in the whole section. In the photograph these are end flourishes at the right margin.
How surprising: small. It is one more habit that keeps to one leaf (like lead 13).
What could explain it away: one typist's convention for a flourish.
Test: count line-end "g" by sheet over the book, alongside lead 13.

### 4. Corrections to the page descriptions

- 1r: the AI description says two red letters; there are three red signs (two left, one top right), as the catalogue says. Blocks are 5, 3, 10, 6 lines, each with a right-set closing word.
- 2r: "no labels" is wrong. One small word sits at the right edge beside a leaf tip. The typed text has a second label line there; I could not see it clearly.
- 3r: "three blocks of 9, 4 and 6 lines" should be four paragraphs of 10, 4, 3, 3.
- 3v: "three leaves each side" should be 2 on the left, 4 on the right.
- 5v: one catalogue says four flowers; I count five, as the AI description does.
- 9r: "about 12 lines" should be 9 lines plus a centred closing line.
- 10v: "one block of 7 lines" should be two paragraphs (3 and 4) with no gap.
- 11v: "no labels" misses two small marks in the left margin. The text is low on the page, beside the stem, not at the top.
- 14v: "seven heads" should be nine (three stalks of three), as voynich.nu says.
- 17r: "17 lines in four paragraphs" should be 12 lines in three.
- 22v: "eight leaves" should be six; "19 lines" should be 16 with the closing line.
- 24v: "about ten leaves": I count nine. Fairly sure, not certain.
- 16v and 24v have a gathering mark at the lower right. I also saw a similar small mark at the lower right of the 17v photograph, which the catalogues do not list. I am not sure what it is; it needs a second look.
- Several recto photographs show a second number at the far right edge. That is a later leaf showing behind, not a mark on the page.

### 5. Looked for and not seen

- Words written inside a drawing: none in the manuscript's script on any of the 38 plant pages.
- Labels tied to plant parts: none, apart from the one edge word on 2r.
- Number of paragraphs mirroring the number of flowers, heads or plants: no. For example 17r has 3 and 3, but 13v has 2 heads and 2 paragraphs while 23r has 2 plants and 3 paragraphs, 24r has 2 flowers and 1 paragraph, 2r has 3 heads and 2 paragraphs.
- Anything on one page pointing to another page: none.
- Signs of pages out of order: nothing firm. Leads 12 and 13 show sheets differing, which is not the same thing.
- A tie between a kind of drawing and a kind of word: none seen. The scaly heads (11r, 11v, 13v) and the red-and-white seed spikes (9r, 16r, 17v, 22r) do not share an obvious word habit; I did not count this again, the first whole-book look already did.
- Whole-page word likeness of recto with verso, or of facing pages: slightly above other page pairs (0.35 against 0.31), a gap that chance alone gives about 1 time in 15 to 18. Not enough to call.

### 6. Three things the next reader should watch for

1. Keep a per-page tally of words with "e" and words ending in "m", and note which sheet each page is on. Folio 25v onward brings the first style B pages, so see whether leads 12 and 13 are just early forms of the A and B split.
2. Every short closing line (right-set or centred) and whether its words turn up anywhere else. Also check each typed paragraph break against the photograph (lead 15).
3. Folio 25v's animal against lead 7, with this section's numbers in hand (face pages here were not high), and any plant standing on a ground strip, with its style.

AI wrote this, and no person has checked it.

## Pass 2: Plant pages, folios 25 verso to 57 recto

Reader: Claude (Fable 5.2). Everything below is an observation or a lead, not a finding. No word is given a meaning or a sound.

### 1. Coverage

- Photographs seen at full size: **40 of 40** (folios 25v to 57r as listed in `pass_2_files.txt`). None skipped.
- Text read: all of `pass_2_text.txt` (40 pages, about 3,750 words), line by line, beside each photograph.
- Also read: NOTES.md (every word), WHOLE-LOOK.md, the 40 AI descriptions and the outside catalogue entries for these pages.
- Quick checks run: 2 small programs, about 20 separate counts. Programs and numbers: `src/relay_pass2_checks.py`, `src/relay_pass2_checks2.py`, `results/relay_pass2_checks.json`, `results/relay_pass2_checks2.json` (voynich project folder). Most measures were chosen by earlier readers; the ones I chose after reading are marked.
- What this section holds: 23 pages in style A (all scribe 1) and 17 in style B (14 by scribe 2; three by scribe 5: 41r, 41v, 57r). A "sheet" below means one folded piece of parchment, which makes two leaves (four pages). Sheets fully open here: leaves 27 with 30, 28 with 29, 33 with 40, 34 with 39, 35 with 38, 52 with 53. The loader's sheet names are used (D3 is the third sheet of the fourth gathering, and so on).

### 1a. Fresh-eyes line for each photograph

Paragraph and line counts are from the typed text, checked against the photograph. (A) or (B) is the writing style; the scribe is 1 for A and 2 for B unless said.

- 25v (A): one star-burst plant of about 12 long leaves, no flower, hairy root. A small pen-drawn animal sits at the bottom right with its mouth on the tip of the lowest leaf; a green stroke runs from under it to the page edge. 1 paragraph, 7 lines, all above the plant, far from the animal. Nothing written by the animal.
- 26r (B): one plant, two stalks of blue buds, about 16 round leaves. 2 paragraphs (6 and 4 lines), each cut into three pieces by the two stalks.
- 26v (B): four comb-like leaf branches, about 15 blue-and-white heads. 1 paragraph, 9 full-width lines above the plant. Two dark smudges in the first line.
- 27r (A): two plants, a tall one and a small one at the lower right. 2 paragraphs (6 and 6 lines) split by the tall stem, plus one centred closing word under the second.
- 27v (A): five ray flowers with red centres, four small blue bud shapes. 1 paragraph, 8 lines; lines 4 to 7 are broken by the flowers. A small ring with a dot in the root.
- 28r (A): tall stem with three ribbed cob shapes, a whorl of 9 curly leaves, red root. 1 paragraph of 9 lines; every line carries on to the right of the stem. Holes at the lower left.
- 28v (A): ring of narrow leaves with an empty middle and a tiny scribble in it (not the manuscript's script, as far as I can tell). 3 paragraphs (3, 2, 3 lines); a two-word line set to the right closes the second.
- 29r (A): eight big leaves painted green, blue and grey-brown, a hairy cone with red tips. 2 paragraphs (4 and 5 lines), split by the cone.
- 29v (A): two horn-like leaves, six green buds and a blue top flower. 3 paragraphs (4, 5, 3 lines); the third follows the second with no gap.
- 30r (A): curved stem with a string of about 10 blue buds. 2 paragraphs (7 and 6 lines): one at the top, one lower left. The second opens with a tall sign drawn large above the line.
- 30v (A): six brown leaves, about 30 small buds on curled branches. The stem stands on a wavy brown band that runs along the bottom of the page. 1 paragraph, 11 lines, getting shorter. The first sign is drawn very large.
- 33r (B): three green flower heads, about 14 leaves, two long roots that end in pen-drawn faces. 1 paragraph, 7 full-width lines above the plant.
- 33v (B): two huge tilted flower heads and a third small one, six star leaves, three root knobs with pegs. 2 paragraphs (6 and 5 lines), each cut into three columns by a flower and the stems.
- 34r (B): three spiky flower heads (one drooping), 8 fan leaves, a hole in the parchment drawn into the root. 2 paragraphs (9 and 6 lines): one at the top between the flowers, one low down either side of the stem.
- 34v (B): about 28 round cups on four branches, three scaly buds, a root like two four-legged animals back to back, with the same hole in it. 2 paragraphs (5 and 6 lines), full width, above the plant.
- 35r (A): big brown bowl-shaped leaf mass, one blue flower. 2 paragraphs (8 and 7 lines) in a left column. The first opens under a large ruled bracket.
- 35v (A): tree-like plant, about 17 berry clusters, a root on the left with an animal-like head end. 1 paragraph of 21 short lines in a narrow left column.
- 37r (A): about 20 hanging leaves, 7 berry heads (I am not sure; the AI description says 6). 3 paragraphs (3, 4, 4 lines) on the left; a few line ends carry on to the right of the berry heads.
- 37v (A): 12 leaves, alternately green and unpainted, 3 blue buds, a thick forked root with a ring collar. 3 paragraphs (7, 6, 10 lines) in a left column.
- 38r (A): one huge toothed leaf with 5 white comma marks; a tear in it. 1 paragraph of 6 lines, low on the page, split by the stem. The page is cut narrow.
- 38v (A): big scaly head of three-colour leaves, one blue flower. 1 paragraph of 8 lines, low on the page, split by the stem.
- 39r (B): 9 small plants in a row on a flat oval platform with roots hanging under it; one has a blue flower. 3 paragraphs (5, 4, 6 lines) across the top, plus a centred closing line of 5 words.
- 39v (B): 10 notched leaves, two bunches of small blue flowers. 2 paragraphs: 6 full-width lines at the top, 8 lines low down either side of the root top.
- 40r (B): one blue flower on a long bulb, 7 fan leaves, long thin roots. 2 paragraphs (7 and 4 lines), each split by the bulb.
- 40v (B): two plants; the right one has a huge round flower on a red cone. 2 paragraphs (12 and 6 lines) in a left column, the second with short pieces to the right of the cone, plus a centred closing line of 4 words. Gathering mark at the lower right.
- 41r (B, scribe 5): 14 frilled leaves in pairs, a pale cone at the top. 2 paragraphs (5 and 6 lines): one at the top split by the cone, one at the bottom split by the root. The writing is smaller and fainter than on the scribe 2 pages.
- 41v (B, scribe 5): two beet-like roots, 7 cut leaves, a dome of about 100 tiny blue buds. One word stands alone at the left above the text (typed as a label). 1 paragraph of 7 lines, low on the page, split by the roots.
- 43r (B): 9 stalks in a row on one long ground strip, leaves joined in a band, about 9 flowers, a heavy mass of roots. 3 paragraphs (6, 3, 5 lines) across the top.
- 43v (B): two plants; the left one stands on a snake-like coiled root with an eye. 3 paragraphs (5, 4, 7 lines) across the top; the last two lines start further right to clear the left plant.
- 52r (A): a large plant and a small one joined by a straight brown root bar; the large root is a loop with three knobs that reads like a face. 1 paragraph, 8 lines, split by the flower.
- 52v (A): 9 curled prickly leaves on one stem, no flower. 2 paragraphs (6 and 8 lines) in a left column.
- 53r (A): 11 small flowers and one large one, each with a face-like dotted centre; 8 spiky leaves in three colours; a blocky root. 1 paragraph of 9 lines, low on the left, with 4 pieces right of the stem.
- 53v (A): four pairs of crossed leaves, three red-edged flowers. 1 paragraph of 13 lines in a left column.
- 54r (A): two scaly buds, about 25 hairy leaves, feather-like roots. 2 paragraphs (5 and 7 lines): one at the top split by a bud, one low down split by the stem.
- 54v (A): 12 leaves on a red stem that arches over into a string of about 27 blue buds (not sure of the count); a chain of five root lumps. 1 paragraph of 16 lines in a left column.
- 55r (B): three stems from a bowl-shaped root, each ending in a red bulb and a flower. 2 paragraphs (6 and 7 lines), full width, above the plant. Faint orange under-drawing behind the left bulb.
- 55v (B): one huge folded leaf mass, a dome of about 40 small buds, a sprawling root with an eye-like dot on a hump at the right. 2 paragraphs (6 and 6 lines): one at the top split by the dome, one low down split by the stem.
- 56r (A): spiral tendril with about 20 blue points, two blue flowers, braided stem base. 2 paragraphs (8 and 11 lines) in a left column. The first opens under a large ruled bracket.
- 56v (A): three big feathery leaves, a drooping bud under a hairy arch. 2 paragraphs (6 and 10 lines) in a left column, one high and one low. Gathering mark at the lower right.
- 57r (B, scribe 5): about 12 cut leaves, 5 or 6 blue flowers; the top flower pushes into the text. 2 paragraphs (5 and 6 lines) at the top. Small faint writing, as on 41r.

On all 40 pages the writing goes round the drawing and never over it, as pass 1 found.

### 2. Verdict on every inherited lead

- **1 (stars and paragraphs on folios 108 and 111):** cannot tell from these pages. No pages checked.
- **2 (returning plants read like recipe pages):** supported here for the first-run half. The six words make 1.9 in 100 on my 23 style A pages. Pages against: 52v (5.1), 54r (5.5), 54v (7.5), the same exceptions the lead names. They sit on sheets G3 and G4, the same two sheets that are heavy in words ending in "m" (lead 13). So the exceptions look like a habit of two sheets. On style B, 26r is 8.9 and the rest are 0.7 to 3.8.
- **3 (folio 58):** cannot tell from these pages. No pages checked.
- **4 (bathing pages):** cannot tell from these pages. No pages checked.
- **5 (two kinds of style B plant page):** supported here, and it **follows the leaf and the sheet, not the scribe and not the drawing**. Share of the first family against the second, in 100 words, by sheet: D2 (26r, 26v) 11.5 against 4.3; F3 (43r, 43v) 7.6 against 4.3; E1 (33r, 33v, 40r, 40v) 3.3 against 14.2; G2 (55r, 55v) 1.9 against 14.2; E2 (34r, 34v, 39r, 39v) 6.0 against 10.8. All five sheets are scribe 2, so one scribe wrote both kinds. Recto and verso of a leaf agree: mixing the 14 pages at random gave so close a match 4 times in 100. Scribe 5 (41r, 41v) is of the first kind (13.9 against 3.6). Drawing: the two platform pages (39r, 43r) fall on opposite sides, and so do the pages with creature-like roots (33r, 55v against 43v). Pages against: 34v (10.3 against 6.8) on a sheet that otherwise leans the other way; 57r is low in both (3.4 and 1.1).
- **6 (labels start with one sign):** cannot tell. One label word here (41v) and it does not start with that sign.
- **7 (creature pages and the commonest word):** contradicted here. The two pages are still the top two of all open plant pages (25v 18.3, 37v 16.9). But the other side of each leaf, with no creature, is high too: 25r is 10.6 and 37r is 10.3 (both in the top ten). So it follows the leaf. Other pages with creature-like parts are not high: 35v 5.5, 52r 4.3, 55v 3.8, 33r 2.7, 34v 1.7, 43v 0.7, 53r 0.0. Style matters too: the word is 5.9 in 100 on style A here and 2.2 on style B. Pages against: 53r, 43v, 34v, 33r, 52r, 55v, 35v.
- **8 (folio 67r and twelve):** cannot tell from these pages. No pages checked.
- **9 (label words are rare and not reused beside them):** supported, on one case. The lone word on 41v occurs once in the open book and is not in the paragraph under it. It sits at the head of the text, not beside a plant part, so it may be a title and not a label. Pages against: none.
- **10 (no word on a jar):** cannot tell (no jars). Nothing in the manuscript's script is written inside a drawing on any of the 40 pages. The tiny scribble inside the leaf ring on 28v and two small marks between the berry heads on 37r are the nearest things.
- **11 (pages the story round could not fit; folio 25v):** cannot tell. What I saw on 25v: the animal is small, at the bottom right, mouth on a leaf tip; the text is one plain 7-line paragraph at the top with no label and no change of layout to mark the animal. The page's words are ordinary for its leaf (see lead 7).
- **12 (words with "e" go by gathering):** partly supported, with a change. Among style A pages the unit is the **sheet more than the gathering**: gatherings D, E and G average 19.6, 12.1 and 20.5, with wide overlap, but inside D the sheet of leaves 27 and 30 is 28.7 and the sheet of leaves 28 and 29 is 13.1, and leaf 37 is 5.8. Over all 13 open style A sheets with both leaves present, the two leaves of a sheet agree (correlation 0.76; random pairing of leaves gave so close a match 1 time in 1,000). Style and scribe also matter, strongly: style A 18.4, style B scribe 2 30.9, style B scribe 5 62.8. Inside style B scribe 2 it again goes by leaf (55 on leaf 26, 44 on leaf 43, 17 to 24 on leaves 33, 40, 55), and there it is the same thing as lead 5, since the first family's words all contain "e". Drawing: I saw no link. Pages against: single pages swing a lot inside a leaf (30r 46.5, 30v 28.6; 52r 10.1, 52v 29.5), and across 12 full sheets recto and verso of one leaf are no closer than other pairs on the sheet.
- **13 (words ending in "m" come in whole sheets):** supported in style A, and it is **sheet, not style, scribe or drawing**. Style A here: sheets G3 (54r 10.0, 54v 11.8) and G4 (52r 14.5, 53v 8.2) are high; the other 19 style A pages are 0 to 2.6. Style B is evenly middling (2.4 to 6.1 on 12 of 14 scribe 2 pages), so the feature is not an A-or-B mark. The whole-book list of high pages is unchanged: nine pages, all style A scribe 1, on four sheets. Pages against: 52v (2.6) and 53r (1.6) are low on a high sheet. Layout: pages with a narrow left column are not higher (2.1 against 3.1 for other style A pages), so line ends do not explain it.
- **14 (short closing lines use rare words):** contradicted here. Four closing lines (27r, 28v, 39r, 40v), 12 words, 2 of them once-only (17 in 100). Ordinary lines here: 546 of 3,732 (15 in 100). The last two words of ordinary paragraphs: 29 of 145 (20 in 100). The closing line on 28v is two common words. Only 27r fits (one once-only word). Pages against: 28v, 39r, 40v.
- **15 (a paragraph with no tall first sign is usually not set apart):** contradicted here. Ten of 73 typed paragraphs do not start with a plain tall sign. Four of them do open with a tall sign in the photograph, drawn large or as a ruled bracket over the first word (30r second paragraph, 30v, 35r, 56r), so the typed word hides it. Of the other six, five are clearly set apart: 30r and 38v are the first paragraph on the page, 37v has a gap, 41r and 55v are separate lower blocks. Only 29v's third paragraph follows on with no gap. So the typed breaks held up on these pages.
- **16 (a separate "g" stroke at line ends on leaf 23):** cannot tell; weak here. Lines ending in a word with final "g": 5 of 282 on style A, 8 of 178 on style B scribe 2, 3 of 29 on scribe 5. No leaf has more than 3. Here it leans to style B, not to one leaf.
- **Unnumbered lead (ground strip only on style B):** partly contradicted. The two clear platforms are on style B (39r, 43r), and 55r has the bowl. But style A page 30v has a brown band along the bottom that the stem stands on, which I would count as a ground line; 52r has a straight root bar joining two plants. Pages against: 30v, perhaps 52r. Two blind counters are needed before any count.

### 3. New leads

**17. Style B plant pages come in two mixes that go by leaf (lead 5 sharpened).**
What: see the verdict on lead 5. The measure "second family minus first family" by leaf: leaf 26 minus 7, leaf 43 minus 3, leaf 34 about 0, leaf 40 plus 8, leaf 39 plus 9, leaf 55 plus 12, leaf 33 plus 14.
How surprising: recto and verso agree more than chance about 1 time in 25. Seven leaves only.
What could explain it away: one sitting per leaf; neighbouring pages sharing words. The families were chosen by the first reader after seeing the data. It is not scribe (all scribe 2) and I see nothing in the drawings that sorts the same way.
Test: fix the two families; score every style B page in the book; shuffle whole leaves. The other halves of these sheets (leaves 31, 46 and 50) are held back. [Wording changed before publishing.]

**18. The scribe 5 plant pages are heavy in words containing "eo".**
What: 41v 27.7 and 57r 29.9 in 100 words, 41r 7.2. The 14 scribe 2 pages run 0 to 12.9 (mean 4.3). The one other open scribe 5 plant page (66v) is 14.0.
How surprising: two of four pages far above every scribe 2 page. Leaves 41 and 57 are on different sheets in different gatherings, so sheet does not explain it.
What could explain it away: four pages; I chose the measure after reading 57r. Later style A pages elsewhere reach 37, so it is not a mark of this scribe alone.
Test: fixed measure over all pages by scribe, with a shuffle of leaves. The other half of leaf 41's sheet (leaf 48) is held back. [Wording changed before publishing.]

**19. In style A the plant often stands at the right with the text in a column down the left; in style B it almost never does.**
What: by my eye, 12 of 23 style A pages have that layout (29v, 30r, 30v, 35r, 35v, 37r, 37v, 52v, 53v, 54v, 56r, 56v) against 1 of 17 style B pages (40v). Style B plants are centred, with full-width text above or text split either side. Words per line follow: 5.7 on those 12 pages, 7.8 on other style A pages, 9.3 on style B.
How surprising: a plain count gives odds of about 1 in 400. But I sorted the pages myself after seeing them, and I knew the style.
What could explain it away: outside studies already sort the plants into two drawing groups, so this is probably a known difference in who drew, not in what the text says. It matters for our counts because any measure tied to line ends or line length will differ by style for layout reasons alone.
Test: two blind counters sort every plant page into "left column" or not, without the style; compare with style and scribe.

**20. Oversized first signs are only on style A pages here.**
What: the first sign of a paragraph is drawn very large, or as a ruled bracket over the first word, on 30r, 30v, 35r and 56r (and plainly large on 27r, 28r). None of the 17 style B pages has one. The typed text records three of them with special codes.
How surprising: small. Four to six pages of 23 against none of 17.
What could explain it away: one scribe's flourish. Leaves 30 and 35 and 56 are on three different sheets, so it is not one sheet.
Test: list every paragraph whose typed first word carries a special code and compare with scribe.

### 4. Corrections to the page descriptions

- 25v: the animal's mouth touches the tip of the lowest leaf, and a green stroke runs from under the animal to the page edge. The AI description has it "standing next to a green stroke".
- 26r: "five and four lines" should be 6 and 4.
- 27v: "two small blue buds" should be four small blue bud shapes in two pairs.
- 28r: "two blocks, seven and eight lines" should be one paragraph of 9 lines split by the stem.
- 28v: "one block of eight lines" should be three paragraphs (3, 2 with a right-set closing line, 3).
- 29v: "two blocks of 4 and 11" should be three paragraphs of 4, 5 and 3.
- 30v: "about thirteen lines" should be 11. The "ground line" is a painted brown band; the catalogue calls it a root.
- 33r: "about six lines" should be 7, as the catalogue says.
- 33v: "three loose columns of about ten lines" should be two paragraphs (6 and 5 lines), each cut into three by the flower and stems.
- 34r: "four stalks end in flower heads" should be three, as the catalogue says.
- 35v: "about twenty-two lines" should be 21.
- 37r: "two blocks of 3 and 11 with a label-like group" should be three paragraphs of 3, 4 and 4; the pieces at the right are line ends, not labels. I count 7 berry heads, not 6 (not certain).
- 37v: "about 28 lines" should be 23 in three paragraphs. The catalogue's "human-shaped root": I see a forked root with a collar and no face, and would not list it as creature-like with any confidence.
- 38r: "two small blocks of seven lines" should be one paragraph of 6 lines split by the stem.
- 39r: "about ten plants" and "about fourteen lines": I count 9 plants and 15 lines plus the centred line.
- 40r: "nine lines and nine lines" should be paragraphs of 7 and 4 lines, each split by the bulb.
- 40v: "sixteen lines and a column of six" should be paragraphs of 12 and 6 lines plus a centred closing line; the short pieces by the cone are the ends of the second paragraph's lines.
- 41v: "no labels" misses the one separate word above the text, which the same description mentions.
- 43r: paragraphs are 6, 3 and 5 lines, not 5, 3 and 5. Nine stalks.
- 43v: "about ten lines" should be 16 lines in three paragraphs.
- 52v: nine curled leaves in all.
- 53r: 11 small flowers and one large.
- 54v: "about eighteen lines" should be 16.
- 55r: "about eleven lines in one block" should be 13 lines in two paragraphs.
- 56r: "one block of about twenty lines" should be two paragraphs (8 and 11).
- 56v: "five and nine lines" should be 6 and 10.
- 57r: "about eight lines in one block" should be 11 lines in two paragraphs.
- Not in the descriptions: pen faces in the two root ends of 33r (the description has them); an eye on the snake-like root of 43v; an eye-like dot on the root of 55v; face-like centres in the flowers of 53r; an animal-like head on the left root of 35v.

### 5. Looked for and not seen

- Words inside a drawing, or labels tied to a plant part: none on 40 pages.
- Number of paragraphs mirroring the number of plants or flowers: no. Two-plant pages have 2, 2, 3 and 1 paragraphs (27r, 40v, 43v, 52r). Three-flower pages have 1, 2, 2, 1 and 2 (33r, 33v, 34r, 53v, 55r).
- A word habit that goes with a kind of drawing (platform, creature-like root, scaly head, two plants): none. Each kind is split across the word mixes in leads 5, 7, 12 and 13.
- Words ending in "m" going with one side of the sheet (the side that lay face up when the scribe wrote): I looked because 52r and 53v, both high, are on the same side of their sheet. Over 12 full style A sheets it does not hold: pages on the same side differ by 1.8 on average, pages of the same leaf by 2.0, other pairs by 1.9.
- Anything on one page pointing to another: none. The catalogue notes that 30r and 30v look like small drawings on later leaves; I did not open those.
- Signs of pages out of order: nothing firm in the pictures. The word mixes change at sheet edges (D2 against its style A neighbours; E1 and E2 against E3 and E4), which is the known A and B interleaving.
- Anything special in the text of 25v to go with the animal: no.

### 6. Three things the next reader should watch for

1. Keep sorting every measure four ways: sheet, scribe, style, kind of drawing. On these pages leads 5, 7, 12 and 13 all came out as leaf or sheet; none came out as drawing. If a later section has many sheets by one scribe in one style, test whether "sheet" still wins there.
2. Write down the page layout (plant at the right with a left column, plant centred, text low on the page) before reading the words, since line length differs by layout and style (lead 19).
3. Count ground strips and creature-like parts page by page with the style beside them (30v goes against the ground-strip lead), and note any paragraph whose first sign is oversized or bracket-shaped (lead 20), because the typed text hides those.

AI wrote this, and no person has checked it.

## Pass 3: Round diagrams, sky and star pages, folios 57 verso to 73

Reader: Claude (Fable 5.2). Everything below is an observation or a lead, not a finding. No word is given a meaning or a sound. This pass does not say whether the wheels show moon phases or a calendar; it only lists counts.

### 1. Coverage

- Photographs seen at full size: **16 of 16** (`pass_3_files.txt`). None skipped. For counting I also made enlarged cut-outs and "unrolled" strips of 11 wheels (the ring is straightened into a band so things can be counted left to right). They are in `results/relay/scratch_3` with the three small programs that made them.
- Text read: all of `pass_3_text.txt` (25 typed pages, about 3,500 words).
- **Typed pages with no photograph in my list:** 70r1, 70r2 and 71v. I read their text but did not see them. Every count for them below is from the typed text only.
- Also read: NOTES.md (every word), WHOLE-LOOK.md, the 16 AI descriptions and the outside catalogue entries.
- Quick checks run: 2 small programs, about 30 separate counts. `src/relay_pass3_checks.py`, `src/relay_pass3_checks2.py`, `results/relay_pass3_checks.json`, `results/relay_pass3_checks2.json` (voynich project folder). Most measures came from earlier readers; the ones I chose after reading are marked "my pick".
- What the section holds, by the loader: leaf 57 verso (scribe 1, no style given); leaf 58 (style A, scribe 3); leaf 65 (scribe 3, no style); leaf 66 (style B, scribe 5); all wheels and zodiac pages on leaves 67 to 73 (scribe 4, no style given). Leaves 57 and 66 are one sheet (H1). Leaves 58 and 65 are one sheet (H2).

### 1a. Fresh-eyes line for each photograph

- 57v: one wheel, brown ink only. Four bands of writing. At the centre a cloud-like shape with 8 lobes and a ring-and-dot middle, and 4 half-figures around it (one seen from behind). About 8 short words fan out between the figures. A hook-shaped mark sits alone at the lower right of the page.
- 58r: writing only, 3 paragraphs (15, 10 and 16 lines). A star in the left margin at the start of each. A thin line runs from the first star to the first sign of paragraph 1. The first three lines of paragraph 1 are set in to the right. Stretched tall signs with long bars sit over the first lines of paragraphs 2 and 3.
- 58v: writing only, 4 paragraphs (21 lines plus a centred three-word closing line, then 6, 5 and 6). One star at the top left, with a line trailing down to the first sign.
- 65r: one plant fills the page: about 15 toothed leaves, about 20 star-shaped flowers, a red-brown root that branches into a chain of about 10 bulbs. One three-word label left of the stem base. No other text.
- 65v: one plant, about 35 round green heads and one blue flower at the top. 2 paragraphs of 3 lines, low on the page, each split by the stem. (The column of words at the right edge of the photograph is the next page showing.)
- 66r: text page. Far left: a column of 15 single words, about one every two lines. Next to it: a column of 34 single signs, about one per line of text. Then 5 paragraphs (7, 6, 4, 3 and 12 lines). Bottom left: a small figure lying on its back with knees raised, two round things, a small pot, a line of three words in the manuscript's script above the figure, and three short words in ordinary letters beside the round things.
- 66v: text first (3 paragraphs: 5, 3 and 5 full-width lines), plant below with three fans of striped leaves and two small blue flowers. Gathering mark at the lower right. Faint sketch lines at the lower left.
- 67r (two wheels). Left (67r1): four lines of text, then a wheel with a face in a crescent, a blue-and-red star, a ring of petals full of tiny stars, a ring of wedges holding a word or stars in turn, and three rings of writing. Right (67r2): outer band of tick marks, 12 red words, 12 wedges of writing, 12 moon faces each with a word, a small star at the centre with 8 words around it, and three lines below (the middle one red).
- 67v (two panels). Right (67v1): a face with wavy rays, 17 spokes of writing with stars between them, a rim of boxed words. Left (67v2): a green-cornered square with a swirl, 8 arms with writing, groups of small faces in the four corners (one corner is a painted disc in green, blue and red), a two-line text on each of the four sides.
- 68r (three panels). 68r1: 29 stars each with a word, a face at the top and a face in a crescent at the bottom. 68r2: about 59 stars, 24 with a word, a face at the top and at the bottom. 68r3: a face at the centre, 8 sectors divided by spokes of writing, crowded with stars and nearly empty in turn; one sector holds a tight cluster of 7 tiny stars on a curved line.
- 68v (three panels). 68v3 (left): four lines of text; a circle split in three at the centre, a wide scalloped band with blue dots and stars, four curved bands of writing sweeping outward. 68v2 (middle): five lines of text; a blue flower, 8 spokes, sectors crowded with stars and holding one star in turn. 68v1 (right): a face, a blue star of points, starry petals, a ring of wedges holding words or stars in turn, two rings of writing.
- 70v, fish page (70v2): two fish at the centre with two stars; a band of tick marks; an inner ring of 10 figures and an outer ring of 19, nearly all in tubs, each with a star and a word.
- 70v, dark goat page (70v1): goat-like animal at a bush; inner ring of 5 figures, outer ring of 10, all in tubs, each with a star and a word. Gathering mark at the lower right.
- 71r: pale goat-like animal; inner ring of 5 and outer ring of 10 clothed figures in tubs, each with a star and a word. Three rings of writing.
- 73r: small animal with a curled tail under a large star; 4 figures above the wheel, an outer ring of 16 and an inner ring of 10. No tubs. Drawn in thin brown line.
- 73v: man with a crossbow at the centre; 4 figures above the wheel, outer ring of 16, inner ring of 10. No tubs. An ink blot and a curved mark at the upper left.

On every wheel the writing is fitted inside drawn bands, wedges and circles, so the frame was drawn first. Unlike the plant pages, a lot of writing here sits inside the drawing.

### 1b. Counts for every wheel, with my confidence

"High" means the things are clear and separate in an enlarged or unrolled view, and my count agrees with the number of typed labels or with a catalogue. "Medium" means one clean count with nothing to check it against. "Low" means the drawing is too faint or crowded.

| Page | What I counted | Confidence | AI description said | Catalogues say |
|---|---|---|---|---|
| 57v | 4 bands of writing; 4 figures; 8 lobes on the centre shape; band 2 is one string of 17 single signs written 4 times (68 signs, from the typed text) | high | "four or five" bands | four rings, four figures; one writer counts 17 per set |
| 67r1 | **12** blue points, 12 red rays, 12 starry petals; 24 wedges (12 with a word, 12 with stars); 21 stars in those wedges (1,1, then 2 each, last one 1); 3 rings of writing; 1 face | high (stars: medium) | about 16 points, about 16 wedges, 2 rings | twelve-point star |
| 67r2 | **12** moon faces (6 painted dark red, 6 pale, not in strict turn); **12** wedges; 12 red outer words; centre star of 8 rays; tick band: see below | high (rays: medium) | about 10 wedges, about 14 moons, nine-point star | twelve segments; one says eight-ray star |
| 67v1 | 17 spokes of writing, so 17 star fields; 39 stars (3 green); 12 boxed words on the rim; wavy rays not counted | high for 17 and 12; medium for 39 | about 40 stars, about 20 boxes | 17 segments; one says 39 stars and 18 rays |
| 67v2 | 8 arms (4 straight, 4 slanted); 4 corner groups with 3, 4, 4 and 4 faces (15); 4 side texts | high | "three-line block at top" | four corner faces, seven-arm swirl |
| 68r1 | **29** stars, 29 words; 2 faces; about 10 stars have a dot or ring at the centre | high | about 30 | 29 |
| 68r2 | 24 stars with a word; about 35 without; about 59 in all; 2 faces | 24 high; 35 give or take 2 | about 60 | about 25 labelled |
| 68r3 | 8 sectors; crowded ones hold 16, 18, 14, 11 stars (59, give or take 3); thin ones hold 2, 3, 4, and 1 plus the cluster of 7 tiny stars; 1 face | sectors high; stars medium | about 7 wedges, "a tiny plant" | eight sectors, seven-star cluster |
| 68v1 | 16 blue points; 16 wedges (8 with words, 8 with stars); about 55 stars; 2 rings of writing | 16 medium; stars low | about 16 points, about 20 wedges | sixteen blades |
| 68v2 | 8 petals; 8 spokes; crowded sectors hold 9, 8, 9, 9 stars; the other four hold 1 each; 39 stars in all (about 6 greenish) | petals and spokes high; stars medium | 7 petals, about 12 spokes, about 50 stars | eight petals |
| 68v3 | 4 curved bands of writing; 4 groups of about 5 stars (about 20); centre circle in 3 parts | medium; stars low | about 7 arms | eight spiral arms |
| 70v2 fish | 19 outer and 10 inner figures: **29**; 29 stars held, 2 more at the centre | high | "most" | 29 |
| 70v1 dark goat | 10 outer, 5 inner: 15 | high | not counted | 15 |
| 71r | 10 outer, 5 inner: 15 | high | "about ten" in each ring | 15 |
| 73r | 4 above, 16 outer, 10 inner: **30** | outer high; inner medium | "three rings", four above | 30 |
| 73v | 4 above, 16 outer, 10 inner: **30** | high | "three rings", about five above | 30 |

Folio 67 recto, which matters most: on both wheels I get **twelve**, in agreement with the catalogues and with the earlier picture checker, and against our AI description. Three separate things come in twelves on the left wheel and three on the right.

Tick marks on 67r2: I could not count them firmly at this photograph size. What I can say: the band is made of separate groups. Short groups have 2 to 4 upright strokes with a cross-stroke at each end, often followed by a small column of 3 or 4 dots. Long groups have roughly 10 to 16 strokes drawn in two rows. Long groups are mostly on the top and right, short ones on the bottom and left. Plain or yellow-painted gaps lie between groups. I would guess 30 to 40 groups in all (low confidence). The fish page also has a band of grouped ticks, which I did not count.

### 1c. Counts set beside the text layout

| Page | Drawn things | Typed labels or text pieces | Equal? |
|---|---|---|---|
| 57v | 4 figures, 8 lobes | 8 short centre words; 4 bands of writing | 8 and 8; 4 and 4 |
| 67r1 | 12 word wedges | 12 wedge labels (7 of one word, 5 of two) | yes |
| 67r2 | 12 moons; 12 wedges; 8 rays | 12 moon labels; 12 small wedge paragraphs (2 to 4 short lines each) and 12 red outer labels; 8 centre words; 7 wedges carry one extra word | yes, four times over |
| 67v1 | 17 spokes; 39 stars | 17 spoke texts (2 to 5 words); 12 rim words | spokes yes; **12 rim words do not match 17 fields** |
| 67v2 | 8 arms; 4 corner groups; 4 sides | 8 arm texts; 4 corner labels; 4 two-line texts | yes |
| 68r1 | 29 stars | 29 one-word labels | yes |
| 68r2 | about 59 stars | 24 labels | **no: only the larger stars have a word** |
| 68r3 | 8 sectors; 10 lone stars and a cluster | 8 spoke texts of 5 or 6 words; 12 labels | sectors yes; labels about one per lone star |
| 68v1 | 8 word wedges | 8 wedge labels (1 to 3 words) | yes |
| 68v2 | 4 thin sectors | 12 two-word pieces, three in each thin sector | 3 per sector |
| 68v3 | 4 bands | 8 lines of writing (two per band, as far as I can tell) | 2 per band |
| 70v2 | 29 figures | 29 labels plus one by the centre star | yes |
| 70v1, 71r | 15 figures each | 15 labels each (10 and 5) | yes |
| 71v (text only) | not seen | 15 labels (10 and 5) | cannot tell |
| 73r, 73v | 30 figures each | 30 labels each (4, 16, 10) | yes |

So on these pages the number of labels nearly always equals the number of drawn things, ring by ring. That is very unlike the plant pages, where passes 1 and 2 found no such match.

### 1d. Which counts would fit a calendar reading, and which would not

For a later test that fixes its list in advance (7, 12, 19, 28, 29, 30, 365). I only sort the numbers; I do not judge the reading.

| Page | Counts that are on the list | Counts that are not |
|---|---|---|
| 57v | none | 4, 8, 17, 68 |
| 58r | 7 (points of one star) | 6 and 8 (points of the other two) |
| 67r1 | 12 (three times) | 24, 21, 3 |
| 67r2 | 12 (four times) | 8; the 6 dark and 6 pale split |
| 67v1 | 12 (rim words) | 17, 39 |
| 67v2 | none | 8, 4, 15 |
| 68r1 | 29 | 2 |
| 68r2 | none firmly | 24, about 35, about 59 |
| 68r3 | 7 (the cluster) | 8, and the star counts 16, 18, 14, 11 |
| 68v1 | none | 16, 8, about 55 |
| 68v2 | 12 (label pieces) | 8, 39, 9 |
| 68v3 | none | 4, 8, about 20 |
| 70v2 | 29 (total), 19 (outer ring) | 10 |
| 70v1, 71r | none | 15, 10, 5 |
| 73r, 73v | 30 | 16, 10, 4 |

Nothing in this section gives 28 or 365. A warning for whoever designs the test: 24, 15 and 59 are easy to turn into list numbers by doubling or adding, so decide before looking whether sums and multiples count. My star totals carry errors of 1 to 3, so do not test them as exact numbers.

### 2. Verdict on every inherited lead

- **1 (stars and paragraphs on folios 108 and 111):** cannot tell from these pages. A side note from leaf 58, the only starred leaf here: 58r has 3 stars and 3 paragraphs, one star at the head of each. Against the usual match: 58v has 1 star and 4 paragraphs.
- **2 (returning plants read like recipe pages):** cannot tell. The six words make 2.3 in 100 on leaf 58 and 0 to 4.8 on the wheels. No pages checked for the lead itself.
- **3 (folios 58r and 58v do not match their label):** partly supported, partly contradicted. Against the lead: words containing "ed" (my pick; 12 to 23 in 100 on style B plant pages and starred pages, under 1 on style A plant pages) are 0.5 and 1.3 in 100 on 58r and 58v, and words containing "e" are 21 and 24, both squarely style A. So the style A label holds on those two marks. For the lead: the commonest word is scarce (0.8 and 1.6, below every style A sample), the second word family is high (7.4 and 8.5, like style B), and whole-page likeness is highest to style B plant pages (0.53), then starred pages (0.47), recipe pages (0.45), style A plant pages (0.39), bathing (0.31), with all pools cut to the same length. See new lead 22 for what marks the leaf out.
- **4 (bathing pages):** cannot tell. No pages checked.
- **5 (two kinds of style B plant page):** cannot tell. Two style B pages here, both scribe 5. 66r leans to the first family (6.8 against 2.0, like scribe 5's leaf 41); 66v does not (2.6 against 4.4, on 114 words). Against "it goes by leaf": 66r and 66v.
- **6 (labels start with one sign):** supported here. Of 378 label words in this section, 50 in 100 start with that sign; paragraphs in the whole book, 21. Against: the 15 column words on 66r (none), and the plain labels on 67r2 and 67v1 (18 of 63, where "y" starts 12).
- **7 (creature pages and the commonest word):** contradicted, on one page. 66r, with its lying figure, has the word at 2.4 in 100, ordinary for style B.
- **8 (folio 67r and twelve):** supported here. I count 12 points, 12 rays, 12 petals and 12 word wedges on the left wheel, and 12 moons, 12 wedges and 12 outer words on the right. The typed text has 12 labels for each. The AI description's 16, 10 and 14 are wrong. Against: the right wheel's centre star has 8 rays, and the tick band is not counted.
- **9 (label words are rare and not reused beside them):** supported in the main. Once-only words are 35 in 100 of zodiac labels (56 of 160) and 41 in 100 of star labels (35 of 86). Labels that are also in the other text of their page: none of 25 on 68r2, none of 16 on 67v1, 1 of 29 on 68r1. Against: 70v2 (7 of 33) and 71v (4 of 20), though those are short common words. Also against "each label names one thing": some zodiac labels are used on several pages and twice on one page ("otaly" on 70v1, 70v2 and twice on 73r; "otal", "oky", "okeody", "otedy", "okeos" on two to four pages each).
- **10 (no word on a jar):** cannot tell from one small pot. The pot on 66r has nothing written in it; the three words in ordinary letters sit beside the round things next to it. But the wider habit "writing stays outside the drawing" fails on the wheels: words sit inside the face circle on 68r1, inside every wedge, and inside the centre circles.
- **11 (pages the story round could not fit; folio 66r):** cannot tell, but here is what is there. The figure is small, at the bottom left, lying on its back with knees raised, head to the right, one arm across the body and one hanging. Left of it: two round things (one with dots like a face), a small straight-sided pot, three short words in ordinary letters, and a small mark above. Above the figure is one line of three words in the manuscript's script. **That line is not in the typed text I was given**, so no count has ever included it. The main text has no change of layout near the figure. The page's oddness is elsewhere: the two margin columns (new lead 21).
- **12 (words with "e" go by gathering or sheet):** contradicted here as "sheet". Sheet H2: leaf 58 is 21 to 24 in 100, its other half 65v is 47 (45 words). On the fold-out leaf 67, the two wheels side by side differ two-fold (67r1 48, 67r2 23), and each matches the page on its own back (67v1 56, 67v2 24). So it goes with the kind of text more than the sheet: short wedge and label text is low, ring text is high. Even so, the plain paragraph lines differ a little (21 of 41 against 12 of 36). Supported in one place: sheet H1 (57r, 66r, 66v) is 43 to 61 throughout, all scribe 5.
- **13 (words ending in "m" come in whole sheets):** supported, with a new case outside scribe 1. 58r is 7.7 in 100 (above every length-matched sample from any section; 12 of its 41 lines end in such a word), 58v is 4.5, and the one label on 65r, the other half of the same sheet, is three words all ending in "m". Against: 65v (1 of 45 words). 67v2 is also high (8 of 62 words).
- **14 (short closing lines use rare words):** cannot tell. Four short closing lines here (58v, 66r, 68r1, 68v3): 3 once-only words of 11.
- **15 (a paragraph with no tall first sign is usually not set apart):** contradicted here. 18 of 41 typed paragraphs do not start with a tall sign. Eleven of them are the wedge paragraphs on 67r2, each alone in its own wedge, so as set apart as text can be. On the plain text pages (58r, 58v, 66r) all 12 paragraphs start with a tall sign. Tall first signs look like a habit of full-width text, not of every text unit.
- **16 (a separate "g" stroke at line ends on leaf 23):** cannot tell for the leaf; supported in spirit. Words ending in "g" are 5 of 255 on spokes and 5 of 378 in labels here, against 81 of 27,455 in paragraphs book-wide. So the stroke turns up where a short piece of writing ends.
- **17 (style B plant pages come in two mixes by leaf):** cannot tell; see lead 5.
- **18 (scribe 5 pages heavy in "eo"):** partly contradicted as a mark of that scribe. 66r and 66v (scribe 5) are 16 and 14 in 100, but scribe 4's ring text is 18 on average and 68r2 and 71r reach 30 to 32. Pages against: 68r2, 71r, 70v1, 70r1.
- **19 (style A plant at the right with a left column; style B centred):** supported on the little there is. 66v (style B) has a centred plant with full-width text above. 65v (no style given) is centred with text split low on both sides. No pages against.
- **20 (oversized first signs only on style A):** cannot tell; weakly against. 58r (style A) has stretched tall signs over paragraphs 2 and 3. But on 66r (style B) the first sign of paragraphs 1, 3 and 5 also stands large above the line.
- **Unnumbered lead (ground strip only on style B):** cannot tell. No plant here stands on a ground strip (65r, 65v, 66v). The animals on 70v1 and 71r stand on a painted wavy strip, but they are not plants.

### 3. New leads

**21. Two rare signs occur only on 57v and 66r, which are the two halves of one sheet.**
What: band 2 on 57v is a string of 17 single signs written four times. The column on 66r is 34 single signs. Two of the typist's rare-sign codes (E0A9 and E0AC) occur on these two pages and nowhere else in the open book. The sign typed "x" is also concentrated there (7 and 5 times; 9 on the big fold-out; 1 or 2 on ten other pages).
How surprising: fairly. Two pages of 171, and they are one sheet (H1), facing the same way when the sheet is laid flat.
What could explain it away: these are the only two pages with long runs of single signs, so the typist had to code odd shapes there and may have reused a code for shapes that only look alike. The loader gives the two pages different scribes (1 and 5), which I would check.
Also checked: the 66r column signs are not the first signs of the lines beside them (1 to 3 matches at any shift, 2.4 expected by chance). The 66r column does not repeat as the 57v string does.
Test: two blind lookers compare the rare shapes on the two photographs. Then test whether the 66r column, read in order, is drawn from the same 17 signs as the 57v string.

**22. Leaf 58 is marked out by words ending in "al" and "ar" (lead 3 sharpened).**
What (my pick, after reading): 29.9 and 28.8 in 100 words on 58r and 58v. Length-matched samples: style A plant pages 4 to 9, style B plant pages 12 to 18, starred pages 11 to 19, bathing 8 to 14, recipe pages 6 to 11. Nearest pages in this section: 71v 31, 70r2 29, 70v2 26, 66v 25.
How surprising: far outside every pool, on both sides of the leaf (753 words).
What could explain it away: one sheet, one sitting. I chose the measure after seeing the page. The wheel pages nearby are also high, so it may be a habit of this part of the book.
Why it matters: by "ed" words the leaf is style A, by overall likeness it sits with style B, and this ending explains much of the pull. Any A-or-B rule needs to say which marks it uses.
Test: fix the ending in advance, score every page, and place leaf 58 among pages of the same length.

**23. In the zodiac, leaf 73 differs from leaves 70 and 71 in words and in drawing together.**
What: words containing "ed" are 25 of 195 on 73r and 73v, and 8 of 407 on 70v1, 70v2, 71r and 71v. No label on leaves 70 and 71 has one (0 of 99); 10 of 61 labels on leaf 73 do. The drawings change too: leaves 70 and 71 have figures in tubs, many clothed and painted, 15 or 29 to a page; leaf 73 has bare figures with no tubs in thin line, 30 to a page, with 4 standing outside the wheel.
How surprising: the word gap is about six-fold. But it is two leaves against two.
What could explain it away: different sheets and sittings; perhaps different scribes, though the loader says scribe 4 for all.
Test: fix "ed" in advance and score every zodiac page in order. I make no forecast for pages I have not seen.

**24. Writing in rings is label-like at its word beginnings.**
What: words starting "ot" or "ok" are 24.6 in 100 in ring text here (1,477 words), 36.5 in labels, and 8.7 in ordinary paragraph lines on the same wheel pages (469 words). Book paragraphs: 11.2. The first word of a ring starts with "o" in 28 of 43 rings.
How surprising: ring text is nearly three times the paragraph rate on the same pages by the same scribe.
What could explain it away: lead 6 already covers labels; ring text may simply repeat label words. The paragraph sample is small.
Test: with label words removed from ring text, is the excess still there?

**25. The moon wheel (67r2) is heavy in words starting with "y".**
What: 36 of 190 words (19 in 100) against 5 in 100 in book paragraphs. Half of the 12 red outer labels begin "yk", and 4 of the 12 wedge paragraphs open with "y". 73v is the only other page here near it (18 of 99).
How surprising: moderate; one page, short texts.
What could explain it away: text that starts many short pieces has many first words, and first words have their own habits.
Test: compare first words of short pieces across all wheels.

**26. The same odd numbers come back on different wheels.**
What: 39 stars on both 67v1 and 68v2 (each count good to about 1). 17 on 57v (signs in the repeated string) and on 67v1 (spokes). 8 sectors or parts on 68r3, 68v2, 68v1 (8 and 8), 67v2 and the centre of 67r2. Two wheels alternate "crowded with stars" and "nearly empty" around 8 sectors (68r3, 68v2).
How surprising: I do not know. I noticed these after counting, and small numbers repeat by chance.
What could explain it away: a drawer's habit of halving a circle three times gives 8 and 16 with no meaning needed.
Test: two blind counters recount; then ask whether 17 and 39 occur more than a fixed list of neighbours (16, 18, 38, 40).

### 4. Corrections to the page descriptions

- 58r: star points are 6, 7 and 8 from top to bottom, as voynich.nu says, not 7, 8, 8. The lower two have a ring at the centre; the top one does not. Paragraphs are 15, 10 and 16 lines.
- 58v: the star has 6 points, not 7. Paragraphs are 21 lines plus a centred closing line, then 6, 5 and 6.
- 65v: two paragraphs of 3 lines, not "about five lines each". The "column of short lines down the right edge" and the "tiny jar" belong to 66r, showing beside it.
- 66r: 5 paragraphs, 32 lines. The margin has 15 words and 34 signs. The three words near the figure's round things are in ordinary letters, and there is a further line of three words in the manuscript's script above the figure.
- 66v: 13 lines in 3 paragraphs, not 12 in four.
- 67r: left wheel has 12 points (not 16), 24 wedges of which 12 hold a word, and 3 rings of writing (not 2). Right wheel has 12 wedges (not 10), 12 moons (not 14), and a centre star of 8 rays (not 9).
- 67v: the sun wheel has 39 stars and 12 boxed rim words (not 20 boxes), with 17 spokes. The left panel has a two-line text on each of its four sides, not one three-line block.
- 68r: left panel 29 stars. Right panel 8 sectors, not 7; the "tiny green plant" is a cluster of 7 tiny stars on a curved line.
- 68v: left panel has 4 curved bands, not 7 arms (one catalogue says 8). Middle panel has 8 petals and 8 spokes with 39 stars, not 7, 12 and 50. Right panel has 16 wedges, not 20.
- 71r: the rings hold 10 and 5 figures, not about ten each.
- 73r and 73v: two rings of figures plus 4 standing above, not three rings; 73v has 4 above, not 5.
- Writing in ordinary letters by a later hand (I only note where): on 66r beside the round things at the lower left; in the centre circle of 70v2 between the fish; under or on the animal in the centre of 70v1, 71r and 73r; near the archer's feet on 73v (I could see marks there but not clearly).

### 5. Looked for and not seen

- A count of 28 or 365 anywhere, or 19 other than the fish page's outer ring: no.
- Moons on 67r2 in a regular dark-pale order: no. The order round the wheel is dark, pale, dark, pale, pale, dark, dark, pale, dark, pale, dark, pale.
- The 12 rim words of 67v1 lining up with its 17 star fields: no.
- The 66r column signs matching the first sign of each line: no.
- A label used for the same position on two zodiac pages: I did not check positions, only that some labels recur.
- Anything in the text of 66r that marks the lying figure: no.
- Anything on one page pointing to another: only lead 21 (57v and 66r).
- Signs of pages out of order: nothing in the pictures. The two goat pages each have 15 figures where the fish page has 29 and leaf 73 has 30, which the catalogues already note.
- A star on leaf 58 for every paragraph: yes on 58r, no on 58v.

### 6. Three things the next reader should watch for

1. Words containing "ed" and words ending in "al" or "ar", page by page, with sheet and scribe beside them. In this section they sorted pages more sharply than the style A or B label did (leads 22 and 23).
2. Any place where the number of labels equals the number of drawn things, and any place where it clearly does not (as on 67v1 and 68r2). The bathing pages have labelled figures and pools; count both before reading the words.
3. Single signs standing alone, and the rare signs of lead 21, on any later page; also bands of grouped tick marks like those on 67r2 and the fish page, with a count of the strokes in each group if the photograph allows.

AI wrote this, and no person has checked it.

## Pass 4: Bathing pages, folios 75 to 84

Reader: Claude (Fable 5.2). Everything below is an observation or a lead, not a finding. No word is given a meaning or a sound. This pass does not say what the pictures show or whether they show a process; it only lists what is drawn, counts, and where the text sits.

### 1. Coverage

- Photographs seen at full size: **16 of 16** (`pass_4_files.txt`: folios 75r to 79v, 81r to 82v, 84r, 84v). None skipped. I also made 20 enlarged cut-outs for counting; they are in `results/relay/scratch_4` with the small program `crop.py` that made them. I looked at 14 of the 20.
- Text read: all of `pass_4_text.txt` (16 pages, about 5,400 paragraph words and 117 label words), beside each photograph.
- Folios 80 and 83 are held back. I did not open them and say nothing about them.
- Also read: NOTES.md (every word), WHOLE-LOOK.md, the 16 AI descriptions and the outside catalogue entries.
- Quick checks run: 3 small programs, about 45 separate counts and 3 shuffles. `src/relay_pass4_checks.py`, `src/relay_pass4_checks2.py`, `results/relay_pass4_checks.json`, `results/relay_pass4_checks2.json` (voynich project folder). The third was a short one-off that printed group averages of the same likeness measure; its numbers are quoted in lead 27.
- What the section holds: every page is style B, scribe 2. So style and scribe **cannot** explain any difference inside this section. A "sheet" is one folded piece of parchment, which makes two leaves (four pages). By the loader the sheets are: sheet 1 = leaves 75 and 84; sheet 2 = leaf 76 (its other leaf is held back); sheet 3 = leaves 77 and 82; sheet 4 = leaves 78 and 81; sheet 5 = leaf 79 (other leaf held back).

### 1a. Fresh-eyes line for each photograph

Paragraph and line counts are from the typed text, checked against the photograph. I wrote down the "kind of picture" for each page before running any word count.

- 75r (pool): a canopy at the top; a tall green strip with 5 figures one above the other; it opens into a green pool with 3 more (one lying back, one standing on the rim, one in a small tub at the pool's lower edge); a thin pipe runs to a second green pool at the lower right with 6 figures. 14 figures. Text: one 26-line paragraph split left and right of the strip, then two full-width paragraphs (5 and 15 lines). A separate block of 7 very short lines sits inside a blue bracket shape left of the strip.
- 75v (pool): a patterned tube comes down from the top right into a wide blue pond; under the pond hang **10 jar shapes, each with two words written inside it**; a thin line runs from each jar to the head of one of 10 women sitting in a long green trough. A pipe leads to a pale blue pool at the lower left crowded with 19 figures. Text: 11 lines at the top (split by the tube), 5 and 7 lines under the trough, 3 short lines left of the lower pool, 11 lines right of it. Six single signs stand at the right ends of the top lines. 7 short labels around the lower pool.
- 76r (text only): no drawing. 4 paragraphs (29, 5, 7, 6 lines). A large looped first sign. A column of 9 single signs in the left margin beside the first paragraph, one every two to four lines.
- 76v (chain): 5 figures. One stands in a tub at the top right holding up something that sprays dots off the edge of the page. Down the left margin, joined top to bottom: a tower of scales with a blue stream and a woman beside it holding a small sprig; a woman standing in the mouth of a tube holding a red bag-like thing; a woman with a wreath standing on a scaly coil; a figure lying head-down inside the scaly tube; then a scaly funnel that lets out two kinds of drops (small rings on the left, dashes on the right). 6 typed paragraphs (9, 6, 9, 9, 3, 5). No labels.
- 77r (single figures): an arched olive pipe across the top with 5 spouts under it and a figure at each end, each in a tall tub. Four spouts let something out (thin wavy strands, a blue stream, a red lump, a dotted spray); one lets out nothing. Down the left the first figure's tub drains to a woman in a bowl holding a curled pipe with spray heads, then to a woman in a tall tub with a blue blob, then to a scaly spout with drops. 4 figures. 3 paragraphs (16, 13, 11), one beside each of the three levels. 10 labels: 6 between the spouts, 4 by the figures.
- 77v (single figures): 7 figures in three rows. Top: three women joined by one pipe with two open stubs hanging from it. Middle: a woman in a bowl holding a pipe that sprays (left), a woman at a coiled tube that drops a stream (right). Bottom: a woman with a tall crown in a goblet (left), a woman in a green tub under a scaly waterfall (right). 3 paragraphs (10, 13, 14), one beside each row. 8 labels, **one of them written on the band of the middle-left bowl**.
- 78r (pool): two umbrella-like canopies in the top corners; 7 barrel sections threaded on twisted cords (4 on the left line, 1 on the right, 2 after the lines join); a green pool with 7 figures; a thin stream down to a second green pool with 8. 15 figures. 2 paragraphs (25, 16); the second starts level with the bottom of the first pool. 6 labels: 2 by the canopies, 2 by the last two barrels, 2 by the stream. None by a figure.
- 78v (pool): one long green tub, bent like a boot, with 9 women; a thin pipe comes in from the top left; a pale base with 7 blue arched openings; two pipe stubs leave at the right edge. 2 paragraphs (19 above, 13 below). No labels.
- 79r (chain): a chain down the left margin: a figure reaching up to a curled spray; a scaly cone; a figure standing over a dark blue basin with a hand on a pipe ring; two figures in two cups either side of a stream; two figures in one blue tub; a funnel; a green pool with a small figure holding a long pipe. 7 figures. 8 short paragraphs (6, 6, 8, 5, 5, 4, 4, 6). No labels.
- 79v (chain): a blue canopy over a figure in a tub who holds out a cross-shaped thing; a figure lying on a pipe bend holding a ring; a blue basin; a small figure on a pedestal bowl with a blue blob at her hand; pipe joints; a goblet shape with knobs; a green pool with a woman whose lower body is in a fish's mouth, and 4 animals in and round the pool. 4 figures. 7 paragraphs (9, 2, 11, 5, 5, 4, 6). No labels.
- 81r (pool): a green pool at the top with 7 women holding hands, a green pool at the bottom with 6; a blue pipe down the left joins them, and two more pipe lines come in from the left edge. 13 figures. 2 paragraphs (15, 16) in a column between the pools. No labels. The right edge of the text is ragged, as if it kept clear of something.
- 81v (pool): one large green pool with 16 women in two rows of 8; a green line comes in at the top left, a pipe leaves at the lower right. 2 paragraphs (9, 18) above it. One two-word label left of the pool.
- 82r (mixed): top: a figure in a tub at each corner, joined by thin arched pipes to a small pillar. Middle left: one woman in a blue cap, standing in a goblet with a heart-shaped foot, holding a ring on a pipe; **a word is written inside that pipe**. Middle right: a figure lying in a green-covered funnel bed, near a blue star. Bottom: a green pool with a wavy edge; 4 figures stand along its top edge (two in tubs) and 7 are in it; two tall spouts rise from it. 15 figures. 3 paragraphs (9, 8 plus one short line set to the right, 14). 12 labels at the bottom.
- 82v (mixed): 8 figures. Top: a woman in a red cap in a goblet drinking from or pouring a blue pipe; a woman sitting in a blue pond beside a rainbow-like arch; a woman in a basin. Middle: a woman under a green arch pipe (left), a woman in a basin with a clawed foot (right). Bottom: a green pool with 2 women at the left and 1 in a tub at the right holding a forked green pipe, and two rainbow arches **each with a word written under it**. 6 paragraphs (6, 4, 5, 8, 5, 6). 14 labels.
- 84r (pool): three pools joined by a blue pipe down the left. Top: a scaly roof with 7 hanging points, and under it a green trough with 12 women; a small blue pot at the left end. Middle: a green pool with 10; one bends over a blue ball, one over a red bucket, one holds a yellow thing. Bottom left: a pool washed pale blue, not green, with 11. 33 figures. Text in three blocks between the pools: 14 lines (typed as 4 paragraphs), 9 lines, then one long line and a 10-line block right of the bottom pool. 12 label words under the roof, one by the pot and one at the left margin.
- 84v (pool): a small canopy at the top right; two round pools washed blue, 7 figures in the upper and 8 in the lower; a thin pipe runs down past both. Text in a column on the left: a 2-line heading at the top right, then 3 paragraphs (4, 14, 21). At the right edge two stacks of single words: 4 beside the pipe above the lower pool, 6 below that pool (typed as paragraph text, not labels).

On every page the writing goes round the drawings. Unlike the plant pages, some writing here sits **inside** a drawn thing (75v jars, 77v bowl band, 82r pipe, 82v arches).

### 1b. Figure counts, with my confidence

"Holds" means a hand is on an object, a pipe end or a ring. "Headdress" means a clear crown, cap or veil, more than braided hair; I am not sure of these on the crowded pools and give them only where clear.

| Page | Figures | In a shared pool | In own tub, tube or bowl | Hold something | Clear headdress | Confidence | AI description / catalogue |
|---|---|---|---|---|---|---|---|
| 75r | 14 (5 + 3 + 6) | 12 | 1 | 1 (a rod) | 1 | medium | "five or six" in the strip |
| 75v | 29 (10 + 19) | 29 | 0 | 0 | not counted | 10 high, 19 medium | "about twenty"; catalogue 10 and 19 |
| 76v | 5 | 0 | 4 | 3 | 1 | high | AI saw 4; one catalogue says 5 |
| 77r | 4 | 0 | 4 | 4 | 0 | high | 4 |
| 77v | 7 | 0 | 7 | 6 | 3 | high | 7 |
| 78r | 15 (7 + 8) | 15 | 0 | 0 | 1 | high | "about eight" twice; catalogue 7 |
| 78v | 9 | 9 | 0 | 0 | 0 | high | 9 |
| 79r | 7 | 1 | 6 | 3 | 1 | high | catalogue 7 |
| 79v | 4, plus 4 animals and a fish | 1 | 3 | 3 | 0 | high | "four or five animals" |
| 81r | 13 (7 + 6) | 13 | 0 | 0 | 0 | high | 7 and 6 |
| 81v | 16 (8 + 8) | 16 | 0 | 0 | 0 | high | 16 |
| 82r | 15 (2 + 1 + 1 + 11) | 7 | 6 | 4 | 6 | medium | AI counted two figures at the middle left; I see one |
| 82v | 8 | 2 | 6 | 4 | 1 | high | 8 |
| 84r | 33 (12 + 10 + 11) | 33 | 0 | 3 | 1 | 12 and 10 high, 11 medium | "about 14, 10, 11" |
| 84v | 15 (7 + 8) | 15 | 0 | 0 | not counted | medium | "about eight" each |

Total: 194 figures on 15 pages.

### 1c. Labels against drawn things

| Page | Labels (typed) | Where they sit | Equal to the things? |
|---|---|---|---|
| 75v | 21 words in the jars; 7 by the lower pool; 6 single signs | two words inside each of 10 jars (one jar has a third short piece) | **jars yes (2 each, 10 jars, 10 women)**; lower pool no (7 against 19) |
| 76r | 9 single signs | left margin | nothing to match |
| 77r | 6 by the pipe, 4 by figures | one in each of the 6 gaps between the 7 openings of the pipe (2 ends, 5 spouts); one by each figure | figures yes (4 and 4) if the word by the lowest figure's spout is hers; pipe: 6 labels, 5 spouts, 4 spouts that let something out |
| 77v | 8 | 3 above the 3 top figures, 2 by the 2 open stubs of the pipe, 1 each by the two middle figures (one on the bowl), none at the bottom | top row yes (3 and 3; 2 and 2); in all 5 of 7 figures |
| 78r | 6 | canopies, barrels, stream | none by a figure (15 figures) |
| 81v | 1 (two words) | beside the pool | no (16 figures) |
| 82r | 13 | 1 inside the middle pipe; bottom scene: 10 by figures, 2 by the two spouts | **bottom: 10 for 11 figures, 2 for 2 spouts**; the 4 upper figures have none |
| 82v | 14 | top 4 (3 figures and the arch), middle 2 (2 figures), bottom 8 (3 figures, 2 arches, pipes) | middle yes; bottom no |
| 84r | 12 words under the roof, 1 by the pot, 1 at the margin | see lead 31 | **yes, bay by bay** |
| 76v, 78v, 79r, 79v, 81r, 84v | none typed as labels | | |

So labels match the figures where figures stand singly or in a row under a frame (75v jars, 77r, 77v top, 82r bottom, 84r top). The crowded pools have no label per figure.

### 1d. Chains of vessels: stages against paragraphs

A "chain" is a run of vessels joined top to bottom by pipes or streams. I do not say what it is for.

| Page | Stages from top to bottom (F = has a figure, H = figure holds something, L = has a label) | Stages | Stages with a figure | Figures | Paragraphs | Does the text keep step? |
|---|---|---|---|---|---|---|
| 76v | scale tower with woman (F, H); tube mouth (F, H); scaly coil (F); inside the tube (F); funnel letting out two kinds of drops. Apart: tub at top right (F, H) | 5 in the chain | 4, and 1 apart | 5 | 6 typed; 5 blocks by eye | **Yes.** Paragraph 1 is beside the top-right figure; 2, 3, 4 and 5 are each beside one chain figure in order; 6 is beside the funnel and its drops. Paragraphs 5 and 6 run on with no gap. So 6 paragraphs = 5 figures + the outflow. |
| 77r | tall tub (F, H, L); bowl with curled pipe (F, H, L); tall tub with blue blob (F, H); scaly spout with drops (L). The top pipe joins the first tub to a second (F, H, L) | 4 | 3, and 1 on the pipe | 4 | 3 | Yes, by level: one paragraph beside each of the three levels. |
| 77v | coiled tube (F, H, L); stream; green tub under a waterfall (F). The other 5 figures are not in a top-to-bottom chain | 2 | 2 | 7 | 3 | By row only: 3 rows of figures, 3 paragraphs. |
| 79r | curled spray (F, H); scaly cone; basin with pipe ring (F, H); two cups (F, F); one tub (F, F); funnel; green pool (F, H) | 7 | 5 | 7 | 8 | **No clean match.** 8 is not 7 stages, 7 figures or 5 vessels with figures. The paragraphs do run down the page in step with the chain, roughly one per stage, with two beside the tub. |
| 79v | canopy and tub (F, H); pipe bend (F, H); blue basin; pedestal bowl (F, H); pipe joints; goblet; green pool with woman, fish and 4 animals (F) | 7 | 4 | 4 | 7 | Number of paragraphs equals number of stages (7 and 7), but I chose where one stage ends after seeing the text, so I would not lean on it. Not equal to figures (4). |
| 78r | 7 barrels on cords, then pool, stream, pool | 3 (pipes, pool, pool) | 2 | 15 | 2 | 2 pools, 2 paragraphs; the second starts level with the foot of the first pool. |
| 81r | pool, pipe, pool | 2 | 2 | 13 | 2 | 2 pools, 2 paragraphs. |
| 84r | roofed trough, pool, pool on one pipe | 3 | 3 | 33 | 3 blocks by eye (7 typed paragraphs) | 3 pools, 3 blocks, one after each pool. |
| 84v | canopy, pool, pool on one pipe | 2 | 2 | 15 | 3, plus a heading and two stacks of words | No (3 against 2). The stacks of 4 and 6 words sit beside the lower pool. |
| 75r | canopy, strip, pool, pipe, pool | 3 | 3 | 14 | 3, plus a 7-line block | 3 and 3, loosely. |

What repeats stage by stage in the text: on 79r six of the eight paragraphs open with a word starting "pol" (lead 35). I saw nothing else repeat paragraph by paragraph, but I compared only the opening words and the general look, not every line. What comes out at the end of a chain: drops or dashes from a scaly funnel or spout (76v, 77r, 77v), or a stream into a green pool (79r, 79v). Nothing at a chain's end has a label except the spout on 77r.

Plain summary for the "process in steps" idea, without deciding it: the text keeps step with the chain on 76v and 77r, loosely on 79r and 79v, and the number of paragraphs follows the number of pools on 78r, 81r and 84r. The clean equalities are few and small (6, 3, 2, 2, 3), and a scribe who simply started a new paragraph wherever a new drawing stuck into the margin would give the same result.

### 1e. Lead 4 worked through: picture beside word mix

"ol + qol" is the first reader's measure (the two short words, in 100 paragraph words). "ed" is words containing "ed". "ot/ok" is words starting "ot" or "ok" (both from earlier passes). "Label lines" counts typed label lines, single signs included.

| Page | Sheet | Kind of picture | Figures | Label lines | Paragraphs | ol + qol | ed | ot/ok |
|---|---|---|---|---|---|---|---|---|
| 75r | 1 | pool | 14 | 0 | 3 + block | 3.1 | 27.0 | 8.6 |
| 75v | 1 | pool, jars | 29 | 33 | 5 | 8.0 | 25.1 | 7.1 |
| 84r | 1 | pool | 33 | 13 | 7 | 5.1 | 35.0 | 10.2 |
| 84v | 1 | pool | 15 | 0 | 3 + heading | 5.0 | 34.6 | 17.0 |
| 76r | 2 | none | 0 | 9 signs | 4 | 2.3 | 25.3 | 10.7 |
| 76v | 2 | chain | 5 | 0 | 6 | 1.8 | 39.6 | 11.5 |
| 77r | 3 | single figures | 4 | 10 | 3 | 3.4 | 34.9 | 2.2 |
| 77v | 3 | single figures | 7 | 8 | 3 | 5.6 | 34.3 | 1.6 |
| 82r | 3 | mixed | 15 | 13 | 3 | 2.2 | 32.0 | 4.3 |
| 82v | 3 | mixed | 8 | 14 | 6 | 1.6 | 24.2 | 6.9 |
| 78r | 4 | pool, barrels | 15 | 6 | 2 | 4.1 | 35.2 | 9.7 |
| 78v | 4 | pool | 9 | 0 | 2 | 11.9 | 31.2 | 12.5 |
| 81r | 4 | pool | 13 | 0 | 2 | 11.4 | 29.5 | 11.0 |
| 81v | 4 | pool | 16 | 1 | 2 | 7.9 | 27.8 | 9.9 |
| 79r | 5 | chain | 7 | 0 | 8 | 6.8 | 15.7 | 11.3 |
| 79v | 5 | chain | 4 | 0 | 7 | 6.5 | 23.7 | 14.1 |

The first thing the table shows: **the kind of picture itself goes by sheet.** Sheets 1 and 4 are pools on all eight pages; sheet 3 is single figures in tubs with labels on all four; leaf 79 is chains on both sides. So "follows the sheet" and "follows the picture" are mostly the same statement here, and a plain pool-against-tube comparison cannot split them. Four smaller cases can; they are in leads 27 to 29.

### 1f. Which pages are the two leaves of one sheet

- **78 and 81: fairly sure, from the pictures.** Two pipe stubs leave the tub on 78v at its right edge, and two pipe lines come onto 81r from its left edge. The catalogues say the same. For those two pages to have met, this sheet must once have been the middle sheet of its bundle, which it is not now. The text agrees: 78v and 81r are the most alike pair of pages in the whole section (lead 29).
- 77 and 82: I could not see a join. The loader says one sheet. The pictures are built alike (lead 28) and the two leaves share low "ot/ok" (lead 30), which fits.
- 75 and 84: I could not see a join. One small thing fits: the only two crowd pools washed pale blue with no green are on 75v and 84r, which lie on the same face of that sheet when it is opened flat. 84v's two pools are also blue. Not sure.
- 76 and 79: their other leaves are held back; nothing to say.

### 2. Verdict on every inherited lead

- **1 (stars and paragraphs on folios 108 and 111):** cannot tell from these pages. No pages checked.
- **2 (returning plants read like recipe pages):** cannot tell. The six words make 0.3 to 2.8 in 100 here. No pages checked for the lead itself.
- **3 (folio 58):** cannot tell. No pages checked.
- **4 (bathing word mix follows the sheet, and so do the pools):** supported in part, contradicted in part; see 1e and leads 27 to 29. Supported: the numbers hold (78v 11.9, 81r 11.4, 81v 7.9; 76v 1.8, 82r 2.2, 82v 1.6), and two leaves of one sheet are more alike than other pairs (0.76 against 0.66; a shuffle of sheet names over the 8 leaves gave so high a figure 330 times in 20,000). Pages against "it is the sheet": 78r is on the high sheet and is 4.1; 75r and 75v, two sides of one leaf, are 3.1 and 8.0; on sheet 3 the alike pages are the ones with matching pictures, not the ones on the same leaf. Pages against "it is the picture": pool pages run from 3.1 to 11.9; the chain pages 76v and 79r are the least alike pair of all 120; 76r has no picture and reads like its own verso (2.3 and 1.8).
- **5 (two kinds of style B plant page):** cannot tell (no plant pages). The same shape shows here: one scribe, one style, and the first family ("ed" words) swings from 15.7 on 79r to 39.6 on 76v.
- **6 (labels start with one sign):** supported here. 59 of 100 label words start with "o"; paragraph words here, 21.7 in 100. Pages against: 75v, where only 5 of the 21 jar words start with "o" and 9 start with "d".
- **7 (creature pages and the commonest word):** contradicted, on one page. 79v, with four animals and a fish, has the word 0 times in 355. The range here is 0 to 3.6.
- **8 (folio 67r and twelve):** cannot tell. No pages checked.
- **9 (label words are rare and not reused beside them):** half supported. Rare: yes, 23 of 100 label words occur once in the open book, against 9 in 100 paragraph words here. Not reused beside them: **no.** 21 of 100 label words are also in the paragraphs of their own page, and the share found in the paragraphs of some other bathing page is about the same (23 in 100). So labels are neither kept out of the nearby text nor drawn from it. Pages against "not reused": 75v (8 labels), 82v (4), 84r (4). Some labels come back on several pages ("otedy" on 75v, 77r, 82v and 84r), and 28 of the label words here are also labels in the wheel, fold-out or recipe sections.
- **10 (no word on a jar):** contradicted for this section. On 75v each of 10 jar-like shapes has two words written inside it. Words also sit on the band of a bowl (77v), inside a pipe (82r) and under two arches (82v). The recipe-page claim itself: no pages checked.
- **11 (pages the story round could not fit):** cannot tell. No pages checked.
- **12 (words with "e" go by gathering or sheet):** contradicted here as "sheet". Two sides of one leaf differ widely: 76r 44.9 and 76v 61.4; 82r 60.8 and 82v 44.1; 77r 54.2 and 77v 48.6. The rest are 43 to 53. Pages against: 76v, 82r, 77r.
- **13 (words ending in "m" come in whole sheets):** contradicted here. Every page is 0.4 to 1.9 in 100, with no sheet standing out. What I found instead: **48 of the 49 such words are the last word of a line** (623 lines; 1 among the 4,788 other words). Pass 1 found four to one; here it is nearly total. Outside writers know this habit. So on any page the share of "m" endings is mostly a count of how many lines end that way, and any sheet pattern should be tested as "share of lines", not "share of words".
- **14 (short closing lines use rare words):** cannot tell; weakly against. The one short right-set line (82r) is five words, all common. The 2-line heading on 84v has no once-only word.
- **15 (a paragraph with no tall first sign is usually not set apart):** mixed. 15 of 67 typed paragraphs do not start with a plain tall sign. Supports: on 76v paragraphs 5 and 6 follow on with no gap. Against: the second paragraph on 77r is a separate block beside its own figure; 77v's and 82r's are the first on the page; the long single line on 84r stands alone; 78r and 78v carry the typist's special codes and show an oversized first sign in the photograph.
- **16 (a separate "g" stroke at line ends on leaf 23):** cannot tell. 3 of 623 lines end in a word with final "g" here.
- **17 (style B plant pages in two mixes by leaf):** cannot tell; see lead 5.
- **18 (scribe 5 pages heavy in "eo"):** supported on the little there is. All 16 pages here are scribe 2 and all are low (0.7 to 5.4 in 100). No pages against.
- **19 (style A plant at the right, style B centred):** cannot tell. No plant pages.
- **20 (oversized first signs only on style A):** contradicted here. All pages are style B, and oversized or bracket-shaped first signs open paragraphs on 76r, 76v, 78r, 78v, 79r and 81r. The typed text gives special codes to two of them (78r second paragraph, 78v first).
- **21 (two rare signs only on 57v and 66r):** cannot tell for the two signs: neither code occurs here, and the sign "x" does not occur here at all. But this section adds two more columns of single signs; see lead 36.
- **22 (leaf 58 marked out by "al" and "ar" endings):** supported as far as these pages go: they run 6.8 to 17.1 in 100, nowhere near 29. No pages against.
- **23 (zodiac leaf 73 against 70 and 71):** cannot tell. No pages checked.
- **24 (ring writing is label-like):** cannot tell; no rings here. Labels here start "ot" or "ok" 42 times in 100; paragraphs here 1.6 to 17.
- **25 (moon wheel heavy in "y" starts):** cannot tell. Paragraph words here start with "y" 0.6 to 6 times in 100. One point for whoever tests it: "y" starts 58 of the 555 lines that do not open a paragraph (10 in 100) against 2 in 100 of words elsewhere in a line, so first-word position matters, as that lead's own caution said.
- **26 (the same odd numbers on different wheels):** cannot tell. For a later list: counts here are 5, 7 (barrels on 78r, roof points on 84r, blue openings on 78v, short lines in the 75r block), 9, 10, 16 and 19. No 17 or 39.
- **Unnumbered lead (ground strip only on style B):** cannot tell. No plants.

### 3. New leads

**27. The kind of picture goes by sheet, so lead 4 needs finer cases; they point both ways.**
What: see table 1e. Whole-page likeness (0 to 1, on the 60 commonest words of the section): two leaves of one sheet 0.76; same kind of picture on different sheets 0.73; everything else 0.66. Pool pages on sheet 1 against pool pages on sheet 4: 0.75, so pool pages are alike across sheets. The four finer cases: (a) the chain pages 76v and 79r, on different sheets, are the least alike of all 120 pairs (0.50), so "chain" does not carry its words with it; (b) 76r, with no picture, is as like its own verso as most leaves are (0.73); (c) on sheet 4, 78r (the page with the barrels) has 4.1 for "ol + qol" where the other three have 8 to 12; (d) on sheet 3 the pages pair up by picture, not by leaf (lead 28). Cases (a) and (b) favour the sheet or the leaf; (c) and (d) and the pool figure favour the picture.
How surprising: the shuffle over leaves gives the sheet effect about 1 time in 60, but there are only three whole sheets, so that is weak. A shuffle of picture kinds over pages gave so high a figure 38 times in 20,000, but that one is inflated because same kind mostly means same sheet.
What could explain it away: sheets 1 and 4 may have been written one after the other. I named the picture kinds myself. Neighbouring pages share words.
Test: two blind lookers sort the pages by picture; then compare pairs in four boxes (same sheet or not, same kind or not) with the pass mark fixed first. Scribe and style are already held fixed here, which is rare in this book.

**28. On the sheet of leaves 77 and 82, the pages with matching pictures have matching words.**
What: 77r and 82r both have two figures at the top corners joined by an arched pipe. 77v and 82v both have three figures across the top. Likeness: 77r with 82r 0.86 (second highest of 120 pairs); 77v with 82v 0.84 (fourth). The other four pairs on that sheet are 0.69 to 0.71 (ranks 53 to 63), and that includes the two sides of each leaf and the two pairs that lie on the same face of the sheet. Single measures say the same: words with "eed" 15.3 and 10.4 on the two rectos against 6.5 and 4.6 on the versos; "al" or "ar" endings 8.1 and 8.6 against 17.1 and 15.7; "aiin" endings 13.4 and 10.8 against 8.1 and 5.2.
How surprising: with four pages there are only three ways to pair them, so the pairing alone is a 1 in 3 event. The size of the gap is what stands out, and it holds with 30, 60 or 150 words in the measure.
What could explain it away: the scribe may have written 77r and 82r in one sitting for a reason that has nothing to do with the pictures. I noticed the matching pictures after seeing the numbers.
Test: across the whole book, find sheets where rectos match rectos in layout, fix the measure, and see whether recto pairs with recto more than with its own verso.

**29. The two pages that make one picture across the fold have the most alike text in the section.**
What: 78v and 81r (pipes leave one and enter the other) score 0.88, first of 120 pairs, with every size of word list I tried. 78v with 81v is third (0.85).
How surprising: 1 in 120 for a pair picked out beforehand by the catalogues, not by me.
What could explain it away: one sheet, one face, probably one sitting.
Test: none needed for the fact; it bears on the page order. It fits the text having been written when these two pages lay side by side.

**30. The four pages with single labelled figures are low in "ot" and "ok" words in their paragraphs, though their labels are full of them.**
What: paragraph words starting "ot" or "ok" are 2.2, 1.6, 4.3 and 6.9 in 100 on 77r, 77v, 82r and 82v, and 7.1 to 17.0 on the other twelve pages, with no overlap. Words starting "qok" are high on the same four (18 to 22; others 9.5 to 21). Of the 47 label words on those four pages, 25 start "ot" or "ok".
How surprising: four lowest of sixteen, all on one sheet.
What could explain it away: it is one sheet, so this may be the same thing as lead 4. The measure came from earlier passes, not from me, which helps a little.
Test: over the whole book, do pages with many "ot/ok" labels have fewer "ot/ok" words in their running text than their neighbours?

**31. Under the roof on 84r, each bay has as many words as it has figures.**
What: the roof has 7 hanging points that divide the row into bays. Reading left to right the bays hold 2, 2, 2, 2, 1, 1 and 1 figures, and the labels under the roof have 2, 2, 2, 2, 1, 1 and 1 words. One more figure stands at the far left by the blue pot, with one small word beside her and one by the pot. On 75v each of 10 jars holds 2 words and feeds 1 woman. On 82r the bottom scene has 10 labels for 11 figures and 2 labels for 2 spouts.
How surprising: for 84r, seven bays matching in count is unlikely by accident if words were dropped in freely, but I matched words to bays by eye after counting the figures.
What could explain it away: where exactly a bay begins is my judgement; two-word labels could be one name each.
Test: two blind counters mark figures per bay and words per bay on 84r without talking to each other.

**32. The words inside the jars on 75v are a family of their own.**
What: of the 21 words in the 10 jars, 9 start with "d" and 7 contain "dal" or "dar" ("daldy" twice, "dal" twice). In the paragraphs of this section 8.7 in 100 words start with "d" and 3.8 contain "dal" or "dar". Only 5 of the 21 start with "o", against 59 in 100 for labels in general.
How surprising: about five to nine times the expected rate, on 21 words.
What could explain it away: one small group on one page. Labels on the wheel pages also include "dal" and "dar".
Test: sort every label in the book by what it is written on or in (figure, vessel, pipe, star) and compare first signs.

**33. The number and length of paragraphs go with the kind of picture.**
What: pages that are only pools have 2 long paragraphs (78r, 78v, 81r, 81v: 9 to 25 lines each). Chain pages have 6 to 8 short ones (76v, 79r, 79v: mostly 4 to 9 lines). Pages of single figures have 3 (77r, 77v, 82r). See table 1d for where they sit.
How surprising: clear by eye, on few pages.
What could explain it away: a drawing that pokes into the margin every few lines invites a new paragraph. This is layout, and need not say anything about content.
Test: on the chain pages, do paragraph breaks fall at the same height as breaks between drawn stages more often than breaks placed at random would?

**34. Labels almost never start with "q", and labels typed as "figure" differ from labels typed as "tube".**
What: 3 of 100 label words start with "q"; paragraph words here, 24 in 100. Labels the typed text marks as belonging to a figure start with "o" 25 times in 53; those marked as belonging to a tube or vessel, 34 in 47. (I am fairly sure, not certain, that those are what the two typed marks stand for.)
How surprising: the "q" gap is large and outside writers know it. The figure-against-tube gap is about a 1 in 100 event by a plain count.
What could explain it away: the typist's sorting is a judgement, and I disagree with it in places (the jar words on 75v are typed with the figure mark).
Test: as for lead 32.

**35. "pol" opens paragraphs, and on 79r six of eight.**
What: 22 words in this section's paragraphs start with "pol", and 18 of them are the first word of a paragraph. In the open book 63 of 579 paragraphs open that way (58 of 387 in style B, 5 of 166 in style A). On 79r it is 6 of 8.
How surprising: for one page, about 1 in 250; with 16 pages to choose from, about 1 in 15. Small.
What could explain it away: the tall sign "p" at paragraph starts is well known; "ol" after it is common in style B.
Test: none worth running alone. It matters for the chain question: it is the only wording I saw repeat stage by stage.

**36. Two more columns of single signs, on facing pages.**
What: 75v has 6 single signs at the right ends of its top lines (typed s, l, l, o, r, s). 76r, the page facing it, has 9 in its left margin beside the first paragraph (s, d, q, s, o, l, k, r, s). Both start with "s" and end "r, s". In the open book only 66r (34 signs) and one wheel have such columns of three or more.
How surprising: I do not know. Two short strings.
What could explain it away: common signs; chance.
Test: set these two beside the 66r column and the 57v string from lead 21 and ask whether they draw on the same small set of signs in the same order.

### 4. Corrections to the page descriptions

- 75r: the strip has 5 figures; the page has 14. The left and right columns are one 26-line paragraph split by the drawing. The small block of 7 short lines is inside a blue bracket shape left of the strip, not in the canopy.
- 75v: the lower pool has 19 figures (medium confidence), not about twenty. Each jar has two words. Text blocks are 11, 5, 7, 3 and 11 lines. Six single signs at the right of the top lines are not mentioned.
- 76r: four paragraphs of 29, 5, 7 and 6 lines (47 lines), not three; nine margin signs, not about eight.
- 76v: five figures, not four. The fifth lies head-down inside the scaly tube. Six typed paragraphs (9, 6, 9, 9, 3, 5). One catalogue calls this page text only; that is wrong.
- 77r: five spouts under the pipe, not six. Paragraphs are 16, 13 and 11 lines.
- 77v: a word is written on the band of the middle-left bowl. Paragraphs are 10, 13 and 14 lines.
- 78r: seven barrel sections, not eight. The upper pool has 7 figures, not about eight. Two paragraphs (25 and 16), not one block.
- 78v: paragraphs are 19 and 13 lines, not 15 and 12.
- 79r: eight paragraphs, not seven. One catalogue mentions a few labels; none is typed and I saw none.
- 79v: four animals and a fish.
- 81r: paragraphs are 15 and 16 lines, not 14 and 19.
- 81v: paragraphs are 9 and 18 lines, not 7 and 15. The small crowned face at the top left looks to me like part of a leaf showing behind, not this page. Not sure.
- 82r: the middle left is one figure (blue cap, standing in the goblet with the heart-shaped foot), not two. The bottom scene has 11 figures. A word is written inside the middle pipe. Paragraphs are 9, 8 plus a short right-set line, and 14.
- 82v: six paragraphs (6, 4, 5, 8, 5, 6), not two blocks. Words are written under both arches at the bottom.
- 84r: 12 figures under the roof, not about 14. The first text block is 14 lines.
- 84v: 7 and 8 figures (medium confidence). Paragraphs are 4, 14 and 21 lines with a 2-line heading; the stacks at the right edge are 4 and 6 single words.

### 5. Looked for and not seen

- A label for every figure in a crowded pool: no (75v lower pool, 78r, 81r, 81v, 84r middle and bottom, 84v).
- Paragraphs equal to figures on the two long chains: no (79r 8 against 7; 79v 7 against 4).
- Wording that repeats stage by stage, apart from "pol" openers: not seen, but I only compared opening words.
- A word habit that marks pages with animals (79v) or with held objects: no.
- The rare signs of lead 21, the sign "x", or bands of tick marks: none.
- Calendar-style counts (12, 28, 29, 30): none. The counts are 4 to 33.
- Sheets marked out by "m" endings or by words with "e": no (leads 12 and 13).
- Anything on one page pointing to another: the pipes from 78v to 81r; the spray on 76v that runs off the edge of the page.
- Signs of pages out of order: the 78v to 81r join means that sheet was once the middle one. Nothing else firm.
- Labels kept out of their own page's text: no (lead 9).

### 6. Three things the next reader should watch for

1. Write down how each page's picture is built (what is at the top, what runs down the side) before reading the words, and note which page lies on the same sheet. In this section pages with matching pictures on one sheet had matching words (lead 28); see whether that happens again, and whether it can be split from "same sheet".
2. Words written inside a drawn vessel, and what family they belong to. Here the jar words leaned to "d" and "dal/dar" while other labels leaned to "ot/ok" (lead 32). The recipe pages have many jars with words beside them (lead 10); compare.
3. For every group of labels, count the things and the words separately, piece by piece (bay by bay, jar by jar), as on 84r and 75v (lead 31). Also count words ending in "m" as a share of lines, not of words (lead 13 verdict).

Not sure of: the headdress counts; the figure counts in the two blue pools on 84v and the lower pools on 75v and 84r (each could be one out); which opening each label on the 77r pipe belongs to; what the typist's two label marks stand for (lead 34); and the sheet pairings other than 78 with 81, which I took from the loader and did not see.

AI wrote this, and no person has checked it.


## Pass 5: The big fold-out, the late plant pages and the recipe pages, folios 85 to 101

Everything below is an observation or a lead, not a finding. No word is given a meaning or a sound.

### 1. Coverage

- **Photographs:** 23 of 23 in `results\relay\pass_5_files.txt` opened, one after another. The viewer shrinks each to about 1,650 to 2,580 dots wide, so I also cut 29 enlarged pieces with a short script (`results\relay\scratch_5\crop.py`; pieces in the same folder): the nine circles of the fold-out, the three other drawn panels, every recipe panel, and the label rows and jars of 88r, 100r and 101v. Every jar count and label position below comes from those enlarged pieces.
- **Text read:** all of `results\relay\pass_5_text.txt` (32 typed pages). The nine-circle side of the fold-out (typed name fRos) is **not in that file** though its photograph (157) is in my list and the page is open in the loader, so I printed it through the loader and read it (160 typed lines).
- **Other reading:** NOTES.md, WHOLE-LOOK.md, the brief, the rules, the 23 AI descriptions, the older catalogues' entries, and the three recipe results (RECIPE-RESULT.md, ROWLAB-RESULT.md, PICREC-RESULT.md). I did not open the blind counters' files.
- **Counts run:** two programs, `src\relay_pass5_checks.py` and `src\relay_pass5_checks2.py` (results in `results\relay_pass5_checks.json` and `results\relay_pass5_checks2.json`). Ten shuffle tests in all, plus plain tallies. Seed fixed at 15.
- **Edges of other leaves** show at the side of some photographs. I describe nothing from them.

### 1a. Fresh-eyes line for each photograph

Typed page names are given because several file names do not match them (see part 4).

- **154 (85r1):** text only. Nine typed paragraphs in one block, with a right-set short line after line 18 and a centred closing line; the lower third is empty.
- **155 left (85r2):** one circle. A blue swirl with a sun face in the middle, four people round it (top, left, right, bottom), four pale bands running out to four shell shapes at the corners. Four blocks of writing, one in each quarter, each turned to face a different edge; one ring of writing round the rim and a short ring round the swirl.
- **155 middle (86v4):** a disc of scales with blue patches and a crescent moon with a face in the middle. Four small heads sit in the scale ring (about 12, 3, 6 and 8 o'clock). Four rings of writing round it, then a four-line block and a centred closing line below. A small ladder-like mark starts the outer ring at the left.
- **155 right (86v6):** text only, 45 typed lines in 4 paragraphs.
- **156 left (86v5):** text only, 38 lines and a right-set closing line, 5 paragraphs.
- **156 right (86v3):** four scale-covered shapes, one at each corner (a bowl and a funnel at the top, two tubes below), each sending out a spray of dots; small birds sit on two of them. Six blocks of writing: one at the top, one down each side (turned sideways), two in the middle, one upside down at the bottom. A faint pencil circle with a cross is under the middle.
- **157 (fRos, the nine circles):** nine big circles in three rows of three, joined by causeways and pipes. Writing sits inside the drawings almost everywhere. Counts are in part 1b.
- **158 (87r):** one plant at the right, text in a column down the left: 2 paragraphs (10 and 6 lines). A bracket-shaped oversized sign opens paragraph 1.
- **159 (87v):** two plants. Nine lines across the top, broken by the flower clusters; seven lines low down between the roots. Bracket-shaped first sign on paragraph 1. The left root has an eye-like hole.
- **160 (88r):** three ornate jars down the left, three rows of roots, one paragraph under each row. Labels sit beside the tops of the roots. A big root-and-leaf drawing along the bottom edge has no label.
- **161 (88v, 89r1, 89r2):** three, three and four ornate jars; rows of roots, each with one token leaf. 88v and 89r1 have one paragraph under each row. On 89r1 the bottom-middle root has small faces drawn in it. 89r2 has a stitched slit in the text and a torn corner.
- **162 (89v2):** three jars (green, blue, blue). Row 1 labels sit under the roots; row 2 beside them. One root in row 2 is drawn like a red four-legged animal. Bottom row is faint.
- **163 (89v1, 90r1, 90r2):** 89v1 has two jars and two rows of three roots. 90r1: plant with two big blue bulbs, text top left, 8 lines and a right-set short line. 90r2: plant with about 38 green discs; 6 lines split by the stem.
- **164 (typed 90v2):** plant with feather leaves and three fan flowers; two 4-line paragraphs low on the page, split by the stem; bracket first sign.
- **165 (90v1):** three blue flowers, toothed leaves, a root drawn like a clawed animal leg; paragraphs of 6 and 5 lines, each split by stems.
- **166 (93r):** tall plant at the right with a dotted cone head; one paragraph of 32 short lines in a left column. Big stain.
- **167 (93v):** plant with three bunches of red berries on a cup-shaped base over four tuber shapes; 10 lines across the top, broken by the berries.
- **168 (94r, style B):** centred plant with six blue berries; 8 full-width lines and a centred closing line of 3 words.
- **169 (94v, 95r1, 95r2, all style B):** 94v: fan of leaves, a flower inside the text, four teardrop roots with holes. 95r1: three arching stems, centred, full-width text. 95r2: a clump of leaves and pods standing **on a green mound** with red roots hanging under it.
- **170 (typed 95v2, style B):** hairy-edged leaves and outline fruit, centred; 7 lines at the top.
- **171 (typed 95v1, style B):** bush of about 40 blue flowers; four paragraphs full width above it; an oversized ruled first sign at top left.
- **172 (96r):** star-leaf plant centre-right; 13 lines in a left column; two tall signs stand above line 1.
- **173 (96v):** three stems of arrow-shaped leaves with berry bunches; 13 lines in a left column; bracket sign over line 1.
- **176 (100r):** two plain red cylinder jars; three rows of small whole plants (5, 6 and 5). Row 1 labels are written **above** the plants, one of them on a small squared patch at the top edge; row 2 labels are below, at root level.
- **177 (100v and the two panels of 101r):** 100v: one plain jar, 13 small plants in three rows, 13 labels, each beside its plant at root level; one paragraph at the bottom. 101r: three plain jars (one standing among the plants in the bottom row), about 29 small plants, **no label anywhere**; two blocks of text run across both panels.
- **178 (one panel of 101v):** three plain banded jars, three rows of four plants. Labels on the top two rows only, above or beside the plant tops. A small human face is drawn at the foot of the bottom-right plant. The rest of the typed page (18 labels in all) is under the fold and not in this photograph.

### 1b. The fold-out: each panel, counted

How sure: "firm" means counted twice on an enlarged piece; "rough" means I could be out by one or two.

| Panel | What is drawn | Counts | Writing | How sure |
|---|---|---|---|---|
| 85r2 | one circle, sun face in a swirl | 4 people, 4 bands, 4 corner shells | 4 blocks (typed 5, 5, 6, 6 lines), 2 rings | firm |
| 86v4 | one scale disc, moon face | 4 heads in the scales | 4 rings, 1 block of 4 lines, 1 centred line | firm for rings, rough for heads |
| 86v3 | no circle | 4 corner shapes, 2 or 3 birds | 6 blocks (4 round the edge, 2 in the middle) | firm |
| fRos | nine circles | see below | 12 ring lines, 137 label lines, 11 short block lines | see below |

So on 85r2 the number four runs through everything: people, bands, corners and blocks of writing. On 86v3 there are four shapes and four blocks round the edge, with two more blocks in the middle that belong to no shape.

**The nine circles (fRos), by place in the grid:**

| Place | Inside the circle | Words I could see inside or on it | How sure |
|---|---|---|---|
| top left | scale ring, ring of blue cells, empty oval with a gold crescent | 1 word on the crescent, 5 or 6 single words on the paths below, a block of short lines at the far left | rough |
| top middle | a star of blue and gold rays in a ring of round cells | **10 cells, each with one word** | firm for the cells; rays not counted |
| top right | a disc of stars with writing in a spiral; a walled building with a tower on its left rim | spiral writing; a small circle in the corner split in three, with a word in each part | rough |
| middle left | fan of lobes round a star centre | 9 or 10 | rough |
| centre | six tower-like things (four bulb-topped, two thin spires) under a starry canopy | about 7 upright words between the towers; about 19 in the ring round them | rough |
| middle right | wavy water, about 9 cloud-like islands, a flower shape | 5 or 6 | rough |
| bottom left | star oval in a cell ring, about 6 blue wedges | about 12 inside, 4 outside; a small clock-like circle in the corner with its own ring | rough |
| bottom middle | 8-ray star under a tent of chevrons | about 9 | rough |
| bottom right | striped box, blue star shape, pipes | 30 or more | rough |

- **Circles:** 9 big ones, plus 2 small ones in corners (top right, bottom left). Firm.
- **Joins:** every circle is joined to each neighbour beside, above or below it (12 joins), and the centre has links toward at least three corners. I am not sure of the diagonal ones.
- **Towers and buildings:** six towers in the centre circle; one walled building with a tower on the top right circle, one small tower on its lower rim, a cluster of about three steeples on the path below it; one building-like thing on the path between top left and top middle. Rough.
- **Typed text beside that:** 10 long ring lines (16 to 47 words each) and 2 ring lines of 3 words. That fits nine circles with one of them carrying two rings, plus the two small corner circles, **by count only**: I could not tell from the typed order which line belongs to which circle. The typed label groups between the rings hold 17, 14, 2, 6, 14, 24, 6, 18, 7, 10, 3 and 15 lines. The group of 10 fits the top middle circle's 10 cells. I could not match the others firmly.
- The sign "x" is in 9 words on this page and nowhere else on the fold-out, as pass 3 said.

### 1c. Recipe pages: jars, labels and drawings

**Every jar, checked on enlarged pieces (27 jars).**

| Page | Sheet | Jars | Kind of jar | Writing on or in a jar | Jar-typed words (`Lc`) |
|---|---|---|---|---|---|
| 88r | O2 | 3 | ornate, footed | none | 3 |
| 88v | O2 | 3 | ornate | none | 3 |
| 89r1 | O2 | 3 | ornate | none | 3 |
| 89r2 | O2 | 4 | ornate | none | 5 (the bottom jar has two words) |
| 89v2 | O2 | 3 | ornate | none | 3 |
| 89v1 | O2 | 2 | ornate | none | 2 |
| 100r | S2 | 2 | plain cylinder | none | 0 |
| 100v | S2 | 1 | plain cylinder | none | 0 |
| 101r | S2 | 3 | plain cylinder | none | 0 |
| 101v (panel seen) | S2 | 3 | plain banded cylinder | none | 0 |

No jar has writing on it or inside it. This agrees with the two blind counters and with lead 10.

**Where the jar word sits.** For a jar at the top of a page the word is between the jar's upper half and the first root, so by eye it could belong to either. For lower jars it is clearer: it sits under the jar's foot (88v bottom jar, 89v1 lower jar), at the jar's side away from the roots (88r bottom jar, 89r1 bottom jar), or stacked beside the jar's body (89r2 bottom jar, two words). So the typing of these as jar words looks right to me in 7 of 19 cases and is a fair guess in the other 12.

**Where a piece label sits.** On sheet O2 (88 and 89) nearly every label is beside the top of the root, where root meets stem, to one side of the piece. On 89v2 row 1 and 100v the labels are under or beside the root. On 100r row 1 and on 101v they are above the plant. I saw **no label on a leaf**. One possible word is written across the crown of the fifth root on 88r row 1; if it is a word it is not in the typed text (six typed, seven seen). I am not sure it is writing.

**Labels against drawings, where I could count both firmly:**

| Page | Drawn pieces | Piece labels typed (`Lf`) |
|---|---|---|
| 88v | 4 + 3 + 3 = 10 | 4 + 3 + 3 = 10 |
| 89r1 | 4 + 3 + 3 = 10 | 4 + 3 + 3 = 10 |
| 89v1 | 3 + 3 = 6 | 3 + 3 = 6 |
| 100v | 4 + 5 + 4 = 13 | 13 |
| 100r | 5 + 6 + 5 = 16 | 17 (two plants in row 3 seem to carry two words each) |
| 101r | about 29 | 0 |

On those four pages every drawn piece has one label and every label has a piece. PICREC found the typed labels in a row equal to the drawings-with-a-word in only 6 of 22 groups; my by-eye rows do not agree with that on 88v, 89r1 and 89v1. I did not open the counters' files, so I cannot say where the difference comes from. It may be how a root with a separate leaf was counted.

**Drawings with no label:** all of 101r; the bottom row on the seen panel of 101v; the big drawing along the bottom edge of 88r. **Labels with no drawing:** none seen.

**One plant or different plants in a row?** Different. On sheet O2 each piece is a root with one token leaf, and neighbours differ in root shape and colour. On sheet S2 each piece is a small whole plant (root, leaves, sometimes a flower), again all different. So the two recipe sheets differ in three ways at once: kind of jar, whether the jar has a word, and whether pieces are roots or whole plants.

**Recipe drawings that look like a piece of a big plant (by eye; each stays a lead):**

| Recipe drawing | Big plant page | What matches | How sure |
|---|---|---|---|
| 100r, row 1, second plant (arrow-shaped leaves on a looped stem) | 96v | arrow-shaped leaves | leaf shape fairly sure; same plant not sure |
| 100v, bottom right (root like a bird's foot) | 90v1 | clawed, foot-like root | root only; leaves differ; low |
| 100r, row 1, fifth plant (three arms with blue tips) | 87r | three blue-tipped flowers | low |
| 101v, row 1, fourth plant (outline star shapes) | 96r | star-shaped leaves | low |
| 88v, bottom right (root with a tall toothed leaf) | 94v | named by an older catalogue | I could not see it; very low |

None is close enough to call the same drawing.

### 2. Verdict on every inherited lead

- **1 (stars and paragraphs on folios 108 and 111):** cannot tell from these pages. No pages checked.
- **2 (the returning plants read like the recipe pages):** supported here in its numbers, but see lead 37, which I think swallows it. The six words make 7.9 in 100 on the ten late style A plant pages and 7.0 on the ten recipe pages, against 2.2 on the 61 first-run pages. Pages against: 96v (0 in 56 words) and 93v (4.5).
- **3 (folio 58):** cannot tell. No pages checked. One side point: lead 3 said leaf 58 sits near the fold-out pages, and the two text-only panels 86v5 and 86v6 are the nearest pages here on "al" and "ar" endings (see lead 22).
- **4 (bathing word mix and pools):** cannot tell. No pages checked.
- **5 (two kinds of style B plant page):** cannot tell; mildly against. The six late style B plant pages (94r to 95v1, all scribe 3, all one sheet) are neither kind: first family 1.3 to 5.9 in 100, second family 5.1 to 8.3.
- **6 (labels start with one sign):** supported here. "o" starts 71 of 143 recipe labels and 97 of 157 nine-circle labels, against 18 in 100 paragraph words on the recipe pages. No pages against.
- **7 (creature pages and the commonest word):** contradicted here. Pages with a creature-like part: 89r1 (faces in a root) 6.3 in 100, 89v2 (animal-shaped root) 5.5, 90v1 (clawed root) 3.1, 101v (face at a root) 3.6. The highest page here is 89r2 at 8.5, with no creature. Nothing near 17.
- **8 (folio 67r and twelve):** cannot tell. No pages checked.
- **9 (label words are rare and not reused beside them):** supported on the recipe pages, half supported on the nine circles. Recipe: 7 of 143 labels are in their own page's text; 75 of 143 occur once in the open book. Nine circles: 32 of 157 labels are also in that page's rings or blocks (20 in 100, the same as pass 4 found on the bathing pages). Page against "not reused": fRos.
- **10 (no word on any recipe jar):** supported here. 27 jars checked on enlarged pieces, none with writing on or in it. No pages against.
- **11 (pages the story round could not fit):** cannot tell. No pages checked for the story round itself.
- **12 (words with "e" go by gathering or sheet):** contradicted here as "sheet". On sheet O1 the pages run 23, 38, 47, 48, 53 and 57 in 100; on sheet Q1 leaf 93 is 20 and 27 while leaf 96 is 41 and 59. Pages against: 90r1 (23) beside 90v1 (57) on one leaf. What does hold: every late style A page (20 to 59) is far above the first-run mean of 15.
- **13 (words ending in "m" come in whole sheets):** cannot tell as "sheet"; counted by lines as pass 4 asked. The fold-out text pages are high: a line ends in an "m" word on 13 of 35 lines (85r1), 13 of 36 (86v3), 11 of 39 (86v5), 11 of 45 (86v6). They are all one sheet, so this fits "sheet" but cannot test it. Pass 4's "nearly always the last word of a line" holds for style B here (64 of 79) and **does not hold for style A** (33 of 70); see lead 39.
- **14 (short closing lines use rare words):** weakly supported. Seven closing lines, 37 words, 8 of them once-only (22 in 100, against 16 in 100 for recipe paragraph words). Against: 86v5 and the right-set line on 85r1 have no once-only word.
- **15 (a paragraph with no tall first sign is usually not set apart):** contradicted here. 18 of 86 typed paragraphs do not start with a plain tall sign. On 88r, 89r1, 89r2 and 89v2 such a paragraph is a block of its own under a row of drawings; on 85r2 three of the four blocks start that way and each is in its own quarter of the circle; 87v's second paragraph is alone at the foot of the page. Several of the rest start with the typist's special codes, which on the photographs are the oversized signs (87v, 90v2, 95v1, 101r).
- **16 (a separate "g" stroke at line ends on leaf 23):** cannot tell. 87v has 3 lines of 16 ending in a "g" word; no other page has more than 2.
- **17 (style B plant pages in two mixes by leaf):** cannot tell; see lead 5. Leaves 94 and 95 are alike.
- **18 (scribe 5 pages heavy in "eo"):** contradicted as a mark of scribe 5. Scribe 1's pages here are as heavy or heavier: late plants 13 to 38 in 100 (mean 26), recipe pages 12 to 37 (mean 25); scribe 5's plant pages average 20. Pages against: all twenty of those. See lead 37.
- **19 (style A plant at the right with a left column; style B centred):** supported here. Style A: 87r, 93r, 96r and 96v have the plant at the right and a left column, 90r1 partly (5 of 10). Style B: none of 6; all six have the plant centred with full-width text. Pages against: none.
- **20 (oversized first signs only on style A):** contradicted here, as in pass 4. Style A has them on 87r, 87v, 90v2, 96r and 96v; style B has one on 95v1, and the typed text gives a special code to a paragraph start on 86v6.
- **21 (two rare signs only on 57v and 66r):** cannot tell for those two signs. "x" is in 9 words on fRos and one on 94r.
- **22 (leaf 58 marked out by "al" and "ar" endings):** weakened a little. 86v6 (24 in 100), 96v (23) and 86v5 (22) come close to leaf 58's 29; the other pages here are 2 to 20.
- **23 (zodiac leaf 73 against 70 and 71):** cannot tell. No pages checked.
- **24 (writing in rings is label-like at its word beginnings):** supported here. Rings on the nine circles: "o" starts 61 in 100 words and "q" 2 in 100, the same as that page's labels (62 and under 1). Rings on 85r2 and 86v4: "o" 42, "q" 6; the blocks on those same panels: "o" 23, "q" 16. No pages against.
- **25 (moon wheel heavy in "y" starts):** cannot tell. No pages checked.
- **26 (the same odd numbers on different wheels):** cannot tell. Counts here for a later list: 4 (people, bands, shells and blocks on 85r2; heads and rings on 86v4; shapes on 86v3), 6 (towers; blocks on 86v3), 9 (circles), 10 (cells in the top middle circle). No 17 or 39.
- **27, 28, 29 (bathing pictures, words and sheets):** cannot tell. No pages checked.
- **30 (labelled-figure pages low in "ot" and "ok" in their paragraphs):** cannot tell. Recipe paragraphs run 2 to 13 in 100 while their labels are 30 in 100, the same shape, but there are no unlabelled recipe pages of the same sheet to compare except 101r (13, the highest), which is one page.
- **31 (as many words as figures in each bay on 84r):** supported in kind on the recipe pages: 39 drawn pieces and 39 piece labels on 88v, 89r1, 89v1 and 100v (part 1c). Against: 100r (17 labels, 16 plants), and fRos, where I could match only one group.
- **32 (jar words on 75v lean to "d" starts and "dal" or "dar"):** **contradicted for the recipe jars.** Of the 19 jar-typed words, 1 starts with "d" and 2 hold "dal" or "dar"; of the 124 piece labels, 17 and 9. A shuffle of the two kinds of label gave so few "d" starts 26 times in 100 and so many "dal/dar" 45 times in 100: no difference. The jar words start with "o" 12 times in 19, like any label.
- **33 (number and length of paragraphs go with the kind of picture):** supported in part. On sheet O2 the paragraphs equal the rows of drawings on five of six pages (88r, 88v, 89r1, 89v2, 89v1; 89r2 has four rows and three paragraphs). On sheet S2 they do not (100r 3 rows and 2; 100v 3 and 1). RECIPE-RESULT already found that text length does not follow the number of drawings.
- **34 (labels almost never start with "q"):** supported here. 1 of 143 recipe labels and 1 of 157 nine-circle labels, against 12 in 100 recipe paragraph words. No pages against.
- **35 ("pol" opens paragraphs):** weakly supported. 4 of 86 paragraphs here open with a "pol" word (85r1, 86v6, 86v5, 90r1); three of the four are style B, scribe 2, as on the bathing pages.
- **36 (columns of single signs):** cannot tell; none seen. 93r has 15 single-sign words in 32 lines (12 of them "s"), but they are scattered inside the lines, not in a column.
- **Unnumbered lead (ground strip only on style B):** supported on one page. 95r2 (style B) stands on a green mound. No style A page here has one. Pages against: none.

### 3. New leads

**37. Words containing "eo" split the late style A pages from the early ones, and lead 2's six words are a small part of that.**
What: on the 61 first-run style A plant pages "eo" is in 4.7 of 100 words. On the ten late plant pages here it is in 26.0, and on the ten recipe pages 24.7. Four of lead 2's six words contain "eo"; with all six taken out, the gap is still 4.2 against 23.3.
Numbers: the lowest late plant page is 13.0; only 6 of the 61 first-run pages reach that (3r, 17v, 52v, 21r, 4v, 30v). A shuffle of pages between the two runs never gave a gap this big in 20,000 tries. The commonest word of the book goes the other way (5.6 first run, 2.1 late).
How surprising: very, for pages the loader gives to one scribe and one style.
What could explain it away: gathering or time of writing (lead 12 found "e" words rising by gathering); a different scribe that the loader's scribe label misses; I looked at "eo" because lead 18 pointed at it.
Test: take "eo" share as fixed in advance and score every style A page by gathering, to see whether it climbs step by step through the book or jumps at folio 87. Can be done now.

**38. On the fold-out, the two text-only panels on the back (86v5 and 86v6) are a pair apart from the rest of the same sheet.**
What: all six panels are typed as one sheet, style B, scribe 2. Words containing "ed": 85r1 19.0, 85r2 21.3, 86v3 15.3, but 86v6 8.0 and 86v5 3.8. Words with "e" at all: 36 to 44 on the first three, 23 on both of the pair. "al" and "ar" endings: 10 to 17 against 22 and 24.
How surprising: moderate. It is one sheet and one scribe, so "sheet" cannot explain it; these are long pages (390 and 490 words), so the numbers are not rough.
What could explain it away: the two panels lie side by side and may be one piece of writing done at one sitting; text-only pages against pages with pictures.
Test: place every panel of the fold-out among all style B pages by word mix (the same method as lead 3's test) and see whether 86v5 and 86v6 land with leaf 58 or with the bathing pages.

**39. A word ending in "m" is the last word of its line in style B, but only half the time in style A.**
What: on my style B pages 64 of 79 such words end a typed line; on my style A pages 33 of 70. On 88r 7 of 11 are inside a line, on 89r1 8 of 10.
How surprising: moderate; pass 4 found 48 of 49 on the bathing pages.
What could explain it away: on plant and recipe pages a typed line is often broken by a drawing, so a word "inside" a typed line may in fact be the last word before a gap. I did not check each of the 37 against the photograph.
Test: mark every break made by a drawing on these pages and count again; then compare first-run style A plant pages.

**40. The two recipe sheets differ in jar, jar word and kind of drawing all at once.**
What: sheet O2 (88 and 89): 18 ornate footed jars, 19 words beside them, and pieces that are roots with one token leaf. Sheet S2 (100 and 101): 9 plain cylinders, no word beside any, and pieces that are small whole plants; one whole page (101r) has no label at all.
How surprising: the split is complete on the ten open pages.
What could explain it away: two sheets only, so anything that differs between two sittings would do it.
Test: none on the open pages, where all ten recipe pages are already counted above. [Cut before publishing: a sentence about held-back leaves.]

**41. Jar-typed words are once-only more often than piece labels, and length explains much of it.**
What: 16 of the 19 jar words occur once in the open book, against 59 of 124 piece labels. A shuffle gave 16 or more 27 times in 10,000.
What could explain it away: jar words are longer (6.7 signs against 5.9), and long labels are nearly always once-only anyway (piece labels of 7 signs or more: 33 of 38). At 5 and 6 signs the jar words are 5 of 8 against 25 of 59, which is no clear gap. Also the choice of which word is "the jar's" was the typist's.
Test: the same count with words matched by length, which needs more than 19 jar words.

**42. On the pages where I could count both, every drawn piece has exactly one label.**
What: 39 pieces and 39 piece labels on 88v, 89r1, 89v1 and 100v, row by row (part 1c).
How surprising: it is what one would expect of labels, but it disagrees with PICREC's caution (6 of 22 groups).
What could explain it away: my by-eye piece counts; a root and its leaf counted as two by another counter.
Test: set my rows beside the two blind counters' rows for these four pages.

### 4. Corrections to the page descriptions

- **85r1:** the AI description says eight paragraphs and 33 lines. Typed: nine paragraphs, 35 lines counting the right-set line and the centred closing line.
- **86v6:** the AI description says 40 lines in five paragraphs. Typed: 45 lines in four.
- **87r:** described as paragraphs of 9 and 6 lines. Typed and seen: 10 and 6.
- **93v:** described as nine lines. Typed and seen: 10.
- **Photograph 164** is filed as 90r; the page it shows is the one typed as f90v2 (two paragraphs of four lines).
- **Photographs 170 and 171** are both filed under 95v; 170 is typed f95v2 and 171 is typed f95v1.
- **Photograph 162** is typed f89v2; the left panel of 163 is typed f89v1.
- **Photograph 178** shows one panel of 101v only; the typed page has 18 labels and gaps marked "???" that belong to a part not in the photograph.
- **pass_5_text.txt** leaves out the nine-circle page (fRos), which is open and photographed.
- **100r:** two jars, not more: one at the top left and one beside row 3.
- **101r:** three jars, the third a small plain one among the plants of the bottom row.

### 5. Looked for and not seen

- Any writing on or inside a recipe jar. None on 27 jars.
- Any label written on a leaf. None.
- Any sign that the pieces in one row are parts of one plant. None; neighbours differ.
- A recipe drawing that is plainly the same drawing as a big plant. Only loose likenesses (part 1c).
- The "d" and "dal/dar" family of 75v among the recipe jar words. Not there.
- A column of single signs. None.
- The two rare signs of lead 21. Not in the typed text here.
- A ground strip under a style A plant. None.
- A link from the typed order of the nine-circle labels to places on the page. I could not make one beyond the group of ten.
- Any sign in the text of 101r of why it has no labels. Its word mix is like its neighbours'.

### 6. Three things the next reader should watch for

1. Words containing "eo", page by page, with gathering and scribe beside them. If the starred pages by other scribes are also high, lead 37 is about where in the book a page is, not about plants or recipes.
2. Whether a word ending in "m" sits at the true end of a line on the photograph, not only in the typed text (lead 39). Long text pages with no drawings are the clean place to count.
3. Paragraph counts against margin stars, done on the photograph, and any page that pairs off with one neighbour on the same sheet as 86v5 and 86v6 do (lead 38).

AI wrote this, and no person has checked it.

---

## Pass 6: Starred text pages, folios 103 to 115, with the back cover and edges

Reader: Claude (Fable 5.2). Counts are in `results/relay_pass6_checks.json` and `results/relay_pass6_checks2.json` (programs `src/relay_pass6_checks.py` and `src/relay_pass6_checks2.py`). Enlarged pieces of the left margins are in `results/relay/scratch_6`. Everything here is a lead, not a finding. Unless I say otherwise, each measure was chosen after looking.

### 1. Coverage

- Photographs seen at full size: **25 of 25**. For each of the 18 text pages I also cut two enlarged pieces of the left margin (36 pieces) and counted the stars on those.
- Text read: all 893 lines of `pass_6_text.txt` (18 pages, 873 text lines, 8,726 words, 232 typed paragraphs). All 18 pages are typed as style B, scribe 3, one gathering.
- Also read: NOTES.md, WHOLE-LOOK.md, the AI descriptions and the catalogue entries for these pages.
- Not seen, because they are not in my lists: leaves 105 and 114 and folio 116. I opened nothing held back.

### 1a. Fresh-eyes line for each photograph

Every text page is one column of writing with a column of small 7 or 8 pointed stars down the left margin, and no other drawing. "Red" below means a red dot in the middle of the star unless I say "whole star". "Pale" means a pale yellow or empty middle. "Tailed" means a thin curling stroke hangs from the star.

- **103r**: 19 stars, red ones painted over the whole star, some left unpainted; only the last has a tail. Brown stain top right, greenish stain along the top edge.
- **103v**: 14 stars, red and pale in turn, none tailed. The stain of 103r shows mirrored at the top left. Stars of the next page show at the right edge.
- **104r**: 13 tailed stars, one beside each of 13 paragraphs. The first red ones are whole-star red. Text stops about three quarters down.
- **104v**: 13 tailed stars, red and pale in turn, one per paragraph.
- **106r**: 15 large tailed stars, red and pale in turn, one per paragraph, and one tiny extra star above the third.
- **106v**: 14 tailed stars for 15 paragraphs. The eighth paragraph has none.
- **107r**: 15 tailed stars for 14 paragraphs. Three dots beside the eleventh star. A round hole at the right.
- **107v**: 15 short-tailed stars, one per paragraph. Three short strokes by the first star. The same hole, mirrored.
- **108r**: 16 tailed stars for 14 paragraphs; red ones are whole-star red, three are unpainted, no steady turn-taking. Writing is smaller and tighter than on 104r.
- **108v**: 16 tailed stars for 7 paragraphs. The lower two thirds is solid text with stars carrying on down the margin. Thin pen strokes join six of those stars to the start of a line. The last line is short and set to the right.
- **111r**: 17 tailed stars for 6 paragraphs. One block of 30 lines fills over half the page, with 11 stars beside it; the first three are crammed within four lines.
- **111v**: 19 stars, mostly without tails, for 8 paragraphs. The top block is 25 lines with 10 stars beside it. Stars sit about a line above the line they go with.
- **112r**: 12 tailed stars for 11 paragraphs. The right third of the page is blank where the skin's edge curves in.
- **112v**: 13 tailed stars, one per paragraph. The top stars sit far out in the margin where the edge curves in.
- **113r**: 16 tailed stars for 16 paragraphs, but not one each (see the table). The page opens with a doubled tall sign. Two pin holes in the left margin, an oval hole at the right edge.
- **113v**: 15 tailed stars, red and pale in turn, one per paragraph. The holes of 113r, mirrored.
- **115r**: 13 stars, one per paragraph; the second has no tail and no paint. The writing turns paler and browner from the sixth paragraph down. Several small dark holes.
- **115v**: 13 tailed stars, red and plain in turn, one per paragraph. Stretched, bracket-like tall signs open most paragraphs. A pale pasted patch at the left edge, small holes at the right.
- **Back flyleaf, front side**: blank creased paper. Nothing written.
- **Back flyleaf, back side, with the inside of the back cover**: blank paper on the left. On the right, a modern pencil note in English (see part 4).
- **Head, tail and fore-edge**: the edges of the leaves, in uneven bundles, with folded sheets standing out. I could not count leaves or tell gatherings apart with any confidence.
- **Spine and back cover**: plain pale skin, no writing.

### 1b. Lead 1 worked through: stars against paragraphs, page by page

"Typed" is the number of paragraphs in the typed text. "Visible" is my count by eye of blocks that are set apart (a short last line before, and a new start). On these pages the two came out equal every time.

| Page | Stars | Typed paragraphs | Visible paragraphs | Lines | Lines for each star | How they differ |
|---|---|---|---|---|---|---|
| 103r | 19 | 18 | 18 | 54 | 2.8 | 2 stars with no paragraph, 1 paragraph with no star |
| 103v | 14 | 13 | 13 | 46 | 3.3 | 1 star with no paragraph |
| 104r | 13 | 13 | 13 | 45 | 3.5 | none |
| 104v | 13 | 13 | 13 | 44 | 3.4 | none |
| 106r | 15 (and 1 tiny) | 15 | 15 | 47 | 3.1 | the tiny star sits at the last line of paragraph 2 |
| 106v | 14 | 15 | 15 | 47 | 3.4 | 1 paragraph with no star |
| 107r | 15 | 14 | 14 | 51 | 3.4 | 1 star with no paragraph |
| 107v | 15 | 15 | 15 | 49 | 3.3 | none |
| 108r | 16 | 14 | 14 | 50 | 3.1 | 2 stars with no paragraph |
| **108v** | 16 | 7 | 7 | 53 | 3.3 | 9 stars with no paragraph |
| **111r** | 17 | 6 | 6 | 54 | 3.2 | 11 stars with no paragraph |
| **111v** | 19 | 8 | 8 | 51 | 2.7 | 11 stars with no paragraph |
| 112r | 12 | 11 | 11 | 45 | 3.8 | 1 star with no paragraph |
| 112v | 13 | 13 | 13 | 47 | 3.6 | none |
| 113r | 16 | 16 | 16 | 51 | 3.2 | 1 paragraph with no star and 1 paragraph with two |
| 113v | 15 | 15 | 15 | 49 | 3.3 | none |
| 115r | 13 | 13 | 13 | 45 | 3.5 | none |
| 115v | 13 | 13 | 13 | 45 | 3.5 | none |
| All | 268 | 232 | 232 | 873 | 3.3 | |

My star counts equal the older catalogue's on all 18 pages. I counted before re-reading its numbers, but I had read them once, so this is not a blind count.

**Where exactly they differ.**

- **Star with no paragraph, on the ordinary pages (8 stars).** 103r: beside line 2 of paragraph 3, and beside line 3 of paragraph 14. 103v: line 2 of paragraph 7. 107r: line 4 of paragraph 4. 108r: line 3 of paragraph 3, and about line 3 of paragraph 12. 112r: line 5 of paragraph 1. 113r: line 4 of paragraph 16. In every case the line above is full width, so there is no visible break. Five of the eight lines begin with a tall sign (lead 44).
- **Paragraph with no star (3).** 103r paragraph 16, 106v paragraph 8, 113r paragraph 9. Each is a clear block with a short line above it; two of the three start with a tall sign. The red and pale turn-taking of the stars runs on unbroken past each gap, so no star was lost there.
- **Typed breaks I could not see: none.** All 232 typed paragraphs are visible as blocks. By word count, 77 of them end in a line that is not much shorter than usual (0.8 of the page's middle line length or more), so for those the break rests on the tall first sign and the star more than on white space.
- **108v.** Stars 1 to 6 stand at the heads of paragraphs 1 to 6. Two more sit inside paragraph 6 (10 lines). Star 9 is at the head of paragraph 7 (24 lines), and seven more run down beside it at about lines 5, 8, 11, 15, 18, 21 and 23. Six of these have a thin stroke drawn from the star to the start of one line. Only 2 inside lines on the page begin with a tall sign.
- **111r.** One star at the head of each of the 6 paragraphs. Ten more beside paragraph 2 (30 lines), one more inside paragraph 3 (8 lines). Only 2 inside lines begin with a tall sign.
- **111v.** Ten stars beside paragraph 1 (25 lines). One at the head of each of paragraphs 2 to 8. One more beside line 2 of paragraph 4 and one about line 4 of paragraph 6. Only 3 inside lines begin with a tall sign.

I am sure of the star counts. I am sure of which paragraph each star belongs to on the ordinary pages, and within about one line of where each star sits inside the long blocks.

**Kind of star, star by star.** Size is the same within a page to my eye, apart from the tiny extra on 106r and a larger, brighter thirteenth star on 113r. Number of points is 7 or 8; I did not count points on every star.

- Red and pale in strict turn on 13 pages: 103v, 104v, 106r, 107r, 107v, 111r, 111v, 112r, 112v, 113v, 115v (starting red) and 106v, 113r (starting pale).
- One slip in the turn-taking: 104r (stars 3 and 4 both red), 108v (stars 8 and 9 both pale), 115r (stars 5 and 6 both red, the same place where the writing turns paler).
- No steady pattern: 103r and 108r. On these two the red is a wash over the whole star and several stars are unpainted.
- Tails: none on 103v; one on 103r; few and short on 111v; on every star of the other pages except the second on 115r.

**Does the kind of star go with anything countable in its paragraph?** Three tests, chosen after looking, on the 229 stars that stand at a paragraph head (116 red). Colours were shuffled inside each page 5,000 times.

| Measure | Red stars | Other stars | Shuffles giving a gap as big |
|---|---|---|---|
| Words in the paragraph | 37.0 | 38.5 | 3,856 of 5,000 |
| First sign of the paragraph is "p" | 55 in 100 | 58 in 100 | 3,950 of 5,000 |
| Last word ends in "y" | 41 in 100 | 50 in 100 | 890 of 5,000 |

Nothing there. With strict turn-taking on most pages, the colour is in effect "odd or even paragraph", and the text does not follow it.

### 1c. Near-repeats (asked for; nothing of the outside reader's was loaded)

By eye the pages are full of them: "qokeedy qokeedy qokeedy" on 108v, "sheol sheol sheol" on 104v, "okal ... okal" on 107v. The same word comes twice running in a line 72 times (20 of those are "qokeedy" or "qokeey").

Counts, with my own definitions. "Exact" means the same word is among the 25 words before. "Near" means exact, or one sign different, or the same but for the last two signs. That definition of "near" is loose, and it is mine.

| | Seen | Same page with its word order shuffled |
|---|---|---|
| Exact, in 100 words | 12.5 | 10.3 |
| Near, in 100 words | 48.5 | 45.8 |

So most of the repeating is the small word stock of each page. Word order adds about 2 in 100. Page by page the exact rate runs from 3.7 (115v) to 17.9 (108v).

Do repeats stop at paragraph breaks? Near pairs in every 1,000 pairs of words:

| Which two lines | Near pairs in 1,000 |
|---|---|
| Same line | 44 |
| A line and the line above, inside a paragraph | 43 |
| The same kind of line and a line 10 or more lines away | 37 |
| First line of a paragraph and the line above it | 28 |
| First line of a paragraph and a line 10 or more lines away | 26 |
| Last line of a page and first line of the next (1,231 pairs only) | 29 |

My first check said repeats fall sharply at a break (43 against 28; no shuffle of 2,000 matched it). The second check shows why: the first line of a paragraph is unlike every line (words with "p" or "f" are 14 in 100 there and under 1 elsewhere). Set against far-away lines, a line shares 14 in 100 more with the line above inside a paragraph, and 8 in 100 more across a break. **So repeats weaken a little at a break; I cannot say they stop.** A line's last word is never the next line's first word (0 of 855; about 6 expected), which fits the known habit of special words at line ends and line starts.

### 1d. Sheet make-up: what bears on page order

- Folio numbers run 103, 104, 106, 107, 108, 111, 112, 113, 115 at the top right, in a later hand.
- Stains carry through: the brown stain at the top right of 103r is mirrored on 103v, and a greenish stain at the top edge is on 103r, 103v, 104r and 104v. Holes match front to back on leaves 107, 113 and 115.
- **No paragraph visibly runs from one page to the next.** Every one of the 18 pages starts a typed paragraph, with a tall first sign (or the doubled tall sign on 113r) and a star at the first line. On 7 pages the last line is full length (103v, 104r, 107r, 108r, 112r, 112v, 113v), so a run-on there cannot be ruled out by line length alone.
- 108v and 111r face each other at the middle of the gathering. They are the two pages with long star-crowded blocks, and their words are very alike (lead 47).
- The pencil note inside the back cover says that some gatherings at the beginning and end were resewn, and that guards were added at the beginning and end, with a date in 1967. So the sewing at this end of the book is modern in part.

### 2. Verdict on every inherited lead

- **1 (stars and paragraphs come apart on folios 108 and 111, and the words change there too):** the star part is **supported here**: 16, 17 and 19 stars against 7, 6 and 8 paragraphs on 108v, 111r, 111v, by my own count on enlarged pieces. The word part is **contradicted in part**: the first word family is 15.8, 12.5 and 7.4 in 100 on the three pages against 6.9 on the other 15, but 108r (16.8) and 103r (15.2) are just as heavy with only 2 extra stars each, and on 111v the heaviness sits only in the long top block (9.8 against 2.6 in the short paragraphs below). Pages against the word link: 108r, 103r, 103v, 111v's lower half.
- **2 (returning plants read like recipe pages):** cannot tell. The six words make 0.5 to 2.9 in 100 here. No pages checked for the lead itself.
- **3 (folio 58):** cannot tell. No pages checked.
- **4 (bathing pages):** cannot tell. No pages checked. The two short words make 0.4 to 3.1 in 100 here.
- **5 (two kinds of style B plant page):** cannot tell (no plant pages). The same swing shows in one scribe here: first family 2.5 (104r) to 16.8 (108r).
- **6 (labels start with one sign):** cannot tell. No labels on these pages.
- **7 (creature pages and the commonest word):** cannot tell. No drawings. The word is 0.9 in 100 here.
- **8 (folio 67r and twelve):** cannot tell. No pages checked.
- **9 (label words are rare and not reused beside them):** cannot tell. No labels.
- **10 (no word on a jar):** cannot tell. No jars.
- **11 (pages the story round could not fit):** cannot tell. No pages checked.
- **12 (words with "e" go by gathering or sheet):** mixed here. The two sides of a leaf mostly agree (107: 32 and 33; 108: 60 and 65; 106: 43 and 34; 113: 44 and 38). The two leaves of a sheet do not (leaf 107 at 32 against leaf 112 at 47 to 50). Pages against "sheet": 107r, 107v against 112r, 112v; 111r (63) against 111v (46).
- **13 (words ending in "m" come in whole sheets):** mixed. Counted as lines ending in such a word, as pass 4 asked: leaf 103 is low on both sides (9 and 11 in 100 lines) and every other page is 16 to 33. But inside a sheet the pages do not agree: 115r is 16 and 115v is 33. Pages against: 115r against 115v; 107v (16) against 107r (24).
- **14 (short closing lines use rare words):** contradicted here. Once-only words are 49 of 299 (16 in 100) in short closing lines, 78 of 464 (17) in the last two words of paragraphs, and 1,061 of 7,137 (15) in all other lines. The one right-set line (108v) is five words, none once-only. Pages against: all 18.
- **15 (a paragraph with no tall first sign is usually not set apart):** contradicted here. 26 of 232 typed paragraphs do not start with a tall sign. All 26 are visible blocks, and 25 of the 26 have their own star (the one without is 103r paragraph 16). The stars are a second witness that these breaks are real. Pages against: 103r, 103v, 104r, 104v, 108r, 111r, 112r, 112v, 113v, 115r, 115v.
- **16 (a separate "g" stroke at line ends):** cannot tell. 10 of 873 lines end in a word with final "g"; no page stands out.
- **17 (style B plant pages in two mixes by leaf):** cannot tell; see lead 5.
- **18 (scribe 5 pages heavy in "eo"):** cannot tell for scribe 5. These scribe 3 pages run 4.0 to 16.8 in 100 (mean 9.7), near the book's 8.1.
- **19 (style A plant at the right, style B centred):** cannot tell. No plants.
- **20 (oversized first signs only on style A):** contradicted here. All pages are style B. 113r opens with a doubled tall sign that the typed text gives a special code, and 115v has stretched, bracket-like tall signs over the first words of most paragraphs. Pages against: 113r, 115v, 115r.
- **21 (two rare signs only on 57v and 66r):** cannot tell. Neither code occurs here. The sign "x" is in 10 words spread over 8 pages, so it is not kept to that one sheet.
- **22 (leaf 58 marked out by "al" and "ar" endings):** supported as far as these pages go. They run 8.4 to 19.5 in 100, nowhere near 29. No pages against.
- **23 (zodiac leaf 73 against 70 and 71):** cannot tell. No pages checked.
- **24 (writing in rings is label-like):** cannot tell. No rings and no labels. For the record, words starting "ot" or "ok" are 14.4 in 100 in these paragraphs (4.8 on 115r to 22.5 on 113v), a little above the book's 11.2.
- **25 (moon wheel heavy in "y" starts):** cannot tell for the wheel. The caution in it is supported: here "y" starts 146 of the 641 lines that do not open a paragraph (23 in 100) and 1.6 in 100 of words elsewhere. See lead 48.
- **26 (the same odd numbers on different wheels):** cannot tell. Star counts here are 12 to 19, with 17 once (111r). I would not read anything into that.
- **27, 28 (bathing pictures, words and sheets):** cannot tell. No pages checked.
- **29 (the two pages that make one picture across the fold have the most alike text):** supported here in kind. 108v and 111r face each other across the fold at the middle of the gathering and are the second most alike of 153 pairs (0.85). The other face of the same sheet, 108r with 111v, is among the least alike (0.52, rank 141). Against: the other sheets show nothing like it (same-face pairs rank 8, 24, 33, 51, 65, 90).
- **30 (labelled-figure pages low in "ot" and "ok"):** cannot tell. No labels.
- **31 (as many words as figures in each bay):** cannot tell. No pages checked.
- **32 (jar words on 75v):** cannot tell. No pages checked.
- **33 (number and length of paragraphs go with the kind of picture):** cannot tell as stated (no pictures). One point against reading too much into paragraph counts: with no picture at all, pages here run from 6 to 18 paragraphs.
- **34 (labels almost never start with "q"):** cannot tell. No labels.
- **35 ("pol" opens paragraphs):** supported here. 37 of 232 paragraphs open with a "pol" word, and only 5 "pol" words stand anywhere else. 113v has 6 of 15 and 111v 5 of 8. Pages against: 104r, 106r, 115r have none.
- **36 (columns of single signs):** cannot tell. None seen. Single-sign words are 2.5 in 100 here and are scattered.
- **37 ("eo" splits late style A pages from early ones):** supported here, on the question pass 5 left. These pages are late in the book and by another scribe, and they are not high in "eo" (mean 9.7, highest 16.8, against 26 on the late style A plant pages). So the high "eo" is not simply "late in the book". Pages against: none, though 113r (16.8) and 104r (15.0) reach the bottom of the late style A range.
- **38 (two text-only panels are a pair apart on their sheet):** supported here in kind, on another sheet: 108v with 111r, as under lead 29. No pages checked for the fold-out itself.
- **39 (a word ending in "m" is the last word of its line in style B):** supported here, less strongly than pass 4 found. 200 of 245 such words end a typed line (82 in 100). There are no drawings on these pages to break a line, so the other 45 are truly inside lines; most stand one or two words before the end. Pages with most inside a line: 108r (7 of 19), 111r (7 of 22), 113v (7 of 17).
- **40, 41, 42 (recipe jars, jar words, one label for each piece):** cannot tell. No pages checked.
- **Unnumbered lead (ground strip only on style B):** cannot tell. No plants.

### 3. New leads

**43. The stars keep their own steady pace down the page, whatever the paragraphs do.**
What: stars for each page run from 12 to 19; paragraphs run from 6 to 18. There is one star for every 3.3 lines on the 15 ordinary pages and one for every 3.0 lines on 108v, 111r and 111v. On those three pages the stars carry on at the usual spacing beside text that has stopped breaking into paragraphs. On 108v six of them are tied by a pen stroke to the start of a particular line.
How surprising: on ordinary pages it is no surprise, since a paragraph is about three lines and each has a star. The news is only the three pages: 31 extra stars, evenly spaced.
What could explain it away: the three pages are one sheet. The stars may have been drawn first, at a habitual spacing, on pages ruled for short items, and the text then written without breaks. Or the text has items that the scribe did not set apart, and the strokes on 108v show someone marking where they start.
Test: two blind counters mark the line beside each star on the three pages. Then ask whether the gaps between stars are more even than paragraph lengths are on the ordinary pages, and whether the marked lines share anything in the typed text (first sign, first word) that other lines in the block lack. Only 7 inside lines on the three pages begin with a tall sign, so "tall sign" cannot be what the 31 stars mark.

**44. On ordinary pages, a star inside a paragraph usually stands at a line that begins with a tall sign.**
What: 8 stars on the 15 ordinary pages stand beside a line inside a typed paragraph. Five of those lines begin with a tall sign. Of all 504 inside lines on those pages only 32 do.
How surprising: by a plain count, about 4 in 100,000. But I placed the stars by eye, a star can sit a line high or low, and I chose the measure after seeing the first cases.
What could explain it away: these five may be true paragraph starts that happen to follow a full line, so the typed text under-counts paragraphs by a handful. That would make the stars the better guide to breaks, not a puzzle.
Test: blind counters place each star on a line; the count is then redone. The other 27 inside lines that begin with a tall sign have no star, which the test should also report.

**45. Equal totals hide mismatches: three paragraphs have no star.**
What: 103r paragraph 16, 106v paragraph 8 and 113r paragraph 9 have no star, though each is a clear block. On 113r the totals still agree (16 and 16) because the last paragraph has two. The red and pale turn-taking is unbroken at all three places.
How surprising: small, but it matters for anyone testing lead 1 by totals alone.
What could explain it away: the star painter working down the margin by rhythm and not by reading the text.
Test: any stars-against-paragraphs test should match star to paragraph one by one, not compare totals.

**46. How the stars are painted goes by page, and it follows nothing in the text.**
What: 13 pages have red and pale stars in strict turn; three have one slip; 103r and 108r have whole-star red wash, unpainted stars and no pattern. Tails are missing on 103r, 103v and most of 111v. On 115r the one slip (stars 5 and 6 both red) falls where the writing itself turns paler.
How surprising: the three tests in part 1b found no tie between colour and paragraph (length, first sign, last word).
What could explain it away: painting done in sittings, page by page. 103r and 108r are on different sheets, so it is not one sheet.
Test: none needed for the text. For the make-up of the book, a blind sorter could group the 18 pages by star style and see whether the groups follow sheets or the faces of sheets.

**47. One heavy stretch of words runs from 108r through 108v and 111r into the top block of 111v, across the fold at the middle of the gathering.**
What: words containing "ed" are 36 and 32 in 100 on 108r and 108v, 27 on 111r, and 15 on 111v. Inside 111v the long top block has 18.6 and the short paragraphs below it 7.3. Inside 111r the long block has 30 and the short paragraphs 18.5. The other 14 pages run 9 to 24. 108v and 111r are the second most alike of 153 pairs of pages.
How surprising: moderate. It is one sheet, but the change falls part-way down a page (111v), not at the edge of the sheet.
What could explain it away: one sitting; a long unbroken block may simply repeat more common words. I chose "ed" because earlier passes used it.
Why it matters: it fits these two pages having been written one after the other while they lay side by side, as lead 29 found for a bathing sheet. It also means lead 1's "word change" belongs to this stretch of writing, not to the star mismatch as such.
Test: fix "ed" share; score every paragraph in page order from 107v to 112r; ask whether there is one step up and one step down, and where.

**48. "y" starts lines, and most of all the last line of a paragraph.**
What: lines that begin with "y": 4 of 232 first lines of paragraphs, 43 of 186 second lines, 37 of 223 middle lines, 66 of 232 last lines.
How surprising: the line-start habit is known outside and pass 4 saw it. The extra on last lines (28 in 100 against 17 for middle lines) is about a 1 in 300 event by a plain count; I looked at four places, after seeing the first number.
What could explain it away: last lines are short, and a short line may begin differently for reasons of spacing.
Test: the same count on the bathing pages and the fold-out text pages, fixed in advance.

**49. Near-repeats are mostly the page's small word stock; closeness in the line adds little, and a paragraph break dims it without stopping it.**
What: see part 1c. Exact repeat within 25 words: 12.5 in 100 seen, 10.3 with word order shuffled inside the page.
How surprising: less than the pages look by eye.
What could explain it away: my definition of "near" is loose; a tighter one could show more.
Test: fix the definitions first; compare a line with the line above and with far lines, separately for first lines of paragraphs, across all long text pages.

### 4. Corrections to the page descriptions

- **All 18 text pages**: the AI descriptions say "a star at the start of each paragraph". That is true of only 7 pages (104r, 104v, 107v, 112v, 113v, 115r, 115v), and of 106r but for one tiny extra star.
- **108v**: described with about 14 paragraphs. I see 7 paragraphs and 16 stars; the last paragraph is 24 lines.
- **111r**: described with about 14 paragraphs. I see 6 and 17 stars; the long paragraph is 30 lines.
- **111v**: described with about 15 paragraphs. I see 8 and 19 stars.
- **103r**: 18 paragraphs and 19 stars, not 19 paragraphs.
- **104v**: 13 stars, not 14.
- **106v**: 15 paragraphs and 14 stars.
- **113v**: 15 paragraphs and 49 lines, not about 13 and 46.
- **115r**: 13 paragraphs and 45 lines, not about 14 and 48.
- **115v**: 13 paragraphs and 45 lines, not about 11 and 40.
- **Inside back cover**: the description says the pencil note was not read. It can be read in the main: some gatherings at the beginning and end were resewn with new thread; the cover is held with leather thongs; guards were added at the beginning and end; a date in 1967 and initials follow.
- **Catalogue, 115v**: it says a pasted patch covers part of one star. I see the patch at the left edge beside the sixth and seventh stars; I am not sure it covers any of a star.
- **Catalogue, 115r**: the change of ink after the fifth paragraph is there, and the star colours slip at the same place.

### 5. Looked for and not seen

- Any drawing other than the stars, and any label: none.
- Any tie between star colour, tail or size and the paragraph beside it: none in three tests.
- Any paragraph running over from one page to the next: none visible.
- Any typed paragraph break that cannot be seen on the page: none.
- Columns of single signs (lead 36), the two rare signs of lead 21, a cluster of line-end "g": none.
- A sheet-wide habit for "m" endings or for words with "e": not here; leaves agree more than sheets.
- Rare words in closing lines (lead 14): not here.
- On the edge photographs, anything that shows which sheets belong to which gathering: I could not tell.

### 6. Three things the next reader should watch for

1. Match each star to its line, one by one, before counting anything. Totals hide mismatches (113r), and the typed paragraph marks miss a few starts that the stars catch.
2. Treat the first line of a paragraph as its own kind of line in every count. It nearly fooled the near-repeat check here.
3. On any sheet, compare the two pages that face each other across the fold with the two on the other face. Twice now (78v with 81r, 108v with 111r) the facing pair has been the most alike.

AI wrote this, and no person has checked it.

---

## After six passes: what survived

This ranks every lead, 1 to 49 and the unnumbered one, by what the six readers wrote in their verdict lines. "Supported" and "contradicted" mean what a reader saw on the open pages of one section. Nothing here is a finding. Nothing here is a forecast about any page that has not been opened.

A caution on the whole list: each lead was first seen by one reader who chose the measure after looking. Later readers knew the lead when they checked it. Agreement between passes is therefore weaker evidence than it sounds.

### Group 1. Supported by two or more passes and contradicted by none

For each, the line after the dash is what a fair test fixed in advance would be.

- **6 (labels start with "o" far more often than text does; passes 3, 4, 5; known outside)** — fix "first sign is o"; compare real labels with made-up labels drawn from the same page's text, matched for length; pass mark set before counting.
- **9, first half only (label words are rare; passes 1 to 5)** — fix "occurs once in the open book"; compare labels with text words of the same length, section by section; shuffle the label and text tags.
- **34 (labels almost never start with "q"; passes 4, 5)** — the same test as lead 6, with "first sign is q", counted once over every label in the book.
- **24 (writing in rings begins like labels; passes 3, 5)** — fix "starts ot or ok" and "starts o"; take label words out of the ring text first; compare rings with paragraph lines on the same pages by a shuffle of whole lines.
- **19 (style A plants stand at the right with a left column, style B plants are centred; passes 2, 3, 5)** — two blind sorters mark every plant page "left column" or not, without seeing the style; compare with style and scribe afterwards.
- **2 (the late plant pages read like the recipe pages; passes 1, 2, 5), now best taken together with 37** — choose the words from the recipe pages only, score both runs of plant pages with scribe held fixed, shuffle whole sheets.
- **37 (words with "eo" split late style A pages from early ones; pass 5, and pass 6 on the point that late pages by another scribe are not high)** — fix "contains eo"; score every style A page in book order; ask in advance whether the share climbs step by step or jumps once, and shuffle whole sheets.
- **22 (leaf 58 stands out for "al" and "ar" endings; passes 3, 4, 6; pass 5 found three pages that come close)** — fix the ending; place leaf 58 among all pages of the same length; pass mark is "outside every length-matched sample".
- **35 ("pol" opens paragraphs in style B; passes 4, 5, 6)** — fix "starts pol"; compare first words of paragraphs with first words of other lines and with all words, by style, with a shuffle of words inside each page.
- **39 with the line-end half of 13 (a word ending in "m" is usually the last word of its line in style B; passes 1, 4, 5, 6)** — fix "ends in m"; on text pages with no drawings, count line-final against not, and compare with the same words shuffled inside each paragraph; do style A separately on the photographs, where drawings break lines.
- **29 with 38 and 47 (two pages that face each other across a fold have the most alike text; passes 4 and 6, and pass 5 for a side-by-side pair)** — fix the likeness measure and the list of facing pairs from the sheet plan alone; compare each facing pair with the pair on the other face of the same sheet; shuffle pages within sheets.

### Group 2. Mixed, or supported by one pass only

Supported in part and contradicted in part:

- **1**: the star mismatch on 108v, 111r and 111v is firm (one pass, agreeing with the older catalogue). The tie to a change of words is contradicted in part (lead 47 gives a narrower version).
- **3**: leaf 58 looks like style A on two marks and like style B on others.
- **4**: the swing between bathing pages is real; neither "sheet" nor "picture" explains all of it.
- **5 and 17**: two mixes of style B plant page, by leaf (pass 2); later pages by another scribe fit neither, and one leaf disagrees with itself.
- **9, second half**: labels are not reused in the text beside them on plant, wheel and recipe pages; they are on the bathing pages and the nine circles (about 20 in 100).
- **10**: no word on any recipe jar (pass 5), but words sit inside the jars on 75v (pass 4).
- **12**: words with "e" follow something close to the leaf; "gathering" and "sheet" were each contradicted by three passes.
- **13, sheet half**: supported by passes 2 and 3, contradicted by pass 4, mixed in pass 6.
- **16**: line-end "g" is rare everywhere; it turns up where short pieces of writing end, not on one leaf.
- **31 and 42**: one label for each drawn thing on the pages where both could be counted; two pages against.
- **33**: paragraph count follows the picture on some sheets and not on others.
- **Unnumbered (ground strip only on style B)**: supported by passes 1 and 5, partly contradicted by pass 2 (30v).

Seen by one pass only, with nothing against so far:

- **8** (twelve of everything on 67r), **21** (two rare signs on one sheet), **23** (zodiac leaf 73), **25** (moon wheel and "y"; its own caution about line starts is supported by passes 4 and 6), **26** (repeated wheel counts), **27**, **28**, **30**, **36** (bathing), **40**, **41** (recipe jars), **43 to 46**, **48**, **49** (starred pages).

### Group 3. Contradicted

- **7** (creature drawings and the commonest word): contradicted by all five passes that could check it. It follows the leaf.
- **14** (short closing lines use rare words): contradicted by passes 2 and 6, weakly against in pass 4, weakly for in pass 5.
- **15** (a paragraph with no tall first sign is not set apart): contradicted by passes 2, 3, 5 and 6; mixed in pass 4. On the starred pages 25 of 26 such paragraphs have their own star.
- **18** ("eo" as a mark of scribe 5): contradicted by passes 3 and 5.
- **20** (oversized first signs only on style A): contradicted by passes 4, 5 and 6.
- **32** (jar words lean to "d"): holds on 75v only; contradicted for the recipe jars.

### Group 4. Never checkable in this relay

- **11** (pages the story round could not fit): no reader had the story round's material, so nobody could check it. Readers described the three places and nothing more.
- The picture halves of leads **4**, **27**, **33** and the counts in **8**, **26**, **31**, **42** all wait on two blind counters; one reader's by-eye counts cannot settle them.
- **40** cannot be checked further on the open pages: all ten are counted in pass 5. [Wording changed before publishing.]

### What the six passes agree on, in plain words

- The habits that held up are about **where a word stands** (labels, rings, line ends, paragraph starts) and about **which pages were written together** (leaf, facing pages, early or late in style A).
- The leads that fell were mostly ones that tied a word habit to **what is drawn** (creatures, jars, closing lines as titles).
- No pass found a word or word family that goes with one kind of drawn thing across sheets. The nearest case is lead 28 (one bathing sheet where pages with matching pictures have matching words), seen by one pass.

AI wrote this, and no person has checked it.
