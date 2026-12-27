# Could each Voynich word stand for one dictionary word?

Follow-up, 26 December 2026. Exploratory. No word was given a meaning, and no decoding was tried. Only the first
("explore") half of the open leaves was used; the second half and the held-back leaves were never loaded.

*Added 27 December 2026:* the 132% here and the 1.45 in [FAVOURITES.md](FAVOURITES.md) count different pairs. This page also counts
the last word of a line with the first word of the next. FAVOURITES.md counts inside a line only.

## The answer

Mostly "cannot tell", with one clear warning sign in Currier B.

If each distinct Voynich word stood for exactly one word of a real language (a one-to-one word code), any count
that only looks at which words are the same, and in what order, would come out the same as in the plain text. We
measured 14 such counts. On 13 of the 14, the book sits inside the range of five real texts (Latin, Italian,
German, Hebrew, Finnish), in Currier B and in Currier A.

The one count that fails is a word repeating the word just before it. Real texts avoid this: they do it 2% to 73% as
often as chance would give. **Currier B does it more often than chance (132%)**, and that holds in both
transliterations and with uncertain spaces joined. Currier A does it at about chance (82%), just above the highest
real text, Finnish verse (63% in the A-sized stretch, 73% in the B-sized one), so for A it is a weak sign at most.

But these counts are not sharp. The published copy-and-change generator of Timm and Schinner, which has no message,
also passes 12 of the 14. So passing says little. Failing the repeat count says more, because no real text came
near Currier B on it.

| Question | Answer |
|---|---|
| Can a one-to-one word code of ordinary prose give Currier B? | Probably not, on the repeat count alone. Everything else fits. |
| Can it give Currier A? | Cannot tell. |
| Can a many-to-one code (several Voynich spellings for one dictionary word) give it? | It does not help. Merging words can never lower the repeat count, and most merges push other counts out of the language range. |
| One-to-many (one Voynich word for different dictionary words in different places)? | Cannot be tested this way. It could explain the repeats, but then the text would not decide its own reading. |

## What "relabelling-proof" means here

A one-to-one word code changes what each word looks like, not which words are the same. So the share of words used
once, how fast new words keep appearing, how often a word comes back in the same line, and how well one word
predicts the next, are all untouched by the code. We can compare the book with real texts on these counts without
decoding anything.

A many-to-one code, where several Voynich words are spelling variants of one dictionary word, is the same as merging
those Voynich words into one family before counting. So we merged words in several set ways and counted again.

## How it was done

- Text: paragraph lines only, Currier B (36 pages, 1,012 lines, 9,416 words, 2,597 distinct) and Currier A (44
  pages, 633 lines, 4,919 words, 1,857 distinct) kept apart. Main transliteration, uncertain spaces split as in our
  other tests.
- Real texts: the five prose texts and the 1753 plant catalogue in `data/compare`, cut to the same number of words
  and poured into the book's own line lengths. Two stretches of each prose text were used (the first, then the next),
  so the "language range" is the lowest to highest of 10 rows. The catalogue is reported apart, as a list.
- Shuffles: counts marked "against a shuffle" are divided by the same count after the words are shuffled inside
  their page (20 shuffles). Neighbour information is corrected by subtracting what shuffled pairs give.
- Script `src/wordcode_run.py`; results in `results/wordcode_explore_B.json` and `results/wordcode_explore_A.json`.
  A second look at the repeat count is `src/wordcode_check.py`, results in `results/wordcode_check_explore.json`.
  All these paths are in this repository.

## Step 1: the book against real texts

"Inside" means between the lowest and highest of the 10 prose rows.

