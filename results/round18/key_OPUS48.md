## 1. What I looked at

I viewed all 27 contact sheets (every photographed opening, plus covers, edges and the rosette foldout), read section (b) in full, and read all 171 pages of the typed text.

A note that shapes every idea below: the project's strongest negative result is that the signs are *too easy to guess* (RESULTS.md), i.e. the text is **more** predictable than a real language, not less. Plain substitution (one sign per letter), polyalphabetic-periodic substitution, and homophonic substitution are all *entropy-preserving* — they cannot turn a normal language into a too-predictable one. So they are effectively dead already, and the live frontier is systems that **add** redundancy (verbose/expansion codes, procedural generation) or that **remove/transpose** signs (abjad, transposition). My ideas stay on that frontier, and each is pinned to the sheet / line / paragraph / label facts.

## 2. Ten ideas for finding a key

---

**1. Name:** A code-book that changes per folded sheet.

- **What the system would be:** The writer kept a small table on each sheet: a short list of "root" sign-groups, plus a few prefixes and suffixes. To write a word of plain content, they looked up its root in that sheet's list and wrapped it in the grammatical prefix/suffix. Because the list was re-made (or re-ordered, or drawn from a new source page) for each sheet, the spelling habits move with the sheet. Tool: a written word-list per bifolium. The KEY is the per-sheet list of roots and the fixed prefix/suffix set.
- **What changes and where:** The key is *per sheet*. This is the direct reading of the SHEET-RESULT.md lead (spelling tied to the physical sheet, scribe and style held fixed) and of the ROUND16 finding that AI breaks fell on writing-style changes, not subject changes.
- **Where the key might be hiding:** In the single-sign columns of f66r, f75v and f76r (candidate root/affix inventories written out), and in the first line of each paragraph, where `p`/`f` signs crowd — a plausible place to write the "opening/class" marker that selects a sub-list.
- **How a program would try it:** For each sheet, split every word into (prefix ∈ small set, middle, suffix ∈ small set) by the most frequent edge bigrams on that sheet. Within a sheet, cluster the middles. Then test whether the *same plain inventory* re-appears across sheets under a per-sheet relabelling (solve it as a graph-matching of middle-clusters between sheets, maximising shared transition structure). Print: the per-sheet mapping tables and a decoded sample where cross-sheet consistency is highest.
- **What a hit would look like, and the chance test:** A hit = after per-sheet relabelling, the whole book collapses to one modest alphabet with language-like word-frequency and the too-predictable statistic drops toward natural-language values. Pay for the freedom by running the identical matcher on (a) shuffled sheet labels and (b) a procedurally generated text of the same shape; a real key should beat both by a wide, pre-set margin.
- **What would kill it:** If the middle-clusters of two sheets cannot be matched any better than chance (no shared inventory), there is no per-sheet code-book, only a per-sheet *style*.
- **How sure, out of 100:** 14.

---

**2. Name:** A consonant skeleton with a per-sheet vowel rule (abjad).

- **What the system would be:** Plain words are written mostly as their strong signs; the weak, highly repetitive signs (`a`, `i`, `n`, `o`, `y`, the `aiin`/`dy`/`edy` tails) are *inserted by a rule* — a decorative vowel/spacing convention the writer applied by hand. The rule (how many fillers, where) was set once per sheet. The KEY is the skeleton alphabet plus the per-sheet insertion rule.
- **What changes and where:** The skeleton alphabet is book-wide; the insertion rule is *per sheet*. This explains both the sheet effect and the too-predictable statistic (the inserted fillers are the extra, guessable redundancy), and it escapes the "not letter-for-letter" ruling because it is deliberately not one sign per letter.
- **Where the key might be hiding:** In the line-end `m` habit and the paragraph-first `p`/`f` habit (these look like *position-driven insertions*), and in the 17-sign ring of f57v, which could be the skeleton alphabet recited.
- **How a program would try it:** Strip the suspected filler signs, leaving skeletons; count how much of each word is filler per sheet; test whether the stripped skeletons have language-like length and frequency, and whether the filler pattern is predictable from position (line, paragraph) within a sheet. Print: skeletonised text and the fitted per-sheet insertion model.
- **What a hit would look like, and the chance test:** A hit = skeletons look like a real abjad (Hebrew/Arabic/abbreviated Latin shapes), and the filler is almost fully predictable from position. Compare the skeleton's statistics against the same stripping applied to shuffled text; the real one should give a clean, low-residual insertion model where the shuffle does not.
- **What would kill it:** If removing any candidate filler set leaves skeletons that are *still* too-predictable, the redundancy is not in the fillers and this is the wrong lever.
- **How sure, out of 100:** 13.

