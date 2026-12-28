# Real scribes result: do medieval copyists avoid ending a paragraph on one word?

*28 December 2026. Run once, at 08:23 UTC, by the plan published first ([SCRIBES-PLAN.md](SCRIBES-PLAN.md)). The public copy of the plan was checked by its fingerprint before the run. The numbers are in `results/scribes/result.json` in this repository. No Voynich text was read for this run, so it adds nothing to the count of tests on the book.*

## The short version

The rule fixed in advance gives the word **lead**: 2 of the 3 groups of real scribes do not avoid one-word last lines.

It is a weak lead, and here is why, in plain words:

- The one scribe big enough to stand alone does avoid them, about half as strongly as the Voynich manuscript (0.31 of expected against 0.15).
- So a real copyist of a real text can have this habit. The habit alone cannot tell a message from no message.
- What still sets the Voynich manuscript apart is something else: its last lines are rarely full. Real scribes who avoid a lone last word do it by filling the last line.

## The numbers

```
 1. the scribe's words          2. poured in with no habit        3. compare the last lines
    (not from last lines)          2,000 times                        with what the scribe wrote

    word word word word            word word word word                one-word endings:
    word word word ...      -->    word word word word        -->     written  vs  poured
                                   word                               full last lines:
                                                                      written  vs  poured
```

| Group | Paragraphs | One-word endings | Expected if text just ran out | Written as a share of expected | Trials as low | Verdict |
|---|---|---|---|---|---|---|
| 1. French saints' lives, BnF fr. 412, late 1200s (one scribe) | 98 | 5 (5.1%) | 16.2 (16.5%) | 0.31 | 1 in 1,000 | avoids |
| 2. Castilian *Regimiento de los príncipes*, five hands, 1400s | 118 | 15 (12.7%) | 17.8 (15.1%) | 0.85 | 29 in 100 | does not avoid |
| 3. Two smaller French prose books, 1300s and 1400s | 62 | 8 (12.9%) | 10.1 (16.2%) | 0.80 | 31 in 100 | does not avoid |
| For comparison: the Voynich manuscript ([PARAEND-RESULT.md](PARAEND-RESULT.md)) | 667 | 11 (1.6%) | about 72 (10.8%) | 0.15 | 0 in 2,000 | |

Report only, too small to count: a German book of model letters from the 1480s, 1 of 24 against 2.8 expected.

## What does not fit the word "lead"

1. **Group 1 only just misses "avoids strongly".** The line was 0.30 of expected; this scribe is at 0.31. In 6 of the 98 paragraphs a red heading shares the row of the last line. Without those 6 it is 3 of 92, about 0.21 of expected, which would have been "avoids strongly". The plan said the main count keeps them, so the verdict stays "avoids".
2. **Group 2 depends on headings.** In 48 of its 118 paragraphs a red chapter heading starts on the same row as the chapter's last line, so the scribe had no reason to mind a lone word there. In the other 70 paragraphs there are 7 one-word endings (10%), against about 15% expected. Three of the five hands have none at all in such paragraphs (0 of 10, 0 of 10, 0 of 13). These are small numbers, and this split was set out in the plan as a second view, not as the verdict.
3. **The pools hide single scribes.** Inside the pools, two hands sit at about a third to a half of expected (1 of 24, and 3 of 32). Each is too small to call.
4. **These are chapter ends, not short paragraphs.** The Voynich paragraphs are short and have no headings. A scribe may treat the two differently.

## The part that looks more useful: full last lines

Share of paragraphs whose last line is full, or nearly (at least 0.9 of a normal line):

| Scribe | Full last lines | Expected if text just ran out |
|---|---|---|
| French saints' lives, BnF fr. 412 | 69% | 24% |
| German model letters (report only) | 71% | 17% |
| *Sept Sages* | 56% | 25% |
| *Regimiento*, Seville hand | 48% | 22% |
| *Regimiento*, Valencia hands C and D | 38% and 40% | 21% and 22% |
| *Regimiento*, Salamanca hand | 36% | 27% |
| *Regimiento*, Madrid hand; *Examens moraux* | 17% and 17% | 24% and 23% |
| The Voynich manuscript | 7.5% | 17.5% |

Seven of the nine real scribes have more full last lines than a text that just runs out, most of them far more. They filled the last line, by stretching, by adding line fillers, or by letting the heading follow on the same row. The scribe who avoids lone words (group 1) does it this way.

The Voynich manuscript goes the other way: fewer full last lines than expected, and fewer one-word ones too. Its last lines bunch in the middle of the line. None of the nine real scribes shows that pair of habits. But this sets unlike beside unlike: these are formal book hands ending chapters, most with a red heading, and the Voynich paragraphs are short ones in what looks like a working book. An outside review ([REVIEW3-2026-12-28.md](REVIEW3-2026-12-28.md)) says not to carry the comparison forward until like is set beside like, and we agree.

This comparison was **not** in the plan's rule. It is a thing seen after the run, so it is an idea to test, not a finding.

## What it is worth

- On "do real copyists avoid lone last words?": some do, some do not. The habit by itself is not a sign of a text shaped while writing.
- On the Voynich manuscript: the lead from the paragraph-ends test stands by the rule, but it now rests on the shape of the whole last line (rarely one word and rarely full), not on the lone words alone.
- It says nothing yet about a message.

## Limits

- Three groups, one of them a single scribe. One group changes the verdict.
- No herbal, recipe or medical book with the scribe's own line breaks and paragraph marks could be found. All sources are prose copied from known texts.
- Where a word ends is the transcriber's record. The comparison inside each source is fair; word counts across sources are not comparable.
- The source's own notes and folder name disagree on the shelfmark of the *Sept Sages* manuscript (fr. 22549 or fr. 22550). We are not sure which is right.
- One more source (Latin preaching collections, 318 pages) could not be fetched because its host is closed until 4 January 2027.

## What would settle more

1. A plan, written before any count, for "few one-word and few full last lines together", tried on made-up texts first, then on these same scribes and any new ones.
2. More scribes with short paragraphs and no headings, if any can be found.
3. A check of a random sample of Voynich paragraph ends against the photographs, by a person.

## Sources and thanks

- CREMMA Medieval collection, https://github.com/HTR-United/cremma-medieval, licence CC BY 4.0 (groups 1 and 3).
- Matthias Gille Levenson, "Towards a general open dataset and model for late medieval Castilian text recognition", https://doi.org/10.5281/zenodo.7386489, licence CC BY-NC-SA 4.0 (group 2).
- Adam Piotr Juszczak and Frederik Skidzun, "Diplomatic HTR ground truth dataset for an Early New High German transcription model (15th century), Version 2", https://zenodo.org/records/21257167, licence CC BY 4.0 (report only).

The full credits are in [SCRIBES-PLAN.md](SCRIBES-PLAN.md) and [SOURCES.md](SOURCES.md). Only counts are published here, not the transcriptions.

AI wrote this page, and no person has checked it.
