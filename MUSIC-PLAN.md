# Is the Voynich text music notation? A test plan

Plan written 26 December 2026, before any music was downloaded and before any music or manuscript number was
computed for this test. The same choices are frozen in `results\music_plan.json`. No decoding is tried and no sign is
given a meaning.

## The answer

We would test the idea in two cheap ways, each a few minutes of computer time on this machine.

1. A known-answer comparison. Take real medieval chant, written out as a stream of signs in six ways (notes as
   pitches, notes as steps up or down, neume shapes, with and without long notes, grouped into "words" by syllable or
   by neume). Pour each into the Voynich's own page and line sizes and score it on the project's ten frozen measures,
   beside prose, ciphers and the copy-and-change makers already scored the same way. If the text were notation, music
   should sit closer to the Voynich than prose does, and closer than meaningless made text does.
2. A random-keys control. The forum poster's sign-to-note tables could not be read (see below), so we use an honest
   stand-in: give every Voynich sign a random step (down two, down one, repeat, up one, up two) or silence, 100 keys
   at a time, and ask whether the Voynich's own sign order makes more melody-like lines than the same text with its
   words shuffled on the page. This shows how much a free choice of key can find by chance.

The cost: one open download of about 33 MB (a CC0 chant corpus), two small new scripts, and well under an hour of
running. Only the first ("explore") half of the open pages is used. **No clean confirming pages remain**: the second
half has been used before, and the held-back leaves are not part of this plan and will not be opened for it. So any
result here is exploratory.

Honest prior: the idea is unlikely. It is still worth one cheap test, for one reason given at the end of the next
section.

## What the forum posts claim

Both links were tried on 26 December 2026: the short links, `old.reddit.com`, and the `.json` form. All were refused
(a "forbidden" answer, HTTP 403, or a redirect to the login page). So this summary works only from the description we
were given, not from the posts themselves.

