# Round 34: do our habits hold on a second typed copy?

Status: published
Plan id: ROUND34

*Written 28 December 2026, after a trial on made-up books. This is a stop on the way in [our path](PATH.md): step 4 needs a true list of habits. The program will not start before this page is published.*

## The answer first

**The run is worth doing, but it can only settle a small thing.** It can show that a habit does not come from the slips of one typist. It cannot show that a habit is right in the ink, and it says nothing about a message.

- All eleven habits can be asked. The places in the two copies line up almost perfectly.
- Three of the eleven were already measured on this copy, mostly on other leaves. For them the run is close to a repeat.
- In the trial, a habit that was in the book held 96 times in 100. A habit that only the first typist put in held 1 time in 100.

## The question

Our habits were confirmed on one typed copy, made by Zandbergen and Landini (`ZL3b`). A habit could come from the typing. So we ask a second copy, typed by Takeshi Takahashi (`IT2a`).

## How independent is the second copy?

The words were typed by a different person. [The site that keeps both copies](https://www.voynich.nu/transcr.html) names no link between his typing and the first copy. It does not say outright that he worked alone.

These things are **not** independent:

- **The alphabet.** Both use Eva, which the first copy's makers designed.
- **The pictures.** Both used the same black-and-white printout of a microfilm.
- **The frame.** The same site put both files into one format, with the same page facts and line numbers. Its notes say paragraph start marks were added then. I'm not sure whether the paragraph end marks are the typist's own.

So this is a second pair of eyes on the words. It is hardly a second look at the lines and paragraphs.

The copy has labels, rings, paragraph marks and gaps at drawings. It has no unsure spaces and no second readings.

## Do the places line up?

We looked at places only, through the door, and the look is in the [read log](logs/reads.log). No word was asked for.

| | Lines in the first copy | Lines in the second | Same page, line number and kind |
|---|---|---|---|
| The 21 leaves | 1,184 | 1,181 | 1,181 |
| All pages but the 4 sealed leaves | 5,223 | 5,055 | 5,054 |

Most of the missing lines are labels on other leaves. One page is missing.

## What was already seen on this copy

| Habit | Already measured on this copy | How much weaker this makes the run |
|---|---|---|
| Line above | Open leaves: 0.43 of chance in Currier A and 0.68 in B ([LINESTARTS.md](LINESTARTS.md)) | The 21 leaves are new, but we expect it to hold |
| Neighbour link | Open leaves: 0.235 in Currier B, against 0.253 in the first copy (`results/step3_manuscript.csv`) | The same |
| Paragraph ends | **All leaves**: 13 of 666 paragraphs, 11.1% expected ([PARAEND-RESULT.md](PARAEND-RESULT.md)) | Almost a pure repeat |
| The other eight | I found no earlier figure | New on this copy |

Earlier work also used this copy for whole-book totals, paragraph openers in general, one line-end sign, repeated words, and how often the copies disagree. The last figure is on file (`results/zodiac_noise.json`). It was not opened to set the trial.

**One slip.** While this plan was being made, the first lines of the second copy (page f1r, lines 1 to 7) were shown on the screen by a plain file command, not through the door. Nothing was counted and nothing was set from them. Page f1r is not one of the 21 leaves. It is used only as background and for the paragraph ends.

## Which leaves

**The 21 leaves of the held-back run.** Each habit has a published size on exactly those leaves, from a program that was frozen first. The habits were not found there. In this copy, only the paragraph ends were ever measured on them.

The other open leaves are used as background, as before. The 4 sealed leaves come through the door with the rest and are dropped before anything is counted.

Paragraph ends use all pages but the sealed leaves, because 21 leaves have too few paragraphs.

These pages are not fresh. We ask about the typing, not about new pages.

## What "holds" means

The measuring programs are the frozen ones, unchanged. Only the neighbour link needed something new: a chance test, with the words shuffled inside their page.

| Verdict | Rule |
|---|---|
| lead (it holds) | The same direction, a chance value of 0.05 or less after correction for eleven tests (the Holm rule), and at least half the first copy's size |
| nothing (it is not there) | Under half the size, and a chance value above 0.05 even before correction |
| cannot tell | Anything else |

These marks are fixed now:

| Habit | Size in the first copy | Least size to hold |
|---|---|---|
| a line avoids the first sign of the line above (P3) | 0.447 | 0.224 |
| pages have their own spelling settings (P4) | 21.140 | 10.570 |
| the two leaves of a folded sheet are alike (H1a) | 1.319 | 0.659 |
| labels share one opener (T2) | 0.106 | 0.053 |
| labels avoid one opener (T3) | 0.067 | 0.034 |
| label words are rare words (T4) | 0.462 | 0.231 |
| ring text starts like labels (T5) | 0.103 | 0.051 |
| one word opens paragraphs (T7) | 0.062 | 0.031 |
| late plant pages lean to the recipe pages (T8) | 0.451 | 0.225 |
| neighbouring words are linked (LINK) | 0.247 | 0.123 |
| paragraphs hardly ever end in a one-word line (END) | 0.847 | 0.423 |

- For the line above, the size is how far the matches fall below chance (1 minus 0.553).
- For paragraph ends, it is how far one-word endings fall below what text that simply runs out would give. Its first-copy figure includes the 4 sealed leaves.
- For the neighbour link, it is the size in Currier B only.
- "Late plant pages" was always the weaker one: those pages had been seen.

One more figure is reported with no verdict: paragraph ends counted on ordinary last lines only.

## The trial

20 made-up books for each case, 440 in all. Each was "typed" twice by made-up typists who make mistakes. We did not look at how the real copies differ. We used a range instead: 0, 1, 3, 5, 10 and 20 mistakes in 100, for each of three kinds:

- a sign swapped for its look-alike, or one small stroke too many or too few;
- a space left out, or put inside a word (half as often);
- a paragraph mark lost, moved or added.

The books are [skribe books](https://github.com/quimqu/voynich-scribe) with the words shuffled, so that they have no habits. We then put all eleven habits in, near their real sizes. Labels and rings were filled with words of the same book.

A habit is counted only when the first typed copy showed it.

| Case | Mistakes in 100 | Times asked | lead | nothing | cannot tell |
|---|---|---|---|---|---|
| The habits are in the book | 0 to 10 | 1,054 | **1,016** | 8 | 30 |
| Only the first typist put them in | 0 to 10 | 1,059 | **8** | 895 | 156 |
| Skribe books with their own habits | 0 to 10 | 558 | 551 | 1 | 6 |

By habit, 0 to 10 mistakes in 100. Each cell is "lead / nothing / cannot tell":

| Habit | In the book | First typist only |
|---|---|---|
| Line above | 93 / 0 / 3 | 0 / 93 / 3 |
| Page spelling | 100 / 0 / 0 | 0 / 94 / 6 |
| Folded sheets | 99 / 0 / 1 | 1 / 93 / 6 |
| Labels share an opener | 93 / 0 / 7 | 0 / 91 / 9 |
| Labels avoid an opener | 90 / 0 / 10 | 2 / 78 / 20 |
| Label words are rare | 64 / **8** / 4 | 0 / 74 / 4 |
| Ring text | 87 / 0 / 2 | **5** / 65 / 20 |
| Paragraph opener | 90 / 0 / 3 | 0 / 95 / 0 |
| Late plant pages | 100 / 0 / 0 | 0 / 99 / 1 |
| Neighbour link | 100 / 0 / 0 | 0 / 22 / **78** |
| Paragraph ends | 100 / 0 / 0 | 0 / 91 / 9 |

One kind of mistake at a time, at 10 in 100, changed little. Wrong spaces hurt rare label words most (14 of 18 held).

### Where the rule can be fooled

- **Spaces put inside words make a neighbour link by themselves.** At 10 mistakes in 100, a plain book passed the real mark of 0.123 in 5 of 20 books. At 20 in 100, all 20 passed.
- **Two typists who both drift.** If each typist's spelling changes from page to page in his own way, page spelling "holds" although the book has no such habit: 20 of 20 books. This run cannot see that. Stroke counts from the photographs back two of the four spelling choices ([STROKES.md](STROKES.md)).
- **Ring text** gives a false "holds" about 1 time in 18.
- **Rare label words** give a false "nothing" about 1 time in 10. A single "nothing" there is weak.

## What each verdict would change

| Verdict | The list of habits a method must explain | `model/evidence.csv` |
|---|---|---|
| lead | It stays, marked "holds on two typed copies" | One new finding for this round. Against "the patterns come from the typist" (OT.TRN): "counts against", weak. The rows of that habit do not change |
| nothing | **It comes off** | The habit's rows go to "says nothing either way". For OT.TRN: "fits", weak |
| cannot tell | It stays, marked "not settled on a second copy" | No row changes |

The findings are F17 (line above), F49 (page spelling), F53 (sheets), F54, F55 and F56 (labels), F57 (rings), F58 (paragraph opener), F59 (late plant pages), F06, F65 and F68 (neighbour link) and F61 (paragraph ends).

If the line above comes off, F18 and F19 go with it. If page spelling holds, its OT.TRN row still stays "says nothing either way", because both typists could drift.

## The run

`src/round34_run.py` reads the second copy only, through `src/book.py`, once. The first copy is not read again: its sizes come from published results. It checks this page, the marks and the fingerprints first. It keeps numbers only, in `results/round34_results.json`.

It uses 10,000 shuffles, 2,000 for the neighbour link and 2,000 made-up pourings for paragraph ends. The start number (seed) is 20261229 for the second plan's tests and the link; the others keep the seeds of their frozen programs. The trial used fewer: 2,000 shuffles and 400 pourings.

It was tried with made-up books in place of the manuscript (`tests/test_round34.py`, 9 checks).

**Counting the tests:** this adds 11 tests on the manuscript and 1 reported figure.

## Limits

- A "lead" covers one typist's slips. It does not cover what the two copies share: the alphabet, the pictures, the line numbers, and perhaps the paragraph marks.
- Two typists who read an unclear sign the same wrong way would agree. Only the photographs can settle that.
- The eleven habits are not eleven separate facts. Four are about labels and rings, and three are about spelling by page or sheet.
- Our made-up typists make mistakes at random. Real ones have habits of their own.
- The habits were planted by us, at strengths set on six trial books made from the same skribe books. The skribe learned from the real manuscript.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round34_run.py` | `dba3cc630903e814ea9c25eb16a05d52cb0141ca6d36b1416e44a0cbe007c67d` |
| `src/round34_core.py` | `1907fffad1ffb0b59bd27b2e94906b917092816666472780af2f78c1086d6784` |
| `src/round34_books.py` | `6ea475bb63b89c11a030399112f56de62dbdf9b5cdee3fdf6862638fb61f45e1` |
| `src/round34_proof.py` | `0789fee18975c30cf1a4dad7e9e65b19c25d52bd266a09f99c46d6b3c7a8285d` |
| `src/heldback_run.py` | `5a0065226abd64575e20d62fb128a68cb65a30cc35a864dc29c48b4e5607e703` |
| `src/heldback2_core.py` | `702f7e70f5540882295e699123cedd704410a16fbf9d5b08c6583a6174484b77` |
| `src/sheet_core.py` | `205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef` |
| `src/paraend_core.py` | `c15276344865501847bcc6557bcef2953b941e9975abc024701d73dba1c0ae34` |
| `src/paraend_sim.py` | `1ff280a280b03deb29e3184ca1e78a7ec587cf7ef0124f8c52bd3b606291bab2` |
| `src/paraend_ms.py` | `1cb57ac0bc4ef929077560b7ed65c9dcf11328c8de901c9f81b69fd7504d14c6` |
| `src/fakebooks_read.py` | `4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/structure/bifolios.tsv` | `8f336511dafbd9604e7838bb9f4a1c2a8f27505c412c1961bd18c4fc1adcbf30` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `results/heldback_reserve.json` | `966e5bf3e6ef7311315f41db88163057dac27e7c2685cb1174cbd0337a316bfe` |
| `results/heldback_results.json` | `313302ebe984408a177cdfc1a34701ba8d57a19fefc41296b4196c1cfa99b895` |
| `results/heldback2_results.json` | `1ad03dc24881284e09dfc2828a84b8f1d68845e55842befac956494cad6ad4e6` |
| `results/paraend/ms_result.json` | `80b9f48fc419df6d9756dd86360f93c153e760587830639a81e05d56ae0d75a7` |
| `results/round34/places.json` | `0a878521d5bfbe78f2f2c52b6685f9f24fc99ca61dab86c6c5728e1427de3a0f` |
| `results/round34/proof.json` | `62d6cd88ccc60b4f3b308d6266dc38ea619e9c348dfea8cc9cd158c8c726a866` |
| `IT2a-n.txt`, the second typed copy | `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5` |

## Sources

- The two copies: [Takeshi Takahashi](https://www.voynich.nu/data/IT2a-n.txt), and [Zandbergen and Landini](https://www.voynich.nu/data/ZL3b-n.txt). How they were made: [voynich.nu](https://www.voynich.nu/transcr.html).
- The skribe: [Quim Quadrada](https://github.com/quimqu/voynich-scribe).
- Scribe numbers in the page facts: [Lisa Fagin Davis](https://doi.org/10.1353/mns.2020.0011).
- The correction for many tests: [Holm, 1979](https://www.jstor.org/stable/4615733).
- The habits, and whose earlier work each repeats: [HELDBACK-PLAN.md](HELDBACK-PLAN.md), [HELDBACK2-PLAN.md](HELDBACK2-PLAN.md) and [PARAEND-PLAN.md](PARAEND-PLAN.md).

AI wrote this plan and ran the trial, and no person has checked it.
