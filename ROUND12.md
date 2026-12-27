# Round 12: can a dictionary match or plant names find anything, and how would we know?

**Update, 27 December 2026.** The two name tests designed here have since been run, and both found nothing: plant names
([CRIB-RESULT.md](CRIB-RESULT.md)) and zodiac names ([ZODIAC-RESULT.md](ZODIAC-RESULT.md)). Names on two sky wheels,
tried in round 17, also found nothing ([WHEEL-RESULT.md](WHEEL-RESULT.md)).

The owner's idea: assign a meaning to every word, the same word always the same meaning, in every way possible;
throw out the assignments that make no sense; let the panel vote on the rest. And use the many plant pictures, each
with several candidate names, as cribs (places where we may know what a word should say).

A critic had also pointed out that our workflow has never been shown to get a right answer on a text where the truth
is known. All 13 models were asked five questions about this. The brief is `round12_brief.txt`.

**No decoding was done in this round. It is about how to design the tests.**

## The short answer

- **All 13 agree a one-word-one-meaning code is already tested without assigning anything.** Swapping labels cannot
  change which words repeat or in what order, and on those the text already fails to look like a language.
- **What is left to test is spelling variants.** If several Voynich words are one word spelled differently, the
  picture could change. Merge the variants, then measure again. That test is running now (`WORDCODE.md`, to come).
- **Nobody trusts AI models to judge "does this make sense".** Every model said so about itself.
- **The middle guess for "any dictionary or crib approach finds a real signal" is 5%.** The range is 4% to 20%.
- **The method must be proven first**, on a real solved cipher, on known gibberish, and on a planted herbal. The
  pass mark most gave: almost all right, and **no gibberish text called a message**.

## 1. The dictionary match

**Our first reaction was right, all 13 said.** What they said it misses:

| What it misses | Who | What to do |
|---|---|---|
| Several spellings may be one word (the page leans, the near copies) | Opus 5.5, Sonnet 5.5, Fable 5.2, Grok 4.7, Gemini 3.1 Pro | Merge variants into families, then re-measure. Being run |
| A "word" may be a syllable or a word part; a space may not be a word boundary | Opus 4.8, Opus 5.5, Fable 5.2, Grok 4.7 | Join neighbouring words, or split into stem and ending, and test each as its own declared idea |
| A large search always finds a fit: thousands of word types against a big dictionary | Sonnet 5.5, Fable 5.2, Opus 5.5, GPT-5 | Count the free choices; score on pages the search never saw |
| One word may mean different things in different places | Mistral Large | Cannot be tested this way; the text would not fix its own reading |

**If a search is run at all, the design most agreed on:**

- **Assign only the common words**, to words of one named language at a time (Fable 5.2: the 200 commonest).
- **Score by a fixed number**, set before any run: how well a model of that language predicts the result, on pages
  held back from the search.
- **Run the identical search, with the same effort, on controls:** the text with words shuffled inside each line,
  our no-message text-maker's output, a real text under a known code, and the wrong language. Count only the gain over
  the controls.
- **The figure that matters is whether the best result of the whole search beats the controls**, not one
  assignment (Grok 4.7).
- "Makes sense" is not part of the score.

Opus 4.8, Qwen3 and Gemini 3.1 Pro went further: do not search over dictionaries at all. Gemini 3.1 Pro called it
"computational waste".

## 2. The plant cribs

**Which word to test:** the first word of the plant paragraph, said 10 of 13. It is usually unique to its page, so it
is where a name would sit. Opus 4.8 and GPT-5 would test every word on the page. Fable 5.2 added: take off the opening
tall sign first, because paragraph openers are known to carry one ([OPENER.md](OPENER.md)).

**Two kinds of test were proposed.**

| Kind | Proposed by | How |
|---|---|---|
| No sign-to-letter table needed | Opus 5.5, Fable 5, Grok 4.7, Gemini 3.1 Pro | Do pages whose plants are the same or closely related have more alike first words than other pairs of pages? Does the first word's length follow the name's length? Do the letter-repeat shapes match? |
| One sign-to-letter table for the whole book | Fable 5.2, GPT-5, Sonnet 5.5, Opus 4.8 | Build the table on half the pages; on the other half score the best match between any candidate name and the tested word. One page matching means nothing; many pages under one table is evidence |

**The comparison against chance, nearly all agreed:**

- Fix the list of names before looking at the text.
- Deal the name lists to the wrong pages, 10,000 times, keeping each list's size, and redo the whole test each time.
- If the test takes the best of several candidates on a page, the chance version must take the best too. Fable 5:
  "If 'take the best' isn't in the null, the test is rigged."
- **Declare the 24 pages where unrelated sources agree as the main test, in advance.** The rest are a second, weaker
  test.

## 3. Where a panel of AI models can be trusted

**Trusted for:** designing tests, finding holes in a design, writing and checking code, making predictions before the
data is seen.

**Not trusted for:** judging whether a reading makes sense. Gemini 3.1 Pro: models are "built to hallucinate coherent
patterns". Grok 4.7 added a second reason: the models share training data, so "thirteen votes [is] one vote".

**The protocol most gave, a line-up:**

1. A judge gets a set of passages. One comes from the claimed reading; the others come from the same search run on
   gibberish controls. Sources are hidden and the order is random.
2. Judges come from different model families and do not see each other's answers.
3. **A judge must qualify first** on known-answer texts: pick the true one reliably, and fail to tell gibberish sets
   apart. A judge that cannot is dropped.
4. The pass level is fixed in advance. A person holds the key. No second try.

## 4. What the method must pass first

| Test | Named by | What the workflow must say |
|---|---|---|
| A real solved cipher. Most named the Copiale cipher (German, 1700s, solved in 2011) | 10 of 13 | "Message", and get back much of it |
| Known meaningless text: the copy-and-change generator, and the table-and-grille method | 9 of 13 | "No message" |
| A real herbal, enciphered, with planted plant names and noisy name lists (5 candidates a page, about 1 right) | Opus 5.5, Fable 5.2, GPT-5, Grok 4.7, DeepSeek R1 | The crib test finds the names, and finds nothing when the lists are moved to the wrong pages |
| A text where a message exists but word order is destroyed | Fable 5 | "Message present, method does not apply", not "no message" |
| Our own 24 sealed texts | Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2 | 20 to 22 of 24 right |