---

**3. Name:** The 17-sign ring and single-sign columns are the key table itself.

- **What the system would be:** f57v carries a 17-sign string written **four times** (with tiny changes, `I/c`, `f/p`), and shares two otherwise-unseen signs (`v`, `x`, `k`, `m` are rare everywhere else) with f66r. That is exactly what a cipher *alphabet being recited* looks like — the order of the disk. The single-sign columns on f66r/f75v/f76r would be the same table set out vertically. The KEY is this ordering: read it against a known alphabet and you have the substitution/placement order used elsewhere.
- **What changes and where:** If this is the master table, the key is *book-wide in its symbols* but its **application** is set per sheet (which offset of the ring a sheet starts from) — matching the sheet effect while giving one shared alphabet.
- **Where the key might be hiding:** Literally on f57v (the ring) and f66r/f75v/f76r (the columns). f57v and f66r are two halves of one sheet, which is why they share the rare signs — strong sign they belong to one apparatus.
- **How a program would try it:** Take the 17-sign order as a permutation. Test it as (a) the frequency-rank order of the common signs, (b) a Polybius-style row/column key for the rare-sign pairs, (c) the starting offset list for idea 1/2. For each, decode a page and score language-likeness. Print the best alignment of ring-order to sign-frequency-rank.
- **What a hit would look like, and the chance test:** A hit = the ring order, applied as a table, makes several sheets decode consistently. Chance test: compare against the best score from 10,000 random 17-sign permutations; the real ring must sit far in the tail.
- **What would kill it:** If the 17-sign order has no better alignment to the text's sign statistics than a random permutation, it is decoration, not a key.
- **How sure, out of 100:** 11.

---

**4. Name:** Gallows signs mark word-class in a syllabic code.

- **What the system would be:** The four "gallows" (`p`, `f`, `k`, `t`) are not letters but *class flags* (noun/verb/number/particle, or start-of-unit). Each real word = a flag + a short syllable spelled from a fixed syllabary. This fits the facts that `p`/`f` cluster in the first line of a paragraph (section/heading flags) and `m` closes lines (a line-final boundary flag). The KEY is the syllabary plus the meaning of each flag.
- **What changes and where:** Flags are *book-wide*; the syllabary inventory is *per sheet* (the sheet effect again). The line and paragraph are real units because the flags are placed by position.
- **Where the key might be hiding:** First line of each paragraph (flag legend), and the labels (which almost never start with `q` and often start with `o` — a different flag regime, consistent with "labels are a different class").
- **How a program would try it:** Tag every word by its leading gallows; test whether gallows class predicts position (line 1 vs later, line-final) far above chance; then, within a class, test whether the remainders form a small closed syllabary per sheet. Print the class-by-position table and the per-sheet syllabaries.
- **What a hit would look like, and the chance test:** A hit = gallows class is strongly position-bound and the non-gallows remainder is a tidy small syllabary. Chance test: shuffle gallows across words and re-measure the position dependence; the real text must show much stronger binding.
- **What would kill it:** If gallows appear uniformly across line/paragraph positions once word-length is controlled for, they are ordinary letters and this fails.
- **How sure, out of 100:** 10.

---

**5. Name:** Columnar transposition inside each paragraph.