As described to us, a forum poster on r/voynich proposes that the Voynich text is music notation. They built a
"Voynich songbook": a web page that plays a page of the manuscript under a chosen key. One key is "Byzantine neumes,
signs are steps" (each sign moves the note up or down, as Byzantine chant signs do). Options include treating the
"bench" sign (EVA `ch`, the joined pair of c's) as silent, sounding each word as a chord, holding the last note of a
word twice as long, holding the sign `q` twice as long, and adding a drone (a held bass note).

We do not know whether the poster published the full sign-to-note tables. If they did, part B below can be rerun on
them exactly as fixed here.

## What others have said before

We found no published, peer-reviewed proposal that the text is music. We found forum and blog ideas only:

- A 2025 Voynich Ninja thread ("Resonance") says the text has the format of chants and mantras and gives a melody
  outline in up, down and repeat letters for lines 4 and 5 of a page. No counts or tests are given, and the stated
  repeating unit does not match its own outline.
- A 2026 Voynich Ninja thread compares the signs with Gregorian neumes, sorts signs by height, and says the up-down
  changes of sign height are steady from page to page and near a chant sample. The figures are only in pictures, and
  sign heights were judged by eye.
- In the comments of a 2017 Cipher Mysteries post about a Byzantine music manuscript, readers note that several
  researchers have wondered whether the Voynich encodes music. One explains that Byzantine notation writes each note
  as a step from the one before, and says they found no link to Voynich words.
- A 2024 blog post argues for two sung lines in counterpoint learned by ear, and itself notes there are no
  instruments and no signs of notation in the book.
- Against, in the same threads: no music-like pattern has come out of years of statistical work, and low letter
  "surprise" does not point to music in particular.

Links are under "Sources and credit".

## Why it is unlikely, and why one test is still worth it

Against:

- There are no staff lines and no signs set at different heights above a text, which almost every medieval notation
  has.
- The layout is prose: paragraphs that fill the width, labels beside drawings of plants, stars and bathing figures.
  Chant books set notes above words; they do not run notes in paragraphs.
- There are about 240 pages of it, with no sung words beside the notes (chant always carries its text).
- The signs and words look like nothing known. Real neume groups are 1 to 4 notes, mostly 1 or 2; Voynich words have
  a strict front, middle and end order of signs (see `STATUS.md`).

For:

- Music repeats itself at short range, and a melody often comes back with a small change. That is exactly what
  language does not do and the Voynich does: Currier B repeats the word just before 1.45 times as often as a shuffle
  of the same page, while no real prose we tried goes above 0.75 (`FAVOURITES.md`). About 45% of words have a near
  copy in the three lines above (`CIPHERS2.md`). A notation would also explain why the next sign is so easy to guess
  (2.0 against 2.77 to 6.14 in 311 languages, `RESULTS.md`): a small set of step signs gives just that.

So the test is cheap and the "for" side is specific. It is worth one run.

## What would be true if the text were notation (predictions that need no key)

A free choice of key can make almost anything sound like a tune. So the main predictions below do not depend on which
sign stands for which note.

1. Few signs, very easy to guess. A stream of pitches or steps has a small alphabet with strong rules about what comes
   next. Measure M1 (how hard the next letter is to guess) should be low, near the book's 2.0.
2. Immediate repeats and near copies. Chant repeats a neume or a figure straight away and with small changes. The
   neighbour-repeat ratio (`FAVOURITES.md`) should be above 1 and near copies (M10) high, as in Currier B.
3. Many words seen once, but a heavy core. Neume groups and syllable groups have a long tail. Share of words seen once
   (M8) should be near the book's 0.68.
4. Short words. Syllable groups in chant are mostly 1 to 3 notes, neumes 1 to 4. This is checked against the book's
   word lengths, as a description only.
5. Link from one word's end to the next word's start. In a melody the last note of one group strongly limits the first
   note of the next (they are a small step apart). So the tie (M3) should be strong, as in Currier B (0.26).
6. Line ends. Written music broken at arbitrary places should carry the tie across the break, as prose does. The book
   does not (`LINEBREAK.md`). If music is poured into lines one phrase to a line, phrase ends carry cadence formulas,
   which would give special line endings like the book's (`PLACE.md`, `OPENER.md`).
7. Things notation would have that the book lacks, recorded here but not tested by statistics: staff lines or signs set
   at heights, a sung text under the notes, page layout by piece rather than paragraph, and openings that are new
   pieces rather than paragraphs.

For notations that write steps, such as Byzantine neumes, a stream of step signs should show: one very common "same
note" sign; up and down signs about equally common; after a big leap, a step back the other way (melodies fill gaps);
and lines that wander only a few steps from where they start. Those are the measures in part B.

## Part A: the known-answer comparison

### The music

The music is GregoBase, a large open database of Gregorian chant, in the research copy prepared by its maintainers
(`gregobasecorpus` version 0.4, CC0 licence, 32.5 MB zip). Chant is the best match in time and place for a book of the
early 1400s, and gabc (its text format) gives syllables, neumes and notes, so all six encodings can be made.

Chosen in advance:

- Use only chants whose record is not marked as copyrighted (if the corpus has such a mark).
- Remove exact duplicate transcriptions, and keep one transcription per incipit (opening words) and type of chant, if
  those fields exist. Otherwise keep one per identical incipit text.
- Turn each chant's gabc into notes: a pitch letter `a` to `m` is a staff place; the clef (`c1`-`c4`, `f1`-`f4`,
  with or without `b`) turns it into a scale degree, with the clef's note as 0 (C clef) or 3 (F clef). Flats and
  sharps are ignored. Upper-case letters are notes too. Anything that is not a pitch letter, a clef, a neume break
  (`/`, `//`, `!`, space inside brackets) or a bar (`,` `;` `:` `::`) is dropped, except that a dot `.` or an episema
  `_` after a note marks it long.
- A neume is a run of notes inside one bracket not broken by `/`, `//`, `!` or a space.

### The six encodings (each sign is one character)

| Code | Signs | Words |
|---|---|---|
| E1 | pitch (scale degree) | one syllable's notes |
| E2 | step from the note before (in the same chant; the first note of a chant is left out; steps beyond 6 are capped) | one syllable's notes |
| E3 | step, with long notes written as different signs | one syllable's notes |
| E4 | step | one neume |
| E5 | pitch | one neume |
| E6 | neume shape: one sign per neume, its up-down outline (single note, up, down, up-down and so on; outlines longer than 4 notes capped) | one syllable's neumes |

A seventh, E7, is E2 with each phrase (bar to bar) given its own line instead of pouring words into the book's line
lengths. Pages keep the book's count of lines. This gives music its best chance on line-end measures. Its line
lengths differ from the book's, so it is reported beside the others but is not used for the verdict.

### Samples and shape

- Chants are put in a random order with seed 20261226. Sample 1 takes chants in that order until it has as many
  words as the first-half Currier B paragraph text; sample 2 and sample 3 carry on from there, so the samples share no
  chant. Currier A uses the first part of each sample, cut to the A word count.
- Each sample is poured into the book's own pages and lines, first half only, Currier A and B apart, with
  `controls.pour` and `controls.shape_of`, just as `ciphers2_run.py` does.

### Scoring

- The ten frozen measures (`src\measures.py`, unchanged), as defined in `CIPHERS2.md`.
- Distance and hits exactly as in `ciphers2_run.py`: each gap to the book in spreads, where the spread is how much the
  measure varies over the frozen comparison pool in `results\numbers_measures_explore.csv` (language, cipher and
  nonsense texts). A hit is within half a spread. A measure a text cannot give counts as 2 spreads.
