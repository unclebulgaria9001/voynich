# Round 13: tests that tie the pictures to the text, without reading any word

**Update, 27 December 2026.** Three tests of this kind have since been run on the recipe pages. Labels against the text
beside them gave three "nothing" and one lead ([RECIPE-RESULT.md](RECIPE-RESULT.md)). Labels in one row sharing word
parts ([ROWLAB-RESULT.md](ROWLAB-RESULT.md)) and more drawings against longer text
([PICREC-RESULT.md](PICREC-RESULT.md)) both found nothing. The label tests were then checked on a book that can be read
([GERARD-PROOF.md](GERARD-PROOF.md)).

The question: can we count something in a picture, keep it hidden, and predict it from the text alone (or the
reverse)? A test like that needs no meaning for any word. It only asks whether the text knows about the pictures.

The trigger was a public video that made some counts on the recipe pages (below). All 13 models were asked five
questions about this, each on its own. The brief is `round13_brief.txt`.

**Nothing was tested in this round.** It is about how to design the tests. The background counts from the video are
**unchecked**: we have not counted the jars, rows or passages ourselves, and none of the panel's ideas is a finding.

## The background we gave the panel (unchecked)

These come from a video by the TikTok channel "The Bridge Case Files", "Did ChatGPT find a new lead in the Voynich
Manuscript?". Its creator labelled the video as AI-generated, and it says the counts came from two AI readings of the
page images. We saw it only as screenshots. Our notes on it are in
[community/recipe-section-jars-and-passages.md](community/recipe-section-jars-and-passages.md).

- The recipe (pharmaceutical) section has 16 page panels. Each shows a column of jars, rows of small drawings of plant
  parts with one-word labels, a word written on each jar, and passages of text.
- The number of passages equals the number of jars on 12 of 16 panels, on each of the two AI readings. Where rows and
  jars differ, the passages follow the jars on the two panels shown (88r and 99r).
- Passage length does not grow with the number of drawings: on 99r, 12 drawings and 1 drawing get about the same text.
- Two drawn shapes come back in the same position in another entry.
- A readable herbal, the Badianus Manuscript (Mexico, 1552), names its three pictured plants in the recipe text in the
  order right, middle, left. It is a yardstick, not a source: the Voynich parchment is dated to the early 1400s.
- From an earlier community note ([community/same-word-different-images.md](community/same-word-different-images.md)):
  the same word sits beside different plants on folios 99r and 99v.

We also told the panel what we have already run on pictures and labels: labels do not behave like names of their
section ([LABELREF.md](LABELREF.md)); plant names in three languages, "nothing" ([CRIB-RESULT.md](CRIB-RESULT.md));
zodiac sign, month and planet names in eight languages, "nothing", and that test could only see names on nearly every
page ([ZODIAC-RESULT.md](ZODIAC-RESULT.md)). And the tests already planned: labels in their own jar's passage; labels as
rare words; jar words against plant-part words; label words on herbal pages; passage length against number of
drawings; the order labels appear in the passage; same drawing, same word.

## The short answer

- **All 13 answered.** The OpenRouter part cost about 0.10 US dollars.
- **Best planned test: a tie.** "Labels in their own jar's passage" (5 of 13) and "passage length against number of
  drawings" (5 of 13) were picked most often. The label-order test got 2 more first picks.
- **Passage length splits the panel.** 5 picked it as the most useful and 4 as the one most likely to fool us, because
  the space on the page, not the content, may set how long a passage is.
- **Most likely to fool us:** "same drawing, same word" (4 of 13) and passage length (4 of 13), then "labels as rare
  words" (3 of 13).
- **"Passages equal jars" may only be page layout.** 5 models warned that a scribe who writes one block of text beside
  each jar gets that count without the words being tied to anything.
- **New ideas cluster on two sections:** 11 of 13 proposed a count on the bathing pages and 10 of 13 a count on the
  zodiac pages.
- **Counting must be blind:** 12 of 13 said the counters should work from images with the writing covered, and all 13
  wanted at least two counters working alone.
- **Prove it first on a real herbal:** 8 of 13 named a Tractatus de herbis copy; 10 of 13 mentioned the Badianus, most
  as a check on one page only.
- **The middle estimate is 15%** that any test of this kind finds a real, repeatable link. The range is 5% to 25%.

## 1. Which planned test is most useful, and which most likely to fool us

