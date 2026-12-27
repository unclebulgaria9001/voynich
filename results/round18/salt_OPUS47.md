## 1. What I looked at

All 27 contact sheets (every opening photographed), the full findings in section (b), and the full typed text of the 171 pages.

## 2. Does the text look salted?

What speaks FOR a changing setting: the sheet-level spelling result (p 0.0001 / 0.0012); the absence of any repeating 2–120 sign key; the shift from Currier A to Currier B; and clear "edge" behaviour (line-end `m`; paragraph-start `p`/`f`; tie broken at line end). What speaks AGAINST: nothing in the text has yet been shown to reset at page or paragraph that is cleanly separable from scribe/style/sheet/sitting, and labels behave like a *word class*, not a per-unit setting.

Unit by unit:

- **Sheet.** Two bifolio halves share spelling habits — the strongest signal in the project. Compare f17r/f24v (one sheet, lots of `-dy`, `qok-`, `ched`) vs. f3r (`cham`, `-om`, `otal`) on another sheet in the same section. Confidence: **70/100** that *something* is fixed per sheet (whether salt or just one sitting is open).
- **Page.** Weaker. First words lean on `p`/`f`/`t` (`pchor`, `fachys`, `tshor`, `kchedy`), as if page openings have their own rule. Compare page-openers f1r `fachys`, f3r `tsheos`, f7r `fchodaiin`, f26r `psheoky`. Confidence: **40/100**.
- **Paragraph.** The hard facts live here: `p` and `f` crowd first lines (f17r: `pchodol pcheol`; f33r: `pair or aiin`; almost every herbal first line starts `p-`/`t-`/`k-`/`s-`/`f-`). The first word of a paragraph looks *marked* in the way a setting-value would be. Confidence: **55/100**.
- **Line.** Line-end `m` is the cleanest edge effect (f1r `cfhaiin`→blank, f3r `cham`, `dam`, `lam`, `sam` cluster at line ends; f58r `cham`, `dam`, `om`). The tie stops here too. This looks more like scribal line-end padding/flourish than a "salt" being disclosed. Confidence that a *salt* resets per line: **20/100**; that *something* resets per line: **85/100**.

## 3. Eight ways a salt could have worked in the 1400s

1. **Name — Alphabet-ring (cipher disc).**
   Fixed: the two concentric rings of letters on a Trithemius-style disc. Changing part per sheet: the ring offset.
   How chosen/recovered: offset = the first full word of the recto, read as a count on the disc (which is why `p-`/`f-` starts cluster). Reader rotates the disc until that marker lines up with a mark on the ring.
   Prediction: within a sheet, letter-frequency vectors are near-constant; across sheets, each sheet's vector is a *permutation* of a common one. The first-word sign is itself rare in body text.
   Program test: for every sheet pair, find the sign-permutation that maximises overlap of word-shape counts; test whether the best permutation also predicts a cyclic shift of the sheet's first-word sign. Chance test: shuffle sheet labels and repeat 10 000 times.
   Killer: no consistent sign-permutation that beats random.
   Confidence: **35/100**.

2. **Name — Table-row (tabula recta row per sheet).**
   Fixed: a square sign table (rows × columns). Changing part per sheet: which row is used.
   Chosen/recovered: row index = count of the drawn thing on the page's picture (29 stars → row 29; 30 figures → row 30). A herbal page with 7 leaves → row 7.
   Prediction: pages whose drawings have the same count share spelling habits even across sections.
   Program test: bucket pages by drawn-item count (use the catalogue counts for wheels; rough counts for herbal leaves/roots/flowers); compare within-bucket to across-bucket spelling distance. Chance test: shuffle counts across pages.
   Killer: within-bucket distance no better than chance.
   Confidence: **25/100**.

3. **Name — First-word setting (keyword by paragraph).**
   Fixed: a keyword-to-rule map. Changing per paragraph: the first word, which is the key for that paragraph.
   Chosen/recovered: writer picks a key word (that is why first-of-paragraph tokens over-use `p`/`f`); reader strips it before reading.
   Prediction: first-paragraph words are *rare* in the body of their own paragraph and follow their own sign rules (confirmed qualitatively: `p-`/`f-` starts almost never appear mid-paragraph); removing them should narrow the vocabulary of the rest.
   Program test: compare type/token ratios and entropy with and without first-of-paragraph tokens removed. Chance test: remove a random word of each paragraph instead.
   Killer: first words occur just as often inside the body.
   Confidence: **55/100** (this has the most visible support).

4. **Name — Gathering/position salt (quire index).**
   Fixed: a base cipher. Changing per bifolio or per position-in-quire: a small offset read from the folio number or the leaf position.
   Chosen/recovered: offset = position in the gathering.
   Prediction: in a nested quire, leaves at the same depth (outermost pair, next pair, …) share habits.
   Program test: regroup pages by depth-in-quire and test whether the sheet effect collapses to the depth effect. Chance test: shuffle depth labels.
   Killer: the sheet skill note already says depth did not explain it for Currier A.
   Confidence: **15/100**.

5. **Name — Picture-count rotation.**
   Fixed: a cipher wheel. Changing per page: a rotation equal to the count of a specific drawn element (leaves, rays, stars, jar segments).
   Chosen/recovered: writer picks the element rule once for the book, counts on each page.
   Prediction: text habits correlate with drawing counts, not with subject (which is already the shape of the known sheet effect if the count is sheet-wide).
   Program test: model the sheet spelling distance as a function of |count_i − count_j|; look for a monotone fall-off. Chance test: permute counts.
   Killer: PICREC-RESULT already shows no strong link on recipe pages.
   Confidence: **15/100**.

