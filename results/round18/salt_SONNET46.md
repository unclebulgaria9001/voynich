Now I have seen all 27 contact sheets. Here is the full analytical response.

---

## A salt in the manuscript — a reader's question, answered

---

### 1. What I looked at

**The 27 contact sheets** show the manuscript from front cover to back cover. The images are numbered by photograph number and folio reference. Working through them in order, I looked at:

- Front matter: front cover, inside front cover, the opening pages.
- Herbal section: illustrated plant pages running most of the way through the book. Each page has one large plant drawing with text above, below, or beside it. Some pages carry a single paragraph; some carry two or three.
- A section of small illustrated items with individual short labels — the pharmaceutical or recipe pages, where jars, vessels, and small plants appear in rows, each with a word or short phrase beside it.
- A circular-diagram page (f57v) where a 17-sign string is written four times around a ring.
- Two pages with a column of single signs running down the left margin beside normal running text (f66r and f76r).
- A moon-and-star-wheel page (f67r) with 12 words arranged around a 12-spoke moon ring and around a 29-star ring.
- Zodiac pages with figures arranged in circles.
- Bathing pages with text-heavy columns and women in pools; pages where each jar carries exactly two words.
- Large fold-out pages with circular cosmological diagrams.
- The starred text section — roughly folios 103 through 115 and beyond — which is the densest text in the book. These pages have almost no illustrations. Each paragraph is marked by a small star drawn in the left margin. The writing is very full, line after line, with little blank space.
- Back matter: back flyleaf (nearly blank), inside back cover, and exterior shots of the head, tail, fore-edge, spine, and back cover.

**The findings and ruled-out hypotheses** I was given include: sheet-level spelling-habit differences are a lead (not confirmed); no repeating key of 2–120 signs exists; a homophonic cipher has been ruled out; a verbose cipher is not yet testable; the tie (the lean of a word-end sign onto the next word-start sign) drops to a fifth of its normal rate at line ends; words ending in `m` cluster at line ends; words beginning with `p` and `f` crowd into the first line of a paragraph; labels start with `o` far more often than running text does and almost never start with `q`; the 17-sign ring string on f57v is repeated four times; there are 268 margin stars for 232 paragraphs in the starred section.

**The typed text** covers 171 pages in a stand-in alphabet where the letters do not carry their usual sounds and nobody can read what the manuscript says.

---

### 2. Does the text look salted?

The short answer: yes, there are real signals at the **line** and **sheet** levels. The **paragraph** level has suggestive features. The **page** level is the weakest.

**At the sheet level** (each folded bifolium — one piece of vellum folded once to make two leaves and four pages):
The finding that the two leaves of a sheet share spelling habits more than leaves from different sheets is exactly what a sheet-level salt would produce. A writer who chose a "setting" once at the start of each new physical sheet and then wrote all four pages with that setting would leave this exact footprint. Looking at the contact sheets, I can see that within a single sheet the visual texture of the text is more consistent than across sheets — density, word-length appearance, and line-filling rhythm look more alike when you are looking at a spread that belongs to one sheet than when you compare across sheets. This is a lead, not a proof, but it is the strongest single piece of evidence in favor of a salt.

**At the page level:**
The evidence is weak. What looks like page-to-page change could equally be explained by different sections, different scribal hands (Currier A and Currier B are known from the work), or simply natural variation. There is no clean page-level marker — no page-turn signal in the text that could carry a new setting.

**At the paragraph level:**
The paragraph structure is real and strongly marked. First signs at paragraph starts behave differently from signs in the middle of a paragraph. The signs `p` and `f` crowd into first lines; `m` clusters at line ends. The star markers in the starred section are real paragraph dividers. If the paragraph is the salt unit, we would expect each paragraph's text to look slightly different from adjacent paragraphs in a systematic way — and the 268 stars for 232 paragraphs means 36 stars appear where a new paragraph does not begin, which could be a "setting-change marker" inserted within a paragraph.

**At the line level:**
This is the strongest structural signal in the whole manuscript. The tie dropping to a fifth of its rate at line ends tells us the writer knew exactly when a line was ending and behaved differently at that point. Words ending in `m` concentrating at line ends is a statistical pattern too consistent to be coincidence. These facts do not prove a line-level salt, but they prove the writer was tracking line position in real time. A line-level salt is at minimum possible, and the writer already had the awareness needed to apply it.

