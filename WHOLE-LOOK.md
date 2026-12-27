# The whole look: what stands out when the pictures and the words are read together

This is step 1 of round 15: one AI reader (Claude Fable 5.2) was asked to take in everything about the open pages at once and say what stands out. It ran out of room, so it is not the one-mind read that was planned. Its leads were handed to the relay that followed ([RELAY-NOTES.md](RELAY-NOTES.md)); the short version of the round is in [ROUND15.md](ROUND15.md).

**Everything here is a lead or an observation, not a finding.** The word lists and measures were chosen after looking, and no pass mark was set. Many of these leads were later checked, and some contradicted, by the relay.

How to read it: observations 1 to 8 here are leads 1 to 8 in the relay notes, where each one gets a verdict from every pass. The quick counts are in `src/wholelook_checks.py`, with their numbers in `results/wholelook_checks.json`. The typed-text file it mentions (`results/wholelook_text.txt`) is not published; it can be printed again with `src/loader.py`. Style A and style B are the book's two writing styles; a sheet is one folded piece of parchment (two leaves, four pages).

Nothing was changed from the reader's text below this header.

---

This is a list of observations and leads. None of it is a finding. No word is given a meaning, a sound or a translation.

## In short

- **The reader ran out of room.** I held the picture descriptions, the outside catalogues and the page word profiles in full, but **not** the full typed text, the full word list or most photographs. See "What was held in mind at once".
- The best lead: on the starred pages at the back, the three pages where margin stars stop matching paragraphs (folios 108v, 111r, 111v) are also among the pages with a different mix of common words.
- The second run of plant pages (folio 87 on) uses a handful of common words about three times as often as the first run, and at about the rate of the recipe pages.
- Folios 58r and 58v are typed as writing style A, but their words sit closer to style B and the sky pages than to the style A plant pages.
- Inside the bathing pages and inside the style B plant pages, the word mix swings a lot from page to page. It seems to follow the sheet of parchment more than the picture.
- I looked for pages with the same kind of drawing sharing rare words. **I did not see it**, in three separate quick checks.
- Every number below comes from one quick look with no pass mark. I ran 8 quick checks and picked some word lists after seeing the profiles, so expect some of these to fade.

## Observations, most promising and cheapest first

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

## Looked for and not seen

- Big plants that outside catalogues say look like a small recipe drawing: 13 page pairs share 0.31 rare words on average, against 0.56 for any plant page with any recipe page. No link.
- Plant pages with the same drawn feature (red-and-white berries, scaly cone head, star-shaped leaves, a face, two plants): shared rare words range from 0 to 0.76 against a usual 0.46. No pattern.
- Folio 39r and its near-copy on folio 95r: one shared rare word. Nothing.
- Picture counts (7, 12, 16, 28, 30) mirrored in lines or paragraphs: not seen, apart from the star counts above.
- A sharp change of words at folio 66r: not checked for lack of room.

## What was held in mind at once

- In full: the 161 picture descriptions, the outside catalogue summaries for 157 pages, the word profile of all 171 open pages, the summary counts, our findings page, the backlog and the last 60 rows of the tried list.
- **Not read:** the full typed text (written to `results/wholelook_text.txt`, 30,268 words, but it did not fit), and the word list beyond its first lines.
- Photographs: 12 pages seen small on 2 of the 27 contact sheets (folios 65r to 67v and 108r to 112v). **None at full size.** A separate picture checker was started on about 60 photographs; its report is not part of this page.
- So this is not the one-mind read that was asked for. A second pass with a fresh reader should start from the typed text and the sheets.

## Added after the picture checker reported

A separate AI checker (Claude Opus) looked at about 80 photographs, mostly small versions, without seeing the text results. I did not see those photographs myself. What bears on the list above:

- Observation 1: it counted 16 and 17 stars on folios 108v and 111r and said they do **not** sit one per paragraph there (a run of three stars beside one paragraph on 111r). On 104r, 112r and 113v they do. It also said the writing on 108r, 108v and 111r is smaller and more crowded than on 104r and 113v. This agrees with the catalogue and with the typed paragraph counts.
- Observation 4: its pool-or-tube sorting was pools on 75v, 78r, 78v, 81r, 81v, 84r, 84v; tubes on 76v, 77r, 77v, 79r, 79v; mixed on 75r, 82r, 82v. With that sorting the two short words average about 7.5 in 100 on pool pages and 4.8 on tube pages. Still tangled with the sheet.
- A new small lead: the only plants standing on a drawn ground strip or platform were on style B pages (39r, 43r, 95r, and a cup on 55r), none on the 17 style A pages it viewed. An outside study (reported on voynich.nu) already sorts the plants into two drawing groups, so this is probably known. Test: two blind counters mark "ground strip, yes or no" on every plant page, then compare with style, pass mark fixed first.
- Folio 67r: it counted about 12 sections and about 12 moon faces, agreeing with the catalogues and not with our description's "about sixteen" and "about ten".
- It would not bet on any small recipe drawing being a copy of a big plant, which fits the "not seen" result.
- On folios 84r and 84v it saw pools painted blue only, where the other bathing pools are green. Not checked against the words.

## Limits

- Quick looks, no pass marks, some word lists chosen after seeing the data.
- Scribe and sheet could explain observations 1 to 5.
- Short pages give rough numbers. The descriptions' counts are rough.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046
- Page notes: voynich.nu quire pages, https://www.voynich.nu/ ; Jorge Stolfi's catalogue, https://ic.unicamp.br/~stolfi/voynich/work/Notes/073/desc25e1.txt

AI wrote this, and no person has checked it.
