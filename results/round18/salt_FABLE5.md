## 1. What I looked at

I read all 27 contact sheets (sheet_01 to sheet_27, covering the 161 photographed openings plus the binding shots), the full findings in section (b), and all 171 pages of the typed text.

## 2. Does the text look salted?

One general point first. The strongest anti-cipher fact in the findings — the signs are far too easy to guess, against 311 languages — cuts against any salt that scrambles sign-by-sign. A salt that re-randomised each line would push the text toward noise, and this text is the opposite: highly predictable. So if a salt exists, it must work at a coarse level: it changes *which spellings and word-shapes are preferred*, not each sign independently. That is exactly the kind of effect the project keeps finding ("spelling habits" that travel with physical units). Also, the absence of any repeating key of 2 to 120 signs fits a salt that resets at irregular text units (lines and paragraphs vary in length, so no fixed period would ever show).

**Sheet.** For: the planned test found the two leaves of one folded sheet share spelling habits far more than leaves on different sheets (17 of 19 sheets, p = 0.0001), with section, style and scribe held fixed; and folios 57v and 66r — the two halves of one sheet — carry both the 17-sign ring and the column of single signs, plus two signs seen nowhere else, as if key material was kept together on one physical sheet. You can see habit jumps riding leaf boundaries in the typed text: folios 26r and 26v are flooded with `chedy`, `qokedy`, `shedy`, `ytedy`, while their neighbours 25r/25v and 27r/27v in the same herbal run are `chol` / `chor` / `daiin` pages — the change follows the leaf, not the pictures. Against: "written in one sitting, sheet by sheet" explains the same data with no key at all, and the project's own follow-up (late plant sheets leaning toward recipe pages) smells of time-drift, not settings. How sure something is *set per sheet*: **60/100**. How sure that something is a deliberate salt rather than a work-session effect: nearer 30/100.

**Page.** For: labels turn up on their own page a little more than chance; the first word of nearly every page is an unusual, often unique, gallows-initial word (`fachys` on f1r, `kydainy` on f2r, `tsheos` on f3r, `koaiin` on f3v, `polyshy` on f7v) — a natural place to write a setting. Against: pages do not lean on their own favourite words more than ordinary prose does (1.26, inside the prose range), and the sheet test explains most page-level likeness better. How sure: **30/100** over and above the sheet effect.

**Paragraph.** For: `p` and `f` signs crowd the first line of a paragraph far beyond their share elsewhere — on the starred pages almost every paragraph opens with a p/t/f/k word (`pchedar`, `polchedy`, `tchedy`, `fcheokair` down f108r; `pdalshor`, `polshy`, `pchedy` on f75r), and these opening words are often rare or unique. That is what a written-in setting should look like: a special vocabulary confined to the slot where the setting lives. The 268 margin stars against 232 paragraphs, with stars pacing steadily beside solid text on f108v, 111r and 111v, hints that the real unit is a star-counted entry, not the visual paragraph. Against: fancy first lines are also just medieval decoration (big openers, flourished ascenders); decoration needs no key. How sure something changes at the paragraph: **55/100**; that it is a recoverable setting rather than ornament: maybe 25/100.

**Line.** This is the strongest unit in the data. For: the tie between neighbouring words is cut to a fifth or less at the line end, and the word-level tie does not cross a line break at all — wrapped prose does cross. Words ending in `m` pile up at line ends (`otardam`, `otam`, `ykam` ending lines on f33r; a bare `m` ends a line on f58r), and line-initial words lean on `y`, `d`, `s`, `o`, `q` (run your eye down f108v or f112r). So the line is a unit of *composition*, not just of layout: something starts fresh each line and something closes each line. Against: that something could be a drafting habit (compose a line, write it, start again) rather than a changed key; and line-final `m` could be a filler/terminator mark, which needs no key either. How sure something resets at the line: **85/100**. How sure the reset is a cryptographic setting: perhaps 25/100 — but this is the unit where a salt hunt pays best, because the behaviour is already proven and only its cause is open.

## 3. Eight ways a salt could have worked in the 1400s

The one genuinely period-attested model is the Italian cipher disc of 1467: one fixed pair of rings, plus an index letter that the writer changes mid-message and *writes into the ciphertext itself* so the reader can follow. Every method below keeps that discipline: the setting must be readable off the page.

