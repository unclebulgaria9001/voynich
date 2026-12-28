# Real scribes plan: do medieval copyists avoid ending a paragraph on one word?

*28 December 2026. Status: published, before any measurement. Nothing has been measured about how the real
paragraphs below end. To check that the readers work, only these were counted: how many paragraphs and lines
each source has, and how many words and letters sit on lines that are not a paragraph's last line.*

## The short version

- The Voynich manuscript almost never ends a paragraph on a line holding a single word: 1.6% of paragraphs,
  where text that "simply runs out" would give about 10.8% ([PARAEND-PLAN.md](PARAEND-PLAN.md)).
- The open question: do ordinary scribes copying a fixed text do the same? So far only one real scribe has been
  measured, the Copiale cipher (1700s), and that scribe did not avoid lone last words.
- This plan measures real medieval scribes in the same way. **Only one source reaches the target size of 60
  paragraphs** (a French book of saints' lives from the late 1200s). Two more come from pooling smaller
  scribes. That gives 3 groups, not the 5 hoped for.

## What is measured

For each scribe, take every paragraph of 3 or more lines. Look at its last line.

- One-word ending: the last line holds a single word.
- Also reported: two-word endings, full last lines (at least 0.9 of the paragraph's middle line width),
  over-long last lines (more than 1.1), and the same shares measured in pixels where the source gives line
  positions.

Then compare with what "text simply runs out" would give. This "free pour" is made from the scribe's own words:

1. Take the words from every line that is not a last line.
2. Pour them, in order, into the same paragraphs. Each paragraph keeps its number of lines. Each line holds what
   the scribe wrote on it plus part of one more word (the next word did not fit).
3. On the last line, the text stops at a point drawn evenly between nothing and a full line (at least one word).
4. Do this 2,000 times. This gives the range of one-word endings a scribe with no habit would show.

This is exactly the method used for the Voynich manuscript and the Copiale scribe, reusing the same code
(`src/paraend_core.py`, `src/paraend_sim.py`).

## The sources

All were downloaded as text only (no page images), each into its own folder under `data/outside/scribes/`.
The counts are of paragraphs of 3 or more lines whose start and end were both seen.

| Group | Source | Date | Language | Kind of text | Paragraphs | Lines | Words per line (middle) | How paragraphs are told apart | How sure |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Paris, BnF, fr. 412, Wauchier de Denain, *Li Seint Confessor* | late 1200s | Old French | prose saints' lives | 98 | 2,466 | 7 | a large painted first letter (drop capital) or a red heading | sure |
| 2 | *Regimiento de los príncipes*, manuscript "Mad_A", hand A | 1400s | Castilian | prose treatise on ruling | 23 | 5,746 | 6 | a red chapter heading or a drop capital | sure, but these are chapter ends |
| 2 | the same work, manuscript "Sev_Z" | 1400s | Castilian | same | 27 | 4,301 | 7 | same | same |
| 2 | the same work, manuscript "Sal_L" | 1400s | Castilian | same | 14 | 3,151 | 6 | same | same |
| 2 | the same work, manuscript "Val_S", hand C | 1400s | Castilian | same | 24 | 3,509 | 8 | same | same |
| 2 | the same work, manuscript "Val_S", hand D | 1400s | Castilian | same | 30 | 3,390 | 7 | same | same |
| 3 | Paris, BnF, fr. 22549, *Sept Sages* (folder name in the source) | 1300s | Old French | prose tales | 32 | 991 | 5 | drop capital | sure |
| 3 | Brussels, KBR, ms 9232, *Examens moraux* | 1400s | Middle French | prose moral treatise | 30 | 1,151 | 7 | a heading or a drop capital | sure |
| report only | Munich, Bavarian State Archives, Auswärtige Staaten, Literalien, Österreich 463 (a formulary) | 1480s | German | copied model letters | 24 | 1,451 | 9 | the title line of each model letter | fairly sure; but each paragraph is a whole letter |

Where they come from, and who made them (all thanks to them):

- Group 1 and group 3: the CREMMA Medieval collection, https://github.com/HTR-United/cremma-medieval,
  licence CC BY 4.0. BnF fr. 412 and others transcribed by Ariane Pinche (École nationale des chartes); KBR 9232
  by Prunelle Deleville (University of Geneva); the *Sept Sages* pages by Camille Carnaille, Prunelle Deleville,
  Sophie Lecomte, Aminoel Meylan and Simone Ventura, under the direction of Y. Foehr-Janssen. The
  collection's own notes list the *Sept Sages* manuscript as fr. 22550, while the folder says fr. 22549; I'm not
  sure which is right.
- Group 2: "Towards a general open dataset and model for late medieval Castilian text recognition", by Matthias
  Gille Levenson, https://doi.org/10.5281/zenodo.7386489, licence CC BY-NC-SA 4.0 (research use only, no
  commercial use). Only the "in domain" transcriptions were taken. The manuscript labels (Mad_A, Sev_Z, Sal_L,
  Val_S) are the dataset's own; I'm not sure of the full shelfmarks.
- Report only: "Diplomatic HTR ground truth dataset for an Early New High German transcription model (15th
  century), Version 2", by Adam Piotr Juszczak and Frederik Skidzun, https://zenodo.org/records/21257167,
  licence CC BY 4.0.

