# Round 62: a word code hiding Latin would show

*29 December 2026. Made-up books only: no page of the manuscript was read, so this adds no test on it. AI did this work, and no person has checked it. No word is given a meaning.*

## The answer

**A book written wholly in a Latin word code does not look like the manuscript.** None of 240 made-up books did, half of them hiding a Latin book about plants.

This closes a hole in [Round 52](ROUND52-RESULT.md) and [Round 55](ROUND55-RESULT.md). There, most Latin books with several code words for each word were left out as too thin to score. An outside review by an AI model pointed at it.

## What we did

We took books by our no-message writer and put real Latin into them, one code word for each Latin word. Then we asked if the book looks like the manuscript in two ways:

- **little word order**: a score under 0.045 (the manuscript: 0.029 and 0.034)
- **many pairs of common words side by side**: at least 1,500 in its smaller half (the manuscript: 3,488 and 3,235)

| Kind of book | Books | Look like the manuscript | Lowest score | Too few pairs |
|---|---|---|---|---|
| No message (the check) | 48 | **48** | - | 0 |
| One code word for each word | 48 | **0** | 0.124 | 6 |
| Two code words each | 48 | **0** | 0.086 | 35 |
| Four each, one a favourite | 48 | **0** | 0.112 | 47 |
| As many as the manuscript has, about as common | 48 | **0** | 0.105 | 3 |
| The same, 1 word in 10 spoilt | 48 | **0** | 0.087 | 17 |

## The first trial failed its check

We ran this twice. In the first trial 5 of 48 books with no message went over the alarm line, and we had allowed 2. So by its own rule it did not count. All 5 came from the score that also counts split words. We wrote a new rule without that score, then made fresh books. The table above is the second trial. In the first one, too, every message book that could be scored stood above the manuscript.

## What it does not say

- **Four code words each is the weakest row.** 47 of its 48 books differ from the manuscript only in having too few pairs. That depends on how our writer spreads his words.
- **It covers a message that fills the book.** A half or a quarter of message in decoy is not covered. That is Round 61.
- **It covers codes for whole words.** A sign or a group of signs for each letter is not covered. Those are Rounds 59 and 63.
- None in 48 still allows a true rate of up to about 6 in 100 for each kind.
- The Latin is ancient and medieval, printed in full. A list, or notes with hardly any small words, could be thinner still.

## Files

`src/round62_latin.py` holds both rules. `results/round62/table.json` has the figures and `books.json` every book.
