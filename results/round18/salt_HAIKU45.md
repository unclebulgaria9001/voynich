## 1. What I looked at

All 27 contact sheets showing 161 photographed open pages; full findings document with testing history and ruled-out hypotheses; all 171 pages of transcribed text in letter-sign alphabet.

---

## 2. Does the text look salted?

**Sheet level:** 70. The two leaves of one folded sheet share spelling habits (p=0.0001-0.0012 on the main tests; 17 of 19 sheets show this pattern). This suggests something — writing method, paper batch, or time of writing — was fixed per sheet.

**Page level:** 50. Within sheets, pages behave differently. The late plant pages (folio 87 on) lean towards recipe pages in word beginnings and endings, but only two sheets drive this, they sit close together, and "written at the same time" is the simpler explanation. No strong page-level habit reset found.

**Paragraph level:** 40. The first line of a paragraph and line ends behave differently from the rest. Words ending in `m` cluster at line ends. The tie between neighbouring words breaks at the line end. These are real units on the page, but whether they mark a reset or a constraint on a fixed cipher is unclear.

**Line level:** 35. The text respects line and paragraph boundaries, and something shifts at these breaks, but no evidence yet that the writer resets a changing value at each line.

---

## 3. Eight ways a salt could have worked in the 1400s

**1. The sheet method**  
Fixed part: a cipher alphabet that does not change through the whole book. Changing part: a different starting position (setting, offset) for each of the 19 or 20 sheets, determined once when the writer nested the folded sheets or at the start of each sheet's writing.  
How the reader recovers it: from a visual cue on the sheet itself — a marked first letter (varies by sheet), a marginal notation, the number of leaves already written, or a standing convention for which sheet gets which position.  
Predicts: words on the same sheet are more alike in spelling than words on different sheets (found, p=0.0001-0.0012). Within-sheet sections should be more alike than cross-sheet. No particular rule for first words or first lines of paragraphs.  
Test: for each pair of sheets, search for the sign-by-sign swap or rotation that makes their word lists most alike. Count how many pairs have a strong match by chance. Use held-back pages to avoid overfitting.  
Kills it: if word lists are equally alike on sheets randomly shuffled.  
Confidence: 65.

**2. The gathering position method**  
Fixed: the cipher itself.  
Changing: the starting letter of the alphabet advances by one or two signs for each gathering or leaf in the nesting order (outer sheets get A→a, next inner get B→b, etc., or similar rule).  
How the reader recovers it: from the physical position in the book (leaf number), which the reader can count. The nesting order is known from holding the unfolded gatherings.  
Predicts: pages at known nesting depths should share spelling patterns. Spelling should shift by a fixed amount as you move in toward the spine.  
Test: map each page to its depth in the gathering. Build spelling-habit vectors. Do pages at the same depth cluster? Do spelled words shift by a constant amount across depths?  
Kills it: if pages at the same gathering depth are no more alike than random pages.  
Confidence: 45.

**3. The first word or first sign method**  
Fixed: the cipher.  
Changing: the starting position is set by the first word or sign of the page or paragraph.  
How the reader recovers it: the first word or sign is not enciphered, or is marked in a way that reveals it. The reader uses it to set the offset for the rest of the page or section.  
Predicts: first words of pages or paragraphs should appear in running text elsewhere (they are real words, not special markers). They should be rarer than the starting words of random sections drawn from the same text. No first word should repeat its offset twice.  
Test: list all first words of pages/paragraphs. Search for each in the running text. Count matches. Compare to random first-word positions from the text. Use held-back text.  
Kills it: if first words appear in running text as often as random words drawn from the same position in the section.  
Confidence: 40.

**4. The graphical salt: shapes, sizes, or colors**  
Fixed: the cipher alphabet.  
Changing: the offset is set by visual features on the page — the size of the first letter (normal or oversized), the color of a letter or word, a marginal flourish, or a line's position on the page.  
How the reader recovers it: from the visual appearance of the page itself.  
Predicts: pages sharing a visual feature (e.g., all with blue flourishes, or all with an oversized first letter) should share spelling habits. Pages without the feature should not. Folio 67 recto has a consistent visual pattern and should be internally uniform in spelling.  
Test: classify each page by visual feature. Build spelling vectors. Cluster by feature. Compare within-feature variance to cross-feature variance. Test on held-back pages with and without the visual feature.  
Kills it: if pages with the same visual feature are no more alike in spelling than pages with different features.  
Confidence: 55.