**Most likely to tell us something** (each model's first pick):

| Planned test | Models | Their reason |
|---|---|---|
| Labels in their own jar's passage | Opus 5.5, Fable 5.2, GPT-5, DeepSeek R1, Llama 3.3 (5) | The fair comparison is built in: the same label against the other passages on the same panel, which cancels the page reusing its own words |
| Passage length against number of drawings | Opus 4.8, Sonnet 5.5, DeepSeek V3.1, Mistral Large, Qwen3 (5) | A plain count with an easy shuffle; Sonnet 5.5 values it as a clean "no link" result |
| The order labels appear in the passage | Fable 5, Grok 4.7 (2; GPT-5 named it with its first pick) | It predicts a sequence, and a shuffle of words on the same page cannot fake it |
| Same drawing, same word | Gemini 3.1 Pro (1) | A shape that always brings the same word would show the text refers to the pictures |

**Most likely to fool us:**

| Planned test | Models | Their reason |
|---|---|---|
| Same drawing, same word | Opus 5.5, Fable 5.2, Mistral Large, Sonnet 5.5 (4; GPT-5 also listed it) | "Same drawing" is a judgement call, there are few cases, and Voynich words look so alike that near matches come cheaply |
| Passage length against number of drawings | Fable 5, DeepSeek R1, Grok 4.7, Gemini 3.1 Pro (4; Opus 5.5 and Fable 5.2 called it weak too) | Passage length is set by the space on the page; where a passage starts and ends can be nudged; only 16 panels |
| Labels as rare words | GPT-5, DeepSeek V3.1, Qwen3 (3; Fable 5 and Sonnet 5.5 called it a close runner-up) | How rare a word is depends on how words are split, and rare words sit near one-off drawings on any page |
| Label words on herbal pages | Llama 3.3 (1; Sonnet 5.5 named it jointly) | The same page-reuse effect behind our 1.11 times chance |
| Jar count equals passage count (the video's claim) | Opus 4.8 (1) | Both are set by the same layout habit, one block per object |

Two pieces of advice came up more than once. Count exact matches only, never near matches (Opus 5.5, Fable 5.2). And
compare each label with the other passages on the same panel, not with the whole book (Opus 5.5, Fable 5.2, Fable 5).

## 2. New tests the panel proposed

Each idea is listed once, with everyone who proposed something like it, ranked by how many did. "Overlap" says whether
something like it is already in [TRIED.csv](TRIED.csv), in our other pages, or in the tests already planned. None has
been run.

| Idea | What is counted, and against what | Proposed by | Overlap with earlier work |
|---|---|---|---|
| Bathing pages: people, pools or tubes against the amount of text | People in each pool, pools or tubes on a page, against lines, words or paragraphs in the nearest text block. Chance: shuffle the pairing within the page or across pages | Opus 4.8, Sonnet 5.5, Fable 5, GPT-5, Llama 3.3, Grok 4.7, Qwen3, Gemini 3.1 Pro (8) | None in TRIED.csv. [ALTLINES.md](ALTLINES.md) and [CYCLES.md](CYCLES.md) (rows 327 and 328) looked at the bathing text alone, without the pictures |
| Zodiac and circle pages: stars or figures in a ring against the words in that ring | Drawn stars or figures per ring or segment, against words, labels or text length in the same ring. Chance: shuffle counts across rings | Opus 4.8, Sonnet 5.5, DeepSeek V3.1, DeepSeek R1, Llama 3.3, Grok 4.7, Mistral Large, Qwen3, Gemini 3.1 Pro (9); GPT-5 a variant (which ring has more labels, guessed from the line count of the text block) | Partly. [CYCLES.md](CYCLES.md) (row 327) found 30 labels a sign, one beside each figure, so labels against figures is already known and is set by the layout. Ring words against figures is untested |
| Herbal pages: guess picture features from the words | Features such as flowers drawn, blue paint, root split or single, or groups of look-alike plants, guessed from the page's word counts. Chance: shuffle, but only within the same scribe, Currier language and gathering, or the known A and B split fakes a link | Opus 5.5, Sonnet 5.5, Fable 5.2 (3) | Close to the open round 11 idea "do rare words follow the pictures on herbal pages?" ([BRAINSTORM.md](BRAINSTORM.md)). [PLANTS-AI.md](PLANTS-AI.md) (row 330) used AI-suggested plant names from the photographs, not drawn features |
| Herbal pages: number of drawn parts against the amount of text | Root branches, prongs or plant parts, against the first paragraph's length, the words in the first line, or how often one sign group appears | Opus 4.8, Llama 3.3, Gemini 3.1 Pro, DeepSeek V3.1 (4) | The herbal version of the planned "passage length against number of drawings" |
| Star pages: the type of each margin star against its paragraph | Star with a tail or not, painted or plain, number of points, against the paragraph's first word shape and its length. Chance: shuffle star types among paragraphs on the page | Opus 5.5, Fable 5, Fable 5.2 (3) | None |
| Bathing pages: tubes against how often a word repeats | Tubes per scene against repeats of the page's first or most common word | DeepSeek V3.1, Mistral Large (2) | None |
| Zodiac figures: picture features against the label's shape | Each figure clothed or not, in a tub or not, against the label's length and first sign. Chance: shuffle labels among figures in the same ring | Opus 5.5, Fable 5.2 (2) | None. [LABELREF.md](LABELREF.md) asked whether labels turn up in nearby text, not whether they follow the figure |
| Bathing pages: pool label words in the paragraph under their own pool | Label words near a pool or tube, counted in the paragraph under it against paragraphs under other pools | DeepSeek R1 (1) | The bathing version of the planned "labels in their own jar's passage" |
| Star diagrams: marks in a circle against the labels around it | Star-like marks per circle against the number of short labels around it, with circle size held fixed | Grok 4.7 (1) | None |
| The big fold-out: structures per rosette against that rosette's text | Towers or pipes per rosette, ranked against the number of different words in its ring. Only nine rosettes, so weak | Fable 5 (1) | None |
| Recipe pages: jar word length against plant rows | Signs in the jar word against the number of rows of drawings beside it | GPT-5 (1) | Close to the planned "jar words against plant-part words" |
| Herbal pages: is the first word also a root label? | Whether the first word of the text appears as a label on the plant's root | DeepSeek R1 (1) | Close to the planned "label words on herbal pages"; [CRIB-RESULT.md](CRIB-RESULT.md) tested the first word against plant names |
| Repeated shapes in the same row position across panels | Whether the label word repeats where the same small drawing repeats | Qwen3 (1) | The planned "same drawing, same word" |
| Herbal pages: root shape against where the label word falls | Forked or straight roots, against whether the label word comes first, in the middle or last in the passage | Mistral Large (1) | None |

Several models warned about the same trap for every count of this kind: a bigger drawing leaves less room, or more
room, for writing. Grok 4.7 asked for circle size to be held fixed; Fable 5 and Gemini 3.1 Pro said space on the page
drives passage length.

## 3. Getting picture counts that cannot be bent

**What nearly all agreed:**

| Rule | Models |
|---|---|
| At least two counters, working alone | All 13 |
| Counters see the pictures with the writing covered, blurred or cut away, or with no access to the text | 12 of 13 (Llama 3.3 asked only that they had not seen the text results) |
| Write the counting rules first, with worked examples (what is one jar, one row, one "same shape") | 12 of 13 |
| Lock the counts, dated or fingerprinted, before any text test runs | 9 of 13 (Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, GPT-5, DeepSeek V3.1, Grok 4.7, Qwen3) |
| Do not use the video's AI counts; two runs of the same model are not two counters | Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, Grok 4.7 (5). Mistral Large, by contrast, allowed AI models as counters |

**When counters disagree, the panel split:**

- **A third counter decides** (or a majority of three): 10 of 13 (Opus 4.8, Opus 5.5, GPT-5, DeepSeek V3.1, DeepSeek
  R1, Llama 3.3, Grok 4.7, Mistral Large, Qwen3, Gemini 3.1 Pro).
- **Run the test on each counter's counts separately**, and on the items they agree on. A "lead" must hold on every
  version: Opus 5.5, Sonnet 5.5, Fable 5.2, and Fable 5 in a similar form (4). Sonnet 5.5: "A third counter settles
  nothing; they add a third run."
- **Drop or flag unclear items**, by a rule fixed in advance: 7 of 13.
- **Publish how often counters agree**, and drop a feature if agreement is low: Opus 4.8, Opus 5.5, Sonnet 5.5,
  Fable 5.2, GPT-5 (5). Fable 5.2 and GPT-5 gave about 80% agreement beyond chance as the floor.
- **Never settle a disagreement after the text results are known:** Opus 5.5, Fable 5, Fable 5.2, Grok 4.7 (4).

Opus 5.5 added one point: passage edges should come from the paragraph marks in an existing transcription, chosen in
advance, not by eye.

## 4. Which readable books to prove the test on first

| Book | Named by |
|---|---|
| The Badianus Manuscript (1552) | 10 of 13. Opus 4.8 and Sonnet 5.5: a check on one page only, since one page cannot set a pass mark; Grok 4.7: use more than the one famous page |
| A Tractatus de herbis copy (an illustrated herbal family of the 1300s and 1400s) | Opus 4.8, Opus 5.5, Fable 5, Fable 5.2, GPT-5, Grok 4.7, Qwen3, Gemini 3.1 Pro (8) |
| A Pseudo-Apuleius herbal | Opus 4.8, Opus 5.5, Fable 5.2, GPT-5, DeepSeek V3.1 (5) |
| A Tacuinum sanitatis copy (an illustrated health handbook) | Opus 5.5, DeepSeek V3.1, Grok 4.7, Mistral Large, Gemini 3.1 Pro (5) |
| A Dioscorides copy | Opus 4.8, Mistral Large (2) |
| The Carrara Herbal (Padua, about 1400) | Opus 5.5, DeepSeek R1 (2) |
| Others, once each | Gart der Gesundheit (printed 1485) and Circa instans (Fable 5); an Italian alchemical herbal of the 1400s, and as a negative case a printed herbal that reuses one woodcut for different plants (Fable 5.2); a printed herbal with the plant's name as heading, and a recipe book with ingredient lists (Sonnet 5.5); a recipe book with labelled containers (Opus 5.5); calendars and bath books with captions (GPT-5) |

**How to prove it:** 6 models wanted the same test run on a copy of the book with the pictures shuffled between pages,
where it must say "nothing" (Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, Grok 4.7). Three wanted the readable
text first put through a code and cut down to the Voynich's size, 16 panels (Opus 5.5, Sonnet 5.5, Fable 5.2), because
a test that works on a whole readable book may be blind at 16 panels.

**Pass marks given:**

| Pass mark | Models |
|---|---|
| Finds the known link in at least 90% of runs at Voynich size; false "lead" in at most 5% of shuffled copies | Opus 5.5, Sonnet 5.5 |
| Finds it in at least 8 of 10 cut-down coded samples; false alarms in at most 1 of 20 shuffled copies | Fable 5.2 |
| Finds it with a chance value under 0.01 in at least 2 of 3 books; "nothing" on every shuffled copy | Fable 5 |
| Beats 95% of shuffles on the real book; "nothing" on the shuffled copy | Grok 4.7, Gemini 3.1 Pro (Gemini: "95 times out of 100") |
| About 80% right, chance value under 0.01 | GPT-5, Qwen3 |
| 95% or more right | DeepSeek V3.1, DeepSeek R1 |
| Other | Mistral Large: a link in 90% of runs; Opus 4.8: finds the real link, not the shuffled one, at the agreed level; Llama 3.3: "95% confidence" |

Sonnet 5.5 and Opus 5.5 also asked us to report the weakest link the test can still see (for example, labels right on
only 30, 50 or 70% of panels), so that a later "nothing" has a known meaning, as we did for the plant names.

## 5. Their numbers

"What chance that any picture-and-text test of this kind finds a real, repeatable link in this book?"

| Model | Chance |
|---|---|
| DeepSeek V3.1 | 5% |
| Qwen3 | 12% |
| Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, Gemini 3.1 Pro | 15% |
| Mistral Large | 10% to 20% (counted as 15%) |
| DeepSeek R1, Llama 3.3, Grok 4.7 | 20% |
| GPT-5 | 25% |

**The middle answer is 15%, and the range is 5% to 25%.** In round 12 the middle answer for a dictionary or crib
signal was 5%; Opus 4.8 gave one reason for the higher number this time: these tests ask about amounts and places, not
which word is which. These are opinions, not measurements.

Sonnet 5.5 and Fable 5.2 split the question in two: about 15% for a link at the level of words, and about 60% that the
jar-and-passage match holds up, which they said would show planning of the page, not content.

**What would move them most:**

- **A blind recount of jars and passages.** 6 of 13 named this (Fable 5, Sonnet 5.5, Grok 4.7, DeepSeek V3.1, GPT-5,
  Mistral Large). Fable 5: if it holds on the panels where rows and jars differ, "I'd roughly double my estimate"; if it
  dissolves, "around 5%".
- **Labels in their own jar's passage, on held-back leaves:** Opus 5.5, Fable 5.2, DeepSeek R1 (3). Fable 5.2: a clear
  yes would take it to about 50%; a clean "nothing" after the test passed on coded herbals, to about 5%.
- **A text-only guess of a hidden picture count that works on held-back pages:** Sonnet 5.5, Qwen3 (2).
- Others once each: passage length tracking drawing count (Opus 4.8); same drawing, same word on unseen pages (Gemini
  3.1 Pro); the order test in two sections (Grok 4.7).

Some of the models' details are wrong or doubtful, and we did not check them: Qwen3 put the zodiac rings on folios 67
and 68 (the open zodiac pages are 70v to 73v) and named a "Codex Bruxellensis" we could not identify; DeepSeek R1
assumed star-like signs such as `+` inside the zodiac text.

## What we will do

1. **Get a blind count of the recipe panels first**, by the rules most models agreed on: writing covered, at least two
   counters working alone, rules written first, counts locked before any text test. The video's AI counts are not used
   as data.
2. **Finish the recipe-section plan already being written**, with the panel's two main changes: exact matches only, and
   each label compared with the other passages on its own panel. Passage length stays in, but declared as weak, because
   the space on the page may set it.
3. **Prove it first on a readable herbal cut to 16 panels**, coded and with pictures shuffled, and report the weakest
   link it can still see.
4. **Keep the bathing-page and zodiac-ring counts as the next candidates**, since most models proposed them; each needs
   its own plan before anything is counted.

## Sources and credit

- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **The recipe-section counts:** the TikTok channel "The Bridge Case Files", video "Did ChatGPT find a new lead in the
  Voynich Manuscript?", seen as screenshots on 26 December 2026; labelled AI-generated by its creator. We have no link
  yet. Our notes: [community/recipe-section-jars-and-passages.md](community/recipe-section-jars-and-passages.md).
- **The same word beside different plants:** a Reddit user, credited in
  [community/same-word-different-images.md](community/same-word-different-images.md).
- **The Badianus Manuscript** (Libellus de Medicinalibus Indorum Herbis, 1552):
  https://en.wikipedia.org/wiki/Libellus_de_Medicinalibus_Indorum_Herbis .
- **Books the panel named** (not used yet): see the round 13 table in [SOURCES.md](SOURCES.md).
- **The models' answers** are kept in full below. Full list of sources: [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.

## The thirteen answers in full

Each model saw the same brief. Kept as written; only garbled characters were repaired (in the Opus 4.8, Sonnet 5.5
and Fable 5 answers) and headings were made smaller.



### Opus 4.8

**1. Best and worst of the planned tests.**

Most likely to tell us something: *passage length against number of drawings*. It uses a count already shown to vary in a non-obvious way (99r: 12 drawings ≈ 4 lines, 1 drawing ≈ 4 lines). If text length tracks drawing count across many entries, that is a real structural tie; if it stays flat, that is also a clean, interesting negative. It needs no word meanings and has a natural baseline (shuffle the pairing).

Most likely to fool us: *jar count equals passage count*. "The number of passages equals the number of jars" sounds strong but both are driven by the same layout — one block of text per jar is a page-design habit, not a hidden link between picture and writing. You would confirm the obvious and call it a lead. The 88r/99r "passages follow jars" is the same trap. Count passages and jars from different copies and the match may just mean "scribe wrote one chunk per object."

**2. Three new tests (count in picture → predict from text alone, or reverse).**

a. *Zodiac star counts vs. label/text tokens.* Count the stars (or star-with-label figures) in each of the ~30 ring positions per zodiac page. Hidden from the counter: the text. Compare the star count per position against the number of text units attached to that position. Baseline: shuffle star counts against positions within a page. Change my mind: counts predict text units well above shuffled chance on held-back pages.

b. *Bathing-page container count vs. paragraph count.* On the balneological pages, count drawn pools/tubes/basins per page. Compare to the number of text paragraphs on that page. Baseline: permute page labels. Change my mind: a consistent slope (more containers → more paragraphs) across pages, surviving the held-back split.

c. *Herbal root/leaf part-count vs. first-paragraph length.* For herbal pages, count discrete drawn plant parts (lobes, roots shown). Predict the length of the page's opening text block. Baseline: shuffle. This mirrors (a) in the recipe section and lets a positive result be checked across two sections. Change my mind: the same relationship holds in both sections.

All three are count-only; none reads a word.

**3. Gathering picture counts so they cannot be bent.**

- Counters work from images with the text blurred or cropped out entirely, so they literally cannot see the result they might steer toward.
- Fix the counting rules in writing before anyone counts (what is one "jar", one "passage", one "drawing"), with worked examples, and freeze them.
- At least two counters per page, blind to each other. Record counts in a sealed file before any text side is touched.
- Disagreements: a third blind counter breaks ties; or treat the page as uncertain and exclude it, recording how many were excluded. Report inter-counter agreement (plain percent agreeing) as a quality figure — if it is low, the "count" is too subjective to test on.

**4. Books to prove the test on first.**

A real illustrated herbal where picture and text are known to correspond: an *Herbarium Apuleius* manuscript, a *Tractatus de herbis*, or a dated *Dioscorides* copy — one plant drawing per entry with its described text. The Badianus 7v is fine as a yardstick but is one page and late; use it only as a sanity check, not the proof set.

Pass mark there: the test must *find* the known picture-text link (e.g. drawing count predicting text length, or label order matching text order) at the agreed significance on the real book, and must *not* fire on a shuffled version of that same book. If it cannot find a link that genuinely exists, it is too weak to trust on the Voynich; if it fires on shuffled controls, it is too loose.

**5. Honest estimate.**

About **15%** that a count-based picture-text test finds a real, repeatable link. The page-layout habit (one text block per object) and the earlier null results (labels at 0.99–1.11× chance, "nothing" in 78 and 48 runs) push me low; but these new tests look at *amounts* rather than *word identities*, which the prior runs did not, so the chance is not tiny.

Most would raise it: test (a) or the passage-length test showing drawing count predicting text length on held-back pages after a clean proof on a real herbal. Most would lower it: the passage-length relationship turning out flat, confirming text volume is independent of the pictures.


### Opus 5.5

1. Most and least likely to tell you something

The test most likely to tell you something is "labels in their own jar's passage". It asks one local question that the Badianus page shows real books do pass: does a label word turn up in the passage beside it more often than in other passages on the same page? The control comes ready-made, because you can swap labels between passages on the same panel, which keeps the page's own word reuse. Count exact matches only. Voynich words look so alike that allowing near-matches finds something almost every time.

The test most likely to fool you is "same drawing, same word". Deciding that two drawings are "the same" is a judgement call, so it bends towards whatever the judge expects. The book also repeats a small set of words heavily, so chance matches are common. "Passage length against number of drawings" comes a close second. It has only 16 panels, and the space on the page sets passage length.

Also treat "passages equal jars on 12 of 16 panels" as layout until shown otherwise. A scribe who writes one block beside each jar produces that count without any link in meaning.

2. Three new tests

a) Zodiac nymphs and their labels
- Counted: for each nymph, whether she stands in a tub and whether she is clothed.
- Compared: the shape of her label word (first sign, length) against those two picture features.
- Chance baseline: shuffle the labels among the nymphs on the same page, 10,000 times.
- What would change my mind: a label's shape predicts tub or clothing better than 99% of shuffles, and holds on the held-back pages.

b) Herbal plants that look alike, and their text
- Counted: blind coders sort the plant drawings into groups that look alike (root type, leaf shape).
- Compared: are pairs of pages in the same picture group closer in vocabulary than pairs in different groups?
- Chance baseline: shuffle the pairings, but only within the same scribe, the same "language" (Currier A or B, the two known dialects of the text) and the same gathering of leaves. Without that, a known split shows up as a fake link.
- What would change my mind: same-group pairs score above the 95th percentile on both halves of the herbal pages.

