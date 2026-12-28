# What other people have found or suggested

*Note: the public copy of outside_claims.csv holds 157 of the 380 claims. The 223 from the Evidence Ledger are left out for now, because its page asks people to contact its owner before reusing it. The counts and tables below cover all 380.*

These files hold ideas and results from other people. They are kept apart from our own results on purpose.

Being listed here does not mean we agree. These are other people's results. We have not checked them unless the row says so.

Nobody can read the manuscript. A proposed reading is listed only as "someone proposes this language". The reading itself is not repeated.

## What is here

| File | One row is | Rows |
|---|---|---|
| outside_sources.csv | one spreadsheet, project, paper, post or website, with its maker and link | 91 |
| outside_claims.csv | one claim from one of those sources | 380 |
| new_ideas_needed.csv | one idea from others that has no place in our ideas.csv yet | 16 |

223 of the claims come from one source, the Evidence Ledger by the Reddit user lit1337. The other 157 come from 90 sources.

## How to read a claim

1. Find the row in outside_claims.csv. The claim is in our own words.
2. Follow source_id to outside_sources.csv to see who made it.
3. Follow idea_id to ideas.csv to see which idea it is about. It is empty when no idea of ours fits.
4. Look at checked_by_us. Most rows say "not checked".
5. If we have a result on the same thing, our_finding_id points to it in findings.csv.

The bearing column says what the claim would mean for the idea if it is right. Ledger results that their maker graded "Not interpretable" always say nothing either way.

"Proposed reading" also covers a suggested explanation that comes without a test.

For the Evidence Ledger, the note gives its own label and its own grade. Its word "Holds" means a result passed that project's own checks. It does not mean anyone else has repeated it. Tests it lists as failed or withdrawn are here too. Some of its wording is cut off or held back on our page, and the note says so.

## Counts

| Did we check it? | Claims |
|---|---|
| we measured the same and it held | 25 |
| partly | 115 |
| we measured and it did not hold | 2 |
| not checked | 238 |

| How it bears on the idea | Claims |
|---|---|
| says nothing either way | 270 |
| counts against | 45 |
| fits | 44 |
| rules out a narrow form | 21 |

"Partly" means we tested something close, or only one part of the claim.

Many of these projects use the same typed copy of the book, and many use AI models. When they agree, that is weaker than it looks.

## Where others and we agree

| Topic | What others say | What we found |
|---|---|---|
| Line starts | Neighbouring lines avoid starting with the same sign (tavie first, then many) | Confirmed on fresh pages (F17) |
| Paragraph openers | The first word is far more often a once-only word (lit1337) | The same, on two typed copies |
| First lines | Two tall signs are about 15 times commoner there (lit1337; first seen by Tiltman and Currier) | About 14 times (F66) |
| Labels | Many share one opener, and hardly any take a common paragraph opener | Confirmed on fresh pages (F54, F55) |
| Folded sheets | The two leaves of one sheet are alike (coforfe, Lexxx-Pro) | Confirmed on fresh pages (F53) |
| Spaces | Word spaces are real gaps in the ink (lit1337, Zhang and Sheng) | The same (F09) |
| Shortened Latin | Shortening makes letters harder to guess, not easier (lit1337, AlaskaBoomJudge) | The same (F11) |

## Where they do not agree

| Topic | What others say | What we found |
|---|---|---|
| Folded sheets | The Evidence Ledger sees no shared words between the two leaves of a sheet (O157) | They are alike (F44, F53), but in spelling and hardly in shared words. Both may be right |
| The same word twice running | 1.29 times chance (O027) | 1.45 on open Currier B pages, but 0.81 on fresh pages (F33) |
| Line breaks | Nothing crosses (O064) | Mostly lost, not fully gone (F06) |
| Copying nearby words | This is how the text was made (Markelov; Timm and Schinner) | Copying from nearby lines is small at most (F35). Denis Reiss also finds this |
| Unsure spaces | As narrow as gaps inside a word (Czech project, O343) | A middle size of their own (F09) |
| Two of the tall signs | They replace the other two (O170) | True in Currier A; mostly added on top in Currier B |
| Codes that swap whole words | Ruled out (Denis Reiss, O244) | Cannot tell (F30) |

## Claims most worth checking

| Claim | Whose | Why |
|---|---|---|
| O270 | Lexxx-Pro | A cipher that can be read back is said to copy the link between words and its stop at line ends. We have built nothing like it. |
| O232 | coforfe | It joins two ideas we tried only apart: a key for each line, and copying. |
| O291 | Andrey Markelov | It matches all 19 of its measures, but our tests find little copying. Its text can be put through our measures. |
| O258 | Quim Quadrada | It is a whole made-up book on the real page layout. Any test of ours that cannot tell it from the real book is weak. |
| O158 | lit1337 | The front and back of a leaf share words, but the two leaves of a sheet do not. This bears on how the pages were written. |
| O242 | Denis Reiss | All 14 real texts come back to a topic and the manuscript does not. Our own test of this could not tell. |
| O268 | Tessio22 | If some signs stand in for each other, word order rises to the level of Latin. That would count for a cipher with several signs a letter. |
| O282 | AlaskaBoomJudge | Drawings may match by sheet, as our spelling does. It needs people who have not seen the text. |

