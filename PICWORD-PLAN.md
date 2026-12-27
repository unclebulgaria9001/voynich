# Pictures and words: the plan (round 17, families E and F)

## The answer first

Both questions in this plan end at "cannot tell". That was fixed at the planning stage, from the page list and from a proof on fake pages. **Nothing was scored on the real pages**: no real picture was ever compared with the real words beside it.

The run script, `src/picword_real.py`, was not run, and the go file it needs was never made. The plan is published so anyone can see why these two questions cannot be answered this way.

- Family E, "a drawn thing has a word", is fixed at "cannot tell" before any word is read. On the open pages, every drawn thing we can list (stars, moon faces, sun faces, stars in a wheel, women in water, jars) sits on too few sheets, or inside one section and one scribe, so a word "of the thing" cannot be told apart from a word of that sheet, section or scribe.
- Family F, "similar pictures, shared words", could be asked on one group only: the plant pages in Currier A by scribe 1 (71 pages on 22 sheets). But the planted proof shows the test is too weak there: at the reference strength it finds a planted link only 4 times in 100, far under the bar of 60 in 100. **So family F is fixed at "cannot tell" as well**, and the real run would compute nothing.

Families A to D (guessed words on the wheels) are in a separate wheel plan. It is still being proved on fake wheels and is not published yet. The round as a whole is described in [ROUND17.md](ROUND17.md).

## In short

- E: which pages show a thing was written into `data/picword/drawn.json` first, from picture notes only (relay passes 3 to 5 and the page list), never from the text.
- E: a thing counts only if it is on at least 4 open pages, on at least 3 sheets, and there are same-section, same-style, same-scribe pages without it on at least 3 other sheets. None passes. Stars, the main case, fail the fair form too.
- F: picture likeness of two plant pages is the share of plant groups (genera) proposed for both, from `data/plants/candidates_merged.json`. That table was frozen in `data/picword/pictures.json` before any word likeness was worked out.
- F: only page pairs on different sheets are compared, inside one section, one writing style and one scribe.
- F: the chance test moves the picture features between whole sheets, so a sheet-only effect cannot pass.
- Four tests are counted for the whole round (A, C, E and F), with the Holm correction across them.
- Nothing is left to compute. The run script would only record the two "cannot tell" verdicts: `python -I src/picword_real.py`, which refuses without `results/picword_go.txt`.

## Family E: a drawn thing has a word

### The question

For a thing drawn on several open pages (stars, a moon face, a sun face), is there a word, or a word stem, that is on all or nearly all of those pages and rare on the others, more than chance allows?

A word stem here means a word of 3 or more signs with its last sign taken off. That is one fixed rule, declared now. It is a second form of the same test, not a separate test.

### Which pages show each thing

The list was written into `data/picword/drawn.json` before any word was looked at. It comes from the picture notes, published as [RELAY-NOTES.md](RELAY-NOTES.md) (passes 3, 4 and 5: firm counts by two readers) and from `PAGES.md` (the page descriptions). Pages where the notes are unsure are kept apart as "unknown" and used on neither side.

| Drawn thing | Open pages showing it | Sheets | Kept? |
|---|---|---|---|
| Stars (main case) | 35 (7 more unsure, left out) | 11 | No: see the fair form below |
| Moon faces | 6 | 2 (I1, N1) | No: too few sheets |
| Sun faces | 4 | 2 (I1, N1) | No: too few sheets |
| Stars in a wheel | 14 | 4 (I1, J1, K1, L1) | No: no same-scribe pages without them on other sheets |
| Women in water | 18 | 7 | No: no matched pages without them on other sheets |
| Jars | 10 | 2 | No: too few sheets |

A sheet here is one folded piece of parchment (a bifolio), as in [SHEET-RESULT.md](SHEET-RESULT.md). Pages on one sheet were written together and share habits, so the chance test must move whole sheets.

### Stars, the main case, and the fair form

Stars are drawn on the 18 starred text pages (folios 103 to 116), on the wheels of folios 67 and 68, on the ring pages where figures hold stars (folios 70 to 73), on folio 58 and on the fold-out (the "Rosettes" page).

The trouble is plain: nearly every star page belongs to one of two groups, and each group is almost all stars.