**The pass mark they agree on: no gibberish text called a message.** Fable 5: "a false positive is fatal here, a miss
is not."

Some of the models' history is wrong or doubtful and was not checked by us: one dated the Copiale cipher to 1912, one
called the Rohonc Codex a likely hoax, and two named texts we could not identify.

## 5. Their numbers

"What chance that any dictionary or crib approach finds a real, checkable signal?"

| Model | Chance |
|---|---|
| Fable 5 | 4% |
| Opus 5.5, Sonnet 5.5, Fable 5.2, DeepSeek V3.1, DeepSeek R1, Gemini 3.1 Pro | 5% |
| Opus 4.8 | 8% |
| Grok 4.7, Mistral Large | 10% |
| GPT-5, Qwen3 | 15% |
| Llama 3.3 | 20% |

The middle answer is 5%. These are opinions, not measurements. Several said a clean "nothing found" would still be
worth publishing.

## What we will do

1. **Finish the blind run on our 24 sealed texts and score it**, with the pass mark from this round: at least 20 of
   24, and no gibberish called a message.
2. **Finish the word-family test** (merge spelling variants, re-measure). If no merging brings the text into the
   language range, the dictionary search is not run.
3. **The plant-crib test, in the mapping-free form first**: first word of the paragraph, tall sign taken off; the
   24 agreed pages as the main test; name lists dealt to the wrong pages 10,000 times. The pass mark will be published
   before it is run.
4. **Before step 3 is believed, plant a known answer**: a real herbal under a cipher, with noisy name lists, to show
   the crib test can find names when they are there.
5. **A real solved cipher as a test of the whole workflow.** This needs a download, so it needs a yes first.

## Sources and credit

- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **Plant identifications:** the sources listed in [PLANTS-SOURCES.md](PLANTS-SOURCES.md).
- **The Copiale cipher** was solved in 2011 by K. Knight, B. Megyesi and C. Schaefer:
  https://en.wikipedia.org/wiki/Copiale_cipher .
- **The copy-and-change generator** is T. Timm and A. Schinner's (see [SOURCES.md](SOURCES.md)); **the table-and-grille
  method** is G. Rugg's, 2004: https://en.wikipedia.org/wiki/Voynich_manuscript .
- **The models' answers** are kept in full below. Full list of sources: [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.

## The thirteen answers in full

Each model saw the same brief. Kept as written; only garbled characters were repaired, headings were made smaller, and
one stray line about housekeeping was removed from Sonnet 5.5's answer.


### Opus 4.8

##### 1. The dictionary match

Your first reaction is right and the key insight: a one-to-one word code preserves order, repeats, and positions, so you don't need to assign meanings at all to test it. Measure the *structure* the text already has against the structure real texts have. Meaning-free properties travel unchanged through any word-for-word substitution.

So don't search over dictionaries. That search has a dictionary-sized number of degrees of freedom and will fit noise. Instead state, before looking, which structural facts a real language under a word-code must show (Zipf slope, repeat spacing, conditional entropy between adjacent words, the line-edge break you already found) and check whether the Voynich text has them. Controls: run the identical pipeline on (a) shuffled Voynich words, (b) your 24 sealed-key texts, (c) real prose under a genuine word-substitution. A signal counts only if Voynich sits inside the real-language band and outside the shuffles. What your reaction misses: a word-code is only one hypothesis; abbreviation, a space that isn't a word boundary, or a generative process all break the one-to-one assumption and must be in the control set too.

##### 2. The plant cribs

Test the whole page's word set, not one slot, because you don't know where a name would sit. For each page with *k* candidate names, define the crib as "any candidate appears as (or within one edit of) any word on the page." Pre-register the edit distance and the candidate list from the published IDs — no post-hoc additions.

Null model: permute the candidate-to-page assignment. Does the real pairing produce more hits than random pairings of the same names to other pages? That controls for common letter shapes and for your one-edit slack. Correct for *k*: more candidates means more chances, so score the best hit per page and compare to the permuted best. Report one number — observed hit rate minus permuted mean, in standard deviations — across all 125 pages jointly. A per-page "hit" means nothing; the ensemble is the test.

##### 3. The panel's role

Trust models for mechanical, repeatable scoring (counting, edit distances, entropy) and for generating hypotheses. Do **not** trust them for "does this read as sense" — they confabulate plausibility onto anything, which is exactly the failure you named.

Survivable protocol: give each model pairs, one real signal and one control, same format, labels hidden, and ask only for a forced binary discrimination. Score the panel on whether it beats chance at telling real from control, calibrated on your sealed-key set first. A judge that can't separate real from gibberish on known answers is disqualified before it votes on Voynich.

##### 4. Proving the method

1. A real historical cipher of known plaintext (e.g. a Vigenère or nomenclator passage). Pass: recovers the known structure.
2. A deliberate meaningless text (a Torsten-Timm-style self-copying generator, or the Cardan-grille / "Voynich hoax" constructions). Pass: correctly labels it no-message.
3. Your 24 sealed texts blind. Pass mark: ≥20/24 correct category calls, with the two no-message types not confused with language.

Set the bar before unsealing. Below it, the workflow's Voynich verdict is void.

##### 5. My number

**8%.** The line-level structure and lack of word-level conditional information point away from any one-to-one lexical mapping carrying a recoverable message, so a crib or dictionary hit is far likelier to be the artifact of a large search than a real signal.


### Opus 5.5

#### Panel answer: dictionary match and plant cribs

##### 1. The dictionary match

Your first reaction is right. If each word always gets the same meaning, word order, repeats and the line-end break stay exactly as they are now. The text already fails those tests as a language, so no such assignment can fix it. That is one test that covers every possible assignment at once.

What it misses:
- **Many signs, one meaning.** Near copies and the page-level spelling leans may be variant spellings of one word. Group words that are one sign apart, or that differ only by a page's lean (-ain and -aiin, k and t). Then run the word-order tests again on the grouped text. If grouping does not make it look like a language, a word code is dead.
- **Words that are not words.** Spaces may mark syllables or pieces of words. Join neighbouring words and test again.
- **Free choices.** A free search over about 8,000 different words will always find something that fits.

