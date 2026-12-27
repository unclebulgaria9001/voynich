## 1. What I looked at

All 27 contact sheets (sheets/sheet_01.jpg to sheet_27.jpg, covering the 161 photographed openings plus the binding shots), the full findings section (b), and the typed text of all 171 pages.

## 2. Ten ideas for finding a key

**1. Fixed sign order inside words: each word is a composed symbol, not a spelled one**

- **Name:** The sorted-word test.
- **What the system would be:** The writer builds each word by picking items off a short checklist held in one fixed order — like Roman numerals, where C always comes before X before I. A word is then a *bundle* of choices, not a sequence of letters. The key is two small tables: the fixed order of the sign classes, and what each slot means (a number value, or a field in a record). The writing tool is just the memorized order; the 17-sign ring on folio 57 verso and the single-sign columns on folio 66 recto are exactly what such an order list would look like written out.
- **What changes and where:** The order is the same for the whole book (it is what makes the script look like one system). The per-sheet spelling habit is then just which slots a given sheet's content uses most — content changes by sheet, the key does not.
- **Where the key might be hiding:** Folio 57 verso's 17-sign string (a candidate master order, written four times so it can be read from any rotation); folio 66 recto's column of single signs (a candidate slot inventory).
- **How a program would try it:** Split every word into its signs. Search for one global precedence order of sign classes such that the greatest possible share of word tokens have their signs in non-decreasing order under it (this is a small combinatorial search over ~25 classes; greedy plus local swaps runs in seconds). Print the best order, the share of tokens it explains, and how that share compares to the 17-sign string's order read off folio 57 verso.
- **Hit and chance test:** A hit is >90% of tokens fitting one order, while the same search on each of 50 texts made by shuffling signs *within* words (keeping word lengths) fits far less, and real Latin/Italian fits far less. Extra hit: the found order correlates with the 57v ring order.
- **What would kill it:** Many common word pairs that are true sign-order reversals of each other (both frequent, same signs, different order) — a sequence-carrying script allows that; a checklist does not.
- **How sure:** 55.

**2. The counted wheels as number cribs: solve the labels as the numbers 1–12, 1–29, 1–30**

- **Name:** Numbers on the wheels.
- **What the system would be:** The writer wrote numbers (days, positions) as sign groups using a numeral rule of the time — additive like Roman numerals, or sign-for-digit. The key is the sign→value table. The one-label-per-drawn-thing habit means each wheel label is plausibly that item's number, not its name. This escapes the zodiac/month-name ruling, which tested *names* in eight languages, never numerals.
- **What changes and where:** One table for the whole book (numerals were never enciphered page by page in practice). No conflict with the sheet effect: numbers are rare words.
- **Where the key might be hiding:** The twelve rim words of folio 67 recto (candidate 1–12 in order), the 29 labels of the 29-star wheel, the 30 labels on each side of folio 73. Order around a ring gives the sequence for free.
- **How a program would try it:** Take the three ordered label sets. Pose a constraint problem: find one assignment of values to signs (allow additive composition, base 10 or 12 or 20) under which set one reads as some rotation of 1–12, set two as a rotation of 1–29, set three as 1–30. A solver over a few dozen signs and three rings is laptop-size. Print any assignment satisfying two of the three rings, and the reading it gives.
- **Hit and chance test:** A hit is one table fitting two rings at once. Chance test: run the identical solver on the same label sets with their ring order shuffled 1,000 times, and on labels drawn at random from running text; count how often a table fits two rings by luck. The search's freedom (rotation, base, direction) must be charged to the null the same way.
- **What would kill it:** The 29 labels and 30 labels sharing almost no vocabulary structure with each other — consecutive numbers must share parts (eleven/twelve share a part everywhere numerals exist).
- **How sure:** 40.

**3. A cipher disc set once per sheet**

