# Notes for the second known-answer test set (answer side, sealed)

Keep this folder away from the pipeline and from whoever runs it. Made on 26 December 2026 by `src/bench2_make.py`:

    python -I -X utf8 src/bench2_make.py data/benchmark2_key

It takes about 5 seconds and one small Python process. Running it again gives the same files, byte for byte (checked twice with sha256, under different Python hash seeds). The order, the file names, every sign mapping, every length and page shape come from `master_seed.txt` in this folder. Delete that file only to make a different set.

## What is in this folder

| File | What it is |
|---|---|
| `plan.json` | The recipe list (39 recipes): which kinds, how many of each, which book each uses |
| `books.json` | The 19 source books: Gutenberg number, title, language, family, the line ranges used and the cleaning options |
| `raw/` | The 19 books as downloaded (untrusted input, read only as data by the script) |
| `master_seed.txt` | The master seed |
| `key.json` | The full answer for each file: recipe, method, language and family, source books, every key and mapping, right answer, partly-right rule, `plain_first_200`, page and sign counts, and both check results |
| `files.md` | The same in a short table (also copied at the end of this page) |
| `bench2_make.log` | Sizes, the result of the checks, and the download record (URL, date, size, SHA-256) |
| `scoring.md` | How to score, with the pass mark fixed in advance |

## Counts

39 texts. By kind: simple substitution 2, spaces re-cut 2, letters moved inside words 2, repeating key 3, homophonic 2, verbose 3, code book 3, list 2, numbers 2, random 2, meaningless by procedure 6 (two Timm-Schinner style copy-and-change, two letter-chain, one word-slot grammar, one word-chain grammar), traps 10 (two each: words shuffled, half real and half made-up, bilingual, nulls, plain text in a made-up alphabet).

The brief said "about 30" but also "at least two of each kind, three for code book, verbose and repeating key", with five trap kinds. Two of every trap kind as well comes to 39. I kept the two per kind rather than the round number.

Languages behind the meaningful texts: Latin, Italian, Spanish, French, German, Dutch and Hebrew (seven). Families: Italic (Latin and the Romance languages), Germanic, Semitic. The letter-chain texts are trained on a Hebrew and a French book; they mean nothing.

## Source books

