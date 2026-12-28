# Which kinds of text repeat the word just before as the book does?

26 December 2026. Exploratory, first ("explore") half of the open pages only, Currier B layout. Run once, by the plan
in [NEIGHREP-PLAN.md](NEIGHREP-PLAN.md), fixed beforehand in `results\neighrep_plan.json`. The second half and the
held-back leaves were not used. No decoding was tried and no word was given a meaning.

## The answer

*Note, 28 December 2026: the 1.45 below did not hold on fresh pages (0.81, range 0.51 to 1.23; [HELDBACK-RESULT.md](HELDBACK-RESULT.md)). So this result no longer counts for or against any idea.*

Verdict: **nothing** (first half only). None of the 64 kinds of text tried (each kind in each language counts once)
gives both of the book's numbers at once.

The two numbers are simple. The first is how often a word is the same as the word just before it on the same line:
in the book, about 1 time in 100 (81 of 8,404 neighbouring pairs, 0.0096). The second is how many times more often
that happens than in a shuffle of the same words on each page: in the book, 1.45 times.

The ratio is the hard one. Kinds made from real-language prose (plain, ciphered, coded or shortened) sit between
about 0.03 and 0.8, because languages avoid saying a word twice. Chant with refrains, Finnish verse, numbers and
made-up syllable texts sit at about 1, like a shuffle; letter-chain gibberish sits between. Only the project's own
two line-makers go above 1, and they overshoot (2.2 and 2.4) with too few repeats.

The raw rate is easier to reach, but only in a way that does not help. The 10 cells that reach it (for example two-letter abbreviation,
numbers in a made-up base, chant texts with refrains, the copy-and-change sample) do it only by using a few short
units very often. Their shuffles then repeat just as much, so their ratio stays at or below 1.

- Match both numbers: none.
- Match one number: 10 cells match the raw rate only, and 3 match the near-repeat rate (neighbours one sign apart)
  only. No cell matches the ratio alone.
- Match neither: the other 51 cells, including all plain prose, the verbose ciphers that keep or cut plaintext
  syllables, the one-to-one code book, letter-chain gibberish, the list and the recipes.

