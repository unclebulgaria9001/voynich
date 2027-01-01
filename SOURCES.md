# Where the data came from

All downloaded on 24 December 2026. No downloaded program was run.

## The manuscript text

| File | From | Terms |
|---|---|---|
| `ZL3b-n.txt` | https://www.voynich.nu/data/ZL3b-n.txt | Creative Commons CC0 (free for any use), stated at https://www.voynich.nu/roadmap.html. The site asks for a mention. |
| `IT2a-n.txt` | https://www.voynich.nu/data/IT2a-n.txt | same |

Format guide: https://www.voynich.nu/software/ivtt/IVTFF_format.pdf

## Comparison texts

| Name | What it is | From | Terms |
|---|---|---|---|
| `latin_1484_travel` | Felix Fabri's pilgrim journal, volume 1, 1480s | https://www.gutenberg.org/ebooks/58528 | Public domain in the USA |
| `italian_1350s_chronicle` | Matteo Villani's chronicle, volume 1, mid 1300s | https://www.gutenberg.org/ebooks/69898 | same |
| `german_1464_building` | Endres Tucher's building-works book, Nuremberg, 1464 on | https://www.gutenberg.org/ebooks/48689 | same |
| `hebrew_1204_philosophy` | Guide for the Perplexed, Ibn Tibbon's Hebrew, 1204; parts 1 and 2 | https://www.sefaria.org/Guide_for_the_Perplexed (version "Moreh Nevuchim, translated by Ibn Tibon") | marked Public Domain by Sefaria |
| `finnish_1849_verse` | Kalevala. The "unlike" text: another language family | https://www.gutenberg.org/ebooks/7000 | Public domain in the USA |
| `latin_1753_catalogue` | Linnaeus, plant catalogue, sections 1 to 3. A list, not prose | https://www.gutenberg.org/ebooks/20771 | same |

Project Gutenberg's own terms are kept inside the raw files. Do not share the raw files without them.

`src/make_compare_texts.py` cleans them: lower case, accents dropped, letters only, editor's notes in square brackets
and Roman numerals removed. Some editor's words may be left. The first 38,000 words are the comparison text; the next
part of the same book is kept as `.train.txt`.

## Ideas used, not code