c) Stars in the margins of the star pages
- Counted: each margin star's type (with a tail or without, how many points).
- Compared: the type against the opening word and the length of its paragraph.
- Chance baseline: shuffle star types among paragraphs within each page.
- What would change my mind: a link that beats 99% of shuffles and repeats on the held-back leaves. Finding nothing here is useful as well, because it tells you whether the stars are decoration.

3. Gathering the picture counts blind

- Use page images with the text digitally covered, and give the counters written rules practised on pages outside the test.
- Use at least two counters who work alone and are not told the question. AI readers can count, but two copies of the same model are one counter, not two.
- Fix the record of each count before any text analysis is run, for example with a dated commit or a published fingerprint of the file (a hash).
- Passage boundaries come from an existing transcription's paragraph marks, chosen in advance, not by eye.
- Disagreements: publish how often the counters agree. A third blind counter settles each split. Also run the test on each counter's counts separately and on the agreed items only. A result that appears on only one version is "cannot tell". Never settle a disagreement after the text results are known.

4. Readable books to prove the method on first

- Herbals from around 1400 with names written beside the plants, such as the Carrara Herbal (Padua) and illustrated copies of Tractatus de herbis.
- Tacuinum sanitatis copies.
- A Pseudo-Apuleius herbal.
- Badianus itself.
- A recipe book with labelled containers, if you can find one.

