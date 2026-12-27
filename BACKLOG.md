# Backlog: tests waiting their turn

These are ideas we have not tested. Each is marked "backlog" until it has a plan with a pass mark, a proof on fake
pages, and one run. Being here does not mean we expect it to work. The panel's middle guess that any picture-and-text
test finds a real link is 15% (range 5% to 25%, [ROUND13.md](ROUND13.md)).

Many of these need something counted from the pictures; others use the typed text only. Any picture counts must be
gathered first by counters who
have not seen our text results: at least two, working alone, with the writing covered and the counting rules written
down beforehand ([ROUND13.md](ROUND13.md), question 3).

Last updated: 27 December 2026 (UTC), after the sheet audit, the Gerard proving run, the blind plant counts, round 18, the sheet re-checks and round 17's picture-and-word plan.

## First in line

| Status | What would be done | Why it is first | From |
|---|---|---|---|
| done in part: two separate counts of all four ([FINDINGS-2026-12-27.md](FINDINGS-2026-12-27.md), section 3) and a third of drawings and writings ([BLINDCOUNT.md](BLINDCOUNT.md)). In the first two the writing was not covered | **Blind recount of jars, rows, drawings and passages** on the open recipe pages | Six of 13 models said this would change their mind most, and every test below needs these counts | Round 13 |
| done in part ([GERARD-PROOF.md](GERARD-PROOF.md)): proven on Gerard's herbal of 1633 instead, with its captions disguised step by step; the 1400s herbal is not done | **Prove the test on a readable book first:** a European herbal of the 1400s (a Tractatus de herbis copy), with the Badianus Manuscript as a one-page check, and the same book with its pictures shuffled as a control that must give "nothing" | Our tests are proven only on fake pages we made ourselves | Round 13; [community note](community/recipe-section-jars-and-passages.md) |

## Recipe section (jars and plant parts)

| Status | Test | What is compared | From |
|---|---|---|---|
| done: nothing ([ROWLAB-RESULT.md](ROWLAB-RESULT.md)) | Do labels in the same row resemble each other? | Shared first two signs, last two signs and spelling closeness, inside a row against other rows on the same page. 9 tests, pass marks fixed | [ROWLAB-PLAN.md](ROWLAB-PLAN.md), from a reader's question |
| noted (a count, no chance test) | Are the jar words all different, and do they match anything? | On the ten open recipe pages: 19 jar words, all different; 1 is also a plant-part label (on another page); none is in any recipe paragraph; 16 appear nowhere else in the open pages. Program: `src/recipe_jar_describe.py`, numbers: `results/recipe_jar_describe.json` | A reader's question |
| done: nothing (strong link only) ([PICREC-RESULT.md](PICREC-RESULT.md)) | Passage length against number of drawings | Words in the passage beside a row against the number of drawings in that row, using two separate picture counts. 17 rows on 6 pages; only a strong link can show. One test. Two related questions (which drawings get a label; label against kind of drawing) are fixed at "cannot tell": too few usable cases | [PICREC-PLAN.md](PICREC-PLAN.md) |
| done: counted ([BLINDCOUNT.md](BLINDCOUNT.md)); 2 of 31 rows pair one for one | A third count of labels against drawings on the recipe pages | One relay reader counted one label for each drawn piece on 88v, 89r1, 89v1 and 100v (39 and 39); the two separate counters behind [PICREC-RESULT.md](PICREC-RESULT.md) found the two equal in only 6 of 22 rows. A third counter, working alone with written rules (including whether a root and its leaf are one piece or two), counts pieces and labels row by row to settle which is right | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | The order label words appear in a passage | Left to right, right to left, or no order, against shuffled orders. Only worth running if labels turn up in their own passage at all | Community note; round 13 |
| backlog | Same drawing, same word | Drawings that an outside counter marks as repeats: do they carry the same label? | Community note; round 13 (four models warned it could fool us) |
| backlog | Passages paired with jars from blind counts | Repeat the label-in-own-passage test with pairing taken from the pictures, not from typing order | [RECIPE-PLAN.md](RECIPE-PLAN.md) lists this as a weakness |
| backlog | Do passages equal jars more than luck gives? | The count of matching panels against a worked-out chance rate | Community note; five models warned this may only be page layout |
| backlog | Are labels rare words on every label set, with a generated-label control? | The share of label words never or hardly ever seen in running text, on the zodiac labels and the other label sets, with a pass mark fixed first, against generated label-like words standing alone | [RECIPE-RESULT.md](RECIPE-RESULT.md): claim B gave a lead on the recipe pages, but it cannot tell names from any other separate kind of word |
| backlog | Do recipe labels turn up in the plant pages' first lines less often than chance? | The reverse direction of claim D, planned in advance, with a check of whether label rarity alone explains it | [RECIPE-RESULT.md](RECIPE-RESULT.md): seen (17 of 143 against about 26 in 100) but not a planned direction, so an observation only |

