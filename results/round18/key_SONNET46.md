---

## 1. What I looked at

All 27 contact sheets: 212 photographs covering the front cover, every photographed opening from f1r to f115v, and the back cover and exterior views. The plant pages run from roughly f1r to f102v, with a break for the cosmological and zodiac foldouts around f67r–f73v and the bathing section around f75r–f84v. The recipe pages (small jar illustrations with running text) begin around f88v and continue through the starred text section. The starred paragraph section (margin stars beside dense columns of text with no pictures) covers roughly f103r to f115v and is the largest single body of text in the book. The last sheet shows only the physical exterior of the binding.

One page stands out that the previous session's summary did not specifically flag: the opening labeled 176_100r shows many small plant drawings arranged in rows across the full page, each with what appears to be a short label above or beside it. This is different from the usual one-plant-per-page layout. It looks more like a visual glossary or reference sheet.

I read the full typed text (171 pages, f1r to f115v) as supplied in the brief, and I read the findings summary in section (b).

---

## 2. Ten ideas for finding a key

Ideas are ordered with the best chances first.

---

**Idea 1: Attack each sheet separately as an independent cipher**

**(a) What the idea is.** Treat the text on each physical sheet as a separate, shorter ciphertext and apply standard cipher-breaking methods to each one independently, rather than to the whole manuscript at once.

**(b) Which finding it builds on.** The sheet test is the strongest result in the whole project (p = 0.0001 and p = 0.0012). Spelling habits — which words appear, how often, in what combinations — are fixed sheet by sheet, not page by page and not section by section. Something changes at the sheet boundary. The most natural explanation for a cipher is that the key changes at the sheet boundary.

**(c) The exact test to run.** For each physical sheet (a folded piece of vellum, typically four pages), extract the text in machine-readable form. Compute the index of coincidence (a measure of how non-random the letter distribution is; random text scores roughly 0.038 for a 25-letter alphabet, and meaningful enciphered text scores higher). Then run the Kasiski test (which looks for repeated fragments and measures their spacing to infer the key length) within each sheet independently. If a key repeats within a sheet but not across sheets, the within-sheet key length will appear as a strong peak, and no such peak will appear when you run the same test on the whole text.

**(d) What a positive result looks like.** A consistent key-length signal — say, 7 or 11 or 17 — appears as a Kasiski peak within most sheets, but no such peak appears in the full manuscript taken together. That would confirm: short repeating key, changed between sheets.

**(e) What a negative result tells us.** If no Kasiski peak appears within individual sheets either, the repeating-key family of ciphers is completely ruled out, including the within-sheet version. That would push the investigation toward a code-book cipher (where words, not letters, are enciphered) or toward a non-cipher explanation.

**(f) How much work it needs.** A few days of programming if the text is already machine-readable and tagged with sheet numbers. The Kasiski and index-of-coincidence calculations are well-known and have open-source implementations.

**(g) What it needs that you do not yet have.** A table that maps each line or paragraph of the transcription to its physical sheet number. The sheet number is not the same as the folio number: a folio is a single leaf, and a sheet is two leaves folded together (so folio 1 and folio 8 are on the same sheet, for example). The physical structure of the quires needs to be mapped precisely.

**(h) Likelihood (1 = long shot, 5 = strong favourite).** 4. This is the strongest lead and has not yet been tried at the per-sheet level.

---

**Idea 2: Use line-end `m` words as cribs for Latin grammatical endings**

**(a) What the idea is.** Words ending in the character `m` pile up at line ends. In Latin, the most common line-end word endings are -m: accusative singular of nouns (e.g. *aquam*, *herbam*, *vinum*), and common adverbs and conjunctions (e.g. *iam*, *tum*, *cum*, *etiam*, *quam*, *tam*, *jam*). If the manuscript is a cipher of a Latin text, the same grammatical pressure would push -m endings to line ends. Use the most frequent line-end `m` words as guesses for specific Latin words.