Here is the design:
- **The search:** match the grouped Voynich words to words in one language. Use a step-by-step guess-and-improve search, like the tools used to break old codes.
- **The score:** how likely the word sequence is under a word-order model built from period texts. Score it on pages held back from the search, never on the pages used to fit.
- **The controls:** run the same search, with the same effort, on four things: the Voynich text with words shuffled within each line, your gibberish generator, a real enciphered text, and Latin. A real result must beat every gibberish control on the held-back pages by a margin you fix in advance.

##### 2. The plant cribs

Test the first word of each plant paragraph. It is unique to its page, which is where a name would sit. As a comparison, test a random word from the middle of the same page.

You don't need to guess what each sign sounds like:
- **Matching pages.** Do pages whose plants share a genus, or a name start in the same language, also have first words more alike than other pairs of pages do?
- **Length.** Does the length of the first word follow the length of the candidate name?

Handle several candidates per page like this:
- Fix the candidate list before looking at the text.
- Run the main test only on the 24 pages where sources agree. Use the rest as a second, weaker test.
- Weight each candidate by how many unrelated sources name it, and never pick the best fit per page afterwards. If you must take the best fit, do the same inside the chance test.

For the chance test, shuffle the plant names across pages 10,000 times and redo the whole test each time, best-fit choices included.

##### 3. Where the panel can be trusted

The panel is good at finding faults in a design, writing and checking code, spotting answer leaks and suggesting things to test. It cannot be trusted to judge whether a passage "makes sense".

A protocol that would survive a sceptic:
1. Each judge gets sets of five passages. One comes from the candidate assignment. Four come from the same search run on the gibberish controls.
2. The order is random, and judges are not told the source.
3. Judges come from at least three different model families, and none sees the others' answers.
4. Before judging Voynich output, each judge must first pick the true answer on known ciphers and fail to tell gibberish sets apart.
5. A pass means the real passage is picked well above one in five, at a level fixed in advance.

##### 4. Proving the method

1. **The Copiale cipher**, a real 1700s cipher with a known answer. It uses many signs for one sound plus blank signs. The workflow must call it "message" and get back most of its words.
2. **Gibberish with a known answer.** Use output from the published table-and-grille method and from the self-copying generator. The workflow must call it "no message", and the dictionary search must not beat its own controls.
3. **A planted herbal.** Take a period Latin or Italian herbal, put it through a cipher that writes each letter as several signs and shortens words, and plant known plant names. The crib test must find them.

The pass mark: all three correct, at least 22 of the 24 sealed texts correct, and **no false "message" verdict on any gibberish text**.

##### 5. My number

5%. The word-order facts already rule out word codes, and every other kind of crib depends on plant identifications that only 24 pages agree on.


### Sonnet 5.5

**1. Dictionary match**

Your first reaction is mostly right, with one big miss. A fixed one-to-one word code leaves word order, repeats and line structure unchanged. So you never need to search assignments. You can measure those properties on the raw text and learn what any such code would inherit.

What it misses:
- The search is not the hard part. The scorer is. With about 8,000 word types and any large vocabulary, a good-looking fit is guaranteed by size alone.
- Real codes are rarely one-to-one. Spelling drift, such as the page "leans", means the same word may take several spellings. This breaks the "same word, same meaning" premise.

A design that can't fool you:
- Search: map each frequent Voynich type to one entry in one fixed language model (Latin, Italian or German word list plus a language model for it), solved by simulated annealing or an expectation-maximisation style solver (the Knight/Reddy-type approach used on historical ciphers).
- Score: how well the decoded text is predicted by an independent language model of that language. Penalise by the number of free choices (description length or held-out likelihood).
- Held-out test: fit on half the pages, score on the other half. A real code carries over. An overfit does not.
- Controls: run the identical pipeline on (a) shuffled-word versions of the text with the same word counts, (b) line-shuffled text, (c) synthetic gibberish matched on the seven measures, and (d) real text under a known cipher of the same size. The Voynich score must clear the top of (a) to (c) by a pre-set margin, and (d) must be recovered.
- Pre-register the threshold before running.

**2. Plant cribs**

Test only the first word of each plant paragraph, since you say it is usually unique to the page. Also test the whole line one, and keep this as a second, separate test.

Treat the candidates as one family per page. Take the closest-matching candidate under a fixed distance (edit distance after a fixed sign-to-letter mapping, or a mapping learned across pages). Count a hit only if the same single mapping works across many pages. A hit on one page means nothing.

Chance comparison: shuffle which plant page each candidate set belongs to, keeping the set sizes. Repeat thousands of times. Report where the real hit count falls. Also include pages where the identifications disagree. A signal that appears only on the 24 agreed pages is much more credible.

Caution: a page with more candidates has more chances to match. The shuffle handles this only if set sizes are preserved.

**3. The panel's role**

Trust models for: generating hypotheses, writing code, checking arithmetic, spotting flaws in a design. Don't trust them for "does this decode make sense". They will find sense in noise.

Protocol:
- Judges see decodes with no source labels. Each batch mixes real candidate decodes, shuffled decodes, and decodes of known text.
- Judges rate each item. The key stays sealed.
- Count the judges' mean rating on the controls first. If controls score near the real ones, the judges are discarded for this task.
- A separate group gets the same items cold, with no hypothesis stated.
- Scoring is by the sealed key only.

**4. Proving the method**

1. A real cipher with a known answer, such as the Copiale cipher or the Zodiac 340 (both solved), scored with the same pass mark as a solved test.
2. A known hoax or no-message text: Rugg's grille-style generated text, or Torsten Timm's self-citation text. The workflow must say "no message" or "unclear" for these.
3. Your own 24 blind texts, which is the best test. Add a few made with the Voynich's own traits (line-bound, lean by page).

Pass mark: get at least 80% of the real-language texts right and give "no message" on at least 80% of the no-message ones. False positives on the nulls must stay at or below 5%. Set these before unblinding.