- **What the system would be:** The plain text was written into a grid (one paragraph = one block) and then copied out in a scrambled row/column order. The real message is read *down* the columns. This directly predicts the two tie facts: neighbouring written words lean on each other (they were adjacent in the copy order), but the tie is cut at the line end (a line is one pass across the grid, so the vertical link is severed in the written form). The KEY is the column order per paragraph.
- **What changes and where:** The key is *per paragraph* (or per line), which is why the line and paragraph are the real units (LINEBREAK/TIE).
- **Where the key might be hiding:** In the count of lines per paragraph and in the first signs of each line (a column-order key is often written as the first column). The margin stars on the text pages (268 stars vs 232 paragraphs) may be per-paragraph grid parameters.
- **How a program would try it:** For each paragraph, try reading by columns for every plausible grid width (2–12); score each reading for language-like letter transitions. Print the width and order that most raise language-likeness across many paragraphs at once. Caveat to watch: transposition does **not** add redundancy, so on its own it won't explain the too-predictable statistic — a hit here only works if combined with idea 1/2 (transpose, then the result is a verbose/abjad text).
- **What a hit would look like, and the chance test:** A hit = one small set of grid widths sharply improves transition scores across paragraphs. Compare against the same search on line-shuffled paragraphs; a real transposition should show a consistent winning width, a shuffle should not.
- **What would kill it:** If no column reading beats the plain left-to-right reading for any width, there is no transposition.
- **How sure, out of 100:** 8.

---

**6. Name:** Labels are coordinates/numbers, not names.

- **What the system would be:** Each drawn thing (star, moon, nymph, ring figure) gets one label, and the label is a *position or count* in a place-value scheme, not a word — which is why labels are rarer, skew to `o`-initial, and avoid `q` (a different alphabet, the "digit" alphabet). The KEY is the digit values of the signs and the base.
- **What changes and where:** The key is *book-wide* for labels (a number system should be stable), independent of the running-text key. This explains why names were never found in labels (RECIPE/ZODIAC results): they aren't names.
- **Where the key might be hiding:** The single-sign columns (f66r etc.) read as the digit order; the counted wheels give the ground truth (29 stars/29 labels; 30 figures/30 labels; 12 moons/12 words on f67r).
- **How a program would try it:** Assign each sign a trial digit value from the column order; convert each wheel's labels to numbers; test whether they form 1..N (or a monotone/astronomical sequence) around the ring. Print any wheel where labels sort into a clean run.
- **What a hit would look like, and the chance test:** A hit = the 29-star labels decode to 1..29 (or the 30-ring to 1..30) in reading order. Chance test: the probability that random digit values yield a monotone run of that length — must be tiny.
- **What would kill it:** If no single digit assignment makes *any* counted wheel monotone, labels are not numerals.
- **How sure, out of 100:** 9.

---

**7. Name:** A per-sheet procedure with a seed (the "no message" key).

- **What the system would be:** The writer generated text with a simple hand method — a wheel/grille that picks a prefix, a middle and a suffix, re-cycling recent words (the book copies the just-previous word more than any real text, FAVOURITES/NEIGHREP). Each sheet starts the wheel from a new setting. The "key" here is not a message but the *generator table and the per-sheet start*; finding it would let us reproduce the text exactly, proving no message.
- **What changes and where:** The generator is book-wide; the start/seed is *per sheet* — matching the sheet effect and the heavy-reuse + many-once-only mix.
- **Where the key might be hiding:** The wheels and discs themselves (f57v ring, the single-sign columns) could be the literal generator; the first word of each sheet could be the seed.
- **How a program would try it:** Fit a small Markov/stack generator (prefix–middle–suffix with a reuse bias) to one sheet, then test whether the same generator with a new seed reproduces the *distributional* fingerprint of other sheets, including the 1.45× neighbour-repeat. Print the generator and the per-sheet seeds that best reproduce each sheet.
- **What a hit would look like, and the chance test:** A hit = one generator + per-sheet seeds reproduces the sheet-level statistics *and* the neighbour-repeat that no real text matches. Chance test: hold out sheets and see if their fingerprints are predicted from the seed alone; compare to a real-language control that should *not* be reproducible this way.
- **What would kill it:** If a generator tuned to match the neighbour-repeat cannot also make the sheet, label and line-end effects (issue-1 generator already fails here), the procedure is too weak.
- **How sure, out of 100:** 12.