- **Name:** One disc turn per folded sheet.
- **What the system would be:** The writer uses a two-ring cipher disc (the device described in the 1467 treatise on ciphers — right century, right region for the manuscript's style). The inner ring is set to a position when a fresh folded sheet is laid out, and stays there until the sheet is full. The key is the disc's two alphabets plus the per-sheet setting. This escapes the repeating-key ruling (no period in the sign stream: the key changes with the *physical object*, not every N signs) and escapes the homophonic ruling (which assumed one key for the whole book — per-sheet keys smear exactly the extra order that the Copiale comparison looked for).
- **What changes and where:** Key fixed within a sheet, stepped between sheets. This is the one mechanism that *predicts* the project's strongest lead: two leaves of one sheet share spelling habits because they share a disc setting.
- **Where the key might be hiding:** The setting may be declared in the first line of the sheet's first page — the known crowding of `p` and `f` signs into first lines is what setting-markers would look like. The disc alphabets themselves: the 17-sign string (×4 ≈ a ring read from four positions) and the 66 recto columns.
- **How a program would try it:** For each pair of sheets, compute the sign-bigram distribution per sheet; then search over simple transforms (cyclic relabelings of a candidate sign ordering, e.g. the 57v order) for the one that best maps sheet A's distribution onto sheet B's. Measure how much total cross-sheet variance one rotation parameter per sheet removes. Print the fitted settings per sheet and the variance drop.
- **Hit and chance test:** A hit is a one-parameter-per-sheet rotation removing most cross-sheet variance, and the fitted settings correlating with the gallows pattern of each sheet's first line. Null: the same fit on false "sheets" made by regrouping the same pages at random — the rotation must work far better for real sheets than fake ones.
- **What would kill it:** If cross-sheet differences are gradual and ordered by position in the book (drift of a hand), not jumps at sheet boundaries — drift is a scribe, not a setting.
- **How sure:** 35.

**4. The first line as a header that names the table in use**

- **Name:** First line = header.
- **What the system would be:** Each paragraph's first line is not message but header: it names (in gallows signs) which column of a code table the body uses, the way a recipe book heads each entry with its rubric. The key is the small set of header marks and the tables they point to. Explains why `p`/`f` crowd into first lines and why stars outnumber paragraphs (some entries get a continuation star without a new header).
- **What changes and where:** Key changes per paragraph, declared in its first line; consistent with line/paragraph being real units.
- **Where the key might be hiding:** The gallows pattern (count and kind of `p`, `f`, `t`, `k`) in line 1 of each paragraph.
- **How a program would try it:** Code every paragraph by its first-line gallows signature. Test whether the body (lines 2+) sign distribution is predictable from the signature: train a simple classifier on half the paragraphs, test on the other half. Print accuracy versus the same classifier trained with signatures shuffled among paragraphs.
- **Hit and chance test:** A hit is body-from-header prediction clearly beating the shuffled-header null on held-out paragraphs, and beating prediction from section/scribe alone (controls for the known subject and hand effects).
- **What would kill it:** Signature predicting nothing once sheet and scribe are controlled — then the first-line crowding is decoration (a known medieval habit of elaborate top-line ascenders).
- **How sure:** 30.

**5. The 66 recto margin column as per-line key signs**

- **Name:** Key in the margin.
- **What the system would be:** Folio 66 recto has a column of single signs beside lines of text — exactly what a running-key worksheet looks like: one key sign per line, the line enciphered under it. If 66r is a surviving worksheet, the key method is "one setting per line", and 66r shows both key and ciphertext together. The key to recover is the rule linking margin sign to line transform.
- **What changes and where:** Key changes per line — matches the tie dying at line ends (a new setting breaks the dependence between the last word of one line and the first of the next).
- **Where the key might be hiding:** Literally the 66r column (and the similar columns on 75v/76r); the 57v ring as the alphabet the settings run over.
- **How a program would try it:** On 66r, compute mutual information between the margin sign and the sign distribution of its own line, controlling for line length. Then test the generalization on normal pages: fit, for each line of a page, the best "setting" from a small set; check whether fitted settings of consecutive lines walk through the 17-sign ring in order (a wheel advanced line by line).
- **Hit and chance test:** A hit is margin-line mutual information well above the value for the column shuffled 1,000 times; stronger hit if fitted settings on ordinary pages step regularly. Null: shuffled columns and shuffled line order.
- **What would kill it:** Margin signs carrying no information about their lines (then the column is an index, a tally, or trial pen-strokes).
- **How sure:** 25.

**6. Two interleaved streams: odd lines one text, even lines another**

- **Name:** The two-ladder page.
- **What the system would be:** The writer drafts two texts (or text + filler) and interleaves them line by line as a concealment — a known simple trick needing no tool. The key is just the interleave rule (period 2, maybe 3). The unexplained `qokedy` returning two lines down on the bathing pages is the predicted signature.
- **What changes and where:** Same rule book-wide or at least section-wide; line is the unit, as observed.
- **Where the key might be hiding:** Nowhere written — it's a rule in the head; detected, not read off.
- **How a program would try it:** For every page with 6+ lines, compute word-repeat and spelling-similarity between line n and n+1, n+2, n+3. Print the distance profile per section. A real interleave gives similarity(n, n+2) > similarity(n, n+1), systematically.
- **Hit and chance test:** A hit is the n+2 effect holding across most bathing pages and surviving a null of 1,000 within-page line-order shuffles. The project's ALTLINES rule already set a bar; this version pre-registers the full distance profile rather than one word.
- **What would kill it:** The `qokedy` rhythm appearing just as strongly in made-up texts that share the book's line lengths and word-repeat rates (i.e., it's a side effect of heavy reuse, not structure).
- **How sure:** 20.

