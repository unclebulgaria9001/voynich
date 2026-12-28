# Eye check: do the paragraph ends in the typed copy match the photographs?

*28 December 2026. A sheet for a person to fill in. It is not a test and gives no verdict. It lists places and counts only. The rows were drawn at random by `src/eyecheck_sample.py` in this repository (fixed seed), and the full sheet with blank answer columns is `results/eyecheck/sheet.csv`.*

## Why

Our paragraph-ends result ([PARAEND-RESULT.md](PARAEND-RESULT.md)) trusts where the typed copy says a paragraph ends. Only the photographs can show whether that is right. Three doubts to check:

1. Is each marked paragraph end really an end?
2. Are the one-word last lines real last lines, or titles and labels?
3. Did the typist miss breaks that fall after a full line?

```
 what to look at
 
   xxxxxxxxxxxxxxxxxxxxxxxx   <- a full line
   xxxxxxxxxxxxxxxxxxxxxxxx
   xxxxxxxxxx                 <- 1. the last line: how many words? left, centre or right?
                              <- 2. a gap, or a big first letter on the next line = a real end
   Xxxxxxxxxxxxxxxxxxxxxxxx
```

## How

Open the photograph link. Count text lines from the top of the main text to find the line (labels and rings do not count; the number may be off by one or two). The viewer is by Jason Davies (https://www.jasondavies.com/voynich/); some fold-out leaves open as one wide picture.

## Part A: 40 paragraph ends drawn at random

For each: does the paragraph really end there (yes / no / not sure), and how many words are on its last line?

| Row | Page | Paragraph ends at about line | Lines in the paragraph | Words on last line (typed copy) | Photograph |
|---|---|---|---|---|---|
| 1 | f114v | 10 | 3 | 7 | [open](https://www.jasondavies.com/voynich/f114v/) |
| 2 | f113v | 41 | 4 | 7 | [open](https://www.jasondavies.com/voynich/f113v/) |
| 3 | f66r | 69 | 3 | 9 | [open](https://www.jasondavies.com/voynich/f66r/) |
| 4 | fRos | 145 | 4 | 2 | [open](https://www.jasondavies.com/voynich/Ros/) |
| 5 | f49r | 3 | 3 | 6 | [open](https://www.jasondavies.com/voynich/f48v_f49r/) |
| 6 | f113v | 37 | 2 | 8 | [open](https://www.jasondavies.com/voynich/f113v/) |
| 7 | f103v | 42 | 4 | 6 | [open](https://www.jasondavies.com/voynich/f103v/) |
| 8 | f49v | 26 | 13 | 7 | [open](https://www.jasondavies.com/voynich/f49v/) |
| 9 | f113r | 7 | 4 | 8 | [open](https://www.jasondavies.com/voynich/f113r/) |
| 10 | f107v | 10 | 3 | 7 | [open](https://www.jasondavies.com/voynich/f107v/) |
| 11 | f33v | 11 | 5 | 4 | [open](https://www.jasondavies.com/voynich/f33v/) |
| 12 | f115v | 28 | 5 | 8 | [open](https://www.jasondavies.com/voynich/f115v/) |
| 13 | f8r | 13 | 5 | 1 | [open](https://www.jasondavies.com/voynich/f8r/) |
| 14 | f106r | 14 | 2 | 8 | [open](https://www.jasondavies.com/voynich/f105v_f106r/) |
| 15 | f104v | 18 | 4 | 7 | [open](https://www.jasondavies.com/voynich/f104v/) |
| 16 | f46r | 15 | 2 | 4 | [open](https://www.jasondavies.com/voynich/f46r/) |
| 17 | f107v | 40 | 4 | 6 | [open](https://www.jasondavies.com/voynich/f107v/) |
| 18 | f16r | 4 | 4 | 2 | [open](https://www.jasondavies.com/voynich/f16r/) |
| 19 | f114r | 38 | 4 | 9 | [open](https://www.jasondavies.com/voynich/f114r/) |
| 20 | f21r | 12 | 5 | 8 | [open](https://www.jasondavies.com/voynich/f21r/) |
| 21 | f112r | 10 | 10 | 5 | [open](https://www.jasondavies.com/voynich/f112r/) |
| 22 | f86v3 | 8 | 8 | 4 | [open](https://www.jasondavies.com/voynich/f86v5_f86v3/) |
| 23 | f115v | 33 | 3 | 5 | [open](https://www.jasondavies.com/voynich/f115v/) |
| 24 | f103r | 54 | 3 | 5 | [open](https://www.jasondavies.com/voynich/f103r/) |
| 25 | f114r | 34 | 3 | 8 | [open](https://www.jasondavies.com/voynich/f114r/) |
| 26 | f47r | 5 | 5 | 3 | [open](https://www.jasondavies.com/voynich/f47r/) |
| 27 | f114r | 31 | 4 | 7 | [open](https://www.jasondavies.com/voynich/f114r/) |
| 28 | f87v | 9 | 9 | 3 | [open](https://www.jasondavies.com/voynich/f87v/) |
| 29 | f99v | 13 | 4 | 5 | [open](https://www.jasondavies.com/voynich/f99v/) |
| 30 | f79r | 6 | 6 | 9 | [open](https://www.jasondavies.com/voynich/f79r/) |
| 31 | f106v | 17 | 3 | 5 | [open](https://www.jasondavies.com/voynich/f106v/) |
| 32 | f107v | 24 | 2 | 5 | [open](https://www.jasondavies.com/voynich/f107v/) |
| 33 | f24v | 5 | 5 | 4 | [open](https://www.jasondavies.com/voynich/f24v/) |
| 34 | f113r | 21 | 2 | 10 | [open](https://www.jasondavies.com/voynich/f113r/) |
| 35 | f21r | 7 | 4 | 6 | [open](https://www.jasondavies.com/voynich/f21r/) |
| 36 | f85r1 | 25 | 3 | 5 | [open](https://www.jasondavies.com/voynich/f85r1/) |
| 37 | f111v | 36 | 3 | 10 | [open](https://www.jasondavies.com/voynich/f111v/) |
| 38 | f103r | 23 | 3 | 5 | [open](https://www.jasondavies.com/voynich/f103r/) |
| 39 | f89v2 | 22 | 4 | 14 | [open](https://www.jasondavies.com/voynich/f89v2/) |
| 40 | f106r | 7 | 4 | 7 | [open](https://www.jasondavies.com/voynich/f105v_f106r/) |

## Part B: the other one-word last lines

For each: is it a real last line of a paragraph, or does it look like a title, a label or a stray word? Where does it sit (left / centre / right)?

| Row | Page | Paragraph ends at about line | Lines in the paragraph | Words on last line (typed copy) | Photograph |
|---|---|---|---|---|---|
| 41 | f1r | 6 | 6 | 1 | [open](https://www.jasondavies.com/voynich/f1r/) |
| 42 | f1r | 28 | 7 | 1 | [open](https://www.jasondavies.com/voynich/f1r/) |
| 43 | f8v | 11 | 11 | 1 | [open](https://www.jasondavies.com/voynich/f8v/) |
| 44 | f27r | 13 | 7 | 1 | [open](https://www.jasondavies.com/voynich/f27r/) |
| 45 | f37v | 13 | 6 | 1 | [open](https://www.jasondavies.com/voynich/f37v/) |
| 46 | f67r2 | 25 | 3 | 1 | [open](https://www.jasondavies.com/voynich/f67r1_f67r2/) |
| 47 | f67r2 | 51 | 4 | 1 | [open](https://www.jasondavies.com/voynich/f67r1_f67r2/) |
| 48 | f75r | 53 | 7 | 1 | [open](https://www.jasondavies.com/voynich/f75r/) |
| 49 | f85r2 | 6 | 5 | 1 | [open](https://www.jasondavies.com/voynich/f85r2_f86v4_f86v6/) |
| 50 | f114r | 3 | 3 | 1 | [open](https://www.jasondavies.com/voynich/f114r/) |

## Part C: 20 long paragraphs drawn at random

For each: between the start and end lines, is there a break the typed copy missed (a full line followed by a line with a large or fancy first letter, or a gap)? If so, at about which line?

| Row | Page | Starts at about line | Ends at about line | Lines | Photograph |
|---|---|---|---|---|---|
| 51 | f93r | 1 | 32 | 32 | [open](https://www.jasondavies.com/voynich/f93r/) |
| 52 | f21v | 1 | 8 | 8 | [open](https://www.jasondavies.com/voynich/f21v/) |
| 53 | f93v | 1 | 10 | 10 | [open](https://www.jasondavies.com/voynich/f93v/) |
| 54 | f24r | 1 | 20 | 20 | [open](https://www.jasondavies.com/voynich/f24r/) |
| 55 | f53v | 1 | 13 | 13 | [open](https://www.jasondavies.com/voynich/f53v/) |
| 56 | f77r | 9 | 24 | 16 | [open](https://www.jasondavies.com/voynich/f76v_f77r/) |
| 57 | f35v | 1 | 21 | 21 | [open](https://www.jasondavies.com/voynich/f35v/) |
| 58 | f83v | 11 | 20 | 10 | [open](https://www.jasondavies.com/voynich/f83v/) |
| 59 | f81v | 10 | 27 | 18 | [open](https://www.jasondavies.com/voynich/f81v/) |
| 60 | f116r | 18 | 30 | 13 | [open](https://www.jasondavies.com/voynich/f116r/) |
| 61 | f78r | 3 | 27 | 25 | [open](https://www.jasondavies.com/voynich/f78r/) |
| 62 | f42v | 9 | 16 | 8 | [open](https://www.jasondavies.com/voynich/f42v/) |
| 63 | f83v | 1 | 8 | 8 | [open](https://www.jasondavies.com/voynich/f83v/) |
| 64 | f86v6 | 1 | 12 | 12 | [open](https://www.jasondavies.com/voynich/f85r2_f86v4_f86v6/) |
| 65 | f56v | 7 | 16 | 10 | [open](https://www.jasondavies.com/voynich/f56v/) |
| 66 | f76v | 1 | 9 | 9 | [open](https://www.jasondavies.com/voynich/f76v_f77r/) |
| 67 | f30v | 1 | 11 | 11 | [open](https://www.jasondavies.com/voynich/f30v/) |
| 68 | f75v | 1 | 17 | 11 | [open](https://www.jasondavies.com/voynich/f75v/) |
| 69 | f42r | 16 | 23 | 8 | [open](https://www.jasondavies.com/voynich/f42r/) |
| 70 | f37v | 14 | 23 | 10 | [open](https://www.jasondavies.com/voynich/f37v/) |

## What the answers would mean

- Many "no" in part A: the paragraph marks are shaky and the paragraph-ends numbers need redoing.
- Part B mostly titles or centred words: true one-word endings are even rarer than 11 of 667.
- Several missed breaks in part C: the shortage of full last lines may be the typist's doing, not the writer's.

Nothing here has been checked by a person yet.