One planted check, not one of the kinds being judged, did land inside on both numbers: Latin prose with a word
written twice at random, about 1 time in 100 (ratio 1.28, raw rate 0.0099). It still misses the near-repeat rate
(0.003 against the book's 0.041). The same doubling in German, Italian and Hebrew misses the ratio (0.86 to 2.34),
because how much doubling raises the ratio depends on how lopsided a language's pages already are.

What that suggests, carefully: to get both numbers, a text would need a small habit of repeating the word just
written, on pages whose word use is about as lopsided as the book's. This is a description of what would be needed,
not a finding about the scribe or about how the book was made.

The planted checks all came out as expected, so the method is trusted (details below).

## What to do with this

- Do not read this as "the book is not a cipher" or "the book is a copying process". It only says that none of
  these kinds, made this way, gives this one feature. "Nothing here" does not mean no such kind exists.

## The book's targets (first half only)

| Measure | Book | Range that counts as "matches" |
|---|---|---|
| Ratio to the page shuffle | 1.45 | 1.14 to 1.74 |
| Raw repeat rate (exact repeat of the word just before, in a line) | 0.0096 (81 in 8,404 pairs) | 0.0071 to 0.0122 |
| Near-repeat rate (neighbour one sign apart) | 0.041 | 0.036 to 0.047 |

The range is the middle 95% of 2,000 resamples of the book's 36 first-half pages, fixed before any comparison text
was made. The measures and the shuffle are copied from `src\favourites_run.py` and reproduce FAVOURITES.md exactly.

## Results by kind (first half layout only)

Each value is the median over 10 seeded samples (3 for each saved line-maker). Where a kind was made from several
languages, the range runs across the language medians. "Inside on" lists the measures inside the book's range and
in how many languages.

| Kind and variant | Made from | Ratio | Raw rate | Near-repeat rate | Matches both? |
|---|---|---|---|---|---|
| **Book, Currier B** | | **1.45** | **0.0096** | **0.041** | |
| 1. Plain prose | 4 languages | 0.03 to 0.11 | 0.0003 to 0.0010 | 0.003 to 0.009 | no |
| 2. Letter swap (check) | Latin | 0.11 | 0.0008 | 0.003 | no |
| 3. Verbose cipher, word breaks at syllables | 3 languages | 0.20 to 0.25 | 0.0016 to 0.0030 | 0.006 to 0.049 | no |
| 3. Verbose cipher, a break every letter | 4 languages | 0.35 to 0.58 | 0.026 to 0.044 | 0.29 to 0.43 | no |
| 3. Verbose cipher, a break every 2 letters | 4 languages | 0.17 to 0.75 | 0.0020 to 0.0051 | 0.024 to 0.061 | no (near: 1 of 4) |
| 3. Verbose cipher, a break every 3 letters | 4 languages | 0.17 to 0.36 | 0.0003 to 0.0010 | 0.003 to 0.007 | no |
| 4. Code book, 300 commonest words each get a code word | 4 languages | 0.03 to 0.11 | 0.0003 to 0.0010 | 0.000 to 0.001 | no |
| 4. Code book, 100 commonest words share 10 code words | 4 languages | 0.60 to 0.81 | 0.012 to 0.034 | 0.000 to 0.001 | no (raw: 1 of 4) |
| 5. Abbreviation, first 2 letters | 4 languages | 0.32 to 0.75 | 0.0076 to 0.0118 | 0.13 to 0.16 | no (raw: 4 of 4) |
| 5. Abbreviation, first 3 letters | 4 languages | 0.12 to 0.27 | 0.0014 to 0.0027 | 0.019 to 0.024 | no |
| 5. Abbreviation, Latin endings cut | Latin | 0.11 | 0.0010 | 0.005 | no |
| 6. Plant list (1753 catalogue) | Latin | 0.02 | 0.0002 | 0.025 | no |
| 6. Recipes (about 1390) | English | 0.01 | 0.0004 | 0.009 | no |
| 7. Numbers, additive numerals (like Roman) | made | 1.00 | 0.035 | 0.13 | no |
| 7. Numbers, base 20, one made-up sign per digit | made | 0.96 | 0.0117 | 0.145 | no (raw) |
| 7. Numbers, base 20, a sign group per digit | made | 0.99 | 0.0112 | 0.074 | no (raw) |
| 7. Star table, slow body | made | 0.51 | 0.017 | 0.125 | no |
| 7. Star table, fast body | made | 0.84 | 0.017 | 0.126 | no |
| 8. Prose, words doubled 1 time in 200 (check) | 4 languages | 0.41 to 1.07 | 0.0046 to 0.0060 | 0.003 to 0.009 | no |
| 8. Prose, words doubled 1 time in 100 (check) | 4 languages | 0.86 to 2.34 | 0.0099 to 0.0113 | 0.003 to 0.009 | Latin only (raw: 4 of 4; ratio: 1 of 4) |
| 9. Copy-and-change sample (published 2019) | saved | 0.94 | 0.0092 | 0.062 | no (raw) |
| 9. Line-maker 2 | 3 saved seeds | 2.15 | 0.0062 | 0.041 | no (near) |
| 9. Line-maker 5 | 3 saved seeds | 2.42 | 0.0069 | 0.026 | no |
| 10. Letter-chain gibberish, order 2 | 4 languages | 0.77 to 0.95 | 0.0012 to 0.0065 | 0.009 to 0.035 | no |
| 10. Letter-chain gibberish, order 3 | 4 languages | 0.22 to 0.78 | 0.0017 to 0.0049 | 0.004 to 0.016 | no |
| 10. Letter-chain gibberish, order 4 | 4 languages | 0.08 to 0.49 | 0.0008 to 0.0030 | 0.003 to 0.012 | no |
| 11. Word-shuffled prose (check) | 4 languages | 0.99 to 1.05 | 0.0026 to 0.0109 | 0.005 to 0.026 | no |
| 12. Gregorian chant texts (Latin words), all | chant | 0.80 | 0.0051 | 0.031 | no |
| 12. Chant texts with refrains (Kyries, psalms, responsories, varia) | chant | 1.02 | 0.0092 | 0.006 | no (raw) |
| 12. Finnish verse (Kalevala) | Finnish | 1.07 | 0.0026 | 0.002 | no |
| 13. Syllable chant, 8 syllables | made | 0.96 | 0.027 | 0.039 | no (near) |
| 13. Syllable chant, 16 syllables | made | 1.02 | 0.016 | 0.034 | no |
| 13. Syllable chant, 32 syllables | made | 1.00 | 0.0106 | 0.028 | no (raw) |

(Check rows are planted checks; they are shown but are not part of the verdict.)

What the table shows:

- The ratio is the hard number. Apart from the two line-makers (which overshoot), the highest medians among the
  kinds judged are about 1.0 (numbers, chant with refrains, syllable chant, Finnish verse). These texts have no habit
  about order, so they sit at their shuffle, as word-shuffled prose does. The real-language kinds sit well below 1, because languages avoid saying a word twice.
- The raw rate can be reached in many ways: any text that uses a few short units very often (two-letter stumps,
  number signs, a small code-word stock, a small syllable stock) repeats its neighbour about 1 time in 100 just by
  chance.
- The book is unusual because it has both: pages no more lopsided than prose (its shuffle rate is 0.0066), and a
  third more neighbour repeats than that.
- Near repeats: the book's 4 in 100 is far above prose (under 1 in 100) and far below texts built from tiny units.
  Only verbose Latin with a break every 2 letters, line-maker 2 and the 8-syllable chant land inside.
- Of all 626 single samples in the judged kinds, 1 landed inside the book's range on both numbers (one chant sample
  with refrains, ratio 1.15, raw rate 0.0102). Its kind's median ratio was 1.02.