**7. Each line is a ledger row with fixed fields**

- **Name:** Lines as records.
- **What the system would be:** The book is a register (doses, days, payments, stores): each line = one record, fields in fixed order, values from closed vocabularies. The key is the field layout and each field's value list. Explains the line being a real unit, the tie (adjacent fields are correlated), the tie dying at line end (new record), and `m`-words at line ends (an end-of-record mark, like "etc." or a sum sign).
- **What changes and where:** Layout fixed per section; value lists could shift per sheet (one batch of entries per sitting → the sheet effect).
- **Where the key might be hiding:** Position itself: field 1 words, field 2 words, etc. The label vocabulary (o-initial, q-avoiding) may be the value list of one field — labels would be field entries written alone under drawings.
- **How a program would try it:** Align words by position from line start and from line end. For each position, measure how concentrated its vocabulary is (entropy) versus the page's overall vocabulary. Print an entropy-by-position curve per section. Then cluster words by their positional profile and check labels fall into one cluster.
- **Hit and chance test:** A hit is mid-line positions with vocabulary concentration far beyond 1,000 within-line word shuffles — the project has shown first/last position effects; the record idea needs *interior* column structure too. Null must preserve the known first/last effects (shuffle interior words only).
- **What would kill it:** Interior positions showing no concentration at all once line-start and line-end words are removed.
- **How sure:** 20.

**8. Margin stars as a counter that indexes a code book**

- **Name:** Stars as entry numbers.
- **What the system would be:** The starred section is a numbered list of entries keyed to a separate (lost or internal) list — stars tally entry numbers; 268 stars against 232 paragraphs because long entries get extra tally stars at a steady pace (exactly what was seen on folios 108v, 111r, 111v: stars at a steady rhythm beside solid text). The key is the pairing rule between star count and entry.
- **What changes and where:** Section-specific (starred pages only).
- **Where the key might be hiding:** Star features themselves: the sheets show two star types (with and without a red/dotted center). If filled vs hollow alternate or group in runs, they are digits or tallies, not decorations. First words of starred paragraphs may be the entry index: test whether they form ordered series.
- **How a program would try it:** From the photographs, code each star (filled/hollow, tailed/plain) in order. Test the sequence for structure: run lengths, alternation, base-5 or base-10 grouping (a program on the coded sequence; the coding is one afternoon with the contact sheets). Separately, collect first words of consecutive starred paragraphs and measure whether successive first words are more similar in spelling than non-successive ones (numbers counting up share parts).
- **Hit and chance test:** A hit is star-type sequence structure (e.g., runs of four plus one different = five-tally) absent in 1,000 shuffles, or first-word similarity falling off smoothly with paragraph distance. Null: shuffled star sequence; first words paired at random.
- **What would kill it:** Star types distributed exactly as paint availability predicts (filled stars clustering by page, not by count position).
- **How sure:** 18.

**9. Labels as ordinals: strip the `o-` and read the rest as a position code**

- **Name:** The o- is "the", the rest is the slot.
- **What the system would be:** Labels start with `o` because `o-` is a marker meaning "item/number", and the remainder encodes the item's position on its wheel. The key is the position code. This is narrower than idea 2: no numeral system assumed, only that neighboring positions get related codes.
- **What changes and where:** Per-wheel; the wheel itself is the key's frame.
- **Where the key might be hiding:** The rings with complete label sets: the 29-star wheel, folio 73 recto and verso (30 each), folio 67 recto (12).
- **How a program would try it:** For each ring, compute spelling distance between every label pair; test whether distance correlates with angular distance around the ring (nearby items → similar labels). Print the correlation per ring.
- **Hit and chance test:** A hit is a positive rank correlation on 3+ rings, each beating 1,000 random relabelings of the same ring. (The LABELREF finding — labels recur on their own page slightly above chance — makes this worth one clean test.)
- **What would kill it:** Zero angular correlation on every full ring — then labels are names or random draws, not positions.
- **How sure:** 15.

**10. The 17-sign ring as a confusion key: sheets differ by one step in a 17-cycle**