Run each book twice: in plain text, then put through a simple code and a code that uses several signs per letter, cut to Voynich size (16 panels and so on).

Pass mark: the test finds the known link in at least 90% of runs at that size. It gives a false "lead" in no more than 5% of runs on the same books with the pictures shuffled between pages.

Also include one book where the labels only partly match the text. That tells you the weakest link the test can still see, so a later "nothing" has a known meaning.

5. My estimate

I put it at about 15%. I'm not sure of that figure; it is a judgement, not a calculation.

The result that would raise it most: exact label words turning up in their own jar's passage clearly more often than in the other passages on the same panel, and again on the held-back leaves.

The result that would lower it most: that same test coming back "nothing" after it was shown to catch a Badianus-strength link at least 80% of the time.


### Sonnet 5.5

1. **Most informative:** "passage length against number of drawings" — but as a *negative* test. The reported 99r pattern (12 drawings, about 4 lines; 1 drawing, about 4 lines) already says text does not scale with the drawings. A real, pre-set "no link" result is the cleanest finding on offer. The test of passage count against jar count is next. It is a simple count with a strong structural match (12 of 16). **Most likely to fool us:** "same drawing, same word" and "label words on herbal pages". Both are open to the page-reuse effect behind your 1.11 result, and to a scribe copying a whole entry. A repeated word beside a repeated shape also happens if a scribe copied an old entry and nothing more. "Labels as rare words" is a close third: how rare a word is depends on how you split words, so a code change can create or hide the effect.

2. **New tests:**
 a. *Zodiac ring counts.* Count the figures in each ring (for example, the stars held by each woman or the number of figures per sign) from the picture. Predict it from the text alone: the number of words or text units in that sign's text. Compare the match with a shuffle of signs within a ring. Chance: the correlation under shuffling. It would change my mind if the real correlation falls inside the middle 95% of shuffles. This one needs no picture-reading beyond counting, and the ring structure is fixed.
 b. *Bathing pages: pool and tube count against text blocks.* Count pools (or linked basins) per page, hidden, and predict text-block count per page. The baseline is a shuffle across pages of similar layout. A match like the jar one (12 of 16) would change my mind. A weak or absent match would lower interest in the section.
 c. *Reverse direction on herbal pages.* From the text alone, a classifier reads page text (word-use profile, no meanings) and predicts a picture feature: root shape class, flower present, leaf count band. Hold out pages the classifier never saw. Baseline: shuffled labels. It would change my mind if accuracy beats the shuffle on held-back pages and also on the other pages. Stay wary: this feature tracks page "language" (the A/B split), which may track the scribe, not the plant.

3. **Gathering counts.** Have at least two counters who have never seen any text result, each working from images with the transcription removed or masked. Give each a written rule sheet fixed before counting (what is a jar, what is a row, what counts as a repeated shape), tested on pages that will not be used. Counters log their own results with a time stamp before any text result is shown. Counters never learn the predicted count. Each count is a fixed-form entry (number plus "unsure" flag). On disagreement: do not average and do not choose. Report agreement first (percent identical and a kappa figure). Run the test three ways: counter A, counter B, and only the pages where both agree. A verdict stands only if all three agree. A third counter settles nothing; they add a third run. Do not use AI readings as counters unless blind to the text. Their counts need the same agreement check, and the video's 12 of 16 came from AI readings with unknown independence.

4. **Proof books.** Use a few illustrated books where the link is known and the layout is not Voynich-like:
 - A printed herbal with one plant per page and its name in the heading (Latin or a regional language). It checks the label and heading tests.
 - A recipe book with ingredient lists (a counted ingredient list against the number of drawn items). It checks the count tests.
 - The Badianus page as a single-page sanity check only, because one page cannot give a pass mark.
 Pass mark: the test must find the known link on at least 90% of 100 or more fake-corrupted copies (words shuffled, names swapped, drawings dropped to cut the link to 30, 50 and 70% of pages), and give "nothing" on fully shuffled copies at no more than 5%. Report the weakest link level where it still passes, as you already did for names.

5. **Estimate:** about 15% that some picture-and-text test finds a real, repeatable link beyond simple layout (one block of text per drawn unit). About 60% that the jar-to-passage count match holds up, but that is a layout fact, not a language fact, and it would not show that words depend on pictures. What would **raise** my belief most: a text-only prediction of a hidden picture count that works on held-back pages from a section the rules never touched. What would **lower** it most: the planned jar-to-passage count shrinking toward chance once two blind counters count independently.

I'm not sure of any of the video's numbers; I have not seen them.


### Fable 5

1. **Most likely to tell us something: the order test** (order labels appear in the passage). Its baseline is a shuffle of the same words on the same page, so the page-reuse effect you already measured (the 1.11×) cannot fake it — only a genuine picture-to-text ordering can beat a within-page permutation. The Badianus yardstick shows exactly this signature in a real recipe book. **Most likely to fool us: passage length against number of drawings.** You already have a hint it fails (99r), and worse, both quantities are driven by page geometry — a scribe filling fixed space produces correlations (or their absence) that say nothing about content. "Labels as rare words" is a close second: rare words sit near one-off drawings on any page by construction.