- Self-copying nonsense: Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999
  (their program, MIT licence, not downloaded: https://github.com/TorstenTimm/SelfCitationTextgenerator)
- Table and grille: Rugg 2004; Rugg and Taylor 2016, https://doi.org/10.1080/01611194.2016.1206753
- Many-signs-per-letter cipher: the general idea; for a real worked one see the Naibbe cipher
  (free licence, credit needed, not downloaded: https://github.com/greshko/naibbe-cipher)

## Timm and Schinner's program (follow-up 3, 24 December 2026)

| What | Detail |
|---|---|
| Address | https://github.com/TorstenTimm/SelfCitationTextgenerator (the authors' own repository) |
| Version | commit `a6ede2202dd7ad6285ce2c007bf22c2a0e7709b7`, last change 29 November 2019; no release numbers |
| Licence | MIT, copyright 2019 Torsten Timm; a copy is kept beside the files |
| Kept here | `data/timm_schinner/`: `generated_text.txt` (a text their program made, with its settings in the first lines), `conf.properties` and `PROPERTIES.md` (their settings and what they mean), `LICENSE` |
| Not downloaded | the Java source, the prebuilt `text-generator.jar`, the graphs |
| Run? | **No.** It needs Java, which was not installed. Nothing was installed and no prebuilt file was run. Only the sample text was read and measured. |

| File | Bytes | SHA-256 |
|---|---|---|
| `data/timm_schinner/generated_text.txt` | 62,795 | `1e954a17b157e83f04ea21353ba877f70084b828b812fab3944347ac2888dc11` |
| `data/timm_schinner/conf.properties` | 5,512 | `308af498cd5da6957e7f9d06e01efff0273856d7f59d5e15205edae86f9061ee` |
| `data/timm_schinner/PROPERTIES.md` | 5,844 | `488d873c2ad6c77d4adfedd2ee1268b93c51b930ca9be5c8abcae1ccad91e1e6` |
| `data/timm_schinner/LICENSE` | 1,069 | `3621db279bfbb241057694d91c22895b4c5210e3c161ecef89c8402d091eb029` |

## Known-answer benchmark (26 December 2026)

The 24 test texts in `data/benchmark/texts/` (see [BENCHMARK.md](BENCHMARK.md)) are short cuts of the comparison texts
listed above, with every letter swapped for a made-up sign. Five are Project Gutenberg books, public domain in the USA;
the Hebrew text is marked Public Domain by Sefaria. One test text is a re-lettered cut of Timm and Schinner's generated
sample (`data/timm_schinner/generated_text.txt`), which is under the MIT licence, copyright 2019 Torsten Timm; the
licence text is in `data/timm_schinner/LICENSE`. Nothing new was downloaded for the benchmark.

## Checksums (SHA-256)

Check with `python src/checksums.py --check`.

| File | Bytes | SHA-256 |
|---|---|---|
| `data/transliteration/IT2a-n.txt` | 342,104 | `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5` |
| `data/transliteration/ZL3b-n.txt` | 411,671 | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
| `data/raw/pg20771.txt` | 228,908 | `ba87a43cecad364510f96d97e8def0a4cd4f175270f9a6ec0146a1bc7497cdb6` |
| `data/raw/pg48689.txt` | 926,682 | `f52a29ab37867eb7d1fe4488f7aff1acdff03d4aed0c1f531786ed67e5e7a8f3` |
| `data/raw/pg58528.txt` | 1,092,717 | `66f520970fea22ac043a2aadb8e2945a659bad90ed4cf509bc487652bdb63131` |
| `data/raw/pg69898.txt` | 497,831 | `a5e31c4a5013263f405d023d4fd8a3fcdf0c733d379d2ef3b9fc38605f6c629d` |
| `data/raw/pg7000.txt` | 658,382 | `23e57fdc123b738f49e31a68ceef2b74b77a83baa0359ffd820f682905283631` |
| `data/raw/sefaria_guide_ibn_tibbon.json` | 793,490 | `5871023ccd3ab3ef85b238141c959b9851ae75486be6b71aa62e22ef52b9d014` |
| `data/compare/finnish_1849_verse.train.txt` | 229,855 | `cdc517827ee4f0ee9e6f9ac0a036cd7b48de360996e09c9b848ff47c50cb05a0` |
| `data/compare/finnish_1849_verse.txt` | 290,009 | `eb1857977b637968d65a577d0e16d8f9c68ae3b3755de7b09e1df7beb0642117` |
| `data/compare/german_1464_building.train.txt` | 419,199 | `aae5c7692f52e85c853d183bf3dc9294d2118741903da2d43fb1d692525cdfbe` |
| `data/compare/german_1464_building.txt` | 219,893 | `ca1b0487d2b92452ce71da5f4a895481fbbc0d5943584d7b310bbeb003300934` |
| `data/compare/hebrew_1204_philosophy.train.txt` | 393,270 | `fcb5226b39f9ccdc20a880425730d6f4d54e1eb3ec38824e63d1a742ac0b1e45` |
| `data/compare/hebrew_1204_philosophy.txt` | 351,946 | `714e6a0194e32b89f8937e6f8762473b925f0e718a75b9113f934d11176dd862` |
| `data/compare/italian_1350s_chronicle.train.txt` | 194,601 | `e242b1b83df4ac7557cf2294f488092c77f0fe88e9de6403e354980f1723c47f` |
| `data/compare/italian_1350s_chronicle.txt` | 215,765 | `000cabe9f1d51cab0c1a90b2be8b562467378afa926a81567abe62a7aa2007dd` |
| `data/compare/latin_1484_travel.train.txt` | 725,960 | `1d291c9736db6cfc601d55abc856b33284d7b324fd127b829ed19b8bcadbc640` |
| `data/compare/latin_1484_travel.txt` | 254,995 | `09c42139d06905f29be881906776840d9785edfc851ed1d03aa03628ad3fa306` |
| `data/compare/latin_1753_catalogue.txt` | 131,362 | `c41284e82865ce29abcfa8b1192bf01252f6f45b60245c844d640a6ba3355b1f` |

## The glyph map (follow-up 7, 24 December 2026)

| What | Detail |
|---|---|
| Source | Ryan Allen, Voynich glyph map, https://ryanallen.com/voynich/ (download page: https://ryanallen.com/voynich/glyph-map.html) |
| Snapshot | made 22 November 2026 |
| Licence | Creative Commons BY 4.0. Credit as its README asks: "Ryan Allen, Voynich glyph map, ryanallen.com/voynich" |
| SHA-256 of the download | `d0b9bf0b7b12f2a62848a83b0c0127555a6d0f0e4b20728249f2d51c1908b02e` |
| Its own sources | Transliteration: Zandbergen-Landini ZL 3b (CC0), voynich.nu. Word boxes: the Voynichese project (Apache 2.0), fitted to Yale's images. Images: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University (no image is in the map). Tracers named in its README: nablator, christopear, Shlomo1, EMZS, powder9 |
| Where it is | Outside this repository, in a sibling folder `voynich-gaps/open` (set `VOYNICH_GAPS` to point elsewhere). It is not included here. The held-back leaves were cut out of it before follow-up 7 began; this project never saw the full download |
| Kept here | Only `results/gaps_table.csv`: one measured width for each gap between words (page, word ids, width), with the credit in its first line. No ink, box or letter data is copied in |
| Trust | Most of it is machine-placed. On our open leaves a person checked 385 of 23,029 words. `GAPS.md` says how far the rest can be trusted |

The cut-down copy we worked from (after the held-back leaves were removed):

| File | Bytes | SHA-256 |
|---|---|---|
| `open/words.tsv` | 2,503,177 | `665b893688e6feaa43169b1e58fe6a199008941a98429a7295910d9b5935a9b1` |
| `open/letters.tsv` | 8,385,419 | `0aa2dd2e96531e7d682f18d096697221422e6694b98e80ee5ac8bed85a8071f8` |
| `open/README.txt` | 3,245 | `edba5294908dda8985403a2680e1c75381bd85bbb3cb9dca56cd7491bdf6f4bc` |

## The recipe text (follow-up 8, 24 December 2026)

| What | Detail |
|---|---|
| Text | The Forme of Cury, a roll of English cookery compiled about 1390, with an older roll of 1381 printed after it; the printed edition of 1780 |
| From | Project Gutenberg ebook 8102, https://www.gutenberg.org/ebooks/8102 |
| Terms | Public domain in the USA. Project Gutenberg's own terms are kept inside the raw file. Do not share the raw file without them |
| Raw file | `data/raw/pg8102.txt`, 310,681 bytes, SHA-256 `87d1a2819214526a7410c8b864f39a217e9bf93816a26736e01e8df25447c7eb`. Copied unchanged into `data/raw/` from the download |
| Cut by | `src/recipes_make.py`. No cleaned copy is kept; the cutter reads the raw file each time |

How it is cut:

- Kept: the recipes of both rolls. Roll 1, the Forme of Cury itself, from the heading "FOR TO MAKE GRONDEN BENES" to
  the "XPLICIT" that ends the roll: 195 recipes, 11,310 words. Roll 2, "Ancient Cookery", 1381, from that heading to
  "EXPLICIT DE COQUINA": 91 recipes, 5,300 words.
- Left out: Gutenberg's header and licence, the editor's preface, the roll's preamble and contents table, the
  memorandum, the index and glossary, the addenda and the rolls of provisions.
- Inside the rolls: every editor's note (a paragraph that starts with a note number), every note mark in the text,
  the Latin "incipit" and "explicit" lines, and each recipe's title and number. Titles are kept apart, not thrown away.
- In the recipe text "&" becomes "and", capitals become small letters, the letter thorn is kept, and all else that is
  not a letter is a gap. The edition prints yogh as "z"; that is left as it is.
- Steps: a recipe is cut where the edition has a stop, comma, colon or semicolon. A piece longer than 12 words is cut
  again before each "and" that has three or more words in front of it.
- Known flaws, left alone: the edition's points are partly the editor's; four recipes in roll 2 have no title; "&c."
  leaves a stray "c"; a few editor's words inside the text may be left.

## The page photographs (round 10, 26 December 2026)

| What | Detail |
|---|---|
| Source | Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 |
| How | Full-size pictures from Yale's public image service, listed by its IIIF manifest (IIIF: a common way libraries serve pictures). Program: `src/get_images.py` |
| What was taken | 161 pictures, 423 MB. The 52 pictures of pages on held-back leaves were skipped and never downloaded |
| Where they are | `data/images` on the working machine, left out of git. No photograph or cut-out is in this repository |
| Used for | `STROKES.md` and the other image tests in `ROUND10.md` |

## Scribe hands (26 December 2026)

| What | Detail |
|---|---|
| Source | Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript", *Manuscript Studies* 5(1), 2020 |
| How we have it | The hand of each page is carried in the Zandbergen-Landini transliteration file; nothing else was taken |
| Used for | `HANDS.md` |

## Place in the line (26 December 2026)

Used in [PLACE.md](PLACE.md) and [WIDTH.md](WIDTH.md). Read on the web; nothing was copied into this repository.

| Work | What we took from it | Link |
|---|---|---|
| P. Feaster, "Rightward and Downward Grapheme Distributions in the Voynich Manuscript", 2022 | The first report that `sh` words sit left of `ch` words and `t` words right of `k` words in a line. We found the same drift later and then found his paper | https://ceur-ws.org/Vol-3313/paper12.pdf |
| E. M. Smith with M. Ponzi, "Word Position in Quire 20", 2017 | Extra `ch` and `sh` on the second word of a line | https://agnosticvoynich.wordpress.com/2017/01/17/word-position-in-quire-20/ |
| Stafford, "Seven Habits of Highly Eccentric Paragraphs", 2022 | Tall signs by scribe and place; searched by keyword only | https://ceur-ws.org/Vol-3313/paper13.pdf |
| P. Currier, papers of 1976 | "The line is a functional entity" | https://www.voynich.nu/extra/curr_main.html |

## Gatherings and folded sheets (26 December 2026)

Used in [SHEETS.md](SHEETS.md). The table `data/structure/bifolios.tsv` (which leaves share a folded sheet, and which
gathering each is in) was typed from R. Zandbergen's description of the manuscript's quires on voynich.nu:
https://www.voynich.nu/descr.html , https://www.voynich.nu/layout.html and the quire pages linked from them
(https://www.voynich.nu/q02/index.html and the same pattern for the other quires). Read on the web; only the facts of
the structure were taken.

## List texts (26 December 2026)

Used in [LISTS.md](LISTS.md). Both are public domain in the USA and kept unchanged in `data/lists_raw/` under the
Project Gutenberg licence.

| Text | Use | Link |
|---|---|---|
| J. R. Clark Hall, A Concise Anglo-Saxon Dictionary, 2nd edition, 1916 | A real glossary: headword and gloss on each line | https://www.gutenberg.org/ebooks/31543 |
| Nicholas Culpeper, The Complete Herbal, 1850 printing | Its index, as a names-only plant list | https://www.gutenberg.org/ebooks/49513 |

## The planted herbal for the plant-name test (26 December 2026)

Used in [CRIB-PLAN.md](CRIB-PLAN.md) to prove the test before it is run on the manuscript. Its full text, not only its
index, was used: 100 entries spread through the book, each cut to 120 to 220 words and then put under five kinds of
cipher. It is the same file already kept in `data/lists_raw/pg49513.txt` (see "List texts" above), public domain in
the USA, under the Project Gutenberg licence.

| Text | Use | Link |
|---|---|---|
| Nicholas Culpeper, The Complete Herbal, 1850 printing (Project Gutenberg eBook #49513) | Full text: the plain herbal planted under ciphers for the proof run | https://www.gutenberg.org/ebooks/49513 |

## Plant identifications (26 December 2026)

Used in [PLANTS-SOURCES.md](PLANTS-SOURCES.md). Every source, with its address and terms, is listed in
[data/plants/README.md](data/plants/README.md), and lists added on 28 December 2026 are in [PLANT-NAMES.md](PLANT-NAMES.md); each row of `data/plants/candidates.tsv` names who proposed it and
links to where. Only the names and links are published, not the sources' text.

## Ciphers with a memory (26 December 2026)

Used in [CIPHERS2.md](CIPHERS2.md). Nothing was downloaded; the plain texts are the comparison books in
`data/compare` listed above. The dates of the ciphers and of the vellum come from these pages:

| What | Source |
|---|---|
| Radiocarbon date of the vellum, 1404 to 1438 (University of Arizona, 2009) | Wikipedia, "Voynich manuscript", https://en.wikipedia.org/wiki/Voynich_manuscript |
| Homophonic cipher, Mantua 1401, and the nomenclator era | Wikipedia, "Substitution cipher", https://en.wikipedia.org/wiki/Substitution_cipher |
| Codebook of 1379 for the court of the Antipope Clement VII | Wikipedia, "Codebook", https://en.wikipedia.org/wiki/Codebook |
| Alberti's cipher disk, about 1467 | Wikipedia, "Alberti cipher", https://en.wikipedia.org/wiki/Alberti_cipher |
| Autokey, Vigenère 1586 | Wikipedia, "Autokey cipher", https://en.wikipedia.org/wiki/Autokey_cipher ; "Vigenère cipher", https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher |
| Running key, first described 1892 | Wikipedia, "Running key cipher", https://en.wikipedia.org/wiki/Running_key_cipher |
| Playfair, 1854 | Wikipedia, "Playfair cipher", https://en.wikipedia.org/wiki/Playfair_cipher |
| Bifid, about 1901, and Trifid, 1902 | Wikipedia, "Bifid cipher", https://en.wikipedia.org/wiki/Bifid_cipher ; "Trifid cipher", https://en.wikipedia.org/wiki/Trifid_cipher |
| Two-key nomenclator | Zhang and Sheng 2026, https://arxiv.org/abs/2610.34499 |
| Copy-and-change sample | Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999 (their program, above) |

## One Voynich word for one dictionary word (26 December 2026)

Used in [WORDCODE.md](WORDCODE.md). Nothing was downloaded. It uses the main transliteration and the IT
transliteration from https://www.voynich.nu/transcr.html , the comparison books in `data/compare` (Fabri, Villani,
Tucher, the Kalevala, Linnaeus and the Guide for the Perplexed in Hebrew, all listed above), and the sample made with
Timm and Schinner's program (`data/timm_schinner/`, above).

## A count of days on the zodiac and bathing pages (26 December 2026)

Used in [CYCLES.md](CYCLES.md). Nothing was downloaded. It uses only the main transliteration from
https://www.voynich.nu/transcr.html . The idea is credited to Keagan Brewer and Michelle L. Lewis, "The Voynich
Manuscript, Dr Johannes Hartlieb and the Encipherment of Women's Secrets", Social History of Medicine, 2024, journal
page https://academic.oup.com/shm (the DOI link could not be confirmed). The paper was not opened for the test.

## The Copiale cipher, a real cipher with a known answer (26 December 2026)

Used in [COPIALE.md](COPIALE.md).

| What | Source |
|---|---|
| The Copiale cipher and its solution | Kevin Knight, Beata Megyesi and Christiane Schaefer, "The Copiale Cipher", Proceedings of the 4th Workshop on Building and Using Comparable Corpora (BUCC), ACL 2011, https://aclanthology.org/W11-1202.pdf (not read or downloaded for the test) |
| The cipher transcription and the German text, by the same researchers | Stockholm University project page, https://www.su.se/english/research/research-catalogue/research-projects/d/decipherment-of-historical-manuscripts/the-copiale-cipher , downloaded 2026-12-26; the older Uppsala page, https://stp.lingfil.uu.se/~bea/copiale/ , did not answer that day |
| German letter statistics | Endres Tucher, Baumeisterbuch, from 1464, public domain, https://www.gutenberg.org/ebooks/48689 (already in `data/compare`) |

The project page states no terms of use, so the transcription and the German text are not in this repository. The
exact download links, sizes, checksums and the steps to fetch them yourself are in
[data/copiale/README.md](data/copiale/README.md). The public result files had their decoded text samples taken out
for the same reason.

## The second known-answer test set (26 December 2026)

Used in [BENCHMARK2.md](BENCHMARK2.md), [BENCH2-RUN.md](BENCH2-RUN.md) and [BENCH2-SCORE.md](BENCH2-SCORE.md).

| What | Source |
|---|---|
| C. Iuli Caesaris De Bello Gallico, I-IV (Latin) | Project Gutenberg, https://www.gutenberg.org/ebooks/218 , public domain in the USA |
| Apicii librorum X qui dicuntur De re coquinaria quae extant (Latin) | Project Gutenberg, https://www.gutenberg.org/ebooks/16439 , public domain in the USA |
| Confessiones (Augustine) (Latin) | Project Gutenberg, https://www.gutenberg.org/ebooks/33849 , public domain in the USA |
| Meditationes de prima philosophia (Descartes) (Latin) | Project Gutenberg, https://www.gutenberg.org/ebooks/23306 , public domain in the USA |
| Prodromus Florae Norfolkicae (Endlicher, 1833), a plant catalogue (Latin) | Project Gutenberg, https://www.gutenberg.org/ebooks/41255 , public domain in the USA |
| La Divina Commedia di Dante: Complete (Italian) | Project Gutenberg, https://www.gutenberg.org/ebooks/1000 , public domain in the USA |
| Orlando Furioso (Ariosto) (Italian) | Project Gutenberg, https://www.gutenberg.org/ebooks/3747 , public domain in the USA |
| La mandragola - La Clizia - Belfagor (Machiavelli) (Italian) | Project Gutenberg, https://www.gutenberg.org/ebooks/56498 , public domain in the USA |
| Il libro della cucina del sec. XIV (Italian) | Project Gutenberg, https://www.gutenberg.org/ebooks/33954 , public domain in the USA |
| Don Quijote (Cervantes), part 1 (Spanish) | Project Gutenberg, https://www.gutenberg.org/ebooks/2000 , public domain in the USA |
| Vida de Lazarillo de Tormes (Spanish) | Project Gutenberg, https://www.gutenberg.org/ebooks/320 , public domain in the USA |
| Discours de la methode and the Meditations in French (Descartes, Cousin edition) (French) | Project Gutenberg, https://www.gutenberg.org/ebooks/13846 , public domain in the USA |
| Fables de La Fontaine (French) | Project Gutenberg, https://www.gutenberg.org/ebooks/56327 , public domain in the USA |
| Der abenteuerliche Simplicissimus (Grimmelshausen) (German) | Project Gutenberg, https://www.gutenberg.org/ebooks/55171 , public domain in the USA |
| Faust: Der Tragoedie erster Teil (Goethe) (German) | Project Gutenberg, https://www.gutenberg.org/ebooks/2229 , public domain in the USA |
| Die Leiden des jungen Werther, Band 1 (Goethe) (German) | Project Gutenberg, https://www.gutenberg.org/ebooks/2407 , public domain in the USA |
| Verhaal van het vergaan van het jacht de Sperwer (Hamel's journal, 1668) (Dutch) | Project Gutenberg, https://www.gutenberg.org/ebooks/11467 , public domain in the USA |
| Woordenlijst voor de spelling der Nederlandsche Taal (a spelling word list) (Dutch) | Project Gutenberg, https://www.gutenberg.org/ebooks/22722 , public domain in the USA |
| Tzel ha-Olam (Hebrew, printed Amsterdam 1733) (Hebrew) | Project Gutenberg, https://www.gutenberg.org/ebooks/61024 , public domain in the USA |
| Copy-and-change maker | A Python re-make of the method of Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999 ; their program, https://github.com/TorstenTimm/SelfCitationTextgenerator , is under the MIT licence (copyright 2019 Torsten Timm; licence text in `data/timm_schinner/LICENSE`). Their program was not run |
| Word lists used by the fixed workflow (`data/shelf3/`) | Latin, Italian, Hebrew and Finnish come from the public-domain texts already in `data/compare` (see the first table on this page). The German list is the decoded Copiale text, which has no stated licence, so `data/shelf3/german.txt` is not in this repository; fetch the source with the steps in [data/copiale/README.md](data/copiale/README.md) |

The Project Gutenberg licence header and footer were cut off when the test texts were made. The downloaded files, with the licence text kept, are in `data/benchmark2_key/raw/`; download links, sizes and SHA-256 checks are in `data/benchmark2_key/bench2_make.log`.

## Chant for the music test (26 December 2026)

Used in [MUSIC-PLAN.md](MUSIC-PLAN.md) and [MUSIC.md](MUSIC.md).

| What | Source |
|---|---|
| GregoBase Corpus v0.4 (Gregorian chant in gabc) | https://github.com/bacor/gregobasecorpus/releases/download/v0.4/gregobasecorpus-v0.4.zip (32,532,498 bytes, SHA-256 `d417a98471ba7dfdf988c27ced8a6cf3ef95110d82b6f05b11296e935e9b5bf4`), from https://github.com/bacor/gregobasecorpus , a research copy of GregoBase, https://gregobase.selapa.net/ . Licence CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/ . Not in this repository; fetch steps in [data/music/README.md](data/music/README.md) |
| The idea tested: two r/voynich posts by a forum poster | https://www.reddit.com/r/voynich/s/unFqhD7YGw and https://www.reddit.com/r/voynich/s/JJN9M7HguU . Their licence is not stated (forum posts, no text copied). They could not be read (access refused), so the poster's keys were not used |

## Zodiac-name test plan (26 December 2026)

Used in [ZODIAC-PLAN.md](ZODIAC-PLAN.md). Nothing new was downloaded for this plan.

| What | Source |
|---|---|
| Which signs the open zodiac pages show, and the later hand's month names beside them | René Zandbergen's description of quire 11, https://www.voynich.nu/q11/index.html , taken from memory of the page, not re-read for this plan |
| The traditional ruling planet of each sign | Ptolemy, Tetrabiblos, book 1, the traditional scheme as commonly given (general knowledge, no copy read) |
| Sign, month and planet names in eight languages | Written from general knowledge, no list downloaded; see the caveats in ZODIAC-PLAN.md |
| Fake text for the planted proof | Latin and Italian from the Project Gutenberg books in the first table on this page; German from the Copiale text listed above under "Word lists used by the fixed workflow" (not in this repository) |

## Panel round 13 (26 December 2026)

Used in [ROUND13.md](ROUND13.md). Nothing was downloaded. The books below were named by the panel as places to prove a
picture-and-text test first; none has been used yet. Links are general reference pages, checked to open on 26 December
2026.

| What | Source |
|---|---|
| The recipe-section counts (passages and jars) | TikTok channel "The Bridge Case Files", video "Did ChatGPT find a new lead in the Voynich Manuscript?", seen as screenshots on 26 December 2026, labelled AI-generated by its creator. No link yet; notes in [community/recipe-section-jars-and-passages.md](community/recipe-section-jars-and-passages.md) |
| The same word beside different plants on f99r and f99v | A Reddit user, credited in [community/same-word-different-images.md](community/same-word-different-images.md) |
| The Badianus Manuscript (1552), the yardstick in the video | https://en.wikipedia.org/wiki/Libellus_de_Medicinalibus_Indorum_Herbis |
| Tractatus de herbis | https://en.wikipedia.org/wiki/Tractatus_de_herbis |
| Pseudo-Apuleius herbal | https://en.wikipedia.org/wiki/Pseudo-Apuleius |
| Tacuinum sanitatis | https://en.wikipedia.org/wiki/Tacuinum_Sanitatis |
| Dioscorides, De materia medica (and the Vienna Dioscurides) | https://en.wikipedia.org/wiki/De_materia_medica , https://en.wikipedia.org/wiki/Vienna_Dioscurides |
| Gart der Gesundheit (printed 1485) | https://en.wikipedia.org/wiki/Gart_der_Gesundheit |
| Circa instans | https://en.wikipedia.org/wiki/Circa_Instans |
| The Carrara Herbal (Padua, about 1400) | Named by two models; no reference page checked |

- The Voynich Manuscript Voyager, by Jason Davies: https://www.jasondavies.com/voynich/ . A page viewer built on the Beinecke Library scans. Linked from the front page for readers; nothing from it is used in our tests.

## Outside descriptions of the pages (27 December 2026 UTC)

Used for the "What others say" lines in [PAGES.md](PAGES.md). Each line there is a short summary in our own words with a link to the exact page it was read on. Nothing was copied.

- voynich.nu, by René Zandbergen: the quire pages (one page of notes for each gathering of leaves) and the description of the manuscript, https://www.voynich.nu/ and https://voynich.nu/extra/sp_descr.html
- Jorge Stolfi's descriptive catalogue of the pages, with the contributors it credits: https://ic.unicamp.br/~stolfi/voynich/work/Notes/073/desc25e1.txt
- Wikipedia, "Voynich manuscript": https://en.wikipedia.org/wiki/Voynich_manuscript
- One post on Cipher Mysteries and one thread on the Voynich Ninja forum, linked beside the two pages they are used for (57v and 66r).

## Page photographs shown inside the pages list (27 December 2026 UTC)

Seven photographs of the open recipe pages (folios 88 recto; 88 verso and 89 recto; two of 89 verso; 100 recto; 100 verso and 101 recto; 101 verso) are kept in `docs/pages/` as smaller copies, at most 1,200 dots on the longer side, and shown in [PAGES.md](PAGES.md).

- Source: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046
- The library's notice on these images says their use may be subject to copyright law or other terms, and that the person using an image is responsible. The manuscript itself dates from the 1400s. If the library asks, these copies will be taken down and the links kept.
- No photograph of a held-back leaf is included.

## A readable herbal for proving the picture-and-text tests (27 December 2026 UTC)

| File | What it is | From | Terms |
|---|---|---|---|
| `data/herbal/gerard1633_parsed.json` | A compact copy, made by `src/gerard_parse.py`, of John Gerard's The Herball or Generall Historie of Plantes, 1633 edition (enlarged by Thomas Johnson): chapters, woodcut captions and running text | Typed text from the Text Creation Partnership (Early English Books Online TCP, Phase I), text A01622: https://github.com/textcreationpartnership/A01622 | Creative Commons 0 1.0 Universal (CC0, "no rights reserved"). The TCP asks for credit, given here with thanks. |

The downloaded XML file itself is not included in this public copy; it can be fetched from the link above. It was read
as data only, with entity declarations refused. Used in [GERARD-PROOF.md](GERARD-PROOF.md).

## Candidate base languages added 27 December 2026 (for the verbose-cipher round)

For the "which base language" tests, three more real-language corpora were added to `data/compare/`,
chosen by the manuscript's likely provenance (North Italian / Alpine crossroads). All are public domain or
openly licensed; each is labelled in its file name with its own era, which is not the manuscript's era.

- `greek_1904_iliad-translation.txt` — modern Greek, Alexandros Palles' translation of the Iliad, Project
  Gutenberg ebook 36248, https://www.gutenberg.org/ebooks/36248 (public domain). Stands in for Greek letter
  and word statistics; it is modern Greek, not the medieval/Byzantine Greek of the period.
- `czech_1920s_novel.txt` — Czech, a translation of Dostoyevsky ("Zapisky z mrtveho domu"), Project
  Gutenberg ebook 34225, https://www.gutenberg.org/ebooks/34225 (public domain). Modern Czech, not Old Czech.
- `arabic_classical_quran.txt` — classical Arabic, the Quran, Tanzil "simple-clean" text,
  https://tanzil.net/ . The Quran text from the Tanzil project is distributed under a Creative Commons
  Attribution 3.0 licence; credit to the Tanzil project as required. This is the only period-appropriate
  (classical) one of the three.

Each has a matching `.train.txt` (the first 85% of its words). These are comparison corpora only; no word in
any of them is given a Voynich meaning.

## One more candidate base language: French of the late 1300s (27 December 2026)

- `french_1370s_chronicle.txt` — French as written in the late 1300s (the end of Old French and the start of
  Middle French), from Jean Froissart's Chronicles, volume 3 of 13 (the years 1342 to 1346), edited by Siméon
  Luce. Project Gutenberg ebook 72385, https://www.gutenberg.org/ebooks/72385 (public domain in the USA). Only
  the main text is used; the editor's modern-French summary, the list of variant readings and the table of
  contents are left out. Letters are lower-cased, accents removed and punctuation dropped, as for the other
  texts. About 55,300 words. Its `.train.txt` is the first 85% of its words.

## More Latin books (27 December 2026)

Added so that a Latin language model can be built from one set of books and tested on another. All are Project
Gutenberg texts, public domain in the USA. The Gutenberg header and licence text are cut off; letters are
lower-cased, accents removed, punctuation and page numbers dropped. Editors' notes inside the text are not all
removed, so each file holds a little that is not the author's Latin.

| File in `data/compare/` | What it is | From | Words |
|---|---|---|---|
| `latin_1484_travel_vol2.txt` | Felix Fabri's pilgrim journal, volume 2, 1480s | https://www.gutenberg.org/ebooks/60772 | about 167,600 |
| `latin_1484_travel_vol3.txt` | The same, volume 3 | https://www.gutenberg.org/ebooks/63139 | about 189,000 |
| `latin_1310_trial.txt` | Records of the trial of the Templars, 1309 to 1311, volume 1, edited by Jules Michelet. Medieval legal Latin; the editor's short French preface is still in it | https://www.gutenberg.org/ebooks/22919 | about 203,700 |
| `latin_0400_confessions.txt` | Augustine, Confessions, about the year 400 | https://www.gutenberg.org/ebooks/33849 | about 128,900 |
| `latin_1521_medicine.txt` | Galen, On Temperaments, in Thomas Linacre's Latin translation printed in 1521. The English introduction is cut off | https://www.gutenberg.org/ebooks/58978 | about 30,200 |
| `latin_0400_cookery.txt` | Apicius, On Cookery: recipes, late Roman | https://www.gutenberg.org/ebooks/16439 | about 25,900 |
| `latin_0050bc_war.txt` | Julius Caesar, The Gallic War, books 1 to 4 | https://www.gutenberg.org/ebooks/218 | about 20,100 |

## Latin plant books (27 December 2026)

Both are from Latin Wikisource (https://la.wikisource.org). The works are ancient and medieval and in the public
domain; Wikisource's own transcription and layout are offered under the Creative Commons Attribution-ShareAlike
licence. Wiki markup is removed, letters are lower-cased and punctuation dropped.

| File in `data/compare/` | What it is | From | Words |
|---|---|---|---|
| `latin_0077_plants_pliny.txt` | Pliny the Elder, Natural History, books 12 to 27: trees, crops, garden plants and remedies made from plants, about the year 77 | https://la.wikisource.org/wiki/Naturalis_Historia | about 159,900 |
| `latin_1070_herbal_verse.txt` | "Macer Floridus", On the Powers of Herbs, by Odo of Meung, 1000s: the most copied medieval herbal. It is in verse | https://la.wikisource.org/wiki/De_viribus_herbarum | about 13,900 |

## Plant, medical and recipe books in other languages (27 December 2026)

Collected so that a language model can be built from the kind of text the manuscript's pictures suggest. Website
headers, editors' introductions and footnotes are cut as far as we could; letters are lower-cased and punctuation
dropped. Several are later than the Middle Ages because no older plain text with clear terms was found; the
"Caution" column says so.

| File in `data/compare/` | What it is | From | Terms, as the source states them | Words | Caution |
|---|---|---|---|---|---|
| `latin_0840_plants_hortulus.txt` | Walahfrid Strabo, Hortulus, a garden poem, about 840 | https://la.wikisource.org/wiki/Hortulus | Wikisource, Creative Commons Attribution-ShareAlike; the poem is out of copyright | about 2,800 | Verse; short |
| `italian_1350_recipes_cucina14.txt` | Il libro della cucina del secolo XIV, a Tuscan cookbook, edited by Francesco Zambrini, 1863 | https://www.gutenberg.org/ebooks/33954 | Project Gutenberg, public domain in the USA | about 11,300 | Editor lightly changed spellings |
| `italian_1585_plants_sassetti.txt` | Filippo Sassetti, Discorso sopra il cinnamomo, 1580s | https://it.wikisource.org/wiki/Discorso_sopra_il_cinnamomo | Italian Wikisource (Creative Commons Attribution-ShareAlike); the text is out of copyright | about 5,200 | About one plant only |
| `german_1350_recipes_guterspeise.txt` | Das Buoch von guoter Spise, about 1350, from the 1844 Stuttgart printing | https://de.wikisource.org/wiki/Das_Buoch_von_guoter_Spise | German Wikisource (Creative Commons Attribution-ShareAlike); the 1844 edition is out of copyright | about 8,000 | Middle High German |
| `french_1490_recipes_taillevent.txt` | Taillevent, Le Viandier, as printed about 1490 | https://www.gutenberg.org/ebooks/26567 | Project Gutenberg, public domain in the USA | about 13,600 | The year in the file name is our estimate |
| `french_1393_recipes_menagier.txt` | Le Ménagier de Paris, 1393: the cookery, menus and gardening parts, from the 1846 edition | https://www.gutenberg.org/ebooks/44070 | Project Gutenberg, public domain in the USA | about 45,000 | A few stray caption words at the end |
| `french_1771_plants_rousseau.txt` | Jean-Jacques Rousseau, Lettres élémentaires sur la botanique, written 1771 to 1773 | https://fr.wikisource.org/wiki/Lettres_%C3%A9l%C3%A9mentaires_sur_la_botanique | French Wikisource (Creative Commons Attribution-ShareAlike); the 1782 edition is out of copyright | about 15,700 | Much later than the manuscript |
| `greek_0065_plants_dioscorides.txt` | Dioscorides, De materia medica, about the year 65, Max Wellmann's edition | https://github.com/OpenGreekAndLatin/First1KGreek (file `data/tlg0656/tlg001/tlg0656.tlg001.1st1K-grc1.xml`) | Creative Commons Attribution-ShareAlike 4.0, stated in the file | about 94,600 | Ancient Greek; the file ends at the preface to book 5 and we have not checked why |
| `greek_0400bc_medicine_hippocrates.txt` | Hippocrates, On Ancient Medicine and Airs, Waters, Places, about 400 BC | https://github.com/PerseusDL/canonical-greekLit (files `data/tlg0627/tlg001` and `tlg002`) | Creative Commons Attribution-ShareAlike, stated in the files | about 13,000 | Ancient Greek; two short works |
| `hebrew_1180_medicine_maimonides-deot.txt` | Maimonides, Mishneh Torah, Laws of Dispositions, chapters 4 and 5 (health and diet), about 1180 | https://www.sefaria.org/Mishneh_Torah%2C_Human_Dispositions.4 | Sefaria, version "Wikisource Mishneh Torah", Creative Commons Attribution-ShareAlike | about 2,700 | Short; a health code, not a medical textbook |
| `czech_1877_recipes_trivaldova.txt` | Gabriela Trivaldová, Nová pražská kuchařka, a Prague cookbook, 1877 | https://cs.wikisource.org/wiki/Nov%C3%A1_pra%C5%BEsk%C3%A1_kucha%C5%99ka | Czech Wikisource, marked public domain (author died more than 70 years ago) | about 72,000 | Much later than the manuscript |

Looked for and not found as clean text with clear terms: the Salerno health poem (Regimen sanitatis Salernitanum),
Hildegard's Physica, the Herbal of Pseudo-Apuleius, Circa instans, the Antidotarium Nicolai, Maestro Martino's
cookbook, the Gart der Gesundheit, a French herbal, and any old Hebrew or Czech herbal.

## Printed herbals in Italian, German and French (27 December 2026)

Added because a check showed our Italian and German books named few of the plants suggested for the manuscript's
drawings (38 of 280 in Italian, 11 of 281 in German). All four come from scans at the Internet Archive
(https://archive.org), read off the page images by machine, so they hold reading errors: do not treat any single
word as reliable. In the Italian and French files the old long "s" had been read as "f"; a script put it back
(about 97 to 98 words in 100 right on a test). Indexes and website text are cut.

| File in `data/compare/` | What it is | From | Terms, as the item states them | Words |
|---|---|---|---|---|
| `italian_1568_plants_mattioli.txt` | Pietro Andrea Mattioli, I discorsi on the six books of Dioscorides, Venice 1568 | https://archive.org/details/gri_33125014246561 | "NOT_IN_COPYRIGHT" | about 708,000 |
| `german_1550_plants_roesslin.txt` | Eucharius Rösslin, Kreuterbuch, 1550 | https://archive.org/details/b12822978_0002 | Public Domain Mark | about 185,000 |
| `german_1611_plants_mattioli.txt` | Mattioli's herbal in German, edited by Joachim Camerarius, 1611 | https://archive.org/details/krauterbuch-1611 | No rights field; printed in 1611 | about 271,000 |
| `french_1557_plants_dodoens.txt` | Rembert Dodoens, Histoire des plantes, French translation, 1557 | https://archive.org/details/histoiredesplan00clusgoog | "NOT_IN_COPYRIGHT" | about 240,000 |

With these, 159 of the 242 plants missing in Italian and 140 of the 270 missing in German are now named. The
matching rule is loose (the start of a word), so the true figures are somewhat lower.

## Regional languages of northern Italy and its neighbours (27 December 2026)

Added because the written languages of the region around 1400 to 1500 were more than Latin and Tuscan. Texts
from the Internet Archive were read off page images by machine and hold reading errors. Editors' notes and
introductions are cut as far as we could. For the Wikisource texts we did not open each page's own licence line;
Wikisource's general terms are Creative Commons Attribution-ShareAlike, and the old texts are out of copyright.

| File in `data/compare/` | What it is | From | Terms, as the source states them | Words | Caution |
|---|---|---|---|---|---|
| `venetian_1453_chronicle_barbaro-constantinople.txt` | Nicolò Barbaro's diary of the siege of Constantinople, 1453 (1856 edition) | https://vec.wikisource.org/wiki/Giornale_dell%27assedio_di_Costantinopoli_1453 | Venetian Wikisource | about 25,300 | Some editor's headings may remain |
| `venetian_1387_law_mariegole-chioggia.txt` | Guild rule books from Chioggia and Venice, 1200s to 1400s | https://vec.wikisource.org/wiki/Mariegola_de_santa_Croce and three sister pages | Venetian Wikisource | about 6,500 | Rules: wording repeats |
| `venetian_1530_prose_sanudo-testament-chinazzo.txt` | Marin Sanudo's will (1530) and a fragment of Daniele Chinazzo's chronicle (1386) | https://vec.wikisource.org/wiki/Testamento_de_Marin_Sanudo | Venetian Wikisource | about 5,200 | Two texts joined; Latin legal phrases |
| `ligurian_1400_prose_genoese-studj-liguri.txt` | Genoese letters, a Passion story and a chronicle extract, 1300s and 1400s | https://it.wikisource.org/wiki/Studj_liguri/Il_dialetto_nei_primi_secoli/Testi | Italian Wikisource | about 10,900 | A few editor's lines may remain |
| `occitan_1356_prose_leys-d-amors-grammar.txt` | Las Leys d'Amors, volume 3, a grammar in Old Occitan, 1356 (Joseph Anglade's 1919 edition) | https://archive.org/details/lasleysdamorsanglade3 | Public Domain Mark | about 40,800 | A grammar: many word lists, some Latin |
| `german_1350_plants_megenberg-bavarian.txt` | Konrad von Megenberg, Buch der Natur, about 1350, Bavarian (Franz Pfeiffer's 1861 edition) | https://archive.org/details/b24880681 | Public Domain Mark | about 152,900 | Editor regularised the spelling |
| `spanish_1423_prose_villena-arte-cisoria.txt` | Enrique de Villena, Arte cisoria (carving at table), 1423 | https://archive.org/details/A041107 | Public Domain Mark | about 26,000 | Moderate scan |
| `spanish_1545_medicine_sevillana-medicina.txt` | Juan de Aviñón, Sevillana medicina, written about 1381, in the 1545 printing | https://archive.org/details/sevillanamedicin00juan | "NOT_IN_COPYRIGHT" | about 82,900 | Spelling of 1545, not 1381 |
| `spanish_1335_prose_conde-lucanor.txt` | Don Juan Manuel, El conde Lucanor, 1335 (1902 edition) | https://archive.org/details/ElLibroDePatronio1902 | Public Domain Mark | about 61,000 | Long "s" repaired by script |
| `catalan_1328_chronicle_muntaner.txt` | Ramon Muntaner, Crònica, 1325 to 1328 (1886 edition) | https://archive.org/details/arxiuhistorich-textoimpreso | Public Domain Mark | about 222,300 | A few garbled words |
| `catalan_1490_prose_tirant-lo-blanch-ch1-78.txt` | Joanot Martorell, Tirant lo Blanch, chapters 1 to 78 | https://ca.wikisource.org/wiki/Tirant_lo_Blanch_(1873-1905) | Catalan Wikisource | about 66,800 | About a sixth of the book |

Not found as free, clean text: the Venetian cookbook (Libro per cuoco), Sanudo's diaries, any Occitan recipe or
medical text, the Catalan cookbook Sent Soví. Not yet searched: Lombard, Emilian, Piedmontese, Friulian, Ladin,
Slovene, Judeo-Italian, Yiddish.

## Line-by-line transcriptions of real medieval manuscripts (for the real scribes plan)

Used only for counts of how paragraphs end ([SCRIBES-PLAN.md](SCRIBES-PLAN.md)). The files themselves are not copied into this repository.

- CREMMA Medieval collection (BnF fr. 412, the *Sept Sages* pages, KBR 9232), https://github.com/HTR-United/cremma-medieval, licence CC BY 4.0. Transcribed by Ariane Pinche, Prunelle Deleville, Camille Carnaille, Sophie Lecomte, Aminoel Meylan and Simone Ventura.
- "Towards a general open dataset and model for late medieval Castilian text recognition", by Matthias Gille Levenson, https://doi.org/10.5281/zenodo.7386489, licence CC BY-NC-SA 4.0.
- "Diplomatic HTR ground truth dataset for an Early New High German transcription model (15th century), Version 2", by Adam Piotr Juszczak and Frederik Skidzun, https://zenodo.org/records/21257167, licence CC BY 4.0.

## Page viewer linked from the eye-check sheet

- Voynich Manuscript Voyager, by Jason Davies, https://www.jasondavies.com/voynich/ (links only; nothing copied).

## Made-up Voynich books used in Round 29 (downloaded 28 December 2026)

| What | Maker | Terms |
|---|---|---|
| [The skribe](https://github.com/quimqu/voynich-scribe), a program that writes a whole made-up book | Quim Quadrada | MIT |
| [Copying is all you need](https://doi.org/10.5281/zenodo.25258711), the paper, and [its program](https://doi.org/10.5281/zenodo.25258611) | Andrey Markelov | paper CC BY 4.0, program MIT |
| [Naibbe cipher](https://github.com/greshko/naibbe-cipher), its published cipher text as packed with the program above | Michael A. Greshko | free licence, credit needed |
| [Table file of the Naibbe cipher](https://github.com/greshko/naibbe-cipher/blob/main/references/naibbe_tables.csv), for Round 32 | Michael A. Greshko | MIT |
| [voynich-boundary-analysis](https://github.com/Lexxx-Pro/voynich-boundary-analysis), read but not run (needs a table we do not have) | Lexxx-Pro | MIT |
| [voynich-decipherment-tests](https://github.com/coforfe/voynich-decipherment-tests), read but not run (needs the same table) | coforfe | code MIT, text CC BY 4.0 |

The files themselves are not copied here. The fingerprint of every book we made with them is in [list.json](data/outside/fakebooks/list.json).

## Real ciphers and shortenings of the 1400s, for the key search in Round 36 (28 December 2026)

| What | Maker | Terms | Used? |
|---|---|---|---|
| [The rules of Cicco Simonetta for breaking secret writing](https://www.gutenberg.org/ebooks/28227), Pavia, 1474 | Cicco Simonetta; edited by P.-M. Perret; typed by the Online Distributed Proofreading Team from images of the Bibliothèque nationale de France | Project Gutenberg licence | Downloaded |
| [Latin and Italian shortenings, typed from the Lexicon Abbreviaturarum (1928)](https://www.adfontes.uzh.ch/en/ressourcen/abkuerzungen/cappelli-daten-zum-download) | Adriano Cappelli; typed by volunteers for Ad fontes, University of Zurich | [open use](https://opendata.swiss/en/dataset/latin-abbreviations-contained-in-adriano-cappellis-lexicon-abbreviaturarum) | Not yet: their site could not be reached |
| [Description of keys from 1379 to about 1475](https://ciphermysteries.com/2016/07/06/fifteenth-century-cryptography) | Nick Pelling, Cipher Mysteries | read only, not copied | For the usual shape of a key: how many signs each letter had |
| [DECODE, a collection of old ciphers and keys](https://de-crypt.org) | the DECRYPT project | terms for reuse not stated | Looked at only; nothing copied |

Page photographs: on 28 December 2026 we downloaded the last 37 pictures we were missing (leaves 6, 8, 18, 19, 31, 32, 36, 42, 44 to 51, 99 and 102) from [Yale University Library](https://collections.library.yale.edu/catalog/2002046), Beinecke Rare Book and Manuscript Library, MS 408. They are for the picture matching cards and are not kept in this repository.

Celsus, On Medicine (Latin), used in some made-up books: we kept no record of where our copy came from. The [Perseus Digital Library](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.02.0141) holds a text that opens with the same words.

The word cube (`cube/`): drawn with [three.js](https://threejs.org) (MIT licence), in the letters [Atkinson Hyperlegible](https://www.brailleinstitute.org/freefont) by the Braille Institute. Word places come from the typed copy by [Zandbergen and Landini](https://www.voynich.nu/transcr.html).

Laying one graph of words over another (`src/word_match.py`, `src/round51_proof.py`): the FAQ method of Vogelstein and others, [Fast Approximate Quadratic Programming for Graph Matching](https://doi.org/10.1371/journal.pone.0121002), 2015, written again by us.

What the letters with flair could be (`weights/flair_ideas.json`), read by an AI on 29 December 2026: [Emma May Smith, 2015](https://agnosticvoynich.wordpress.com/2015/06/24/linefirst-transformations-gallows/); [Emma May Smith, 2021](https://agnosticvoynich.wordpress.com/2021/08/16/some-grove-words-are-valid/); [J. K. Petersen, 2016](https://voynichportal.com/2016/03/11/more-about-those-puzzling-pilcrows/); [Tavi Stafford, 2022](https://ceur-ws.org/Vol-3313/paper13.pdf); [Forum member dashstofsk, 2025](https://www.voynich.ninja/printthread.php?tid=4741); [Philip Neal, comment, 2015](https://ciphermysteries.com/?p=7265); [Nick Pelling, 2020, after Philip Neal](https://ciphermysteries.com/?p=12559); [Lisa Fagin Davis, forum post, 2020](https://www.voynich.ninja/archive/index.php/thread-3156-3.html); [Koen G on the Voynich Ninja forum, 2026](https://www.voynich.ninja/archive/index.php/thread-5386.html); [-JKP- on the Voynich Ninja forum, 2020](https://www.voynich.ninja/archive/index.php/thread-3156-2.html); [Emma May Smith, 2021](https://agnosticvoynich.wordpress.com/2021/08/01/can-we-unpack-bench-gallows-no/); [Emma May Smith, 2015](https://agnosticvoynich.wordpress.com/2015/09/21/bench-gallows/); [Prescott Currier, 1976](https://voynich.nu/extra/curr_main.html); [Patrick Feaster, 2022](https://ceur-ws.org/Vol-3313/paper12.pdf); [-JKP- on the Voynich Ninja forum, 2020](https://www.voynich.ninja/printthread.php?tid=3429); [Rene Zandbergen, forum post, 2025, reporting Glen Claston](https://www.voynich.ninja/archive/index.php/thread-4634-2.html); [Patrick Feaster, 2021](https://griffonagedotcom.wordpress.com/2021/08/18/rightward-and-downward-in-the-voynich-manuscript/); [Emma May Smith, forum post, 2018](https://www.voynich.ninja/printthread.php?tid=2440); [Rene Zandbergen, undated web page](https://voynich.nu/writing.html); [St Gallen abbey district, about 2020 (in German)](https://www.stiftsbezirk.ch/userdata/Stiftsbezirk/Eintauchen/Virtuelles%20Entdecken/Herangezoomt%20Stiftsarchiv/03-antwort-2.pdf); [Nick Pelling, 2009 (the 1931 rejection of Newbold is from https://en.wikipedia.org/wiki/Voynich_manuscript)](https://ciphermysteries.com/2009/11/11/voynichese-biliteral-cipher).

## Medieval Latin added for Rounds 59 and 60 (downloaded 29 December 2026)

| What | Maker | Terms |
|---|---|---|
| [CREMMA Medii Aevi](https://github.com/HTR-United/cremma-medieval-lat) ([DOI](https://doi.org/10.5281/zenodo.7013436)): medieval Latin manuscripts typed with every shortening sign kept. We used 5 medical and 4 school manuscripts as `latin_1250_medicine_shorthand` and `latin_1300_school_shorthand` | Thibault Clérice, Alix Chagué and Malamatenia Vlachou-Efstathiou | CC0, as stated in the paper in that repository |
| Isidore of Seville, [Etymologies](https://la.wikisource.org/wiki/Etymologiarum_libri_XX), books 4 and 17, about 630, as `latin_0630_plants_medicine_isidore` | Latin Wikisource, from the edition of W. M. Lindsay, 1911 | CC BY-SA 4.0; the work is out of copyright |

The texts are not copied into this repository.

**Round 63, first step (29 December 2026).** The Naibbe cipher by Michael A. Greshko: its table, its Pliny text and its code read as text (MIT licence), https://github.com/greshko/naibbe-cipher , paper https://doi.org/10.1080/01611194.2025.2566408 . None of its code was run. The idea that the last sign picks the next table, afresh on each line: Lexxx-Pro, https://github.com/Lexxx-Pro/voynich-boundary-analysis .

**Round 63, the key search (30 December 2026).** Earlier work on the method, read as web pages only, nothing copied: Amrapali Dhavare, Richard M. Low and Mark Stamp, Efficient cryptanalysis of homophonic substitution ciphers, Cryptologia 37(3), 2013, https://www.tandfonline.com/doi/abs/10.1080/01611194.2013.797041 (abstract only); the voynich-testbench by Frostbyrne, https://github.com/Frostbyrne/voynich-testbench (front page only). Reviews by GPT, Gemini, Grok and Claude models.

**Round 66, the lists of single signs (30 December 2026).** The letters on 1r: Lisa Fagin Davis, Multispectral Imaging and the Voynich Manuscript, 2024, https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/ (pairs read off the picture of the table; no picture copied). Earlier work on the lists, read as web pages only: the Czech project at https://voynich.rfox.eu/site/d/docs/pozorovani/cisla.html and https://voynich.rfox.eu/site/d/remotefox/remotefox_f57v_cipher_machine.html .

**The 1978 survey, added to the map (30 December 2026).** M. E. D'Imperio, The Voynich Manuscript: An Elegant Enigma, National Security Agency, 1978, a public US government report, read from the scan at https://archive.org/details/DTIC_ADA070618 . The map gained 119 entries and 285 links from it, each giving the book page. An AI read the scan; the works it reports (Tiltman, the Friedmans, Currier, Krischer, Sacco 1947, Meister 1906 and others) are known to us only through her account. Nothing of the scan is copied here. Thanks to a reader who pointed us to it.

**The ciphers of about 1400 (30 December 2026).** Read by an AI for [CIPHERS-1400.md](CIPHERS-1400.md): Luigi Sacco, Un primato italiano: la crittografia nei secoli XV e XVI, 1947, https://archive.org/details/il-primato-italiano-di-crittografia-testo ; Aloys Meister, Die Geheimschrift im Dienste der päpstlichen Kurie, 1906, https://archive.org/details/diegeheimschrift00meis ; Nick Pelling, Fifteenth century cryptography, 2016, https://ciphermysteries.com/2016/07/06/fifteenth-century-cryptography . Nothing is copied from them. Fontana's sign alphabet is known to us from one page of Horst Kranz's English edition of Fontana's picture book, which cites Bernhard Bischoff's survey of 1954 (MIÖG 62); a reader sent the page, and the same reader's chart on copying and the tie is noted in [COMMUNITY.md](COMMUNITY.md).

## Texts added on 31 December 2026 (none is copied into this repository)

**A real cipher book to compare with.** The Borg cipher, Vatican Library, Borg.lat.898, a book of medicine of about the 1600s written in cipher, with its Latin answer. Typed copy and corrected Latin: https://www.su.se/download/18.6856063019d24ef3ecb1117/1774944956220/transcription-0001r-0204v.txt and https://www.su.se/download/18.6856063019d24ef3ecb111e/1774945344171/corrected-Latin-translation.txt (Stockholm University). As far as we know it was read by Nada Aldarrab, Kevin Knight and Beáta Megyesi. No terms of use are stated, so we keep the files private.

**Two cipher letters of the papal state office**, Portugal 1535 and Spain 1539, typed copies offered with a challenge at https://mysterytwister.org/ . No terms of use are stated, so we keep the files private.

**Shortened Latin, for Round 70.** Registers and books typed as the clerks wrote them: https://github.com/HTRogene/latin and https://github.com/HTRomance-Project/medieval-latin , both Creative Commons Attribution 4.0.

**Recipe, pharmacy and plant books in Latin**, used to list words for actions, tools and amounts: the Antidotarium Nicolai in the edition of W. S. van den Berg, 1917, at https://www.dbnl.org/ ; the Liber de coquina and the Tractatus de modo preparandi, typed copies of the University of Giessen; the Alchemical Herbal from the language bank of Jorge Stolfi; the Collectio Salernitana, volume 2, edited by Salvatore De Renzi, 1853, https://archive.org/details/b24758346_0002 . Kept private where the terms ask for it.

**The end of one word and the start of the next (added 1 January 2027).** Our loop of 31 December 2026 arrived at a finding others made first: [Prescott Currier's papers of 1976](https://www.voynich.nu/extra/curr_main.html) describe limits on which sign may end one word and begin the next, and Emma May Smith and Marco Ponzi measured it in "Glyph combinations across word breaks in the Voynich manuscript", Cryptologia 43(6), 2019 (we read the abstract and [a discussion of it](https://www.voynich.ninja/printthread.php?tid=2808), not the full paper). The idea that a table and a card with holes could make such text with no message is Gordon Rugg's, "An elegant hoax? A possible solution to the Voynich manuscript", Cryptologia 28(1), 2004 (not read; known to us from summaries).


**The five scribes.** Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript", Manuscript Studies 5(1), 2020: https://doi.org/10.1353/mns.2020.0011 . We read the abstract and used the hand labels as they stand in the typed copy; we did not check her attributions. Used on 2 January 2027 to slice the text by scribe.

## Texts in many languages, used to compare with the book

Listed 1 January 2027: 120 texts. We use them only for counts (how letters and words follow one another); none is copied here. More are being added.

| Our name for it | What it is | Where it came from | Terms |
|---|---|---|---|
| akkadian_0670bc_letters_saa-scholars | Neo-Assyrian Akkadian: letters from Assyrian scholars (astrologers, diviners, physicians, exorcists) to Esarhaddon and Ashurbanipal; State Archives of Assyria volume 10, normalised | https://oracc.museum.upenn.edu/saao/saa10/ (JSON: https://oracc.museum.upenn.edu/json/saao-saa10.zip) | CC0 (the ORACC JSON metadata says: 'This data is released under the CC0 license'); credit to State Archives of Assyria online (ORACC) |
| akkadian_0715bc_letters_saa-sargon-correspondence | Neo-Assyrian Akkadian: letters to and from Sargon II, king of Assyria (721-705 BC), from Assyria and the west and from the north and east; State Archives of Assyria volumes 1 and 5, normalised | https://oracc.museum.upenn.edu/saao/saa01/ and https://oracc.museum.upenn.edu/saao/saa05/ (JSON: https://oracc.museum.upenn.edu/json/saao-saa01.zip, saao-saa05.zip) | CC0 (the ORACC JSON metadata says: 'This data is released under the CC0 license'); credit to State Archives of Assyria online (ORACC) |
| arabic_1025_medicine_ibn-sina-qanun | Medieval Arabic prose: al-Qanun fi al-Tibb (The Canon of Medicine) by Ibn Sina (Avicenna), finished about 1025, five books of medical theory, simples, diseases, fevers and compound drugs; Arabic script, vowel marks and tatweel dropped | https://raw.githubusercontent.com/OpenITI/RELEASE/master/data/0428IbnSina/0428IbnSina.QanunFiTibb/0428IbnSina.QanunFiTibb.Shamela0010706-ara1.completed | CC BY-NC-SA 4.0 (non-commercial, share-alike), the licence of the OpenITI RELEASE corpus per http://openiti.org/documentation/ ; the underlying Shamela text is a public digital library text with no licence of its own. Non-commercial use only. |
| arabic_1355_travel_ibn-battuta-rihla | Medieval Arabic prose: the Rihla (Tuhfat al-Nuzzar), the travels of Ibn Battuta across Africa, Asia and Europe, dictated in 1355 to Ibn Juzayy; Arabic script, vowel marks and tatweel dropped | https://raw.githubusercontent.com/OpenITI/RELEASE/master/data/0779IbnBattuta/0779IbnBattuta.Rihla/0779IbnBattuta.Rihla.Shamela0012009-ara1 | CC BY-NC-SA 4.0 (non-commercial, share-alike), the licence of the OpenITI RELEASE corpus per http://openiti.org/documentation/ ; the underlying Shamela text is a public digital library text with no licence of its own. Non-commercial use only. |
| arabic_classical_quran | classical Arabic, the Quran | https://tanzil.net/ | Creative Commons Attribution 3.0, credit to the Tanzil project |
| basque_1643_religion_axular-gero-part2 | Basque (Labourdin, original 17th-century spelling): Axular (Pedro Agerre), Gero ('Afterwards'), a devotional treatise against putting off repentance, Bordeaux 1643; chapters 12 to 60 | https://eu.wikisource.org/wiki/Gero (read with https://eu.wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&redirects=1&format=json&titles=Gero) | Basque Wikisource (Wikisource text is under Creative Commons Attribution-ShareAlike; the page states no other licence); the 1643 text is public domain |
| breton_1880_religion_quere-sermons | Breton (Leon dialect, older Gonidec-style spelling): sermons of the priest Jean Quere (1824 to 1898), preached mostly about 1860 to 1890, collected and printed by Abbe Jezegou in 1906 (book 1 of the Sarmoniou an Aotrou Quere) | https://www.gutenberg.org/ebooks/23685 (text: https://www.gutenberg.org/cache/epub/23685/pg23685.txt) | Project Gutenberg licence (public domain in the United States; free to copy and reuse), stated in the Gutenberg header of the file; the 1906 print is out of copyright |
| catalan_1328_chronicle_muntaner | Ramon Muntaner, Crònica, 1325 to 1328 (1886 edition) | https://archive.org/details/arxiuhistorich-textoimpreso | Public Domain Mark |
| catalan_1490_prose_tirant-lo-blanch-ch1-78 | Joanot Martorell, Tirant lo Blanch, chapters 1 to 78 | https://ca.wikisource.org/wiki/Tirant_lo_Blanch_(1873-1905) | Catalan Wikisource |
| cherokee_1860_religion_new-testament | Cherokee: the New Testament in the Cherokee syllabary (Sequoyah's script), a 19th-century translation (printed in the 1850s-60s; the file does not name the edition) | https://github.com/christos-c/bible-corpus (file bibles/Cherokee-NT.xml; https://raw.githubusercontent.com/christos-c/bible-corpus/master/bibles/Cherokee-NT.xml) | Repository licence CC0 1.0 (the LICENSE file of https://github.com/christos-c/bible-corpus); the file's own header says availability 'free' and names the source site (gospelgo.com). The age and copyright of the underlying translation is not stated in the file: the Cherokee New Testament in the syllabary was printed in the 19th century and is out of copyright, but the file does not name the edition. |
| classical-armenian_0480_history_khorenatsi-history-of-armenia | Classical Armenian (Grabar): the History of the Armenians by Movses Khorenatsi (traditionally 5th century, in three books), in Armenian script | https://hy.wikisource.org/wiki/Պատմութիւն_հայոց | Armenian Wikisource text, Creative Commons Attribution-ShareAlike (the wiki's licence, stated in the page footer: CC BY-SA 4.0); the medieval text is public domain |
| classical-chinese_0100bc_history_shiji | Classical Chinese: the Shiji (Records of the Grand Historian) of Sima Qian, about 100 BC, in traditional characters, one space between every character | https://www.gutenberg.org/ebooks/24226 (plain text: https://www.gutenberg.org/cache/epub/24226/pg24226.txt) | Project Gutenberg licence (free to copy and reuse; the text is public domain in the United States); the ancient text is public domain |
| classical-chinese_0600bc_verse_shijing | Classical Chinese: the Shijing (Book of Songs), 305 songs collected about 1000-600 BC, in traditional characters, one space between every character | https://www.gutenberg.org/ebooks/23873 (plain text: https://www.gutenberg.org/cache/epub/23873/pg23873.txt) | Project Gutenberg licence (free to copy and reuse); the ancient text is public domain |
| classical-nahuatl_1577_plants_florentine-codex-book-11 | Classical Nahuatl: the Florentine Codex, Book 11 'Earthly Things' (animals, birds, fishes, trees, herbs, stones and peoples of New Spain, with their uses in medicine), Nahuatl column, collected by Bernardino de Sahagun and his Nahua students about 1560-1577; in Latin letters as the manuscript spells them | https://zenodo.org/records/7213020 (file 'Book 11 - Earthly Things.txt'; https://doi.org/10.5281/zenodo.7213020) | Creative Commons Attribution 4.0 (CC BY 4.0), as the Zenodo record states ('license: cc-by-4.0'); the 16th-century text is public domain |
| coptic-sahidic_0450_religion_shenoute-acephalous-22 | Sahidic Coptic: Acephalous Work 22 by Shenoute, abbot of the White Monastery (died about 465), sermon-letters to his monks; in Coptic letters | https://github.com/CopticScriptorium/corpora/tree/master/shenoute-a22/shenoute.a22_TEI (twelve TEI files, listed in the tool's docstring) | CC BY 4.0 (the README of shenoute-a22 says: 'All the documents are licensed CC-BY 4.0'; each file's header names the licence CC-BY 4.0); credit to Coptic Scriptorium |
| cornish_1400_verse_origo-mundi | Middle Cornish: Origo Mundi ('The Origin of the World'), the first play of the Ordinalia, a mystery play of 2846 seven-syllable lines on Creation to the building of Solomon's temple, written about 1400; in Norris's 1859 spelling of the manuscript (u written v) | https://wikisource.org/wiki/Origo_Mundi (read with https://wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&redirects=1&format=json&titles=Origo Mundi) | Wikisource (text under Creative Commons Attribution-ShareAlike; the page states no other licence); the 15th-century play and the 1859 edition are out of copyright |
| cornish_1400_verse_pascon-agan-arluth | Middle Cornish: Pascon agan Arluth ('The Passion of Our Lord'), an anonymous poem of 259 stanzas of eight lines, written about 1375 to 1400; in the spelling of the manuscript edition | https://wikisource.org/wiki/Passion_Poem (page 'Pascon Agan Arluth'), read through the MediaWiki API (https://wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&redirects=1&titles=Passion Poem) | Creative Commons Attribution-ShareAlike (Wikisource: 'Text is available under the Creative Commons Attribution-ShareAlike License'); the 14th-century poem itself is public domain |
| cornish_1400_verse_passio-christi | Middle Cornish: Passio Christi ('The Passion of Christ'), the second play of the Ordinalia, a mystery play of 3242 lines on the temptation, the entry into Jerusalem and the Passion, written about 1400; in Norris's 1859 spelling of the manuscript | https://wikisource.org/wiki/Passio_Christi (read with https://wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&redirects=1&format=json&titles=Passio Christi) | Wikisource (text under Creative Commons Attribution-ShareAlike; the page states no other licence); the 15th-century play and the 1859 edition are out of copyright |
| cornish_1400_verse_resurrexio-domini | Middle Cornish: Resurrexio Domini ('The Resurrection of the Lord'), the third play of the Ordinalia, a mystery play of 2646 lines on the burial, the harrowing of hell and the resurrection, written about 1400; in Norris's 1859 spelling of the manuscript | https://wikisource.org/wiki/Resurrexio_Domini (read with https://wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&redirects=1&format=json&titles=Resurrexio Domini) | Wikisource (text under Creative Commons Attribution-ShareAlike; the page states no other licence); the 15th-century play and the 1859 edition are out of copyright |
| czech_1877_recipes_trivaldova | Gabriela Trivaldová, Nová pražská kuchařka, a Prague cookbook, 1877 | https://cs.wikisource.org/wiki/Nov%C3%A1_pra%C5%BEsk%C3%A1_kucha%C5%99ka | Czech Wikisource, marked public domain (author died more than 70 years ago) |
| czech_1920s_novel | Czech, a translation of Dostoyevsky ("Zapisky z mrtveho domu") | https://www.gutenberg.org/ebooks/34225 | Project Gutenberg, public domain in the USA |
| estonian_1853_verse_kalevipoeg | Estonian: Kalevipoeg, the national epic in twenty songs by Friedrich Reinhold Kreutzwald, composed 1853-1861, in the older spelling | https://et.wikisource.org/wiki/Kalevipoeg (pages Kalevipoeg/Sissejuhatuseks and Kalevipoeg/I to Kalevipoeg/XX; each fetched as https://et.wikisource.org/w/index.php?title=PAGE&action=raw and joined into one file, each page started by a line '@@@PAGE name') | Creative Commons Attribution-ShareAlike (Estonian Wikisource, footer of every page: 'Creative Commonsi litsentsile'); Kreutzwald died in 1882, so the text itself is public domain |
| finnish_1849_verse | Kalevala. The "unlike" text: another language family | https://www.gutenberg.org/ebooks/7000 | Project Gutenberg, public domain in the USA |
| french_1370s_chronicle | French as written in the late 1300s (the end of Old French and the start of Middle French), from Jean Froissart's Chronicles, volume 3 of 13 (the years 1342 to 1346), edited by Siméon Luce. Project Gutenberg ebook 72385 | https://www.gutenberg.org/ebooks/72385 | Project Gutenberg, public domain in the USA |
| french_1393_recipes_menagier | Le Ménagier de Paris, 1393: the cookery, menus and gardening parts, from the 1846 edition | https://www.gutenberg.org/ebooks/44070 | Project Gutenberg, public domain in the USA |
| french_1490_recipes_taillevent | Taillevent, Le Viandier, as printed about 1490 | https://www.gutenberg.org/ebooks/26567 | Project Gutenberg, public domain in the USA |
| french_1557_plants_dodoens | Rembert Dodoens, Histoire des plantes, French translation, 1557 | https://archive.org/details/histoiredesplan00clusgoog | "NOT_IN_COPYRIGHT" |
| french_1771_plants_rousseau | Jean-Jacques Rousseau, Lettres élémentaires sur la botanique, written 1771 to 1773 | https://fr.wikisource.org/wiki/Lettres_%C3%A9l%C3%A9mentaires_sur_la_botanique | French Wikisource (Creative Commons Attribution-ShareAlike); the 1782 edition is out of copyright |
| geez_0450_religion_jubilees | Classical Ge'ez: the Book of Jubilees (Kufale), the Ethiopic version of a Jewish work of about 150 BC, translated into Ge'ez by about the 5th-6th century; in Ethiopic script, 50 chapters | https://github.com/BetaMasaheft/Works/blob/master/1001-2000/LIT1697Jubilees.xml (raw: https://raw.githubusercontent.com/BetaMasaheft/Works/HEAD/1001-2000/LIT1697Jubilees.xml) | CC BY-SA 4.0 (the file's header says: 'This file is licensed under the Creative Commons Attribution-ShareAlike 4.0'; the transcription by Ran HaCohen 'has also been made available under the same licence'); credit to Beta Masaheft and Ran HaCohen |
| georgian_1250_chronicle_istoriani-da-azmani | Old Georgian: 'Istoriani da azmani sharavandedtani', the anonymous chronicle of Queen Tamar's reign (about 1184-1213, written soon after 1213), part of the Georgian Chronicles (Kartlis Tskhovreba); in Georgian script | https://ka.wikisource.org/wiki/"ისტორიანი_და_აზმანი_შარავანდედთანი"_(2008) | Georgian Wikisource text, Creative Commons Attribution-ShareAlike (the wiki's licence, stated in the page footer: CC BY-SA 4.0); the medieval text is public domain |
| german_1350_plants_megenberg-bavarian | Konrad von Megenberg, Buch der Natur, about 1350, Bavarian (Franz Pfeiffer's 1861 edition) | https://archive.org/details/b24880681 | Public Domain Mark |
| german_1350_recipes_guterspeise | Das Buoch von guoter Spise, about 1350, from the 1844 Stuttgart printing | https://de.wikisource.org/wiki/Das_Buoch_von_guoter_Spise | German Wikisource (Creative Commons Attribution-ShareAlike); the 1844 edition is out of copyright |
| german_1464_building | Endres Tucher's building-works book, Nuremberg, 1464 on | https://www.gutenberg.org/ebooks/48689 | Project Gutenberg, public domain in the USA |
| german_1550_plants_roesslin | Eucharius Rösslin, Kreuterbuch, 1550 | https://archive.org/details/b12822978_0002 | Public Domain Mark |
| german_1611_plants_mattioli | Mattioli's herbal in German, edited by Joachim Camerarius, 1611 | https://archive.org/details/krauterbuch-1611 | No rights field; printed in 1611 |
| gothic_0360_religion_wulfila-bible | Gothic: the surviving parts of Wulfila's Bible (Gospels, Paul's letters, Nehemiah fragments, about 360) and the Skeireins (a commentary on John, about 520), in the standard Latin transliteration of Streitberg's edition | https://www.wulfila.be/gothic/text/derived/gotica.txt (Project Wulfila, University of Antwerp; the TEI master is at https://www.wulfila.be/gothic/text/data/edition.xml) | 'This digital edition is freely available for non-commercial use, provided that appropriate credit is given to the project' (header of gotica.txt); the project's copyright page adds that the texts 'are based on historical works in the public domain' (https://www.wulfila.be/project/copyright/). Credit: Project Wulfila, University of Antwerp. |
| greek_0065_plants_dioscorides | Dioscorides, De materia medica, about the year 65, Max Wellmann's edition | https://github.com/OpenGreekAndLatin/First1KGreek | Creative Commons Attribution-ShareAlike 4.0, stated in the file |
| greek_0080_religion_new-testament-sblgnt | Koine Greek: six books of the New Testament (Matthew, Luke, John, Acts, Romans, 1 Corinthians), about 50-100, in the SBL Greek New Testament, in Greek letters without accents | https://github.com/LogosBible/SBLGNT (files data/sblgnt/text/Matt.txt, Luke.txt, John.txt, Acts.txt, Rom.txt, 1Cor.txt) | Creative Commons Attribution 4.0 International (CC BY 4.0); the repository's README says 'The SBLGNT is licensed under a Creative Commons Attribution 4.0 International License', copyright 2010 Society of Biblical Literature and Logos Bible Software |
| greek_0400bc_medicine_hippocrates | Hippocrates, On Ancient Medicine and Airs, Waters, Places, about 400 BC | https://github.com/PerseusDL/canonical-greekLit | Creative Commons Attribution-ShareAlike, stated in the files |
| greek_0630_chronicle_chronicon-paschale | Byzantine Greek: the Chronicon Paschale (Easter Chronicle, a world chronicle from Adam to 628), anonymous, about 630, in Greek letters without accents | https://github.com/OpenGreekAndLatin/First1KGreek (data/tlg2371/tlg001/tlg2371.tlg001.1st1K-grc1.xml) | Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0), stated in the file's <licence> ('Available under a Creative Commons Attribution-ShareAlike 4.0 International License') |
| greek_1148_history_anna-komnene-alexiad | Byzantine Greek: the Alexiad, a history of the emperor Alexios I Komnenos by his daughter Anna Komnene, written about 1148, in Greek letters without accents | https://github.com/OpenGreekAndLatin/First1KGreek (data/tlg2703/tlg001/tlg2703.tlg001.1st1K-grc1.xml) | Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0), stated in the file's <licence> |
| greek_1904_iliad-translation | modern Greek, Alexandros Palles' translation of the Iliad | https://www.gutenberg.org/ebooks/36248 | Project Gutenberg, public domain in the USA |
| hawaiian_1868_religion_bible | Hawaiian: Baibala Hemolele, the whole Bible in the missionaries' translation (first printed 1839, revised 1868), in the old spelling without the okina and the macron | https://github.com/BibleNLP/ebible (file corpus/haw-haw1868.txt with metadata/vref.txt; https://raw.githubusercontent.com/BibleNLP/ebible/main/corpus/haw-haw1868.txt and https://raw.githubusercontent.com/BibleNLP/ebible/main/metadata/vref.txt); source eBible.org, haw1868 | Public domain (eBible.org copyright page for haw1868: 'Public Domain'; the BibleNLP/ebible README says every text in it is public domain, permissively licensed or used with permission) |
| hebrew_1090_religion_rashi-genesis-commentary | Medieval Hebrew prose: Rashi's (Rabbi Solomon ben Isaac of Troyes) commentary on the book of Genesis, about 1090 to 1105, in Hebrew letters with the vowel points and accents dropped | https://www.sefaria.org/api/v3/texts/Rashi_on_Genesis?version=hebrew | Public Domain, as the Sefaria API states in the version's 'license' field (version: Pentateuch with Rashi's commentary by M. Rosenbaum and A.M. Silbermann, London, 1929-1934; source https://www.nli.org.il/he/books/NNL_ALEPH001969084) |
| hebrew_1180_medicine_maimonides-deot | Maimonides, Mishneh Torah, Laws of Dispositions, chapters 4 and 5 (health and diet), about 1180 | https://www.sefaria.org/Mishneh_Torah%2C_Human_Dispositions.4 | Sefaria, version "Wikisource Mishneh Torah", Creative Commons Attribution-ShareAlike |
| hebrew_1204_philosophy | Guide for the Perplexed, Ibn Tibbon's Hebrew, 1204; parts 1 and 2 | https://www.sefaria.org/Guide_for_the_Perplexed | marked Public Domain by Sefaria |
| hungarian_1725_letters_mikes-torokorszagi-levelek | Hungarian: the first 89 of Kelemen Mikes's 'Törökországi levelek' (Letters from Turkey, written from exile in Gallipoli, Drinápoly and Rodostó, 1717 to 1728), in Toldy's 1861 printing of the author's manuscript spelling | https://www.gutenberg.org/ebooks/43478 (text: https://www.gutenberg.org/cache/epub/43478/pg43478.txt) | Project Gutenberg licence (public domain in the United States; free to copy and reuse), stated in the Gutenberg header of the file; the 1861 printing and the 18th-century text are out of copyright |
| inuktitut_1913_religion_labrador-liturgy | Inuktitut (Labrador dialect, Moravian Latin spelling): the liturgy and hymn book of the Moravian Church in Labrador (Litanaiit Liturgiillo), Herrnhut 1913 | https://www.gutenberg.org/ebooks/27120 (text: https://www.gutenberg.org/cache/epub/27120/pg27120.txt) | Project Gutenberg licence: the eBook header says it may be copied and re-used with almost no restrictions; the 19th-century text is public domain |
| irish_1901_prose_cormac-ua-conaill | Irish (pre-1948 spelling, Roman type): Cormac Ua Conaill, a historical tale of the Desmond rebellion (1579 to 1583), by Patrick S. Dinneen (Athair Padraig Ua Duinnin), published 1901 | https://www.gutenberg.org/ebooks/79587 (text: https://www.gutenberg.org/cache/epub/79587/pg79587.txt) | Project Gutenberg licence (public domain in the United States; free to copy and reuse), stated in the Gutenberg header of the file; the 1901 print is out of copyright |
| italian_1350_recipes_cucina14 | Il libro della cucina del secolo XIV, a Tuscan cookbook, edited by Francesco Zambrini, 1863 | https://www.gutenberg.org/ebooks/33954 | Project Gutenberg, public domain in the USA |
| italian_1350s_chronicle | Matteo Villani's chronicle, volume 1, mid 1300s | https://www.gutenberg.org/ebooks/69898 | Project Gutenberg, public domain in the USA |
| italian_1568_plants_mattioli | Pietro Andrea Mattioli, I discorsi on the six books of Dioscorides, Venice 1568 | https://archive.org/details/gri_33125014246561 | "NOT_IN_COPYRIGHT" |
| italian_1585_plants_sassetti | Filippo Sassetti, Discorso sopra il cinnamomo, 1580s | https://it.wikisource.org/wiki/Discorso_sopra_il_cinnamomo | Italian Wikisource (Creative Commons Attribution-ShareAlike); the text is out of copyright |
| kiche_1701_religion_popol-vuh-ximenez | K'iche' Maya: the Popol Vuh (Popol Wuj), the book of the K'iche' kingdom, written in Latin letters in the 1550s and known from the copy made by Francisco Ximenez in 1701-1703 (Newberry Library, Ayer MS 1515), in the old colonial spelling | https://github.com/multepal/popolwuj-original (file xom-all-flat-mod-pnums.xml; https://raw.githubusercontent.com/multepal/popolwuj-original/HEAD/xom-all-flat-mod-pnums.xml) | MIT licence (the repository's LICENSE file, 'Copyright (c) 2018 Multepal') for the encoding; the 1701 text itself is public domain |
| korean_1687_prose_guunmong | Korean (Hangul, older spelling with old letters such as the araea): Guunmong (The Cloud Dream of the Nine), the novel by Kim Manjung, composed 1687 in Hangul, in a manuscript text of the 18th-19th century | https://ko.wikisource.org/wiki/구운몽 (https://ko.wikisource.org/w/index.php?title=%EA%B5%AC%EC%9A%B4%EB%AA%BD&action=raw) | Public domain (the page carries the Wikisource template PD-old-100, author died over 100 years ago); the wiki typing is under Creative Commons Attribution-ShareAlike (Korean Wikisource) |
| ladino_2020_prose_wikipedia | Ladino (Judeo-Spanish, Judezmo): the articles of the Ladino Wikipedia, written by volunteers in the Aki Yerushalayim spelling in Latin letters; modern encyclopedia prose | https://lad.wikipedia.org/w/api.php (action=query, generator=allpages, prop=extracts, explaintext, every article) | CC BY-SA 4.0 (Wikipedia text, https://creativecommons.org/licenses/by-sa/4.0/); credit to the writers of the Ladino Wikipedia |
| latin_0050bc_war | Julius Caesar, The Gallic War, books 1 to 4 | https://www.gutenberg.org/ebooks/218 | Project Gutenberg, public domain in the USA |
| latin_0077_plants_pliny | Pliny the Elder, Natural History, books 12 to 27: trees, crops, garden plants and remedies made from plants, about the year 77 | https://la.wikisource.org/wiki/Naturalis_Historia | Wikisource, Creative Commons Attribution-ShareAlike; the work itself is out of copyright |
| latin_0400_confessions | Augustine, Confessions, about the year 400 | https://www.gutenberg.org/ebooks/33849 | Project Gutenberg, public domain in the USA |
| latin_0400_cookery | Apicius, On Cookery: recipes, late Roman | https://www.gutenberg.org/ebooks/16439 | Project Gutenberg, public domain in the USA |
| latin_0630_plants_medicine_isidore | Isidore of Seville, Etymologies, book 4 (medicine) and book 17 (farming, trees and herbs), about 630: short entries, one for each thing | https://la.wikisource.org/wiki/Etymologiarum_libri_XX | Wikisource, Creative Commons Attribution-ShareAlike; the work itself is out of copyright |
| latin_0840_plants_hortulus | Walahfrid Strabo, Hortulus, a garden poem, about 840 | https://la.wikisource.org/wiki/Hortulus | Wikisource, Creative Commons Attribution-ShareAlike; the poem is out of copyright |
| latin_1070_herbal_verse | "Macer Floridus", On the Powers of Herbs, by Odo of Meung, 1000s: the most copied medieval herbal. It is in verse | https://la.wikisource.org/wiki/De_viribus_herbarum | Wikisource, Creative Commons Attribution-ShareAlike; the work itself is out of copyright |
| latin_1250_medicine_shorthand | Medical Latin as clerks wrote it, with every shortening sign kept: five manuscripts of the 1100s to 1300s (on urine, recipes, crises, sterility), 4 or 5 pages each | https://github.com/HTR-United/cremma-medieval-lat | CC0, no rights reserved (stated in the paper that comes with it) |
| latin_1300_school_shorthand | School Latin as clerks wrote it, with every shortening sign kept: four manuscripts, mostly 1270 to the 1300s | https://github.com/HTR-United/cremma-medieval-lat | CC0, no rights reserved (stated in the paper that comes with it) |
| latin_1310_trial | Records of the trial of the Templars, 1309 to 1311, volume 1, edited by Jules Michelet. Medieval legal Latin; the editor's short French preface is still in it | https://www.gutenberg.org/ebooks/22919 | Project Gutenberg, public domain in the USA |
| latin_1484_travel | Felix Fabri's pilgrim journal, volume 1, 1480s | https://www.gutenberg.org/ebooks/58528 | Project Gutenberg, public domain in the USA |
| latin_1484_travel_vol2 | Felix Fabri's pilgrim journal, volume 2, 1480s | https://www.gutenberg.org/ebooks/60772 | Project Gutenberg, public domain in the USA |
| latin_1484_travel_vol3 | The same, volume 3 | https://www.gutenberg.org/ebooks/63139 | Project Gutenberg, public domain in the USA |
| latin_1521_medicine | Galen, On Temperaments, in Thomas Linacre's Latin translation printed in 1521. The English introduction is cut off | https://www.gutenberg.org/ebooks/58978 | Project Gutenberg, public domain in the USA |
| latin_1753_catalogue | Linnaeus, plant catalogue, sections 1 to 3. A list, not prose | https://www.gutenberg.org/ebooks/20771 | Project Gutenberg, public domain in the USA |
| ligurian_1400_prose_genoese-studj-liguri | Genoese letters, a Passion story and a chronicle extract, 1300s and 1400s | https://it.wikisource.org/wiki/Studj_liguri/Il_dialetto_nei_primi_secoli/Testi | Italian Wikisource |
| malay_1371_prose_hikayat-bayan-budiman | Classical Malay in Latin letters (Rumi): Hikayat Bayan Budiman (the tales told by the wise parrot, from the Persian Tutinama), a Malay version dated 1371 by the Wikisource header, typed in Rumi from a Jawi manuscript | https://ms.wikisource.org/wiki/Hikayat_Bayan_Budiman (page HTML, saved as bayan.html) | Creative Commons Attribution-ShareAlike (Malay Wikisource); the work is anonymous and centuries old, public domain |
| maltese_2020_prose_maltese-wikipedia-articles | Maltese: the running prose of 17 of the longest articles of the Maltese Wikipedia (history of Morocco, evolution, the Almoravid empire, Hinduism, democracy, Dom Mintoff, Michelangelo, Canaletto, Palmyra, Stonehenge and several countries); in Latin letters with the Maltese letters c-dot, g-dot, h-bar, z-dot | https://mt.wikipedia.org/ (articles: Storja tal-Marokk, Evoluzzjoni, Imperu Almoravid, Ħinduiżmu, Demokrazija, Dom Mintoff, Mikelanġlu, Canaletto, Palmyra, Stonehenge, Ġermanja, Veneżwela, Stati Uniti, Renju Unit, Ġappun, Greċja, Polonja; fetched with Special:Export) | Creative Commons Attribution-ShareAlike 4.0 (Wikipedia's licence, stated in the page footer) |
| manchu_1738_philosophy_four-books-five-classics | Manchu in Latin letters (Norman 1979/2013 romanisation): the Manchu translation of the Four Books and Five Classics (Confucian classics, Qianlong period, printed 1738), all nine books | https://doi.org/10.5281/zenodo.23292069 (files sentences.csv and sentence_flags.csv: https://zenodo.org/api/records/23292069/files/sentences.csv/content); article https://doi.org/10.5334/johd.693 | Creative Commons Attribution 4.0 (CC BY 4.0), stated in the Zenodo record and its LICENSE file; the 18th-century printed text is public domain |
| maori_1868_religion_bible | Maori: the whole Bible (Old and New Testament) in a 19th-century Maori translation (probably the 1868 Williams Bible; the file does not say), in Latin letters without macrons | https://github.com/christos-c/bible-corpus (file bibles/Maori.xml; https://raw.githubusercontent.com/christos-c/bible-corpus/master/bibles/Maori.xml) | Repository licence CC0 1.0 (the LICENSE file of https://github.com/christos-c/bible-corpus); the file's own header says availability 'free' and names the source site (bibledatabase.com). The age and copyright of the underlying translation is not stated in the file: the spelling (no macrons, no long-vowel doubling) points to a 19th-century printing, most likely the 1868 Bible, which is out of copyright, but the file does not name the edition. |
| middle-dutch_1250_verse_van-den-vos-reynaerde-a | Middle Dutch (Flemish): Van den vos Reynaerde (Of Reynard the Fox), an animal epic by Willem, about 1250, in the Comburg manuscript (A) of about 1350 | https://www.gutenberg.org/cache/epub/42293/pg42293.txt (Project Gutenberg ebook 42293, the part headed 'HANDSCHRIFT A') | Public domain in the United States (Project Gutenberg states the ebook may be copied and reused; the 1920 print is out of copyright) |
| middle-dutch_1400_verse_van-den-vos-reynaerde-f | Middle Dutch (Lower Rhenish): Van den vos Reynaerde (Of Reynard the Fox), the Dyck manuscript (F), a longer reworking of about 1375-1400 of Willem's animal epic | https://www.gutenberg.org/cache/epub/42293/pg42293.txt (Project Gutenberg ebook 42293, the part headed 'HANDSCHRIFT F') | Public domain in the United States (Project Gutenberg states the ebook may be copied and reused; the 1920 print is out of copyright) |
| middle-irish_1100_prose_irische-texte-tales | Middle Irish: five Ulster-cycle and other tales from the Book of the Dun Cow and other manuscripts (about 1100): Serglige Conculaind, Tochmarc Etaine, Compert Conculaind, Longes mac n-Usnig and Scel mucci Mic Datho, in Stokes and Windisch's 1880 edition, in Latin letters | https://wikisource.org/wiki/Irische_Texte/1/Serglige_Conculaind , .../Tochmarc_Étáine , .../Compert_Conculaind , .../Longes_Mac_n-Usnig and .../Scél_mucci_Mic_Dáthó (all under https://wikisource.org/wiki/Irische_Texte/1), each read with https://wikisource.org/w/api.php?action=parse&prop=text&format=json&page=Irische Texte/1/<name> | Wikisource marks each page 'PD-old' ('This work was published before January 1, 1932, and is in the public domain worldwide'); the Wikisource text is also under Creative Commons Attribution-ShareAlike |
| middle-mongolian_1240_chronicle_secret-history | Middle Mongolian: the Secret History of the Mongols (13th century), all 282 sections, in Shiratori's Latin transcription of the Chinese-character text | https://ja.wikisource.org/wiki/音訳蒙文元朝秘史 (data: https://ja.wikisource.org/wiki/モジュール:音訳蒙文元朝秘史🛐阿備巴備) | Public domain (the editor died in 1942; Japanese Wikisource hosts it as public domain in Japan and the USA); the wiki typing is under CC BY-SA 4.0 |
| middle-welsh_1350_verse_dafydd-ap-gwilym-selection | Middle Welsh poetry in modern spelling: eighteen cywyddau of Dafydd ap Gwilym (about 1320 to about 1380), on love, nature, a nun, the grey friar and old age, chosen and printed in 1930s Welsh spelling after Ifor Williams's readings | https://cy.wikisource.org/wiki/Dafydd_ap_Gwilym_Detholiad_o'i_Farddoniaeth_(testun_cyfansawdd) (read with https://cy.wikisource.org/w/api.php?action=parse&prop=text&format=json&page=Dafydd ap Gwilym Detholiad o'i Farddoniaeth (testun cyfansawdd)) | Welsh Wikisource: 'Bu'r awdur farw cyn 1 Ionawr, 1957, ac mae y llyfr felly yn y parth cyhoeddus mewn gwledydd sydd a thymor hawlfraint bywyd yr awdur ynghyd a 70 o flynyddoedd neu lai' (public domain in countries with life plus 70 years or less); the Wikisource text is also under Creative Commons Attribution-ShareAlike. The 14th-century poems are public domain. I am not sure of the status in the United Kingdom for the editor's modernised spellings. |
| middle-welsh_1380_chronicle_brut-y-tywysogion | Middle Welsh, lightly modernised: Brut y Tywysogion ('Chronicle of the Princes', from the fall of the Britons in 680 to the time of the Lord Rhys, about 1170), as in the Red Book of Hergest, written in the late 14th century, in the 1900s printing of the first volume | https://cy.wikisource.org/wiki/Brut_y_Tywysogion_(Ab_Owen_testun_cyfansawdd) (read with https://cy.wikisource.org/w/api.php?action=parse&prop=text&format=json&page=Brut y Tywysogion (Ab Owen testun cyfansawdd)) | Public domain (Welsh Wikisource: 'Bu farw awdur y gwaith hwn cyn 1 Ionawr, 1927 ... yn y parth cyhoeddus ledled y byd'); the Wikisource text is also under Creative Commons Attribution-ShareAlike |
| middle-welsh_1380_verse_iolo-goch | Middle Welsh: the poems (cywyddau) of Iolo Goch (about 1326 to about 1400), 47 poems including praise poems for Owain Glyndwr, elegies, and poems on God, Christ, Mary and the saints; in the spelling of the 1915 edition | https://cy.wikisource.org/wiki/Gwaith_Iolo_Goch_(testun_cyfansawdd) (read with https://cy.wikisource.org/w/api.php?action=parse&prop=text&format=json&page=Gwaith Iolo Goch (testun cyfansawdd)) | Public domain (Welsh Wikisource: 'Bu farw awdur y gwaith hwn cyn 1 Ionawr, 1927 ... yn y parth cyhoeddus ledled y byd'; the editor died in 1916); the Wikisource page text is also under Creative Commons Attribution-ShareAlike |
| occitan_1356_prose_leys-d-amors-grammar | Las Leys d'Amors, volume 3, a grammar in Old Occitan, 1356 (Joseph Anglade's 1919 edition) | https://archive.org/details/lasleysdamorsanglade3 | Public Domain Mark |
| old-english_1000_religion_aelfric-catholic-homilies-1 | Old English (West Saxon): the First Series of the Catholic Homilies of Aelfric of Eynsham, about 990-995, in the Old English text of Thorpe's 1844 edition | https://www.gutenberg.org/files/38334/38334-0.txt (Project Gutenberg ebook 38334) | Public domain in the United States (Project Gutenberg states the ebook may be copied and reused; the 1844 print is out of copyright) |
| old-norse_1220_prose_snorra-edda | Old Norse (Old Icelandic, normalised spelling): Snorri Sturluson's Prose Edda, the books Gylfaginning and Skaldskaparmal, about 1220 | https://github.com/cltk/non_texts (Snorra-Edda/gylfaginning.txt and Snorra-Edda/skaaldskaparmaal.txt) | Creative Commons Attribution-ShareAlike 3.0 United States: the repository's README says 'Perseus's corpora are distributed under the Creative Commons ShareAlike 3.0 License' (its file LICENSE_PERSEUS.md holds the licence text) |
| old-russian_1113_chronicle_primary-chronicle-ipatiev | Old Russian (Old East Slavic) in Cyrillic: the Primary Chronicle (Povest vremennykh let, 'Tale of Bygone Years') attributed to Nestor, composed in Kyiv about 1113, in the text of the Hypatian (Ipatiev) copy of the 15th century | https://ru.wikisource.org/wiki/Повесть_временных_лет_(Нестор)/1997_(ДО) (read with https://ru.wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&redirects=1&format=json&titles=Повесть временных лет (Нестор)/1997 (ДО)) | Russian Wikisource marks the page 'PD-old' (public domain, because of the age of the work); Wikisource text is also under Creative Commons Attribution-ShareAlike. I am not sure the 1997 editor's modernised spelling, word division and year numbers are free of rights of their own; the page itself says nothing about this. |
| old-turkic_0720_inscription_tonyukuk | Old Turkic (Orkhon, runic script) in Latin transcription: the inscription of Tonyukuk (about 720), Mongolia | https://tr.wikisource.org/wiki/Orhun_Yazıtları_(Tonyukuk) | Creative Commons Attribution-ShareAlike 4.0 (Turkish Wikisource); the 8th-century text is public domain |
| old-turkic_0732_inscription_kul-tigin-bilge-kagan | Old Turkic (Orkhon, runic script) in Latin transcription: the inscriptions of Kül Tigin (732) and Bilge Kagan (735), Mongolia | https://tr.wikisource.org/wiki/Orhun_Yazıtları_(Kül_Tigin) and https://tr.wikisource.org/wiki/Orhun_Yazıtları_(Bilge_Kağan) | Creative Commons Attribution-ShareAlike 4.0 (Turkish Wikisource); the 8th-century text is public domain |
| ottoman-turkish_1500_prose_dede-korkut-dresden | Old Anatolian (Ottoman) Turkish: the Book of Dede Korkut (twelve tales of the Oghuz Turks), Dresden manuscript copied in the 16th century (stories older, 14th-15th century); in a Latin-letter transcription | https://tr.wikisource.org/wiki/Dizin:Kitab-i_Dedem_Korkut_-_16th_century_manuscript_in_Old_Turkish.pdf (pages 'Sayfa:Kitab-i Dedem Korkut - 16th century manuscript in Old Turkish.pdf/1' to '/312', fetched with Special:Export) | Creative Commons Attribution-ShareAlike 4.0 (Turkish Wikisource, stated in the page footer: 'Metin Creative Commons Atıf-BenzerPaylaşım Lisansı altındadır'); the work page says the manuscript text is public domain (kamu malı) |
| persian_1258_prose_golestan | Classical Persian: the Golestan (Rose Garden) of Saadi, rhymed prose with verses, 1258, preface and eight chapters, in Persian script without vowel signs | https://fa.wikisource.org/wiki/کلیات_سعدی/گلستان (pages دیباچه and باب اول to باب هشتم, read through the Wikisource API, action=parse) | Creative Commons Attribution-ShareAlike (Persian Wikisource page footer: the text is available under the Creative Commons Attribution-ShareAlike License); the 13th-century text and Foroughi's 1920s edition are in the public domain |
| polish_1567_prose_rej-zywot-czlowieka-poczciwego | Polish of the 16th century: Mikolaj Rej, Zywot czlowieka poczciwego (The Life of an Honest Man, three books of advice in prose and verse), 1567, in the spelling of an 1828 reprint | https://wolnelektury.pl/media/book/txt/rej-zywot-czlowieka-poczciwego.txt | Wolne Lektury states in the file: 'Ten utwor jest w domenie publicznej' (this work is in the public domain); the editors' notes are under the Licence Art Libre 1.3 but are not in the text |
| polish_1597_religion_skarga-kazania-sejmowe | Polish of the late 16th century: Piotr Skarga, Kazania sejmowe (eight sermons for the Diet, on the sicknesses of the Commonwealth), 1597, in the spelling of a 1925 edition | https://wolnelektury.pl/media/book/txt/skarga-kazania-sejmowe.txt | Wolne Lektury states in the file: 'Ten utwor jest w domenie publicznej' (this work is in the public domain); the editors' notes are under the Licence Art Libre 1.3 but are not in the text |
| portuguese_1440_history_lopes-joao-i-part-2 | Portuguese of the 15th century: Fernao Lopes, Cronica de D. Joao I, the last chapters of the second part (chapters 169 to 205: the war with Castile, Tuy, the truce and peace, the Constable and the Count), in the spelling of the 1898 print | https://archive.org/download/chronicadeelreid07lopeuoft/chronicadeelreid07lopeuoft_djvu.txt (Internet Archive item chronicadeelreid07lopeuoft, plain OCR text, the first part of the file) | Internet Archive metadata: possible-copyright-status NOT_IN_COPYRIGHT (printed 1898, edition by an author who died in 1900); no licence text in the file |
| portuguese_1449_history_zurara-tomada-de-ceuta | Portuguese of the 15th century: Gomes Eanes de Zurara, Cronica da Tomada de Ceuta (chronicle of the taking of Ceuta in 1415, written 1449-50), in the spelling of the 1899 print | https://archive.org/download/chronicadeelreid07lopeuoft/chronicadeelreid07lopeuoft_djvu.txt (Internet Archive item chronicadeelreid07lopeuoft, plain OCR text, the part after the Lopes chronicle) | Internet Archive metadata: possible-copyright-status NOT_IN_COPYRIGHT (printed 1898, edition by an author who died in 1900); no licence text in the file |
| quechua_2020_prose_quechua-wikipedia-articles | Southern Quechua (Runasimi), modern standard spelling: the running prose of 24 of the longest articles of the Quechua Wikipedia (Peru and its regions and languages, Inca history, medicine, the Bible in Quechua and others); in Latin letters | https://qu.wikipedia.org/ (articles: Kallawaya hampiqkunap pallasqan yurakuna, Anaphilaksiya, Kurunawirus lliw unqurichiq, Istriptukuku pharinhitis, Piruw, Piruwpa umalliqnin, Piruwpa suyunkunapi rimaykuna, Wiñay wayna, Yaqa q'illay, Hullaqa, Ancha maskay, Qusqu suyu, Wayna Qhapaq, José María Arguedas, Piruwpa wiñay kawsaynin, Kichwa runa, Hapun, Qhichwaman Biblia t'ikrasqakuna, Qusqu suyupi rimaykuna, Ayakuchu suyupi rimaykuna, Colla apu kay, Punu suyu, Ukrayina, Mi Teleférico; fetched with Special:Export) | Creative Commons Attribution-ShareAlike 4.0 (Wikipedia's licence, stated in the page footer: 'Text is available under the Creative Commons Attribution-ShareAlike 4.0 License') |
| romani_1837_religion_borrow-luke-calo | Caló (the Iberian Romani of the Gitanos of Spain, mixed with Spanish): the Gospel of Luke, translated by George Borrow and printed in Madrid in 1837; Latin letters | https://www.gutenberg.org/cache/epub/29470/pg29470.txt | Project Gutenberg eBook 29470 ('almost no restrictions whatsoever'; the book is in the public domain, a work of 1837); the Project Gutenberg licence text is removed |
| romanian_1743_history_neculce-letopiset | Romanian (Moldavian, Latin letters as edited): Ion Neculce, Letopisetul Tarii Moldovei (chronicle of Moldavia from 1662 to 1743) with its 42 legends ('O sama de cuvinte') and preface, written about 1743 | https://ro.wikisource.org/wiki/Letopiseţul_Ţării_Moldovei (pages Predoslovie, O samă de cuvinte, Capitolul I to Capitolul XXV; one API answer: https://ro.wikisource.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&titles=...) | Romanian Wikisource: text under Creative Commons Attribution-ShareAlike (the site's footer licence); the chronicle (author died 1745) is public domain |
| sanskrit_0300_prose_pancatantra | Classical Sanskrit: the Pancatantra ascribed to Visnusarman, animal fables in prose with verses (about 300 AD, date uncertain), in IAST romanisation with sandhi applied | https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_viSNuzarman-paJcatantra.xml (plain text: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_viSNuzarman-paJcatantra.txt) | GRETIL file header: 'Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License' (non-commercial, share-alike) |
| sanskrit_1200bc_religion_rigveda-padapatha | Vedic Sanskrit: the Rigveda Samhita as a pada text (each word given apart with its sandhi undone), all ten books, in IAST romanisation | https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_RgvedasaMhitApadapATha.xml (plain text: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_RgvedasaMhitApadapATha.txt) | GRETIL file header: 'Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License' (non-commercial use only); the ancient text is public domain |
| sanskrit_1200bc_religion_rigveda-samhita | Vedic Sanskrit: the Rigveda Samhita (hymns to the gods, composed about 1500-1000 BC), all ten books, sandhi applied (the running text), in IAST romanisation | https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_Rgveda-edAufrecht.xml (plain text: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_Rgveda-edAufrecht.txt) | GRETIL file header: 'Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License' (non-commercial use only); the ancient text is public domain |
| spanish_1335_prose_conde-lucanor | Don Juan Manuel, El conde Lucanor, 1335 (1902 edition) | https://archive.org/details/ElLibroDePatronio1902 | Public Domain Mark |
| spanish_1423_prose_villena-arte-cisoria | Enrique de Villena, Arte cisoria (carving at table), 1423 | https://archive.org/details/A041107 | Public Domain Mark |
| spanish_1545_medicine_sevillana-medicina | Juan de Aviñón, Sevillana medicina, written about 1381, in the 1545 printing | https://archive.org/details/sevillanamedicin00juan | "NOT_IN_COPYRIGHT" |
| sumerian_1800bc_verse_etcsl-literature | Sumerian literature in transliteration (not the cuneiform signs): the composite text of about 370 compositions of the Electronic Text Corpus of Sumerian Literature, myths, hymns, laments, proverbs, debates, historical poems and royal praise poems, copied in the Old Babylonian schools, most composed around 2100 to 1800 BC | https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.x.y.z&display=Crit&charenc=j for each of the 370 composition ids listed at https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=c.*&charenc=j | CC BY-NC-SA 3.0 (non-commercial, share-alike): stated on https://oracc.museum.upenn.edu/epsd2/literary/index.html ('The ETCSL data has been made available under a Creative Commons Attribution non-Commercial Share Alike 3.0 unported License and is distributed by the Oxford Text Archive'); copyright holders J. Black, G. Cunningham, J. Ebeling, E. Fluckiger-Hawker, E. Robson, J. Taylor and G. Zolyomi. The pages themselves carry 'Copyright 2003-2006 The ETCSL project, Faculty of Oriental Studies, University of Oxford'. Non-commercial use only. |
| swahili_1850_religion_new-testament-krapf | Swahili (Kimvita dialect, Latin letters): portions of the New Testament translated by Johann Ludwig Krapf, completed 1850 | https://github.com/BibleNLP/ebible (file corpus/swh-swh1850.txt with metadata/vref.txt; https://raw.githubusercontent.com/BibleNLP/ebible/main/corpus/swh-swh1850.txt); source eBible.org, swh1850 | Public domain (eBible.org copyright page for swh1850: 'Public Domain'; the BibleNLP/ebible README says every text in it is public domain, permissively licensed or used with permission) |
| swahili_1870_prose_steere-swahili-tales | Swahili (Zanzibar, older spelling with th, dh and kh): the folk tales and stories of Steere's 'Swahili Tales, as told by natives of Zanzibar' (1870), Swahili side only; in Latin letters | https://wikisource.org/wiki/Swahili_Tales (pages 'Page:Swahili tales.djvu/N' fetched with Special:Export; scan: https://wikisource.org/wiki/Index:Swahili_tales.djvu) | Creative Commons Attribution-ShareAlike 4.0 (the wiki's licence, stated on the work page: 'available under the Creative Commons Attribution-ShareAlike License'); the 1870 book is public domain ('published before January 1, 1931') |
| syriac_0550_prose_julian-romance | Classical Syriac: the Julian Romance (stories of the emperors Julian and Jovian), anonymous, 6th century; in Syriac letters without vowel signs | https://syriaccorpus.org/526 (TEI: https://github.com/srophe/syriac-corpus/blob/main/data/tei/526.xml) | Creative Commons Attribution 4.0 (CC BY 4.0), Digital Syriac Corpus; the printed edition (1880) is out of copyright |
| syriac_0775_chronicle_zuqnin-part4 | Classical Syriac: the Chronicle of Zuqnin, part 4 (events of about 488-775, written about 775 at the monastery of Zuqnin), anonymous; in Syriac letters without vowel signs | https://syriaccorpus.org/520 (TEI: https://github.com/srophe/syriac-corpus/blob/main/data/tei/520.xml) | Creative Commons Attribution 4.0 (CC BY 4.0), Digital Syriac Corpus |
| tagalog_1838_verse_florante-at-laura | Tagalog: Florante at Laura, a verse romance of 399 stanzas by Francisco Balagtas (Baltazar), composed about 1838, in the old Tagalog spelling, from the 1921 Manila printing | https://www.gutenberg.org/ebooks/15845 (text: https://www.gutenberg.org/cache/epub/15845/pg15845.txt) | Project Gutenberg licence: the eBook header says it may be copied and re-used with almost no restrictions; the 19th-century text is public domain |
| tagalog_1860_verse_ibong-adarna | Tagalog: Ibong Adarna, an anonymous verse romance (corrido) of three princes and the magic bird, composed in the 19th century (date approximate), old spelling, from a printing of about 1900 | https://www.gutenberg.org/ebooks/16157 (text: https://www.gutenberg.org/cache/epub/16157/pg16157.txt) | Project Gutenberg licence: the eBook header says it may be copied and re-used with almost no restrictions; the 19th-century text is public domain |
| tagalog_1864_prose_urbana-at-feliza | Tagalog: Urbana at Feliza, a book of letters between two sisters teaching good manners, by Modesto de Castro, first printed 1864, old spelling (from the 1900s printing) | https://www.gutenberg.org/ebooks/15980 (text: https://www.gutenberg.org/cache/epub/15980/pg15980.txt) | Project Gutenberg licence: the eBook header says it may be copied and re-used with almost no restrictions; the 19th-century text is public domain |
| tagalog_1909_prose_noli-me-tangere | Tagalog: Noli Me Tangere, the novel by Jose Rizal (1887, written in Spanish), translated into Tagalog by Pascual H. Poblete, printed Manila 1909, old spelling | https://www.gutenberg.org/ebooks/20228 (text: https://www.gutenberg.org/cache/epub/20228/pg20228.txt) | Project Gutenberg licence: the eBook header says it may be copied and re-used with almost no restrictions; the 19th-century text is public domain |
| tamil_0500_verse_tirukkural | Classical Tamil: the Tirukkural of Tiruvalluvar, 1,330 couplets on virtue, wealth and love (about 500 AD), romanised in ISO 15919 from the Tamil script | https://github.com/tk120404/thirukkural (file thirukkural.json: https://raw.githubusercontent.com/tk120404/thirukkural/master/thirukkural.json) | The repository's licence label is Apache-2.0 (its LICENSE file, root of the repository); the ancient text is public domain |
| tibetan_1100_religion_abhidhanottara-tantra | Tibetan (Wylie transliteration, syllables apart): the Abhidhanottara-tantra ('Mngon par brjod pa'i rgyud bla ma', Derge Kangyur text D369), a Buddhist tantra translated from Sanskrit into Tibetan about the 11th century, in the Derge print of 1733 | https://github.com/tokushige-koyasan/tibetan-corpus (file texts_wylie/kangyur/D0369.txt; https://raw.githubusercontent.com/tokushige-koyasan/tibetan-corpus/HEAD/texts_wylie/kangyur/D0369.txt) | CC0 1.0 (README and LICENSE of the tibetan-corpus repository); NOTICE_ESUKHIA.md there says the source texts (Esukhia/derge-kangyur) declare themselves public domain |
| ugaritic_1300bc_inscription_copenhagen-corpus | Ugaritic (Northwest Semitic) clay tablets from Ugarit and Ras Ibn Hani, about 1400 to 1180 BC: myths (Baal cycle, Kirta, Aqhat), rituals, letters, legal and economic lists; consonantal transliteration of the cuneiform alphabet (not the signs), words labelled Ugaritic only | https://raw.githubusercontent.com/DT-UCPH/cuc/main/tf/0.5.0/ (otype.tf, oslots.tf, g_cons.tf, language.tf, tablet.tf) | CC BY-NC 4.0 (non-commercial): the LICENSE.md of https://github.com/DT-UCPH/cuc and the @licence line of every .tf file ('Creative Commons Attribution-NonCommercial 4.0 International License'). Non-commercial use only. |
| venetian_1387_law_mariegole-chioggia | Guild rule books from Chioggia and Venice, 1200s to 1400s | https://vec.wikisource.org/wiki/Mariegola_de_santa_Croce | Venetian Wikisource |
| venetian_1453_chronicle_barbaro-constantinople | Nicolò Barbaro's diary of the siege of Constantinople, 1453 (1856 edition) | https://vec.wikisource.org/wiki/Giornale_dell%27assedio_di_Costantinopoli_1453 | Venetian Wikisource |
| venetian_1530_prose_sanudo-testament-chinazzo | Marin Sanudo's will (1530) and a fragment of Daniele Chinazzo's chronicle (1386) | https://vec.wikisource.org/wiki/Testamento_de_Marin_Sanudo | Venetian Wikisource |
| vietnamese_1820_verse_truyen-kieu | Vietnamese: Truyen Kieu (The Tale of Kieu, Doan truong tan thanh), the verse novel of Nguyen Du, about 1820, 3,254 lines in luc bat metre, in quoc ngu (the Latin alphabet with tone marks) | https://vi.wikisource.org/wiki/Truyện_Kiều (wikitext: https://vi.wikisource.org/w/index.php?title=Truy%E1%BB%87n_Ki%E1%BB%81u&action=raw) | Public domain (the page carries the template PD-old); the wiki typing is under Creative Commons Attribution-ShareAlike (Vietnamese Wikisource) |
