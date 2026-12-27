## 1. What I looked at

I saw all 27 contact sheets, and read the findings and all the typed text. I used no other tool, so every count below is by eye and is a lead, not a result; nothing here reads the book.

## 2. Does the text look salted?

**Overall:** the text does not look like a strong salt (a new key for each unit), but it could hide a weak one (a choice among allowed spellings).

- **Against a strong salt:** the same stock words (`daiin`, `chol`, `ol`, `ar`, `aiin`, `chedy`, `qokeedy`) and the same word-building rules run across sheets and pages. A new key per unit would scramble them.
- **Still possible:** what does change between units is the mix of endings and spelling variants. A setting that picks among allowed variants would look like that. So would a scribe's habits drifting from one sitting to the next.

**Sheet. 65 that something changes; 20 that it is a chosen setting.** (I am assuming the usual gathering layout for which leaves share a sheet.)

- For:
  - f17 and f24 both crowd in words ending `m` (f17r `daram`, `qodam`, `okchom`, `chotom`; f24r `ckham`, `okeem`, `sham`; f24v `opom`, `olom`, `qodom`).
  - f52 and f53 do the same (`qockhom`, `dchom`, `ytchdam`; `shom`, `cphom`, `choldam`).
  - f35 and f38 both write `d aiin` apart, in the typed text (f35v `d aiin d aiin dal s`; f38v `okeey d aiin`).
  - f11 and f14 both pile up `dy` (f11v `dy ddy`; f14v `dy dy dy`, `dydy odyd`).
  - f33 and f40 both lean on `okar`, `otar` and line-end `-am`.
- Against:
  - The `m` habit also turns up on f3, which is a different sheet. So the habits recur; they are not one per sheet.
  - A single sitting explains the sheet effect just as well.

**Page. 20.**

- The front and back of one leaf look alike: f3r and f3v, f24r and f24v, f58r and f58v (both full of `-al`, `-aly`, `-alam`: `qokalam`, `dalaldam`, `qokaly`).
- I see nothing that restarts at the page turn beyond what the sheet already sets.

**Paragraph. 60 that the first line is treated specially; 15 that the whole paragraph gets a new setting.**

- The first line packs in `p` and `f`. Examples: f76r `potchokor chcfhdy opshdy qolp chcphy chcphdy opshey qofshy opchdy`; f41v `pcheody qofcheepy ofchdy cfhekchdy`.
- These look like ordinary words with `p` or `f` where `t` or `k` usually sits (`qopchedy` beside `qokchedy`).
- From line 2 on, the paragraph looks like its neighbours.
- The first word is often a one-off: `fachys`, `kydainy`, `tydlo`, `pdychoiin`, `pysaiinor`, `pydchdom`.

**Line. 85 that the line edges are special; 25 that something restarts each line.**

- Line-first words often look like a common word with one sign stuck on the front: `dshedy`, `sshedy`, `yshedy`, `sokeedy`, `dchedy` (f75r, f76r); `dsheol`, `ssheodain`, `ycheain` (f108v).
- Words ending `m` close lines (f34r `kam`, `dam`, `oldam`, `tam`, `daram`).
- On f23r and f23v a stray `g` closes lines.
- Against: the middle of every line draws on the same stock of words, and no repeating key was found.

## 3. Eight ways a salt could have worked in the 1400s

**1. A table of spellings, one column per sheet**
- **The fixed part and the changing part:** fixed is a list giving each unit of the source several allowed written forms, like the code lists with spare forms already in use around 1400. What changes is which forms are favoured, one sheet at a time.
- **How the writer chose, and how a reader recovers it:** the writer takes the next column for each new sheet. The reader needs no key, because every form is in the list; the "setting" shows only as the sheet's dominant endings (`-m`, `-dy`, `-al`).
- **What it predicts that we can count:** two sheets differ by a few steady swaps of endings, and the same few "columns" come back on sheets far apart.
- **How a program would test it:** (1) build ending and beginning counts for each sheet; (2) for each pair, find the best set of at most three swaps; (3) check that the swaps chain (A to B, then B to C, gives A to C). Chance test: shuffle leaves among sheets within section, style and scribe.
- **What would kill it:** swaps help no more than on shuffled sheets, or likeness falls off smoothly with distance in the book (drift, not columns).
- **How sure:** 20.