2. Three new tests:

- **Star pages (f103–116): star type from first word.** Count, picture-side only, whether each paragraph's marginal star is painted/tailed or plain (hidden). Predict the type from the paragraph's first word's class (first letter, or word shape). Baseline: shuffle star types across paragraphs within each folio, 10,000 times. Mind changed if real assignment beats the 99th percentile of shuffles across the section.
- **Bathing pages: number of figures per pool.** Count women in each pool/tube cluster (hidden). Predict the count's rank order from the adjacent paragraph alone using one pre-registered text statistic (e.g., tokens of the page's most repeated word). Baseline: permute paragraph–pool pairings within each page. Mind changed if rank correlation beats shuffle on held-back pages too.
- **Nine-rosette fold-out: structures per rosette.** Count towers/pipes per rosette (hidden). Predict the ranking of the nine from each rosette's text ring (distinct-word count, pre-registered). Baseline: permutations of nine items (only 362,880 — weak power, so treat as supporting evidence only). Mind changed if the exact ranking or near-ranking appears, since chance is tiny.

3. Counting protocol:

- Write the counting manual first (what is a jar, a passage, a row, a "same shape") with example images, before anyone counts.
- Counters see **masked images**: text blurred or cropped out wherever feasible, pages in random order, no folio numbers.
- Two independent counters; counts are hashed and timestamped (committed) before any text analysis runs.
- Disagreements: apply the written rule; if the rule cannot decide, mark the item "uncertain" and run the analysis twice, with and without uncertain items — report both. Never resolve by discussion after seeing text results.
- The AI counts from the TikTok video are hypothesis-generating only; they must be fully redone this way before the jar/passage claim counts as anything.

4. Proving grounds:

- **Badianus Manuscript (1552)** — the stated yardstick; labels, pictures and recipe text with known links.
- **A Tractatus de herbis copy (e.g. BL Egerton 747)** or a **Circa Instans** herbal — closer to the Voynich's century, pictures with names in the text.
- **A printed Gart der Gesundheit (1485)** — recipe-like entries with woodcuts, known ingredient order.
- **One negative control:** the same books with picture–text pairings scrambled, and one book where no link exists.

Pass mark: the pipeline must find the planted link at p < 0.01 in at least two of the three positive books, and report "nothing" on every scrambled control. A test that fires on scrambled pages is discarded, not tuned.

5. **About 15%.** The manuscript's text statistics (low entropy, heavy repetition) are consistent with generated or heavily formatted text, and your label and name tests have come back "nothing" so far — but the jar/passage count match, if real, is exactly the kind of structural link that survives even if words carry no meaning. The one result that moves me most: a **blind, pre-registered recount of all 16 recipe panels confirming that passage count tracks jar count (not row count) on the mismatch panels.** If it holds under masked counting, I'd roughly double my estimate, because it shows the scribe counted the pictures. If it dissolves on recount, I'd drop to around 5%, since it was the best structural lead on the table.


### Fable 5.2

**1. Planned tests**

- **Most likely to tell us something:** labels in their own jar's passage. It has a fair comparison built in: the same label against the other passages on the same panel. That cancels the "page reuses its own words" effect behind your 1.11 figure.
- **Most likely to fool us:** same drawing, same word. "Same drawing" is a judgement call, there are only a handful of cases, and Voynich words resemble each other so much that near-matches come cheaply. Use exact matches only, with pairs fixed by people who have not seen the text.
- **Also weak:** passage length against number of drawings. Line count is mostly set by the space left on the page, so a "nothing" there says little.

**2. Three new tests**

- **Zodiac figures.** For each figure, record simple yes/no features: clothed or not, standing in a tub or not, star with a tail or not. Train a simple rule on some pages to guess each feature from the label's form (length, first and last sign), then test it on other pages. The chance baseline is the same test with labels shuffled among figures in the same ring. It would change my mind if it beat 99% of shuffles and did so again on held-back leaves.
- **Star pages at the back.** Record each margin star's type: tail or none, dot in the centre or none, painted or not. Guess the type from the paragraph's first word and its length. The baseline is stars shuffled within the page. A link that survives after allowing for position on the page (top against bottom) would move me, and a link that vanishes then would not.
- **Herbal pages.** Record three plain features per plant: flowers drawn or not, blue paint or not, root split or single. Guess them from the page's word counts. Shuffle only within the same scribe hand and gathering of leaves, because the two known "dialects" of the text otherwise fake a link. Even a small gain over that baseline, repeated on held-back leaves, would be a lead.

**3. Gathering the counts**

- Do not use the video's counts. Two AI readings of the same images are not independent of each other, or of the text.
- Write the counting rules first, with worked examples, for instance what counts as a jar or a row. Publish them with a tamper-proof fingerprint (a hash).
- Use at least two human counters who know no transcription, working from images with the writing blurred to grey blocks. Count passages separately, by a fixed rule, from the transcription.
- Lodge all counts, dated and fingerprinted, before any text test runs.
- Never settle disagreements by talking them over after results exist. Report how often counters agree. Run the test on each counter's set and on a pre-agreed majority set with a third counter. A "lead" must hold on all of them.
- If agreement on a feature is below about 80% beyond chance, drop the feature and record "cannot tell".

**4. Readable books to prove it on**

- **Positive cases:** a medieval illustrated herbal with a full transcription, such as the Tractatus de Herbis family or the illustrated Pseudo-Apuleius herbal. Add an Italian "alchemical herbal" of the 1400s, the closest in layout, and the Badianus as a later yardstick.
- **Negative case:** an early printed herbal that reuses the same woodcut for different plants, where pictures truly do not track the text.
- **Scramble first.** Put each text through a letter-swap code and a many-signs-per-letter code, and cut it down to Voynich size (16 panels, or the matching page count).
- **Pass mark:** the link is found in at least 8 of 10 cut-down scrambled samples, with false alarms in no more than 1 of 20 shuffled copies and on the negative book. If the test cannot reach that at 16 panels, declare it "cannot tell" before the real run.

**5. My estimate**

- About 15% that a word-level link is found and repeats, meaning particular words go with particular drawings.
- About 60% for a layout-level link, such as passages matching jars. That would show planning, not content.
- **Most would raise it:** labels turning up in their own passage clearly more than in neighbouring passages on the same panel, and again on held-back leaves. That would take me to about 50%.
- **Most would lower it:** a clean "nothing" on that same test after it passed on the scrambled herbals. That would take me to about 5%.


### GPT-5

1. Most likely to tell us something
- Labels in their own jar’s passage, and the order labels appear in the passage. If the layout encodes an entry-per-jar structure, these test the most direct, low-level link (co-reference) and are less sensitive to vocabulary reuse.
- Passage length vs number of drawings. It tests whether visual complexity maps to textual bulk; it’s quantitative and easy to pre-register.

Most likely to fool us
- “Labels as rare words.” Rare words inflate apparent specificity; page-level vocabulary reuse (already ~1.11×) and multiple testing can yield spurious hits.
- Jar words against plant-part words. Both pools are on the same page; any within-page word reuse confounds.
- “Same drawing, same word” without strict base-rate controls. Common words recurring will mimic a match unless you condition on word frequency.

2. New tests (picture↔text, no meanings)
- Test A (Recipe panels): Jar-label length vs number of plant rows
  - Count: For each entry, the jar word length (glyph count) and the number of plant-part rows above it.
  - Compare: Spearman correlation across entries (within and across panels).
  - Chance baseline: ρ≈0 under random association (assess via permutation within panel).
  - Convincing result: Pooled ρ≥0.5 with permutation p<0.01 and similar effect on held-out panels.

