# The real ciphers of about 1400, and what they mean for our key search

30 December 2026. History and method only. Nothing here reads, decodes or translates the manuscript, and no word is
given a meaning. No manuscript text was opened or run for this page. AI wrote this, and no person has checked it.

All file names below are in the voynich repository.

**How to read the marks.** Every claim carries one of three marks:

- **[SEEN]** I looked at the figure or the plate myself.
- **[SOURCE]** A book or page says so. The link or page number follows.
- **[GUESS]** My own estimate or reasoning. Treat it as open.

## 1. The short answer

- A clerk of 1400 to 1440 had a small, well-known kit: one sign for each letter, two or three signs for the
  commonest letters, a handful of signs that mean nothing, a few signs for syllables and short words, and a short
  list of code words for names. [SOURCE: Meister 1906; Sacco 1947; Figure 39]
- **Our key search does not cover three parts of that kit:** signs that stand for two or three letters at once
  (doubled letters, syllables such as "qua", short words such as "et"). Section 4 ranks the gaps and
  `data/ciphers1400_recipes.json` gives made-up books to test them.
- **A diplomatic cipher of this kind does not fit the manuscript as it stands.** It would give a short message, a
  flat spread of signs, and no fixed place for a sign inside a word. Section 5 sets the numbers side by side.
- **The "4o" likeness is real as a shape and weak as a clue.** The shape was a stock cipher shape in north Italy
  from 1424 on, with a different value in every key. The counts speak against the value "quo". Section 6.

## 2. What was read

| Source | How much | Link |
|---|---|---|
| D'Imperio, *The Voynich Manuscript: An Elegant Enigma*, 1978 | Sections 4.1 to 4.4, chapters 5, 6, 9, 11 and section 8.10 in full; the rest searched for every passage on ciphers. Figures 16 to 20, 24, 27, 28, 38, 39, 40 by eye | `data/outside/dimperio1978/`; public copy https://archive.org/details/DTIC_ADA070618 |
| Sacco, *Un primato italiano: la crittografia nei secoli XV e XVI*, 1947 (reprint 1958) | Sections 2 and 3, Simonetta's rules, parts of Alberti's treatise in Italian; plates 1 and 2 by eye. This is the book Figure 39 copies | https://archive.org/details/il-primato-italiano-di-crittografia-testo |
| Meister, *Die Geheimschrift im Dienste der päpstlichen Kurie*, 1906 | The parts on code lists, on Lavinde, the summary of practice, and the 28 Lavinde keys (machine-read German text; the cipher signs themselves do not survive the machine reading) | https://archive.org/details/diegeheimschrift00meis |
| Meister, *Die Anfänge der modernen diplomatischen Geheimschrift*, 1902 | Not read. No open copy found. Used only through Sacco and through Pelling's page citations | - |
| Pelling, "Fifteenth century cryptography", 2016, and two later posts | Post text, through a page-summary tool | https://ciphermysteries.com/2016/07/06/fifteenth-century-cryptography ; https://ciphermysteries.com/2011/06/28/milanese-enciphered-letters-call-for-help ; https://ciphermysteries.com/2017/07/08/new-paper-fifteenth-century-cryptography |
| Wikipedia, "Substitution cipher" and "Giovanni Fontana (engineer)" | The passages on Mantua 1401 and on Fontana | https://en.wikipedia.org/wiki/Substitution_cipher ; https://en.wikipedia.org/wiki/Giovanni_Fontana_(engineer) |
| Zandbergen, voynich.nu, "solvers" page | Through a page-summary tool. I found no page there on early ciphers | https://www.voynich.nu/solvers.html |
| Kahn, *The Codebreakers*, 1967 | Not read. Cited second-hand for Mantua 1401 (page 107 of the 1968 printing, as given by a 2025 Italian article found in a search) | - |
| Tranchedino's cipher book (Milan, about 1450 to 1496) | Not read. Known only through Pelling 2016 | - |

## 3. The catalogue

### 3.1 The three systems in Figure 39, counted

The figure is D'Imperio's own hand copy. For Venice and Urbino I also looked at Sacco's plates, which she copied
from. Sacco's Urbino plate is a photograph of the page in the Vatican's Urbino cipher book. [SEEN]