**(b) Which finding it builds on.** The documented line-end `m` clustering and the "tie" effect (the statistical connection between adjacent words drops sharply at line ends, suggesting line ends coincide with real linguistic boundaries — the ends of phrases or clauses). These two findings together are consistent with a Latin text where clauses end at line ends.

**(c) The exact test to run.** List all word-types that end in `m` in the transcription. Rank them by frequency. The five or ten most common ones are candidates for Latin function words ending in -m. For each candidate, try assigning it to a Latin word (starting with *cum*, *iam*, *tam*, *etiam*, *quam*). If even one assignment is consistent — meaning the letters implied by the assignment do not contradict each other elsewhere in the text — that is a crib. Then extend: if `m` = final -m and the five characters before it are known from other assignments, check whether those characters produce a recognizable Latin stem.

**(d) What a positive result looks like.** Two or more of the most frequent line-end `m` words map to common Latin words ending in -m, and the implied character substitutions are consistent (the same character always maps to the same Latin letter, and no Latin letter is mapped from two different characters).

**(e) What a negative result tells us.** The language is not Latin, or the line-end `m` effect is a cipher artifact (something in the cipher mechanism produces `m` at line ends regardless of the plaintext). It would not rule out all languages, but it would rule out Latin, which is the strongest candidate given the manuscript's time and place.

**(f) How much work it needs.** One to two weeks. Listing the line-end `m` words takes a day. Building and checking substitution tables takes another week of careful hand-work, since each proposed assignment must be checked for consistency across the whole text.

**(g) What it needs that you do not yet have.** A machine-readable transcription with line-position tags (which word is last on each line), and a reference list of common Latin words ending in -m with their frequencies in medieval Latin texts.

**(h) Likelihood.** 3.

---

**Idea 3: Test whether the f57v ring is an Alberti cipher disk and try all 17 rotations**

**(a) What the idea is.** The ring on f57v contains 17 signs, written four times round the same circle. An Alberti cipher disk (invented in the 15th century, the same era as this manuscript) has two rings: one with plaintext letters, one with cipher letters. Rotating the inner ring gives a different substitution. If the 17-sign ring is one side of such a disk, there are only 17 possible rotations, all of which can be tried in a few hours.

**(b) Which finding it builds on.** The f57v ring is unique in the manuscript — it is the only page that writes the same sequence of signs in a circle, four times. The number 17 is also notable because it is a prime, and prime-length keys have no periodic sub-structure to discover accidentally. The fact that the ring is written four times suggests the author was demonstrating the structure, not just decorating.

**(c) The exact test to run.** Transcribe the 17 signs of the ring carefully and in order. Write out all 17 rotations (rotation 0 = signs in their original order, rotation 1 = shift by one position, etc.). For each rotation, pair the 17 signs with the 17 consonants of some target alphabet (Latin has 20-odd letters; pick the 17 most common, or use a 17-letter reduced alphabet). Apply that substitution to the full text (or to the first sheet alone). Check the result against a list of common words in Latin, Italian, German, and Hebrew. Even a handful of real words appearing by chance is a signal worth following.

**(d) What a positive result looks like.** One of the 17 rotations produces a text in which common Latin (or other language) words appear far more often than expected by chance. Even three or four common words appearing in the same short passage would be notable.

**(e) What a negative result tells us.** The ring is not a substitution cipher disk for the main text, or the target language is wrong. It does not rule out the ring being a key for a subset of the text, or a demonstration of a different cipher type (a transposition key, for example).

**(f) How much work it needs.** Two to three days. The main work is careful transcription of the ring and writing the testing code.

**(g) What it needs that you do not yet have.** A high-resolution image of f57v with the ring transcribed sign by sign in order, agreed with other researchers. The signs in the ring may include some that appear nowhere else in the main text, which is worth noting.

**(h) Likelihood.** 3.

---

**Idea 4: Treat the f66r column-head page as a homophonic substitution table for the bathing section**

