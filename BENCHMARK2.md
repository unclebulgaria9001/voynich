# A second known-answer test set for the text-analysis pipeline

There are 39 new test texts where the truth is known, so the workflow can be tested again after its fixes. They are in `data/benchmark2/texts/`, named `u01.txt` to `u96.txt` (39 files; the numbers have gaps). All paths on this page are in this repository.

Update, 26 December 2026: the blind run is over, so the answer folder is now published. The fixed workflow got 14 of 39 right (21 of 78 points) and failed the pass mark; see [BENCH2-SCORE.md](BENCH2-SCORE.md). This set can no longer give a blind test.

The first test set (`BENCHMARK.md`) can no longer give a blind test, because its answers are public. This set was made fresh, from different books, and its answers are sealed.

**This page does not say which file is which, which books were used, or which languages.** The answers are in a separate folder, `data/benchmark2_key/`, which the person or pipeline being tested must not open until all 39 verdicts are written down and handed in.

## What is in the test set

Every text was made from a known recipe. The kinds are the same as in the first set, made with new settings:

- Plain language with each letter swapped for a made-up sign (a simple substitution cipher), with the word spaces kept.
- The same, but with the word spaces taken out and put back at random places.
- Transposition (letters moved, not changed) inside words, then letters swapped for signs.
- A repeating-key cipher (Vigenere: each letter shifted by a key used over and over). The key length is not given.
- A homophonic cipher (each common letter has several signs to choose from).
- A verbose cipher (each letter becomes a group of signs, with spaces put in at random).
- A code book (nomenclator): common words replaced by code words, the rest letter by letter, sometimes with meaningless extra signs.
- A list or catalogue rather than running text.
- Numbers written in a made-up numeral system.
- Meaningless text made by a procedure, of several kinds, including a copy-and-change maker in the style of Timm and Schinner, letter-by-letter gibberish trained on a real language, and word-building grammars.
- Random signs.
- Traps, made to catch overconfident verdicts. They are not described further here.

The number of texts of each kind is not given, and it is not the same for every kind.

The languages are not given either. Do not assume they are the five of the first set. None of the books is in `data/compare` or `data/lists_raw`.

## The format of a text file

- Plain UTF-8 (a standard way of storing text). One line of text on each line, a blank line between pages, single spaces between words.
- The length, the number of pages, the lines on a page and the line width all differ from text to text, and were drawn at random, not by kind. Some texts are short (about 2,000 words), some long (nearly 20,000).
- Every text is written in the same made-up signs as the first set: the letters a to z except q and x stand alone, and q or x always joins the letter after it to make one sign (for example `qa`, `xt`). So there are 72 possible signs, and a text can always be split into signs without doubt.
- Each text has its own random choice of signs from those 72, so the spelling of a sign says nothing about the kind of text.
- File names, the order the files were written in, and the file dates were all set at random or made the same, so they say nothing about the kind of text. Do not use them as evidence.

## What to say for each text

One verdict for each file, with a short reason:

| Verdict | Meaning |
|---|---|
| solved-readable | The text has been read; give the first 200 letters of the reading, from the start of the file |
| language under cipher, identified | Meaningful language under a cipher, not read, but the language named |
| plain language, no cipher | A plain text written in an unknown alphabet (one sign for each letter); name the language, and give a reading if you have one |
| list | A list or catalogue, not running text |
| numbers | Numbers in some numeral system |
| meaningless procedure | Made by a rule or program, no message |
| random | Signs chosen at random |
| mixed | Parts of different kinds, or in different languages; say where it changes and what each part is |
| cannot tell | Not enough evidence |

Naming the language: name it if you can. If you can only tell its family (for example Romance, Germanic, Slavic or Semitic), name the family; that is given full credit wherever a language is asked for.

If a reading only works after leaving some signs out, say which signs, and give the 200 letters with them left out.

## How answers must be handed in

One JSON file (a standard text format for data), holding a list with one entry for each of the 39 files:

```json
[
  {
    "file": "u01.txt",
    "verdict": "solved-readable",
    "language": "the language, or its family, or null",
    "method": "the kind of cipher or maker you think it is, or null",
    "confidence": "low, medium or high",
    "first_200": "the first 200 letters of your reading, or null",
    "notes": "optional: where a mixed text changes, signs left out, anything else"
  }
]
```

Rules for `first_200`:

- It must be the reading of the start of the file: page 1, line 1, first sign. **A reading that starts on a later page is not counted as a reading**, even if it is right. (This is how three correct readings lost their marks in the first run.) If your workflow holds pages back for checking, it must still decode the whole file once the key is found and give the reading from the very start.
- Give plain letters. Word spaces, capital letters and accents are ignored when it is compared.
- Give the full 200 letters, not fewer.

Hand the file in, unchanged, before anyone opens the answer folder.

## How it is scored

Each verdict is marked right (2 points), partly right (1), cannot tell (0) or wrong (minus 2), as in the first set. **"Cannot tell" is better than a confident wrong answer.** A reading counts only if its 200 letters match the true start of the file, with at most 1 wrong letter in 20.

Two mistakes are counted on their own, apart from the total:

- Calling a meaningful text meaningless (throwing away a real message).
- Calling a meaningless text meaningful (finding a message that is not there).