**1. The paragraph's first word is the setting, not content.**
- **Fixed:** one sign table or disc for the whole book. **Changing:** the row or disc position, chosen per paragraph.
- **How chosen and recovered:** the writer picks a row and writes its name as the paragraph's opening word (which is why it starts with a gallows and is rare); the reader reads word one, sets the disc, reads on.
- **Prediction we can count:** paragraphs whose first words share a prefix (say `pch-` vs `tch-` vs `f-`) share body spelling habits *even on different sheets*; first words should be rare in running text (already half-known: label-like rarity) and the effect should survive stripping line 1 entirely.
- **Program test:** take all paragraphs with ≥3 lines; drop line 1; build a bigram profile per paragraph body; group by first-word prefix class; measure between-group separation. Chance test: reshuffle first words among paragraphs *within the same sheet, scribe and section* 10,000 times and ask how often shuffled grouping separates as well.
- **What would kill it:** no body-habit separation by first word once sheet is controlled; or first words turn out common elsewhere.
- **Sure: 25/100.**

**2. A per-line index sign (disc turned at every new line).**
- **Fixed:** the disc. **Changing:** its position, once per line, signalled by the line's first sign.
- **How chosen and recovered:** writer turns the disc to the sign he then writes first; reader does the same. This explains in one stroke why the word-tie dies at the line end — each line is enciphered under its own setting, so cross-line statistics decouple.
- **Prediction:** lines beginning with the same sign (`y-`, `d-`, `s-`, `q-`…) share internal sign statistics; the line-initial sign distribution should be flatter than word-initial distribution generally (a setting cycles; content does not).
- **Program test:** per line, drop word 1, compute sign-bigram profile; group lines by first sign; permutation test shuffling first signs across lines within page. Also test whether the `m`-ending predicts the *next* line's first sign (a "close and reset" handshake).
- **What would kill it:** no grouping; or line-initial signs explained fully by the known line-start vocabulary habit plus paragraph position.
- **Sure: 20/100.**

**3. One table row per sheet, with the master table on folio 57v.**
- **Fixed:** the 17-sign string — note it is written *four times with small variations* (`f` becomes `p`, a sign read as `I` becomes `c` between repeats): that is what variant rows of one table look like. **Changing:** which row, chosen per folded sheet, before writing either leaf.
- **How chosen and recovered:** the sheet's position in the gathering, or a mark on the sheet, picks the row; the reader keeps the ring page as the key card. Folios 57v and 66r being halves of one sheet, with the only column of single signs and two unique signs, fits a key sheet kept physically together.
- **Prediction:** sheets fall into a small number of habit clusters, and the sign-swaps that map cluster to cluster match the swaps between the four ring repeats (f↔p and friends). Number of clusters ≤ number of recoverable rows.
- **Program test:** cluster sheets by spelling-habit vectors (within scribe and section); for each cluster pair, find the best single-sign swap aligning their word lists; check it against the ring's repeat-to-repeat differences. Chance test: permute sheet membership of leaves and redo.
- **What would kill it:** clusters exist but no consistent swap family; or clusters track the writing order (quire sequence) smoothly, which is drift, not rows.
- **Sure: 20/100.**

**4. The gallows pattern of the first line encodes the paragraph setting.**
- **Fixed:** the system. **Changing:** a setting written as *which* tall signs (p, f, t, k), *how many*, and in what order appear in line 1 — the observed p/f crowding would then be key marks dressed as text.
- **How chosen and recovered:** the reader counts and reads the tall signs of line 1 before reading anything; they are easy to find at a glance, which a setting must be.
- **Prediction:** the line-1 gallows pattern predicts the rest-of-paragraph habits; delete all gallows-bearing words from line 1 and paragraphs become statistically more alike than deleting matched words elsewhere.
- **Program test:** encode each paragraph's line-1 gallows signature; regress body habits on it with sheet, scribe, section as controls; permute signatures within sheet for the null.
- **Kill:** signatures carry no information once "first lines are just decorated" is modelled (compare against paragraphs where line 1 has few gallows).
- **Sure: 20/100.**