- Test B (Zodiac pages): Which ring has more labels?
  - Count: For each zodiac page with two rings, count labels on inner vs outer ring (hidden).
  - Predict from text: Using only the nearby rectangular text block (not ring labels), predict whether inner or outer has more labels by a simple criterion pre-registered (e.g., if text-block line count ≥ median across zodiac pages, predict “outer”; else “inner”).
  - Chance baseline: 50%.
  - Convincing result: ≥75% correct across eligible pages, binomial p<0.01, replicating on held-out pages.

- Test C (Balneological pages): Rank-order of pool “occupancy” vs text-block sizes
  - Count: Per page, number of pools; for each pool, count people in it. Split the page’s text into the same number of blocks by obvious spacing/paragraphing; measure each block’s length (lines).
  - Compare: Rank-order correlation (Kendall tau) between people-per-pool and text-block length.
  - Chance baseline: τ≈0 (random rankings).
  - Convincing result: Median τ≥0.5 across pages, bootstrap CI excluding 0, replicate on held-out pages.

3. How to gather counts so they cannot be bent; handling disagreements
- Pre-register codebooks: precise definitions for “jar,” “plant-part row,” “label,” “pool,” “person,” “ring,” “label cluster,” and counting rules with illustrated examples.
- Blinding:
  - Image counters see only images with all text areas blurred/occluded; they record counts and positions in a tool that logs time and actions.
  - Text analysts see only diplomatic transcriptions with images withheld; they pre-register prediction rules and produce predictions before any picture counts are revealed.
- Independence: Two independent image counters per item. Compute inter-annotator agreement (target κ≥0.8 for simple counts; ≥0.7 for more subjective categories). If κ<target, refine the codebook or drop that test as unreliable.
- Adjudication: If counters disagree, a third blinded adjudicator decides using the codebook. All discrepancies and decisions are logged. Items flagged “ambiguous” ex ante are excluded under a published rule.
- Positive-control “fake pages”: Construct doctored images/texts with planted relationships; verify the pipeline detects those at the pre-registered power.

4. Readable books to prove the test first; pass marks
- For recipe/jar-like structure: Tractatus de herbis manuscripts (e.g., BL Sloane 4016), Pseudo-Apuleius Herbarium (multiple late-medieval copies), and the Badianus Manuscript (1552) as a late comparator.
- For zodiac-like layouts: Late-medieval calendars or zodiac roundels with marginal text (e.g., Books of Hours with monthly labors and captions).
- For bathing scenes: Balneological illustrated texts (e.g., 15th-c. German bath books with captions).
- Pass marks (per pre-registered metric):
  - Equality/majority tests: ≥80% accuracy with p<0.01 on the readable book.
  - Correlations: ρ or τ≥0.6 with p<0.01, and similar on held-out pages.
  - Inter-annotator agreement: κ≥0.8 (counts) or ≥0.7 (categorical features).
If a test fails these on known books, do not run it on Voynich.

5. Probability estimate and swing factors
- Estimate: 25% that at least one picture-text test (of this kind, under blinding and pre-registration) finds a real, repeatable link in the Voynich.
- Would raise it: A one-to-one jar↔passage mapping holding on ≥12/16 panels, with order consistency (top-to-bottom jars matching passage order) and replication by independent teams on held-out leaves.
- Would lower it: Null results across recipes, zodiac, and balneological tests with high inter-rater reliability and adequate power, plus failure of the same tests to generalize on readable controls.


### DeepSeek V3.1

1. The test most likely to tell us something is "passage length against number of drawings." It directly tests the observed correlation (e.g., folio 99r: more drawings, same text length) against a null hypothesis that text length is independent of drawing count. A significant result would be robust. The test most likely to fool us is "labels as rare words." It is highly susceptible to chance correlations from the uneven distribution of rare words in the text, leading to false positives without a clear mechanism linking rarity to pictorial function.

2. **New Test 1 (Zodiac Pages):** Count the number of stars in each zodiac medallion's ring. Compare this to the length (in words or characters) of the adjacent text paragraph. Baseline: text length is random relative to star count. A strong positive or negative correlation (e.g., more stars, longer text) would change my mind.
**New Test 2 (Herbal Pages):** Count the number of root branches on a plant. Compare this to the frequency of a specific, common character cluster (e.g., "qo" or "dy") in the plant's text. Baseline: the cluster's frequency is constant. A significant correlation (e.g., more branches, higher frequency) would change my mind.
**New Test 3 (Bathing Pages):** For each pool, count the number of tubes/pipes connecting to it. Predict the number of times the first word of that page's text is repeated in the passages near the pool. Baseline: repetition is random. A result where the count matches the number of tubes would change my mind.

3. Counts should be gathered by at least two independent human counters who are shown high-resolution, cropped images containing only the relevant picture elements (e.g., just the jars column, with text blurred). They should not see the full page or any text. Their counts should be done separately. Disagreements should be resolved by a third arbitrator using the same blinded images, or by taking the mode of the counts if the difference is small (e.g., 1). The final dataset must be locked before any text analysis begins.

4. The test should be proven on a clearly readable and structured herbal, such as the "Tacuinum Sanitatis" (14th-15th century, European) or an earlier Latin herbal like "Pseudo-Apuleius Herbarius" (manuscripts circa 6th-9th century). The pass mark should be near-perfect recovery of the known link (e.g., 95-100% accuracy in predicting a count from text, or a correlation coefficient |r| > 0.9) on a set of at least 10 proven examples. Failure on these clear cases would invalidate the test method.

5. My honest estimate is 5%. The Voynich manuscript has resisted all conclusive decipherment, and its text may not directly encode simple pictorial features. The one result that would most raise this estimate (to 50%) is a test on the recipe section showing that the number of text passages per panel predicts the number of jars with >90% accuracy on held-out pages. The one result that would most lower it (to <1%) is a rigorous demonstration that the same test fails on a proven manuscript like the Badianus, showing the method is flawed.


### DeepSeek R1

Here are my answers as one panel member:

1.  
**Most likely:** "Labels in their own jar's passage." It directly tests if a label word appears significantly more often in the text passage *beside its own jar* than elsewhere. This is a specific, testable link.  
**Most likely to fool:** "Passage length against number of drawings." We already know (BACKGROUND) text length doesn't scale with drawing number. A null result is expected, not informative; a spurious correlation could mislead.

2.  
**a) Zodiac Rings (e.g., folios 70v-73v):**  
    *   **Count:** Number of "star" glyphs (like `+` or `*`) in the text *within* each zodiac ring segment.  
    *   **Compare:** To the number of drawn stars *in that same segment*.  
    *   **Baseline:** Chance correlation (e.g., Pearson r near 0).  
    *   **Mind-changer:** Strong positive correlation (r > 0.7) across all 30 segments.  
**b) Bathing Pages (e.g., folio 78v):**  
    *   **Count:** Frequency of specific "pipe" or "pool" label words (e.g., common labels near pipes/pools) in the text paragraph *below* a specific pool/tube system.  
    *   **Compare:** To the frequency of those same words in paragraphs below *other* systems on the same page.  
    *   **Baseline:** Equal frequency per paragraph (Chi-square test).  
    *   **Mind-changer:** Significantly higher frequency (p<0.01) for the paragraph *below* its matching system.  
**c) Herbal Pages (General):**  
    *   **Count:** Does the *first* word of the main text paragraph appear as a label *on the root* of the plant drawing?  
    *   **Compare:** Rate of occurrence vs. chance (frequency of root labels in the whole section).  
    *   **Baseline:** Occurrence rate ≈ root label frequency.  
    *   **Mind-changer:** Occurrence rate significantly higher (e.g., >50% on 50+ pages vs. ~10% baseline).

3.  
**Gathering:** Use independent, blinded counters (≥3 per item). Counters see *only* the images, cropped to hide text. They record counts (e.g., jars, plant rows, repeated shapes) on standardized forms.  
**Disagreements:** Pre-define rules (e.g., "jar" = distinct container outline). Items with disagreement (≥1 counter differs) are flagged. A senior counter (also blinded) adjudicates *only* flagged items using the pre-defined rules. Final counts exclude unresolved disagreements.