**5. The counted salt: drawings, words, or symbols**  
Fixed: the cipher.  
Changing: the offset is set by counting something on the page — the number of leaves drawn on a plant page, the number of figures on a wheel, the number of margin stars, or the number of words in the first paragraph.  
How the reader recovers it: by counting.  
Predicts: pages with the same count should cluster in spelling habits. A plant page with 12 leaves should spell like other 12-leaf pages, even on a different sheet. The count should be stable (not hidden or encoded itself).  
Test: count visual and textual features on each page. Build spelling vectors. Cluster by count. Test for correlation between count value and spelling-habit position in the first principal component. Use held-back text to validate.  
Kills it: if pages with the same count are no more alike than pages with different counts.  
Confidence: 50.

**6. The alternating or cycling salt**  
Fixed: the cipher.  
Changing: the offset cycles through a known sequence (A, B, A, B, ... or A, B, C, A, B, C, ...) as the writer moves through the pages.  
How the reader recovers it: from the page number or position in the book. The reader counts leaves or gathers from the start and applies the pattern.  
Predicts: pages at positions 1, 3, 5, ... (or 1, 4, 7, ...) should spell alike. Pages at positions 2, 4, 6, ... should spell alike, but differently from the first group. The pattern should be statistically clear.  
Test: for each hypothesized cycle length (2, 3, 4, ...), assign pages to cycle positions. Build spelling vectors for each position. Test whether within-position pages are more alike than cross-position pages. Hold out several cycles to test.  
Kills it: if no cycle length produces within-position clustering.  
Confidence: 35.

**7. The date, time, or sequence method**  
Fixed: the cipher.  
Changing: the offset is set by the date the page was written, the time of day, or the sequence of words the writer chooses to write (e.g., the first unique word, the longest word, or the nth word by length in the first paragraph).  
How the reader recovers it: from a calendar, a clock, or by analyzing the text itself to extract the rule.  
Predicts: pages written on the same day should cluster. If the offset is set by a word the writer chooses, then pages with the same first unique word (or same longest word, etc.) should spell alike.  
Test: group pages by inferred writing date (from ink color, layout changes, or gathering evidence). Build spelling vectors. Test clustering. Alternatively, extract candidate words (first unique, longest, nth by some criterion) and test whether pages with the same candidate word cluster.  
Kills it: if pages written on the same day are no more alike than pages written on different days.  
Confidence: 25.

**8. The two-cipher salt**  
Fixed: not a single cipher, but two different ciphers (or a single cipher with two possible offset ranges).  
Changing: the writer chooses between them (or applies them to alternating pages/sections) based on a visual or positional rule.  
How the reader recovers it: by detecting the two regimes in the text (they should produce two distinct clusters in spelling-habit space) and applying the right one per section.  
Predicts: pages should form two or more clusters in spelling-habit space. Within each cluster, words are more alike than across clusters. The clusters should correspond to a visual, positional, or graphical property (e.g., plant pages vs. recipe pages; left page vs. right page; first half vs. second half).  
Test: perform dimensionality reduction on spelling-habit vectors (PCA, t-SNE). Visually inspect for clusters. Test for discrete groups using Gaussian mixture models or k-means. Correlate clusters with visual/positional properties. Hold out text to validate.  
Kills it: if no natural cluster boundary is found, or if clusters don't correspond to any observable feature.  
Confidence: 30.

---

## 4. Candidate salts you can actually see

