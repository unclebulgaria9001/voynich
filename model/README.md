# The model: a map of everything we know

*The plan and the full picture are in [../MODEL-PLAN.md](../MODEL-PLAN.md). This page explains the four evidence tables. Beside them are [runs.csv](runs.csv) and [run_files.csv](run_files.csv) (every recorded run, with links to its code and raw results; the `link_basis` column says how sure each link is, and links "saved together with the rows" may belong to a neighbouring run), [texts.csv](texts.csv) (every comparison text we hold, with where it came from) and the other people's work in [OUTSIDE.md](OUTSIDE.md).*

This folder turns the project's written record into four tables. Together they show what the manuscript might be,
what our tests found, and how each finding bears on each idea. It is not a reading of the manuscript. It gives no
word a meaning, and nobody can read the manuscript.

## How it was made

An artificial intelligence (AI) model made these tables on 28 December 2026 by reading the project's own write-ups
and result files. No person has checked them. No manuscript text was read and no test was run to make them.

Where a later correction or review changed a grade, the corrected grade is used (see CORRECTIONS.md and the two
reviews of 28 December 2026).

## The four tables

All four are plain comma-separated values (CSV) files in UTF-8, with one header row.

| File | One row is | Rows |
|---|---|---|
| ideas.csv | one idea of what the text is, placed in a tree | 51 |
| findings.csv | one result on record, with its grade and its rows in TRIED.csv | 86 |
| evidence.csv | one link: how one finding bears on one idea | 116 |
| open_questions.csv | one thing the record says is not yet tested, or cannot be tested with what we have | 30 |

## How they link

```
 1. ideas.csv            each idea has an idea_id and a parent_id (the idea it sits under)
        ^
        |  idea_id
        |
 2. evidence.csv         one row = one finding + one idea + how it bears + how strongly + who says so
        |
        |  finding_id
        v
 3. findings.csv         each finding names its source page and its rows in TRIED.csv

 4. open_questions.csv   each open question points at one idea by idea_id
```

To see everything on one idea, pick its idea_id in ideas.csv, find its rows in evidence.csv, then look up each
finding_id in findings.csv.

## The words used

Grades in findings.csv:

- confirmed on fresh held-back data: held up once on leaves kept back and never used before. This is the record's
  own word for those checks. Since 28 December 2026 no page is fresh, so no later test can earn it.
- lead: a pattern was found that is worth a closer look. It is not a finding about meaning.
- nothing: the test looked for a fit or a pattern and found none.
- cannot tell: the test could not decide, often because it was too weak or its rule was faulty.
- stopped before the book: never run on the manuscript (a tool check, or a test stopped after its made-up-text trial).
- corrected or withdrawn: the record has since taken the claim back or changed it.

Bearing in evidence.csv:

- counts against: the finding makes the idea less likely.
- fits: the finding is what the idea would lead you to expect. Fitting is weak support, because other ideas often fit too.
- rules out a narrow form: one particular version of the idea is out; others stay open.
- says nothing either way: the finding was tested with the idea in mind but cannot decide it.

The who_says column says whose judgement the link is. "our write-up" means the project's own result page says it.
"first review" and "second review" are the two outside reviews of 28 December 2026. "your own reading" means the AI
that made these tables judged it, and nobody else has said so. Treat those links with the most care.

Strength (weak, medium, strong) is the same AI's judgement of how much the finding moves the idea.

## Where each idea stands

Counted from evidence.csv. Only ideas with at least one link are shown. The state line uses only the verdict
words lead, nothing and cannot tell.

