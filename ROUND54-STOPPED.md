# Round 54, stopped: can the width of a gap show that a word was split?

*29 December 2026. Made-up books only. This was not run on the manuscript. AI wrote this, and no person has checked it.*

**No, not with this method.** It takes some favourite pairs of words for split words. So we did not run it on the book.

## The question

[Round 53](ROUND53-RESULT.md) gave a lead: some neighbours may be one word split by a loose space. If so, the gap inside such a pair should be narrower than other gaps. We measured gaps from the ink before ([GAPS.md](GAPS.md)), and pairs that also stand joined did sit closer. But that could have plainer causes, such as the signs beside the gap or a tight page.

So the method takes out the page, the place in the line, the two words, and the signs beside the gap. Then it asks if the pairs that also stand joined are still closer.

## The trial

We made 300 books with made-up gaps. A second way also took out how much the writer likes a pair, and how often the signs stand together inside words.

| Made-up books, 60 of each | Called split, first way | Called split, second way |
|---|---|---|
| Words split by a narrower gap | 47 | 35 |
| No split words, plain writer | 0 | 0 |
| Words split by a gap of full width | 0 | 0 |
| No split words, gaps closer where the signs often stand together | 5 | 2 |
| No split words, **favourite pairs written closer** | 7 | 8 |

The marks are the best we found on these same books, so fresh books would likely do worse.

## What we learned

- A narrow gap is a hint that a pair is one word. It is not proof.
- If words are split by gaps of full width, no measuring of gaps can show it.
- We put the hints into the [word model](weights/README.md). Each doubtful pair there has two branches, one word or two.

## What could settle it

People could look at pictures of doubtful gaps without being told which pairs they are. That needs its own plan.

Programs: `src/round54_gaps.py`, `src/round54_trial.py`. Scores: `results/round54/check.json`, `results/round54/trial.json`.
