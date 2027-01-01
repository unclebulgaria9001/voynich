# A map of what we know about the Voynich manuscript: map outline

Built from graph.json on 31 December 2026. 1159 things, 2405 links.

Not solved. We cannot tell a cipher from nonsense, and we do not lean either way. AI did this work; no person has checked it.

How to read this. The map is sorted into a few topics; open one at a time below. The full machine copy, every thing with its links, is in map.summary.json. The source of truth is graph.json, and the page to look at is index.html. An id like f-zipf is a finding, i-cipher an idea, q-tie a question, t-book a test, o-person a task, m-v1 a text maker, s-zhang a source, p-f57v a page, b-565 a look-alike book, d-open a dataset.

## The topics

- The question and the ideas (82). The main question, and every idea that might answer it.
- What the writing does (451). Findings: the habits and numbers measured in the text.
- Our tests and tools (138). The checks we ran, and the tools that run them.
- Text makers and ciphers (41). Programs and methods that make fake text, to see what copies the book.
- What others have written (146). Papers, blog posts and forum posts by other people.
- Pages and look-alike books (170). Pages of the manuscript, and other old books that look a bit like it.
- The data we measured (30). The texts, counts and photos the tests run on.
- Work still to do (101). Jobs not yet done, including the ones that need a person.

## The question and the ideas

The main question, and every idea that might answer it.

The main ideas, with findings counted for and against (withdrawn ones left out):

- A real language, written plainly (id i-language): for 4, against 27. Unlikely: about 19 in 20 against
- A cipher of a real text (id i-cipher): for 8, against 7. Open: we do not lean
- Copying and changing earlier words (id i-copying): for 8, against 11. Open: we do not lean
- A table and a card with holes (id i-table): for 1, against 6. Weaker than copying in 2026 tests
- Made up by feel (id i-feel): for 3, against 1. Open: only tested on short samples
- Numbers or data (id i-numbers): for 0, against 3. Plain numbers did not fit. A code book, one number a word, stays open
- Sounds changing between words (id i-sound): for 2, against 2. Open, with a problem to explain
- A pen habit put the spaces in (id i-pen): for 3, against 5. Did not pass our test, twice
- Closed lines (id i-closed): for 6, against 3. Best supported reason for the near-stop at line ends
- The pictures as a key (id i-pictures): for 4, against 12. Nothing found so far says yes

Also here: the main question q-main, 19 questions in all, and 53 more ideas. See map.summary.json.

## What the writing does

Findings: the habits and numbers measured in the text.

- We cannot tell a cipher from nonsense (id f-cannot): Our tools failed their own entry test, so they may not be used to choose.
- Others could not settle it either (id f-cannot-others): The largest fair comparison so far could not choose between a cipher and nonsense.
- The curl on the joined sign is not random (id f-curlplace): Words with the curl stand further left in the line than the same words without it.
- Students counted from about 15 to over 50 signs (id f-dim-alphabets): Tiltman and the First Study Group used small alphabets.
- An anagram can say anything (id f-dim-anagram): William Friedman turned one of Newbold's sentences into another, 'Paris is lured with loving Vestals', to show that anagrams prove nothing (p.
- Feely's Latin was not real Latin (id f-dim-feely): Feely guessed letters from Latin letter counts and from labels on f78r, working only from a few printed plates.
- The page numbers are later and show lost leaves (id f-dim-folios): The folio numbers were added in the 1500s or 1600s.
- Voynich found it at Villa Mondragone in 1912 (id f-dim-found1912): Wilfrid Voynich found the book in 1912 among books of the Jesuits at Villa Mondragone, Frascati, near Rome.
- The First Study Group's results were lost (id f-dim-fsg): Sixteen people met on 26 May 1944.
- Currier: both sides of a leaf are in one hand (id f-dim-hands): Currier found at least two hands, A and B.
- The key-like sign rows share no order (id f-dim-keyorder): Rows of single signs stand on f1r, f49v (26 signs in three partial cycles), f57v, f66r, f69r (six signs between star points) and f76r (nine signs).
- Krischer's study stopped at 2% of the text (id f-dim-krischer): Krischer typed 5,500 of about 250,000 signs in Currier's alphabet and drew the output in the book's own shapes.
- ... and 427 more in this topic. See map.summary.json.

