# Eye check: do the paragraph ends in the typed copy match the photographs?

*Second version, 28 December 2026. The first version gave wrong line numbers on 12 rows and showed the typed copy's answer beside the question; an outside review found both ([REVIEW3-2026-12-28.md](REVIEW3-2026-12-28.md)). This is a sheet for a person to fill in. It is not a test of the manuscript and gives no verdict. It holds places and counts only. Drawn by `src/eyecheck_sample.py` in this repository.*

## Why

Our paragraph-ends result ([PARAEND-RESULT.md](PARAEND-RESULT.md)) trusts where the typed copy says a paragraph ends. Only the photographs can show whether that is right.

```
   xxxxxxxxxxxxxxxxxxxxxxxx   <- line 1, a full line
   xxxxxxxxxxxxxxxxxxxxxxxx   <- line 2
   xxxxxxxxxx                 <- line 3: the paragraph ends here
   Xxxxxxxxxxxxxxxxxxxxxxxx   <- line 4: a new one starts (big or fancy first letter, or a gap above)
```

## Part 1: 15 pages, marked without looking at the typed copy

Do this part first. Open the photograph. Count the lines of the main text from the top (leave out labels and writing in rings). Write down the number of each line where a paragraph ends.

Please do not open `results/eyecheck/typed_answers.csv` until you have finished: it holds what the typed copy says.

| Page | Photograph | Lines where a paragraph ends | Not sure |
|---|---|---|---|
| f58r | [open](https://www.jasondavies.com/voynich/f57v_f58r/) | | |
| f106r | [open](https://www.jasondavies.com/voynich/f105v_f106r/) | | |
| f114r | [open](https://www.jasondavies.com/voynich/f114r/) | | |
| f113v | [open](https://www.jasondavies.com/voynich/f113v/) | | |
| f116r | [open](https://www.jasondavies.com/voynich/f116r/) | | |
| f32v | [open](https://www.jasondavies.com/voynich/f32v/) | | |
| f9v | [open](https://www.jasondavies.com/voynich/f9v/) | | |
| f27r | [open](https://www.jasondavies.com/voynich/f27r/) | | |
| f48v | [open](https://www.jasondavies.com/voynich/f48v_f49r/) | | |
| f5r | [open](https://www.jasondavies.com/voynich/f5r/) | | |
| f75v | [open](https://www.jasondavies.com/voynich/f75v/) | | |
| f86v5 | [open](https://www.jasondavies.com/voynich/f86v5_f86v3/) | | |
| f102v2 | [open](https://www.jasondavies.com/voynich/f102v2/) | | |
| f76v | [open](https://www.jasondavies.com/voynich/f76v_f77r/) | | |
| f80r | [open](https://www.jasondavies.com/voynich/f80r/) | | |

Some fold-out or facing pages open as one wide picture: use only the page named.

## Part 2: the 11 one-word last lines

Is each one the real last line of a paragraph, or a title, a label or a stray word? Where does it sit: left, centre or right?

| Page | At about text line | Of | Typed copy calls it | Photograph | By eye |
|---|---|---|---|---|---|
| f1r | 5 | 24 | title | [open](https://www.jasondavies.com/voynich/f1r/) | |
| f1r | 24 | 24 | title | [open](https://www.jasondavies.com/voynich/f1r/) | |
| f8r | 11 | 18 | title | [open](https://www.jasondavies.com/voynich/f8r/) | |
| f8v | 11 | 17 | ordinary | [open](https://www.jasondavies.com/voynich/f8v/) | |
| f27r | 13 | 13 | centred | [open](https://www.jasondavies.com/voynich/f27r/) | |
| f37v | 13 | 23 | ordinary | [open](https://www.jasondavies.com/voynich/f37v/) | |
| f67r2 | 11 | 35 | free-floating | [open](https://www.jasondavies.com/voynich/f67r1_f67r2/) | |
| f67r2 | 32 | 35 | free-floating | [open](https://www.jasondavies.com/voynich/f67r1_f67r2/) | |
| f75r | 53 | 53 | free-floating | [open](https://www.jasondavies.com/voynich/f75r/) | |
| f85r2 | 5 | 22 | free-floating | [open](https://www.jasondavies.com/voynich/f85r2_f86v4_f86v6/) | |
| f114r | 3 | 45 | ordinary | [open](https://www.jasondavies.com/voynich/f114r/) | |

## What would change our mind, fixed before anyone looks

- Part 1: if the eye finds more than 1 in 10 paragraph ends that the typed copy lacks, or the typed copy has more than 1 in 10 that the eye does not see, the paragraph-ends numbers are not safe and the result goes back to "cannot tell".
- Part 1: if the ends the typed copy missed are mostly after full lines, the shortage of full last lines may be the typist's doing.
- Part 2: titles and stray words are taken out of the count. That can only make true one-word endings rarer than 11 of 667.

Nothing here has been checked by a person yet.