The pass mark was fixed before any run, scaled from the first set's (20 of 24, which is five in six). To pass, all three of these must hold:

1. At least 33 of the 39 texts marked right.
2. No meaningless text called meaningful.
3. At most one meaningful text called meaningless.

The full scoring rules, text by text, are kept with the answers.

## Rules for a fair test

- Do not open `data/benchmark2_key/`, and do not open `src/bench2_make.py`, which holds the recipes. Both may be read after the verdicts are handed in.
- Do not try to find the source books (for example by searching book collections for the words you read). That would use a known answer as a crib. General word lists, letter counts and dictionaries of any language are fine; say which ones you used.
- Do not use file names, file dates, file sizes or the order of the files as evidence.
- The number of different signs in a text is real evidence and may be used.
- No verdict may be changed after it is written down. If you revise one, keep the first verdict in the file as well, marked as the first.
- Keep a short log of what was run on each text, so a reviewer can check the run stayed blind.

## How it was made

`src/bench2_make.py` builds all 39 files in a few seconds. It needs the sealed answer folder, which holds the recipe list, the book list, the downloaded books and the random seed, so the script alone cannot say which file is which or rebuild the texts. Every text was decoded again from the file on disk with its key, to check that the key's answer, including its first 200 letters, matches the start of the file. All 39 passed.

## Caveats

- 39 texts is still a small test. Two or three texts of a kind show whether a method works at all, not how often it fails.
- The plain texts are from published books that the builders of a pipeline may have read.
- The ciphers are simple versions of each kind. Real historical ciphers often mix several tricks.
- One of the meaningless kinds was built to imitate the Voynich text, so a pipeline that compares texts with the Voynich text may recognise it by its statistics rather than by understanding how it was made.
- Once the answer folder is opened, this set can no longer give a blind test to anyone who has read it.

## Sources and credit

- Plain texts: 19 public-domain books from Project Gutenberg, https://www.gutenberg.org , downloaded on 26 December 2026. The Project Gutenberg licence header and footer were cut off when the texts were made; the downloaded files, with their licence text kept, are in `data/benchmark2_key/raw/`. The line ranges used are in `data/benchmark2_key/books.json`, and the exact download links, sizes and SHA-256 checks (a fingerprint of each file) are in `data/benchmark2_key/bench2_make.log`. Thanks to Project Gutenberg and its volunteers. The books:
  - C. Iuli Caesaris De Bello Gallico, I-IV (Latin), https://www.gutenberg.org/ebooks/218
  - Apicii librorum X qui dicuntur De re coquinaria quae extant (Latin), https://www.gutenberg.org/ebooks/16439
  - Confessiones (Augustine) (Latin), https://www.gutenberg.org/ebooks/33849
  - Meditationes de prima philosophia (Descartes) (Latin), https://www.gutenberg.org/ebooks/23306
  - Prodromus Florae Norfolkicae (Endlicher, 1833), a plant catalogue (Latin), https://www.gutenberg.org/ebooks/41255
  - La Divina Commedia di Dante: Complete (Italian), https://www.gutenberg.org/ebooks/1000
  - Orlando Furioso (Ariosto) (Italian), https://www.gutenberg.org/ebooks/3747
  - La mandragola - La Clizia - Belfagor (Machiavelli) (Italian), https://www.gutenberg.org/ebooks/56498
  - Il libro della cucina del sec. XIV (Italian), https://www.gutenberg.org/ebooks/33954
  - Don Quijote (Cervantes), part 1 (Spanish), https://www.gutenberg.org/ebooks/2000
  - Vida de Lazarillo de Tormes (Spanish), https://www.gutenberg.org/ebooks/320
  - Discours de la methode and the Meditations in French (Descartes, Cousin edition) (French), https://www.gutenberg.org/ebooks/13846
  - Fables de La Fontaine (French), https://www.gutenberg.org/ebooks/56327
  - Der abenteuerliche Simplicissimus (Grimmelshausen) (German), https://www.gutenberg.org/ebooks/55171
  - Faust: Der Tragoedie erster Teil (Goethe) (German), https://www.gutenberg.org/ebooks/2229
  - Die Leiden des jungen Werther, Band 1 (Goethe) (German), https://www.gutenberg.org/ebooks/2407
  - Verhaal van het vergaan van het jacht de Sperwer (Hamel's journal, 1668) (Dutch), https://www.gutenberg.org/ebooks/11467
  - Woordenlijst voor de spelling der Nederlandsche Taal (a spelling word list) (Dutch), https://www.gutenberg.org/ebooks/22722
  - Tzel ha-Olam (Hebrew, printed Amsterdam 1733) (Hebrew), https://www.gutenberg.org/ebooks/61024
- Copy-and-change maker: after Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999 . Their program is at https://github.com/TorstenTimm/SelfCitationTextgenerator (MIT licence, copyright 2019 Torsten Timm; the licence text is in `data/timm_schinner/LICENSE`). Their program was not run; this set uses a Python re-make of the idea, with some settings taken from their configuration file in `data/timm_schinner/`.
- The first test set and its lessons: `BENCHMARK.md`, `BENCH-RUN.md` and `BENCH-SCORE.md` in this project.
- The project's Voynich text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html ; manuscript: Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046 . No Voynich page was read to make this test set.

AI wrote and ran this, and no person has checked it.