| Count | Range, B | Book B | Range, A | Book A |
|---|---|---|---|---|
| Share of distinct words used once | 0.52 to 0.73 | 0.68 inside | 0.51 to 0.74 | 0.72 inside |
| Vocabulary growth (fitted power) | 0.62 to 0.91 | 0.76 inside | 0.60 to 0.97 | 0.75 inside |
| Word repeats the word before (share) | 0.000 to 0.002 | **0.009 outside** | 0.000 to 0.003 | 0.007 outside |
| Same, as a share of chance (not in the 14) | 0.03 to 0.73 | 1.32 outside | 0.02 to 0.63 | 0.82 outside |
| Same word earlier in the line, against a shuffle | 0.64 to 2.10 | 1.45 inside | 0.73 to 1.59 | 1.20 inside |
| Same word in the line above, against a shuffle | 1.12 to 2.04 | 1.20 inside | 1.07 to 1.43 | 1.09 inside |
| Same word in the last 20 words, against a shuffle | 1.05 to 1.75 | 1.20 inside | 1.00 to 1.32 | 1.09 inside |
| Neighbour information inside a line (bits) | 0.058 to 1.10 | 0.12 inside, low end | 0.026 to 0.94 | 0.056 inside, low end |
| Neighbour information across a line break (bits) | 0.004 to 0.42 | 0.009 inside, see below | -0.008 to 0.30 | -0.005 inside, see below |
| Across-the-break information as a share of inside-a-line | 0.07 to 0.38 | 0.07 inside, see below | -0.33 to 0.35 | -0.08 inside, see below |
| Spread over pages (1 = even, lower = bunched) | 0.78 to 0.96 | 0.87 inside | 0.79 to 0.97 | 0.89 inside |
| Text covered by the top 10 words | 0.07 to 0.25 | 0.15 inside | 0.07 to 0.26 | 0.16 inside |
| Text covered by the top 50 words | 0.16 to 0.53 | 0.38 inside | 0.16 to 0.54 | 0.35 inside |
| Text covered by the top 200 words | 0.30 to 0.78 | 0.61 inside | 0.32 to 0.80 | 0.57 inside |
| Rank-frequency slope | -1.00 to -0.60 | -0.89 inside | -0.99 to -0.56 | -0.83 inside |

Two things to read with care.

The range is wide. The five texts are very different (German has about 1,300 distinct words in 9,416, Finnish
about 4,500), so almost anything in between passes.

The line-break counts pass only because of one Latin stretch. The book shows no detectable information across a
line break (B: 1.3 shuffle spreads above zero; A: below zero). The second Latin stretch shows none either, which
stretches the range down to the book. Leave that one stretch out and the book falls outside on both line-break
counts, in A and in B, and in A also on information inside a line. This agrees with [LINEBREAK.md](LINEBREAK.md): the
word-level tie stops at the line end in the book, not in wrapped prose. At this sample size it is borderline here.

### The repeat count, checked a second way

| Version | Repeats, B | Against chance, B | Repeats, A | Against chance, A |
|---|---|---|---|---|
| Main transliteration, uncertain spaces split | 82 | 1.32 (higher than 99.5% of 1,000 shuffles) | 33 | 0.83 (higher than 16%) |
| Same, uncertain spaces joined | 75 | 1.48 (99.9%) | 28 | 0.85 (19%) |
| Second transliteration (IT) | 83 | 1.36 (99.7%) | 37 | 0.92 (34%) |

Real prose at the same size: 2 to 23 repeats in B-sized stretches, 0.03 to 0.73 of chance. So in B the book repeats
more than chance, where every real text repeats less. In A the book sits at chance, a little above the highest real
text. That repeated words in a row are common in this script has been noticed by others before; we have not traced
who measured it first.

## Step 2: merging words into families (many-to-one)

A merge can never lower the repeat count: two neighbours that were the same word stay the same family. So no
many-to-one reading can mend the one count that fails. The question left is whether merging keeps the rest inside.

| Merge | Distinct words left, B | Inside, B (of 14) | Distinct words left, A | Inside, A |
|---|---|---|---|---|
| None | 2,597 | 13 | 1,857 | 13 |
| (a) The four known two-way spelling choices folded (`-ain`/`-aiin`, one e/two e, k/t, ch/sh) | 2,079 | 11 | 1,568 | 13 |
| (b) Words one sign apart joined into families, all words | 362 | 1 | 300 | 6 |
| (b) Same, only pairs where both are seen 5 or more times | 2,295 | 5 | 1,688 | 6 |
| (c) First sign stripped (q, o, y, d, s, k, t, p, f) | 2,005 | 10 | 1,474 | 12 |
| (c) Common ending stripped (-aiin, -ain, -dy, -ol, -or, -al, -ar, -y) | 1,741 | 9 | 1,301 | 9 |
| (c) Both stripped | 1,326 | 8 | 1,021 | 7 |
| (a) then (c), both stripped | 1,093 | 7 | 874 | 7 |