All of these were made to train handwriting-reading software. They keep the manuscript's own line breaks and
give each line's position on the page (ALTO or PAGE files, two common formats for page layout).

## How paragraphs are told apart, and why it is safe

The danger is circular: if "a short line" were used to find where a paragraph ends, short last lines would be
found by design. So line length is never used. A paragraph starts only at a mark the scribe or the decorator
made at the start of a line:

- a drop capital (the transcribers marked its zone or its line);
- a heading in red (a rubric) or a title line, which ends the paragraph above it;
- in the made-up test files only, a TEI `<p>` paragraph.

A paragraph counts only if its start and the next start were both seen. Text before the first start on a run of
pages is thrown away, and so is the paragraph still open at the end of a run. Where the files skip a page, the
open paragraph is thrown away too.

Headings, running titles, margin notes, page numbers, catchwords, words written between the lines and the
stand-alone drop-capital letter are never counted as paragraph lines.

A paraph sign (¶) was not used as a paragraph start. In these manuscripts most paraph signs sit in the middle
of a line: the text runs on, and a new section simply follows on the same line. A paraph that happens to fall at
the start of a line would mostly follow a full line. Using it would make paragraphs look as if they end on full
lines, which would fake avoidance.

How sure:

- Group 1 and group 3: sure. Drop capitals and headings are clear, and the transcribers marked them by type.
- Group 2: sure that these are real breaks, but they are chapter ends, not ordinary paragraphs. Inside a
  chapter the text runs on with paraph signs. These chapters are long (100 to 250 lines). Also, in at least one
  of these manuscripts the red chapter heading can begin on the same row as the last line of the chapter before.
  When that happens, the heading fills the rest of the row, and the scribe had no reason to avoid a lone word.
  The measure script marks such paragraphs and reports the result with and without them. The main count keeps
  them.
- Report only: each paragraph is one whole model letter, not a paragraph inside running prose. Too few (24).

## What was looked at before the plan

- The file formats: tag names, line types, the first characters of lines, and, on one page of a few sources,
  where each line starts. No line ends were looked at on purpose.
- The counts in the table above, from lines that are not last lines only.
- Nothing about last lines: no last-line word counts and no last-line widths. The measure script has not been
  run on real data.

## The rule, fixed before measuring

Each group gets one verdict. Group 1 is a single scribe. Groups 2 and 3 pool scribes who are too small alone:
each scribe's 2,000 pours are made on that scribe's own paragraphs, then added up, pour by pour.

For each group:

- avoids: the share of one-word endings is below half of what the pours give on average, and fewer than 1 in
  100 pours are as low or lower;
- avoids strongly: avoids, and the share is at most 0.30 of the pour average. The Voynich manuscript is at about
  0.15;
- does not avoid: the count sits inside the middle 95% of the pours, and the share is at least 0.6 of the pour
  average;
- unclear: anything else.

Overall:

- with fewer than 3 groups: "cannot tell";
- more than half the groups "does not avoid": "lead". The Voynich habit is unusual for a copied text, and the
  lead from the paragraph-ends test stands;
- more than half the groups "avoids strongly": "nothing". Real copyists do this too, so the habit says nothing
  about whether the Voynich text carries a message;
- anything else: "cannot tell".

With 3 groups, "more than half" means 2 of the 3.

## How well the rule can tell

These are rough figures, from a simple count model and an expected one-word share of 11% to 14%.

- A scribe with the Voynich habit (about 1.6% one-word endings) is called "avoids strongly" about 3 to 4 times
  in 4 with 60 paragraphs, and about 9 times in 10 or better with about 100.
- A scribe with half the free rate is called "avoids" only 15% to 40% of the time. The extra condition (at least
  0.6 of the pour average) stops such a scribe being called "does not avoid" by chance. It is usually called
  "unclear" instead.
- A scribe with no habit is called "does not avoid" about 95 times in 100.

## The check on made-up data

`src/scribes_fake.py` writes fake files in the same formats (ALTO pages with drop capitals, drop-capital zones,
headings, rubrics on a shared row, margin notes, running titles and lines between the lines; and TEI files with
`<p>` and `<lb/>`). Each fake scribe pours random words and then, with a set chance, adds a word whenever a
paragraph would end on one word. The reader and the measure script then had to find the planted numbers.