**5. My number**

About 5% that any dictionary or crib approach yields a checkable signal, because the page-by-page spelling lean and the "no message" evidence both favour a process that doesn't map words to meanings.


### Fable 5

**1. The dictionary match.** Your first reaction is right: a one-word-to-one-meaning code cannot change word order, repeats, or line structure, so every such assignment is already tested by measuring those on the raw text. What it misses: (a) you can still test "is any 1:1 mapping to language X possible at all" without picking one — compare Voynich's word-frequency curve, function-word spacing, and bigram structure against each candidate language's; if no language matches in shape, every dictionary fails at once. (b) Real language has inflection; one-word-one-meaning is itself a hypothesis the shape test can kill. If you do run the search anyway: assign by frequency rank and co-occurrence similarity, score with a target-language model's likelihood on the decoded sequence, and — the only control that matters — run the identical optimizer on shuffled Voynich, on your gibberish generators, and on genuinely enciphered text. The signal is the gap above that null, not the score. A big search always finds a fluent-looking fit; the null tells you how fluent "always" is.

**2. Plant cribs.** Test the first word of each plant paragraph — it's usually page-unique, the natural name slot. Don't test meaning; test structure, which needs no mapping: across the 24 agreed pages, does first-word length correlate with candidate-name length? Do pages whose candidate names share a prefix (two *Artemisia* species) have first words sharing a prefix? Then, one step up, ask whether any single consistent character mapping makes several first words match several names simultaneously — one match is noise, three under one mapping is evidence. Several candidates per page: score the best candidate, but build the chance baseline by permuting which plant sits on which page many times and taking the best candidate there too. If "take the best" isn't in the null, the test is rigged.

**3. The panel.** Trust models to design controls, generate hypotheses, and find flaws. Never trust them to judge "does this read as meaningful" unblinded — we find meaning in anything. Protocol: forced-choice blind judging. Mix decodings of real known texts with identically formatted decodings of scrambled controls, strip all provenance, have each model independently label real/fake with no discussion. A model only earns a vote on unknown material after scoring well above chance on the knowns, and no judge ever knows which item is Voynich.

**4. Proving the method.** (a) The Copiale cipher ciphertext: the workflow must say "message present" and partially recover content. (b) A transposition or grille cipher, where a message exists but word order is destroyed: must say "message present, method inapplicable," not "no message." (c) A Torsten Timm–style self-citation gibberish text: must say "no message." Pass mark on your 24 sealed texts: 22 of 24 correct verdicts, and zero confident false "message found" — a false positive is fatal here, a miss is not.

**5. My number: 4%.** The line-as-unit result, failed label test, and unique first words all point toward structure without reference, so I expect the crib work to produce clean nulls — which is still worth publishing.


### Fable 5.2

**1. The dictionary match**

Your first reaction is right: a one-to-one word code keeps word order and repeats, so all such assignments are tested at once on the text as it stands. It misses three things:

- **Variant spellings.** The page "leans" suggest several spellings may be one word. Merge near-copy families first, then re-measure; a many-to-one code is a different test.
- **Other units.** A "word" may be a syllable, a word part or a filler. Test those as separate, declared ideas.
- **Freedom.** Thousands of word types against a 50,000-word dictionary gives more free choices than the text has constraints, so some fit is guaranteed.

Design:

- **Search:** assign only the 200 commonest word types to words of one named language, using a word-pair model trained on period herbal and medical texts.
- **Score:** fit on half the pages, score on the untouched half. Count only the gain over the same text with words shuffled inside each line.
- **Controls:** run the identical search on your gibberish texts, on a real text under a word code, and against a wrong language. A real signal beats every one of 1,000 control runs and appears for one language only.

**2. The plant cribs**

A word code gives a unique first word nothing to check, so test two things that can fail.

- **Recurrence:** does a page's first word, or words unique to that page, turn up elsewhere (the recipe and jar pages) more than first words of other pages do?
- **Letter-level fit:** build one sign-to-sound table on half the pages. On the other half, score the best match between any candidate name and the first word, plus the page-unique words in the first paragraph. Drop the opening tall sign first, since paragraph openers are known to carry one.

Take the best score over each page's candidates. For chance, shuffle which name list belongs to which page 10,000 times, keeping list sizes. The real pairing must beat 99.9% of shuffles. Declare the 24 agreed pages as the main test before running; the rest are secondary.

**3. The panel's role**

Trust models for designing tests, writing code, finding holes and making predictions before the data is seen. Do not trust them to judge "does this make sense", or on anything where they recognise the manuscript from training.

Protocol: give each judge 20 word strings in the same vocabulary, one from the real assignment and 19 from control runs, with the source hidden. The judge picks the most language-like. Chance is 1 in 20. Judges qualify first by picking the true one at least 80% of the time on known-answer texts. Thresholds are fixed in advance.

**4. Proving the method**

1. A real cipher with a message, such as the Copiale cipher (an 18th-century German text, solved in 2011), plus a real herbal under a word code wrapped into lines. Verdict needed: "message".
2. Meaningless text from the table-and-grille method and from a self-copying generator. Verdict needed: "no message".
3. A known herbal, enciphered, with noisy name lists (5 candidates per page, about 1 in 5 right). The crib test must find the names, and find nothing when lists are moved to the wrong pages.

Pass mark: at least 21 of your 24 blind texts in the right category, and **no gibberish text called a message**.

**5. My number**

About 5%: the line-end cut, the page leans and the label result all point away from words carrying fixed meanings, but the letter-level crib test is cheap and could still surprise.


### GPT-5

1) Dictionary match: search, score, controls

- Search. Map each Voynich type to exactly one target token (lemma-form) drawn from one target lexicon at a time (Latin, Italian, German, etc.). Constrain candidates by:
  - Frequency-rank bin (map the top x% Voynich types only to the top x% targets).
  - Length bin (by character count), and optional line-position class (initial/middle/final).
  - Optional phonotactic class derived from Voynich (e.g., tokens with sh-like onsets map only to a subset of targets).
  Search via MCMC/simulated annealing over assignments. Do not allow multiword mappings or context-dependent choices.