4.  
**Books:** Proven on the Badianus Manuscript (pharma) and a clear European herbal (e.g., Carrara Herbal folios - identify simple plant-part labels).  
**Pass Mark:** Test must achieve >95% accuracy in predicting the known link (e.g., label in recipe) on the validation book, with statistical significance (p<0.01).

5.  
**Estimate:** 20%. Past rigorous tests found "nothing". The structure *suggests* a link, but evidence is weak.  
**Raise (+30%):** Strong positive result (p<0.001) in the "labels in own jar's passage" test.  
**Lower (-15%):** Null result (no link) in the new "zodiac star count vs text stars" test.


### Llama 3.3

Here are my answers:

1. The most likely test to tell us something is "labels in their own jar's passage" because it directly connects the visual elements (labels and jars) to the text, which could reveal a pattern or relationship. On the other hand, the test most likely to fool us is "label words on herbal pages" because it may lead to false positives due to the reuse of words on the same page, as previously observed (1.11 times chance).

2. Three new tests:
   a. Count the number of tubes or pools in the bathing pages and compare it with the number of words or passages in the adjacent text. Chance baseline: assuming no relationship, the number of tubes/pools should be independent of the text. A result that would change my mind: a consistent correlation between the number of tubes/pools and the number of words/passages.
   b. In the zodiac rings, count the number of symbols or markers on each ring and compare it with the number of words or labels in the corresponding text section. Chance baseline: assuming no relationship, the number of symbols/markers should be independent of the text. A result that would change my mind: a consistent correlation between the number of symbols/markers and the number of words/labels.
   c. On the herbal pages, count the number of drawings or illustrations and compare it with the number of words or labels in the adjacent text. Chance baseline: assuming no relationship, the number of drawings should be independent of the text. A result that would change my mind: a consistent correlation between the number of drawings and the number of words/labels.

3. To gather counts from pictures without bias, it's essential to have multiple independent counters who have not seen the text results. Disagreements between counters should be handled by:
   * Having each counter provide a detailed description of their counting methodology and criteria.
   * Using a third, independent counter to review and reconcile discrepancies.
   * Establishing clear guidelines for counting and resolving ambiguities.
   * Considering the use of automated image analysis tools to support human counting.

4. To prove the test, I recommend using a real illustrated herbal or recipe book, such as the Badianus Manuscript or a similar historical text. The pass mark should be set at a statistically significant level, e.g., 95% confidence interval, to ensure that any observed relationship is not due to chance.

5. My honest estimate is that the probability of finding a real, repeatable link using a picture-and-text test is around 20%. The result that would most raise this estimate is a consistent, statistically significant correlation between a visual element (e.g., number of jars, drawings, or symbols) and a textual element (e.g., number of words, labels, or passages) across multiple pages or sections. Conversely, the result that would most lower this estimate is a lack of any consistent correlation or pattern, or the discovery of an alternative explanation for any observed relationships, such as biases in the counting or analysis process.


### Grok 4.7

1. Most likely to tell us something: the order in which the label words appear in the passage. It predicts a sequence, the null is a shuffle of that sequence, and it does not depend on what any word means. Most likely to fool us: passage length against number of drawings. Where a passage starts and ends, and what counts as a line, can be nudged, and a weak link is easy to get by accident. Label words on herbal pages is the next most likely to fool you: you already saw about 1.11 times chance from a page reusing its own words.

2. Zodiac rings. Count the human figures in each ring. Compare with the number of word tokens in the writing of that same ring, assigned by position only. Baseline: shuffle figure-counts across rings on the page, and across zodiac pages. Mind-changer: the true pairing sits in the top 5% of shuffles on held-out pages, rule fixed first.

Bathing pages. Count the people in each pool, and, separately, the tubes that meet that pool. Compare each with the number of text lines in the nearest text block, “nearest” fixed in advance. Baseline: shuffle line-counts across pools on the same folio. Mind-changer: one of those two counts beats the shuffle on held-out bathing folios. If both fail, that section is nothing.

Star pages. Count the star-like marks in each circular diagram. Compare with the number of short labels around that circle. Baseline: shuffle label-counts across diagrams of similar size, so a bigger circle does not win by area. Mind-changer: a fixed ratio on held-out diagrams, not merely “bigger drawing, more writing.”

3. Counters get images with every bit of script covered or removed. They must not have seen the video’s numbers, and they must not be the people who score the text. Publish the counting rules before anyone counts, with examples from another book, not from held-out leaves. Two counters work alone. Lock both tally sheets, with a date stamp, before any text statistic is computed. If they disagree, either a third counter who sees only that item decides, or the item is dropped: choose one rule in the plan and do not switch. Do not average in a way that lets someone pick the convenient count later. Keep a marked image of what was counted so the call can be audited without reopening the text.

4. Prove it on the Badianus Manuscript on more than the one famous page, and on one earlier illustrated herbal where captions and the text name the drawn plants in a known order, such as a Tractatus de herbis or a Tacuinum sanitatis set. Also run a label-shuffled copy of those same pages as a negative control. Pass mark, set first: on the real book the test must return “lead” and recover the known picture-text tie at a rate fewer than 5% of shuffles reach; on the shuffled copy it must return “nothing.” If it cannot do both, do not run it on this book.

5. About 20%. Layout alone often puts words near pictures; a link that survives once layout is controlled for is a much higher bar. What would raise it most: a pre-registered order test, or same-drawing-same-word, that beats its shuffle null on held-out leaves and again in a second section. What would lower it most: a blind recount that breaks the claimed jar-and-passage equality, then “nothing” on the planned tests.


### Mistral Large

###### **1. Planned Tests: Best and Riskiest**
**Most likely to tell us something:**
**"Passage length against number of drawings"** – If text length scales with visual complexity (e.g., more drawings = longer passages), it suggests a functional link (e.g., instructions, descriptions). The baseline is random: passage length should correlate with *something* (e.g., jar count, plant rows) if the text is tied to the images. A strong correlation (e.g., r > 0.5) would be a lead.

**Most likely to fool us:**
**"Same drawing, same word"** – Repeated shapes might share labels by coincidence, especially if the vocabulary is small. The baseline is chance (e.g., if 10% of words are reused, seeing a repeated shape with the same word 15% of the time is noise). Only extreme repetition (e.g., >30% above chance) would hint at a real link.

---

###### **2. Three New Tests**
**A. Zodiac Pages: Star Count vs. Text Clusters**
- **Count:** Number of stars in each zodiac "spoke" (e.g., 7 stars in Aries, 12 in Taurus).
- **Compare:** Length of the adjacent text passage (words/characters) or number of unique words.
- **Baseline:** Random correlation (r ≈ 0). A strong link (e.g., r > 0.6) would suggest text describes star counts.
- **Mind-changer:** If 80% of spokes with >10 stars have longer passages than those with <5 stars.

**B. Bathing Pages: Tube Count vs. Word Repetition**
- **Count:** Number of tubes connecting pools/nymphs in each bathing illustration.
- **Compare:** Frequency of the most repeated word in the adjacent text.
- **Baseline:** No link (tubes and word frequency independent). A pattern (e.g., 5+ tubes = 20% more repeated words) would imply a structural tie.
- **Mind-changer:** If 90% of pages with >4 tubes have a word repeated 5+ times, vs. 10% for <3 tubes.

**C. Herbal Pages: Root Shape vs. Label Position**
- **Count:** Number of "forked" vs. "straight" roots in each plant drawing.
- **Compare:** Position of the label word in the passage (first, middle, last).
- **Baseline:** Random distribution (33% per position). A skew (e.g., 60% of forked roots have labels in the first third) would hint at a rule.
- **Mind-changer:** If forked roots appear first in text 2x more often than straight roots.