| Candidate | Pages | Unit | Test |
|-----------|-------|------|------|
| **Sheet nesting order** | All sheets; especially f57v/66r (same sheet, 17-sign string in both halves) | Sheet | Do pages at the same gathering depth cluster in spelling? Do late sheets differ from early by a constant amount? |
| **First oversized letter** | f67r (moon page has large first letter), f1r (plant page, large letter), scattered herbal pages | Page | Do pages sharing an oversized first letter spell alike? Does letter size correlate with spelling-habit coordinate? |
| **Margin stars** | f108r–f111v (starred text pages, 268 stars vs. 232 paragraphs); other pages (scattered stars, none) | Paragraph or page | Do pages with many stars cluster? Does star count predict which paragraph style dominates? |
| **Number of drawn figures** | f67r (12 moons + 12 words), wheels (29 stars & 29 labels, 30 figures & 30 labels), f73v (plant page with many leaves) | Page | Do pages with the same figure count spell alike? Does figure count predict the spelling regime? |
| **Drawing presence or absence** | Herbal pages (rich color and drawing), recipe/bathing pages (many small vignettes and jars), text-only or spiral pages (no drawing or minimal) | Page or section | Do drawn pages cluster away from text-only pages in spelling space? |
| **Column of single signs** | f57v & f66r (column of 17 signs, written 4× round a ring; also two halves of one sheet) | Page or gathering | Are pages with columnar signs lexically isolated? Do they share any spelling habits with the rest? Do the signs match text elsewhere? |
| **Layout pattern (wheels, plants, columns, text blocks)** | Concentric rings (f113–f120 zodiac pages, also f67r moon wheel); plant pages in clusters; recipe pages with jars in rows; text paragraphs in columns | Section | Do pages with the same layout (concentric, columnar, scattered) share spelling? Do layout groups correspond to cipher shifts? |
| **Jar motif or bathing imagery** | f75v & vicinity (10 jars, each with two words); other bathing pages | Page | Do jar-pages cluster? Do words in jars match running text? Is jar count encoded in spelling? |
| **Currier A vs. Currier B** | Herbal pages (mostly A, some B), recipe/bathing (mix of A and B), starred text (mostly B) | Page | For fixed scribe/style, do A pages cluster away from B pages in spelling within the same sheet? |
| **Line-end word** | Words ending in `m` cluster at line ends; `p`, `f` crowd first lines of paragraphs | Paragraph and line | Do word-ending habits predict which word-sense or spelling regime applies? Do `m`-enders always sit at line boundaries? |
| **Folio number (place in book)** | Folios 1–50, 50–100, 100–161 | Rough section | Do pages from the same folio range cluster? Does spelling shift linearly or in jumps as folio number rises? |
| **Rarity of running-text words in labels** | 96 of 143 labels never appear in running text; labels start with `o` far more often than text; labels avoid `q` | Label vs. text | Do label pages cluster away from text pages? Is the label cipher a shift or a wholly different system? |
| **Repeating word pair or phrase** | `qokedy` on bathing pages repeats two lines down (unexplained, not a confirmed lead); neighbor-word repetition is 1.45× as high in Currier B as in shuffled text | Local (2–3 lines) | Do pages where a word or phrase repeats at short range share spelling habits? Is repetition a signal of a change in offset or cipher? |
| [passage about a held-back leaf removed] | | | |

---

## 5. Undoing a salt without knowing it

**Method 1: Brute-force pairwise alignment and consensus**

Steps:
1. For each pair of pages (or sections: sheets, gatherings, paragraphs), assume they were written under two different settings of the same cipher.
2. For each pair, search for the single best sign-for-sign swap (or rotation of the alphabet by n positions) that would make the two pages' word lists most alike in structure (e.g., by measuring the overlap of digraph frequencies, the similarity of word-length distributions, or the correlation of letter-use rank orders).
3. Build a graph where each page is a node. If pages A and B have a "good match" (measured by some threshold), draw an edge between them labeled with the best-fit swap or rotation.
4. Use graph clustering (e.g., Louvain algorithm, k-means, or hierarchical clustering on the swap-distance matrix) to group pages that likely share the same setting.
5. For each cluster, apply a consistent canonical cipher and re-transcribe the cluster's text. Compare the resulting word lists: if the setting is real and the swap is correct, within-cluster word lists should be much more similar than cross-cluster pairs.

Chance test: Shuffle the page assignments (permute which pages belong to which cluster). Recompute the within-cluster word-list similarity. If the original clustering beats the shuffled one by a large margin (e.g., 3σ or more), the clusters are real.

Confidence: If this works, you've found a natural grouping without knowing the salt. If the graph is a single connected component or many tiny clusters with no clear structure, the salt does not exist or is not based on swaps.

**Method 2: Covariance of spelling habits across hypothesized units, blind to the mechanism**

Steps:
1. Divide the text into units (sheets, pages, paragraphs, lines, or any candidate grain size).
2. For each unit, compute a spelling-habit vector: the frequency of each letter pair (digraph), the distribution of word lengths, the density of rare letters, etc.
3. Compute the covariance (or correlation) of these vectors within units (e.g., within sheets) and across units (e.g., between sheets).
4. If the salt is real and resets at the unit boundary, within-unit covariance should be high and cross-unit covariance low. Use an F-test or Wilks' Λ test to check whether the difference is significant.
5. Repeat for each candidate unit size (sheet, page, paragraph, line). Plot the F-statistic (or similar) against unit size. A sharp peak indicates the natural reset unit.
6. Once you've identified the unit, cluster the units by their median spelling-habit vector (using Euclidean distance, cosine similarity, or a Mahalanobis distance). If clusters emerge and correspond to something observable (e.g., folio number, sheet nesting order, drawing presence), that observable property likely controls the salt.

Chance test: Shuffle the unit labels (scramble which spellings belong to which unit). Recompute the within/cross-unit covariance ratio. If the original labeling beats shuffled labels by a large margin, the salt is real and respects unit boundaries.

---

## 6. The one thing to do first

[passage about a held-back leaf removed]