## Our tests and tools

The checks we ran, and the tools that run them.

- Does a bathing-page word come back every second line? (id t-altlines): 493 tests on the bathing pages: some leaves to explore, then others to confirm.
- The battery: our tests, run on any made-up book (id t-battery): One command asks a made-up book 103 of the questions we asked the manuscript: 84 habits with allowed gaps and 19 verdicts with pass marks fixed beforehand.
- The book's own numbers (id t-book): The ten measures on the open pages, in nine versions of the two typed copies.
- What carries hard-follows-hard, and the last key place (id t-causes): Exploration: plain causes taken out one at a time, beside 20 copies with no message and five readable texts.
- A second look at steps 1 to 5 (id t-check1): A separate AI agent, not told our results, repeated nine measures with its own code and tried to break them.
- A second look at the follow-ups (id t-check2): A separate AI agent answered the same three questions with its own code and 560 fakes.
- Ciphers with a memory (id t-ciphers2): Nine ciphers with a memory or that mix letters in pairs, plus a nomenclator, made 306 texts for the first half.
- Eight claims, checked on fresh pages (id t-claims): Claims were written down first and then checked once on the second half of the open pages.
- Round 73: a contest between two programs (id t-contest73): Each program says how sure it is that a made-up book hides a message.
- Plant names as the first words of plant pages (id t-crib): Proposed plant names were tried under simple codes against the first words of herbal pages, with names dealt to the wrong pages as the control.
- A count of days on the zodiac and bathing pages (id t-cycles): 3,014 tests for a 28, 29 or 30 step rhythm on the open zodiac and bathing pages, with controls.
- A fairer key search, 1 January 2027 (id t-fairkey): Exploration without marks by an AI model: seven kinds of key on the whole text and each style, the same tries for the book and 20 copies with no message of t...
- ... and 126 more in this topic. See map.summary.json.

## Text makers and ciphers

Programs and methods that make fake text, to see what copies the book.