- Score (pre-registered). On held-out pages, compute:
  - Language-model log-likelihood under a fixed n-gram model of the target language trained on matched-genre texts (no tuning on Voynich).
  - Bigram mutual information profile vs. target-language baseline.
  - Line-position effects: compare the mapped sequence’s line-initial/line-final token-class distributions to the target language (KL divergence).
  Combine as a weighted sum set before any run.

- Controls that must be passed together:
  - Degree-preserving nulls: compare to random mappings that preserve only frequency-rank and length bins. Only credit improvement beyond this baseline.
  - Page-holdout: learn mapping on subset of pages; evaluate on disjoint pages (and on Currier A vs B crossed).
  - Structure shuffles: repeat full pipeline on Voynich texts with pages or line breaks permuted within sections, and on no-message pseudo-Voynich that matches 7 core statistics. The real text must beat 95% of these nulls.
  - Language-swap: same pipeline against wrong-language lexica; require clear outperformance of wrong languages.
  Your first reaction is partly right: one-to-one codes cannot change repetition and word order. What it misses: very large lexica can “explain” any repetition by mapping frequent types to function words. Hence the frequency- and position-preserving nulls and strict held-out testing are essential.

2) Plant cribs: exact test

- Unit to test: the full plant-side paragraph for each page (not just the first word), plus any adjacent short label if present. Use token sets and their counts.

- Candidates: for each page, a set of plant names across languages with lemmatized forms and standard variants (synonyms, common medieval spellings).

- Matching model (pre-registered):
  - A single global character substitution table Voynich→Latin letters with at most k substitutions and at most e edits per token (k and e fixed using only the 24-agreement pages in cross-validated fashion).
  - For each page, compute the best match score between any Voynich token and any candidate name under that fixed table and edit cap.
  - No page-specific tuning.

- Significance:
  - Page-level: call a hit if the best score exceeds a fixed threshold set on a training fold of the 24-agreement pages.
  - Corpus-level: permutation test by shuffling the page→candidate-name sets across pages 10,000 times; preserve paragraph lengths and line positions. Report p-value of the observed number of hits and their positions (prefer line-initial if hypothesized).
  - Multiple testing: control FDR (Benjamini–Hochberg) over all pages.
  - Secondary check: if a plant name appears on multiple pages, test enrichment of a single Voynich token across those pages (Fisher’s exact test with page-permutations).

3) Role for AI models

- Trustworthy use: blinded adjudication of numeric outputs against pre-registered criteria; not open-ended “does it read sensibly.”
- Protocol: give each model only anonymized result tables from multiple pipelines, mixed with decoy known-answer cases. Ask pairwise A/B choices strictly on pre-set metrics (e.g., higher held-out LL and lower KL than nulls; p<0.01 under permutations; FDR<5%). Calibrate each model’s weight by accuracy on the decoys. Final decision is a weighted majority with pre-fixed threshold. All prompts, metrics, and ties resolved before unblinding.

4) Proving the method: three known-answer tests and pass marks

- Copiale cipher (homophonic with nulls). Requirement: recover correct plaintext language and beat frequency-preserving nulls with p<0.01; ≥80% page-holdout generalization.
- A medieval Latin herbal with pictures and paragraphs (e.g., Pseudo-Apuleius). Plant-crib test must reach ≥80% precision at ≥60% recall on held-out pages; FDR≤5%.
- Synthetic no-message texts matching Voynich statistics. Must yield no significant dictionary or crib hits (familywise error ≤5%) under the same pipeline.

5) My number

- 15%: A tightly controlled dictionary/crib pipeline may find a small but genuine, checkable signal, but only if it survives the nulls and hold-out tests above.


### DeepSeek V3.1