---

### 3. Eight ways a salt could have worked in the 1400s

Ordered from most to least consistent with what the pages show.

---

**1. Sheet-count salt**

| Field | Detail |
|---|---|
| Name | Sheet-count salt |
| Fixed part | The encoding method (a substitution table, a word list, or a letter-shifting rule) |
| Changing part | Which sheet you are currently writing — the first, the second, the third… |
| How the writer chose it | Counted the sheets before beginning to write; possibly scratched a small mark on the outer edge or corner of each sheet |
| Testable prediction | The two leaves of one folded sheet share statistical habits (letter or sign frequencies) more than leaves from different sheets |
| Program test | For each sheet, compute a word-frequency fingerprint; measure the average distance within sheets vs. the average distance between sheets; if within-sheet distance is reliably smaller, the salt is at the sheet level |
| What would kill it | Within-sheet statistical distance as large as between-sheet distance |
| Confidence | 55 out of 100 |

---

**2. Line-position salt**

| Field | Detail |
|---|---|
| Name | Line-position salt |
| Fixed part | The encoding method |
| Changing part | The line number within the current paragraph (line 1, line 2, line 3…) |
| How the writer chose it | Counted lines written since the last paragraph-start mark or star |
| Testable prediction | Line 1 of every paragraph across the manuscript should statistically resemble other paragraph-first lines more than it resembles line 2 of its own paragraph |
| Program test | Align all paragraphs by line position; compute sign-frequency similarity at each position across paragraphs; look for a repeating cycle |
| What would kill it | No line-position correlation — each line within a paragraph is as similar to adjacent lines as to the same position in other paragraphs |
| Confidence | 40 out of 100 — the `m`/`p`/`f` line-position effects show the writer was tracking line position, which is a prerequisite for this method |

---

**3. Paragraph-position salt**

| Field | Detail |
|---|---|
| Name | Paragraph-position salt |
| Fixed part | The encoding method |
| Changing part | Which paragraph on the page — first, second, third… |
| How the writer chose it | Counted paragraphs already written on the current page |
| Testable prediction | First paragraphs on all pages should share statistical habits; second paragraphs should share different habits; and so on |
| Program test | Group all first paragraphs, all second paragraphs, etc.; compare sign-frequency fingerprints across groups |
| What would kill it | No correlation between paragraph position on the page and text statistics |
| Confidence | 30 out of 100 |

---

**4. Visual count on the facing illustration**

| Field | Detail |
|---|---|
| Name | Plant-count salt |
| Fixed part | The encoding method |
| Changing part | A count of visible features on the page's illustration — leaf segments, petals, root bulges, berries — taken from the drawing the writer was working beside |
| How the writer chose it | Counted a chosen feature of the plant before beginning the text passage beside it |
| Testable prediction | Pages whose plant has the same count of a chosen feature should share text statistics; pages with different counts should differ |
| Program test | Extract feature counts from the photographs; group text passages by count; compare sign frequencies |
| What would kill it | No correlation; or the starred section (which has no illustrations) showing the same salt structure — a count-based salt tied to illustrations would not work there |
| Confidence | 25 out of 100 |

---

**5. Single-sign column as a per-line salt key**

| Field | Detail |
|---|---|
| Name | Margin-column salt |
| Fixed part | The encoding method |
| Changing part | The sign at position N in the left-margin column, applied to line N of the text beside it |
| How the writer chose it | Wrote the column of signs first (from an agreed list or sequence), then encoded each line of running text using the sign at that position |
| Testable prediction | Each sign in the column should predict a statistical shift in its paired text line; lines paired with the same column sign should resemble each other more than lines paired with different signs |
| Program test | On f66r and f76r, align the margin sign column with text lines; group text lines by their margin sign; test whether groups are statistically distinct |
| What would kill it | No correlation between margin sign and text statistics on those pages |
| Confidence | 30 out of 100 — the sign columns are real and unusual; this hypothesis explains why they are there |

---

**6. The repeated 17-sign string as a verifiable key**