What moves and what does not:

- No merge moves any count into the range. The repeat count stays outside every time.
- The counts that move out first are the top-word coverage (the top 10 and top 50 words cover too much text), the
  rank-frequency slope (too steep), and words coming back from the line above. Merging makes the text too repetitive.
- Joining words one sign apart is far too strong: in B it chains 2,597 words into 362 families and wrecks nearly
  every count. It does the same to plain Latin (see the controls), so this says more about the method than the book.
- The gentlest merges, (a) and the first-sign strip, keep most counts inside, especially in A.

### (d) How far can merging go?

A greedy search tried, at each step, every merge rule of a simple kind: one sign turned into another everywhere,
one sign dropped everywhere, a first or last sign dropped, the four spelling choices folded, or a first sign or
ending stripped. With up to 20 steps, it took the rule that left the fewest distinct words while keeping the total
distance from the language range within half a range-width of where it started.

| Text | Distinct words, start | After the search | Inside at the end |
|---|---|---|---|
| Book B | 2,597 | 1,492 (16 rules) | 11 of 14 |
| Book A | 1,857 | 1,149 (13 rules) | 12 of 14 |
| Timm-Schinner sample (no message, Currier B layout) | 2,050 | 1,432 | 12 of 14 |
| Latin with every word shuffled (Currier B layout) | 3,848 | 2,181 | 8 of 14 |

The book's vocabulary can shrink by about 40% before the counts start to leave the language range. It did not
shrink to a few hundred words: every route we tried toward that pushes the top-word coverage and the slope far out. No first rule
brought the book meaningfully closer to language (B: distance 2.91 at best to 2.81; A: no change), because the one
failing count cannot move.

The no-message generator shrinks just as far, so this search does not tell language from no language either.

## Step 3: one-to-many cannot be tested this way

If one Voynich word could stand for different dictionary words in different places, then "which words are the same"
is no longer kept by the code, and none of these counts says anything. This is the one reading that could explain
the repeats (a repeated pair could stand for two different words).

The cost is high. The text would not decide its own reading: a reader would need something outside the page (a key
for each place, or knowing the subject already) to choose the right word each time. Most of what makes a word code
a code would be gone.

## Step 4: controls

| Control | What it shows | Result |
|---|---|---|
| (i) Latin, every word swapped one-to-one for a made-up word | The counts really are untouched by a one-to-one code | Every count exactly the same (largest change 0.0), in A and B |
| (ii) Latin, each word given 2 to 5 random spellings (the word itself plus one-letter changes) | Many-to-one in reverse moves the counts | B: 4 counts leave the range (words used once, growth, neighbour information, line-break share); A: 2 leave |
| (ii) The same, merged back with the true key | Undoing it restores language | All 14 back inside, exactly as before |
| (ii) The same, merged blind by "one sign apart" | Can the blunt merge find it? | No: 5 inside in B, 7 to 9 in A. The same merge on plain Latin also wrecks it (5 inside in B) |
| (ii) Latin with three planted two-way spelling choices (u/U, i/I, e/E, flipped at random each time a word is written) | Can the greedy search find real spelling variants? | Yes: it picked exactly the three planted rules, in three steps, and every count came back inside |
| (iii) Timm-Schinner copy-and-change sample | A text with no message | 12 of 14 inside in both A and B (fails the repeat count and one other) |
| (iii) Latin with every word shuffled | A text with no word order | 7 (B) and 8 (A) of 14 inside: it fails repeats, line-above, last-20, neighbour information and spread |