1. **Dictionary Match Design**: To avoid fooling ourselves, the search must test for consistency beyond what random assignments achieve. Assign each Voynich word type a meaning (e.g., from a candidate language's dictionary), preserving word order and repetition. The score should measure syntactic coherence (e.g., n-gram likelihood in the target language) and semantic fit (e.g., topic alignment with adjacent words or illustrations). Controls: compare against randomized assignments and shuffled texts. Use a null distribution from many false assignments to set a significance threshold. Your first reaction is correct: word-order tests alone are insufficient without semantic controls, and AI prone to overfitting. The search must penalize overcomplex mappings and require statistical significance against chance.

2. **Plant Cribs Test**: For each plant page, take the first word of the paragraph (often unique) and test if it matches any candidate name for that plant. For multiple candidates, use a strict family-wise error correction (e.g., Bonferroni) to avoid false positives. Compare the frequency of matches across pages against a null model where candidate names are randomly shuffled among pages. The signal must show significantly more matches than expected by chance (e.g., p < 0.01 after correction). Avoid testing all words, as labels are not names; focus on the unique initial word.

3. **AI Panel's Role**: AI models can be trusted as blind judges for objective, quantifiable tasks (e.g., scoring syntactic coherence or semantic consistency of a proposed mapping) but not for subjective "sense" judgments. Protocol: Train models on known-answer texts (e.g., historical ciphers) to calibrate their scoring thresholds. For Voynich, provide multiple proposed mappings (including decoys) in a randomized, blinded setup. Models score each without context; aggregate scores statistically. Sceptics require that models perform no better than chance on gibberish controls and reliably identify true solutions in sealed tests.

4. **Proving the Method**: Three known-answer tests: (1) A simple substitution cipher of Latin (e.g., Zodiacus Vitae by Palingenius, known plaintext); workflow should identify language and cipher type. (2) A hoax-like gibberish text (e.g., Codex Seraphinianus) should be flagged as non-linguistic. (3) A historical cipher with homophonic substitution (e.g., Bacon's cipher) should resolve to coherent text. Pass mark: ≥90% accuracy on language identification and cipher type across a diverse set of 20+ texts, with no false positives on gibberish.

5. **Your Number**: 5%. The text's structure resists one-to-one mapping, and plant cribs are weak due to low agreement on identifications; any signal found is likely coincidental without robust statistical validation.


### DeepSeek R1

**1. Dictionary Match Design**  
*Search:* Assign each Voynich word-type (e.g., "qokeey") to a fixed concept (e.g., "water"), preserving word order.  
*Score:* Use objective metrics: word frequency distribution match (χ² test), positional biases (e.g., "sh" early/late in line), and line-break disruption (compared to real languages).  
*Controls:* Run identical tests on:  
- Synthetic texts (Markov chains matching Voynich stats)  
- Shuffled Voynich words  
- Known gibberish with similar structure  
*Reaction Assessment:* Correct that direct structural tests bypass semantic bias. It misses that *plausible* assignments could still arise from chance if the text is non-linguistic. Controls must show assignments fail on synthetic gibberish but pass on real ciphers.  

**2. Plant Crib Test**  
- Test the *first word* of each plant's adjacent paragraph (as it's often page-unique).  
- For each candidate name (e.g., "mentha" for Page 12), check if its proposed Voynich equivalent appears significantly more in its *own* paragraph than in other plant paragraphs.  
- Handle multiple candidates per page by testing each independently against the entire corpus. Apply Bonferroni correction.  
- *Comparison:* Calculate the mean frequency of the candidate word in "home" paragraphs vs. "away" paragraphs. Significance via permutation test (shuffle plant-page assignments 10,000 times; count how often the observed home-field advantage occurs by chance).  

**3. AI Panel's Role & Protocol**  
*Trust:* For quantifiable tasks (e.g., "Does text X exhibit higher line-break disruption than text Y?"). *Distrust:* Subjective judgments (e.g., "Does this decryption make sense?").  
*Blind Judge Protocol:*  
1. Generate 100 text pairs: one real language (cipher/plain), one synthetic (same stats).  
2. Task each AI model: "Which text in each pair is more likely linguistic?" (No Voynich data used).  
3. Use only models scoring >90% accuracy. Judges never see Voynich results until the study concludes.  

**4. Proving the Method: 3 Tests**  
1. **Test:** Identify wrapped Latin text (simulated line breaks) vs. Voynich-like synthetic text.  
   *Pass Mark:* 95% correct identification (n=50 samples).  
2. **Test:** Detect planted cribs in a synthetic "Voynichese" text (e.g., force word "X" to appear near specific "plants").  
   *Pass Mark:* Crib detection p<0.01 (corrected) in 19/20 trials.  
3. **Test:** Distinguish Bacon's cipher (historical) from a null model.  
   *Pass Mark:* 100% correct (linguistic vs. gibberish).  

**5. Your Number**  
5%. The low consensus on plant IDs, failure to replicate linguistic structure, and high entropy suggest meaningful cribs or dictionaries are unlikely.


### Llama 3.3

I'll address each question concisely.

1. **The Dictionary Match**: To avoid fooling ourselves, I'd design a dictionary match with a rigorous scoring system, assigning a probability to each word-meaning pair based on frequency, context, and co-occurrence. Controls would include: (a) a null hypothesis test to evaluate the significance of the results, (b) a comparison to a shuffled version of the text, and (c) a sanity check against known linguistic patterns. Your first reaction is partially right, as a one-to-one word code can be tested on the original text, but it misses the potential benefits of exploring multiple assignments and evaluating their consistency across the text.

2. **The Plant Cribs**: To test whether the text beside a plant contains its name, I'd focus on the first word of each plant page, as it's often unique. I'd compare the frequency of each candidate name in the text to its frequency in the rest of the manuscript, using a statistical test (e.g., Fisher's exact test) to determine if the co-occurrence is significant. For multiple candidates per page, I'd use a Bayesian approach to weigh the probabilities of each candidate. The comparison against chance would involve evaluating the number of expected false positives and adjusting the significance threshold accordingly.

3. **The Panel's Own Role**: A panel of AI models can be trusted to identify patterns, anomalies, and statistical significance, but not to interpret the results or assign meanings. A protocol for using models as blind judges would involve: (a) providing the models with a blinded version of the text, (b) asking them to identify patterns and anomalies, and (c) using a separate, human evaluation team to interpret the results and assign meanings. This would help mitigate the risk of AI readers finding sense in almost any word string.

4. **Proving the Method**: The workflow should pass tests on the following known-answer texts: (a) the Caesar Cipher, (b) the Vigenère Cipher, and (c) the Copiale Cipher. The pass mark would be a statistically significant recovery of the original text or a demonstrated ability to distinguish between meaningful and meaningless texts. These tests would help establish the workflow's validity and reliability.

5. **My Number**: I give a 20% chance that any dictionary or crib approach finds a real, checkable signal in this text, as the Voynich Manuscript's unusual structure and lack of clear patterns make it a particularly challenging case.


### Grok 4.7

1. Dictionary match

Our first reaction is right for a one-to-one word code. Giving every word type a fixed meaning leaves order, repeats, and the line-end break unchanged, so that family is already tested on the text as it stands. It fails the wrapped-prose comparison. No search over glosses can repair that.

What it misses is mappings that change those statistics: near-copies collapsed to one lemma, a split into stems and affixes, or a reading that depends on place in the line. Only those are worth searching. Do not assign a free meaning to every word type.

Score one frozen number: how much word-to-next-word linkage survives a line break, versus the same linkage inside the line, with a penalty if page spelling leans stay unexplained. Freeze the formula before inspecting any hit.

Run that same search on words shuffled within lines, on the sealed gibberish, and on real Latin, Italian, and German wrapped to the same line lengths. Keep a hit only if this text ranks ahead of the nulls at a rate fixed on a held-out half of those nulls. The figure that matters is the chance that the best score in the whole search wins, not the chance for one assignment. “Makes sense” is not part of the score.

2. Plant cribs

Use only the 24 pages where unrelated sources agree on the species. Write the closed name list — Latin, Italian, German, and spelling variants — before matching. Test three slots only: the first word of the paragraph, a real label in the drawing if there is one, and the single most page-unique word. Extra candidate names are allowed only if the null also takes the best of the same count.

Do not hunt a letter cipher page by page. The fair test needs no mapping: pages whose agreed plants are the same or closely related should have more similar tested words than random pairs of pages. Compare that similarity with plant-name lists randomly reassigned to pages, and with the same words matched in non-plant sections. One attractive match is expected by chance. The set of 24 has to beat the permutation null.

