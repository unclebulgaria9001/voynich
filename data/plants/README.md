# Plant identifications for the Voynich drawings (harvest, 2026-12-26)

Data gathering only. These files list plant names that other people have proposed for the drawings in the Voynich manuscript (Beinecke MS 408). No word of the manuscript is given a meaning here. Where a source ties a plant to a word, that is written in the `note` column as that source's claim.

## Files

| File | What it holds |
|---|---|
| `candidates.tsv` | One row per (page, candidate plant, source): 916 rows. Columns: folio, section, scientific_name, common_name_english, source_short, source_url, rejected_by_source. |
| `votes.csv` | How many separate groups of people name the same plant on a page, made by `src/plant_votes.py` ([PLANT-NAMES.md](../../PLANT-NAMES.md)) |
| `names.tsv` | Period names (medieval and pharmacy Latin, Italian, German, other) for 100 of the most-cited candidates. Most of these names are marked `unsourced` (general knowledge). Give them less weight. |

Only names, who proposed them and links are published here. The sources' own wording and the working copies of their
pages are kept privately and are not published.

## How the names were tidied

- Each Latin name was changed to the current accepted name where the change is well known. Examples: Tamus communis became Dioscorea communis, and Centaurea biebersteinii became C. stoebe.
- Author names, varieties and forms were dropped from `scientific_name`.
- Old names and common names (Petersen's German words, for example) were mapped by hand in `src/plants_norm.py`.
- When a source gave only a genus, the row says only the genus.
- When one source cell named several plants, it was split into one row per plant.
- `source_confidence` keeps the source's own words. The merge marks a row as negative when those words say the author rejected or doubted the plant ("rejected", "probably not" and so on). The agreement count leaves those rows out.
- `source_confidence` for J. K. Petersen's blog is a paraphrase made by the reading tool, not his exact wording.

## Sources

| Source | URL | What was taken | Licence / terms as stated |
|---|---|---|---|
| R. Zandbergen, "Pre-1960's tentative herb identifications" | https://voynich.nu/extra/herb_oldid.html | Every herbal-page ID from Th. Petersen's notes and from both of Ethel Voynich's notebooks (Grolier Club and Beinecke). The notes include O'Neill's and Holm's IDs. | "Copyright René Zandbergen, 2016"; no reuse licence stated. Plant names were taken as facts; no text was copied. |
| E. and E. Sherwood, "The Voynich Botanical Plants" | http://edithsherwood.com/voynich_botanical_plants/plant_list.php?page=1 to 14, read through web.archive.org copies from 2022 to 2025 (the live site gives an error) | 124 page entries plus 4 second choices | The intro page says "© 2008 Edith Sherwood through GNU Free documentation License". The list pages say "All Rights Reserved". |
| E. Velinska, "The Voynich Manuscript: Plant ID List" (2013) | http://ellievelinska.blogspot.com/2013/07/the-voynich-manuscript-plant-id-list.html, read through a web.archive.org copy from 2020-01-11 | About 100 entries, each with who the post credits (Steve D, D. O'Donovan, Dana Scott, E. Voynich and others) | None found |
| S. Bax, "A proposed partial decoding of the Voynich script" (2014) | https://stephenbax.net/wp-content/uploads/2014/01/Voynich-a-provisional-partial-decoding-BAX.pdf, read through a web.archive.org copy | 8 plant IDs: f2r, f3v, f16r, f27r (two plants), f29v, f31r, f41v. His word readings are recorded only as his claims. | "Copyright ©", Bax 2014 |
| S. Bax blog, "Voynich plants – a biologist's view" and its comments | https://stephenbax.net/?p=460, read through a web.archive.org copy from 2019 | About 50 IDs by an anonymous Finnish biologist, plus 10 IDs from commenters | None stated |
| Dana Scott, "Voynich Manuscript Pictures" | http://www.apprendre-en-ligne.net/crypto/bibliotheque/Voynich/vms/vmspictures.html, read through a web.archive.org copy from 2020 | 24 IDs | None stated |
| A. O. Tucker and R. H. Talbert, HerbalGram 100 (2013) | http://cms.herbalgram.org/herbalgram/issue100/HG100-voynich-online.pdf, read through a web.archive.org copy | 36 appendix IDs, with their Nahuatl comparisons and their readings of labels (their claims) | None stated in the text |
| A. O. Tucker and J. Janick (2017), Notulae Botanicae | https://www.hort.purdue.edu/NEWCROP/pdfs/not-bot-2017-45.pdf | 4 IDs, all repeating the 2013 paper. It gives f93v for the sunflower; the 2013 paper gives f93r. | Not checked |
| Tucker and Janick, *Flora of the Voynich Codex* (Springer 2019) | https://link.springer.com/book/10.1007/978-3-030-19377-5 | **Not harvested.** The plant list (chapter 4) is behind the paywall. The free sample pages stop before it. | "All rights reserved by the Publisher" |
| H. O'Neill, "Botanical observations on the Voynich MS", Speculum 19 (1944) | https://www.journals.uchicago.edu/doi/10.2307/2856859 | f93r sunflower and f101v capsicum, as reported by voynich.nu, Tucker and Talbert, and J. Stolfi's page notes. The paper itself was not read. | Paywalled |
| J. Stolfi, page notes | http://www.ic.unicamp.br/~stolfi/voynich/Notes/040/data/ (live site refuses access; 26 pages read through web.archive.org copies from 2015) | O'Neill's f100v [2,1] Botrychium lunaria and f101v2 Capsicum. The other pages read only give Petersen's plant numbers. | None stated |
| J. K. Petersen, voynichportal.com "Large Plants" posts | https://voynichportal.com/?s=%22Large+Plants%22 (13 listing pages) | 157 rows over 37 pages, including the plants he weighed and rejected | None stated |
| Cipher Mysteries post on the f17v/f96v/f99r plant | https://ciphermysteries.com/?p=10794 | 6 people's IDs, second-hand | None stated |
| Voynich Ninja forum, thread 2069 (image mnemonics table) and thread 3617 | https://www.voynich.ninja/printthread.php?tid=2069 , https://www.voynich.ninja/printthread.php?tid=3617 | 5 IDs and 1 ID. Most replies are hidden unless you log in, and we did not log in. | None stated |
| GitHub repository voynich-cracked-tower | https://github.com/AlaskaBoomJudge/voynich-cracked-tower | No plant IDs of its own; see `PLANTS-SOURCES.md` | MIT for the authors' own code and notes |
| Google Sheets "Evidence Ledger" (Reddit user lit1337) | https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/ (read through the gviz CSV link) | 9 rows of other people's IDs that the ledger repeats (from Petersen, Ethel Voynich and Bax) | "no licence file; ask the owner before reusing" |
| Reddit r/voynich post (user Pitiful-Slice-8791), via our note `vpub/community/plant-identifications.md` | https://www.reddit.com/r/voynich/ | 4 IDs, with no folio given | Reddit terms |

Wikipedia (https://en.wikipedia.org/wiki/Voynich_manuscript) was read but added no page-level IDs beyond the f93r sunflower. Wikimedia Commons was not searched.

AI wrote and ran this, and no person has checked it.
