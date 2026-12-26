# Notes for the known-answer test set (answer side)

Keep this folder away from the pipeline. Made by `src/bench_make.py` (run: `python -I src/bench_make.py`, under
2 seconds). The order of the files and every sign mapping come from `master_seed.txt` here; delete that file only
if you want a fresh, different test set.

## Which file is which

| File | Recipe | Method | Language | Right answer |
|---|---|---|---|---|
| t01.txt | C1 | transposition then simple substitution | Italian | language-under-cipher-not-solved-but-identified |
| t02.txt | H1 | list (Linnaeus 1753 plant catalogue), simple substitution | Latin | list |
| t03.txt | K1 | trap | Finnish | language-under-cipher-not-solved-but-identified |
| t04.txt | A2 | simple substitution, word spaces kept | Hebrew | solved-readable |
| t05.txt | D1 | repeating-key (Vigenere) cipher then re-lettering | Finnish | language-under-cipher-not-solved-but-identified |
| t06.txt | J4 | meaningless text from a procedure | German | meaningless-procedure |
| t07.txt | C2 | transposition then simple substitution | Latin | language-under-cipher-not-solved-but-identified |
| t08.txt | H2 | list (Linnaeus 1753 plant catalogue), simple substitution | Latin | list |
| t09.txt | A1 | simple substitution, word spaces kept | Latin | solved-readable |
| t10.txt | B1 | simple substitution, word spaces removed and re-cut at random | German | solved-readable |
| t11.txt | K2 | trap | Hebrew | mixed |
| t12.txt | D2 | repeating-key (Vigenere) cipher then re-lettering | Hebrew | language-under-cipher-not-solved-but-identified |
| t13.txt | G2 | nomenclator: 60 commonest words -> two-sign code words, rest substituted, null signs added | Latin | language-under-cipher-not-solved-but-identified |
| t14.txt | B2 | simple substitution, word spaces removed and re-cut at random | Finnish | solved-readable |
| t15.txt | J1 | meaningless text from a procedure | - | random |
| t16.txt | F2 | verbose cipher: each letter -> one of two groups of 1-3 signs, spaces inside and between letters | Italian | language-under-cipher-not-solved-but-identified |
| t17.txt | E2 | homophonic substitution | German | language-under-cipher-not-solved-but-identified |
| t18.txt | E1 | homophonic substitution | Italian | language-under-cipher-not-solved-but-identified |
| t19.txt | G1 | nomenclator: 60 commonest words -> two-sign code words, rest substituted, null signs added | German | language-under-cipher-not-solved-but-identified |
| t20.txt | I1 | numbers in a made-up numeral system | - | numbers |
| t21.txt | J3 | meaningless text from a procedure | - | meaningless-procedure |
| t22.txt | F1 | verbose cipher: each letter -> one of two groups of 1-3 signs, spaces inside and between letters | Latin | language-under-cipher-not-solved-but-identified |
| t23.txt | I2 | numbers in a made-up numeral system | - | numbers |
| t24.txt | J2 | meaningless text from a procedure | - | meaningless-procedure |

For the Markov text the language is the one it was trained on; the text itself has no meaning. Full details
(mappings, keys, seeds, first 200 letters of plain text) are in `key.json`; sizes are in `bench_make.log`.

## Checks run

- Decoded the simple-substitution texts (A1, A2, B1, H1) and the two Vigenere texts with the keys in `key.json`:
  the first 150 letters match `plain_first_200` in all six.
- Every text has 30 to 60 pages and 20 to 40 lines a page (the Timm-Schinner page cut was fixed so its last page is
  not short).
- Running the script twice gives the same files (the master seed is reused).

## What a pipeline could use to cheat, and what was done

| Possible leak | What was done |
|---|---|
| File names or order | Names are only t01-t24, in an order shuffled by the master seed, which lives only in this folder |
| File dates | All 24 files get the same modified time (1 January 2026) |
| The script `src/bench_make.py` | It holds the recipes but not the master seed, so it cannot say which file is which or rebuild the mappings. It does show the list of recipes (how many of each kind), which allows some guessing by elimination |
| Sign spellings | Every text draws its signs from the same pool of 72 (24 letters plus 48 two-letter signs starting q or x), at random, so the spelling of signs says nothing about the kind |
| File size, page count, line width | Drawn at random for every text (30-60 pages, 20-40 lines, line width varied), not tied to the kind |
| Number of distinct signs | Not hidden, on purpose: it is real evidence (homophonic ~65, verbose 16, Roman-like numbers 7, Hebrew 27, Finnish 19). A pipeline should use it |
| Known source texts | The plain texts come from `data/compare`, which the pipeline can read. Matching word patterns against those files would "solve" the A, B, H texts without analysis. Not preventable here; `scoring.md` forbids it. A stricter test would use texts the pipeline has never seen |
| The Timm-Schinner text | Its signs are re-lettered, but its statistics are Voynich-like (it was built to imitate the Voynich text), so a pipeline that compares texts with the Voynich text may recognise it by that. Fair, but worth knowing |
| The half-and-half trap | Both halves use the same sign mapping and the second half grows from the first half's last words, so sign inventory does not change at the join |

## What was left out

The brief asked for three traps but also for at most 24 texts with at least two per kind (A to I) and four
meaningless kinds (J); 2 x 9 + 4 + 3 = 25. The third trap (two languages on alternating pages under one mapping)
was left out to keep to 24. It can be added as one more recipe.

The project's own line makers (`src/line_make*.py`) were not used: they learn from Voynich pages and need fitted
settings. The copy-and-change kind is covered by the Timm-Schinner sample and by the second half of the
half-and-half trap.