**(a) What the idea is.** The page labeled f66r in the contact sheets has single signs as column headings, with text in columns beneath. If each column head is a plaintext letter and the column's contents are the cipher signs that can substitute for it (a homophonic cipher, where one letter can be written several ways), then the page is a printed key. The bathing section immediately following it is the most natural target.

**(b) Which finding it builds on.** The project has ruled out a homophonic cipher for the whole text by comparing with the Copiale cipher. But that ruling may have been based on the full text's statistics. The bathing section is a distinct section. If the f66r page is a local key — only for the pages around it — the full-text analysis would not catch it.

**(c) The exact test to run.** Carefully transcribe f66r: list each column head and the signs beneath it. Check whether the signs beneath each column head are a subset of signs found in the main text, or whether some are unique to this page. Then build a substitution table: column head → one or more cipher signs, and cipher sign → column head letter. Apply that table to f75r–f84v (the bathing section) with each cipher sign replaced by its column-head letter. If a consistent string of real letters emerges, the table is working.

**(d) What a positive result looks like.** The bathing section, deciphered with the f66r table, produces strings of letters that contain recognizable words in some language, even if many words remain unclear.

**(e) What a negative result tells us.** The f66r page is not a substitution table for nearby text, or the bathing section is in a different cipher from the pages around f66r.

**(f) How much work it needs.** One to two days if f66r has already been transcribed. The transcription itself, if not done, could take a week (the page is structurally unusual and may be harder to read than normal pages).

**(g) What it needs that you do not yet have.** A careful, agreed transcription of f66r, with the column structure intact.

**(h) Likelihood.** 3.

---

**Idea 5: Map the 268 margin stars to find which 36 are not at paragraph starts**

**(a) What the idea is.** The starred text section has 268 margin stars and 232 paragraphs. Those 36 extra stars must be somewhere other than paragraph starts. If their positions are consistent — always at the same point within a paragraph, always before a certain type of word — they might be marking references, entries in a code book, or section breaks in a hidden structure.

**(b) Which finding it builds on.** The 268/232 count discrepancy, documented in the project's findings. Stars in medieval manuscripts are used for many purposes: cross-references, corrections, marginal glosses, and index markers in some alphabetical lists.

**(c) The exact test to run.** Go through the starred section page by page and mark each star's position precisely: at the very start of a paragraph, at the start of a line within a paragraph, in the middle of a line, or at the end of a line. Count how many are in each position. For the 36 non-paragraph-start stars, list the word that follows each one. Check whether those words have anything in common: same first character, same length, same position in a phrase.

**(d) What a positive result looks like.** The 36 extra stars all appear before words that share a first character, or all appear at the same position within their paragraph (say, always at the third line), or they alternate in a pattern. Any regularity would suggest they are index markers pointing to specific entries in some external reference — possibly a code-book.

**(e) What a negative result tells us.** The star count is a transcription discrepancy (some marks were counted as stars that are not, or some paragraph breaks were missed). That would still be useful: fixing the count would simplify further analysis.

**(f) How much work it needs.** One to two weeks of careful page-by-page work, comparing the transcription against the photographs.

**(g) What it needs that you do not yet have.** High-resolution photographs of the starred section with consistent lighting. The position of a star on a line can be hard to judge from low-resolution images.

**(h) Likelihood.** 3.

---

**Idea 6: Run an index-of-coincidence test with period 17 within individual sheets**

**(a) What the idea is.** The number 17 appears in the f57v ring and may be significant. A Vigenère-style cipher with a 17-character key would not show up in the full-text Kasiski test (the project has ruled out repeating keys of 2–120, but perhaps that test was run on the full text, not within individual sheets). Within a single sheet, a key of length 17 might be detectable.

**(b) Which finding it builds on.** The sheet test (spelling fixed by sheet), the f57v ring (17 signs), and the fact that repeating-key tests on the full text found nothing.

