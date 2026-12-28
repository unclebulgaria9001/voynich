# Four tests we built and did not run on the manuscript

Date: 28 December 2026. Status: none of these was run on the manuscript. Nothing here adds to the test count.

Each test below was tried on made-up texts first. Each one failed that trial in some way, so it was stopped there. We write them down so nobody builds them again without knowing why they stopped.

## The short version

| # | Test | What it was meant to tell apart | Why it was stopped |
|---|---|---|---|
| 1 | Chosen or changed (word pairs) | Is the second word of a linked pair picked to fit, or altered to fit? | A half-and-half text is called "nothing". The pass mark is fragile. |
| 2 | Chosen or changed (page spacing) | The same question, using the width of the space between words | It can see "chosen" but not "changed" in the part of the link that fades. One part is circular. |
| 3 | Returns | Does the text come back to an earlier topic, as books do? | Real books and a copy-and-change maker overlap. Planted returns were not found even at 20%. |
| 4 | Far pairs | Do the same two words sit side by side again, far away? | A maker that copies short runs from far back passes for a real book. |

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

## What this means

Tests 1 and 2 asked a question the data cannot answer with these tools. Tests 3 and 4 can each be beaten by a simple maker. None of the four says anything about the manuscript, for or against.