---

**8. Name:** The message lives in fixed slots; the rest is padding.

- **What the system would be:** Only certain positions carry plain content — e.g. the first word of each line, or the sign after each gallows — and everything else is grammatical padding to make lines of text. (This is *not* the ruled-out "filler signs" idea, which tested filler scattered inside a plain reading; here the message is a sparse, positionally-fixed subset.) The KEY is the slot rule.
- **What changes and where:** The slot rule is *per line/paragraph* (line and paragraph are real units), possibly reset per sheet.
- **Where the key might be hiding:** First signs of each line (an acrostic column), or first word of each paragraph; the margin stars may count the live lines.
- **How a program would try it:** Extract candidate slot streams (line-initial glyphs; post-gallows glyphs; paragraph-initial words) and test each stream for language-likeness and for a drop in the too-predictable statistic relative to the full text. Print the stream and score.
- **What a hit would look like, and the chance test:** A hit = one slot stream reads as language while the bulk text does not. Chance test: compare the chosen stream's score against the same-length stream taken from random positions; a real slot scheme should stand out sharply.
- **What would kill it:** If every positional sub-stream is as too-predictable as the whole, no slot carries a hidden message.
- **How sure, out of 100:** 7.

---

**9. Name:** The wheels are calendars; labels are month/day counts.

- **What the system would be:** The 12-moon wheel (f67r), the 29-label and 30-label rings, and the 30 zodiac nymphs are a calendar; the labels encode day numbers or month lengths. The KEY is the number system (shares idea 6) plus the month ordering.
- **What changes and where:** Book-wide and tied to the drawn counts (12/29/30), a count-driven crib rather than a running-text key.
- **Where the key might be hiding:** f67r's twelve rim words (never tested per the open list), the 29-star wheel, the 30-figure rings of f73.
- **How a program would try it:** Under the best digit assignment from idea 6, test whether f67r's 12 words map to an ordered 1..12 or to a known month-length sequence (…30,31,28…); test the 30-rings as day counts. Print any ordered fit.
- **What a hit would look like, and the chance test:** A hit = the 12 moon-words fall into calendar order. Chance test: probability of a chance ordered fit of 12 items — tiny if real.
- **What would kill it:** If the counted wheels carry no consistent numeric order under any digit assignment, they are not calendrical in the text (even if the pictures look it).
- **How sure, out of 100:** 6.

---

**10. Name:** A grille over a hidden ordinary book, set per sheet.

- **What the system would be:** The writer laid a grille (a card with holes) over a real plaintext book and copied only the exposed letters, in reading order, dressing them with fixed prefixes/suffixes. A new grille position per sheet gives the sheet effect. The KEY is the grille pattern plus the identity of the underlying book.
- **What changes and where:** Grille position *per sheet*; underlying book constant. Explains the many once-only words (rare source words) alongside heavy reuse (common source words).
- **Where the key might be hiding:** The grille geometry would show as a *fixed spacing* of informative signs within lines; the single-sign columns could record the grille's row pattern.
- **How a program would try it:** Test whether informative (rare) signs sit at regular intervals within lines per sheet; if so, extract the regular-interval stream and test against letter statistics of candidate 1400s source languages. Print the interval and the extracted stream.
- **What a hit would look like, and the chance test:** A hit = a fixed within-line interval whose extracted stream matches a real language's letter statistics. Chance test: compare against random intervals and against shuffled lines.
- **What would kill it:** If informative signs are spaced randomly within lines, there is no grille.
- **How sure, out of 100:** 4.

---

## 3. A key for each page?

**Per-sheet is strongly supported; per-page is weakly supported; per-paragraph/line is plausible for structure, not for a "setting."**