**5. Margin and in-column single signs are a written key track.**
- **Fixed:** the method. **Changing:** a one-sign setting per line or block, written as the lone letters that actually exist: the columns on f66r (`y o s sh y d o f x …`), and the isolated single signs interleaved down f75v (`s l l o r s`) and f76r (`s d q o l k r`).
- **How chosen and recovered:** the reader matches each margin sign to its neighbouring line.
- **Prediction:** on pages that have the track, the adjacent single sign predicts the neighbouring line's habits; pages without a track behave like one fixed setting throughout; the alphabet of lone signs should match the alphabet of line-initial signs elsewhere (same settings, two ways of writing them).
- **Program test:** on f75v/76r group lines by adjacent lone sign and compare; null by shuffling the lone signs down the page. Then compare the lone-sign inventory to line-initial inventories book-wide.
- **Kill:** lone signs are random with respect to neighbouring text, or are shown codicologically to be later additions.
- **Sure: 15/100.**

**6. A counted drawing sets the page (count-off salt).**
- **Fixed:** the table. **Changing:** the row = the number of drawn things: 12 on f67r, 29 stars on one wheel, 30 figures a side on f73, leaves/roots on plant pages.
- **How chosen and recovered:** the reader counts the picture — unforgeable, unlosable, and exactly the sort of key a 15th-century owner could always recover.
- **Prediction:** pages sharing a count share habits across sections; labels on an N-thing wheel obey the row-N rules; plant pages with equal leaf-counts pair up.
- **Program test:** take the round-15 counts, regress page habit vectors on count with sheet controlled; null by permuting counts over pages. (Note the one count-test already run — passage length vs drawings on recipe rows — found nothing, but it tested length, not habits.)
- **Kill:** no habit covariance with any countable feature.
- **Sure: 10/100.**

**7. A calendar setting (month or day as the row).**
- **Fixed:** table plus the wheel pages as the key calendar. **Changing:** the date of writing, or the month a page belongs to; 12/29/30 are exactly month, moon-month, and degrees-per-sign counts.
- **How recovered:** from the wheel pages themselves; the twelve rim words on f67r would be the twelve row names.
- **Prediction:** habit clusters prefer k = 12 (or 29/30) over neighbouring k; the twelve rim words of f67r should resemble the paragraph-opening "setting" vocabulary, not label vocabulary.
- **Program test:** fit cluster counts k = 2…40 over pages, see whether 12/29/30 stand out above a permutation band; separately compare the f67r moon words' sign make-up to paragraph-initial words vs labels.
- **Kill:** no preferred k; moon words behave like ordinary labels. (The day-count search already found no 28/29/30 cycle, which bodes ill.)
- **Sure: 8/100.**

**8. Position in the gathering as the setting (leaf 1–8 picks the row).**
- **Fixed:** table. **Changing:** quire depth; recovered by the reader from the binding itself.
- **Prediction:** leaves at the same depth in different gatherings share habits.
- **Program test:** group leaves by depth within scribe and section; permutation over depth labels.
- **What kills it — and largely already has:** the project's own check after the sheet result pointed to the sheet itself, *not* depth in the gathering. It stays on the list only because that check covered Currier A plant pages alone.
- **Sure: 5/100.**

## 4. Candidate salts you can actually see

| # | Thing on the page | Where seen (examples) | Unit it would set | One-line test |
|---|---|---|---|---|
| 1 | First word of a page (rare, gallows-initial) | f1r `fachys`, f2r `kydainy`, f3v `koaiin`, f17r `fshody` | page | Do pages sharing a first-word prefix share habits across sheets? |
| 2 | First word of each paragraph | f108r `pchedar`/`fcheokair`/`polchal`, f75r `pdalshor` | paragraph | Group paragraph bodies (line 1 removed) by first word; permute within sheet |
| 3 | p/f crowding of the whole first line | f103r, f104r, f111r first lines | paragraph | Does the line-1 gallows pattern predict body habits? |
| 4 | The 17-sign string written 4 times with variant signs | f57v | sheet or section | Do its repeat-to-repeat swaps (f↔p) match swaps between sheet clusters? |
| 5 | Columns of single signs | f66r (two columns), f76r and f75v interleaved singles | line / block | Does the adjacent lone sign predict the neighbouring line's habits? |
| 6 | Column of lone short words | f66r `rary rals qor dary…`, f67r2 word stacks | page / wheel sector | Are these words setting-vocabulary (rare, o/y-heavy) or labels? |
| 7 | Margin stars on starred pages | f103r–f116r; steady pacing on f108v, 111r, 111v | entry (star-counted) | Re-cut text at stars instead of paragraphs; does the first-line effect sharpen? |
| 8 | Count of things drawn (12, 29, 30; leaves, roots) | f67r, f70v–73v wheels, plant pages | page | Habit vector vs count, sheet controlled, counts permuted |
| 9 | Twelve rim words by the moons | f67r right wheel | month-row name | Compare their sign shape to paragraph-initial words vs labels |
| 10 | Labels' near-universal `o-`/`y-` opening | f70v2 `otalalg ykary oty…`, f73r | label system | Is `o-` a detachable marker? Strip it and re-match labels to text words |
| 11 | [passage about a held-back leaf removed] | | | |
| 12 | Lone isolated line | f65r `otaim dam alam` (one line on an otherwise bare page) | sheet/section divider | Does text before vs after such dividers differ more than at matched random cuts? |
| 13 | Words inside vessels | f75v (ten jars, two words each) | block on bathing pages | Do jar words predict the habits of the paragraph beside them? |
| 14 | Line-final `m` words | f33r, f58r, widespread in Currier B | line (as a "close" mark) | Does `m` at line end predict the next line's first sign? |
| 15 | Quire/leaf position | whole book (binding photographs) | sheet | Depth-matched habit comparison — mostly ruled out already, finish the job in Currier B |