- Beside it: the neighbour-repeat ratio and near-copy ratio from `ciphers2_run.near_and_repeats` (10 page shuffles,
  three lines back), and the mean number of signs in a word.
- Compared with, read from existing results files (nothing about them is re-run): the book; the plain prose texts;
  the published copy-and-change sample, `self_copy` and `table_grille` (makers not fitted to the book); and the
  `LINEMAKER5.md` makers (fitted to the book, so shown for scale only).

### Planted checks for part A (run first)

The same nearest-text rule is run with something else standing in for the book:

- P1, music as the unknown: music sample 3 in encoding E2 is the "book". Pass: some music encoding from samples 1
  and 2 is nearer to it than every prose text and every unfitted maker.
- P2, Voynich-like made text as the unknown: the published copy-and-change sample is the "book". Pass: no music
  encoding is nearer to it than every prose text and every other unfitted maker.
- P3, prose as the unknown: plain Latin (1484) is the "book". Pass: no music encoding is nearer to it than every other
  prose text.

### Pass marks for part A

- "A lead": P1 to P3 all pass, and at least one encoding E1 to E6 has a median distance (over 3 samples) below 1.95
  (the best earlier text, the published copy-and-change sample) in Currier A and in Currier B.
- "Nothing": P1 to P3 all pass, and no encoding meets that mark.
- "Cannot tell": any planted check fails, or a run cannot be done.
- Also reported, fixed now but not part of the verdict: whether some encoding has a neighbour-repeat ratio of 1.2 or
  more while the plain prose texts stay below 1 (that is, whether music explains the repeat signature).

Part A gives no p-values: it is a fixed nearest-text rule, with 6 encodings, 3 samples and 2 languages (36 scored
texts, plus 6 for E7 and the planted checks).

## Part B: the random-keys control

### The poster's keys

Not readable, so not tested. If they are published later, each is scored with the four measures below, against 1,000
random keys of the same form drawn with seed 20261226. A published key would count as interesting only if it beats at
least 990 of the 1,000 random keys on a measure, with the four measures and two languages corrected together by Holm.

### The stand-in family

- Signs as split by `loader.glyphs`, paragraph text, first half only, Currier A and B apart.
- A key gives every sign type one of six actions, each equally likely: down two, down one, repeat the note, up one,
  up two, silent (no note).
- Each line is one phrase. Its first sounding note is 0, and each later sign moves the note by its step. Word spaces
  are ignored.

### The four measures, fixed now (a line needs at least 4 notes to count)

| Code | Measure | Melody-like direction |
|---|---|---|
| B1 | range: average over lines of highest note minus lowest | smaller |
| B2 | return: share of lines whose last note equals the first | larger |
| B3 | gap fill: after a leap of two, share of next moving steps that go the other way | larger |
| B4 | cadence: share of lines whose last moving step goes down | larger |

### The test

- For a text, take 100 random keys (seed 20261226) and record the middle value (median) of each measure over the
  keys.
- Do the same for 199 copies of the same text with words shuffled inside each page (seed 20261226), using the same
  100 keys.
- p = (1 + number of shuffled copies at least as melody-like as the real text) ÷ 200, one-sided.
- 8 tests (4 measures × 2 languages), Holm correction at 0.05 over the 8. The smallest possible p is 0.005, below the
  Holm first-step mark of 0.00625.
- Also shown, as a description only: the best of 1,000 random keys on the real text against the best of 1,000 on one
  shuffled copy. This is how good a chosen key can look by chance.

### Planted checks for part B (same code, same 8-test layout)

- Q0, the measures work: real chant (sample 1, E2 steps) under its true key, against its own page shuffles. Pass: at
  least 3 of the 4 measures pass Holm in the B shape.
- Q1, real music as the unknown: the same E2 step stream with its signs relabelled at random and scored with random
  keys, exactly like the book. This shows whether random keys can see a real step notation at all.
- Q2, Voynich-like made text: the published copy-and-change sample, signs split by `glyphs`. Should not pass.
- Q3, prose: plain Latin (1484), letters as signs. Should not pass.

### Pass marks for part B

- "A lead": at least one of the 8 Voynich tests passes Holm, and Q0 passes, and Q2 and Q3 have no Holm pass.
- "Nothing": no Voynich test passes, Q0 passes, and Q1 has at least one Holm pass (so the test could have seen a step
  notation hidden by an unknown key).
- "Cannot tell": anything else. In particular, if Q2 or Q3 pass, any order effect is not special to music; and if Q1
  fails, random keys cannot see a step notation even when one is there.

## What each word would mean