**(c) The exact test to run.** For each sheet independently, split the character sequence into 17 interleaved streams (characters at positions 1, 18, 35, … in stream 1; characters at positions 2, 19, 36, … in stream 2; etc.). Compute the index of coincidence for each of the 17 streams. If the key length really is 17, each stream was enciphered with the same key character (a Caesar shift), so each stream should have an elevated index of coincidence compared to the mixed stream. Compare the 17 within-stream indices against 17 random splits as a control.

**(d) What a positive result looks like.** The 17 within-stream indices are consistently higher (closer to natural-language values) than 17 random splits of the same sheet.

**(e) What a negative result tells us.** The key period is not 17, or the cipher is not a Vigenère-family cipher.

**(f) How much work it needs.** One to three days of programming.

**(g) What it needs that you do not yet have.** Sheet-tagged machine-readable text (same requirement as Idea 1).

**(h) Likelihood.** 2. The number 17 may be a coincidence, and this test has a high chance of returning nothing. But it costs very little to try after Idea 1 is running.

---

**Idea 7: Use the labeled plant grid on f100r as a crib source, with a formal botanical identification effort**

**(a) What the idea is.** The page labeled 176_100r in sheet 23 shows many small plant drawings arranged in rows, each with a label. If even two or three plants can be identified from their shape, those labels become cribs: we know roughly what the word means. That is different from the earlier plant-name tests, which may have worked on individual plant pages where only one plant appears and identification is harder.

