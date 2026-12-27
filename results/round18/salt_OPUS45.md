## 1. What I looked at

All 27 contact sheets (161 photographed openings), the full project findings in section (b), and the complete transcription of 171 pages.

---

## 2. Does the text look salted?

**Sheet level — FOR: strong (75/100)**

The two leaves of one folded sheet share spelling habits far more than leaves on different sheets, even when section and scribe are held fixed. This is the clearest signal in the project's findings. Something was set once per sheet before writing both sides.

Evidence from text: folios 57v and 66r (two halves of one sheet) share two signs seen nowhere else (`x` forms). The late plant pages (folio 87 onward) lean toward recipe-page spelling, and those pages sit together physically.

**Page level — FOR: moderate (50/100)**

Labels behave differently from running text (rarer, start with `o` far more often, almost never with `q`). The first word of many pages starts with common patterns like `p`, `t`, `k`, `f` followed by standard elements. This could mean either (a) a page-level setting, or (b) labels are simply a different word class.

Against: pages on the same sheet share habits more than pages on different sheets, suggesting the sheet, not the page, is the natural unit.

**Paragraph level — FOR: moderate (55/100)**

The first line of a paragraph behaves differently: `p` and `f` signs crowd there. The 268 margin stars against 232 paragraphs on starred text pages show something is marked at nearly-paragraph scale.

Example: on f103r, nearly every paragraph opens with a `p` or `s` word, while interior lines open more variably. Words like `polchedy`, `pchedar`, `psheody` cluster at paragraph starts across starred pages.

**Line level — FOR: strong (70/100)**

Words ending in `m` sit at line ends, mostly in Currier B (e.g., `daiin`, `dam`, `am`, `om` forms crowd rightward on f75r-f77r). The tie between neighbouring words nearly stops at line breaks. The first line of a paragraph has different sign frequencies.

Against: the line-end effect could be spacing-driven (the writer chooses an ending form to fill out the line) rather than a resetting salt.

---

## 3. Eight ways a salt could have worked in the 1400s

### 1. Sheet-based starting position on a cipher disc

**Fixed part:** One alphabet ring on a disc; a table or rule for converting plaintext to ciphertext.

**Changing part:** Before writing each sheet, the writer turns the disc to a new starting position. That position is recorded implicitly by writing a marker sign (or the first word) that encodes the offset.

**How the writer chose it:** Possibly the folio number mod some cycle, or an arbitrary choice written as the first sign.

**How a reader would recover it:** The first sign of the first word on the recto of each sheet tells the disc setting. Or: the reader knows the gathering sequence and derives the offset from position.

**Prediction:** Sheets whose first signs match should have more similar word lists than sheets whose first signs differ, even when section and scribe differ.

**Test:** For each pair of sheets, compute word-list similarity (Jaccard or cosine on bigram frequencies). Group pairs by whether their first signs match. Compare the two distributions; shuffle sheet-first-sign assignments 10,000 times to get a null distribution; report p-value.

**What would kill it:** No significant difference, or the difference vanishes when controlling for scribe/section.

**Confidence:** 40/100.

---

### 2. Paragraph-opening word as a substitution-table selector

**Fixed part:** A set of substitution tables (say 10–20), each mapping plaintext letters to ciphertext signs.

**Changing part:** The first word of each paragraph is not a word but a table-selector: it names which table to use for that paragraph.

**How the writer chose it:** The first word is chosen from a fixed vocabulary of selectors (possibly the `p`/`t`/`k`/`f` words that crowd paragraph starts).

**How a reader would recover it:** Recognise the first word as a selector from a memorised list, then apply that table to the rest of the paragraph.

**Prediction:** First words of paragraphs should come from a small vocabulary, should be rarer in non-first positions, and paragraphs sharing the same first word should have more similar internal sign frequencies.

**Test:** (a) Count how often each first word appears elsewhere; expect low overlap. (b) For paragraphs sharing a first word, compute bigram/trigram similarity of the remaining text; compare to random paragraph pairs. Shuffle paragraph–first-word assignments to get null.

**What would kill it:** First words are common interior words, or same-first-word paragraphs show no extra similarity.

**Confidence:** 35/100.

---

### 3. Drawn count as a numerical salt

**Fixed part:** A substitution or transposition rule.

**Changing part:** The number of drawn objects on the page (leaves, petals, roots, stars, rays, figures) selects a table row or a shift value.

**How the writer chose it:** The drawing was done first; the writer counted and used that count.