For it: the single clearest lead is that spelling habits track the *folded sheet* (two leaves of one bifolium, section/style/scribe held fixed), not the subject drawn (SHEET-RESULT, ROUND15, ROUND16). That is a real argument for a setting that is re-chosen once per sheet. The line and paragraph also behave as real units (tie cut at line end; `p`/`f` first-line, `m` line-end), so a *structural* reset at line/paragraph is likely even if the *content key* is per sheet.

Against it: the recipe-page tests found no word tied to the drawn thing, and readers of the text alone barely notice subject changes — so whatever resets is about *writing*, not about the picture on the page. That argues against a per-*page* key keyed to the illustration, and against the plant/jar itself being the setting.

Where a setting would most likely sit: the **first word of the sheet's first page**, or the **single-sign columns** (f66r/f75v/f76r) and the **17-sign ring** (f57v) read as a settings table; the paragraph-first-line (`p`/`f` cluster) as a per-paragraph reset marker.

Single best test: take the sheet as the unit (as the project already recommends), and ask whether a per-sheet relabelling collapses the whole book onto one shared inventory far better than a per-*page* relabelling and far better than shuffled sheet assignment. If per-sheet wins cleanly over per-page, the setting is the sheet.

## 4. Cribs

(Places to test only — no claim of a match.)

1. **f67r (right wheel):** twelve moons → twelve month names or numbers 1–12. Test the 12 rim words of f67r1.
2. **f67r (left wheel):** 12 points/rays/petals → the number "twelve". Test that wheel's labels.
3. [passage about a held-back leaf removed]
4. **A star wheel (29 stars/29 labels):** → 1–29. Test those 29 labels as a monotone run.
5. **f57v:** 17-sign string ×4 → a fixed alphabet/ordering. Test the four rows against each other for a stable 17-symbol order.
6. [passage about a held-back leaf removed]
7. **f100r / f101v:** the red/green jars (cylinders) → a container word repeated across jars. Test the words nearest each jar for repetition.
8. **f84r / f78r bathing tubs:** count of nymphs in a tub → a small number. Test the words inside/next to the tub (f75v has words inside ten jars, two each).
9. **f85/f86 rosette foldout (fRos):** nine circles joined by causeways → directional or counting words (eight directions + centre). Test the causeway/edge labels for a repeated directional term.
10. **f33v / f34r etc. (herbal first word):** leaf-pair count or flower count that is clearly drawn → a small number as the page's first word. Test the first word against the drawn count (narrower than the failed plant-name crib, which tested *names*, not *counts*).

## 5. If it is not a cipher

The most likely 1400s procedure is a **hand generator**: a set of small tables or a slotted wheel/grille that builds each word from a prefix, a middle and a suffix, with a bias to re-use the word just written, re-seeded per sheet. It needs only cards and a rule kept in the head, it fits the heavy-reuse-plus-many-once-only mix, and the sheet-by-sheet reseed explains the sheet effect. The one test that separates it from my best cipher idea (idea 1): a real code-book must **invert** — the same decode table that turns sheet A into language must, with a different per-sheet setting, turn sheet B into the *same* language and vocabulary. A generator cannot be inverted to a consistent outside message; so run the per-sheet relabelling (idea 1) and check whether the decoded vocabularies of different sheets **overlap** far above chance. Shared vocabulary ⇒ message; no overlap ⇒ generator.

## 6. The one thing to do first

I would run the **per-sheet relabelling test from idea 1**, because it sits directly on the project's strongest lead (the sheet effect) and, in one experiment, discriminates among most of the live hypotheses. Treat each bifolium as the unit; split words into edge-affixes and a middle; cluster middles within each sheet; then try to match the middle-clusters *between* sheets so as to maximise shared transition structure, and read off whether the book collapses onto one modest, language-like inventory. Judge it against three controls fixed in advance — shuffled sheet labels, a per-*page* version, and a procedurally generated look-alike. If the real per-sheet matching beats all three and the decoded vocabularies overlap across sheets, that is simultaneously evidence for a per-sheet code-book (ideas 1–4), against a pure generator (section 5), and a pointer to where the setting lives; if it fails to beat the controls, that is strong evidence the "writing, not meaning" reading is right and effort should move to the generator in section 5.