## Planted checks (all passed)

| Check | Expected | Outcome |
|---|---|---|
| P1, letter swap of Latin | Raw and near rates identical to plain Latin; ratio within 0.1 | Identical in all 10 samples; ratio differs by 0.0006 |
| P2, words doubled at 1 in 200 and 1 in 100 | Raw rate rises by between half and one and a half times the rate; ratio higher than plain in 9 of 10 or more | Rise 0.0041 to 0.0051 at 1 in 200, and 0.0095 to 0.0105 at 1 in 100; ratio higher in 10 of 10, every language |
| P3, word-shuffled prose | Median ratio between 0.8 and 1.2 | 0.99 to 1.05 |

So the measure finds a planted doubling habit, stays at 1 when order is removed, and does not change under a letter
swap.

## Counting the tests

- 64 cells judged against the book, 3 measures each: 192 tests. 13 planted-check cells besides.
- 13 of the 192 tests landed inside the book's range (10 raw rate, 3 near rate, 0 ratio).
- 179 tests "differ from the book" at the plain 5% level. After the Holm correction (a standard way of allowing for
  many tests), none do. That is a weakness of the plan, not a sign of matching: with 2,000 resamples the smallest
  possible p-value is about 0.001, and Holm over 192 tests cannot go below about 0.19. Most kinds sit far outside the
  range (for example ratios of 0.03 to 0.8 against a range starting at 1.14), so I'm fairly sure the "no" answers are
  real. The rule in the plan (median inside the 95% range) is what the verdict uses.
- By chance alone: if every kind truly matched the book, about 10 of the 192 tests (5%) would still fall outside the
  range. Going the other way, about 1 single sample in 626 fell inside on both numbers, so a lucky match of a whole
  kind's median is unlikely at this sample size, though I can't give an exact figure.

## What this does and does not mean

- It does not mean the book is any of these kinds. A match would only have said that this one feature does not rule
  a kind out. Here, nothing matched.
- It does say the kinds tried here, as made here, cannot give this feature: plain prose in four languages, simple
  substitution, verbose ciphers with word breaks every 1 to 3 letters or at syllables, one-to-one and many-to-one code
  books, heavy abbreviation, the list and recipes on disk, made-up numerals and tables, letter-chain gibberish,
  Gregorian chant words, Finnish verse, and made-up syllable chant.
- The one way found to get both numbers is a small habit of repeating the word just written, on top of text whose
  pages are about as lopsided as the book's. That fits the earlier lean towards a process that copies nearby words
  (FAVOURITES.md), but it does not show one, and it still fails the near-repeat rate. A writer's habit of doubling
  words in a real text, or a copying process, could both do it. This describes what would be needed; it is not a
  finding about the scribe.
- No word was read and no meaning is claimed.

## Caveats

- **First half only.** The second half was not used (it has been used 11 times already). Every result is exploratory.
- The made texts are one way each of making a kind. Other verbose-cipher keys, code-book sizes or abbreviation rules
  could give other numbers. In particular a many-to-one code book with a different size, or a verbose cipher with
  more than one spelling per letter, was not tried.
- Samples from one text overlap. The copy-and-change sample, the recipes and the catalogue are only a little larger
  than the book's size, so their 10 windows share most words. The line-makers have only 3 saved seeds each.
- The chant rows use the Latin words of the chants, not the music. The "refrains" pool (831 chants, 31,637 words) was
  picked by GregoBase's office-part labels; I'm not sure every piece in the "varia" group has a refrain.