6. **Name — Line-count line-end.**
   Fixed: a two-sign suffix table. Changing per line: which suffix pair fits the line number.
   Chosen/recovered: writer looks at which line of the paragraph they are on; reader subtracts the appointed suffix.
   Prediction: `m`, `dy`, `aiin` endings are *not* content — they are a line-position tag; replacing them by a null makes within-page vocabulary sharply smaller.
   Program test: for each line position, bin words by their ending; test whether the position→ending relation is stronger than word→ending inside the same page. Chance test: shuffle line positions within a page.
   Killer: content-marking of `m` already covers the facts without needing a reader-side undoing.
   Confidence: **40/100** (strong facts, weak case that it's a *key* rather than a habit).

7. **Name — Column-of-signs lookup.**
   Fixed: the main cipher. Changing per section/gathering: a small column of signs (f66r, f75v, f76r) that gives a substitution key for that section.
   Chosen/recovered: reader applies the column of signs on the facing/opposing leaf before decoding.
   Prediction: pages inside the gathering containing a sign column share spelling habits not seen outside it.
   Program test: measure spelling distance from the signs-column leaf to its sheet-mates vs. to leaves in other gatherings. Chance test: permute which page is the "column page."
   Killer: no such fingerprint around f66, f75, f76.
   Confidence: **25/100**.

8. **Name — 17-sign ring as time-key.**
   Fixed: a cipher. Changing per leaf: a rotation given by a 17-step counter started on f57v's four-around-the-ring string.
   Chosen/recovered: counter increments by 1 each leaf; reader mod-17s the leaf number.
   Prediction: leaves 17 apart share habits; 29- and 30-figure wheels are *also* counters of the same kind, giving the 12/29/30 that fit a calendar.
   Program test: bucket leaves by (index mod 17) and test spelling distance. Chance test: random mod-17 buckets.
   Killer: no detectable periodicity (the mod-17 is itself a period and PERIOD.md already rules out 2–120).
   Confidence: **10/100**.

## 4. Candidate salts you can actually see

| # | Thing on the page | Pages | Unit it would set | One-line test |
|---|---|---|---|---|
| 1 | First word of page (`fachys`, `pocheody`, `psheoky`, `tshdar`) | f1r, f16r, f26r, f33r, most rectos | page | Do pages whose first word starts with the same sign share spelling habits more than chance? |
| 2 | First sign of each paragraph (`p`,`f`,`t`,`k`,`s`) | every text page | paragraph | Is the sign distribution of the rest of the paragraph predicted by the first sign? |
| 3 | Oversized first sign ("gallows") on herbal openings | f1r, f3r, f26r etc. | paragraph | Compare pages where the gallows is the same letter. |
| 4 | [passage about a held-back leaf removed] | | | |
| 5 | Column of lone signs down a margin/page | f66r, f75v, f76r | gathering | Do the signs in the column line up with substitutions needed between adjacent leaves? |
| 6 | 17-sign ring written four times | f57v | section | Try as a 17-element key against its own gathering. |
| 7 | Number of stars on a wheel | f68r1 (29), various | sheet | Is the count the row-index of a table that fits that sheet's letters? |
| 8 | [passage about a held-back leaf removed] | | | |
| 9 | Number of leaves / roots / lobes drawn | herbal pages | sheet | Bucket plant pages by count, test spelling. |
| 10 | Margin star on paragraph | f103r–f116v (starred text) | paragraph | Compare "star" and "no star" paragraphs for a systematic sign shift. |
| 11 | [passage about a held-back leaf removed] | | | |
| 12 | Writing-style change (Currier A/B) | throughout | section | Treat style as a known resettable key and test substitutions between A and B pages of similar topic. |
| 13 | Folio number position (recto/verso, depth in quire) | all | bifolio | Already partly tested, reruns with the three-way split in mind. |
| 14 | Red/underline mark in top margin (ornament on f33r, f75v etc.) | scattered | page | Compare marked vs. unmarked pages' letter frequencies. |
| 15 | Gap at line start (big indent) | many first lines | paragraph | Treat the indent-word as the key and strip it as in option 3. |

## 5. Undoing a salt without knowing it

**Method A — Best-swap lattice.** For every pair of sheets *i*, *j*, enumerate the sign-for-sign bijection σ that minimises the Jensen–Shannon distance between their bigram distributions (restrict σ to swaps that preserve word length). Build a graph with sheets as nodes and edge weight = quality of best σ. If a salt is at work, this graph should cluster tightly and its σ edges should *compose consistently around triangles* (σ_{ij}·σ_{jk} ≈ σ_{ik}). Chance test: run on the same word lists after randomly shuffling which page each word belongs to; the triangle-consistency score on real pages should beat 99% of shuffles.

**Method B — Shared-substring alignment.** Within each sheet, extract the top-200 most frequent word stems. Treat each sheet as a point in that 200-dim space but let each dimension carry a latent one-sign shift ("this sheet writes X where sheet-base writes Y"). Fit by expectation-maximisation: alternate between estimating the per-sheet shift and the base distribution. Chance test: fit the same model on a shuffled corpus where sheet labels are randomised; real sheets should give a sharper, lower-perplexity base than the shuffle in >99% of runs.

## 6. The one thing to do first

Run Method A on the open text, restricted to Currier A plant pages (where the sheet signal is cleanest), and ask one question only: do the best per-sheet-pair sign bijections *compose around triangles* more often than chance? If yes, the sheet effect is a *key*, and the salt hypothesis gets its first real foothold; if no, the sheet effect is almost certainly one-sitting scribal drift, not a cipher setting, and the project can stop chasing per-sheet keys.