So the counts do see word order (shuffled Latin fails), and the greedy search can find real spelling rules when they
are there. But a text made by copying and changing nearby words passes almost as well as real language.

## Step 5: what is left standing

- A one-to-one word code of ordinary prose in a language like our five: unlikely for Currier B, because real prose
  avoids saying the same word twice in a row and Currier B does not. Cannot tell for Currier A.
- A many-to-one code: no better. Merging cannot fix the repeats and mostly makes the rest worse. Gentle merging (the
  four spelling choices, a stripped first sign) is harmless but does not help.
- What could still fit: a text type that repeats words in a row at about chance (the Finnish verse came nearest, at
  63% to 73% of chance); a language that writes doubled words as two words; Voynich "words" that are not words but
  parts of words, so that a dictionary entry covers more than one of them; or a one-to-many code.
- A list: these counts cannot rule out a list in general. The 1753 catalogue is far from the book, but it fails the
  other way: it is much more formulaic (strong neighbour information, almost no repeats). A plain list of names with
  little order between entries would have weak neighbour information, like the book. But such a list would also
  avoid repeating an entry twice in a row (the catalogue does it at 1% of chance), so the repeat count in B argues
  against a plain list too. [LISTS.md](LISTS.md) has the direct list tests.

## What this does not show

- It does not show that the text is a code, or that it is not. Passing a count says little, because a text with no
  message passes almost as many.
- It does not test a one-to-many code, a language that writes doubled words apart, or "words" that are parts of
  words.
- It is first half only. The second half was not used, so none of this counts as "ruled out" by the project's rule.

## Caveats

- The real texts are few (five languages, two stretches each) and very different, so the range is wide and a pass is
  weak. One odd Latin stretch decides the line-break counts.
- The samples are small (9,416 and 4,919 words). Neighbour information is hard to measure on so few pairs,
  especially across line breaks (about 1,000 pairs in B, 600 in A).
- Real texts were poured into the book's line lengths, which cuts their sentences at arbitrary points. That is the
  same for all of them, but it is not how a scribe would write a line.
- The word breaks in the transliteration are partly uncertain. Joining uncertain spaces did not change the repeat
  result.
- "Inside the range" is a description, not a test with an error rate. We made 28 book-against-range checks, 196 more
  after merges, 4 greedy searches plus 1 control search, and 6 shuffle tests of the repeat count (1,000 shuffles
  each): about 230 checks in all. Nothing was corrected for the number of checks.
- The greedy search used a small, fixed set of rule types and a set tolerance. A cleverer search might shrink the
  vocabulary further, but it still could not lower the repeat count.
- The Timm-Schinner sample was poured into the book's lines, which breaks its own lines.
- Hebrew is written without vowels, which makes more words look alike; it was kept as it was.
- The Currier B results file labels the search budget as 10 merge rules. That label is left over from an earlier
  run; the script used 20, and the searches went up to 19 steps.

## Sources and credit

- Typed text of the manuscript: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html (the
  second check also used the IT transliteration from the same page).
- The manuscript: Beinecke MS 408, Yale University Library, https://collections.library.yale.edu/catalog/2002046
- Comparison texts (as listed in SOURCES.md): Felix Fabri, https://www.gutenberg.org/ebooks/58528 ; Matteo Villani,
  https://www.gutenberg.org/ebooks/69898 ; Endres Tucher, https://www.gutenberg.org/ebooks/48689 ; Kalevala,
  https://www.gutenberg.org/ebooks/7000 ; Linnaeus, https://www.gutenberg.org/ebooks/20771 ; Guide for the
  Perplexed in Ibn Tibbon's Hebrew, https://www.sefaria.org/Guide_for_the_Perplexed
- The copy-and-change sample: made with the program of Timm and Schinner, https://github.com/TorstenTimm/SelfCitationTextgenerator
  (MIT licence), described in Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999
- The four spelling choices come from our own [PAGETAIL.md](PAGETAIL.md); the line-break finding from
  [LINEBREAK.md](LINEBREAK.md). Nothing was downloaded for this follow-up.

AI wrote and ran this, and no person has checked it.