| | Parma 1379 | Venice 1411 | Urbino 1440 |
|---|---|---|---|
| Letters with signs | 23 (A to Z, with K, X, Y) | 17 (F and H are blank) | 20 (A to X) |
| Signs for letters | 23, one each | 28 in D'Imperio's copy; 27 in Sacco's table | 45 |
| Which letters have more than one | none | A, E, I, U have 3; O, S have 2; M has 2 in D'Imperio and 1 in Sacco | A, E, I, O, U have 3; all 15 consonants have 2 |
| Signs that mean nothing (nulls) | none shown | 12 (Sacco sets them in 3 rows of 4) | 7 |
| Signs for doubled letters | none | none | 10: BB CC DD FF GG LL NN RR SS TT |
| Signs for syllables | none | 1: "quo" | 5: QUA QUE QUI QUO QUU |
| Signs for short words | none shown | 2: "et", "con" | 3 columns of everyday shorthand marks, 2 signs each (6 signs) |
| Code list for names (nomenclator) | 8 shown, then "etc." | 1 shown: Pope | not drawn by D'Imperio; Sacco says 114 entries |
| All signs together | 23 and the code list | 43 or 44 | 73, and 114 code groups |
| Plain language | Latin | Latin | Italian |
| Word spaces in cipher text | not shown | none | not shown |

All rows are [SEEN] except "114 entries", which is [SOURCE: Sacco, section 2].

Venice 1411, what I could not settle. [SEEN]

- D'Imperio draws a second sign under M. Sacco's table has one. Her extra sign does appear in her own sample line, so
  she may have added it from the cipher text.
- D'Imperio draws the first sign under A like the sign under L. Sacco's table shows them different (the A sign is a
  "1" shape).
- The first sign under I and the sign under T both look like "3". In Sacco they differ slightly.
- Sacco's table has both a U and a V column with the same three signs. D'Imperio keeps one.
- F and H are blank in both. [GUESS] The table was rebuilt from one letter, and those letters did not occur in it.
- In D'Imperio's sample the sixteenth sign is the one listed under N, but the letter printed below it is "o".
- The last null may be one sign or two strokes. Sacco's table shows one. Count 12.

Venice 1411, the letter itself. Sacco's plate shows the doge's letter. It starts in ordinary Latin, then runs
about six lines of cipher signs with no gaps between words, with ordinary Latin words mixed in at the start. That is
a few hundred signs. [SEEN]

Urbino 1440, what I could not settle. [SEEN]

- U: a small "8" sits below the second sign. In the photograph each of the five vowels has a third sign set lower,
  so I count it as U's third sign. Total 45. If it is not, 44.
- The three extra columns after X are shorthand marks. They look like the marks for "et", "con" and "-rum" or "-us".
  I cannot tell which is which.
- The code list in the photograph is in three columns of plain 2 and 3 letter groups (for example "fa fe fi fo fu",
  "dan den din don dun"). It holds names (Pope, Emperor, Naples, Florence, Venice, Milan) and also everyday words
  ("che", "perché", "quando", "sempre", "non", "più", "pace", "guerra", "cavalli", "cento", "mille"). [SEEN]
- Seven nulls: two odd shapes, "33", "44", a "k" with a small ring, three upright strokes, and a "4". [SEEN]

Parma 1379. This is key 13 of the 28 keys in Gabriel de Lavinde's book, written for the antipope Clement VII.
[SOURCE: Meister 1906, pages 171 to 176]. In the other keys the pattern is the same: about 20 letters with one sign
each, then a line headed "these, placed with the others, mean nothing" with 4 to 8 signs, and in some keys signs for
"et" and "con" and a few names. [SOURCE: Meister 1906, key collection I, keys 1, 2, 3, 5, 8, 12, 22, 23, 27]

### 3.2 Every feature, with its earliest date

"In the figure" means Figure 39.

