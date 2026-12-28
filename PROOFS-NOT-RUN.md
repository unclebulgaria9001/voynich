# Five tests we built and did not run on the manuscript

Date: 28 December 2026. Status: none of these was run on the manuscript. Nothing here adds to the test count.

Each test below was tried on made-up texts first. Each one failed that trial in some way, so it was stopped there. We write them down so nobody builds them again without knowing why they stopped.

## The short version

| # | Test | What it was meant to tell apart | Why it was stopped |
|---|---|---|---|
| 1 | Chosen or changed (word pairs) | Is the second word of a linked pair picked to fit, or altered to fit? | A half-and-half text is called "nothing". The pass mark is fragile. |
| 2 | Chosen or changed (page spacing) | The same question, using the width of the space between words | It can see "chosen" but not "changed" in the part of the link that fades. One part is circular. |
| 3 | Returns | Does the text come back to an earlier topic, as books do? | Real books and a copy-and-change maker overlap. Planted returns were not found even at 20%. |
| 4 | Far pairs | Do the same two words sit side by side again, far away? | A maker that copies short runs from far back passes for a real book. |
| 5 | Fixed or shaped (paragraph ends) | Was the text fixed before it was written, or shaped on the page? | A copyist who adds or drops a small word at the end looks exactly like a writer shaping the text. |

## 1. Chosen or changed, from word pairs

On made-up texts the pure cases separate well: no false lead in 60 texts, and a "changed" link is found in 20 of 20 texts at a 20% share and 17 of 20 at 10%.

A text that is half one kind and half the other gives "cannot tell" 18 times and "nothing" 2 times in 20. The mark for "lead" (-5.1) moves a lot when the background habits of the made-up text change. An outside review called this line close to a dead end, and we agree.

## 2. Chosen or changed, from page spacing

This used the measured width of spaces on the open pages' layout (12,135 usable spaces of 15,163) to build made-up texts only. No figure was worked out on real word pairs.

- Pure "changed" is found 20 of 20; pure "chosen" is called "nothing" 20 of 20; texts with no link give 1 false lead in 20.
- A half-and-half text is called "nothing" 20 of 20, the same lean as test 1.
- For the part of the link that fades with distance, a "changed" habit cannot be seen, and texts with no fading give false leads 4 to 8 times in 20.
- The share that is a fixed rule would come out near zero almost by design, because the made-up habit was tuned to the manuscript's own published fade.

Some mixture figures were still being re-worked when this was stopped, and are left out.

## 3. Returns

Real books score 0.05 to 0.23. A copy-and-change maker scores 0.21 to 0.26. The two ranges overlap, and returns planted on purpose were not found even when they made up 20% of a text.

One caution about our own trial: the copy-and-change maker we used (`self_copy` in `src/controls.py` in this repository) is a poor stand-in. Its stock of words drifts (15,871 different words against the manuscript's 6,053). A better maker might change the picture, but the planted returns going unseen is reason enough to stop.

## 4. Far pairs

Counting every use of a word pair that repeats far away, real books score 20 to 98 spreads above a fair no-message text, whose highest score is 5.3. That looked strong.

But a maker that copies runs of 2 to 4 words from far back, about 1 word in 20, passes for a real book. It also stays inside the manuscript's published counts of repeated runs, so nothing we have published would catch it. The test would need about 75% real words to work on a thinned text.

## 5. Fixed text or shaped on the page, from paragraph ends

This followed the paragraph-ends results ([PARAEND-RESULT.md](PARAEND-RESULT.md), [SCRIBES-RESULT.md](SCRIBES-RESULT.md)). The idea: a copyist cannot change how many words a paragraph has, so to end mid-line a copyist must pack lines tighter or looser. A writer shaping the text can just stop.

```
 1. tight or loose lines in a paragraph  --+
                                           +-->  do they go together?   yes: lines were repacked
 2. how full its last line is            --+                            no:  says nothing either way
```

The measure asks whether how tightly a paragraph is packed, against its neighbours on the page, goes with how full its last line is. On made-up books (20 to set the marks, 20 others to test them):

| Maker of the made-up book | Called "lead" |
|---|---|
| Text that just runs out | 0 of 20 |
| Writer shaping the text | 0 of 20 |
| Copyist repacking, with 6% or 10% room in each line | 16 of 20 |
| Copyist repacking the last lines only | 18 of 20 |
| Copyist who only rescues a lone last word (the best fit to the manuscript's known shares) | 5 to 7 of 20 |
| Copyist who stretches a short last line until it is full, as the real scribes do | 2 of 20 |
| Copyist repacking, with only 3% room in each line | 8 of 20 |

Why it stopped:

- A copyist who adds or drops a small word at the end is, for this test, the same thing as a writer shaping the text (the "writer shaping" row above). No count of words, lines or widths can tell them apart. So the test could at most say "lines were repacked", never "fixed" or "shaped".
- The copyist that fits the manuscript best is caught only about a quarter to a third of the time.
- A plain layout effect cancels the signal: if a last line has the page's usual room instead of the room of the line above (as below a drawing), the measure drops by 0.12, as much as a repacking copyist raises it. So "nothing" would not clear a copyist.
- Two side ideas also failed: paragraph length only helps when the copyist has too little room to match the manuscript, and "the typist missed breaks after full lines" leaves the same sign as that layout effect. Only the photographs can settle the second.

The made-up writers were tuned to the manuscript's own known shares of one-word and full last lines, and the marks follow from them. That does no harm while the test stays stopped.

One check on real text, not the manuscript: the French scribe who fills last lines (98 paragraphs) shows no repacking (-0.045), matching the made-up copyist who fills.

## Where the code and numbers are

In this repository: `src/tie2_*.py`, `src/tie3_*.py`, `src/returns_*.py`, `src/pairs_*.py`, `src/endshape_*.py`; results in `results/tie2_proof.json`, `results/tie3_proof.json`, `results/returns/`, `results/pairs/`, `results/endshape/`; the draft plans in `drafts/`. An outside review ([REVIEW3-2026-12-28.md](REVIEW3-2026-12-28.md)) found that test 4 was stopped against a rule written before its trial (`results/pairs/selection_rule.txt`), which set the far run-copier apart as not a fair opponent. Test 4 will be planned again as a one-sided test.

## What this means

Tests 1 and 2 asked a question the data cannot answer with these tools. Tests 3 and 4 can each be beaten by a simple maker. Test 5 cannot come out both ways fairly. None of the five says anything about the manuscript, for or against.
