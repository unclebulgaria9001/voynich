## 1. What I looked at

All 27 contact sheets showing 161 open pages at full size, plus the entire typed text of 171 pages in sign order.

---

## 2. Ten ideas for finding a key

**1. Sheet-indexed columnar cipher**
- **System:** A columnar transposition where each folded sheet (two leaves) uses the same key, set when that sheet was written. The writer rearranges signs according to a column-width known per sheet (or derived from the sheet's position in the gathering).
- **What changes and where:** The key changes by sheet (and the SHEET-RESULT lead shows this is load-bearing: two leaves of one sheet are far more alike in spelling than leaves on different sheets). Within a gathering, the key could shift per sheet or stay fixed.
- **Where the key might hide:** First word of each leaf's first page could encode the column count or key order. Or woven into the number of words in the first sentence.
- **How a program would try it:** Loop over each sheet. For each sheet, try columnar depths 2 to 15. For each depth, write out signs column by column, then read row by row. Score the output for English digraph frequency. Report any depth where the trigram entropy matches natural language significantly better than a shuffle of the same page.
- **What a hit would look like:** One or a few depths per sheet where the output's chi-squared test against English trigrams drops 5-fold or more versus shuffled baseline. Retest on the held-back half of open pages.
- **What would kill it:** If two leaves of one sheet do NOT show radically higher spelling-habit overlap than leaves on different sheets in a fresh blind test on sealed leaves.
- **Confidence:** 25

**2. Precision-count wheels as lookup indices**
- **System:** The wheels (and their labels) encode search indices. A 29-star wheel = 29-cell lookup table for which signs map where. A 12-moon wheel = 12 variants of the mapping. Labels name which variant and table to use for the following passage.
- **What changes and where:** The key changes by wheel or by row of jars/moons. A new wheel means a new lookup table; the mapping flips when you move to a different illustrated section.
- **Where the key might hide:** The star/moon/figure counts themselves ARE the key: a 29-count + its label tells you "use row 29 of the master table, indexed by the label's first letter" or similar. The label tells you which row to read.
- **How a program would try it:** Extract the drawn objects from contact sheets (automated image analysis or manual count). For each count (12, 29, 30), build a hypothetical substitution table of that size. Assign each table to the text that follows each wheel. Apply the mapping and score. If the first wheel has 29 elements, assume 29 substitutions and try each permutation of the 26 letters (or 29 sign groups) across those 29 cells. Score the first 20 words after the wheel against a dictionary.
- **What a hit would look like:** One wheel + table size where the output of the following passage jumps from gibberish to 70%+ word hit rate on a dictionary of 1400s words.
- **What would kill it:** If the first word after a wheel does NOT show a sudden change in letter distribution, or if moving between wheel sections shows NO improvement in readability versus staying within one.
- **Confidence:** 35

**3. Margin-star grille or pagination cipher**
- **System:** The 268 margin stars are not random; they form a grille or a page-selector. A star beside a word means "use this word" or "skip to the next group of signs marked by stars" or "shift the key by N positions," where N is the count of stars on that line or section.
- **What changes and where:** The key modulation is per star-marked line or per 10-star span. A line with 3 stars behaves one way; a line with 5 stars behaves another. Or stars mark where cipher text "resets" (a new key starts).
- **Where the key might hide:** The first page with margin stars might reveal the star-count scheme: if every word at a 3-star line uses substitution A, and 5-star lines use B, that's the rule. The stars themselves encode the shifting.
- **How a program would try it:** For each passage, divide by number of margin stars in that passage. Create N groups of words (N = number of stars). Try applying different substitution tables to each group. Score each group separately for English word hit. Alternatively, treat the star count on each line as a Caesar shift: take the word count on that line modulo 26, and shift all signs in that line by that amount.
- **What a hit would look like:** When the signs in high-star-count lines are shifted by the star count, the output shows 2-5x more English words than unshifted, or a bigram entropy drop.
- **What would kill it:** If random 268-star placements in a shuffled text produce the same improvement, or if the star distribution is uniform across all lines (suggesting decoration, not encoding).
- **Confidence:** 30

**4. Line-end position cipher (m-words as anchors)**
- **System:** Words ending in m appear at line ends. This is not chance (the SHEET-RESULT project found m-words cluster at line ends in Currier B). The position (line-end vs. mid-line) modifies the substitution: a sign at a line end decodes as variant A; mid-line, variant B.
- **What changes and where:** The key depends on position within the line. Each sign has two possible meanings (or more) depending on whether it sits at a line boundary.
- **Where the key might hide:** The m-word rule itself is the key: every m-word is an anchor. Count the m-words on each page. That count modulo 26 could be the page's shift value. Or the first m-word's position on the first page sets a baseline.
- **How a program would try it:** Mark every sign at a line end. Apply substitution A to line-end signs, substitution B to others. Try all 26² combinations of shifts. Score the output. Alternatively, decode as: each sign has a single meaning, but that meaning is XORed with the position (1 if line-end, 0 if mid-line), or added/subtracted from a running counter based on paragraph breaks and line breaks.
- **What a hit would look like:** When line-end signs are shifted by one value and mid-line by another, the output jumps from random-looking to natural-language distribution. Retest on sealed pages to confirm.
- **What would kill it:** If m-words do NOT cluster at line ends in a fresh blind count on held-back pages, or if applying position-based shifts to a fake text (same layout, scrambled signs) produces the same effect.
- **Confidence:** 28

**5. The 17-sign ring as a repeating alphabet**
- **System:** The 17-sign string written 4 times around a ring (folio 57v) is not decoration: it is the full substitution alphabet (17 signs representing 17 phonemic groups or all vowels + common consonants). The 4x repetition is redundancy or mnemonic. The columns of single signs on f66r (a matching sheet) show the reverse lookup: 17 columns, one sign per column, telling you which position in the ring each drawn sign maps to.
- **What changes and where:** The key is global: the same 17-sign set applies throughout, but its order might cycle or shift per page or section. Or the ring IS the entire code, and the rest of the book is straightforward substitution using those 17 signs + fillers.
- **Where the key might hide:** Folio 57v and 66r (two halves of one sheet, picked out by ROUND15 as strangest) hold the key explicitly. The 4x ring on 57v is the chart; the single-sign columns on 66r are the lookup grid. The page's position in the book tells you which rotation of the 17-sign ring is in force.
- **How a program would try it:** Extract the 17-sign sequence from the ring on f57v. Hypothesize that these 17 signs stand for the 17 most frequent signs in the plaintext (or a phonetic group: vowels + 12 consonants). Test: apply a substitution where the 17 ring-signs map to common letters (E, T, A, O, I, N, S, H, R, L, D, U, etc.). Decode the first page of text. Score for English words. Try all 17! permutations, or use a genetic algorithm to find the best mapping.
- **What a hit would look like:** When the 17 ring-signs are mapped to the top 17 English letters by frequency, the first page reads at >50% word hit rate. The reverse lookup on f66r should match: its columns should show the same mapping.
- **What would kill it:** If the 17-sign ring on 57v includes signs not found in the rest of the text, or if the single-sign columns on 66r do NOT correspond to a lookup of the ring.
- **Confidence:** 32

**6. Label-to-section key: labels encode which variant cipher to use**
- **System:** Labels (which start with o far more often, and are rarer than running text) name or index a cipher variant. Each drawn section (a wheel, a row of jars, a plant group) has a label. That label tells the reader: "use cipher variant O" or "shift the key by the alphabet position of the label's first letter" or "use the O-row of the master key table."
- **What changes and where:** The key changes at every new label. Labels act as mode-switches. The cipher operates within each labeled section until the next label appears.
- **Where the key might hide:** The distribution of label initial letters across pages. If labels starting with O outnumber those starting with Q by a known ratio, that ratio might encode the shift or the variant count. The first label on the book might be the master key; subsequent labels are relative offsets.
- **How a program would try it:** Extract all labels. For each label initial (O, C, S, etc.), count occurrences. Build a lookup: "each O-label segment uses shift O-A = 14; each C-label uses shift C-A = 2," etc. Apply these shifts to the text that follows each label (until the next label). Score the output for English words.
- **What a hit would look like:** When shifts are applied by label initial, the output within each labeled section shows higher word hit rate than a uniform shift applied throughout.
- **What would kill it:** If labels do NOT correlate with text section boundaries, or if randomly shuffling label positions does NOT degrade the decryption.
- **Confidence:** 27

**7. Currier A and B as two independent or complementary keys**
- **System:** The two writing styles, Currier A and B, correspond to two different encryption schemes. Either: (a) a text written in style A uses key A; style B uses key B, or (b) the two styles are halves of a split cipher — A signs are encrypted one way, B signs another way, and you need both halves to decode.
- **What changes and where:** The key depends on which writing style is in use. If the same sign appears in both styles on the same page, it encodes two different letters.
- **Where the key might hide:** The page or section's style indicates which key to load. Or the style itself encodes a shift: Currier A ≡ no shift (or shift A); Currier B ≡ shift B, etc. The SHEET-RESULT project found spelling leans are "in the ink, not typist habit," so the style and key are intrinsic to the writer's intent.
- **How a program would try it:** Segment the text by writing style (use a visual classifier or manual labeling from the contact sheets, or assume all early pages are one style, later pages another). Apply substitution key-A to style-A text and key-B to style-B text. For key-A, try all 26! permutations (or top 1000 by frequency-matching). Do the same for key-B. Score the combined output.
- **What a hit would look like:** When separate keys are applied to the two styles, the output reads significantly better than a single key applied to both.
- **What would kill it:** If the two styles are written by different hands but show NO difference in letter distribution or error rate, or if applying the same key to both styles produces readable output.
- **Confidence:** 22

**8. Paragraph-to-star density: star count encodes key variant**
- **System:** The 268 margin stars versus 232 paragraphs is NOT a 1:1 mapping. The variance in star count per paragraph is meaningful. A paragraph with 1 star uses variant 1; 2 stars use variant 2, etc. Or the cumulative star count at any point encodes the current shift.
- **What changes and where:** The key modulates every paragraph (or every few paragraphs). A short passage might use a constant key; a longer one might shift once per star-marked line.
- **Where the key might hide:** The first paragraph's star count sets the baseline. Subsequent paragraphs are shifted relative to it: if paragraph 1 has 1 star, paragraph 2 has 2 stars, the shift for paragraph 2 is +1 (or ×2). The rule is encoded in the first few pages.
- **How a program would try it:** For each paragraph, count margin stars. Use that count modulo 26 as a Caesar shift. Apply it to that paragraph. Score the full text. Or use the cumulative star count up to that point as a Vigenere-like key: sum the stars from the start to each paragraph, take modulo 26, use that to shift all signs in that paragraph.
- **What a hit would look like:** When shifts are applied per paragraph by star count, the output reads significantly better than no shifts.
- **What would kill it:** If random re-distribution of stars does NOT degrade the output, or if the star count per paragraph has no correlation with the plaintext's natural-language metrics (entropy, word hit).
- **Confidence:** 20

**9. The zodiac and astronomical wheels encode a master key table**
- **System:** The zodiac wheels on folios 110-121 and bathing wheels on folios 73-76 and similar pages do NOT illustrate content; they encode a lookup table or Vigenere square. Each segment of the wheel (or each of the 12/29/30 items drawn) corresponds to one column of a master substitution table. The position of a word in the text relative to the page (or relative to the nearest wheel) determines which column to use for decoding that word.
- **What changes and where:** The key changes by wheel context. Text appearing after a 12-moon wheel uses a 12-row table; text after a 29-star wheel uses a 29-row table.
- **Where the key might hide:** The wheels themselves. A 29-star wheel = 29 substitutions arranged as a table. The order of the stars/moons/items (clockwise, top to bottom, etc.) IS the key. The labels on the wheel edge (if any) might indicate which column maps to which plaintext letter.
- **How a program would try it:** For each wheel, extract the drawn objects in order. Treat each object as a row of a substitution table. Build a 29×26 table (29 objects, 26 letters, mapping each object-row to a different letter subset). Apply this table to the text that follows the wheel. Score. If multiple wheels appear on a page, treat the page as multiple sections, each with its own table.
- **What a hit would look like:** When tables derived from the wheels are applied to the following text, the output shows >40% word hit rate on a 1400s dictionary.
- **What would kill it:** If the wheels appear on pages that do NOT correspond to changes in plaintext language or letter distribution, or if a random wheel (same number of items but different drawing) produces the same decryption quality.
- **Confidence:** 29

**10. First words and opening ritual: a "prologue key"**
- **System:** The first few words or lines of the book encode the key in a ceremonial or formulaic way. Medieval manuscripts often began with a prayer, dedication, or title that set the tone. This book's first page might contain a cue: the first letter of each line, or the alphabetic sequence of the first N words, or a hidden count in the front matter, encodes the shift or the master alphabet.
- **What changes and where:** The key is global (applies to the whole book) but is encoded in the front. Once decoded from folios 1-2, it is used for all subsequent pages.
- **Where the key might hide:** F001 (the cover), f001_inside_front_cover, and f001r-f002v. The first word on f001r might start with a letter whose position in the alphabet is the global shift (e.g., if the first word starts with C, the shift is 3). Or the first sentence of running text, word by word, spells out a key sequence.
- **How a program would try it:** Extract the first line of each page of the opening. Look for patterns: initial letters, word lengths, or counts of signs. Hypothesize a Vigenere key by reading the first letters of opening lines. Apply this key to the entire book.
- **What a hit would look like:** A simple shift (or Vigenere key) derived from the opening produces readable output on page 50+ without further adaptation.
- **What would kill it:** If the opening shows no special ordering of letters or no detectable pattern, or if the same pattern applied to a rotated or scrambled opening produces equal improvement.
- **Confidence:** 18

---

## 3. A key for each page?

**Against:** The sheet-level spelling habits are not explained by per-page keys; the two leaves of one sheet are far more alike than leaves on different sheets. If each page had its own key, we'd see page-level clustering, not sheet-level.

**For (weakly):** The rule "words ending in m sit at line ends" could mean the scribe was setting keys per line or per paragraph, not globally. And the labels (rarer, different distribution) might be per-section keys.

**Where to place it:** The first word of a page, or the label on that page, most likely. Or the page's position within its sheet (recto vs. verso).

**Single best test:** On sealed pages, measure whether spelling-habit clustering occurs at the sheet level or page level using the same metrics as SHEET-RESULT. If page-level, then each page carries its own key or setting.

---

## 4. Cribs

Locations where the pictures let us guess a word or number:

1. **F67r1 recto, moon wheel:** Twelve moons are drawn with twelve labels. We expect the labels to be the twelve months (Latin or German names) or the twelve lunar months. Test words: "january," "januar," "decembre," "luna," "lunaticus," or month abbreviations. Check the first and last labels for month-name digraphs (Jan ends in -an, Dec in -ec, etc.).

2. **F73r-73v, bathing wheel:** Thirty human figures in a wheel labeled with thirty words. The numbers of water vessels or body parts (hands, heads) are drawn precisely. Test: count the vessels in the picture (10, 20, 30?) and match it to the word count. If 30 figures = 30 labels, the labels might be names, days of the month, or instructions. Test word: "bathe," "water," "day," "figure."

3. **F75v, recipe jars:** Ten or more large jars drawn with labels and ingredients drawn beside them. We expect these to be recipe names (Latin or German: "unguent," "oil," "wine," "honey"). Test words: "-ment" (unguent, liniment), "-ione" (lotion), or plant names inside the jars.

4. **F87r-87v, plant pages with flowers and roots:** The shape of the flower is drawn; we know its rough botanical family. Test: common 1400s plants—"rose," "lily," "sage," "mint," "thyme"—and match the plant's first letter to the label's first sign. Or guess "herba" (herb), "radix" (root), "folium" (leaf).

5. **F67r2, the twelve moon words:** The twelve moons have one label each. If these are the zodiac months, we expect names like "Aries," "Taurus," etc., or lunar phases. Test: "luna," "plenilunium," "novilunium," or zodiac sign names.

6. **F110-121 zodiac wheels:** Text beside the wheel mentions "Aries," "Taurus," etc. if this is a zodiac. Test: zodiac names in Latin or period German, or numbers 1-12 as ordinals ("primus," "secundus").

7. **F160r, labeled bathing figures:** Each human figure in the bath has a word. We guess these are instructions ("dip," "soak," "rise") or body parts ("head," "hand," "foot"). Test words: imperatives or anatomical terms.

8. **F57v and 66r, the 17-sign ring and columns:** The 17 signs are written repeatedly. If this is an alphabet, we expect all major consonants and vowels to appear. Test: check if the 17 signs, when mapped to the 17 most frequent English letters, produce readable output on the facing page.

9. **F134r, three plants with jars of substances:** Each plant is paired with a jar labeled with something we can guess: "oil," "water," "juice," "extract." Test words: "oleum," "aqua," "sucus," "extractum," or color words if the jars are drawn colored.

10. **F140r-141r, numbered bathing or recipe steps:** If there are drawn numerals or repeated objects arranged in rows (5 figures, 10 figures, etc.), the labels might be numbers or ordinals. Test: Roman numerals I-X, or Latin ordinals "primus," "secundus," etc.

---

## 5. If it is not a cipher

If the text is not a code but generated by a procedure with no message:

A **recursive or iterative text-generation rule** using an ordered source (a list of roots, affixes, or nonsense syllables drawn from herbs or astrological terms) is the most likely 1400s parallel. The writer might have used:
- A rule like "per word, pick a root from the herbal list, add an affix from a fixed set, repeat": this would produce the observed word-reuse (since the lists are small and the affixes repeat).
- A **table of fixed trigrams** (like a Markov chain): write each word by drawing 3-sign combinations from a grid in order, with the grid changing per page or section.

The single best test: If the text has no message, it should be **indistinguishable from a Markov-chain sample** drawn at the same trigram/bigram frequency. Run an n-gram language model on the ciphertext and on a 1-order or 2-order Markov sample from it. If the Markov model produces output visually similar (to a blind judge) to the original, it's likely procedural, not encoded.

---

## 6. The one thing to do first

**Run a blind 17-way substitution test on the 17-sign ring (F57v) and single-sign columns (F66r).**

Why: Folios 57v and 66r are marked as the strangest leaves by both human readers and all nine AI models. The 17 signs repeated 4× on 57v are unique in the entire book. The single-sign columns on 66r are unparalleled elsewhere. This suggests these pages hold the master key explicitly. If the 17 signs map to the 17 most frequent English letters (or the 17 phonetically central units), and you apply this to the text facing them (f57r and f58r), a successful decode will jump from random gibberish to >50% English word hit in one step, requiring no secondary search. This is the cheapest, fastest test to rule in or out the most likely "encoded alphabet" hypothesis. If it fails, the key is more subtle (tied to labels, wheels, or page structure), and you proceed to test those next.