- "A lead" from part A would mean only that chant, written as signs, sits closer to the book on these measures than
  prose and meaningless made text do. It would not mean the text is music, and no sign would be given a note.
- "A lead" from part B would mean the book's sign order makes more melody-like lines than a page shuffle, for typical
  keys, and more than prose and made text do. It would not support any one key.
- "Nothing" means music is no closer to the book than the earlier texts on these measures. It does not rule out a
  notation unlike chant.
- "Cannot tell" means the checks failed or the test could not see the planted case.

In total: part A, a fixed rule over 36 scored texts (no p-values); part B, 8 counted tests with Holm, plus the
planted checks run in the same layout.

## Corpora found (nothing downloaded while writing this plan)

| Corpus | Where | Size | Format | Licence | Use? |
|---|---|---|---|---|---|
| GregoBase research copy (Gregorian chant) | https://github.com/bacor/gregobasecorpus/releases/download/v0.4/gregobasecorpus-v0.4.zip | 32.5 MB zip | gabc and CSV | CC0 ("just like GregoBase itself"; GregoBase marks a few scores as copyrighted) | Yes: open and small enough |
| GregoBase nightly dump | https://gregobase.net/downloads/gregobase.sql.gz (as named in the GregoBase code repository) | not known (header request timed out) | SQL | CC0 except scores marked copyrighted | Not needed; the research copy is the same data |
| Cantus database corpus (chant with melodies in volpiano) | https://github.com/bacor/cantuscorpus/releases/download/v0.2/cantuscorpus-v0.2.zip | 38.6 MB zip | CSV | CC BY-NC-SA 4.0 (no commercial use) | Not without approval: not fully open |
| Essen folksong collection | https://github.com/ccarh/essen-folksong-collection | about 3.7 MB, 8,473 songs | Humdrum kern | not stated; music21's copy says its legal status is unclear | Needs permission |
| Essen and Meertens melody features | https://zenodo.org/records/3551003 | 19.4 MB (Essen part) | JSON lines | CC BY-NC-SA 3.0 | Not without approval |
| A machine-readable Byzantine neume corpus | none found | - | - | - | No open corpus found; the free Neanes scorewriter exists but is software, not a corpus |
| Troubadour and trouvère melodies (MedMel) | https://medmel.seai.uniroma1.it/ | not known | MEI | not known (site certificate failed) | Not checked; I'm not sure it offers bulk download |
| Cantigas de Santa Maria, Liber Usualis, 15th-century MusicXML or abc | not searched in depth | - | - | - | Open; much of the Liber Usualis chant is already in GregoBase |

## Caveats

- The forum posts were not read; the claims are as described to us.
- Chant is one kind of music. A "nothing" says nothing about secular song or instrumental tablature.
- The comparison pool and its spreads were built for language and cipher texts. Music may fall outside them in ways
  the ten measures do not show.
- The first half of the pages has been used many times before. This is exploratory.
- Part B's family is a stand-in, not the poster's keys.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- The forum posts (not readable by us): https://www.reddit.com/r/voynich/s/unFqhD7YGw and
  https://www.reddit.com/r/voynich/s/JJN9M7HguU .
- Voynich Ninja, "Resonance" (2025): https://www.voynich.ninja/printthread.php?tid=4912 .
- Voynich Ninja, "The Voynich as a rhythmic structure and height distribution..." (2026):
  https://www.voynich.ninja/thread-5724.html .
- Cipher Mysteries, "The rather strange-looking BAV MSS P.I.O.6..." (2017) and comments:
  https://ciphermysteries.com/?p=10140 .
- Cusanus Voynich blog, "cantus firmus nymphs sing" (2024):
  https://cusanusvoynich.blogspot.com/2024/01/cantus-firmus-nymphs-sing.html .
- GregoBase: https://gregobase.selapa.net/ ; code and licence note: https://github.com/gregorio-project/GregoBase ;
  research copy by B. Cornelissen and colleagues: https://github.com/bacor/gregobasecorpus (CC0).
- Cantus corpus: https://github.com/bacor/cantuscorpus (CC BY-NC-SA 4.0). Essen collection:
  https://github.com/ccarh/essen-folksong-collection . MTC features: https://zenodo.org/records/3551003 .
- Neanes Byzantine scorewriter: https://github.com/danielgarthur/neanes .
- Earlier project pages used: `CIPHERS2.md`, `LINEMAKER5.md`, `FAVOURITES.md`, `PLACE.md`, `LINEBREAK.md`,
  `OPENER.md`, `UNDER2.md`, `WORDCODE.md`, `RESULTS.md`, `CRIB-PLAN.md` (the plan layout).
- The published copy-and-change sample: T. Timm and A. Schinner (see `SOURCES.md`).

AI wrote this plan, and no person has checked it.