**2. Each line grown from its first word**
- **The fixed part and the changing part:** fixed is a rule that makes each word from the one before. What changes is the first word of the line, which seeds it.
- **How the writer chose, and how a reader recovers it:** the seed is free, or is taken from the source. It is simply the first word of the line, in plain sight.
- **What it predicts that we can count:** likeness to the word before is highest early in the line and never crosses the line end. A line-first word is no more like the last word above it than chance.
- **How a program would test it:** (1) measure edit distance between neighbours by position in line; (2) compare line-first words with the line above. Chance test: shuffle whole lines within the page; and shuffle words within lines.
- **What would kill it:** likeness that is flat along the line, or a chain that survives shuffling. Note that nine memory ciphers already failed on the first half; this differs only by restarting each line.
- **How sure:** 15.

**3. A setting sign at the start of the line**
- **The fixed part and the changing part:** fixed is the method. What changes is one sign per line (`d`, `s`, `y`, `q`, `o`) written as the line's first sign, or out in the margin as on f66r, f75v and f76r.
- **How the writer chose, and how a reader recovers it:** from a short cycle or a table. The reader reads the first sign, sets up, and reads on from sign two.
- **What it predicts that we can count:** with its first sign removed, a line-first word becomes a common word far more often than chance (`dshedy` to `shedy`). Lines sharing a first sign share endings, even on different sheets.
- **How a program would test it:** (1) strip sign one from line-first words and count how many are now in the word list; (2) compare ending counts of lines grouped by first sign. Chance test: shuffle first-sign labels among lines of the same page; strip sign one from second words as a control.
- **What would kill it:** stripping helps no more than for second words, and the groups do not differ.
- **How sure:** 12.

**4. The paragraph's first word as the setting**
- **The fixed part and the changing part:** fixed is the method. What changes is one setting per paragraph, written as its opening word, which starts with a tall sign (`p`, `t`, `k`, `f`).
- **How the writer chose, and how a reader recovers it:** possibly from a list of setting words. Many openers are an `o`-word with a tall sign in front (`podaiin`, `polaiin`, `poraiin`, `tolkeey`, `kodaiin`, `tokar`), and labels are `o`-words too, so the list may be a wheel's labels.
- **What it predicts that we can count:** openers are rare elsewhere. With the tall sign removed they match label words more than chance. Paragraphs with the same tall sign share habits across sheets.
- **How a program would test it:** (1) list the openers; (2) strip sign one and match against all labels; (3) group paragraphs by tall sign and compare endings. Chance test: shuffle openers among paragraphs of the same sheet; use line-first words as the control list.
- **What would kill it:** no excess of label matches and no group difference.
- **How sure:** 10.

**5. Margin stars as setting marks (starred pages)**
- **The fixed part and the changing part:** fixed is the method. What changes is the stretch of text beside each star, set by the kind of star (dark-centred or pale, as the photographs show on f103r to f116r).
- **How the writer chose, and how a reader recovers it:** by alternating or cycling star kinds. The reader looks at the star.
- **What it predicts that we can count:** text beside dark stars differs in endings from text beside pale ones. On f108v, f111r and f111v, habits shift at star positions even with no paragraph break.
- **How a program would test it:** (1) two blind coders record each star's kind and its line; (2) compare ending counts by star kind. Chance test: slide the star sequence up and down the page.
- **What would kill it:** no difference, or coders who disagree on star kinds.
- **How sure:** 6.

**6. A wheel as the lookup table**
- **The fixed part and the changing part:** fixed is a wheel (twelve moon words on f67r, 29 labels, 30 labels). What changes is which label is "today's", set by month or day.
- **How the writer chose, and how a reader recovers it:** from the date of writing. The label would have to be written on the page, most likely as the first or last word.
- **What it predicts that we can count:** first or last words of pages match wheel labels beyond chance, and pages carrying the same label share habits.
- **How a program would test it:** (1) match page-first, paragraph-first and set-apart words against each wheel's labels, exact and with one sign changed; (2) group pages by matched label. Chance test: swap in label sets of the same size drawn from other pages.
- **What would kill it:** no excess of matches (earlier calendar tests found nothing).
- **How sure:** 5.

**7. A ring of signs turned to a start position**
- **The fixed part and the changing part:** fixed is a sign-for-sign ring like the 17-sign string on f57v. What changes is the start position, one per sheet or page. This is early for a disc, which is first described in the 1460s.
- **How the writer chose, and how a reader recovers it:** the start sign would be shown as a set-apart sign or word.
- **What it predicts that we can count:** two sheets relate by a rotation along that ring's order, so one of only 17 swaps fits each pair.
- **How a program would test it:** (1) take the f57v order; (2) for each pair of sheets score all 17 rotations. Chance test: 1,000 random orders of the same signs.
- **What would kill it:** the real order does no better than random ones. The shared stock words already speak against it.
- **How sure:** 4.