| Idea | Counts against | Rules out a narrow form | Fits | Says nothing | State |
|---|---|---|---|---|---|
| no message: text made by a method (`NM`) | 0 | 0 | 3 | 5 | cannot tell: the writing habits fit it, but no test yet tells it apart from a message. |
| copy-and-change from nearby words (`NM.CC`) | 6 | 0 | 0 | 3 | nothing: copied text misses the line-start habit, and near copies are not copied from just above. |
| line-by-line habit maker with page settings (`NM.LM`) | 1 | 0 | 5 | 1 | lead: the closest maker so far (6 of 7 hard measures on reused pages), still not a match. |
| table and card with holes (`NM.TC`) | 1 | 0 | 0 | 0 | nothing: our build scored a little worse than our copying text. |
| writer making text up on the page as they go (`NM.WR`) | 0 | 0 | 3 | 2 | lead: line starts and paragraph ends fit it, but real copyists share some of these habits. |
| cipher of ordinary language (`CI`) | 1 | 0 | 1 | 0 | cannot tell: page settings look rule-like, but no reading holds and no cipher we built fits. |
| one sign per letter (`CI.SUB`) | 3 | 3 | 0 | 0 | nothing: letters far too easy to guess, and no names found under plain codes. |
| several signs per letter (many changing spellings) (`CI.HOM`) | 2 | 2 | 0 | 1 | nothing as we built it; other designs of this cipher: cannot tell. |
| many changing spellings plus copying earlier words (`CI.HOM.CP`) | 1 | 0 | 0 | 0 | cannot tell: never built; the copying it needs is small at most. |
| each letter written as a group of signs (verbose cipher) (`CI.VRB`) | 1 | 0 | 0 | 0 | nothing for the two tuned makers tried. |
| groups of one fixed length (`CI.VRB.FX`) | 1 | 0 | 0 | 1 | cannot tell: the pass mark failed, so nothing was learned. |
| groups of mixed length, spaces are real word breaks (`CI.VRB.WB`) | 0 | 1 | 0 | 0 | nothing for about two or more signs a letter; cannot tell near one sign a letter. |
| groups of mixed length, spaces mean nothing (`CI.VRB.NS`) | 0 | 0 | 0 | 1 | cannot tell: the rule could not fail. |
| several letters per sign (syllable or letter-pair signs) (`CI.SYL`) | 0 | 1 | 0 | 1 | cannot tell: only letter-pair ciphers as we built them were tried. |
| filler signs with no meaning (`CI.FIL`) | 0 | 1 | 0 | 0 | nothing for the named filler signs; other fillers untested. |
| code book, nomenclator or word code (`CI.CB`) | 0 | 1 | 0 | 3 | cannot tell: our tools cannot detect a code book. |
| number code written in signs (`CI.NUM`) | 1 | 0 | 0 | 1 | nothing readable: the close fit needs numbers that cannot be read back. |
| text in another order (`CI.ORD`) | 0 | 1 | 0 | 0 | nothing for six reading orders, with a weak check. |
| cipher with a memory or letter-pair mixing (`CI.MEM`) | 0 | 1 | 0 | 0 | nothing as built, first half of the pages only. |
| repeating key (`CI.KEY.PER`) | 0 | 1 | 0 | 0 | nothing for keys the finder can see; very weak keys could be missed. |
| a new key for each line (`CI.KEY.LN`) | 1 | 0 | 2 | 0 | cannot tell: the line-end cut fits it, but a writer who avoids repeats fits the line starts better. |
| picture, page or sheet sets the key (`CI.KEY.PG`) | 1 | 1 | 0 | 1 | nothing for a page-set disc or table, or a plain sheet swap; the mild form is untested. |
| shortened Latin by the scribes' own rules (`SH.LAT`) | 1 | 0 | 0 | 0 | nothing: letters get harder to guess, not easier. |
| heavy abbreviation with spaces that are not word breaks (`SH.ABB`) | 0 | 0 | 0 | 1 | cannot tell: untested. |
| each word or syllable one symbol (`SH.LOG`) | 1 | 0 | 0 | 0 | nothing as we built it. |
| a real language written plainly in an unknown script (`LA`) | 6 | 0 | 1 | 2 | nothing for a plain language as the signs are cut; our own planted check is still owed. |
| a Romance language (Latin, Italian, French, Occitan, Spanish, Catalan, Venetian) (`LA.ROM`) | 0 | 1 | 0 | 0 | nothing for plant names written plainly; narrow. |
| a Germanic language (German) (`LA.GER`) | 0 | 1 | 0 | 0 | nothing for plant names written plainly; narrow. |
| real language set out one verse or entry to a line (`LA.VERSE`) | 1 | 0 | 2 | 0 | cannot tell: the line-end cut fits, the line-start habit does not. |
| a language with much shorter words than the seven we tried (`LA.SHORT`) | 0 | 0 | 0 | 1 | cannot tell: untested. |
| language families tested only by the letter measure (`LA.FAR`) | 1 | 0 | 0 | 0 | nothing on the letter measure; no other test. |
| list, glossary or inventory, one entry a line (`TH.LST`) | 1 | 0 | 2 | 0 | nothing for one entry a line; a list over several lines is open. |
| numbers, counts, tables or accounts (`TH.NUM`) | 1 | 0 | 0 | 0 | nothing for plain numbers, counts and tables. |
| recipes or remedies (`TH.REC`) | 2 | 0 | 0 | 1 | nothing for plain recipes; recipes in a two-group cipher not covered. |
| a calendar count of days (`TH.CAL`) | 1 | 0 | 0 | 0 | nothing found, but the bathing tests were weak. |
| music notation (`TH.MUS`) | 0 | 0 | 0 | 1 | cannot tell: the test was blind even to real chant. |
| thin content wrapped in rule-made padding (`TH.PAD`) | 0 | 0 | 1 | 0 | cannot tell: kept alive because no maker has been found. |
| spaces put in by a pen habit, not real word breaks (`OT.SPACE`) | 2 | 0 | 0 | 0 | nothing: sure spaces are real gaps in the ink. |
| the signs are cut wrongly (pen strokes are the real units) (`OT.SPLIT`) | 0 | 1 | 0 | 1 | nothing for two stroke mappings. |
| the patterns come from the typist, not the scribe (`OT.TRN`) | 1 | 0 | 0 | 3 | cannot tell: two page leans are in the ink; paragraph ends and a second typed copy are unchecked. |
| the labels name the things drawn (`OT.LAB`) | 4 | 1 | 3 | 2 | nothing so far: labels are rare and start with o, but no test ties them to their drawing or text. |

The overall picture: no idea has a lead about meaning. The firmest results are habits of the writing (page and
sheet spelling habits, the line-start habit, label habits). The two outside reviews say those habits cannot yet tell
a message from no message.

## Findings by grade

| Grade | Findings |
|---|---|
| confirmed on fresh held-back data | 8 |
| lead | 23 |
| nothing | 31 |
| cannot tell | 13 |
| stopped before the book | 9 |
| corrected or withdrawn | 2 |

## Things to know before using the tables

- Many results were checked on the second half of the open pages. That half has been reused since, so it is not
  fresh. Those results are graded lead or nothing, never confirmed.
- Some findings have no row in TRIED.csv, because the record added rows only for some write-ups. Their tried_rows
  cell is empty, and the date is read from the page.
- TRIED.csv row 339 (the frozen plan for the held-back run) is a plan, not a result, so no finding uses it.
- A finding with no link in evidence.csv bears on no idea in a way the record states.

## Credits

The tables only summarise the project's own pages. The outside sources those pages use, such as the
transliterations by René Zandbergen and Gabriel Landini and by Takeshi Takahashi, are credited in SOURCES.md.