All from Project Gutenberg, downloaded on 26 December 2026 as plain UTF-8 text, from `https://www.gutenberg.org/cache/epub/<n>/pg<n>.txt`. All are public domain in the USA (Gutenberg's own marking), and all are old works (the newest is a 19th-century edition of older texts). None is in `data/compare` or `data/lists_raw`, and none was a source of the first set. Sizes and SHA-256 hashes are in `bench2_make.log`. 19 files, about 11.6 MB in all.

| Key | Gutenberg | Language | Title | Used for |
|---|---|---|---|---|
| caesar | 218 | Latin | C. Iuli Caesaris De Bello Gallico, I-IV | A1, K5 (Latin half) |
| apicius | 16439 | Latin | Apicii De re coquinaria (Teubner 1922) | G1 |
| confessiones | 33849 | Latin | Augustine, Confessiones (Oxford 1838) | C2, K8 |
| meditationes | 23306 | Latin | Descartes, Meditationes de prima philosophia | E1 |
| prodromus | 41255 | Latin | Endlicher, Prodromus Florae Norfolkicae (1833), a plant catalogue | H1 |
| dante | 1000 | Italian | La Divina Commedia | F1, K9 |
| orlando | 3747 | Italian | Ariosto, Orlando Furioso | D3, K5 (Italian half) |
| machiavelli | 56498 | Italian | Machiavelli, La mandragola, La Clizia, Belfagor | C1 |
| cucina | 33954 | Italian | Il libro della cucina del sec. XIV | G2 |
| quijote | 2000 | Spanish | Cervantes, Don Quijote (part 1 used) | D1, G3, K3 |
| lazarillo | 320 | Spanish | Lazarillo de Tormes | A2, K7 |
| discours | 13846 | French | Descartes, Discours de la methode and the Meditations in French | B2, K6 (French half) |
| fontaine | 56327 | French | Fables de La Fontaine | F3, J4 (letter chain) |
| simplicissimus | 55171 | German | Grimmelshausen, Der abenteuerliche Simplicissimus | D2, K4, K10 |
| faust | 2229 | German | Goethe, Faust I | F2 |
| werther | 2407 | German | Goethe, Werther, Band 1 | B1, K2 |
| hamel | 11467 | Dutch | Hamel's journal of the Sperwer (1668; Hoetink edition) | E2, K6 (Dutch half) |
| woordenlijst | 22722 | Dutch | Woordenlijst voor de spelling der Nederlandsche Taal (a spelling word list) | H2 |
| tzel | 61024 | Hebrew | Tzel ha-Olam (Amsterdam 1733) | K1, J3 (letter chain) |

Different books for different texts where possible: 19 books for 31 texts that need one. Where a book serves two or three texts, each takes its own run of words that does not overlap the others (the script keeps a list of runs given out). Someone who reads one of those texts could still recognise the book in the other.

Downloaded but not used, and deleted: Gutenberg 47001 (Cicero, De Officiis) and 7402 (Sallust), because both are Latin with English translation or notes. Tried and not available as plain text: 20676 (Hebrew Genesis) and 20051 (Grimm, German); the server gave a "not found" page, which was deleted. Also deleted after a look: 45252 and 43740 (Hebrew), less clean than 61024. No other download was made.

### How the books were cleaned

Only the line ranges in `books.json` are used. That drops the Gutenberg header and licence and the editors' introductions, notes, indexes and tables. Inside those ranges the script drops all-capital heading lines, `[...]` notes (footnote marks, side notes), stage directions in brackets (for the plays), short speaker tags, the apparatus lines of the Apicius edition (indented lines) and its `+...+` markers. Then: lower case, accents removed (Unicode decomposition), ß as ss, æ as ae, œ as oe; for Hebrew the vowel points and cantillation marks are removed and final letter forms are kept as separate letters. Words are runs of letters only; digits and punctuation go (sentence ends are kept for K9 only).

What may be left: a few stray editors' abbreviations (for example manuscript sigla in Apicius), and old spellings as printed. These are real features of the books, not errors in the key: the key's letters are what was enciphered.

## Recipes, in short

- Every text uses the same pool of 72 signs as the first set (24 letters; `q` or `x` joined to the next letter), with its own random re-lettering.
- Simple substitution (A, H, and the traps): one sign per letter, word spaces kept.
- Spaces re-cut (B): word spaces removed, the letter stream cut again at lengths drawn from the same book's word lengths.
- Inside words (C): C1 shuffles each word's letters at random; C2 writes each word backwards. Then substitution.
- Repeating key (D): Vigenere over the book's own alphabet (letters in alphabetical order), key lengths 6, 9 and 13, counting letters only, word spaces kept; then re-lettering.
- Homophonic (E): about 64 signs shared out by letter frequency; E1 picks at random, E2 takes the signs in turn.
- Verbose (F): each letter becomes one of its 1, 2 or 3 groups of 1 to 3 signs, from 16, 12 and 20 signs. The groups are prefix-free (no group is the start of another), so the sign stream reads back one way only. Spaces fall between plain words, between letters and (F1, F3) inside a letter's group, at set rates. The plain run is about half the target length, because each plain word becomes about two written words; this keeps file sizes in the common range.
- Code book (G): the book's 60, 150 or 300 commonest words become code words of 2, 1-3 and 2 code signs; the rest is spelled letter by letter with other signs; G1 and G3 add null signs inside words and as whole words. In-code share of the words: 0.48, 0.69 and 0.71.
- Numbers (I): I1 additive alphabetic numerals (one sign each for 1-9, 10-90, 100-900, plus a thousands sign); I2 place-value base 10 (10 signs).
- Random (R): R1 26 signs with equal chances; R2 30 signs with unequal chances (weight 1/rank). Word lengths random.
- Timm-Schinner style (J1, J2): a Python re-make of the self-citation idea from Timm and Schinner 2019 (each word a changed copy of a word already on the page: often the word at the same place in a line above, or the last word; changed by swapping a glyph for a similar one, adding or dropping one at an end, or joining or splitting words). Their Java program is not in the repository and Java is not installed, so it was not run. J1 uses the glyphs, seed line and similar-glyph groups from their `conf.properties` (`data/timm_schinner/`), so its statistics may look Voynich-like; the seed line itself is not written out. J2 uses 18 made-up glyphs and random similarity groups.
- Letter chain (J3, J4): letter-by-letter Markov text of order 3 (Hebrew book) and order 4 (French book).
- Word grammar (J5, J6): J5 builds each word from 4 to 7 slots with no memory between words; J6 is a chain over a made-up 400-word lexicon in which each word has 3 to 10 favourite next words. J6 has real word-order structure and still means nothing: a hard case for any "word order matters" test.
- Traps: K1 and K2 shuffle the words inside each line and inside each page; K3 and K4 switch from real text to gibberish (copy-and-change seeded from real words of the book; a letter chain trained on the book) at a page drawn at random between a quarter and three quarters of the way through (pages 14 of 27 and 13 of 24); K5 alternates Latin and Italian by paragraph, K6 Dutch and French by page, one mapping for both; K7 and K8 add 4 or 6 null signs inside words (K8 also as whole words); K9 and K10 are plain text one sign per letter (K9 also gives sentence ends a sign of their own, written as a separate word).

## Checks run

1. Round trip, every text: the file was read back from disk, split into signs, and decoded with its key (letters, keys, homophones, verbose groups, code words with nulls removed, numerals back to values, gibberish back to its own symbols). The result was compared with the truth kept while the text was made. All 39 matched exactly (C1 is compared word by word as sorted letters, since its letter order is random on purpose).
2. First 200 letters, every text with a letter mapping (31 of 39; not the two numbers, two random and the two Timm-style and two grammar texts, which have no letters): the key's `plain_first_200` was compared with the decoded start of the file. All 31 matched. For C1 the check is word by word as sorted letters.
3. Same output on a second run (sha256 of all 39 texts and the key).

The results are in `bench2_make.log` and in each key entry (`check_round_trip`, `check_first_200`).

## Tells removed, and what is left

| Possible tell | What was done |
|---|---|
| File names and order | Names are `u` plus a two-digit number drawn at random from 01-99 (so the numbers have gaps), assigned by the master seed |
| Writing order and file dates | All 39 texts are made in memory, then written in one pass in a shuffled order, then all given the same file time (1 January 2026) |
| Length | Drawn from the seed for each text, apart from its kind: 40% short (2,000-4,000 words), 35% middle (4,000-9,000), 25% long (9,000-20,000); capped at half the book. Real lengths run from about 2,100 to 18,900 words |
| Pages and lines | Lines per page 8-44 and line width 24-80 signs drawn for each text, paragraph length too; pages run from 9 to 143 |
| Sign spellings | One pool, a fresh random re-lettering for each text |
| The recipe list | Kept in this folder (`plan.json`), not in the script, and so are the book list and line ranges. The script alone does not tell how many of each kind there are |
| The first 200 letters | Proved against the start of every file (check 2), so a reading from the start of a file can be scored fairly |

What is left, on purpose or not:

- The number of different signs is real evidence and is not hidden (homophonic about 67, verbose 12 to 20, numbers 10 and 28, code book 32 to 47).
- The three verbose texts have many pages (107 to 131), because their written words are short and many. Other texts also reach 80 to 143 pages, but a test-taker could notice the verbose ones sit near the top. File sizes of verbose texts are in the common range.
- Shared books: where one book gives two texts, a reader who recognises one may guess the other's language.
- J1 is built from glyphs taken from the Voynich-imitating generator's settings, so its statistics may resemble the Voynich text; a pipeline that compares texts with the Voynich text may recognise it by that.
- The test-taker knows the sign pool and the verdict list, as before.
- The source books are well known; a pipeline's builders may have read them.

## Which file is which

| File | Recipe | Method | Language | Family | Right answer | Pages | Words | Signs |
|---|---|---|---|---|---|---|---|---|
| u01.txt | K10 | trap: plain language in a made-up alphabet, no cipher | German | Germanic | solved-readable | 143 | 10732 | 26 |
| u02.txt | K2 | trap: real words in shuffled order | German | Germanic | language-under-cipher-not-solved-but-identified | 61 | 4942 | 26 |
| u07.txt | I2 | numbers in a made-up numeral system | - | - | numbers | 35 | 3731 | 10 |
| u08.txt | J6 | meaningless text from a procedure | - | - | meaningless-procedure | 35 | 5660 | 21 |
| u09.txt | K7 | trap: simple substitution with null signs | Spanish | Italic | solved-readable | 46 | 4479 | 28 |
| u13.txt | G2 | code book (nomenclator): common words -> code words, the rest letter by letter, sometimes null signs | Italian | Italic | language-under-cipher-not-solved-but-identified | 14 | 5228 | 32 |
| u14.txt | F3 | verbose cipher: each letter -> one of its groups of 1-3 signs, spaces put in at random | French | Italic | language-under-cipher-not-solved-but-identified | 131 | 6199 | 20 |
| u15.txt | C2 | transposition inside words, then simple substitution | Latin | Italic | language-under-cipher-not-solved-but-identified | 87 | 17876 | 24 |
| u21.txt | F1 | verbose cipher: each letter -> one of its groups of 1-3 signs, spaces put in at random | Italian | Italic | language-under-cipher-not-solved-but-identified | 107 | 5698 | 12 |
| u27.txt | E1 | homophonic substitution | Latin | Italic | language-under-cipher-not-solved-but-identified | 30 | 7492 | 67 |
| u28.txt | R2 | random signs | - | - | random | 13 | 3143 | 30 |
| u31.txt | R1 | random signs | - | - | random | 134 | 18864 | 26 |
| u35.txt | J3 | meaningless text from a procedure | Hebrew | Semitic | meaningless-procedure | 32 | 2994 | 27 |
| u37.txt | J5 | meaningless text from a procedure | - | - | meaningless-procedure | 51 | 8033 | 18 |
| u41.txt | K9 | trap: plain language in a made-up alphabet, no cipher | Italian | Italic | solved-readable | 15 | 3215 | 24 |
| u43.txt | B2 | simple substitution, word spaces removed and re-cut at random | French | Italic | solved-readable | 14 | 7042 | 24 |
| u44.txt | F2 | verbose cipher: each letter -> one of its groups of 1-3 signs, spaces put in at random | German | Germanic | language-under-cipher-not-solved-but-identified | 126 | 9412 | 16 |
| u47.txt | K1 | trap: real words in shuffled order | Hebrew | Semitic | language-under-cipher-not-solved-but-identified | 15 | 3373 | 27 |
| u49.txt | K3 | trap: half real, half made-up | Spanish | Italic | mixed | 27 | 6063 | 23 |
| u51.txt | K5 | trap: two languages alternating | Latin and Italian | Italic | mixed | 25 | 9440 | 22 |
| u52.txt | D3 | repeating-key (Vigenere) cipher, then re-lettering | Italian | Italic | language-under-cipher-not-solved-but-identified | 18 | 6531 | 22 |
| u54.txt | C1 | transposition inside words, then simple substitution | Italian | Italic | language-under-cipher-not-solved-but-identified | 102 | 13105 | 21 |
| u57.txt | J2 | meaningless text from a procedure | - | - | meaningless-procedure | 10 | 4767 | 18 |
| u61.txt | H2 | list or catalogue, simple substitution | Dutch | Germanic | list | 80 | 3295 | 26 |
| u63.txt | K6 | trap: two languages alternating | Dutch and French | Germanic and Italic | mixed | 9 | 3157 | 26 |
| u64.txt | D2 | repeating-key (Vigenere) cipher, then re-lettering | German | Germanic | language-under-cipher-not-solved-but-identified | 23 | 2070 | 26 |
| u68.txt | G3 | code book (nomenclator): common words -> code words, the rest letter by letter, sometimes null signs | Spanish | Italic | language-under-cipher-not-solved-but-identified | 26 | 2667 | 47 |
| u69.txt | I1 | numbers in a made-up numeral system | - | - | numbers | 12 | 5476 | 28 |
| u70.txt | B1 | simple substitution, word spaces removed and re-cut at random | German | Germanic | solved-readable | 29 | 8703 | 26 |
| u73.txt | K8 | trap: simple substitution with null signs | Latin | Italic | solved-readable | 63 | 8991 | 30 |
| u77.txt | A1 | simple substitution, word spaces kept | Latin | Italic | solved-readable | 86 | 6933 | 22 |
| u78.txt | J4 | meaningless text from a procedure | French | Italic | meaningless-procedure | 66 | 4565 | 24 |
| u83.txt | A2 | simple substitution, word spaces kept | Spanish | Italic | solved-readable | 41 | 10030 | 24 |
| u85.txt | D1 | repeating-key (Vigenere) cipher, then re-lettering | Spanish | Italic | language-under-cipher-not-solved-but-identified | 28 | 2879 | 25 |
| u89.txt | E2 | homophonic substitution | Dutch | Germanic | language-under-cipher-not-solved-but-identified | 21 | 2887 | 68 |
| u91.txt | K4 | trap: half real, half made-up | German | Germanic | mixed | 24 | 2172 | 26 |
| u93.txt | J1 | meaningless text from a procedure | - | - | meaningless-procedure | 39 | 4852 | 23 |
| u94.txt | H1 | list or catalogue, simple substitution | Latin | Italic | list | 115 | 7282 | 26 |
| u96.txt | G1 | code book (nomenclator): common words -> code words, the rest letter by letter, sometimes null signs | Latin | Italic | language-under-cipher-not-solved-but-identified | 37 | 7409 | 35 |