**8. A number counted off the drawing**
- **The fixed part and the changing part:** fixed is the method. What changes is a number per page (flower heads, leaves, roots, stars).
- **How the writer chose, and how a reader recovers it:** by counting the picture.
- **What it predicts that we can count:** the count predicts which endings dominate.
- **How a program would test it:** (1) blind counts under fixed rules; (2) relate the count to ending shares, with the sheet held fixed. Chance test: shuffle counts among pages of the same sheet type.
- **What would kill it:** no link. The two leaves of a sheet carry different plants yet share habits, which already speaks against it.
- **How sure:** 3.

## 4. Candidate salts you can actually see

Page lists come from small photographs and the typed text, and I am not sure of every one.

| What | Where I see it | Unit it would set | How to test |
|---|---|---|---|
| First word starting with a tall sign | Nearly every text page (f1r `fachys`, f2r `kydainy`, f9r `tydlo`) | Page or paragraph | Method 4 |
| Oversized first sign with a long bar | f7r, f10v, f14v, f20v, f21r, f35r, f56r, f76r, f78v | Page | Compare endings on pages with and without it, within a sheet |
| Two red marks in the margin | f1r | Book or gathering | One case only; record it, no test |
| Lone word set apart | f41v `keeredal`, f57v `dairal`, f65r `otaim dam alam`, f82r `oroldair` | Page | Match against wheel labels |
| Short last line set to the right | f1r `ydaraishy`, `dchaiin`; f22v `saiinchy daldalol` | Paragraph | Are these words rare elsewhere? Match against labels |
| Column of single signs | f66r (about 31 signs beside 32 lines, my count), f75v, f76r | Line | Does the sign predict the line's first sign or endings? Slide the column as the chance test |
| Column of short words | f66r (`rary`, `rals`, `qor`, …) | Paragraph or line | Do these words occur in the lines beside them? |
| 17-sign ring written four times | f57v | Sheet | Method 7 |
| Line-first stuck-on sign | f75r, f76r, f103r to f108v | Line | Method 3 |
| Line-end `m` or `g` | f3, f17, f24, f34, f52, f53; `g` on f23 | Line or sheet | Does a closing `m` go with a different next line? |
| Margin stars, dark or pale | f103r to f116r; three on f58r | Stretch of text | Method 5 |
| Twelve moon words | f67r | Month | Method 6 |
| 29 and 30 labels | Star wheels on f68r; ring pages f70v to f73v | Day | Method 6 |
| Count of flower heads | f16v (five), f33r (three), f55r (three), f40r (one) | Page | Method 8 |
| Place of the sheet in its gathering | All gatherings | Sheet | Do sheets at the same depth share habits across gatherings? |

## 5. Undoing a salt without knowing it

**Method A: best swap for each pair, then check the chain**

1. For each sheet, count word beginnings (first two signs) and endings (last two signs).
2. For each pair of sheets, search for at most three sign or ending swaps that make the counts most alike. Record the gain.
3. Fit the swap on rectos and score it on versos.
4. Check chains: the swap from A to B followed by B to C should equal A to C.
5. Chance test:
   - Rerun on sheets made by shuffling leaves within section, style and scribe.
   - Rerun on one sheet split in two at random (true gain is zero).
   - Plant a known swap in a copy of a real sheet and confirm it is found.
6. The real gain and the chain rate must beat both nulls.

**Method B: clumps or drift**

1. Use the sheet-by-sheet likeness table from the sheet test.
2. Fit likeness against distance in book order. A sitting effect gives a smooth fall.
3. Cluster what is left over. A small set of settings gives tight groups that include far-apart sheets, such as the `m` habit on f3, f17, f24, f52 and f53.
4. Chance test: make fake books by keeping the smooth fall and shuffling the leftovers; count how often they cluster as tightly.
5. Repeat with lines grouped by first sign and paragraphs grouped by tall sign, to see whether any visible mark names the clusters.

## 6. The one thing to do first

Run Method B on the open pages as stated exploration, with planted salts as the check. It uses numbers the project already has, and it answers the question that sits under all eight ideas: is the sheet effect a smooth drift (one sitting after another, no salt) or a few settings that come back? Before looking, write down the pass mark and plant each of the eight salt types into a copy of the text, so we know the test can see a salt when one is there. If the answer is drift, methods 1 and 7 drop out and only the line and paragraph ideas (2, 3, 4) are worth a planned test. Add it to the tests ledger either way.