| Feature | What it does, in plain words | Earliest dated example | How common up to 1450 | In the figure? |
|---|---|---|---|---|
| One sign for each letter | Each letter is swapped for a made-up shape, a numeral or another letter | Venice 1226 [SOURCE: D'Imperio p. 67, from Meister 1902]; Lavinde 1379, all 28 keys [SOURCE: Meister 1906] | The base of every key [SOURCE: Meister 1906; Sacco] | Yes, all three |
| Several signs for a letter, vowels only | The clerk may pick any of 3 or 4 shapes for a vowel, so vowels are harder to spot | Mantua 1401, for Simeone de Crema [SOURCE: Wikipedia, Substitution cipher; Pelling 2016 says four shapes for each vowel]. A blog commenter reports a Milan key of 1397; not checked | Standard from about 1400 [SOURCE: Pelling 2016; Sacco] | Yes, Venice 1411 |
| Several signs for every letter | Consonants get 2, vowels 3 | Urbino 1440 [SEEN]; Mantua 1450, two for each consonant and three for each vowel [SOURCE: Pelling 2016] | New about 1440. Papal keys of the 1500s still argue whether consonants need more than one [SOURCE: Meister 1906, p. 48] | Yes, Urbino 1440 |
| Nulls (signs that mean nothing) | Thrown in here and there to break up patterns | Lavinde 1379: 4 to 8 in each key [SOURCE: Meister 1906] | In almost every key. 7 to 12 by 1411 to 1440 [SEEN] | Yes, Venice (12) and Urbino (7) |
| Signs for doubled letters | One sign for "ll", "ss" and so on, so no sign ever comes twice running | Urbino 1440 [SEEN]. Also in a Milan key of about 1450 [SOURCE: Pelling 2016] | Rare before 1440 [GUESS, from the few keys seen] | Yes, Urbino (10) |
| Signs for syllables | One sign for "qua", "que", "qui", "quo", "quu"; later whole rows "ba be bi bo bu" | Venice 1411 has "quo" [SEEN]; a Milan key of 1435 has one for "qua" [SOURCE: Pelling 2011, citing Meister 1902 p. 35]; Urbino 1440 has all five [SEEN] | The "qu" set is common by 1440. Full syllable tables come about 1450 and later [SOURCE: Pelling 2016; Meister 1906, p. 48] | Yes, Venice (1) and Urbino (5) |
| Signs for short words | One sign for "et", "con", "per", "non", "che" | Lavinde 1379, key 3: "et", "con" [SOURCE: Meister 1906, p. 171] | Common [SOURCE: Meister 1906, p. 48] | Yes, Venice ("et", "con") |
| Code list for names and titles (nomenclator) | A list: Pope, king, towns. Each gets a short group | A papal list of 1326 or 1327 [SOURCE: Meister 1906, chapter on code lists; D'Imperio p. 67]. With a cipher alphabet: Lavinde 1379 | In most keys. Size: about a dozen in 1379 [SOURCE: Pelling 2016]; 23 in one papal key [SOURCE: Meister 1906]; 114 at Urbino 1440 [SOURCE: Sacco]; over 80 at Milan about 1450 [SOURCE: Pelling 2016]; 122 words with no alphabet, Navarre about 1375 [SOURCE: Meister 1906, same chapter, a note] | Yes, Parma and Venice. Urbino's is mentioned, not drawn |
| Everyday Latin shorthand marks carried into the cipher | The marks every clerk used ("9" for "con" or "-us", the "et" mark, "Rx") are treated as extra letters and get cipher signs | Lavinde 1379, key 3 [SOURCE: Meister 1906]; Urbino 1440 [SEEN] | Common [GUESS, three of the keys seen have it] | Yes, Urbino (3 columns) |
| Numerals as cipher signs | The new Arabic numerals, still strange to most people, used as shapes | Lavinde 1379: "signs, letters and numerals mixed" [SOURCE: Meister 1906, p. 22] | Very common, and growing [SOURCE: Meister 1906, p. 47; D'Imperio p. 64] | Yes: Venice uses 2, 3, 4, 5, 7, 9; Urbino 3, 4, 6, 33, 44 |
| Changing alphabets | A new alphabet every few words, set by a disk | Alberti, about 1466 to 1467 [SOURCE: Sacco, section 3]. Simonetta in 1474 names "two quite different alphabets" as a way to defeat a code-breaker [SOURCE: Sacco, appendix 2]. A Florence paper of 2025 reports one earlier case; not read | Not in use before 1450 | No |
| Letters moved, or writing backwards | The order of letters is changed by a rule | Alberti mentions it and calls it unsafe [SOURCE: Sacco, section 3] | Rare [GUESS] | No |
| Word spaces | Kept, dropped or faked | Kept: the older habit, and Simonetta's 1474 rules need them [SOURCE: Meister 1906, p. 49; Sacco]. Dropped: Venice 1411 [SEEN]; Alberti says the ciphers of his day ran words together [SOURCE: Sacco, section 3] | Both in use. I found no case of faked spaces before 1450 | Venice sample: dropped |
| Cipher mixed with plain writing | Only the secret words or lines are in cipher | Venice 1411 [SEEN]. "Mostly only single words or sentences were enciphered" [SOURCE: Meister 1906, p. 50] | The normal case | Not shown |
| Private book ciphers | A scholar writes a whole book in his own alphabet | Giovanni Fontana, Venice, about 1420 to 1430: signs with no letters or numerals, plain one sign for a letter [SOURCE: Wikipedia, Giovanni Fontana] | Rare | No |

Two useful rules from the time, both [SOURCE: Sacco, appendices]:

- Alberti, about 1467: count the different signs. Latin needs 20. Every sign beyond 20 is a null or a second sign
  for some letter. He also tells the writer to shorten the words first, ignore spelling, and never double a letter.
- Simonetta, 1474, rule 13: a sign that is always followed by one same sign is "q", and the follower is "u".
  The defence is one sign for "q" and "u" together. That is why keys have "qua que qui quo" signs.

## 4. Does our key search cover each feature?

Read from `ROUND63-KEYSEARCH.md`, `ROUND63-LIBRARY.md`, `src/round63_scribe.py`, `ROUND59-RESULT.md`, `CIPHERS2.md`,
`BENCHMARK3.md`, `VERBOSE.md` and the `ways_of_hiding` list in `graph/graph.json`.

One thing to hold in mind. Our search reads a **word, or a part of a word**, as one letter or as silent. The clerks'
unit was a **single sign**. So each row answers two questions: is the feature covered where the unit is a single
sign, and where the unit is a word part.

| Feature | State | Why (from our files) | What a made-up book needs |
|---|---|---|---|
| One sign for each letter | Covered, by a test and not by the key search | Round 59 ran five ways of cutting the signs on the manuscript: "nothing" each time. The benchmarks hold such texts | Nothing new |
| 3 or 4 signs for vowels, 1 or 2 for a few consonants (28 to 37 signs) | Covered and proved on made-up books, for one lock only | The scribe's table follows keys of 1401 to 1430: 37 spellings. Found in 39 of 40 tables at a half, 21 of 24 at a quarter. Only for our own scribe and the middle-and-ending cut | Recipe V1 checks it with the Venice counts |
| 2 signs for every consonant, 3 for vowels (45 to 51 signs) | Partly | 37 spellings pass; nine for each letter (180) fails, 5 of 24 tables. 45 to 51 lies between and was never run | Recipe U1 |
| Nulls | Partly | "Silent" is a choice for every word part, proved at a half and a quarter. But our silent words are half to nine tenths of the text and come from the whole stock of words. A real key has 7 to 12 fixed nulls at a low rate. The search was never run on a book where nine words in ten speak | Recipes V1 and U1 use few nulls at 1 sign in 10 |
| Signs for doubled letters | Not covered | The search gives each part one of 20 letters or silent. It cannot give two letters | Recipe U2 |
| Signs for syllables | Not covered | The same. The library can write pairs of letters, but the search was not proved on them | Recipe U2 |
| Signs for short words | Not covered | The same. "et" alone is about 4.6 words in 100 in our Latin texts | Recipe U2 |
| Code list of 12 to 114 words | Partly | The search would read a code word as silent, which costs little. `CIPHERS2.md` built one such cipher (60 words) and only measured it. No key-search run | Recipe U3 |
| Shorthand marks and shortened Latin underneath | Partly | Test G ran on made-up books on 30 December 2026 and did not pass (first count: 7 of 12 books at a half, mark 9; write-up to follow). The library has two shorthand texts. Round 59 found real clerks' Latin harder to guess, not easier | Recipe S1 |
| Numerals as signs | Does not matter | The search never looks at shapes. One side effect is real: two-stroke signs ("44", "4o", "o3") made of strokes that are also signs alone. That is the "which cut" problem | Recipe U4 |
| Changing alphabets | Partly | Each writing style gets its own table, searched apart. The turning disk was measured in `CIPHERS2.md`, not searched | Recipe A1, low priority |
| Writing backwards, letters moved | Partly | Test F passed on made-up books (first count); the third search tries Latin forward and backward. Lines written right to left are not tested | None new |
| Word spaces dropped or faked | Partly | The library can split and join words. In the proofs the search was told the cut; when not told it found 5 of 12 | Recipe P1 |
| Cipher mixed with plain writing | Does not apply | The manuscript has no plain passages. Pages that are "only cover" are in the library | None |

### Ranked by risk

"Likely" is how likely a writer of the 1420s was to use it. "Blind" is how badly it would hide a message from our
search as it stands. Both columns are [GUESS], argued from the dates above and from what the search can assign.

| Rank | Feature | Likely for the 1420s | Blind | Why this rank |
|---|---|---|---|---|
| 1 | Shortened Latin underneath, with shorthand marks as units | Very likely. All clerks' Latin was shortened; Alberti advises it | Bad | The search scores what it reads against a model of Latin. Shortened Latin is a different letter stream, and test G ran on made-up books on 30 December 2026 and did not pass (first count: 7 of 12 books at a half, mark 9; write-up to follow) |
| 2 | Signs for two or three letters (syllables, short words, doubled letters) | Likely for "quo", "et", "con" (in use 1379 to 1411). Less likely for doubled letters (1440) | Middling to bad | Not covered at all. In our Latin texts these units carry about 2.5 letters in 100 (doubled), 4 in 100 ("qu" and its vowel) and 5 to 6 words in 100 ("et", "cum") |
| 3 | Spaces dropped or faked, and signs made of two strokes | Likely. Venice 1411 runs words together | Bad | The cut is the hard part: 5 of 12 when not told |
| 4 | Two signs for every consonant (45 to 51 signs) | Possible. First seen 1440, just after the vellum dates | Middling | Between a size that passes and a size that fails |
| 5 | Few nulls at a low rate, nearly every unit speaks | Certain for a real cipher | Unknown, likely small | Never run; a book where nine words in ten speak also fits the manuscript's habits worst (`ROUND63-LIBRARY.md`) |
| 6 | Code list of names | Certain in diplomacy; unknown for a book on plants | Small | Reads as silent |
| 7 | Changing alphabets | Unlikely before 1467 | Bad if present | Dates |
| 8 | Backwards or moved letters | Unlikely | Middling | Test F passed on made-up books for Latin written backwards (first count); moved letters are not covered |

## 5. What these systems predict, set against the manuscript

The cipher columns are worked out from the keys in section 3 and from 13 Latin texts in `data/compare` (1.1 million
words; letters counted with j as i and v as u). The manuscript column is copied from our pages and from D'Imperio.
Nothing was run on the manuscript.

| Measure | Lavinde 1379 kind | Venice 1411 kind | Urbino 1440 kind | The manuscript, as published | Fit? |
|---|---|---|---|---|---|
| Different signs | 24 to 31 | 43 or 44 | 73, and 114 code groups | "As few as fifteen, probably no more than twenty-five" basic signs [SOURCE: D'Imperio 4.4.1]; about 21 [SOURCE: `CIPHERS2.md`] | Fits only the oldest, simplest kind |
| Share of the commonest sign | about 11 to 12 in 100 (the letter e) | about 8 in 100 (t, which has one sign; vowels are split three ways) | about 4 in 100 | 19 in 100 in Currier A plant pages, 14 in 100 in Currier B [SEEN, Figure 28: 2,249 of 11,709 and 1,529 of 11,168] | No. Two to four times too high for any key with several signs for vowels |
| How hard the next sign is to guess | as plain Latin, about 3.3 [SOURCE: `TRIED.csv` row 168] | higher | higher still; our built ciphers give 3.6 to 4.6 | 2.0 to 2.2 [SOURCE: `CIPHERS2.md`, `KNOWN.md`] | No |
| Place of a sign in the word | wherever the letter falls; nulls anywhere | the same | the same | Signs keep to the start, middle or end of words [SOURCE: D'Imperio 4.4.1 point 8; Tiltman 1951, Figure 27]. Slot-order score 0.27 against -0.003 to 0.07 for built ciphers [SOURCE: `CIPHERS2.md`] | No |
| Word length, if spaces are kept | mean 5.7 letters; 15 words in 100 have 1 or 2 letters; 10 in 100 have 10 or more | a little longer, with nulls | a little shorter, with syllable and doubled signs | Mean 4 to 5; one and two sign words uncommon; over 7 or 8 rare [SOURCE: D'Imperio 4.4.1 point 5]. 4.6 in Currier B [SOURCE: `VERBOSE.md`] | No |
| Word spaces | kept | dropped [SEEN] | dropped (Alberti's account) | Clear words throughout | Only the older habit fits |
| A word repeated straight away | about 0.2 to 2 in 1,000 pairs in Latin; fewer with several signs to choose from | fewer | fewer | About 10 in 1,000 [SOURCE: `CIPHERS2.md`] | No |
| Words one sign apart, just above | 9 to 17 in 100 for Latin; less in cipher | less | less | 46 in 100 [SOURCE: `CIPHERS2.md`] | No |
| The same sign twice running | as in Latin: doubled consonants carry about 2.5 letters in 100 | the same | none at all, by design | Very few [SOURCE: D'Imperio 4.4.1 point 10] | Fits Urbino, and fits Alberti's "never double a letter" |
| One sign always followed by the same sign | yes: q then u | hidden by the "quo" sign | hidden by five signs | Yes: "4" is almost always followed by "o" [SOURCE: D'Imperio 4.4.1 point 13] | Looks like the 1379 kind; see section 6 |
| Length of text | a few lines to a page, often inside a plain letter | a few hundred signs [SEEN] | the same | About 250,000 signs, no plain passage, no corrections [SOURCE: D'Imperio 4.2, 4.4.2] | No |

### Where it does not fit, in the earlier code-breakers' own words

- Elizebeth Friedman, 1962: a count of about 800 words "presents the characteristic rough appearance" of a
  simple substitution, but no trial in Latin, Greek, German or Italian gives anything. Transposition and several
  alphabets are "ruled out for the reason that there is entirely too much repetition". [SOURCE: D'Imperio 4.4]
- Tiltman, foreword and 1951 report: the text "could not have been arrived at merely by the substitution of
  single symbols for letters whatever the language", and "there was no cipher involved at all (in the commonly
  accepted sense of the word)". He reached this from signs behaving as "beginners", "middles" and "enders".
  [SOURCE: D'Imperio p. vii and 6.6]
- D'Imperio: short words, repeats, few one or two sign words and few doubled signs "all militate against simple
  substitution". The "sheer volume of text" speaks against any many-step method, and two scribes mean the method was
  easy to share. [SOURCE: D'Imperio 4.4.2]
- One dissent, Manly 1920: "a simple cipher disguised by the use of nulls", from counts on eight pages.
  [SOURCE: D'Imperio p. 29, note]. D'Imperio's own best guess keeps part of the clerks' kit: a small code book with
  several spellings and nulls, "all common practices in early codes used by the Catholic Church".

[GUESS] The plain reading of the table: if anything of the clerks' kit is in the manuscript, the unit is not the
single sign. That is the reason Round 63 works on word parts, and these sources give no cause to change it.

## 6. The "4o" and "quo" claim

The claim. The Urbino sign for QUO looks like the manuscript's common word start that transcribers write "4o" or
"qo". The Venice sign for "quo" is a looped shape.

### What the figure shows [SEEN]

- Urbino QUO is a "4" followed by a small "o", drawn apart. Its neighbours are QUA (a stroke and two rings), QUE,
  QUI and QUU (a "6" followed by "o"). The "o" is a tail shared along the row.
- In Sacco's photograph the same place holds a small crossed stroke and an "o". At that size I cannot tell a "4" from
  a small "q" with a bar through it, which would be the everyday shorthand for "quo".
- In the same Urbino key a lone "4" is a null, "44" is a null, and "43" is LL.
- In the Venice key "4" is the letter O.
- The Venice "quo" sign is one upright stem with two loops on top. It is the same shape as the everyday shorthand for
  "qu" in D'Imperio's Figure 17. There she pairs that shorthand with a different manuscript sign (a tall looped
  one), and pairs a third shorthand, glossed "co, quo", with a third manuscript sign.
- D'Imperio pairs the manuscript's "4" with the open-topped numeral 4, marked "(Italy)", in her Figure 16.

### The case for

- The shapes match as two strokes: "4", then "o". [SEEN]
- The same shape goes with "q" in other keys of the right years: Florence 1424, "4o" for Q; a Milan key of 1435, "4"
  for Q and "4o" for "qua". [SOURCE: Pelling 2011, citing Meister 1902 pp. 35 and 50; not checked in Meister]
- Place: "quo-" starts Latin words, and "4o" is "rarely seen elsewhere than at the beginning of words".
  [SOURCE: D'Imperio 4.4.1 point 13]
- Behaviour: "4" is almost always followed by "o", as "q" is by "u". [SOURCE: the same; Simonetta's rule 13]

### The case against

- It comes too often. The "4" sign is 290 of 11,709 signs and 257 of 11,168 in Currier's plant samples, and 233
  of 4,896 in Krischer's sample of the last section. [SEEN, Figure 28] That is 2 to 5 signs in 100. With words of 4
  to 5 signs, about 10 to 20 words in 100 begin with it. [GUESS: my arithmetic; our pages hold no direct count]
  Latin words begin with "quo" under 1 to about 4 times in 100, and with "qu" at most about 6 (the count on eleven
  texts sent with the question; my recount on 13 texts gives 0.04 to 3.6 and 0.4 to 7.6).
- It moves with the section. Krischer's share is twice Currier's. A Latin word start would not double from one
  part of a book to another. [SEEN, Figure 28; the reasoning is GUESS]
- It is in the wrong places. Latin "qu" also sits inside and at the end of words; 0.2 to 3.9 words in 100 end in
  "-que" in our texts. "4o" keeps to the front. No label starts with it: 0 of 344. [SOURCE: `TRIED.csv` row 372]
- It comes off. D'Imperio lists it among "prefix-like elements" put before words "that also occur commonly
  without them", and Tiltman's roots come in pairs with and without it. [SOURCE: D'Imperio 4.4.1 point 12;
  Figure 27] Latin words do not, as a rule, come with and without "quo" in front.
- The shape had no fixed value. "4o" is Q (1424), "qua" (1435), "quo" (1440) and "z" (1483). [SOURCE: Pelling
  2011] In the Urbino key itself the "4" stroke has four jobs.
- A sign for "quo" would be rare by design. It replaces one syllable that comes about 2 times in 100 words in
  Latin, and far less in Italian, the language of the Urbino key.
- Three different manuscript signs "look like quo", by three routes (the Urbino "4o", the Venice looped stem, the
  "co, quo" shorthand). When that many shapes match, a match says little. [GUESS]
- Dates. 1440 is just after the vellum range of 1404 to 1438. The 1424 and 1435 keys soften this.

### Verdict

- The likeness of shape is real. [SEEN]
- It shows the script draws on the same stock of shapes as the chanceries: numerals and everyday shorthand.
  D'Imperio says the same of the whole script. [SOURCE: D'Imperio 4.1.3]
- The counts and the place in the word speak against the value "quo". [GUESS, from the figures above]
- **As a clue: weak. Shape only. It does not support giving the sign a value, and none is given here.**

## 7. What the earlier code-breakers tried, checked against our records

Read from D'Imperio chapters 4 to 6. "Ours" is from `TRIED.csv`, the round pages and `ways_of_hiding`.

| # | What they tried or ruled out | Who | Ours |
|---|---|---|---|
| 1 | One sign for one letter, in Latin, Greek, German, Italian: nothing | Friedman's circle; Feely | We have also done this. Round 59, `TRIED.csv` rows 398 to 407 |
| 2 | Several alphabets in turn: ruled out, too many repeats and too uneven a count | E. Friedman; Strong's claim rejected | We have also done this. `PERIOD.md` (keys of 2 to 120 signs); `CIPHERS2.md` (row 331) |
| 3 | Moving letters about (transposition): ruled out by repeats, labels and sheer labour | E. Friedman; D'Imperio | We have not, as a test of its own. `ways_of_hiding` says "speaks against it, no test of its own" |
| 4 | Counts of single signs, pairs and triples on samples of 5,000 to 25,000 signs | Both study groups; Currier; Krischer; D'Imperio | We have also done this. Rows 232 to 235 and the ten measures |
| 5 | Words sorted by their endings; a full hand index of every word with its neighbours | Study groups; Petersen | We have also done this. Word-order and word-ending measures (rows 25, 393 to 397) |
| 6 | The order of signs inside words; "beginners, middles, enders"; roots and suffixes | Tiltman 1951 | We have also done this. Slot grammar, rows 115 and 122; the word model |
| 7 | Runs of a short sign as Roman numerals: "does not work out well" | Tiltman, a friend's idea | We have also done this. `NUMBERS.md`, rows 114 to 124 |
| 8 | A made-up "universal" language: classes of words with coded endings. Compared with Wilkins, Dalgarno and Beck: all "much too systematic" | Friedman; Tiltman | Partly. The number code in the book's own sign order (`VERBOSE.md`, rows 313 to 323) is this family and is also far too tidy. The texts of Wilkins and Beck were not built |
| 9 | A code from a dictionary: column, word number, ending letters (Silvester 1526) | D'Imperio's favoured guess | Partly, as row 8. `WORDCODE.md` (row 332) covers one word for one word |
| 10 | Latin with vowels dropped | D'Imperio's guess | We have also done this. `ways_of_hiding`: "tried on random sharing and on vowels left out", nothing |
| 11 | Shortened Latin with shorthand marks | Feely; Petersen; D'Imperio's guess | We have also done this as measures (rows 163, 168; Round 59). In the key search: tried on made-up books, did not pass (test G, first count) |
| 12 | A simple cipher with many nulls | Manly 1920 | Partly. `ways_of_hiding`: "letters with many empty signs", cannot tell, Round 63 |
| 13 | A short message hidden in a long dummy text | D'Imperio's guess | Partly. Rows 12 to 17 planted cipher lines in nonsense; Round 61 is the first real test and is not run |
| 14 | A message in a choice between two forms (Trithemius, Bacon) | D'Imperio's list | Partly. `ways_of_hiding`: a lead that a small habit could explain; Round 64 |
| 15 | All signs are numerals; each stands for two to four letters (a 4 by 9 box) | Brumbaugh; Tiltman unconvinced | We have also done this in kind: "one sign for several letters", nothing |
| 16 | Tiny strokes inside the signs, then anagrams in blocks of 55 or 110 | Newbold; destroyed by Manly | We have not. It needs the photographs, and free anagramming can give any text |
| 17 | Guessing plant names and labels as cribs | Feely; Brumbaugh | We have also done this, as tests with pass marks: `CRIB-RESULT.md`, rows 342 to 345, 349. All "nothing" or leads, no reading |
| 18 | The "key-like" columns and rings (folios 1r, 49v, 57v, 66r, 69r, 76r) and the last page | Brumbaugh; Newbold | Cannot tell from our files. `ROUND66-PLAN.md` plans it; I found no result |
| 19 | Do plant pages open in alphabetical order? No trace | D'Imperio 4.4.1 point 14 | We have also done this. `LISTS.md`; `SUMMARY.md` "a sorted list" row |
| 20 | Labels rarely start with the looped signs; they start with "o" | D'Imperio 4.4.1 point 15 | We have also done this. Rows 371 to 372 |
| 21 | Two "languages", A and B; one ending 8 times in 25 A pages and 554 times in 25 B pages | Currier; Tiltman | We have also done this. `HANDS.md`, `HANDS2.md`, `CURRIER-A.md`, rows 21, 336, 354 |
| 22 | How unsure the next sign is (entropy), and which sign follows which, on 5,500 signs with nothing to compare | Krischer 1969 | We have also done this, with comparison texts |
| 23 | Different alphabets for typing the signs, and which signs are compounds | Every group (Figure 19) | We have also done this. Five cuttings in Round 59; a second typed copy |
| 24 | Are the one-loop and two-loop tall signs the same sign? (Folio 57v says yes; the careful drawing says no) | D'Imperio 4.1.4 | Cannot tell from our files |
| 25 | A hoax or meaningless scribble: set aside as "too elaborate and consistent", on judgement alone | Tiltman; the Friedmans | We have also done this, by test and not by judgement. Our pages do not rule it out |
| 26 | Planned and never finished: signs by place in the word, words by place in the line, "letter permutations" | Second study group, 1962 to 1963 | We have also done this for the first two (row 96, `LINESTARTS.md`). The third: cannot tell what it was |

## 8. The three most useful things from the earlier code-breakers

1. **Tiltman's finding is the test any key must pass.** A reading that turns word parts into letters must still leave
   "beginners, middles and enders". Our rule that made-up books written with a found key must show the manuscript's
   habits is the same demand.
2. **Friedman's group found the count looks like a simple cipher, and that this is a trap.** The rough spread of
   signs sits beside too much repetition. We meet the same thing as "letters too easy to guess".
3. **D'Imperio's own guess names a lock we have only half built:** a small code book of a few hundred Latin words,
   with a root part and an ending part, several spellings and nulls. Our number code (`VERBOSE.md`) was the tidy
   form and failed for being too tidy. Tiltman asked for "a highly illogical mixture of different kinds of
   substitution". Recipe U2 is a step toward that.

## 9. What I could not read or check

- Meister 1902, Kahn 1967 and Tranchedino's cipher book: not read. Every claim from them is second-hand and marked.
- The machine-read text of Meister 1906 loses the cipher signs. Null counts for Lavinde are counts of garbled marks
  and may be off by one or two.
- The exact number of spellings for vowels at Mantua 1401: sources say three or four.
- In Figure 39: whether Venice M has one sign or two; whether Venice's last null is one sign or two; whether the
  small "8" under Urbino U is a third sign; which of Urbino's three shorthand columns is which.
- In Sacco's photograph: whether the Urbino QUO sign begins with a "4" or a barred "q".
- The share of manuscript words that start with "4o": no figure in `KNOWN.md`, `VERBOSE.md` or `SUMMARY.md`. I
  estimated it from Figure 28.
- The blog pages were read through a tool that summarises them, and only their first part.

## 10. Sources and credit

- M. E. D'Imperio, *The Voynich Manuscript: An Elegant Enigma*, National Security Agency, 1978.
  https://archive.org/details/DTIC_ADA070618
- Luigi Sacco, *Un primato italiano: la crittografia nei secoli XV e XVI*, 1947, reprinted Rome 1958. It holds
  Alberti's treatise and Simonetta's rules in Italian. https://archive.org/details/il-primato-italiano-di-crittografia-testo
- Aloys Meister, *Die Geheimschrift im Dienste der päpstlichen Kurie*, Paderborn 1906.
  https://archive.org/details/diegeheimschrift00meis
- Aloys Meister, *Die Anfänge der modernen diplomatischen Geheimschrift*, Paderborn 1902. Cited through others.
- Nick Pelling, Cipher Mysteries: https://ciphermysteries.com/2016/07/06/fifteenth-century-cryptography ;
  https://ciphermysteries.com/2011/06/28/milanese-enciphered-letters-call-for-help ;
  https://ciphermysteries.com/2017/07/08/new-paper-fifteenth-century-cryptography
- David Kahn, *The Codebreakers*, 1967. Cited through others.
- Wikipedia: https://en.wikipedia.org/wiki/Substitution_cipher ;
  https://en.wikipedia.org/wiki/Giovanni_Fontana_(engineer)
- René Zandbergen, https://www.voynich.nu/solvers.html
- Adriano Cappelli's dictionary of Latin shorthand and G. F. Hill on early numerals, through D'Imperio's Figures 16
  and 17.
- Latin texts for the counts: see `SOURCES.md`.