## 5. Undoing a salt without knowing it

**Method 1 — pairwise swap-matching between units.** If each sheet (or paragraph class) was written under a different row of one table, then some sign-for-sign substitution should map one unit's vocabulary onto another's. Steps: (1) fix the unit (start with sheets, since that effect is proven); (2) for each pair of units, search over small substitutions — single swaps and short cycles drawn from a restricted alphabet of confusable sign families (p/f, t/k, ch/sh, e-doubling, d/l) — maximising overlap of word lists or bigram profiles; (3) record the best swap and the improvement it buys over the identity mapping; (4) demand consistency: the swap A→B composed with B→C should approximate A→C, and units should fall into clusters connected by one coherent swap family. Chance test: build pseudo-units by shuffling whole lines across sheets within scribe and section, rerun the identical search, and use the shuffled improvement distribution as the null — the search will always find *some* swap, so only the excess over shuffled data counts. The transitivity check is the real discriminator: optimisation noise does not compose.

**Method 2 — skeleton collapse and recovery.** If a salt changes only part of each word (say the endings or one sign class), then collapsing the changing part should make units snap together. Steps: (1) propose a family of collapses (merge p/f/t/k into one symbol; strip final `-y/-dy/-m`; collapse e-runs to one e); (2) for each collapse, measure how much cross-unit word-matching improves (words shared between sheets, between paragraph classes) relative to within-unit matching; (3) the collapse that gains most cross-unit matches while losing least within-unit structure is the candidate "salted layer", and whatever it collapsed is the salt's footprint; (4) then try to *recover* the setting: train a simple classifier to predict the unit (which sheet, which paragraph class) from the collapsed residue — if the salt theory is right, the collapsed layer predicts the unit well and the skeleton predicts it poorly. Chance test: the same full pipeline on (a) line-shuffled pseudo-units and (b) planted controls — take a plain text, salt it yourself with a per-sheet row table, and confirm the pipeline finds the planted layer and recovers the planted settings before trusting anything it says about the book. Given the roughly 5,477 tests already run, both methods should be pre-registered with pass marks fixed in advance, and scored on units not yet burned.

## 6. The one thing to do first

Test the paragraph's first line as a setting-carrier, with the sheet controlled. It is the cheapest test that can separate "salt" from "sitting": the sheet effect is real but a work-session explains it, while a written, recoverable, per-paragraph setting would be the first result that a non-key story struggles with. Concretely: take every paragraph of three or more lines across the starred and bathing pages, remove line 1, build a spelling-habit profile from the body, group paragraphs by their first word's prefix class (and separately by their line-1 gallows pattern), and ask whether groups separate more than 10,000 reshuffles of first lines *within the same sheet, scribe and section* — so the known sheet effect can't masquerade as a key. Fix the pass mark in advance and run it once. If first lines carry nothing, methods 1, 2, 4 and 5 above all lose their best carrier at a stroke and the salt idea retreats to the sheet level, where "one sitting" stays the plain reading; if they carry signal, you have, for the first time, a candidate *written key track* — and folios 57v and 66r are the first place to go looking for its table. I'm not sure the salt is there at all — nothing above claims the book is read — but this is the unit where the text already behaves strangely, so it is where the question is cheapest to settle.