## Elsewhere in the book

| Status | Test | What is compared | From |
|---|---|---|---|
| done: lead ([TWICE-RESULT.md](TWICE-RESULT.md)) | The plants come twice | Does the second run of plant pages (folio 87 on) read differently from the first run, and is it closer to the recipe pages? Closer in word beginnings and endings: lead (p 0.0087, two sheets). Reads differently: cannot tell (fixed by the plan) | Story round: 7 of 12 models put a chapter break there. [FINDINGS-2026-12-27.md](FINDINGS-2026-12-27.md); plan [TWICE-PLAN.md](TWICE-PLAN.md) |
| backlog | Same sitting or same subject? | Separate "written at the same time" from "about the same subject": do plant sheets folded round or next to recipe sheets in the same gathering lean towards the recipe text more than plant sheets in gatherings with no recipe sheet? Second part: does the lead survive with the tall signs `t` and `k` set aside? Needs its own plan, fake-book proof and pass mark first | [TWICE-RESULT.md](TWICE-RESULT.md): the lead rests on two sheets close to the recipe pages, and one early sheet (f54) leans as much |
| backlog | Folio 66 recto as a hinge | Does the text before and after the page with the lying figure differ sharply? | Story round: 7 of 12 could not fit this page; outside sources disagree on it too |
| backlog | Folios 58 recto and verso: sky text or list? | Line-by-line repetition on these pages against the starred pages at the back | Story round: split 6 to 4 |
| backlog | Do the writing's changes fall at the pictures' turning points? | Folios 57 verso, 75 recto, 87 recto and 103 recto, against other places in the book | Story round: the four breaks most models chose |
| backlog | Count the sky wheels against a fixed list of calendar numbers | Discs, wedges, rays and tick marks on folio 67 recto and the other open wheels, counted by two separate counters, against 7, 12, 19, 28, 29, 30 and 365 | A reader's question |
| backlog | Does the bathing text follow the chain of vessels, and share words with the recipe text? | Paragraphs beside each stage of a chain; shared words between the two sections against other pairs of sections | A reader's question |
| backlog | Bathing pages: people, pools or tubes against nearby text | The number counted in a picture against the amount of text beside it | Round 13 (eight models); never tried |
| backlog | Zodiac rings: figures against ring text | The number of figures in a ring against the words in that ring. Labels against figures is already fixed by layout, one label each ([CYCLES.md](CYCLES.md)) | Round 13 (ten models) |
| backlog | Plant pages: drawn parts against amount of text | Number of drawn parts (roots, leaves, flowers) against words on the page | Round 13 (four models) |
| backlog | Plant pages: drawn features guessed from the words | Whether a page shows flowers, or a root shape, predicted from its words alone and scored against a blind count | Round 13 (three models); close to an open round 11 idea |
| closed: cannot tell, not run ([PICWORD-PLAN.md](PICWORD-PLAN.md)) | A word for a drawn thing (stars, moons, suns, women in water, jars) | Is there a word on all pages showing the thing and rare on the others? Each thing keeps to a few sheets, one section or one scribe, so its word could not be told apart from theirs. The readable herbal with known plant names could test the method later | A reader's question; [ROUND17.md](ROUND17.md), family E |
| closed: cannot tell, not run ([PICWORD-PLAN.md](PICWORD-PLAN.md)) | Do plant pages with alike pictures share words? | Pairs of plant pages on different sheets, by one scribe in one style. On fake pages the test found a planted link only 4 times in 100 (the bar was 60). A stronger design, such as one agreed plant for each page, would need a new plan and a corrected plant table | A reader's question; [ROUND17.md](ROUND17.md), family F |
| backlog | Star pages: margin star type against its paragraph | The kind of star drawn beside a paragraph against that paragraph's words | Round 13 (three models) |
| backlog | Zodiac figures: clothing or tub against the label's shape | A drawn feature of each figure against the form of its label | Round 13 (two models) |
| backlog | Bathing tubes against how often a word repeats | Count of tubes against repeats in the nearby text | Round 13 (two models) |
| backlog | Ideas from one model each | Fold-out rosettes; star diagrams; root shape against where the label falls | Round 13 |
| backlog | Labels start with the sign `o` far more often than running text (lead 6) | Real labels against made-up labels drawn from the same page's text and matched for length, with "first sign is o" and the pass mark fixed first | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | Labels almost never start with `q` (lead 34) | The same test as the row above, with "first sign is q", counted once over every label in the book | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | Writing in rings begins like labels (lead 24) | Take label words out of the ring text, then compare words starting `o`, `ot` or `ok` in rings against paragraph lines on the same wheel pages, shuffling whole lines | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | Style A plants at the right with a left column of text, style B plants centred (lead 19) | Two counters who do not know the style mark every plant page "text in a left column" or not; compare with style and scribe afterwards | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | Words containing `eo`: do they climb through the book or jump at folio 87? (lead 37, taken with lead 2) | Score every Currier A page in book order for words containing `eo`, saying in advance whether the share should climb step by step or jump once, and shuffle whole sheets | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | Leaf 58 and words ending in `al` or `ar` (lead 22) | Place leaf 58 among all pages of the same length on that one fixed ending; the pass mark is "outside every sample of the same length" | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | `pol` opens paragraphs in Currier B (lead 35) | First words of paragraphs against first words of other lines and against all words, by style, shuffling words inside each page | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | A word ending in `m` ends its line in Currier B (lead 39, with the line-end half of lead 13) | On text pages with no drawings, count line-final against not, against the same words shuffled inside each paragraph; Currier A done separately on the photographs, where drawings break lines | Round 15 relay ([ROUND15.md](ROUND15.md)) |
| backlog | Facing pages across a fold have the most alike text (leads 29, 38 and 47) | Fix the likeness measure and take the facing pairs from the plan of the sheets alone; compare each facing pair with the pair on the other face of the same sheet, shuffling pages within sheets. The sheet test covered only the two leaves of a sheet; a look after its run found same-face pages a little more alike (11 of 19 sheets, p 0.08, not planned) but pages too short to judge, so this needs a measure that works on short pages and a power proof first | Round 15 relay ([ROUND15.md](ROUND15.md)); [SHEET-RESULT.md](SHEET-RESULT.md) |
| done: lead ([SHEET-RESULT.md](SHEET-RESULT.md)) | The sheet test | Are the two leaves of one folded sheet more alike in their mix of words, with gathering, section, style and scribe held fixed? Lead in 2 of 3 tests (p 0.0001 and 0.0012); the readers' own measures cannot tell | Round 15 relay; plan [SHEET-PLAN.md](SHEET-PLAN.md) |
| backlog | Sheet or depth in the gathering? | In Currier A herbal pages, are two leaves at the same depth in different gatherings as alike as the two leaves of one sheet? Fix the cross-gathering check made after the sheet test's run in advance, with a power proof | [SHEET-RESULT.md](SHEET-RESULT.md), look (c): not supported after the run, not planned |
| backlog | Which habits carry the sheet? | Word starts, word ends and the mix of signs, each tested on its own for the sheet effect, with shared words as a check | [SHEET-RESULT.md](SHEET-RESULT.md): the likeness is in spelling habits, hardly in shared words |
| done in part ([RESHEET-RESULT.md](RESHEET-RESULT.md)): HANDS.md and HANDS2.md; FAVOURITES.md and ROWLAB-RESULT.md not re-run | Earlier page-shuffle results with the sheet as the unit | Re-run the page-shuffle tests in HANDS.md, HANDS2.md, FAVOURITES.md and the page question of ROWLAB-RESULT.md with whole sheets shuffled or held fixed, and say which results change | [SHEET-RESULT.md](SHEET-RESULT.md): pages on one sheet are not independent |
| backlog | What the scribes paper says about sheets | Read the published five-scribes paper again for exactly what it says about scribe changes and sheets (reading only, no test) | [SHEET-RESULT.md](SHEET-RESULT.md) |
| backlog | Made-up text from a reader's generator, as a hard test of our tools | A reader says a process with no language in it makes text that counts cannot tell apart from the manuscript's, and that all five scribes share it ([issue 1](https://github.com/unclebulgaria9001/voynich/issues/1), with their own repository linked there). Two uses, each needing a plan first: (1) put their generated text through our reading tool and our published tests, to see whether any of them can tell it from the real pages; a test that cannot is not telling us much about the real pages either; (2) check their "all scribes share one process" claim against the sheet and scribe leads from round 15. Their files are someone else's work: read and credited, not copied here | A reader, 26 December 2026 |

## From the sheet audit and the Gerard proving run (27 December 2026)

| Status | Test | What is compared | From |
|---|---|---|---|
| done in part ([RESHEET-RESULT.md](RESHEET-RESULT.md)): stands for one e / two e and `ch` / `sh` in Currier B and `k` / `t` in Currier A; cannot tell for `-ain` / `-aiin` and `k` / `t` in Currier B. The stricter shuffle of neighbouring sheets was not run | Section shares of the page settings, with sheets kept together | The share of page-to-page variation in each of the four settings that lies between sections (Currier A and B apart), with section labels moved among whole sheets, not single pages; a second, stricter shuffle moves runs of neighbouring sheets | [SHEET-AUDIT.md](SHEET-AUDIT.md), re-run 1 |
| done in part ([RESHEET-RESULT.md](RESHEET-RESULT.md)): stands for one e / two e; cannot tell for `ch` / `sh`, or by whole gatherings (too few ways to deal) | Scribe shares of the page settings, with sheets kept together | The share of page variation between scribes in Currier B, with scribe labels moved among whole sheets, and again with scribes dealt among whole gatherings | [SHEET-AUDIT.md](SHEET-AUDIT.md), re-run 2 |
| cannot tell on these pages, not run ([RESHEET-PLAN.md](RESHEET-PLAN.md)) | Scribe or place: the side findings and the habit-guessing test, with sheets kept together | "Section beyond scribe" and "scribe beyond section" with labels moved among whole sheets; guessing a page's section with its whole sheet left out, not just the page; the planted test redone with sheet-level noise | [SHEET-AUDIT.md](SHEET-AUDIT.md), re-run 3 |
| done: weakened ([RESHEET-RESULT.md](RESHEET-RESULT.md)); own page against own sheet cannot be told | The labels' own-page lift, with sheets kept together | Each page's labels moved as one block; own page against pages on other sheets, own page against its own sheet's other pages, and sheet-mates against other sheets | [SHEET-AUDIT.md](SHEET-AUDIT.md), re-run 4 |
| cannot tell on these pages, not run: too few sheets ([RESHEET-PLAN.md](RESHEET-PLAN.md)). Scribe 1's `k` / `t` is covered by the Currier A section test, which stands | Section changes inside one scribe's pages, with sheets kept together | Each side-minus-side difference given a range that allows for sheet-to-sheet as well as page-to-page variation, and a whole-sheet shuffle; recount which of the 6 changes still pass | [SHEET-AUDIT.md](SHEET-AUDIT.md), re-run 5 |
| rule from now on | Label tests use the whole-text shuffle | Any label test hands each unit another unit's whole text, keeping each unit's labels together, rather than dealing label words one at a time. The one-at-a-time shuffle looked too tidy when a label word repeats inside a unit, and let a true "nothing" pass | [GERARD-PROOF.md](GERARD-PROOF.md), "A flaw found in the label test's chance test" |
| rule from now on | Leaf and root counts are not usable as a setting | In tests that need something counted from the plant pictures, use flowers, petals, stems, plants or text blocks. Leaves, root parts, root tips and branch points disagreed between two blind counters on about half the pages | [BLINDCOUNT.md](BLINDCOUNT.md) |

## Ideas from round 18 (27 December 2026)

Ideas from eleven Claude models, one model family. Nothing here has been tested. Round 19, a loop over changing
settings, was run once and found nothing ([SALT-RESULT.md](SALT-RESULT.md)). It does not cover these as written.

| Status | Test | What is compared | From |
|---|---|---|---|
| backlog | Do small sign swaps between sheets chain together? | For each pair of sheets in one style, scribe and section, the best swap from a short fixed list; then whether the swap from sheet A to B followed by B to C equals A to C. Against leaves dealt into fake sheets, and made-up books whose habits drift with no swap | [ROUND18.md](ROUND18.md), shortlist 1 |
| backlog | Is the sheet effect still there in word shapes? | The sheet test's main number worked out on the pattern of repeated signs in each word, which no sign-for-sign swap can change. A swap for each sheet predicts a smaller effect; a habit predicts the same | planned, proved, not run ([SHAPE-PLAN.md](SHAPE-PLAN.md)) | [ROUND18.md](ROUND18.md), shortlist 2 |
| backlog | Does one swap of word endings explain a whole sheet? | Whether one map of endings explains the difference between two sheets for every word front at once, against endings shuffled among the words of each unit | [ROUND18.md](ROUND18.md), shortlist 3 |
| backlog | Do sheet habits come back on far-apart sheets, or drift? | After taking out the sheet effect and the smooth fall with distance, whether what is left falls into groups that include far-apart sheets, against made-up books that only drift | [ROUND18.md](ROUND18.md), shortlist 4 |
| closed: cannot tell ([MILD-PLAN.md](MILD-PLAN.md)) | A few spellings set per sheet from a few returning settings | Proved on made-up books; 35 sheets too few, reference power 23% against a 60% mark | [ROUND18.md](ROUND18.md), shortlist (mild salt) |
| backlog | Do paragraphs that open alike read alike? | Paragraphs grouped by the first two signs of their first word, that word left out: are bodies in one group more alike than other bodies on the same sheet? Openers shuffled within a page. Round 19 uses only the first sign, as a setting; this direct comparison is separate | [ROUND18.md](ROUND18.md), shortlist 5 |
| closed: cannot tell ([FLAIR-PROOF.md](FLAIR-PROOF.md)) | Does the drawn shape of a decorated letter act as a setting? | Two people or models, working apart and seeing photographs only, record for each paragraph whether its tall first letter is plain, stretched, doubled or looped. If they agree often enough, ask whether paragraphs with the same shape share spelling habits, against shapes shuffled among paragraphs on one sheet. Round 19 used which sign came first, not how it was drawn | Asked by the project's owner, 27 December 2026 |
| planned, not run ([FLAIR-PLAN.md](FLAIR-PLAN.md)) | Is the column of single signs on folio 66 recto drawn from the same set as the ring on folio 57 verso? | The two pages are halves of one sheet and share two rare signs. Two blind lookers compare the shapes, then the overlap is set against other runs of single signs (folios 75 verso and 76 recto) | [RELAY-NOTES.md](RELAY-NOTES.md), lead 21 |
| backlog | Do every-other paragraphs on the star pages follow different spelling habits? | The margin stars mostly take turns, red then yellow (273 stars, two lookers, same colour on 99%). That looks like decoration. The one question it leaves is whether two settings take turns too: compare odd and even paragraphs on one page, against colours shuffled within the page | Count of margin stars, 27 December 2026 |

## Waiting on a decision, not on work

| Status | Test | What it waits for |
|---|---|---|
| backlog | A key that changes with the page | Does the writing shift with something visible on the page, or at set points? Needs a plan |
| backlog | Rare one-off signs near pictures | Do the book's odd one-off signs cluster near drawings? Needs a plan |

## Rules for moving something out of the backlog

1. Write the plan and the pass mark first, and publish them.
2. Prove the test on fake pages, and where possible on a readable book.
3. Run once. The verdict is "lead", "nothing" or "cannot tell".
4. Add it to [TRIED.csv](TRIED.csv) and the count in [TESTS-LEDGER.md](TESTS-LEDGER.md), whatever it gave.
5. Held-back leaves are never used for anything on this list. Recipe leaves f99 and f102 are among them. The only plans
   that may open them are [HELDBACK-PLAN.md](HELDBACK-PLAN.md) and [HELDBACK2-PLAN.md](HELDBACK2-PLAN.md).