- The syllable rule for the verbose cipher is a simple vowel rule, not a proper syllable splitter. Hebrew had no
  syllable variant.
- Near repeats count one character as one sign in the made texts and EVA signs (the standard Voynich alphabet) in the book, the copy-and-change
  sample and the makers. These are different alphabets, so the near rate is less comparable than the other two.
- The work was done in nine short runs: one for the book's own targets, then the 77 cells in eight runs (six groups,
  two of them split in two) to keep each run to about three minutes or less. The cells, seeds and samples were not
  changed between runs.
- The Holm correction could not bite: with 2,000 resamples and 192 tests no corrected value can go below about 0.19.
  This is a weakness of the plan (see above).
- Only 1 of the 626 single samples in the judged kinds landed inside the book's range on both numbers (one chant
  sample with refrains).
- Matching or not matching this one feature does not prove what the book is. And "nothing here" does not mean that
  no kind of text could give both numbers; only these kinds, made this way, were tried.

## Files

All in this repository.

- `NEIGHREP-PLAN.md`, `results\neighrep_plan.json`: the plan, written before any comparison text was made.
- `src\neighrep_common.py`: the measures (copied from `src\favourites_run.py`) and the text makers.
- `src\neighrep_book.py`, `results\neighrep_book.json`: the book's targets and the 2,000 page resamples.
- `src\neighrep_run.py`: the 77 cells; `results\neighrep_a.json`, `neighrep_b1.json`, `neighrep_b2.json`,
  `neighrep_c.json`, `neighrep_d.json`, `neighrep_e1.json`, `neighrep_e2.json`, `neighrep_f.json`: every sample.
- `src\neighrep_report.py`, `results\neighrep_summary.json`: the table, the checks, the counts and the p-values.

## Line for the tests ledger

Added to `TESTS-LEDGER.md`, section D:

`| 48 | NEIGHREP.md | 26 Dec | Which kinds of text give both the book's neighbour-repeat ratio (1.45) and its raw rate (about 1 in 100)? | 192 (64 cells x 3 measures) + 13 planted-check cells (NEIGHREP.md "Counting the tests") | Yes (NEIGHREP-PLAN.md, results\neighrep_plan.json) | First half only | Holm reported (none pass; 2,000 resamples cannot go below about 0.19); verdict uses a pre-set 95% range | 0 of 64 cells match both; 13 of 192 tests inside the range; 3 of 3 planted checks pass | Nothing: no kind tried gives both numbers; only planted word doubling in Latin did | Exploratory only |`

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke Rare Book and Manuscript Library, MS 408, https://collections.library.yale.edu/catalog/2002046
- Copy-and-change sample: Timm and Schinner (2019), "A possible generating algorithm of the Voynich manuscript",
  Cryptologia, https://doi.org/10.1080/01611194.2019.1596999 ; sample text from
  https://github.com/TorstenTimm/SelfCitationTextgenerator (MIT licence).
- Comparison texts (already on disk): Felix Fabri, https://www.gutenberg.org/ebooks/58528 ; Matteo Villani,
  https://www.gutenberg.org/ebooks/69898 ; Endres Tucher, https://www.gutenberg.org/ebooks/48689 ; the Guide for the
  Perplexed in Ibn Tibbon's Hebrew, https://www.sefaria.org/Guide_for_the_Perplexed ; Kalevala,
  https://www.gutenberg.org/ebooks/7000 ; Linnaeus, Species Plantarum, https://www.gutenberg.org/ebooks/20771 ;
  The Forme of Cury, https://www.gutenberg.org/ebooks/8102 . Details in [SOURCES.md](SOURCES.md).
- Chant texts: the GregoBase Corpus v0.4 (CC0), https://github.com/bacor/gregobasecorpus ; GregoBase,
  https://gregobase.selapa.net/ (already on disk, see `data\music\README.md`).
- Holm (1979), "A simple sequentially rejective multiple test procedure", Scandinavian Journal of Statistics,
  https://www.jstor.org/stable/4615733
- The measures and the line-makers: [FAVOURITES.md](FAVOURITES.md), [LINEMAKER5.md](LINEMAKER5.md); the number
  texts: [NUMBERS.md](NUMBERS.md) (`src\numbers_make.py`); the verbose-cipher key: `src\controls.py`; the chant
  result this follows up: [MUSIC.md](MUSIC.md); the ledger rules: [TESTS-LEDGER.md](TESTS-LEDGER.md).

AI wrote and ran this, and no person has checked it.
