# Every key claim, and who found it first

Checked 26 December 2026. This page lists each claim the project makes, gives our number, and says honestly whether
someone else found it first. No decoding was tried, and no word is given a meaning.

## How to read the labels

| Label | What it means |
|---|---|
| NEW | We did not find it reported before, in the sources listed at the bottom. That is not proof that nobody has. |
| NEW? | Not found in the sources checked, but it is the kind of thing a specialist may well have written down. Treat it as "probably not new" until someone checks further. |
| CONFIRMED | Others found it first. We measured it again on our own and it held. The first source we found is named. It does not mean confirmed on fresh pages; no claim here has been ([TESTS-LEDGER.md](TESTS-LEDGER.md)). |
| CORRECTED | We published it and later withdrew it or made it narrower. The corrected form is given. |
| RULED OUT | An idea about the text that our tests count against. It is our judgement, not proof. |
| DOES NOT FIT | Weaker than ruled out: tried on the first half of the pages only, and only as we built it. |
| OPEN | Not settled either way. |

"Our page" means a page in the project's public folder (the same folder as README.md). "B" and "A" are Currier B and
Currier A, the book's two writing styles, first told apart by Prescott Currier in 1976. "The tie" means the last sign
of a word leaning on the first sign of the next word. "Hard measures" are the seven measures the project uses to score
made-up texts against the book.

Where a source is dated 2026 and is a draft or a forum post, we took the date and the finding from the project's own
earlier searches ([KNOWN.md](KNOWN.md), [SEARCH.md](SEARCH.md), [LINESTARTS-SEARCH.md](LINESTARTS-SEARCH.md)) and did
not open it again for this page.

## 1. What kind of text it is