---

###### **3. Counting Pictures Without Bias**
**Gathering counts:**
- **Blind counters:** Two independent teams (or AI models) count jars/rows/shapes *without seeing the text*. Use a standardized guide (e.g., "a jar is a closed shape with a neck").
- **Disagreements:** For each panel, if counts differ by >1, a third counter breaks the tie. If still unresolved, exclude the panel from analysis.
- **Verification:** Release raw images with counters’ annotations (e.g., "Jar 1: red outline") for public audit.

---

###### **4. Proving the Test on Readable Books**
**Test books:**
- **Badianus Manuscript (1552):** Confirmed link between plant order in images and text.
- **Dioscorides’ *De Materia Medica* (e.g., Vienna Dioscurides, 6th c.):** Herbal with labeled plants and recipes.
- **Tacuinum Sanitatis (14th c.):** Illustrated health manual with text tied to images.

**Pass mark:**
- **Correlation test:** On a known book, the test must find a link (e.g., r > 0.5) in 90% of runs.
- **Prediction test:** For a hidden count (e.g., "number of leaves"), the test must predict it from text alone with <10% error in 80% of cases.

---

###### **5. Honest Estimate of Finding a Real Link**
**Estimate:** **10–20%** chance of a repeatable picture-text link.
- **Raises it to 40%+:** A *consistent* correlation (e.g., jars = passages on 15/16 panels, or tube counts matching word repetition in 9/10 bathing pages).
- **Lowers it to <5%:** If all tests return chance-level results (e.g., no correlation stronger than r = 0.2, or repeated shapes never align with repeated words).


### Qwen3

1.  
Most likely to tell us something: **Passage length against number of drawings.** If more drawings consistently link to longer passages, it suggests structural intent, not chance. A strong correlation not tied to page position would be meaningful.  
Most likely to fool us: **Labels as rare words.** Rarity depends on word counts which vary widely; ‘rare’ could just reflect uneven copying or scribal habit. It assumes rarity implies importance, which may be misleading in a small, repetitive lexicon.

2.  
**Test 1:** *Zodiac rings (e.g. folios 67–68r):* Count the number of stars drawn in each ring and compare with the number of distinct words in the corresponding ring’s text block.  
- Chance baseline: No correlation between star count and word count (random across rings).  
- Mind-changer: A 90%+ match across all six rings, consistent in direction (more stars → more words), with no plausible scribal artifact.  

**Test 2:** *Bathing pages (e.g. f79–81):* Count the number of figures in each pool scene and compare with the number of full lines of text preceding or following that scene.  
- Chance baseline: No fixed ratio (e.g. 3 figures ≠ always 3 lines).  
- Mind-changer: Exact or fixed-ratio matches (e.g. figures = lines) in 8/10 scenes, especially if order is preserved.  

**Test 3:** *Plant-part drawings across two entries:* Count how often the same small drawing (e.g. a split root) appears in the same row position across different panels. Compare with whether the corresponding label words repeat in that position.  
- Chance baseline: Matches occur at or below frequency predicted by random distribution of shapes and words.  
- Mind-changer: 70%+ match rate in position-specific recurrence (same shape, same label word) across multiple panels.

3.  
Counters must be blinded: no access to transcribed text, labels, or prior counts. Use high-resolution public images (like Beinecke’s) with standardized zoom and naming.  
Each count done twice by separate individuals using a shared, written guide (e.g., “count all jars with visible labels”). Disagreements go to a third, neutral counter who sees only images. Final count recorded only after consensus. All decisions logged prior to text analysis.

4.  
Test first on the *Tractatus de Herbis* (e.g. Egerton 747, c.1400) or the *Codex Bruxellensis*. Both are contemporary herbal manuscripts with labeled plant drawings and short texts.  
Pass mark: A test must correctly predict the hidden visual count (e.g., number of roots, labels, objects) from the text in ≥80% of panels across 10 pages, blind, before being run on Voynich.

5.  
My honest estimate: **12% chance** that any picture-and-text test of this kind finds a real, repeatable link in the Voynich.  
One result that would most raise it: A test shows 90%+ accuracy in predicting a hidden visual count (e.g., jar count from passage count) across ≥12 panels, validated blind on comparable manuscripts first.  
One result that would lower it: Every test aligns no better than random, even on repeats like the double-root drawings or matching label positions — especially if later blinded counts confirm initial data were misread.


### Gemini 3.1 Pro

**1. Planned tests: Best and Worst**
*Most likely to tell us something:* **"Same drawing, same word."** This tests a direct, repeating link between a visual shape (like a specific root) and a text string across the whole book. If a shape mathematically guarantees the presence of a specific word nearby, it proves the text references the images without needing to know what the word means.
*Most likely to fool us:* **"Passage length against number of drawings."** The background already warns that text lines do not grow with the number of plant drawings. In medieval manuscripts, scribes often fill available space for visual balance rather than content limits. Length is a physical layout choice, not a reliable data count.

**2. Three NEW picture-and-text tests**
*Test A: Star Counts vs. Word Counts (Zodiac/Cosmological pages)*
*   **What is counted:** Number of stars drawn inside a specific ring or panel.
*   **Compared with:** Number of words (or unique labels) written inside that exact same ring or panel.
*   **Baseline:** The natural, random spread of star arrays and text lengths across all circles.
*   **Change my mind:** A strict mathematical correlation—for example, if panels with 7 stars exactly predict 7 words, or predict a specific recurring text pattern, proving the stars dictate the text structure.

*Test B: Nymphs vs. Text Markers (Bathing/Balneological pages)*
*   **What is counted:** The number of human figures (nymphs) physically touching a plumbing pipe or pool edge in a single scene.
*   **Compared with:** The number of distinct structural text markers (like paragraph-starting letters or isolated margin words) in the text block nearest to them.
*   **Baseline:** Chance alignment of drawing density with text block formatting.
*   **Change my mind:** If the number of figures reliably predicts the number of paragraph breaks.

*Test C: Separated Roots vs. First-Line Words (Herbal pages)*
*   **What is counted:** The number of distinct, separated prongs or bulbs on a large plant's root system.
*   **Compared with:** The number of isolated words in the very first line or "title" floating above the plant.
*   **Baseline:** Random overlap between the artist’s drawing habits and the scribe’s word-spacing habits.
*   **Change my mind:** If a 4-pronged root consistently has a 4-word opening line throughout the herbal section.

**3. Gathering counts blindly and handling disagreements**
To prevent bias, the people or algorithms counting the pictures must rely on images where the text is entirely masked out (blacked over). 
To gather counts safely, use three independent human counters who do not know the purpose of the test. Give them strict, visual-only rules (e.g., "Count a shape as a jar only if it has a drawn rim"). 
*Handing disagreements:* Use a simple majority rule (2 out of 3). If all three disagree (e.g., counts of 3, 4, and 5), the picture is too ambiguous and that specific panel must be excluded from the test data before opening the text.

**4. Proving the test on readable books**
Test this on the *Tractatus de Herbis* or the *Tacuinum Sanitatis* (both are heavily illustrated, 14th/15th-century herbal and health manuals with known texts). 
*Pass mark:* The counting method must successfully detect the known links between the illustrations and the text counts blindly, achieving high statistical significance (finding the link 95 times out of 100 on random shuffles) before applying the exact same math to the Voynich. 

**5. Honest estimate of finding a real link**
**Estimate: 15%.** 
While the book is highly structured, decades of analysis suggest the drawings and text might be generated independently (e.g., text as a decorative or automated fill matching the page layout, not the subject).
*Most raise it:* If the "same drawing, same word" test perfectly succeeds on the held-back, unseen pages, proving the rule is universal and predictive. 
*Most lower it:* If the tests pass on the readable control book (*Tractatus*) but completely fail on the Voynich, reinforcing that Voynich text behaves radically differently from genuine medieval illustrated information.