| Fake scribe | Habit planted | Paragraphs (planted / found) | One-word endings (planted / found) | Pour average | Verdict |
|---|---|---|---|---|---|
| ALTO, no habit | none | 150 / 150 | 22 / 22 | 20.5 | does not avoid |
| ALTO, always avoids | 100% | 150 / 150 | 0 / 0 | 20.1 | avoids strongly |
| TEI, no habit | none | 150 / 150 | 20 / 20 | 20.6 | does not avoid |
| TEI, avoids half the time | 50% | 150 / 150 | 9 / 9 | 20.2 | avoids |
| TEI, no habit, small | none | 70 / 70 | 8 / 8 | 9.1 | does not avoid |

Line counts were found exactly too. The results are in `results/scribes/fake/result_fake.json`, and the
planted truth is in `results/scribes/fake/truth.json`.

## How the measurement will be run, once

1. Publish this page as `SCRIBES-PLAN.md`, with the line "Status: published".
2. Run `python -I src/scribes_measure.py`. It refuses to run without that line. It writes a flag file
   (`results/scribes/RUN-ONCE.flag`) before it starts and refuses a second run.
3. The result goes to `results/scribes/result.json`.

## Limits

- Fewer scribes than hoped. Only one scribe reaches 60 paragraphs. Groups 2 and 3 are pools. A pool mixes
  habits: one avoiding scribe among non-avoiders gives a weak, mixed signal.
- The paragraphs differ from the Voynich ones. Here the breaks are mostly chapter or section ends, often
  followed by a red heading, and the paragraphs are long (a middle of 22 lines in group 1, more than 100 in group
  2). Voynich paragraphs are short. A scribe may treat the end of a chapter differently from the end of a short
  paragraph.
- Word spaces are the transcribers' record. The CREMMA notes say some transcribers copy the scribe's spacing and
  others put spaces between dictionary words. The free pour uses the same words, so the comparison inside each
  source stays fair, but word counts are not comparable between sources.
- Dates: group 1 is from the late 1200s, a little before the 1300 to 1500 window.
- All the sources are copies of known texts. None is a herbal or a recipe book: no suitable one was found with
  the manuscript's own line breaks and paragraph marks.
- The verdict rests on 3 groups, so one group changes it.

## Sources checked and dropped

- Klosterneuburg, Stiftsbibliothek, Cod. 48 (German sermons, 1440s; https://doi.org/10.5281/zenodo.7466927):
  the text runs on. Paraph signs sit mostly in mid-line (44 in mid-line, 9 at a line start), so there is no
  safe paragraph mark.
- Berlin, Ms. germ. oct. 842 and Ms. germ. fol. 1045 (Inzigkofen, German, 1400s;
  https://doi.org/10.5281/zenodo.17978574): complete and well made, but the text runs on, and no paragraph or
  initial is marked. The space left for painted initials could be found from line starts in only about 40
  places, too few.
- Notre-Dame de Paris chapter registers (e-NDP, Latin, 1326 to 1504; https://zenodo.org/records/7575693): the
  "block" region is a whole column of entries, not one entry. Entries could only be split by the gap between
  lines, and the gaps do not fall into two clear sizes.
- Liber (Bersuire's French Livy and Trevet; https://github.com/CIHAM-HTR/Liber): only 10 pages per manuscript,
  and the line types in the files cannot be read, so no drop capitals are marked.
- Gallicorpora, French manuscripts of the 1400s (https://github.com/Gallicorpora/HTR-MSS-15e-Siecle): every
  manuscript gives 26 paragraphs or fewer.
- Other CREMMA manuscripts: BnF fr. 24428 (16 paragraphs) and Pennsylvania codex 660 (368 lines in all) are too
  small. The rest are verse or song.
- HTRomance collections (French, Italian, Latin, Spanish): at most about 10 columns per manuscript.
- Trinity College Cambridge MS O.8.35 ("dyngley-data"): only 35 leaves and 656 lines, mostly short notes and
  recipes, and the edition itself suggests a 1500s writer.
- DISTINGUO (Latin preaching collections, late 1200s to late 1400s, 318 pages;
  https://doi.org/10.34847/NKL.48AD8B8D): could not be downloaded, because its host (Huma-Num) is closed from
  22 December to 4 January. It is worth checking after that.
- The Medieval Nordic Text Archive (Menota): diplomatic transcriptions with line ends and paragraphs, but no
  bulk download was found.
- Notarial charters (AMSMB, Königsfelden and others): each charter is a single paragraph, which the brief rules
  out.

AI wrote this plan, and no person has checked it.