**How a reader would recover it:** Count the same objects on the drawing.

**Prediction:** Pages with the same drawable count share spelling habits beyond what section explains. Example: folios with 7-lobed plants share word endings more than folios with 5-lobed plants.

**Test:** For each herbal page, record (a) leaf count, (b) word-ending distribution. Correlate (a) with principal components of (b). Shuffle counts to get null.

**What would kill it:** No correlation; the picture-count test already found nothing on recipe pages for passage length, though it did not test spelling habits.

**Confidence:** 25/100.

---

### 4. Gathering or quire position as a fixed offset

**Fixed part:** A cipher method.

**Changing part:** The gathering number (I, II, III...) or the bifolium depth within the gathering (outer, middle, inner) sets an offset.

**How the writer chose it:** Known from the manuscript's physical structure.

**How a reader would recover it:** The reader knows the original gathering order.

**Prediction:** Sheets at the same depth across different gatherings share spelling habits more than sheets at different depths within the same gathering, beyond what section explains.

**Test:** Identify bifolium depth from codicological data (some is published). Group sheets by depth; test whether depth explains variance in bigram frequencies after controlling for section and scribe.

**What would kill it:** No depth signal; the sheet-level effect is fully explained by adjacency, not depth.

**Confidence:** 30/100.

---

### 5. Line-initial sign as a per-line rotor advance

**Fixed part:** A cipher disc or tableau.

**Changing part:** At each line break, the disc advances one step (or resets). The first sign of the line encodes the new position.

**How the writer chose it:** Implicit from the previous line's end or from a rule (advance by 1 each line).

**How a reader would recover it:** The first sign of each line tells the setting, or the reader knows to advance by 1 each line.

**Prediction:** Lines whose first signs match should have more similar interior-sign distributions. The line-end-to-next-line-start pair should show low mutual information (the tie is cut), while within a line the tie is high.

**Test:** Measure mutual information (a) between adjacent words within a line, (b) between last word of line N and first word of line N+1. Expect (b) << (a). Then test whether lines with the same first bigram share interior bigram frequencies.

**What would kill it:** Already partly confirmed: the tie nearly stops at line ends. What would kill the salt interpretation: lines with the same first bigram show no extra similarity.

**Confidence:** 45/100.

---

### 6. Date or calendar position written into the first word

**Fixed part:** A cipher method.

**Changing part:** The day of the month (1–30), or the zodiac position (1–12), written as the first word or in a margin mark.

**How the writer chose it:** From the calendar.

**How a reader would recover it:** The first word or a margin star encodes the date; the reader knows the cipher for dates.

**Prediction:** Pages whose first words share a structure (same length, same ending) were written on the same day or under the same zodiac sign, and should cluster by date-markers elsewhere in the book (if any survive).

**Test:** Group pages by first-word structure; test whether groups correspond to any external dating evidence or to the 268 margin stars.

**What would kill it:** No grouping; first words do not form a small date-like vocabulary.

**Confidence:** 20/100.

---

### 7. The 17-sign ring string on folio 57v as a rotating key

**Fixed part:** The 17-sign sequence written four times around the ring (the same string repeated).

**Changing part:** The starting position within that 17-sign cycle, chosen per page or per sheet.

**How the writer chose it:** The writer (or reader) aligns a pointer to a position on the 17-sign ring; that position is recorded as the first sign of the page.

**How a reader would recover it:** The reader looks at the first sign, finds it on the ring, and knows the offset.

**Prediction:** The 17 unique signs in that string should appear as first signs of other pages more often than random signs, and pages sharing a first sign should share habits.

**Test:** Identify the 17 signs. Count their frequency as first signs versus as general signs; expect first-sign enrichment. Test whether pages with the same first sign (from that 17) share bigram frequencies.

**What would kill it:** The 17 signs are not enriched as first signs; or no habit-sharing.

**Confidence:** 30/100.

---

### 8. Label as a local salt for its own paragraph or row

**Fixed part:** A word-building rule.

**Changing part:** Each label beside a drawing sets a local salt for the paragraph or row beside it. The label encodes the table or offset; the running text beside it uses that setting.

**How the writer chose it:** The label is chosen or derived from the drawing (a name, a number of parts).

**How a reader would recover it:** The label tells the table; the reader applies it to the adjacent text.

**Prediction:** Labels and their adjacent paragraphs should share beginnings, endings, or spelling patterns more than labels and distant paragraphs.