**(b) Which finding it builds on.** The visual evidence from f100r (a grid of labeled plants, unlike the standard one-plant pages); the fact that the plant-name, zodiac-name, recipe-label, and row-label tests all returned nothing; and the documented `o`-initial label pattern (which tells us something about the cipher's structure even if the words themselves are still unknown).

**(c) The exact test to run.** Get a high-resolution scan of f100r. Send it to at least two people independently — one a historian of medieval botany, one a botanist familiar with 15th-century European herbs — and ask them to identify as many plants as they can by visual features (leaf shape, flower form, root structure). For each identified plant, compile the most likely names in Latin, Italian, German, and Czech (the manuscript's probable origin area). Then check whether any of those names, encoded through some consistent substitution, matches the label on that plant. Run the check for all identified plants simultaneously, looking for a substitution table that works for more than one plant at once.

**(d) What a positive result looks like.** Two plants whose labels agree on the same substitution table. Even two plants would give 10–15 character pairings, which is enough to test against the rest of the text.

**(e) What a negative result tells us.** The plants on f100r are not identifiable real species (they may be stylized or imaginary), or the labels do not name the plants (they might label a property, a use, or a code category instead).

**(f) How much work it needs.** One to two months, mostly waiting for the botanical experts' responses. The cipher-checking step, once identifications are in hand, takes a few days.

**(g) What it needs that you do not yet have.** A high-resolution scan of f100r specifically (the contact sheet shows it but at reduced size); access to two botanical historians willing to work on an uncertain problem; and a database of medieval plant names in multiple languages.

**(h) Likelihood.** 2. Prior plant-name tests found nothing, so this idea faces the same obstacle. But f100r's grouped format gives more context per label, which may help identification.

---

**Idea 8: Use first-paragraph words beginning with `p` and `f` as cribs for opening particles**

**(a) What the idea is.** Words beginning with `p` and `f` crowd first lines of paragraphs. Medieval texts in many languages open sentences and paragraphs with specific particles: in Latin, *primum* (first), *post* (after), *post haec* (after these things), *fac* (make), *fiat* (let it be), *funde* (pour); in Italian, *poi* (then), *per* (for), *fa* (make); in German, *für* (for). If the paragraph-opening `p` and `f` words map to such particles, their short length and predictable form make them useful cribs.

**(b) Which finding it builds on.** The documented first-line `p` and `f` crowding; the tie effect (line structure matches real language structure).

**(c) The exact test to run.** List all word-types beginning with `p` and all beginning with `f` that appear in first-line positions. How many unique types are there? If only 3–5 unique `p` words account for most first-line `p` occurrences, that is consistent with a small set of opening particles. For each of those words, list its length. Then check: do any two-character `p` or `f` words match the shape of common particles (*po*, *fa*, *fi*, *pu*) under a simple substitution?

**(d) What a positive result looks like.** A small closed vocabulary of `p` and `f` words appears only or mostly in first-line positions, with lengths that match the most common particles in Latin or one other candidate language.

**(e) What a negative result tells us.** The `p` and `f` crowding is a cipher artifact — something in the cipher mechanism tends to produce signs that look like `p` or `f` at line and paragraph starts, without those signs being related to the plaintext's first letters.

**(f) How much work it needs.** One week of text analysis.

**(g) What it needs that you do not yet have.** Line- and paragraph-tagged transcription; a frequency list of medieval Latin and Italian paragraph-opening words.

**(h) Likelihood.** 2.

---

**Idea 9: Formally examine what is tucked inside the back cover**

**(a) What the idea is.** Sheet 26 (image 207, labeled "Back_flyleaf_verso_inside_back_cover") appears to show a folded piece of material inside the back of the book. If this is a separate insert (not part of the original binding), it may carry text in a recognizable script or language — a note, a key, a name, an owner's mark.

**(b) Which finding it builds on.** Visual evidence from sheet 26. Medieval books often have inserted notes, ownership marks, or key sheets tucked inside their covers. If this manuscript was used by someone who needed to remember the cipher, a small note inside the cover is exactly where it would go.

**(c) The exact test to run.** Ask Yale's Beinecke Library for a high-resolution photograph of the inside back cover with the folded material opened flat, taken under raking light and ultraviolet. Describe what you are looking for without suggesting what you hope to find. Have the result examined by a manuscript conservator and a paleographer.

**(d) What a positive result looks like.** The insert carries legible text in Latin or another European language that names the author, the subject, or a key for the script.

**(e) What a negative result tells us.** The material inside the cover is a repair patch, a bookbinder's waste scrap, or a blank endpaper. That is the most likely result, since the Beinecke would have noticed obvious text during cataloguing.

**(f) How much work it needs.** A single formal letter to the Beinecke requesting the photograph. The Beinecke has been cooperative with researchers in the past, though responses can take months.

**(g) What it needs that you do not yet have.** Permission from the Beinecke; a contact there; a conservator willing to examine the result.

**(h) Likelihood.** 1. This would almost certainly have been noticed already. But it costs only a letter to check.

---

**Idea 10: Build a character-to-label map using the `o`-initial label pattern**

**(a) What the idea is.** Labels start with `o` far more often than running text does. If `o` in label position is the cipher sign for a letter that commonly starts the kind of words used as labels (plant names, ingredient names, zodiac names), then `o` maps to that letter. In Latin, plant names frequently start with A (arum, asphodel, artemisia, agrimonia, ambrosia), which is also the most common initial letter in many herbal glossaries. In German, many plant names start with vowels or with specific consonants. This gives a testable hypothesis: `o` → A.

**(b) Which finding it builds on.** The documented `o`-initial label preference; the contrast with `q`-initial words (almost never in labels), suggesting the first character in labels carries real information about the word.

**(c) The exact test to run.** Collect every label in the manuscript (plant labels, zodiac labels, bathing-section labels if any). Record the first character of each. Build a frequency table of label-initial characters. For each character, check: if this character maps to the letter A in Latin, does that mapping hold consistently elsewhere — meaning, whenever this character appears in the same position in running text, is it also consistent with A?

**(d) What a positive result looks like.** The character `o` maps to A in a way that is consistent not just in labels but in a sample of running text. At minimum, `o` in label positions never violates the mapping (it never forces a word to start with a letter that is impossible in the target language).

**(e) What a negative result tells us.** The `o` preference in labels is a structural marker — perhaps a word-separator that the scribe wrote at the start of every label, not part of the word itself. That would mean the real first letter of each label is the second character, not the first. This would be valuable negative knowledge.

**(f) How much work it needs.** One week.

**(g) What it needs that you do not yet have.** A complete list of all labels with their transcriptions, tagged by section (plant, zodiac, bathing, recipe); and a frequency list of initial letters in medieval Latin herbal vocabulary.

**(h) Likelihood.** 2.

---

## 3. A key for each page?

Probably not. The evidence points the other way.

The sheet test (p = 0.0001) shows that spelling habits follow the physical sheet — a folded piece of vellum that makes four pages — not the individual page. If the key changed page by page, you would expect the statistics to follow page boundaries. They follow sheet boundaries instead.

The most likely picture is: whoever wrote the text used a consistent method within each sheet, then changed something — possibly a key word, a rotation, a starting position — when picking up the next sheet. Within a single sheet, the cipher is consistent. Across sheets, it shifts.

This is actually more encouraging than a page-by-page key, because it means each sheet is a longer, more analysable stretch of consistent cipher text.

One complication: the manuscript is not all in the same hand, and the two main writing styles (Currier A and Currier B) do not align neatly with sections. If the styles reflect two different scribes using the same system, the key might change by scribe as well as by sheet. If they reflect two different systems, some sheets could be in A and some in B, and mixing them in one analysis would obscure both.

The right first move is to do the sheet-level analysis (Idea 1) separately for Currier A sheets and Currier B sheets.

---

## 4. Cribs

A crib is a place in the text where the picture gives us a reasonable guess at what a word means. Here are the best candidates, from most to least useful.

**1. The zodiac ring labels (f67r, f73v, and similar).**
The 12-section wheels in the zodiac pages each have a word or short phrase in each section. Those sections correspond to the 12 months or zodiac signs. Medieval manuscripts in this tradition label them in Latin: *Aries*, *Taurus*, *Gemini*, and so on; or the month names *Ianuarius*, *Februarius*, and so on. Even if the target language is not Latin, the zodiac names were known across Europe in Latin form. This gives 12 word guesses — the 12 zodiac names — for the 12 label positions on those pages. That is 12 cribs at once, which is an unusually rich source.

**2. The f100r labeled plant grid.**
Many small plants, each labeled. If even a few are identifiable (see Idea 7), their labels are cribs. This is richer than single-plant pages because the grid gives more plants per photograph and more chances to match.

**3. Recipe jar labels (f88v–f115v).**
The recipe pages show jars next to the text. The word immediately labeling or following a jar is likely the name of the container or its contents. Medieval Latin recipes use *olla* (pot), *ampulla* (flask), *vas* (vessel), and similar. Even if the word names the contents, the first word after the jar picture should be a noun, probably in a specific grammatical form.

**4. The bathing-section figure labels.**
The pools of figures sometimes have text labels close to individual figures or to the pool itself. If those labels name what the figure represents (a personification, a body part, an element), they could be cribs for short nouns.

**5. The first word of the whole text (f1r).**
In many medieval manuscripts the first word or phrase is a formal opening: *Incipit* (here begins), *De* (concerning), *Liber* (book), or a title. If the manuscript is a treatise, the first word is likely a preposition or a noun in the title phrase. This gives a crib for one or two words, with the strong constraint that the phrase is probably short and formulaic.

**6. The paragraph-opening words in the recipe section.**
Medieval recipe books open each recipe with a phrase like "Ad [disease]" (for the [disease]) or "Recipe" (take). The word at the start of each recipe paragraph in the recipe section (f88v onward) is a likely crib for such an opening word.

**7. The f57v ring itself, if it is a repeated phrase.**
If the 17-sign ring is a repeated word or phrase (a motto, a name, a prayer), and if the text elsewhere contains that same sequence, it is a self-confirming crib. The phrase "in nomine dei" (in the name of God) is 15 characters in Latin, close to 17.

**8. The 12-moon wheel (f67r) segment labels.**
Each of the 12 segments of the moon wheel probably labels a month. The 12 medieval Latin month names range in length from 4 to 9 letters. Having 12 labels of varying lengths for a known set of words is a usable crib even before any plant identification is done.

**9. The column heads on f66r.**
If those column heads are sign names or letter names, and if the scribal tradition of the time named letters (as in the Hebrew tradition of naming aleph, bet, gimel…), the column heads might be cribs for the names of the signs themselves.

**10. Numbers in the zodiac foldouts.**
Some zodiac pages in the contact sheets appear to have numerals or counting marks. If the signs 1–12 appear near the zodiac pictures, that gives 12 words whose meanings (one, two, three… or first, second, third…) are known, in whatever language was used.

---

## 5. If it is not a cipher

Three alternatives deserve serious attention.

**A constructed language.** Someone invented a language — its own grammar, vocabulary, and script — and wrote in it. This would explain why the text has statistical properties consistent with natural language (Zipf word distribution, the tie, line-end effects) but resists all cipher-breaking methods: there is no plaintext language to map it back to, because the vocabulary and grammar were made up. This is not as far-fetched as it sounds; the history of constructed languages goes back to the 12th century (Hildegard of Bingen constructed her own language and script, and the manuscript dates from roughly 300 years after her). A constructed language used by a small group for internal communication would be effectively unreadable from the outside.

**A stenographic or abbreviation system.** Medieval shorthand (Tironian notes, Carolingian abbreviations) could produce text that looks like a novel script to an outsider. If the manuscript records something that needed to be written fast — lectures, dictated material, meeting notes — a heavily abbreviated shorthand in a personal system could explain the word-like structure. The same scribe would abbreviate the same words the same way, producing the repeating "words" we see, and the abbreviations would change slightly between scribes (explaining Currier A vs. B).

**A deliberate fraud.** The manuscript might be a forgery designed to look like an important secret text, written to sell to collectors. The 15th-century market for exotic manuscripts was real. A forger who was careful — who built in plausible word-structure statistics deliberately — would produce text that resists analysis indefinitely. The strongest argument against this is that building in the tie effect (the statistical connection between adjacent words, cutting at line ends) would require deep knowledge of linguistics that simply did not exist in the 15th century. A forger in 1420 did not know about index-of-coincidence analysis or word-transition statistics. So if the text has those properties, they are probably real, not planted.

The constructed-language explanation is the most compatible with everything the project has found. It would explain the statistics, the internal structure, and the complete resistance to cipher-breaking. It would also explain why the pictures and the text seem thematically related (a constructed language would be used to write real content) while no known language matches. The practical implication is that if Idea 1 through Idea 10 all fail, the project should consider commissioning a statistical comparison between the manuscript and confirmed constructed-language texts (Hildegard's *Lingua Ignota*, Wilkins's *Essay Towards a Real Character*, Blissymbolics) rather than continuing to try known cipher types.

---

## 6. The one thing to do first

**Run the per-sheet index-of-coincidence and Kasiski analysis (Idea 1), separately for Currier A sheets and Currier B sheets.**

This is the right first move because:

The sheet test is the strongest result in the project, with a significance level (p = 0.0001) that far exceeds anything else. Something real changes at the sheet boundary. That something is most likely either a cipher key or a scribal assignment. Either way, it means the manuscript should not be treated as one long ciphertext; it is at least 20 shorter ones.

Shorter, more uniform ciphertext sections are easier to attack. If the whole text resists Kasiski analysis because the key changes every few hundred characters (once per sheet), then each sheet independently might show the repeating-key signal clearly.

This test requires nothing that is not already in hand: a machine-readable transcription, the physical quire structure (which folios are on which sheet), and a few days of programming. It does not require botanical experts, access to Yale, or any new data. It is the fastest way to find out whether the sheet boundary is a key boundary.

If the test produces a consistent key-length signal within sheets — say, a peak at 7 or 11 or 17 — the project moves from "unknown system" to "Vigenère-family cipher, key of length N, changing between sheets." That is a problem with known methods and a finite search space. At that point, breaking even one sheet is likely to follow within weeks.

If it produces nothing, the project has ruled out the repeating-key family definitively and can move on to code-book and constructed-language explanations with that negative result firmly in hand.