| Field | Detail |
|---|---|
| Name | Ring-string key check |
| Fixed part | The 17-sign string itself |
| Changing part | Nothing in this hypothesis — the string is the fixed key, written four times to let the reader verify it |
| How the writer chose it | The key was agreed beforehand; writing it four times round a ring is a standard medieval verification technique (like repeating a seal impression) |
| Testable prediction | The four copies of the string should be letter-for-letter identical; any difference between copies would point to a deliberately varying element, which would then be the salt |
| Program test | Transcribe all four copies of the f57v ring string character by character and diff them |
| What would kill it | The four copies are identical — this confirms the string is a fixed key, not a salt; if one copy differs from the others at a fixed position, that position is the salt slot |
| Confidence | 35 out of 100 — this is worth checking regardless of the salt question because it tells you whether the key is fixed or variable |

---

**7. Star-point count as a paragraph salt**

| Field | Detail |
|---|---|
| Name | Star-count salt |
| Fixed part | The encoding method |
| Changing part | The number of points on the star drawn in the margin for each paragraph |
| How the writer chose it | Drew a star with a chosen number of points (5, 6, 7, 8…) to signal which setting to use for that paragraph |
| Testable prediction | Paragraphs marked with 5-pointed stars should statistically differ from those marked with 6-pointed stars, and so on |
| Program test | Photograph the starred section in detail; classify each star by point count; group paragraphs by star type; compare sign frequencies |
| What would kill it | All stars have the same point count; or no correlation between star type and text statistics |
| Confidence | 20 out of 100 — the contact sheets suggest the stars look similar to each other, but a close photograph is needed to count points reliably |

---

**8. Null-word reset**

| Field | Detail |
|---|---|
| Name | Null-word reset salt |
| Fixed part | The encoding method and an agreed list of null words (words that carry no content but signal a change of setting) |
| Changing part | A counter that steps forward every time a null word appears |
| How the writer chose it | High-frequency words were assigned the null role before the manuscript was written; every occurrence of a null word advances the encoding one step in a fixed cycle |
| Testable prediction | The statistical character of the text just before a null-word occurrence should differ from the text just after; the most frequent signs or words in the manuscript are the best candidates for the null role |
| Program test | Take the top 20 most frequent words; for each one, compare the sign-frequency profile of the text in the 50 signs before each occurrence against the 50 signs after; if the profile shifts consistently, that word is a likely null |
| What would kill it | No shift around high-frequency word occurrences |
| Confidence | 20 out of 100 |

---

### 4. Candidate salts you can actually see

The table below lists features visible in the photographs that could be carrying the changing part of a salt. Items are ordered roughly by how directly they can be tested with the existing typed text and photographs.