No test was run to make these files. The verdict on what the text is stays: cannot tell.

## Things to know

- Our pages were read first. On 28 December 2026 we also opened the public front page of the GitHub projects, the Evidence Ledger and the record of Markelov's paper. We read summaries made by a reading tool, so a number may be slightly off. Go to the source before relying on one.
- The other papers, posts and sites were not opened again. Their date is the date our own page gives.
- The line benchmark by Bripdog was gone when we looked.
- The Voynich falsification relay has a licence clause against use by Claude. We list only what our own page already said about it, and copied nothing.
- The Evidence Ledger has no licence and asks people to contact its owner before reuse. We link to it and use short sentences of our own.
- Plant names are not listed one by one here. Each plant source has one row. The 916 names are in data/plants/candidates.tsv.
- An AI model made these files. No person has checked them.

## Thank you

These people did the work and shared it openly. Thank you.

Projects and the spreadsheet:

- [lit1337 (Reddit)](https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit): Evidence Ledger
- [Michael A. Greshko (greshko)](https://github.com/greshko/naibbe-cipher): Naibbe cipher
- [Torsten Timm (TorstenTimm), with Andreas Schinner on the paper](https://github.com/TorstenTimm/SelfCitationTextgenerator): Self-citation text generator
- [coforfe](https://github.com/coforfe/voynich-decipherment-tests): Voynich decipherment tests
- [Denis Reiss (glenviddich)](https://github.com/glenviddich/voynich-analyse): voynich-analyse
- [incrediblecrab](https://github.com/incrediblecrab/voynich-manuscript): voynich-manuscript (incrediblecrab)
- [Flo's Lobster (lobsterflo)](https://github.com/lobsterflo/voynich-manuscript): voynich-manuscript (Flo's Lobster)
- [alxbouchard](https://github.com/alxbouchard/voynich-research): voynich-research
- [Quim Quadrada (quimqu)](https://github.com/quimqu/voynich-scribe): The skribe
- [Thiago Campos (mucoucah)](https://github.com/mucoucah/voynich-falsification-relay): Voynich falsification relay
- [Liudmila Rozanova and Alexander Temerev (lrozanova)](https://github.com/lrozanova/voynich-units): voynich-units
- [eo777](https://github.com/eo777/vms-spatial): vms-spatial
- [Workwrite-Niidome](https://github.com/Workwrite-Niidome/voynich-manuscript-analysis): voynich-manuscript-analysis
- [Tessio22](https://github.com/Tessio22/voynich-statistical-tests): voynich-statistical-tests
- [Lexxx-Pro](https://github.com/Lexxx-Pro/voynich-boundary-analysis): voynich-boundary-analysis
- [FlavioPastre](https://github.com/FlavioPastre/voynich-content-tests): voynich-content-tests
- [Shea (Bripdog)](https://github.com/Bripdog/voynich-line-engine-benchmark): voynich-line-engine-benchmark
- [AlaskaBoomJudge (Visible_Judge1104 on Reddit)](https://github.com/AlaskaBoomJudge/voynich-cracked-tower): voynich-cracked-tower
- [karolrybak](https://github.com/karolrybak/voynichese): voynichese (karolrybak)
- [voynichese (no personal name shown)](https://github.com/voynichese/voynichese): Voynichese project

Papers, websites and posts, in that order:

- [Andrey Markelov (andrewmarcus on Reddit)](https://doi.org/10.5281/zenodo.25258711), [Zhang and Sheng](https://arxiv.org/abs/2610.34499), [Schwartz](https://bootloops.ai/voynich.pdf), [Liudmila Rozanova and Alexander Temerev](https://arxiv.org/abs/2608.17096), [Kummervold](https://arxiv.org/abs/2612.17262), [Chunaev](https://arxiv.org/abs/2612.21159), [Parisel](https://arxiv.org/abs/2604.19762), [Parisel](https://arxiv.org/abs/2604.25979), [Parisel](https://arxiv.org/abs/2509.10573), [authors not named on our page](https://doi.org/10.21203/rs.3.rs-9755825/v1), [Andreas Jäger](https://doi.org/10.5281/zenodo.24963905), [Jeffares](https://doi.org/10.5281/zenodo.25258491), [authors not named on our page](https://doi.org/10.1080/01611194.2026.2697318), [Lindemann and Bowern](https://arxiv.org/abs/2010.14697), [Bowern and Gaskell](https://ceur-ws.org/Vol-3313/paper6.pdf), [Gaskell and Bowern](https://ceur-ws.org/Vol-3313/paper4.pdf), [Reddy and Knight](https://aclanthology.org/W11-1511.pdf), [Montemurro and Zanette](https://doi.org/10.1371/journal.pone.0066344), [Sterneck, Polish and Bowern](https://arxiv.org/abs/2107.02858), [Lisa Fagin Davis](https://doi.org/10.1353/mns.2020.0011), [Torsten Timm](https://arxiv.org/abs/1407.6639), [Torsten Timm and Andreas Schinner](https://doi.org/10.1080/01611194.2019.1596999), [Rugg and Taylor](https://doi.org/10.1080/01611194.2016.1206753), [Prescott Currier](https://www.voynich.nu/extra/curr_main.html), [Emma May Smith and Marco Ponzi](https://doi.org/10.1080/01611194.2019.1596998), [Patrick Feaster](https://ceur-ws.org/Vol-3313/paper12.pdf), [T. Stafford](https://ceur-ws.org/Vol-3313/paper13.pdf), [Zattera](https://ceur-ws.org/Vol-3313/paper10.pdf), [E. Vogt](https://voynichthoughts.wordpress.com/wp-content/uploads/2012/11/the_voynich_line.pdf), [Keagan Brewer and Michelle L. Lewis](https://academic.oup.com/shm), [Stephen Bax](https://stephenbax.net/wp-content/uploads/2014/01/Voynich-a-provisional-partial-decoding-BAX.pdf), [A. O. Tucker and R. H. Talbert](http://cms.herbalgram.org/herbalgram/issue100/HG100-voynich-online.pdf), [A. O. Tucker and J. Janick](https://link.springer.com/book/10.1007/978-3-030-19377-5).
- [Patrick Feaster](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/), [Jorge Stolfi](https://www.ic.unicamp.br/stolfi/voynich/00-06-07-word-grammar/), [Jorge Stolfi](https://mail.voynich.nu/hist/stolfi/word-length-distr.html), [J. K. Petersen](https://voynichportal.com/2020/07/31/medieval-padding/), [Vladimir Sazonov](http://voynich.naobum.de/syntax1.htm), [Voynich Swarm](https://voynichswarm.com/x/F-010.html), [Nick Pelling](https://ciphermysteries.com/2010/03/20/voynich-cipher-crib-thoughts), [Nick Pelling](https://ciphermysteries.com/2010/07/01/astrolabes-nocturnals-and-voynich-manuscript-page-f57v), [Ryan Allen](https://ryanallen.com/voynich/), [xkortex](https://xkortex.github.io/voynich_infographics/pages/word-positions/), [voynich.rfox.eu](https://voynich.rfox.eu/site/d/docs/FAKTA.html), [voynich.site](https://voynich.site/en/hypotheses/zodiac-degrees/), The Bridge Case Files (TikTok), [René Zandbergen, listing Th. Petersen, Ethel Voynich, O'Neill and Holm](https://voynich.nu/extra/herb_oldid.html), [E. Sherwood and E. Sherwood](http://edithsherwood.com/voynich_botanical_plants/index.php), [Ellie Velinska](http://ellievelinska.blogspot.com/2013/07/the-voynich-manuscript-plant-id-list.html), [an anonymous Finnish biologist, on Stephen Bax's blog](https://stephenbax.net/?p=460), [Dana Scott](http://www.apprendre-en-ligne.net/crypto/bibliotheque/Voynich/vms/vmspictures.html), [J. K. Petersen](https://voynichportal.com/?s=%22Large+Plants%22), [Nick Pelling, listing MarcoP, Peter and others](https://ciphermysteries.com/?p=10794).
- [Patrick Feaster](https://www.voynich.ninja/thread-3640-post-53237.html), [tavie (Voynich Ninja)](https://www.voynich.ninja/thread-4343.html), [JoJo_Jost (Voynich Ninja)](https://www.voynich.ninja/thread-5644.html), [quimqu (Voynich Ninja)](https://www.voynich.ninja/thread-6265.html), [Nick Pelling](https://www.voynich.ninja/thread-2808-page-3.html), [Marco Ponzi](https://www.voynich.ninja/thread-2013.html), [Koen Gheuens and Cary Rapaport](https://www.voynich.ninja/thread-4242.html), [oladabas, Searcher, Helmut Winkler and Anton (Voynich Ninja); imrsn, Tornirisker and embroideredyeti (Reddit)](https://www.voynich.ninja/thread-6437.html), [lit1337 (Reddit)](https://www.reddit.com/r/voynich/), [Visible_Judge1104 (Reddit)](https://www.reddit.com/r/voynich/), [HonesTro11 (Reddit)](https://www.reddit.com/r/voynich/comments/1yiv1qx/), [Worldmaster777 (Reddit)](https://www.reddit.com/r/voynich/comments/1yooudl/), [Pitiful-Slice-8791 (Reddit)](https://www.reddit.com/r/voynich/), [dtutubalin (Reddit)](https://www.reddit.com/r/voynich/), [FarkYourHouse (Reddit)](https://www.reddit.com/r/voynich/), [Global_Albatross7622 (Reddit), passing on another author's Facebook post](https://www.reddit.com/r/voynich/), [various r/voynich users; only tovasshi is named on our page](https://www.reddit.com/r/voynich/), [a forum poster, not named on our page](https://www.reddit.com/r/voynich/s/unFqhD7YGw).