- **Name:** Seventeen-step drift.
- **What the system would be:** The 17-sign string, written four times round a ring, is the writer's substitution cycle: between sittings (sheets), each sign in the cycle is replaced by its neighbor k steps on; within a sitting nothing moves. The key is the cycle plus each sheet's k. A poor man's disc, with the disc drawn in the book.
- **What changes and where:** k changes per sheet — again matching the sheet lead; the cycle itself is global.
- **Where the key might be hiding:** Folio 57 verso, read starting at the `v` mark (the string has slight variants among its four copies — the variant points may mark the four quarter-settings).
- **How a program would try it:** Identify which of the 17 signs map to which transcription letters (most do directly). For each pair of same-scribe, same-section sheets, find the cyclic shift of the 17-cycle that best converts sheet A's sign frequencies into sheet B's. Print the best shift and the fit gain over shift 0.
- **Hit and chance test:** A hit is nonzero shifts fitting much better than zero for many sheet pairs, with gains exceeding those on 1,000 random 17-cycles (same signs, random order). The random-cycle null pays for the freedom of choosing the cycle.
- **What would kill it:** The 57v string containing signs that are otherwise vanishingly rare in running text (it has two signs seen nowhere else — if the string is mostly non-text signs, it is not a cycle over the text alphabet).
- **How sure:** 12.

## 3. A key for each page?

The evidence points to a setting per *sheet*, not per page, and to one *system* for the whole book. For: the two leaves of a folded sheet share spelling habits (the project's strongest lead), and the late plant sheets lean toward the recipe pages as a block — both look like something fixed at the sitting or the sheet. Against a fresh key per page: pages lean on their own favorite words no more than ordinary prose does, labels behave the same way book-wide, and the word grammar never changes — a truly new key per page would make pages look far more different from each other than they do.

If a setting is written down, the most likely places are, in order: the first line of the first page of the sheet (the `p` and `f` crowding is otherwise unexplained and sits exactly where a header goes), the first word of each paragraph (gallows-initial, oddly uniform), and on wheel pages a drawn count (12, 29, 30) acting as the frame rather than a hidden key.

The single best test: fit each sheet's sign-bigram distribution with one simple transform (a rotation of a fixed sign order) relative to a reference sheet, then check (a) whether one parameter per sheet absorbs most of the sheet-to-sheet variance, and (b) whether that fitted parameter can be predicted from the sheet's first line alone, on held-out sheets, better than from a shuffled pairing. That one experiment separates "per-sheet setting, declared on the page" from "scribal drift" cleanly.

## 4. Cribs

Places where the pictures fix what the text should say; all are tests, not claims.

1. **f67r1** — the twelve rim words by the twelve moons should be the numbers 1–12 or the twelve months; test the 12 words in ring order (they include `otaldy`, `otoky`, `seeaiir`, `ykees ary`...).
2. **The 29-star wheel (f68 series)** — 29 labels should be days 1–29 of a moon month; test the 29 labels in ring order for incrementing structure.
3. **f73r and f73v** — 30 figures, 30 labels each side: days 1–30; same test; two independent sets of 30 is the strength here.
4. **f57v** — the 17-sign string written four times: an alphabet or numeral list; test whether its signs in order match the frequency order or the slot order of signs in running text.
5. **f66r** — the single-sign column beside lines: per-line keys or an index; test sign-vs-line mutual information.
6. **f75v** — ten jars, two words in each: the pair should be "waters of X" style (one constant-role word, one variable); test whether first words of the ten pairs share a slot profile the second words lack.
7. [passage about a held-back leaf removed]
8. [passage about a held-back leaf removed]
9. **f1r** — first word `fachys`: a title or invocation; test whether its sign composition recurs at the head of the other three f1r paragraphs (four paragraphs, four ornate gallows — candidate "Item..." repetitions).
10. [passage about a held-back leaf removed]

## 5. If it is not a cipher

The most likely message-free procedure of the 1400s: a scribe filling pages to an exemplar's *look* by copying and varying words from lines just written — self-copying with small mutations, producing a sellable book of secrets with no content. The test that separates this from my best cipher ideas: in self-copying, a word's spelling should depend most on the words *just above and before it* (similarity decays smoothly with distance on the page and across a page break mid-sheet); in a sheet-keyed system, once you control for the sheet, nearby words should be no more alike than far ones. Measure spelling similarity as a function of distance, within and across line, page, and sheet boundaries, against distance-matched shuffles: smooth local decay that ignores sheet boundaries says copying; flat-within-sheet, stepped-at-sheet says a setting.

## 6. The one thing to do first

Run the sorted-word test (idea 1). It costs an afternoon: one global search for a sign-class precedence order, scored by the share of word tokens whose signs obey it, against within-word shuffles and real languages. Whatever it returns, it cuts the search space in half for everything else: if nearly all words obey one fixed order, then words cannot carry letter sequence, every substitution-of-a-spelled-language idea (including mine, ideas 3, 5, 10) is dead or must be rebuilt on bundles, and the number/record readings (ideas 1, 2, 7, 9) become the live family — with the 57v ring and 66r columns promoted to prime suspects as the written key. If common reversal pairs exist in quantity, the bundle family dies instead and the disc/per-sheet-setting family inherits. No other single cheap test redirects as much of the remaining work, and it needs no held-back pages and no new transcription.