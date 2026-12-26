# Plant names from three AI models, merged with the published identifications

## The answer

Three AI models looked at photographs of 88 open plant pages and suggested plant names. They agree with each other far more often than chance: on 39 of the 88 pages, at least two of them named the same species. If the answers are dealt out to the wrong pages at random, that happens on about 3 pages.

Their names also match a published identification for the same page far more often than chance: on 35 of 88 pages at species level and 51 of 88 at genus level (the genus is the first word of a plant's Latin name), against about 4 and 8 by chance.

## What this does and does not mean

A model naming a plant is a guess from a stylised drawing. It is not an identification.

Agreement far above chance shows that the drawings carry consistent detail that different models pick up. It does not show that the names are right.

The models were trained on text that includes the published identifications. The request gave them nowhere to report recognising the manuscript, so none did. Memory of the published names cannot be ruled out.

The names are candidates for a later test, nothing more. That test will be run twice: once with the published names only, and once with the AI names added.

Nine open plant pages had no photograph of a single page and were not asked.

## What this gives the later test

A ranked list of candidate plants for each of the 88 pages, with old names in Latin, Italian and German, in `data/plants/ai_candidates.json`. It also gives a merged table, `data/plants/candidates_merged.json`, where every row says whether it came from a publication or a model. (All paths in this note are in this repository.)

## What was done

Each model was sent one photograph of each page and the same request (kept at `data/plants/ai/prompt.txt`). The request said to judge only from the drawing, to ignore the handwriting, and to set aside anything it remembered about the manuscript. It asked for up to five candidate plants, each with a confidence (low, medium, high), the features of the drawing behind it, and old names.

- Models: Claude Opus 5.5, Claude Sonnet 5.5 and Gemini 3.1 Pro (through OpenRouter, a service that resells access to many models).
- Pages: 88 of the 97 open plant pages. Nine open plant pages had no photograph of a single page and were not asked: f90r1, f90r2, f90v1, f90v2, f94v, f95r1, f95r2, f95v1, f95v2.
- Gemini stopped at the spending limit after 81 pages. After a top-up, the other 7 pages (f9r, f9v, f93r, f93v, f94r, f96r and f96v) were run too, so all three models now have all 88 pages.
- GPT-5 was planned and got no pages.

The script is `src/plants_ai_run.py`. It reads every answer and turns each plant name into the accepted Latin name, using the same lookup table as the published list (`src/plants_norm.py`). It then counts agreement and writes the files listed at the end. All numbers here are in `results/plants_ai.json`.

## The answers, model by model

| | Opus 5.5 | Sonnet 5.5 | Gemini 3.1 Pro |
|---|---|---|---|
| Pages asked | 88 | 88 | 88 |
| Pages where it named at least one plant | 63 | 44 | 88 |
| Pages where it said the drawing was too stylised to name | 25 | 44 | 0 |
| Plant names given | 112 | 85 | 328 |
| Of these, a full species / a genus only | 84 / 28 | 69 / 16 | 265 / 63 |
| Confidence high / medium / low | 1 / 5 / 106 | 1 / 5 / 79 | 3 / 109 / 216 |
| Answers that said they recognised the manuscript | 0 | 0 | 0 |

The two Claude models were cautious: nearly every name is "low", and Sonnet gave nothing on half the pages. Gemini always named something and called a third of its names "medium". Gemini also has favourites: it offered cardoon or artichoke (Cynara cardunculus) on 15 pages and cornflower (Centaurea cyanus) on 11.

22 of Gemini's answers needed repair. 11 were wrapped in a code block, which was removed. 11 were cut off part-way; for those only the complete candidates were kept.

### Names

The answers used 236 different names. 117 of them are already in the published table (on some page). 11 names were changed to the accepted name, for example Tamus communis to Dioscorea communis and Hieracium pilosella to Pilosella officinarum. One lookup in the shared table turns the genus Carlina into one species; the script does not apply that to answers that named only the genus.

Two names could not be mapped, and were left out rather than guessed: "Boraginaceae" and "Filicopsida" (Gemini, page f56r). Both are names of a larger group of plants (a family and the ferns), not a genus.

### Did the models recognise the manuscript?

No answer reported recognising the manuscript (0 of 264), because the request gave the models nowhere to report it. It told them to set any recognition aside and asked for nothing but plant names. So the zero means "not reported", not "not recognised", and memory of the published identifications cannot be ruled out.

## How the counts were made

A page "agrees at species level" when two models (or all three) named the same species anywhere in their lists. "At genus level" means they named plants from the same genus. "Top choice" counts only each model's first name.

The chance level comes from a shuffle. Each model's answers were dealt out to the pages at random, each model separately, 10,000 times, and the count was made again each time. This keeps each model's habits (its favourite plants, how many names it gives, how often it gives none) but breaks the link to the page. The tables give the real count, the average count after shuffling, and the count that only 5 in 100 shuffles reached.

32 such tests were run. In every one, no shuffle reached the real count. With 10,000 shuffles, that means the chance of getting this by luck is under 1 in 10,000 for each test.

## How often the models agree with each other

All 88 pages (every model answered every page):

| Agreement | Real count | Average after shuffling | 5-in-100 shuffle level |
|---|---|---|---|
| Two or more name the same species | 39 | 3.4 | 6 |
| All three name the same species | 16 | 0.0 | 0 |
| Two or more name the same genus | 50 | 7.7 | 12 |
| All three name the same genus | 27 | 0.1 | 1 |
| Top choices: two or more the same species | 23 | 0.9 | 3 |
| Top choices: all three the same species | 8 | 0.0 | 0 |
| Top choices: two or more the same genus | 33 | 2.5 | 5 |
| Top choices: all three the same genus | 13 | 0.0 | 0 |

Two models at a time:

| Pair | Pages | Same species | (shuffled) | Same genus | (shuffled) |
|---|---|---|---|---|---|
| Opus and Sonnet | 88 | 23 | 0.5 | 32 | 1.0 |
| Opus and Gemini | 88 | 30 | 1.6 | 43 | 3.9 |
| Sonnet and Gemini | 88 | 20 | 1.4 | 32 | 3.1 |

Opus and Sonnet are made by the same company and may share training, so their agreement counts for less than agreement with Gemini.

All three models named something on 39 of the 88 pages; two did on 29 pages; only Gemini did on 20.

## How often the models match a published identification

For each page, a "match" means a model named a plant that a published source also proposed for that page. Published names that the source itself rejected or doubted are left out. Every one of the 88 pages has at least one published candidate, and the published table has about five names a page, which makes a match easier. The shuffle allows for that.

| Model | Pages | Any name, same species | (shuffled) | Any name, same genus | (shuffled) | Top choice, same species | (shuffled) |
|---|---|---|---|---|---|---|---|
| Opus 5.5 | 88 | 21 | 0.7 | 29 | 1.8 | 19 | 0.5 |
| Sonnet 5.5 | 88 | 16 | 0.5 | 24 | 1.3 | 16 | 0.5 |
| Gemini 3.1 Pro | 88 | 29 | 2.5 | 45 | 5.7 | 15 | 0.8 |
| Any of the three | 88 | 35 | 3.7 | 51 | 8.4 | 28 | 1.7 |

The page counts include the pages where a model gave nothing. Sonnet named a plant on only 44 pages; on 16 of those (about a third) its name matches a published one.

Because the size of this match was a surprise, I checked it a second way: keep the model answers fixed and shuffle the published lists among the pages instead. The result is the same: 35 of 88 pages match at species level (about 2.8 by chance) and 51 of 88 at genus level (about 6.6).

### Why this is not confirmation

The models were trained on large amounts of web text. The published identifications (blogs, forum threads, papers, long-standing online plant lists and others) are very likely in that text, often next to the page numbers. So a model could match a published name because it remembered it, even when told not to. No answer reported recognising the manuscript, but the request gave nowhere to report it, so that tells us nothing. The shuffle cannot rule memory out either.

There is one hint that memory is not the whole story. Of the 54 species that two or more models named for the same page, 31 are not in the published table for that page. But the published table is not complete (a 2019 book-length study, listed under Sources, was not harvested because it is behind a paywall), so I'm not sure how much weight this hint can take.

## Pages with the strongest agreement

All three models named the same species on each of these pages. They are ordered by how many models agreed, then by the models' confidence.

| Page | Species all three named | Top-ranked candidate | Also in the published table? |
|---|---|---|---|
| f9v | Viola tricolor (wild pansy), Viola arvensis (field pansy) | wild pansy | yes |
| f23v | Borago officinalis (borage) | borage | yes |
| f16r | Cannabis sativa (hemp), Vitex agnus-castus (chaste tree) | hemp | yes |
| f33r | Papaver somniferum (opium poppy), Hyoscyamus niger (henbane) | opium poppy | yes |
| f10r | Centaurea cyanus (cornflower), Cichorium intybus (chicory) | cornflower | yes |
| f23r | Geranium pratense (meadow cranesbill), Aconitum napellus (monkshood) | meadow cranesbill | no |
| f35v | Vitis vinifera (grape vine), Hedera helix (ivy) | grape vine | yes |
| f39v | Cichorium intybus (chicory) | chicory | no |
| f41v | Daucus carota (wild carrot) | wild carrot | yes |
| f87v | Achillea millefolium (yarrow), Bellis perennis (daisy) | yarrow | yes |

16 pages in all had a species named by all three; these are the first ten by the order above.

## Pages with the least agreement

38 of the 88 pages share no genus between any two models. On two of them all three models named plants, and the names have nothing in common:

| Page | Opus 5.5 | Sonnet 5.5 | Gemini 3.1 Pro |
|---|---|---|---|
| f25r | Mentha, Parietaria officinalis | Mercurialis annua, Lamium | Cornus sanguinea, Lonicera xylosteum, Gentiana cruciata |
| f65v | Scabiosa, Sanguisorba officinalis | Eryngium campestre, Daucus carota | Centaurea cyanus, Astrantia major, Carduus |
| f11r | Rosmarinus officinalis, Lavandula | nothing | Brassica oleracea, Echinops, Eryngium |
| f13v | Sempervivum tectorum | nothing | Cynara cardunculus, Prunella vulgaris, Phyteuma |
| f14r | nothing | Lilium bulbiferum, Iris pseudacorus | Bistorta officinalis, Centaurea nigra |
| f20v | nothing | Dipsacus fullonum, Gentiana | Cynara cardunculus, Centaurea cyanus, Scabiosa |
| f22r | Ribes rubrum | nothing | Sanguisorba officinalis, Botrychium lunaria, Papaver somniferum |
| f25v | Dracunculus vulgaris | nothing | Isatis tinctoria, Plantago lanceolata, Dracaena draco |
| f26v | Sanguisorba minor | nothing | Scabiosa columbaria, Anemone apennina |
| f27v | nothing | Inula helenium, Aster amellus | Geum urbanum, Sanguisorba officinalis, Filipendula vulgaris |

After the first two, the order is by page number among pages where two models named something with no genus in common. (The table shows each model's first two or three names.)

## The merged files

The combined rank was fixed in the script before any agreement number was looked at. For each page, every candidate (from a model or a publication) is sorted, best first, by:

1. the number of independent sources naming it. Each published source group counts once (a source that only repeats others counts zero). The two Claude models together count once, because they come from one maker. Gemini counts once.
2. then the number of models naming it;
3. then the models' confidence added up (high 3, medium 2, low 1);
4. then the number of published rows naming it;
5. then its best place in any model's list.

One effect of this rule only showed after the run. When a model's name and a published name each have one source, the model's name wins the tie (step 2). So the top-ranked candidate is a name no publication gave on 50 of the 88 pages.

For that reason each candidate now also has a second rank, `rank_published_first`, added after the first run. Every candidate in the published table comes before every AI-only one; inside each group the order of the first rank is kept. With it, the top candidate is a published name on all 88 pages.

The later crib test will be run both ways: with the published names only, and with the AI names added. The merged table's `source` field and the two ranks make both runs possible.

`data/plants/ai_candidates.json` holds, for each of the 88 pages: which models answered, each model's one-line description of the drawing, and the ranked candidates with both ranks (`rank` and `rank_published_first`). For each candidate it gives which models named it, their confidence, place in the list and the features they cited, whether the published table has it and from which source groups, and old names: those the models gave (Latin, Italian, German) and, for the 100 most-cited plants, those in `data/plants/names.tsv`. The models' old names come from the models themselves and have not been checked against period sources.

`data/plants/candidates_merged.json` has the 916 published rows, the same rows and columns as `data/plants/candidates.tsv`, plus 525 rows from the models. It adds three columns: `ai_confidence` and `ai_note` (the model's confidence and its reason, empty on published rows) and `source` ("published" or "ai"). The sources' own wording is kept privately, as for `candidates.tsv`, and is not in this file. The existing files were not changed.

## What this does not show

- A model naming a plant is a guess from a stylised drawing. People have studied these drawings for about a hundred years without agreeing on most of them.
- Agreement between models, or with the publications, is not evidence that the drawing shows that plant. The models may share training text, and they may remember the publications.
- None of this is evidence about what the text on the page says. No word of the manuscript is given a meaning here.
- The names are candidates for a later test, nothing more.

## Caveats

- Each model was asked once per page. Asking again might give different names; how stable the answers are was not measured.
- 11 of Gemini's answers were cut off, so its lists are shorter on those pages. Its last 7 pages were run later, in a second batch, with the same request.
- The published table is incomplete and its old names are mostly unsourced (see `data/plants/README.md`).
- The page counts for "least agreement" depend on the order used to break ties; many pages are tied.
- 32 tests were run. All 32 clear the shuffle easily, so a correction for many tests changes nothing.
- `src/plants_ai_run.py` reads the sources' own wording (kept privately) to leave out names a source rejected, so it cannot be rerun from the public files alone.

## Cost

Gemini 3.1 Pro through OpenRouter cost $4.50 for the first 81 pages and $0.43 for the last 7, $4.93 in total. GPT-5 was planned and not run.

The run log (`data/plants/ai/run.log`) records only the first batch of Gemini calls. One line about opening the local key store was removed from the public copy.

## Sources and credit

The manuscript: Beinecke Rare Book and Manuscript Library, Yale University, MS 408, https://collections.library.yale.edu/catalog/2002046 . The page photographs come from it.

Typed text used elsewhere in the project: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .

Published plant identifications used for the comparison (collected earlier into `data/plants/candidates.tsv`; full notes on each in `data/plants/README.md`):

- R. Zandbergen, "Pre-1960's tentative herb identifications" (Theodore Petersen's notes, Ethel Voynich's two notebooks, with H. O'Neill's and Holm's identifications): https://voynich.nu/extra/herb_oldid.html
- E. and E. Sherwood, "The Voynich Botanical Plants": http://edithsherwood.com/voynich_botanical_plants/plant_list.php?page=1 (read through web.archive.org copies)
- E. Velinska, "The Voynich Manuscript: Plant ID List" (2013): http://ellievelinska.blogspot.com/2013/07/the-voynich-manuscript-plant-id-list.html
- S. Bax, "A proposed partial decoding of the Voynich script" (2014): https://stephenbax.net/wp-content/uploads/2014/01/Voynich-a-provisional-partial-decoding-BAX.pdf
- S. Bax blog, "Voynich plants – a biologist's view" and its comments: https://stephenbax.net/?p=460
- Dana Scott, "Voynich Manuscript Pictures": http://www.apprendre-en-ligne.net/crypto/bibliotheque/Voynich/vms/vmspictures.html
- A. O. Tucker and R. H. Talbert, HerbalGram 100 (2013): http://cms.herbalgram.org/herbalgram/issue100/HG100-voynich-online.pdf
- A. O. Tucker and J. Janick, Notulae Botanicae (2017): https://www.hort.purdue.edu/NEWCROP/pdfs/not-bot-2017-45.pdf
- H. O'Neill, "Botanical observations on the Voynich MS", Speculum 19 (1944), as reported by others: https://www.journals.uchicago.edu/doi/10.2307/2856859
- J. Stolfi, page notes: http://www.ic.unicamp.br/~stolfi/voynich/Notes/040/data/
- J. K. Petersen, voynichportal.com "Large Plants" posts: https://voynichportal.com/?s=%22Large+Plants%22
- Cipher Mysteries post on the f17v/f96v/f99r plant: https://ciphermysteries.com/?p=10794
- Voynich Ninja forum, threads 2069 and 3617: https://www.voynich.ninja/printthread.php?tid=2069 , https://www.voynich.ninja/printthread.php?tid=3617
- "Evidence Ledger" spreadsheet (repeats others' identifications; not counted as a source in the rank): https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/
- A Reddit r/voynich post: https://www.reddit.com/r/voynich/

Not used, because the plant list is behind a paywall: A. O. Tucker and J. Janick, *Flora of the Voynich Codex* (Springer 2019), https://link.springer.com/book/10.1007/978-3-030-19377-5 .

AI models: Claude Opus 5.5 and Claude Sonnet 5.5 (Anthropic), Gemini 3.1 Pro (Google, through OpenRouter, https://openrouter.ai ).

AI wrote and ran this, and no person has checked it.