- Copy-and-change with a pick (C) (id m-c): The published copy-and-change sample, re-ordered: the writer picks one of the next few words to suit the last sign written.
- The card method, as rebuilt by Zhang and Sheng (id m-card): Their version of Rugg's card with holes.
- A chain that resets at each line (id m-chain): A plain chain of signs. The gap between inside and across lines is 0.151, against the book's 0.173.
- Cipher whose key resets at each line (id m-coforfe): Its maker calls it the best model on that page and reports 9 of 12 features.
- Cave Beck's Universal Character, 1657 (id m-dim-beck): Words are dictionary numbers from 1 to 1999, with letters before them for part of speech and after for plural.
- Bright's Characterie, about 1588 (id m-dim-bright): An English shorthand: 18 base signs, each with 12 marks at its foot, standing for whole words.
- Dee's Enochian, 1580s (id m-dim-enochian): A language Dee and Kelley said angels gave them, with its own alphabet, dictated backwards from 49 by 49 tables.
- Hildegard's Lingua Ignota, 1100s (id m-dim-ignota): A made-up language with its own alphabet of 23 letters and about 900 words with Latin-like endings, such as names for God, a man and a cherry tree (p.
- Notaria Aristotelis, an English shorthand of the 1200s (id m-dim-notaria): A shorthand built from the letters a to k and early numerals.
- Letters hidden in harmless text (Trithemius, Francis Bacon) (id m-dim-padding): Ways of hiding a message inside a longer, ordinary-looking text: Trithemius's word lists and three-letter system, and Francis Bacon's two-letter cipher (p.
- Cipher of Parma, 1379 (id m-dim-parma): One invented sign for each letter, plus a short code list with signs for the Pope, cardinals, the King of France, Montpellier, the Venetians, a monk and the...
- Silvester's Latin word code, 1526 (id m-dim-silvester): Latin words stand in numbered columns.
- ... and 29 more in this topic. See map.summary.json.

## What others have written

Papers, blog posts and forum posts by other people.

- A paper that doubts the two styles (id s-abdoubt): Disagrees that the text splits into two styles.
- Ryan Allen's Voynich research pages (id s-allen): A public list of tests on the book, including other people's proposed solutions.
- voynichportal 2017, on the baths poem (id s-baths): Compares the bathing pages with a poem about the baths of Pozzuoli.
- Bernhard Bischoff 1954 (id s-bischoff1954): A survey of medieval ciphers used outside diplomacy, with two charts of alphabets (MIÖG 62, pages 1 to 27).
- ciphermysteries, on a Paris book of the heavens (id s-bnf): Discusses the match between a Voynich sky circle and a Paris book.
- Bowern and Gaskell 2022, on ciphers (id s-bowern): Showed what turning one letter into several signs does to the letter pattern.
- Robert Brumbaugh 1974 to 1976 (id s-brumbaugh): A philosopher's claimed reading in several papers and a book, with a number key (p.
- Gheuens 2018, on the bull and the lobster (id s-bull): Compares two zodiac animals with a book in Frankfurt.
- Cappelli, Latin and Italian shortenings (id s-cappelli): Shortenings from the Lexicon Abbreviaturarum (1928), typed by volunteers for Ad fontes, University of Zurich.
- voynich.nu, on the age of the skin (id s-carbon): Reports when the skin of the book was made.
- A. H. Carter 1946 (id s-carter1946): A study of the drawings, pigments and writing for the First Study Group's time (p.
- Cham 2014, the curve-line page (id s-cham): It treats the spaces as given.
- ... and 134 more in this topic. See map.summary.json.

## Pages and look-alike books

Pages of the manuscript, and other old books that look a bit like it.

- Vatican, gr. 1291 (id b-1291): A Byzantine book of about 813 to 820 with rings of figures.
- Vatican, Pal. lat. 1369 (id b-1369): A book from southern Germany, 1444, with zodiac pictures.
- Paris, BnF Français 565 (id b-565): Nicole Oresme's book on the heavens, about 1410.
- Paris, BnF Latin 6823 (id b-6823): The Manfredus plant book. Its leaf 60r shows a tree with a climber.
- St Gallen, Cod. Sang. 827 (id b-827): A book of 1425 to 1428 with an archer.
- Alchemical plant books (id b-alchemical): A group of plant books from northern Italy, late 1300s to 1500s.
- Leiden Aratea (id b-aratea): An old book about the stars, with circle diagrams.
- A map of the Pozzuoli baths (id b-bathmap): Suggested as a match for the large foldout.
- Cod. Bodmer 135 (id b-bodmer): A copy of the poem on the baths of Pozzuoli, mid 1300s.
- Frankfurt, Ms. Carm. 1 (id b-frankfurt): A picture book of about 1440. Leaf 169v shows a lobster and other animals.
- Vienna, the Juliana Anicia book (id b-juliana): A plant book from the 500s, with notes added around 1406.
- Diebold Lauber's workshop, Alsace (id b-lauber): Picture books from the 1440s, later than the Voynich skin.
- ... and 158 more in this topic. See map.summary.json.

## The data we measured

The texts, counts and photos the tests run on.

- 71 made-up control texts (id d-controls): Texts we made ourselves, so we know what each one is: plain language, ciphers, nonsense and shuffled words.
- The word cube: a 3D picture of the running text (id d-cube): Every page is a layer and every word is a peak or a dip.
- 48 made-up books that borrow nothing from the manuscript (id d-fairbooks): Twelve kinds, four of each, built from the practice of the time: plain ciphers, code words, wheels, rules taking turns, shortened writing, and writers with n...
- Made-up books used in Round 29 (id d-fakebooks): Books with no message, made by programs of others and by ours, with a fingerprint kept for each.
- Finnish verse, 1849 (id d-finnish): The Kalevala. Chosen because it is very unlike the others. A comparison text with its own line ends.
- German building book, 1464 on (id d-german): Endres Tucher's building-works book from Nuremberg.
- Ryan Allen's glyph map (id d-glyphmap): A traced box for every word and letter in the page photos.
- Hebrew philosophy, 1204 (id d-hebrew): Guide for the Perplexed in Ibn Tibbon's Hebrew.
- Takahashi typed copy (id d-it): An older full typed copy. This is our second copy.
- Italian chronicle, mid 1300s (id d-italian): Matteo Villani's chronicle, volume 1.
- A bank of real key designs of the 1400s (id d-keybank): Old ciphers and shortenings of the 1400s, kept to give the key search realistic keys: how many signs each letter had, and how words were shortened.
- Latin travel journal, 1480s (id d-latin): Felix Fabri's pilgrim journal, volume 1.
- ... and 18 more in this topic. See map.summary.json.

## Work still to do

Jobs not yet done, including the ones that need a person.

- Use the labels and plant pages as fixed points (id o-anchors): Does a label come again in the text of its own page, the facing page or the page of a like drawing?
- Use the main axes of the tables (id o-axes): Order the sheets by the leading axes of their likeness table; name the axes of page likeness; take the top axes out of the join table as a peel.
- Round 69: is the message in the changes? (id o-changes69): A word stands for a letter by how it differs from the word before.
- Watch the habits change through the writing order (id o-drift): With the writing order in hand (sheet order and, inside a page, the pen dips), track how each habit grows or fades.
- Made-up books that borrow nothing from the manuscript, and real old cipher texts (id o-fairbooks): Our made-up books were shaped to look like the manuscript, and we have few real cipher texts to compare with.
- Follow the hand's drift with a filter and keep what is left (id o-hidden): A filter follows each slowly drifting habit; what it cannot predict is the stream to attack.
- Round 72: runs of signs, spaces ignored (id o-pairs72): A short run of signs stands for a letter, and the spaces do not mark words.
- Round 46: one no-message method that predicts new counts (id o-path4): The writer is built. It matches 79 of 84 published habits, and it has not been run against the manuscript. It must say beforehand what new counts will show....
- Count copying fairly (id o-peel2): The first count treated every one-sign change as equally likely.
- Build the peel, cut and attack tool (id o-peelattack): Three stages with plug-ins, every combination tried, copies with no message sent down the same path: take a layer out (chains of up to three), chunk what is...
- The whole search again with each known habit taken out (id o-peeled): Take out paragraph edge lines, copies, the join leaning, tall signs and place on the page, one at a time, and rerun the engine and the 41-language key stage...
- Round 57: write the answer (id o-round57): Say which kinds of message are ruled out, how firmly, and which stay open.
- ... and 89 more in this topic. See map.summary.json.

## Open questions and what is next

- What kind of text is this? (id q-main): Not settled. It does not look like a plain language. We cannot tell a cipher from nonsense, and we do not lean either way.
- What ties neighbouring words together? (id q-tie): Partly answered. It acts one sign deep and reaches one word only. What sort of process does that is still open.
- Does the tie stop at the end of a line? (id q-line): Unsettled. It is nearly gone. One look found about zero. Another found a small leftover, about a fifth, in one half of the Currier B pages.
- Are the spaces real? (id q-spaces): Partly answered. The gaps are real marks on the page, in two sizes. The simple pen-habit idea did not pass, twice.
- Are words picked to fit, or changed to fit? (id q-picked): Unsettled. Two looks at the open pages lean different ways.
- Can any made-up text copy everything the book does? (id q-makers): Not yet. Several now claim the tie and the stop at line ends. None is said to fit everything.
- Are the drawings part of the key? (id q-pictures): Nothing found so far says yes.
- Do counts in the drawings mean anything? (id q-counts): Not tested properly for plants.
- Do the drawings appear in other books? (id q-elsewhere): Similar pictures exist. No book that these were copied from has been found.
- Is it worth trying to read it now? (id q-decode): Not on this evidence. The plan's entry test for decoding was not met.
- How many styles and scribes are there? (id q-hands): Partly answered. Two styles are widely seen. Five scribes is a common view, and one researcher argues for one.
- Did the scribe write straight across a drawing? (id q-drawings-written): Open. This is the one question we would ask a Voynich expert.
- What makes a line avoid the first sign of the line above? (id q-linestart): Not settled. The habit is real and held on fresh pages. No other text tried has it. Six causes were compared, and none is proven. It cannot tell a code from...
- Where do page and sheet spelling habits come from? (id q-pagehabits): Not settled. Both habits held on fresh pages. Scribe and place cannot be told apart. Made-up books with no message have them too.
- Can labels give us a crib? (id q-crib): Not yet. No look-alike book gives words to match. Simple name codes on first words gave nothing. Round 37 found no tie between labels and the running text. T...
- Can a big key search find a key? (id q-keysearch): Not known. The engine is built and has not been run on the book. It finds planted plain keys, 94 to 100 in 100 signs right. It read none of 14 made-up books...
- Are labels and running text made from the same words? (id q-labelwords): Partly. Nearly half of the label words are in the text, and jar words hardly ever are. That does not say what a label is.
- What are the rules of the writing? (id q-rules): Partly known. Five layers can be shown. None is proved to be a cipher step.
- Which language lies under it, if any? (id q-language): Not known. No language stands out in the figures compared so far.

Tasks marked next:

- Round 49: do common words act like "and" and "the"? (id o-smallwords): A reader's idea. Small words are spread evenly, seldom stand next to themselves, and keep to set places. The fields of a list act in another way. Prove on ma...
- Round 46: one no-message method that predicts new counts (id o-path4): The writer is built. It matches 79 of 84 published habits, and it has not been run against the manuscript. It must say beforehand what new counts will show....
- Round 57: write the answer (id o-round57): Say which kinds of message are ruled out, how firmly, and which stay open.
- Round 69: is the message in the changes? (id o-changes69): A word stands for a letter by how it differs from the word before.
- Round 70: the key search with shortened Latin (id o-short70): Clerks left letters out. The search gets a letter model made from old registers typed as they stand. Made-up books first.
- Round 72: runs of signs, spaces ignored (id o-pairs72): A short run of signs stands for a letter, and the spaces do not mark words.
- Made-up books that borrow nothing from the manuscript, and real old cipher texts (id o-fairbooks): Our made-up books were shaped to look like the manuscript, and we have few real cipher texts to compare with.
- Count copying fairly (id o-peel2): The first count treated every one-sign change as equally likely.
- A better writer with no message (id o-writer2): Give the copies paragraphs with harder first and last lines, copying from the line above and the rare-beside-rare tie, then see whether the second style's la...
- Find the cause of the tall-sign tie between words (id o-tallcause): Does the writer lean toward one tall sign for a stretch of a line, a page or a sheet?
- A sheet-order method that gets a made-up book right (id o-sheetmethod): The present method recovers too little of a known order.
- The whole search again with each known habit taken out (id o-peeled): Take out paragraph edge lines, copies, the join leaning, tall signs and place on the page, one at a time, and rerun the engine and the 41-language key stage...
- Build the peel, cut and attack tool (id o-peelattack): Three stages with plug-ins, every combination tried, copies with no message sent down the same path: take a layer out (chains of up to three), chunk what is...
- Use the labels and plant pages as fixed points (id o-anchors): Does a label come again in the text of its own page, the facing page or the page of a like drawing?
- Match the book's web of words to each language's (id o-wordweb): If each word stands for a whole word, the web of which word follows which should pair up with one language's web, with no letters involved.
- Follow the hand's drift with a filter and keep what is left (id o-hidden): A filter follows each slowly drifting habit; what it cannot predict is the stream to attack.
- Use the main axes of the tables (id o-axes): Order the sheets by the leading axes of their likeness table; name the axes of page likeness; take the top axes out of the join table as a peel.
- Build a writer aimed at the wall (id o-wallwriter): Words always spelled the same way, from a stock made by the spelling rule itself, each next word chosen by how its start carries on from the last signs written.
- Watch the habits change through the writing order (id o-drift): With the writing order in hand (sheet order and, inside a page, the pen dips), track how each habit grows or fades.

