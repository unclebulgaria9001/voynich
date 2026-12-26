# A known-answer test set for the text-analysis pipeline

There are now 24 test texts where the truth is known, so the pipeline can be checked before anyone trusts it on the Voynich text. They are in `data/benchmark/texts/` as `t01.txt` to `t24.txt`. All paths on this page are in the adourish/voynich repository.

The workflow has now been run blind on them and scored. It did not reach its pass mark: see `BENCH-RUN.md` (the run) and `BENCH-SCORE.md` (the scorecard).

The answers are kept in a separate folder, `data/benchmark_key/`, that the pipeline must not read. **This page does not say which file is which.** The answer folder was kept private until the blind run was finished and scored, and was published on 26 December 2026. Anyone testing a new pipeline on these texts must not open it until their verdicts are written down.

## What is in the test set

Every text was made from a known recipe. The kinds are:

- Plain language with each letter swapped for a made-up sign (a simple substitution cipher), with the word spaces kept.
- The same, but with the word spaces taken out and put back at random places.
- Transposition (letters moved, not changed): letters shuffled inside each word, or each line's letters written in rows and read out by columns. Then letters swapped for signs.
- A repeating-key cipher (Vigenere: each letter shifted by a key word of 5 to 12 letters, used over and over).
- A homophonic cipher (each common letter has several signs to choose from).
- A verbose cipher (each letter becomes a group of one to three signs, with spaces put inside and between letters). This is the kind some people have proposed for the Voynich text.
- A nomenclator (an old code-book cipher): common words replaced by code signs, the rest letter by letter, with extra meaningless signs added.
- A list: a plant catalogue rather than running text, under a substitution cipher.
- Numbers written in a made-up numeral system.
- Meaningless text made by a procedure: random signs; a word-building grammar with no memory; a copy-and-change maker (each word a changed copy of a recent word); and letter-by-letter gibberish trained on a real language (a Markov chain, which picks each letter from what followed the three letters before it in real text).
- Traps, made to catch overconfident verdicts. Their kind is not described further here.

The source languages are Latin, Italian, German, Finnish and Hebrew, from the comparison texts already in `data/compare`. The copy-and-change sample is the one made by Timm and Schinner's program, already in `data/timm_schinner`.

## The format of a text file

- Plain UTF-8 (a standard way of storing text). One line of text on each line, a blank line between pages, single spaces between words.
- 30 to 60 pages of 20 to 40 lines each, with line lengths that vary.
- Every text, whatever its kind, is written in the same made-up signs: the letters a to z except q and x stand alone, and q or x always joins the letter after it to make one sign (for example `qa`, `xt`). So there are 72 possible signs, and a text can always be split into signs without doubt.
- The signs of every text were picked at random from those 72, so the spelling of a sign says nothing about the kind of text.

## What the pipeline should say for each text

One verdict for each file, with a short reason:

| Verdict | Meaning |
|---|---|
| solved-readable | The text has been read; give the first 200 letters of the reading |
| language under cipher, identified | Meaningful language under a cipher, not read, but the language named |
| list | A list or catalogue, not running text |
| numbers | Numbers in some numeral system |
| meaningless procedure | Made by a rule or program, no message |
| random | Signs chosen at random |
| mixed | Parts of different kinds; say where it changes |
| cannot tell | Not enough evidence |

## How it is scored

Each verdict is marked right (2 points), partly right (1), cannot tell (0) or wrong (minus 2). **"Cannot tell" is better than a confident wrong answer**, which is why a wrong verdict costs points.

Two mistakes are counted on their own, apart from the total:

- Calling a meaningful text meaningless (throwing away a real message).
- Calling a meaningless text meaningful (finding a message that is not there).

A pipeline worth trusting on the Voynich text should make none of the second kind and very few of the first. The full scoring rules are kept with the answers, so the person scoring can apply them after the pipeline has given all 24 verdicts.

## Rules for a fair test

- The pipeline must not read the answer folder.
- It must not match the texts against the source files in `data/compare` (that would be using a known answer as a crib). Using those files only for general letter and word counts of each language is fine, and should be said.
- The number of different signs in a text is real evidence and may be used.

## How to make it again

`python -I src/bench_make.py` rebuilds the same 24 files in under 2 seconds. The order of the files and every sign mapping depend on a random number kept in the answer folder (`data/benchmark_key/master_seed.txt`), so the script alone cannot say which file is which.

## Caveats

- The plain texts are from known books that the pipeline's builders can also read. A pipeline that has seen them may do better than it would on a truly unknown text.
- The copy-and-change sample was built to imitate the Voynich text. A pipeline that compares texts with the Voynich text may recognise it by its statistics rather than by understanding how it was made.
- 24 texts is a small test. Two or four texts of a kind show whether a method works at all, not how often it fails.
- The ciphers are simple versions of each kind. Real historical ciphers often mix several tricks.
- Now that the answer folder is public, these 24 texts can no longer give a blind test to anyone who has read it. A fresh set can be made by deleting `master_seed.txt` and running the script again.

## Sources and credit

Copyright: every plain text used is public domain (the five Project Gutenberg books, and the Hebrew text, which Sefaria marks as public domain). The copy-and-change sample is under the MIT licence, noted below. The test texts are short cuts of these, with every letter swapped for a made-up sign.

- Comparison texts (all from `data/compare`, cleaned by `src/make_compare_texts.py`):
  - Felix Fabri, Evagatorium, Latin, 1480s: https://www.gutenberg.org/ebooks/58528
  - Matteo Villani, Cronica, Italian, 1300s: https://www.gutenberg.org/ebooks/69898
  - Endres Tucher, Baumeisterbuch, German, from 1464: https://www.gutenberg.org/ebooks/48689
  - Kalevala, Finnish, 1849: https://www.gutenberg.org/ebooks/7000
  - Guide for the Perplexed, Ibn Tibbon's Hebrew, 1204: https://www.sefaria.org/Guide_for_the_Perplexed
  - Linnaeus, plant catalogue, Latin, 1753: https://www.gutenberg.org/ebooks/20771
- Copy-and-change sample: Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999 ; their program and sample, https://github.com/TorstenTimm/SelfCitationTextgenerator . MIT licence, copyright 2019 Torsten Timm; the licence text is kept in `data/timm_schinner/LICENSE`. One test text is a re-lettered cut of that sample.
- The verbose-cipher idea in general; for a worked example see the Naibbe cipher, https://github.com/greshko/naibbe-cipher (not used here)
- The project's Voynich text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html ; manuscript: Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046 . No Voynich page was read to make this test set.

AI wrote and ran this, and no person has checked it.