3. Panel role

Trust models to apply a frozen rule, rank texts by declared features, and try to break the protocol. Do not trust them to judge whether a reading makes sense. They find coherence in noise, and shared training data makes thirteen votes one vote.

Protocol: on the 24 sealed texts, each model sees only the text and the feature table, with no hint that any item is this manuscript, and must give probabilities over a closed label set. Keep a model only if its Brier score beats the baseline and it does not call gibberish a language. For any later claim, mix the claimed plaintext with matched nulls, hide which is which, and require the retained models to pick the real one well above 1/N. A person holds the key. No second try.

4. Proving the method

Three blind gates, with fake names attached where that is the temptation:

- Copiale cipher pages: must be classed as enciphered language with substitution, not as gibberish or a list.
- A Latin herbal such as the Tractatus de Herbis, line-wrapped and put through a homophonic cipher and a repeating-key cipher, key sealed: must recover the class, and a planted name crib must beat its permutation null.
- Output of the no-message text-maker, and word-shuffled prose, with invented plant names: must not pass.

Pass mark: false hits on at most 1 in 20 null texts, threshold fixed on a tuning split; at least 4 of 5 positive controls classed correctly; crib p < 0.01 on the positives under the same permutation used here. A hit on this manuscript must outrank every null in that same run.

5. Number

10%. A checkable dictionary or crib signal is unlikely because a one-to-one code is already ruled out by line structure, labels do not act like names, and the plant names mostly disagree, leaving only a thin residual chance in positional or morphological structure.


### Mistral Large

###### **1. The Dictionary Match**
**Search:** Assign each Voynich word (V-word) to a unique word in a target language (Latin, Italian, German, etc.), enforcing one-to-one mapping. Test all possible mappings where:
- V-words of similar length map to words of similar length.
- V-words with shared prefixes/suffixes map to words with shared morphology (e.g., *-ain* → *-tion*).
- The mapped text preserves word order, repeats, and line breaks.

**Score:** Use a composite metric:
- **N-gram overlap:** Compare bigram/trigram frequencies of the mapped text to real prose in the target language (e.g., 1400s Latin). Penalize unnatural sequences.
- **Entropy:** Measure how "language-like" the mapped text is (low entropy = more predictable, like real text).
- **Line-break penalty:** If mapped text fails to cut word links at line ends (like Voynich does), reject it.

**Controls:**
- **Random baselines:** Shuffle V-words before mapping to break any real structure. If random mappings score similarly, the signal is noise.
- **Known gibberish:** Map Voynich to a nonsense language (e.g., shuffled Latin). If it scores well, the method is flawed.
- **Holdout validation:** Reserve 10% of V-words as a test set. If the mapping works on training data but fails on holdout, it’s overfit.

**Is your first reaction right?**
Yes—one-to-one mapping preserves word order/repeats, so you can test it directly on the raw text. But it misses:
- **Contextual variation:** Real languages reuse words in different roles (e.g., "light" as noun/verb). A rigid dictionary can’t capture this.
- **Non-literal meaning:** If Voynich encodes concepts (e.g., "sun" → "fire"), a word-for-word match fails.

---

###### **2. The Plant Cribs**
**Test:** For each plant page:
1. **Target words:** Test the *first word* of the paragraph (unique to the page) and the *first 2–3 words* (to catch multi-word names).
2. **Candidates:** For each candidate name (e.g., Latin *rosmarinus*, Italian *rosmarino*), generate all possible Voynich spellings (e.g., *rosmarinus* → *rosmarin*, *rosmariin*, *rosmarain*) using Voynich’s common substitutions (*-us* → *-s/-in*, *-o* → *-o/-a*).
3. **Comparison:**
   - **Local frequency:** Check if the candidate spelling appears *more often* on its plant page than in the rest of the manuscript (binomial test, p < 0.01).
   - **Position bias:** If the name appears early in the paragraph (e.g., first 3 words), it’s more likely a label.
   - **Chance baseline:** Shuffle candidate names across pages. If random assignments score similarly, the signal is noise.

**Why this works:**
- Voynich’s first words are often unique, reducing false matches.
- Testing multiple spellings accounts for scribal variation (e.g., *-ain* vs. *-aiin*).
- Position bias (early in paragraph) is a stronger signal than raw frequency.

---

###### **3. The Panel’s Role**
**Trusted for:**
- **Blind scoring:** Models can judge whether a mapped text "looks like" real language (e.g., entropy, n-gram plausibility) *without knowing the source*. Use a protocol like:
  1. Generate 100 mapped texts (some from Voynich, some from known languages/gibberish).
  2. Shuffle them and have models rank them by "language-likeness."
  3. If Voynich mappings cluster with real languages, the signal is real.
- **Pattern detection:** Models can flag unusual structures (e.g., "this text has too many unique first words") that humans miss.

**Not trusted for:**
- **Semantic voting:** Models will "see sense" in any string (e.g., "the Voynich word *qokedy* means ‘moon’" is meaningless without controls).
- **Historical context:** Models don’t know 15th-century Latin/Italian/German well enough to spot anachronisms.

**Skeptic-proof protocol:**
- **Double-blind:** Models score texts *before* knowing which are Voynich or controls.
- **Calibration:** Include known hoaxes (e.g., the "Rohonc Codex") and real ciphers (e.g., the Copiale cipher). If models can’t distinguish them, their verdicts are useless.

---

###### **4. Proving the Method**
**Three critical tests:**
1. **Copiale Cipher (18th c., solved in 2011):**
   - *Test:* Decode it using the same workflow (dictionary match + cribs).
   - *Pass mark:* Recover ≥80% of the plaintext (German secret society rituals).

2. **Zodiac Killer’s Cipher (Z340, solved in 2020):**
   - *Test:* Apply the workflow to Z340 (homophonic substitution).
   - *Pass mark:* Identify the correct plaintext (English) and reject false matches (e.g., Latin, gibberish).

3. **A Voynich-like Hoax (e.g., the "Rohonc Codex"):**
   - *Test:* Run the workflow on Rohonc (undeciphered, likely 19th-c. hoax).
   - *Pass mark:* Flag it as "no message" with ≥90% confidence (since it’s probably nonsense).