| Claim (plain words) | Our number | Status | Who found it first, with link | Our page |
|---|---|---|---|---|
| It is not a plain language written letter for letter | Letter guessability (h2) 2.0 to 2.1, against 2.77 to 6.14 in 311 languages; our judgement about 19 in 20 | CONFIRMED | Low letter entropy was noted by Bennett in 1976 (second-hand); measured in full by [Lindemann and Bowern 2020](https://arxiv.org/abs/2010.14697). Same claim | [RESULTS.md](RESULTS.md), [KNOWN.md](KNOWN.md) |
| It is not a simple code with one sign for each letter | Letters too easy to guess | CONFIRMED | Long agreed; summed up in [Bowern and Lindemann 2021](https://doi.org/10.1146/annurev-linguistics-011619-030613) and Lindemann and Bowern 2020. Same | [KNOWN.md](KNOWN.md) |
| It is not plain numbers or data (16 kinds built) | Best match 2 to 4 of 10 measures | RULED OUT | The idea of words as code-book numbers goes back to [Stolfi 2000](https://mail.voynich.nu/hist/stolfi/word-length-distr.html), who gave no test. A code book of numbers in a notation we did not build stays open | [NUMBERS.md](NUMBERS.md) |
| It is not plain recipes or remedies | Three-word runs come back about 1 in 500, against about 1 in 5 in 286 recipes of about 1390 | RULED OUT | No earlier test of this kind found. Recipes in a cipher with many spellings for each word stay open | [RECIPES.md](RECIPES.md) |
| It is not a sorted list, glossary or inventory with one entry a line | Neighbouring lines share a first sign 0.07 to 0.09 (chance 0.12 to 0.14; a sorted glossary near 1.0). 46% to 56% of line-first words come back as line-first words (glossary 2%) | DOES NOT FIT (first half of the pages only) | No earlier test of this kind found. A list in a cipher, or with entries longer than a line, stays open | [LISTS.md](LISTS.md) |
| It is not shortened Latin, one symbol per word, filler signs, a pen-stroke split or a hidden reading order | None lands nearer the book than texts we had | RULED OUT | Not checked one by one for prior tests | [IDEAS.md](IDEAS.md) |
| There is no repeating key that changes a few percent of the signs or more | Nothing from 2 to 120 signs, 2 to 40 words, 2 to 5 lines or 2 to 6 pages. Weaker keys, and keys under a step that writes letters as a varying number of signs, could be missed | RULED OUT | Not checked in detail; early code-breakers' failures are summed up in D'Imperio 1978 (not read for this page) | [PERIOD.md](PERIOD.md) |
| A cipher with many spellings for each letter, as we built it, does not fit | Best of 800 settings: 1 of 7 hard measures in B, 3 of 7 in A. The same search gets 3 to 6 of 7 on ciphers we planted, so the "no" has power | RULED OUT (for this family only) | Related but broader: [Bowern and Gaskell 2022](https://ceur-ws.org/Vol-3313/paper6.pdf) say such ciphers fit word-level measures; the [Naibbe cipher](https://github.com/greshko/naibbe-cipher) (2025) makes Voynich-like text. We did not find an earlier power check of this kind | [VERBOSE.md](VERBOSE.md), [POWER.md](POWER.md) |
| The spaces were not put in by a simple pen habit | 15 kinds of fake, 9,000 settings: did not pass | RULED OUT | Not checked | [RESULTS.md](RESULTS.md) |
| Ciphers that carry a running state or mix letters in pairs (Playfair, Bifid, Trifid, autokey and others) | Built 26 December 2026: 306 texts, none looks like the book. Other designs of them were not tried | DOES NOT FIT (first half of the pages only) | Not checked | [CIPHERS2.md](CIPHERS2.md) |
| Whether the text carries meaning | - | OPEN | - | [STATUS.md](STATUS.md) |

## 2. Signs, words and spaces

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| Words are built from slots: a front part, a middle and an ending | - | CONFIRMED | [Stolfi's word grammar, 2000](https://www.ic.unicamp.br/stolfi/voynich/00-06-07-word-grammar/) ("crust, mantle, core"); earlier hints in Tiltman 1967 (second-hand); [Zattera 2022](https://ceur-ws.org/Vol-3313/paper10.pdf). Same | [STATUS.md](STATUS.md) |
| The order of signs inside words is stronger than in any language text we hold | Two to three times more, on unseen words | CONFIRMED | Stolfi 2000 and Zattera 2022 showed the order; our size against language texts is a narrower extra | [NUMBERS.md](NUMBERS.md) |
| `q` is not a filler sign | - | RULED OUT (the filler idea, for `q`) | Not checked | [IDEAS.md](IDEAS.md) |
| Clear spaces are real gaps on the page; there are three gap sizes (inside a word about 0.2, unsure space about 0.8, clear space about 1.6 letter-heights) | Only about 3 in 100 clear spaces are as narrow as an inside gap | CONFIRMED for the two outer sizes; NEW? for the middle size | Two sizes: Zhang and Sheng 2026 ([draft](https://arxiv.org/abs/2610.34499)); "written spaces are real": the lit1337 Evidence Ledger, 2026. One project reports unsure spaces as like inside gaps | [GAPS.md](GAPS.md) |
| The tie is stronger where two words stand closer | B: about 0.40 bits across the narrowest fifth of clear spaces, 0.07 across the widest | NEW? | Not found; the project itself is unsure | [GAPS.md](GAPS.md) |

## 3. The tie between neighbouring words

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| The last sign of a word leans on the first sign of the next | About 0.25 bits in B, 0.14 in A | CONFIRMED | [Currier 1976](https://www.voynich.nu/extra/curr_main.html): an ending is followed by one word-start about four times as often, strongest in B. Measured in [Smith and Ponzi 2019](https://doi.org/10.1080/01611194.2019.1596998) | [TIE.md](TIE.md) |
| One pair, a word ending `y` then a word starting `q`, is nearly half the tie in B | About 1,230 against 720 by chance, in each half | CONFIRMED | Currier 1976; counted by Feaster on the [Voynich Ninja forum, 2022](https://www.voynich.ninja/thread-3640-post-53237.html); Rozanova and Temerev 2026 ([draft](https://arxiv.org/abs/2608.17096)) | [TIE.md](TIE.md) |
| The tie reaches one word only, and place in the line, page, section and scribe do not explain it | Five controls change it by about 0.01 bits. In Currier B the two main scribes are alike; on the first half the bathing pages were higher (0.34) and herbal lower (0.20), and on the second half they were level | CONFIRMED | Zhang and Sheng 2026 and Feaster 2022 (place in the line explains very little) | [TIE.md](TIE.md) |
| The tie is cut by a drawing in the middle of a line | To a third or less | CONFIRMED (weakly, on small counts, by us and by others) | Reported before as not firm (see TIE.md) | [TIE.md](TIE.md) |
| A second group of ties is the inside of a word carrying on over a narrow space | - | CORRECTED | We withdrew it the same day: at clear spaces those pairs stand as far apart as other words. It may hold at unsure spaces only | [TIE.md](TIE.md), [GAPS.md](GAPS.md) |
| The whole previous word adds a real but smaller part to the tie, beyond its last sign; it is local and mostly resets at line ends | First given as about a quarter to a third of the tie; after taking out page-to-page drift, about a third smaller. Currier A's part only marginal. Held on a second transliteration and a second way of grouping signs | CORRECTED (narrowed once; the narrowed form still stands) | Not found as a word-level test; the tie itself is Currier 1976 | [GRID.md](GRID.md), [ROUND6.md](ROUND6.md) |

## 4. The line as a unit

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| The tie nearly stops at the end of a line | Cut to a fifth or less (not fully: a small leftover in the second half of B) | CONFIRMED | Currier 1976 called the line "a functional entity" and found no repeat crossing a line break; the stop was measured by Zhang and Sheng 2026 and others | [TIE.md](TIE.md), [SEARCH.md](SEARCH.md) |
| The stop at line ends is a hint against a message | - | CORRECTED | Withdrawn: medieval verse kept in its own lines stops too (Jäger 2026, [record](https://doi.org/10.5281/zenodo.24963905)) | [RESULTS.md](RESULTS.md) |
| The word-level part of the tie does not cross a line break, while in Latin, Italian and German prose wrapped the same way it crosses in full | B: 24% crosses, below 99.5% of like-for-like draws. Prose: 95% to 121%. A: too small to tell. On half the pages the test is too weak to separate the book from wrapped text ([CIPHERS2.md](CIPHERS2.md)) | NEW? (for the word-level test with prose controls) | The broad fact is Currier 1976 and Kummervold 2026 ([draft](https://arxiv.org/abs/2612.17262)); the lit1337 Evidence Ledger found no sign-level carry-over. We found no earlier word-level test with wrapped-prose controls | [LINEBREAK.md](LINEBREAK.md) |
| With the marks at line and paragraph edges undone, the tie still does not cross | B: −0.003 bits across (z −0.2); the once-only share fell only about 2% | NEW? | Not found | [UNDRESS.md](UNDRESS.md) |
| A line avoids starting with the same sign as the line above | 0.45 (A) and 0.67 (B) of chance; weak in B's star pages, not seen in its cosmological pages | CONFIRMED | tavie, "Vertical Impact Effect", [Voynich Ninja forum, 8 August 2024](https://www.voynich.ninja/thread-4343.html); then at least five projects in late 2026 | [LINESTARTS.md](LINESTARTS.md), [LINESTARTS-SEARCH.md](LINESTARTS-SEARCH.md) |
| We first called the line-start habit new | - | CORRECTED | Withdrawn the same night after the search above | [IDEAS.md](IDEAS.md) |
| Line starts follow a one-way order (`o` or `d`, then `q`, then `ch` or `sh`) | Same direction in both halves and both styles | CONFIRMED | tavie 2024 (same forum post); [glenviddich, study 4](https://github.com/glenviddich/voynich-analyse/tree/HEAD/studies/04-line-initial-glyphs), 2026 | [LINESTARTS.md](LINESTARTS.md) |
| A key that changes at each line does not make the line-start habit | 20 simple ciphers tried | NEW? | Not found | [LINESTARTS.md](LINESTARTS.md) |
| `sh` is commoner early in a line and `t` late | B: `sh` 40% / 31% / 24% across the thirds of a line; `t` 25% / 30% / 39% | CONFIRMED | [Feaster 2022](https://ceur-ws.org/Vol-3313/paper12.pdf), same measure, same direction | [PLACE.md](PLACE.md), [WIDTH.md](WIDTH.md) |
| That drift survives matched word frames, is best described as a share of the line, holds in every section and for both main scribes, and is not made by the word before | About two thirds left inside matched stems (z 7.8 to 8.9) | NEW? (the checks; Feaster named some as open) | Feaster 2022 left line length and sections as open questions | [PLACE.md](PLACE.md) |
| The long forms (`-aiin`, two e) do not pile up toward the right margin | `-aiin` 62% / 60% / 65% across the line | NEW? | Related: [Petersen 2020, "Medieval Padding"](https://voynichportal.com/2020/07/31/medieval-padding/) found the `-ain` group slightly later in a line than the `-oin` group (a different comparison) | [WIDTH.md](WIDTH.md) |
| Words ending in `m` sit at the line end | B: 81% end their line; 7.5 times likelier than any word | CONFIRMED | Currier 1976 (a line-final symbol); Feaster 2022 calls the line-end preference of `m` and `g` well known | [CURRIER-A.md](CURRIER-A.md) |
| Line-first words often carry an extra front sign (`d`, `y`, `s`) | Rules undid about 1 in 5 line-first words | CONFIRMED | Currier 1976 (line-initial counts differ); JoJo_Jost, [Voynich Ninja forum, 19 April 2026](https://www.voynich.ninja/thread-5644.html): take off the first sign and the rest behaves like a normal word | [UNDRESS.md](UNDRESS.md) |
| Pen refills cannot be seen from ink darkness with our method | Line-start "refills" show just as much when lines are read backwards | OPEN (the test failed) | - | [INK.md](INK.md) |

## 5. Paragraphs

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| A paragraph's first word is a once-only word far more often than chance | B: 0.556 against 0.164 (z 21), on two transliterations | CONFIRMED | lit1337, Evidence Ledger, 2026: 0.508 against 0.149 ([sheet](https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit?gid=1541081322#gid=1541081322)) | [OPENER.md](OPENER.md) |
| Almost every paragraph opens with a tall "gallows" sign | 83% to 87% of openers, against 8% to 14% of words | CONFIRMED | Tiltman and Currier, as credited by [Stafford 2022](https://ceur-ws.org/Vol-3313/paper13.pdf) | [OPENER.md](OPENER.md) |
| Take off that first sign and the opener is an ordinary word | Residue is a known word 0.67 against 0.70 for matched words (z −1.5) | NEW? | Related but for line-first words: JoJo_Jost, Voynich Ninja forum, April 2026 (link above) | [OPENER.md](OPENER.md) |
| A paragraph's first line is packed with `p` and `f` | About 14 times the rate of other lines | CONFIRMED | Currier 1976: one group of signs is in first lines of paragraphs "90-95% of the time"; Tiltman; Stafford 2022 | [SWAP.md](SWAP.md) |
| In Currier A that `p` takes the place of a `t` or `k`; in Currier B it is mostly added on top | Tall signs per word: A 0.45 to 0.49 (t and k fall), B 0.51 to 0.65 (t and k kept) | NEW? | Not found. Stafford 2022 studies tall signs by place and scribe, but not this | [SWAP.md](SWAP.md) |
| Paragraph-first words act a little like headings | B only: seen elsewhere 39% against 57% for like words | OPEN (weak) | - | [LISTS.md](LISTS.md) |

## 6. Page spelling settings

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| In Currier B each page leans one way on four spelling choices (`-ain` or `-aiin`, one e or two, `k` or `t`, `ch` or `sh`), and unrelated words on the page lean together | Stems move together r 0.41 to 0.65 (z about 8); for `-ain` / `-aiin` word mix and chance explain only about 15% of the page differences | NEW? | Not found at page level. Related but broader: differences between sections ("dialects" inside B) are long known ([Currier 1976](https://www.voynich.nu/extra/curr_main.html); [Zandbergen's page on the languages](https://voynich.nu/extra/lang.html)) | [PAGETAIL.md](PAGETAIL.md) |
| Currier A has no page setting for `-ain` / `-aiin`, even allowing for its smaller size | A r 0.13, below every one of B's cut-down draws (0.25 to 0.69) | NEW? | Not found | [CURRIER-A.md](CURRIER-A.md) |
| The page lean is in the ink, not the typist's reading | Strokes counted from the photographs: page lean from ink against typing r 0.70 (`-ain` / `-aiin`) and 0.57 (one e or two), shuffles reach this 1 time in 2,000 | NEW | Not found. Transcribers are known to disagree on these short strokes, which is why it was checked | [STROKES.md](STROKES.md) |
| Two of the four settings show no sign of following the scribe, one partly does, and one cannot be told | Share of page variation between scribes: 2% (`-ain` / `-aiin`) and 3% (`k` / `t`). One e or two: 41%, also with whole sheets kept together; scribe or gathering not separable. `ch` / `sh`: 19%, but we cannot tell this from pages on one sheet being alike | NEW? | Not found. Scribe labels from [Davis 2020](https://doi.org/10.1353/mns.2020.0011) | [HANDS.md](HANDS.md), [RESHEET-RESULT.md](RESHEET-RESULT.md) |
| For two of the four settings, over a third to nearly a half goes with the section of the book | One e or two 46%, `ch` / `sh` 37%, both also with whole sheets kept together. For `-ain` / `-aiin` (32%) and `k` / `t` (22%) we cannot tell, because pages on one sheet are alike and too few sheets are open | CORRECTED (narrowed twice: section cannot be told apart from place in the book; and two of the four settings are now "cannot tell") | Word choice by section and scribe: [Sterneck and others 2021](https://arxiv.org/abs/2107.02858); section dialects: Currier 1976 | [HANDS.md](HANDS.md), [SHEETS.md](SHEETS.md), [RESHEET-RESULT.md](RESHEET-RESULT.md) |
| Settings hold over a leaf and drift page to page | - | CORRECTED | Withdrawn for most settings: the leaf agreement is mostly the section | [HANDS.md](HANDS.md) |
| Beyond section, the two sides of one leaf agree for `ch` / `sh`, and maybe `-ain` / `-aiin` | r 0.52 to 0.57 (`ch` / `sh`); `-ain` / `-aiin` 0.24 or 0.62 depending on which pages are left out. This is Currier B; in A `ch` / `sh` gives −0.05 ([CURRIER-A.md](CURRIER-A.md)). A later look at 19 sheets did not show the two sides alike, but was too weak to test it ([SHEET-RESULT.md](SHEET-RESULT.md)) | OPEN | - | [HANDS.md](HANDS.md), [SHEETS.md](SHEETS.md) |
| Pages with narrower letters use more long forms | First given as r −0.55 (`-aiin`) and −0.50 (two e) on 38 pages; on all pages −0.47 for `-aiin` only, and two e not at all | CORRECTED | - | [STROKES.md](STROKES.md), [WIDTH.md](WIDTH.md) |
| The long forms are padding for a cramped line | Inside a page, line by line: r −0.01; top half against bottom half: nothing | RULED OUT | The padding idea in general: Petersen 2020 (link above) | [WIDTH.md](WIDTH.md) |
| The two leaves of one folded sheet agree beyond section | Mean r 0.28, chance 0.06 (planned test); 0.01 on ranks; 10 pairs | OPEN (a lead) | - | [SHEETS.md](SHEETS.md) |
| Both leaves of a folded sheet always share Currier A or B | 27 of 27 pairs, against 82% for other leaf pairs | NEW? (probably known) | Not found stated in the sources checked; very likely known to specialists who study the quires and scribes | [SHEETS.md](SHEETS.md) |
| What sets a page's spelling | - | OPEN | - | [HANDS.md](HANDS.md) |

## 7. Copying and near copies

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| Many words are one sign away from a nearby word | Almost half of words have a one-sign twin in the three lines above, even after shuffling | CONFIRMED | [Timm 2014](https://arxiv.org/abs/1407.6639): look-alike words sit near each other "horizontally and vertically"; [Timm and Schinner 2020](https://doi.org/10.1080/01611194.2019.1596999) (online 2019); Chunaev 2026 ([draft](https://arxiv.org/abs/2612.21159)) | [NEARCOPY.md](NEARCOPY.md) |
| Repeated runs of signs sit stacked on the page a little more than chance | B 1.16 times chance; A up to twice | CORRECTED (tempered by the later tests below) | Related: Timm 2014 | [STACK.md](STACK.md) |
| Once you allow for how alike the words are, the excess of near copies from the lines above is small in B and absent in A | B 1.04 times chance (z 5.7); A 1.01 (z 1.3). B cut to A's size still shows it in 99.5% of draws | NEW? (the narrow, shuffle-controlled size) | The broad near-copy fact is Timm 2014 | [NEARCOPY.md](NEARCOPY.md), [CURRIER-A.md](CURRIER-A.md) |
| Look-alike words sit aligned one line up a little more than chance, fading further up | 1.28 (B) and 1.13 (A) times a shuffle that moved words between lines, not inside a line as the page first said | CORRECTED: mostly the line above sharing a few more words, not copying from straight above (first half only, [UNDER2.md](UNDER2.md)) | Related: Timm 2014 | [GEOMETRY.md](GEOMETRY.md) |
| A near copy does not sit under the word it copies | Close below: 19.2% for sources 1 to 3 lines up, 18.4% for 6 to 10 lines up | NEW? | Not found. It cuts against the "glance up and copy" form of Timm 2014 | [UNDER.md](UNDER.md) |
| Once-only words are relatives of their own page's common words, but the common word does not come first more than chance | 34% have a commoner one-sign relative on their page, 22% on another page; it comes first 68.6% against 67.7% by chance | NEW? | Not found. Related: the copy-and-change idea of Timm and Schinner | [ROUND11.md](ROUND11.md), [CURRIER-A.md](CURRIER-A.md) |
| The book re-uses words from the same line and the line above about twice as often as our text-maker | 18 of 22 counted reader claims held | NEW (about our maker) | - | [BLIND4.md](BLIND4.md) |

## 8. Text-makers with no message

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| A made text with no message can match most of the book's measures | Our line maker (version 2): 6 of 7 hard measures in B on the second half (reused pages, best of three versions); our many-spellings cipher: 1, our number code: 4 | CONFIRMED (the broad point); NEW (our maker and its score) | Copy-and-change nonsense: Timm and Schinner 2020; people writing gibberish match many measures: [Gaskell and Bowern 2022](https://ceur-ws.org/Vol-3313/paper4.pdf) | [LINEMAKER.md](LINEMAKER.md) |
| No version of our maker has heavy reuse, many once-only words and the right number of near copies all at once | Versions 1 to 4: each fix opens a new miss | OPEN | Related: no published maker fits everything (Parisel 2026, Zhang and Sheng 2026, per KNOWN.md) | [LINEMAKER.md](LINEMAKER.md) |
| Copy-and-change nonsense alone does not fit everything | The authors' own sample misses the tie and once-only words | CONFIRMED | Zhang and Sheng 2026; Parisel 2026 ([draft](https://arxiv.org/abs/2604.19762)) | [RESULTS.md](RESULTS.md), [KNOWN.md](KNOWN.md) |
| None of our makers, and not the published copy-and-change sample, has the `sh` / `t` drift along the line | Largest maker value about a sixth of the book's | NEW? | Feaster 2022 argued copy-and-change, as it stands, cannot explain such patterns | [PLACE.md](PLACE.md) |

## 9. Currier A against Currier B

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| The tie is about half as strong in A | 0.14 against 0.25 bits | CONFIRMED | Currier 1976: the link is strongest in B | [CURRIER-A.md](CURRIER-A.md) |
| The line-start habit is in A too, and stronger there | 0.45 against 0.67 of chance | CONFIRMED | tavie 2024; glenviddich 2026 (0.38 in A, 0.59 in B) | [CURRIER-A.md](CURRIER-A.md) |
| Words ending in `m` are much less tied to the line end in A | 46% end their line in A, 81% in B; same on a second transliteration and inside the herbal section | NEW? | Not found | [CURRIER-A.md](CURRIER-A.md) |

## 10. Methods

| Claim | Our number | Status | Who found it first | Our page |
|---|---|---|---|---|
| AI readers given real and machine-made sheets could not reliably pick the real one, but what they noticed was accurate | 4 of 8 picked right; 18 of 22 counted claims held | NEW (as a method result) | - | [BLIND4.md](BLIND4.md) |
| Swapping every sign for a letter does not hide the manuscript from most large models | 3 of 5 named it | NEW? | Not searched | [BLIND2.md](BLIND2.md) |

## What is and is not

### What the text is, on our evidence

- Text built line by line: links between words hold inside a line and are mostly lost at the line end, unlike prose wrapped
  the same way.
- Text with strong habits of place: a tall sign on a paragraph's first word, `p` and `f` on its first line, extra front
  signs on line-first words, `m` at line ends, `sh` early and `t` late in a line.
- In Currier B, text with page-level spelling settings. Two were checked and are in the ink; two show no sign of
  following the scribe, and one partly does.
- Text made from a small, very repetitive stock of words, with many one-sign look-alikes, most of which chance alone
  would give.

### What it is not

- Not a plain language written letter for letter, and not a one-sign-per-letter code.
- Not plain numbers or plain recipes. A sorted list with one entry a line does not fit either, first half only.
- Not a cipher with many spellings per letter of the kind we built, and not a text with a strong, short repeating key.
- Not mainly copied by glancing up at the word above.

### What nobody knows

- Whether it carries meaning. Verse, entries longer than a line, or a cipher that restarts each line would all look
  line-by-line too.
- What sets a page's spelling, beyond the part that goes with the section or place in the book.
- Where the book's extra near copies and its mix of heavy reuse and many once-only words come from.

## How sure

- Most of the broad facts on this page (the tie, its stop at the line end, the line as a unit, the line-start habit,
  the slots, near copies, first-line `p` and `f`, `m` at line ends, the A/B split) were found by others, many of them
  decades ago. We re-measured them; we did not discover them.
- The likely-new items are narrow measurements: the stroke counts from the photographs, page settings that move
  unrelated words together and, for two of the four, show no sign of following the scribe, the word-level line-break test with prose controls, the
  A-against-B differences, and the checks on the `sh` / `t` drift.
- "NEW" and "NEW?" rest on searches that were not complete. Not read for this page: D'Imperio 1978, most of the
  Voynich Ninja forum (most replies need a login, and we did not log in), most of Emma May Smith's and J. K. Petersen's
  blogs, Zandbergen's analysis pages beyond the two listed, and the 2026 drafts beyond what the project's earlier
  searches recorded.
- Many tests were run across the project with no correction for running many, and most numbers have no confidence
  range. Results near the edge of chance should be read as leads.
- The second half of the open pages has been used 11 times as a check ([TESTS-LEDGER.md](TESTS-LEDGER.md)), so it is no
  longer a fresh one. It is not the same thing as the held-back leaves.

## Sources checked

Read for this page (opened and the relevant parts read, sometimes through a reading tool that gives a summary):

- P. Currier, papers of 1976, https://www.voynich.nu/extra/curr_main.html
- P. Feaster, "Rightward and Downward Grapheme Distributions in the Voynich Manuscript", 2022, https://ceur-ws.org/Vol-3313/paper12.pdf (whole text)
- T. Stafford, "Seven Habits of Highly Eccentric Paragraphs", 2022, https://ceur-ws.org/Vol-3313/paper13.pdf (opening and section heads)
- The list of 2022 conference papers, https://ceur-ws.org/Vol-3313/
- E. Vogt, "The Line as a Functional Unit in the Voynich Manuscript", 2012, https://voynichthoughts.wordpress.com/wp-content/uploads/2012/11/the_voynich_line.pdf (opening and summary: word length along the line, the short second word)
- J. K. Petersen, "Medieval Padding", 2020, https://voynichportal.com/2020/07/31/medieval-padding/
- R. Zandbergen, the Currier languages page, https://voynich.nu/extra/lang.html
- JoJo_Jost, "The first glyph of every line in the VMS", Voynich Ninja, 19 April 2026, https://www.voynich.ninja/archive/index.php/thread-5644.html (first post only)
- A Voynich Ninja thread on one bifolio's language, https://www.voynich.ninja/printthread.php?tid=5153 (visible posts only)

Search results only (titles and snippets): Stolfi's word grammar,
https://www.ic.unicamp.br/stolfi/voynich/00-06-07-word-grammar/ ; Zandbergen's labels page,
https://voynich.nu/extra/labels.html ; searches on page-level `-ain` / `-aiin` and on A/B by folded sheet (nothing
found).

Taken from the project's own earlier searches, not re-opened today: Lindemann and Bowern 2020; Bowern and Lindemann
2021; Reddy and Knight 2011, https://aclanthology.org/W11-1511.pdf ; Montemurro and Zanette 2013,
https://doi.org/10.1371/journal.pone.0066344 ; Gaskell and Bowern 2022; Bowern and Gaskell 2022; Davis 2020; Timm 2014;
Timm and Schinner 2020; Smith and Ponzi 2019; Smith 2017, https://agnosticvoynich.wordpress.com/2017/01/17/word-position-in-quire-20/ ;
Sterneck and others 2021; the lit1337 Evidence Ledger; tavie 2024; glenviddich 2026; Zhang and Sheng 2026; Rozanova
and Temerev 2026; Kummervold 2026; Chunaev 2026; Parisel 2026; Jäger 2026; Stolfi 2000 on word lengths.

Typed text used by the project: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .
Manuscript: Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046 .

AI wrote and ran this, and no person has checked it.