| # | Visible feature | Where in the manuscript | What it might be controlling | Easiest check |
|---|---|---|---|---|
| 1 | Sheet number (which physical bifolium) | Throughout | One encoding setting per sheet | Compare within-sheet vs. between-sheet word-frequency distance |
| 2 | Signs in the left-margin column | f66r and f76r | One encoding setting per line, running down the page | Align margin signs with text lines; test whether lines paired with the same sign share statistics |
| 3 | The 17-sign ring string, written four times | f57v | The fixed key itself — or, if one copy differs, that position is the salt | Transcribe all four copies character by character and diff them |
| 4 | The wheel counts (12 moons, 29 stars, 30 zodiac figures) | f67r, zodiac section | The count of a ring might determine the encoding for the labels on that ring | Compare label statistics across rings with different counts |
| 5 | The number of points on each margin star | Starred text section (f103–f115+) | One encoding setting per starred paragraph | Photograph and count star points; group paragraphs by star type |
| 6 | The 36 "extra" stars (268 stars, 232 paragraphs) | Starred text section | Salt-reset markers placed within paragraphs, not at paragraph starts | Identify where the extra stars appear; test whether the text before vs. after each extra star shows a statistical break |
| 7 | Words on the two-word-per-jar pages | f75v | One word is content, one word is the salt indicator for that jar's label | Test whether one of the two words per jar comes from a tighter, more repeated set than the other |
| 8 | Petal or leaf count on the illustrated plant | Herbal section (f1–f93) | Encoding setting for the text beside that plant | Count a chosen feature in photographs; correlate with sign frequencies in the adjacent text |
| 9 | Paragraph count on the page (first, second, third paragraph) | Throughout | Encoding setting shifts with each paragraph on a page | Group first paragraphs from all pages together; compare with second-paragraph group |
| 10 | Line number within the paragraph | Throughout | Encoding setting shifts with each line position | Align paragraphs by line position; look for cross-paragraph similarity at matching line numbers |
| 11 | Label-word initial sign | Herbal labels, pharmaceutical labels | Labels are a separate category starting overwhelmingly with `o` — the initial sign might be the salt for the label's encoding | Separate `o`-initial words from `q`-initial words; test whether the remaining signs in those words follow different distributions |
| 12 | Color of illustrated containers | Recipe section | Red, blue, brown, or uncolored containers might indicate different encoding modes | Group text passages by container color in photographs; compare sign frequencies |
| 13 | Number of jars/plants on a pharmaceutical page | Recipe section | Count of items on the page sets the encoding for all labels on that page | Count items per page; test whether pages with the same count share text statistics |
| 14 | The Currier A / Currier B handwriting boundary | Throughout (A mostly herbal, B mostly bathing and starred) | The style boundary is itself the main salt boundary — two different fixed methods rather than a changing parameter | Test whether A-section statistics and B-section statistics can be aligned by any shift or rotation |
| 15 | The first sign of each paragraph | Throughout | The first sign is not content but a "header" that tells the reader which setting follows | Test whether paragraph-first signs come from a significantly smaller set than signs in mid-paragraph |

---

### 5. How to undo a salt without knowing what it is

#### Method 1: Stack and compare (the coincidence test)

Take any two units (two sheets, two paragraphs, two lines) and lay their sign sequences side by side. Count how often the same sign appears at the same position in both — this is called the index of coincidence.

If the two units were encoded with the same salt (or with no salt at all), their sign frequencies will resemble a natural language. The index of coincidence will be noticeably higher than you would get from two random strings — real writing has favourite signs that keep turning up, so the same-position matches pile up.

If the two units were encoded with different salts, the frequencies are scrambled in different directions and the index of coincidence drops toward the random baseline.

So: compute the index of coincidence for every pair of units. Pairs from the same sheet, same paragraph, or same line position should score higher than pairs from different units — if the manuscript is salted at that level.

**Chance test:** compute the average score for within-unit pairs and for between-unit pairs. If the two averages are indistinguishable, no salt is operating at that level. If within-unit pairs score clearly higher, that is the salt boundary.

#### Method 2: Cluster by statistical fingerprint

For each unit (try all four sizes: sheet, page, paragraph, line), compute a fingerprint — a list of numbers giving the fraction of text made up by each of the most common signs.

Feed all the fingerprints into a standard clustering program (k-means or hierarchical clustering, both freely available). The program will group units whose fingerprints are most alike.

If the manuscript is salted at the sheet level, you should find clusters that neatly match the 27 sheets: each cluster contains the two or four pages from one sheet and nothing else. If it is salted at the paragraph level, you should find roughly 232 clusters, each containing lines from one paragraph. The number of clusters the program naturally settles on, and whether they align with physical units (sheets, pages) or textual units (paragraphs, lines), tells you the level at which something is changing.

**Chance test:** if the clusters are random — pages from the same sheet scatter across different clusters — the salt at that level is not there. Try the next unit size down.

---

### 6. The one thing to do first

Run the within-sheet versus between-sheet coincidence test on the existing typed text.

This test requires nothing new: the 171 pages of typed text already exist, the gathering structure (which pages belong to which physical sheet) is known from the manuscript's physical analysis, and the index of coincidence is a simple calculation that any statistics program can perform. The test directly targets the strongest candidate — the sheet-level salt — and will give a clear answer: either within-sheet pairs score higher than between-sheet pairs (evidence for a sheet-level salt) or they do not (rule it out and move to paragraph-level testing). No new photographs, no new transcription, no new software. The result will tell you in one step whether the most plausible mechanism is worth pursuing further, or whether the investigation should shift to a finer grain.