**Test:** Already done: the row-label test found nothing for shared beginnings or endings. But a subtler version: test whether the first sign of a label predicts the first sign of the adjacent paragraph's words.

**What would kill it:** Already weakened by the row-label null result. Would be killed if no label-paragraph correlation appears under any sign-matching rule.

**Confidence:** 15/100.

---

## 4. Candidate salts you can actually see

| Candidate | Pages where visible | Unit it would set | How to test |
|-----------|---------------------|-------------------|-------------|
| First word of page | nearly all pages (e.g., f1r `fachys`, f75r `kchedykary`) | page | Group pages by first-word structure; test within-group bigram similarity |
| First sign of paragraph | starred pages (f103r–f115v) | paragraph | Compare paragraphs sharing first sign to random pairs |
| Oversized or decorated initial | f1r has a larger first letter; some paragraphs start with a gallows | paragraph | Mark pages with decorated initials; test spelling-habit grouping |
| Column of single signs | f66r has ~35 single signs in a column | page or book-wide key | Test whether column signs are enriched as first signs elsewhere |
| 17-sign ring string | f57v (four repetitions of the same 17 signs) | sheet or page | Test enrichment as first signs; test habit-sharing for pages with matching first sign from the 17 |
| Margin star | starred pages (268 stars vs 232 paragraphs) | paragraph or sub-paragraph | Group paragraphs by star presence; test habit differences |
| Count of drawn leaves/petals | herbal pages (e.g., f7r has 7 lobes, f14r has 5) | page | Correlate leaf-count with bigram frequencies |
| Count of stars or rays on wheel | f67r (12 moons, 12 rays), f68r (29 stars), f73r/v (30 figures) | page | Test whether pages with same count share habits |
| Count of figures in a ring | bathing pages (e.g., f75v has 10 jars with words inside) | page | Correlate figure count with word frequencies |
| Folio number visible in margin | some pages show quire marks or numerals | sheet | Group by folio number mod cycle; test habit-sharing |
| Position in gathering (outer/middle/inner) | recoverable from codicology | sheet | Group by bifolium depth; test after controlling for section |
| Label starting with `o` vs other letter | recipe pages (labels start with `o` far more often) | row or label | Test whether `o`-initial labels sit beside `o`-initial running words |
| First word ending in `y` vs `m` vs `n` | throughout (endings vary by position) | line or paragraph | Group lines by first-word ending; test similarity |
| Lone word set apart from text | a few pages have isolated words near drawings | paragraph | Test whether the lone word's structure predicts adjacent text |
| Visible ink colour or pen change | some pages show lighter/darker ink patches | section | Group by ink shade (needs image analysis); test habit-sharing |

---

## 5. Undoing a salt without knowing it

### Method 1: Find the best sign-swap that aligns each pair of sheets

1. For each sheet, build a frequency vector of all bigrams (or trigrams) in its text.
2. For each pair of sheets A and B, search for a permutation of signs that, when applied to sheet B's text, maximises the cosine similarity of the two frequency vectors.
3. Use a greedy or hill-climbing search: repeatedly swap the labels of two signs in B, keeping swaps that increase similarity.
4. Record the best-found similarity and the permutation for each pair.
5. If a consistent salt exists, pairs from adjacent sheets or from the same gathering should need smaller permutations (fewer sign-swaps) to align.
6. **Chance test:** Shuffle the sheet labels and repeat. If the real pairing gives significantly smaller permutations than shuffled pairings, the salt is real.

### Method 2: Cluster sheets by latent alphabet

1. Treat each sheet's bigram frequency vector as a point in high-dimensional space.
2. Apply dimensionality reduction (PCA or t-SNE) to project sheets into 2–3 dimensions.
3. If a rotating salt is present, sheets with the same salt offset should cluster together, even if separated in the book.
4. Identify clusters; test whether cluster membership predicts scribe, section, or gathering.
5. **Chance test:** Permute sheet identities; rerun clustering. The real clusters should be tighter than chance.

---

## 6. The one thing to do first

**Run the paragraph-first-word test.** The findings already show that `p` and `f` crowd into paragraph-opening positions and that sheet-level habits exist. The cheapest next step is to check whether paragraphs sharing the same first word also share interior spelling habits beyond what scribe or section explains. If they do, the first word is a selector—a recoverable salt—and the rest of the analysis pivots around decoding that selector. If they do not, the first-word clustering is probably just a scribal convention (a stylised opening), and attention shifts to the sheet or line as the salted unit.