| Group (writing style / scribe) | Star pages | Their sheets | Pages with no star | Sheets with no star page |
|---|---|---|---|---|
| Currier B / scribe 3 | 17 | 5 (T1, T2, T4, T5, T6) | 6 | 1 |
| No style / scribe 4 | 14 | 4 (I1, J1, K1, L1) | 1 | 0 |
| Currier A / scribe 3 | 2 | 1 (H2) | 0 | 0 |
| Currier B / scribe 4 | 1 | 1 (N1) | 0 | 0 |
| Currier B / scribe not given | 1 | 1 (T2) | 0 | 0 |

The fair form asks for a word that is on star pages in different sections and scribes, and missing from no-star pages of the same sections and scribes. That needs, in at least two groups, no-star pages on at least 2 sheets that hold no star page. No group has that. Folios 57v, 65 and 66 are by other hands or sit on sheets with star pages.

So "a word on all star pages" cannot be told apart from "a word of the starred section" or "a word of scribe 3 or scribe 4". **Family E is fixed at "cannot tell".** This is decided from the page list and the page tags alone, before any word was read.

### How it would have been tested (and is proved on fake pages)

- Statistic: for each word, the share of thing pages that have it, minus the share of other pages in the same groups that have it. The best gap over all words (and, as the second form, over all stems) is the score.
- Chance test: the thing label is moved to other sets of whole sheets, matched for section, writing style and scribe and for page count, and the whole search is redone.
- A lead would have needed a chance value at most 0.0125 (the strictest Holm step for four tests).

The proof used a stand-in: the 71 open plant pages in Currier A by scribe 1, with 4 sheets at random playing the "thing" sheets. Only planted words differ between cases.

| Fake case (200 each) | Found as a lead |
|---|---|
| One made-up word on every thing page (reference) | 200 of 200 |
| One stem on every thing page, with varying last signs | 199 of 200 |
| One made-up word on 2 of every 3 thing pages | 193 of 200 |
| A word already in use (on 10 to 30% of pages) added to every thing page | 198 of 200 |
| Nothing planted (false alarm) | 1 of 200 |

This shows the test works when there is room for it. It does not change the verdict: the real things fail the eligibility rule.

### A later proving ground

An early printed English herbal (Gerard, 1633) was already used to prove some of our other tests ([GERARD-PROOF.md](GERARD-PROOF.md)). Its woodcuts and their plant names could later serve as a known-answer test for E and F: real pictures, real words, and a known link between them. It is not built in this round.

## Family F: similar pictures, shared words

### The question

Inside one section, one writing style and one scribe: are pairs of pages with alike pictures more alike in their words than pairs whose pictures differ? Only pairs on different sheets are compared, because pages on one sheet share words for reasons that have nothing to do with the pictures.

### The picture table, frozen first

`src/picword_pairs.py --features` wrote `data/picword/pictures.json` before any word likeness was worked out. It reads no word.