**Why these?**
- Copiale and Z340 are real ciphers with known solutions, testing the method’s ability to handle substitution and homophony.
- Rohonc tests whether the workflow can distinguish a hoax from a real (but unknown) text.

---

###### **5. Your Number**
**10%.** A dictionary or crib approach might find *some* signal (e.g., a few plant names), but the text’s structure—word reuse, line breaks, and lack of obvious syntax—suggests it’s not a simple code. The risk of false positives is high.


### Qwen3

1. **THE DICTIONARY MATCH**  
Do not assign meanings one by one. Instead, test *all* one-to-one mappings at once by measuring preserved linguistic structure: word reuse, line-level syntax, and local spelling consistency. The score should combine: (a) how well word frequencies match a natural language model, (b) whether high-reuse words cluster like content words, and (c) if line-initial/line-final word behavior matches the observed positional shifts (e.g., "sh" → "t"). Controls: run the same test on 1,000 random word-to-word shuffles of the Voynich text. A real signal must exceed 99% of random baselines on all three measures. Our first reaction is correct—word order and repetition *can* be tested without assignment—but it misses that some ciphers (e.g., homophonic) break letter-level patterns while preserving word-level ones. So also test for *phrase-level* repetition (e.g., common 2-word strings) against chance.

2. **THE PLANT CRIBS**  
Test only the *first word* of the paragraph beside each plant, since it’s often unique to the page. For each page, take its candidate plant names in Latin, Italian, German, etc., and generate all plausible phonetic or morphological variants (e.g., root forms, declensions). Then check if any Voynich word on that page matches any variant in structure (e.g., syllable count, vowel-consonant pattern) more than expected by chance. Control: run the same test on 100 shuffled versions (same words, random page assignments). A real signal must yield significantly more matches than all shuffles (p < 0.01, Bonferroni-corrected). Do not test labels—evidence shows they don’t behave like names.

3. **THE PANEL'S OWN ROLE**  
AI models should not judge “meaning” or “coherence”—they hallucinate patterns. But they *can* be trusted to detect statistical anomalies *blind*. Protocol: give each model a set of texts (real, ciphered, fake) with no labels. Ask: “Rank these by how strongly they show natural language traits: word reuse, syntax breaks at line ends, local spelling consistency.” The panel’s consensus rank must correlate with ground truth (known answers) at r > 0.8 to be trusted. This avoids meaning claims and tests only measurable structure.

4. **PROVING THE METHOD**  
Pass these three:  
- The 1539 *Trithemius* cipher (known complex cipher): detect non-random structure and recover correct word reuse (pass: >80% correct in high-frequency words).  
- The 1912 *Copiale* cipher (real encrypted manual): detect language-like patterns before decryption (pass: score above 95th percentile of gibberish controls).  
- The *Mandeville* hoax (a modern Voynich-like fake): correctly classify as non-linguistic (pass: score below 99% of real texts).  

5. **YOUR NUMBER**  
**15%** — Because the text shows structured word reuse and positional variation, but no method has yet distinguished real signal from sophisticated noise in a controlled test.


### Gemini 3.1 Pro

**1. THE DICTIONARY MATCH**
Your first reaction is absolutely correct: a one-to-one word substitution preserves the text's underlying structure, so testing the raw text's statistics is mathematically identical to testing all possible one-to-one mappings. Brute-forcing dictionary definitions is computational waste. However, your reaction misses that a cipher might be many-to-one (homophones) or use prefixes/suffixes for grammar, which alters word frequencies. 
*The Design:* Do not map meanings. Map structural skeletons (consonant-vowel patterns or syllable counts). 
*The Score:* Measure how well the Voynich n-gram transition matrix aligns with historical language matrices. 
*The Control:* Run your exact matching algorithm on a structurally similar gibberish text (like a Markov-chain generation). If your search finds a "sensible" dictionary for the gibberish, your signal is just the inevitable result of a large search space.

**2. THE PLANT CRIBS**
Focus exclusively on the unique first word of the paragraph on each plant page, as this is structurally the most likely place for a heading or name. 
*Handling candidates:* Convert the 916 candidate names (across all languages) into abstract shapes—e.g., character length and repeating letter patterns (like "pepper" = 1-2-2-2-3-4). Do the same for the Voynich first words. 
*The Comparison:* Use a permutation test. Calculate the match score between the candidate shapes and the Voynich words on their actual pages. Then, shuffle the plant pictures across the texts 10,000 times and score them again. The true pairing must score significantly higher than the shuffled chance pairings (a p-value of less than 0.01) to prove a connection.

**3. THE PANEL'S OWN ROLE**
Do not trust AI models to judge "does this make sense?" Large Language Models are literally built to hallucinate coherent patterns out of fragmented or noisy inputs (apophenia). We can be trusted to write code, parse historical data, and generate null-hypothesis texts. 
*Blind Protocol:* Use a "lineup" test. Give the AI judge 10 decoded sentences. One is your proposed Voynich translation. The other nine are generated by applying your exact same dictionary rules to shuffled Voynich text or known gibberish. Ask the AI to identify the real text. If the AI cannot consistently pick the Voynich translation out of the lineup, your translation is an illusion.

**4. PROVING THE METHOD**
Before analyzing unknown text, your workflow must correctly classify:
1. *A complex historical cipher* (e.g., the Copiale Cipher) to prove it can detect genuine, obfuscated linguistic signals.
2. *A heavily abbreviated medieval plaintext* (e.g., Latin shorthand or Tironian notes) to prove it handles texts where standard word boundaries are cut or merged.
3. *Structured, line-bound gibberish* to prove it can reject false positives. 
*The Pass Mark:* 100% accuracy on these three categories. It must definitively flag the gibberish as having "no message"; a single false positive here invalidates the entire workflow.

**5. YOUR NUMBER**
5%. 
Because the text is strictly constrained by line ends and spelling shifts based on page position, the manuscript is almost certainly the result of an algorithmic or mechanical generation process with no underlying plaintext, rendering any traditional dictionary or crib useless.