- Plant pages: the set of plant genera (a genus is the first word of a plant's Latin name) proposed for each page in `data/plants/candidates_merged.json`. That table merges published identifications and three AI models' guesses from the drawings (see [PLANTS-AI.md](PLANTS-AI.md) and `data/plants/README.md`). 1,159 rows were usable. One mistake in this table is described under "A mistake found when publishing" below.
- Picture likeness of two pages: genera proposed for both, divided by genera proposed for either.
- Bathing pages, recipe pages and wheels were counted only, to say why they are dropped.

### Which groups can be used

| Group | Pages | Sheets | Pairs on different sheets | Ways to shuffle whole sheets | Kept? |
|---|---|---|---|---|---|
| Plants, Currier A, scribe 1 | 71 | 22 | 2,390 | about 19 million million | Yes |
| Plants, Currier B, scribe 2 | 14 | 5 | 76 | 12 | No: too few shuffles |
| Plants, Currier B, scribe 3 | 4 | 1 | 0 | 1 | No |
| Plants, Currier B, scribe 5 | 4 | 2 | 4 | 2 | No |
| Bathing pages | 15 | 5 | 18 same-kind pairs | 6 | No: kind of picture goes with the sheet |
| Recipe pages | | 2 | | | No: only 2 sheets |
| Wheels and zodiac pages | | 6 | | | No: kind of drawing goes with the sheet |

On the bathing pages, each sheet carries mostly one kind of picture (pools on M1 and M4, chains on M2 and M5, single and mixed figures on M3). So picture kind and sheet cannot be separated there, as relay lead 27 already noted.

### The statistic

For every pair of kept pages on different sheets, two numbers are worked out: picture likeness (from the frozen table) and word likeness. The score is the rank correlation between them (a correlation of their orders, not their sizes).

Word likeness is measured two fixed ways:

- W1, shared words: distinct words found on both pages, divided by distinct words on either, on equal-size samples (at most 400 words, 10 samples).
- W2, spelling habits: how alike the two pages' first signs, last signs and all signs are (1 minus the Jensen-Shannon divergence, a standard measure of how far apart two sets of shares are), as in [SHEET-PLAN.md](SHEET-PLAN.md).

And compared two fixed ways:

- K1: all pairs on different sheets.
- K2: matched for distance apart in the book. Word likeness is first set against its own average for pairs the same distance apart (1 to 3 leaves, 4 to 8, 9 to 16, 17 to 32, or more). Nearby pages may share both a scribe's mood and a run of similar plants.

That makes four values. The family score is the smallest chance value of the four, judged against the shuffles' own smallest values, so the four looks are paid for.

### The chance test

The picture features are moved between sheets: a whole sheet's pages swap with another sheet that has the same number of kept pages, in the same page order. Sheets stay together, so anything that only follows the sheet stays the same in every shuffle. The real run uses 2,000 shuffles.

### The planted proof

Fake text from the starred pages (Currier B, scribe 3, a section with no plant pages) is poured into the kept group's real structure (same pages, same word counts). The real picture table is used. Then:

- strong, medium, weak: 10, 5 or 2 words in 100 on each page are replaced by a made-up word that belongs to one of the page's own plant genera, picked at random. Pages sharing a genus then share such words.
- sheet only: 10 in 100 words are replaced by a word that belongs to the page's sheet. This must stay quiet.
- near only: 10 in 100 words are replaced by a word that belongs to a run of nearby leaves. Nearness alone, with no link to the pictures, should not pass.
- null: no planted word.

| Fake case (100 each) | Found as a lead |
|---|---|
| Strong: 10 in 100 words carry a genus word | 50 of 100 |
| Medium (reference): 5 in 100 | 4 of 100 |
| Weak: 2 in 100 | 2 of 100 |
| Sheet only (must stay quiet) | 0 of 100 |
| Near only (nearby leaves share words) | 0 of 100 |
| Nothing planted (false alarm) | 1 of 100 |

The false alarms stay at about the rate allowed, and a sheet-only effect never passes, so the chance test is fair. But the power is low. Even when one word in ten belongs to a plant genus, the test finds it only half the time, and at the reference strength (one word in twenty) almost never. The reason, as far as I can tell: most pages are given several genera, most pairs share none, and a planted word is spread over all of a page's genera, so few pairs carry much of the signal.

**Power at the reference setting is 0.04, under the bar of 0.6. Family F is fixed at "cannot tell" and is not run.** The scripts stay in place, so a later round could try a stronger design (for example, one agreed plant per page, from pages where unrelated sources agree) as a new plan with its own proof.

### A mistake found when publishing

The notes in `src/picword_pairs.py` and `data/picword/pictures.json` say that plant names marked as rejected by their source were left out. They were not. The working copy of the plant table had no column with that mark, so the script found nothing to leave out.

The table published here does have the column. Leaving the marked names out would drop 51 of the 1,159 rows and change the plant list of 8 pages.

The proof was not run again with the corrected table. I expect the verdict to stay the same, because the power (0.04) is so far under the bar (0.6), but that is a judgement, not a measurement. The files are kept as they were frozen, mistake included, so the fingerprints below still match.

Because of this, running `--features` in this repository gives a slightly different picture table from the frozen one. Any later plan must build a new table first.

### Overlaps with earlier work

- [BACKLOG.md](BACKLOG.md), round 13 rows on drawn features against words (rows 17, 18, 26, 27, 29, 30 and 46 to 51): those are the ideas this family turns into one counted test.
- [RECIPE-RESULT.md](RECIPE-RESULT.md): claim C, jar words look like each other across pages, gave nothing.
- [ROWLAB-RESULT.md](ROWLAB-RESULT.md): labels in one row or on one page look no more alike than chance.
- [PICREC-RESULT.md](PICREC-RESULT.md): on the recipe pages, more drawings in a row do not get more text (a strong link ruled out).
- [FAVOURITES.md](FAVOURITES.md): pages lean on their own favourite words about as much as prose does; this is why only pairs on different sheets are used.
- [CRIB-PLAN.md](CRIB-PLAN.md) and [CRIB-RESULT.md](CRIB-RESULT.md), round 12: test 3 ("pairs") already asked whether pages whose plant lists share a genus have more alike first words, with published names only. It gave nothing. Family F differs: it uses whole pages, not single words, only pairs on different sheets, the AI names as well, and a sheet-keeping chance test.
- Relay leads 27 to 29 in [RELAY-NOTES.md](RELAY-NOTES.md) (picture kinds going with sheets on the bathing and wheel pages).

## Pass marks and verdicts

- Four tests are counted for round 17: A, C, E and F. The Holm correction is used across them (each test made stricter in turn). A family that is not run counts as p = 1.
- F is run only if its planted power at the reference setting (medium) is at least 0.6. Otherwise it is fixed at "cannot tell". It reached 0.04, so it is fixed at "cannot tell".
- Lead: F passes its Holm step. Nothing: it does not, and the run could be done. Cannot tell: E always; F if the power bar is not met or the run cannot be done.

## What a lead would and would not mean

A lead would mean that, among plant pages by one scribe, pages whose plants have been named alike tend to share more words, beyond what sheets and nearness explain. It would not say which words, what they mean, or that the plant names are right. It would next be checked on pages not used here (the Currier B plant pages, or a held-back group with the owner's yes), with no forecast written now.

Nothing would rule out only a link as strong as the proof could see. It would not rule out a weaker link, a link the plant names miss, or a link in other sections.

This is not a decipherment. No word is given a meaning, a sound or a translation, whatever the result.

## Limits

- The picture likeness comes from proposed plant names, many of them guesses. Wrong names only weaken the test; they cannot make a false lead, because the names were fixed before any word was read and the chance test keeps sheets together.
- The AI names may echo published names the models had seen. That is the same for every page and does not touch the chance test.
- Only one group is usable. A result says nothing about other sections.
- I'm not sure the stem rule for E (drop the last sign) suits this writing; it is moot this round, since E is not run.

## The run script, and why it was not run

`src/picword_real.py` was not run. With both verdicts already fixed, it would only write them down again. No go file was made.

The script refuses unless `results/picword_go.txt` exists, refuses if `results/picword_real.json` already exists, and refuses if any of these files differ from their fingerprints (SHA-256) in `results/picword_plan.json`:

| File | SHA-256 |
|---|---|
| `src/picword_real.py` | `010297f1e1efa4367aecbdd2fe645da3403517930b5ec2a5dcbc340bfdd72aa5` |
| `src/picword_pairs.py` | `a15d67f63348e1a66d76cf96ecdc491902a24ec89a6b960f8595fca02f0a15bf` |
| `src/loader.py` | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `data/picword/pictures.json` | `f59ef47894c0dd768945fe63b4227db24f204a5697910e45fee2f07825bac6a6` |
| `data/picword/drawn.json` | `23d7e23925e20991c8d11912ce458acf6bba59b4a8844558dd58809725ceddf3` |
| `results/picword_drawn.json` | `f2b5f95c191738a5a69b97f18bb026d8e86aa7201552c1d5a5cd0c07fae83f68` |
| `results/picword_planted.json` | `f20f6961230f6eec906807c1e5a6c0ead7cd980524c89791f0e83a30559e50d9` |

To rebuild the proof (in a separate copy, because the second step overwrites the frozen picture table, as explained above): `python -I src/picword_drawn.py --eligibility`, `python -I src/picword_pairs.py --features`, the proof cells (`--proof --cell <name>`), then `python -I src/picword_planted_summary.py` and `python -I src/picword_plan.py`.

## Sources and credit

- Typed text of the manuscript: the transliteration files described at https://www.voynich.nu/transcr.html
- The manuscript: Beinecke Rare Book and Manuscript Library, Yale University, MS 408, https://collections.library.yale.edu/catalog/2002046
- Plant names: the sources listed in `data/plants/README.md` and [PLANTS-AI.md](PLANTS-AI.md).

AI wrote and ran this, and no person has checked it.
