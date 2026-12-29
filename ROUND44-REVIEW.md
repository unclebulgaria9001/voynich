# Round 44, an outside review of the road

*28 December 2026. A fresh instance of one AI model (Claude Fable 5.2) was given the inputs, code and results, and asked if this is still the best road. It ran nothing on the manuscript. Its answer is below in full. No person has checked it.*

## What we did about it

| The reviewer said | Checked? | What we did |
|---|---|---|
| On the second typed copy a second place also passed the alarm mark: first sign of each word, 5.6 (the mark is 2.5) | Yes, `results/round38/second_copy.json`. On the first copy it was 2.4, just under | [ROUND38-RESULT.md](ROUND38-RESULT.md) and the summary pages said "only" one place. Corrected |
| "The habit explains the alarm" is too strong | Yes, `results/round47/finder_check.json`. At the book's strength the habit rings the finder, but reaches 9.7 in at most 3 of 24 books and 11.1 in none | [ROUND47-RESULT.md](ROUND47-RESULT.md) and the summary pages now say it explains why the finder rings, and not how loud |
| The running text's own score was never written down, so the big kinds of message are neither found nor ruled out | Yes, `result()` in `src/round36_finder.py` | Proposed as Round 48. Our Round 38 page said we would not run the finder again, so this needs an open change of mind, and has not been decided |
| The finder was proven on books with five habits too weak, so it does not meet point B2 of [SOLVED.md](SOLVED.md) | Yes, the table in [ROUND36-BOOKS.md](ROUND36-BOOKS.md) | Said in [NEXT-ROUNDS.md](NEXT-ROUNDS.md). Better books and a second finder are in the queue |
| The made-up books of Round 36 hold no true mistakes | Partly: ROUND36-BOOKS.md says a change that would make a word unreadable is left out | The next finder must be tried with words spoilt beyond repair |
| Drop Rounds 39 and 42, hold 40, narrow the key search to short streams | A judgement | Taken up in [NEXT-ROUNDS.md](NEXT-ROUNDS.md) |

The odds in the review are one model's opinion. They are not a result.

## The review, in full

*28 December 2026. One AI model (Claude Fable 5.2), started fresh, read-only. No word is given a meaning and no manuscript text is printed. For the book the only verdict words are "lead", "nothing" and "cannot tell". Every count marked "exploratory" is mine, was not planned, and is not a finding. All file names are in the published repository (voynich-public).*

### Short answer

1. The road (a finder first, then read or rule out) is still the right one, but the finder has not yet done its job. Its answer on the book says nothing about the running text, which is where most kinds of message would show.
2. Round 38 is over-stated in one place: on the second typed copy a second channel also passed the alarm mark. Round 47's "nothing" is sound but narrow. Its "explains the alarm" is too strong.
3. Next: read out the frozen finder's running-text score under a new public plan. It is cheap and is the only quick chance of a firm "nothing" for the big kinds.
4. Then build better look-alike books and a second finder. The first one was proven on books that lack five of the book's habits, so it cannot carry goal B as SOLVED.md words it.
5. The reader's "small words" idea has not been tested directly. A fair test can be built, and it can cover lists too, but it is blind to several kinds of cipher.
6. Narrow the key-search engine to short streams. Drop Rounds 39 and 42. Keep 31 and 46.
7. My odds for this project in the next year: A reached 1, B reached 4, neither 95. My own chance that the text holds a real message: about 40 in 100.

### What I read, and what I did not

**Read in full:** SOLVED.md, PATH.md, NEXT-ROUNDS.md, ROUND30-RESULT.md, ROUND34-RESULT.md, ROUND36-BOOKS.md, ROUND36-FINDER.md, ROUND37-RESULT.md, ROUND38-RESULT.md, ROUND43-RESULT.md, ROUND47-PLAN.md, ROUND47-RESULT.md, engine/README.md.

**Code read:** `src/round36_finder.py`, `src/round36_finder_channels.py` (most of it), `src/round38_core.py`, `src/round47_core.py`, `src/round47_books.py`, `src/round47_finder_check.py`, and the list and slip parts of `src/round36_books.py` and `src/round36_dress.py`.

**Result files read:** `results/round36_finder/` (grade, limits, sealed answers, planted books), `results/round38/` (all but the two book lists), `results/round47/` (result, finder check, proof), `results/round43/proof.json`.

**Read in part:** STATUS.md and BACKLOG.md (tops and tables), FAVOURITES.md, BLIND4.md, TIE.md, RECIPES.md, KNOWN.md, LISTS.md, NUMBERS.md, NEIGHREP.md, PARAEND-RESULT.md, WORDS.md (tops and main tables). TRIED.csv and the graph were searched by key words, not read row by row. CORRECTIONS.md was only searched.

**Read last, and only skimmed:** the three earlier reviews and ROUND35.md (short answers, odds, next steps).

**Not opened:** the typed copies, any whole-book copy, the per-page word tables in `data/words/`, and `data/round36_answers/`. I ran nothing on the manuscript. I ran three small tallies on published result files. I ran no made-up books of my own.

### 1. Faults in Rounds 36, 38, 43 and 47

| # | Where | The fault | How sure |
|---|---|---|---|
| 1 | ROUND38-RESULT.md, "because of one place only" | On the second typed copy the next channel (first sign of each word, words two apart) scored 5.64. The alarm mark is 2.54 (`limits.json`), and the page itself says no empty trial book got above 5.0 from a channel. On the first copy the same channel scored 2.44, just under the mark. So on one copy there were two alarms, and Round 47 looked at only one | Fairly sure. `result()` in `src/round36_finder.py` puts all three channel figures on the same scale as the score |
| 2 | ROUND38-RESULT.md and ROUND47-RESULT.md, "it found nothing else that beat it" | True, but it reads as "the rest was quiet". The running-text score was never written down. All we know is that it was below 9.7 and 11.1. It may itself be above the alarm mark | Sure |
| 3 | ROUND47-RESULT.md, "This also explains the alarm" | The habit does make the finder ring. But at the matched strengths it mostly falls short of the book. Exploratory, from `finder_check.json`: at strength 1.25, none of 24 books reaches either of the book's scores. At 1.5, 3 of 24 reach the first copy's 9.7 and none reaches the second copy's 11.1. Only strength 2, which is not the matched one, covers both. The check was also made after the run, and the match "1.25 to 1.5" is a judgement | Sure of the counts |
| 4 | NEXT-ROUNDS.md, "36 finder: PASSED", "it works" | It passed on books from its own workshop. On outside books it gave 5 false alarms in 20 and missed all 5 books of one real cipher (ROUND36-FINDER.md). The manuscript is an outside book: its flag went up. So the outside figures are the ones that apply | Sure |
| 5 | Round 36 against SOLVED.md, B point 2 | B asks for books "first given the same habits as this one". Five habits are far too weak in the books (ROUND36-BOOKS.md): near copies of the last ten words 0.007 against 0.089, page spelling 11 against 21, sheet partners 0.48 against 1.32, lines ending in one sign 5% against 16%, look-alikes 50% against 64.5%. A writer who looks two words back fools the finder 10 times in 12. So a running-text alarm on the book could not be trusted, and a pass on these books does not meet B | Sure |
| 6 | Round 36, how often it can say "no message" | Exploratory, from `sealed_answers.json` and `grade.json`: 133 sealed books were called "no message", 8 of them message books, so about 125 of the 240 empty books. An empty book gets "no message" only about half the time. Round 38's own trial agrees: 40 of 80 empty books got "nothing" (`results/round38/proof.json`) | Fairly sure |
| 7 | Round 36, mistakes | The "slips" in the books can all be undone by the reader's rules, so the books hold no true mistakes. The finder also uses the book maker's own rule for which spellings are one word. Both are said in the write-ups, but the effect is that the finder was never tried on damaged text | Sure |
| 8 | ROUND43-RESULT.md | I found no wrong figure. The sixth test's size (0.50) was over its mark (0.48) and failed only on the chance value, which the page says. With 27 to 33 rows, only strong rules could show | Fairly sure |

**Is Round 47's verdict sound?** Yes, within its cover. The rule was fixed first, all four figures are well under their marks, and 419 of 420 covered messages were found in the trial. It closes a narrow door: plain kinds down the line starts. Several signs a letter, filler and part-book messages stay open, as the page says.

**Is its explanation of Round 38's alarm sound?** Only half. "A habit can ring the bell" is shown. "The habit accounts for the size of the bell, on both copies, and for the second channel" is not shown.

### 2. The running text's own score

**Yes, there is a fair way, and it is worth doing first.**

- The score is not a new idea chosen after a look. It is a fixed part of the frozen finder, with a fixed mark (2.54) and a fixed "no message" mark (0.53). The run worked it out and threw it away.
- Publish a new plan first. Same frozen programs and fingerprints, same two copies, one change: write down the running-text score and every channel score. Count it as one more test on used pages.
- Fix the rule now. Under 0.53 on both copies: "nothing", for the kinds the running text sees in 8 books of 10 (word code, sign groups, syllables, shortened text, lists over lines, full and half messages). Over 2.54: "cannot tell", not "lead", because the book's copy habit is 12 times stronger than in the training books (fault 5). Between: "cannot tell".
- So it is a one-sided test. That must be said in the plan.

**What it is worth.** It is the only cheap step that can give a firm "nothing" for most of the listed kinds. My guess: "nothing" 25 in 100, "cannot tell" 75. Round 30 points to "cannot tell": the book's far word pairs sat above every fair empty book and below every real book.

### 3. Messages that stay unseen

| Kind | Seen now? | Can it be brought into sight? |
|---|---|---|
| Many spellings for each letter or word (Naibbe-like) | No: 0 of 5 found | Partly. Search for a merging of word fronts and backs that makes far order hold on sheets not used, with the same search on scrambled text. Costly, and easy to fool yourself. A fair try, not a sure one |
| Thin message, a quarter or less | Mostly no: 7 of 20 | Only if message words differ in kind from filler. Realistic form: take out every word that is a near copy of the last ten words, then score what is left. PATH.md already names this |
| Thin message at random places, a tenth | No | No. About 3,400 words in 34,000 is too little. Say so and leave it off the claim |
| Message on some pages only | Not tested | Partly: run by big section, after proving the finder on books cut to that length |
| Several signs a letter, in one set place | No (Round 47: 54 of 60 missed) | No, the stream is too short |
| Word code | Seen, never readable | Stays "noticed, not read" |

### 4. The key-search engine

**Narrow it.** It reads 0 of 14 dressed books, and with copied filler a wrong key beats the true one. That is a fault of the whole approach on this kind of text, not a setting. One book had 95% of its changes undone with the answer in hand and was still not read.

- Drop Round 39 (the engine on the whole book). A "no reading" there would say nothing.
- Keep the engine for short plain streams that some other test has flagged first: 200 signs or more for one sign a letter, 1,000 or more for several.
- Do not spend more work on mending it for whole books.

### 5. The waiting rounds

| Round | Keep? | Why |
|---|---|---|
| 31, same plant drawn twice | Keep, high | The only road that aims at A without a guess. Do the "how many pairs are needed" proof now, before people are asked |
| 40, calendar and zodiac names | Hold | The names mode was proven only where the key could be found without names. It needs a pass on dressed books first. My chance it passes: 15 in 100 |
| 42, jar words as keys | Drop | 19 jar words. The plain proof needed 6 to 45 passages with no habits at all. "Cannot tell" is nearly certain |
| 45, try to read what was found | Keep as a place-holder | Nothing to do until there is a lead |
| 46, one no-message method | Keep, move up | B needs it whatever the finder says, and it is also what the next set of look-alike books needs |

### 6. The reader's ideas

#### a. What already speaks for or against "small grammar words"

| Result | File | Which way |
|---|---|---|
| The commonest word is on 156 of 171 open pages | WORDS.md | For, weakly: a copier's favourite word would also be everywhere |
| Pages lean on favourite words 1.26 times chance, inside the range of prose (1.04 to 1.56) | FAVOURITES.md | Neutral |
| The 20 commonest words: 21% of uses on the busiest sheet, against 14 to 18% in a maker | BLIND4.md | Against, weakly: no real book was set beside it |
| Of words written twice running, 59% are one of the ten commonest, and none is rare | BLIND4.md | Against. "The the" is rare in languages |
| A word repeats the word before 1.45 times as often as a page shuffle, where real prose gives 0.01 to 0.75. On fresh pages it was 0.81 (0.51 to 1.23) | FAVOURITES.md, NEIGHREP.md | Against on the open pages, unclear on the fresh ones |
| A word tells little about the next: 1.1 to 2.2% against 4.2% in Latin | KNOWN.md | Against. Grammar words are tightly bound to their neighbours |
| The link between neighbours is mostly last sign to first sign, and fades across a drawing | TIE.md | Against a grammar reading of that link |
| Place in the paragraph tells little about the 50 commonest words: 0.004 to 0.007, with books at 0.002 to 0.031 | RECIPES.md, TRIED.csv row 156 | Neutral: inside the range of books |
| One small word more often where there are more plants: -0.13, needed 0.26 | ROUND43-RESULT.md | Against, for that one use |
| A common word just before a rare one, more where there are more plants: 0.50, chance value 0.073 after correction | ROUND43-RESULT.md | Cannot tell |
| Far word pairs: 7.8, above every fair empty book (5.1 at most), below every real book (12.0 at least) | ROUND30-RESULT.md | Between |
| Labels have no tie to the running text | ROUND37-RESULT.md | Neutral for small words. It weakens "labels sprinkled in" |

Outside the repository: the third commonest word is frequent in one writing style and missing from the other ([voynich.nu](https://voynich.nu/extra/lang.html), [Timm 2014](https://arxiv.org/pdf/1407.6639)). A grammar word should not vanish with the handwriting style. In ordinary texts, common grammar words are spread close to evenly and topic words come in bursts ([Altmann, Pierrehumbert and Motter 2009](https://arxiv.org/abs/0901.2349v1), abstract only). Words that bunch by topic have been reported in this book ([Montemurro and Zanette 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0066344)).

**In sum:** more against than for, but nothing here was built to answer the question.

#### b. Has it been tested directly?

**No.** I searched TRIED.csv and every page for it. The nearest are the Round 43 joining-word test (one section, one use), the paragraph-place count in RECIPES.md, and the doubled-word counts in BLIND4.md. Round 16 had models sort words into "grammar word" and others by eye. That is opinion, not a test. The finder's running-text score does use classes of words two apart, which is close to this idea, and that score is the one we do not have.

#### c. One test: do the commonest words act like small words?

**What is measured**, on the 30 commonest words, with look-alike spellings joined and the two writing styles kept apart:

| Sign | Count | A language gives | A copier gives |
|---|---|---|---|
| SPREAD | How evenly each word lies over pages, set against words of middle rank thinned to the same count, with whole sheets kept together | Commonest words flatter than middle words | Commonest words bunch as much or more |
| ALONE | How often a word stands within two places of itself, against a page shuffle | Well under 1 | 1 or more |
| FRAME | Do the classes of the words two before and two after tell which common word stands here, on sheets not learned from? | Yes | Little |
| END | Do some common words shun, or favour, the last place of a paragraph, more than the last place of other lines? | Yes, either way | No |
| SWAP | Do pairs of common words share the same surroundings, so that one can stand for the other? | A few clear groups | No groups |

One verdict from all five, with marks fixed first.

**The made-up books it must be proven on:**

- With a message: the 29 full old books, plain; a word code; a code list that keeps small words as one written word each; sign groups with real spaces; several signs a letter with a copying clerk; the Naibbe cipher; shortened text; half filler; a list over lines. Latin must be judged alone, because it has few small words.
- With none: the eight empty writers of Round 36, the writer who looks two words back, the far-run copier, and two new ones made to fool this test. One sprinkles 20 stock words at an even rate on every page. One copies common words from nearby but never next to themselves.
- All of them dressed with near copies and page spelling at the book's full strength, which the Round 36 books lack.

**A lead:** SPREAD, ALONE and END all on the language side, beyond 99.5 in 100 books of the worst empty writer, on both typed copies. **Nothing:** all five under marks that 9 in 10 books of a covered kind pass. **Cannot tell:** anything else.

**What would hide small words from it:** many spellings for one word; small words joined to their neighbours or left out, as in heavy shortening or notes; sign groups where a space is not a word break; a thin message in filler; a language with almost no small words.

**Can it separate?** I am not sure. I think it can tell plain language and word codes from copiers. I doubt it can tell them from the "sprinkler" on SPREAD alone, which is why ALONE and END are in the rule. If the proof shows Latin word codes and the two new empty writers landing together, say "cannot separate" and do not run it. My chance that it passes its proof: 50 in 100.

**Which goal:** mainly B. "Nothing" would be a second, separate tool against kind 1 (word code) and against plain language. A "lead" would help A a little: it would say which words to treat as small words when testing a code list.

#### d. A list, and not a running message

"Not random" is agreed by every side and does not separate the ideas.

**Ruled out so far** (open pages, exploratory by the files' own words):

| Form | How firmly | File |
|---|---|---|
| A list sorted by first sign, one entry a line | About 19 in 20 | LISTS.md |
| A glossary with one headword a line (46% and 56% of line-first words come back as line-first, against 2%) | About 9 in 10 | LISTS.md |
| An inventory with a set word at each line start | About 9 in 10 | LISTS.md |
| Counts, tables, accounts | About 19 in 20 | NUMBERS.md |
| Plain recipes, or recipes in a cipher that keeps each word the same | About 19 in 20 | RECIPES.md |
| Entries with a fixed order inside a paragraph (0.004 to 0.007, against 0.104 for recipes and 0.274 for a plant list) | Strong, where a paragraph is an entry | RECIPES.md |

**Still open:** a list in a cipher that hides headwords and markers; a list whose entries run over several lines (question Q14 in `model/open_questions.csv`); a made-up classifying scheme (graph node `i-scheme`, untested).

**Does the finder cover lists?** One form only. `src/round36_books.py` builds each entry as eight fields in a fixed order (name, group, number, unit, place, name, number, shape) followed by 2 to 14 words of ordinary prose, all in a word code. There were 20 in training and 20 sealed, and all 20 sealed ones were found. But simple counts also pick these books out (0.79 to 0.85 in ROUND36-BOOKS.md), so part of that may be the workshop's look. In Round 38's two-copy trial, 4 of 7 gave a lead and 3 "cannot tell". A list with no fixed field order, a bare scheme with no prose, or a list in many spellings was never built. And for the book the question is open anyway, because the running-text score is unknown.

Lists of the time did look like this: plant-name glossaries copied in the 1400s give a headword, a short marker, then one or more other names, grouped by first letter ([Barrett, on glossaries built on the Alphita](https://mural.maynoothuniversity.ie/15177/1/AglimpseatglossariaKelten89-Barrett.pdf), from the search summary only).

**One fair test.** The test in (c) can carry it, with one change in how it is read. In a list the commonest words are markers, units and numbers. Those give very strong SWAP groups and strong FRAME, with weak END and no need for flat SPREAD. So the verdict table gets three outcomes:

- SPREAD, ALONE and END on the language side: prose-like.
- SWAP and FRAME high, the others not: list-like or scheme-like.
- None: nothing, for kinds that keep each word as one written form.

The list books in the proof must include entries of uneven length, entries with no set order of fields, and a bare scheme. A "nothing" for small words alone must never be read as "no message", because a list may have almost none.

**Does it change my ranking?** No. It raises the worth of the read-out in section 2 a little, since lists over lines are a kind the running-text score saw in 20 of 20.

#### e. A learner who left mistakes in

- **Mistakes in the made-up books.** Round 36: none that the reader cannot undo (fault 7). Round 47 tried "1 letter in 5 wrong": leads fell from 59 of 60 to 30 of 60 for shared signs, and stayed near zero for several signs a letter. The engine was tried with mild, regular changes on up to 65% of message words and still read them, but not with random mistakes, and it reads no dressed book anyway.
- **Where the tools stop.** No rate below 1 in 5 was tried anywhere, so the true breaking point is unknown. A mistake turns a message word into filler, and the finder still found 19 of 20 books that were half filler. So I expect the finder to hold well past 1 word in 10. That is my inference, not a test.
- **Is 1 in 5 realistic?** No, it is far too high. Counts I found for trained scribes are about 2 to 10 changes in 1,000 words (from the search summary of [this piece on scribal habits](https://www.logos.com/grow/a-fresh-approach-to-new-testament-scribal-habits/); I am not sure which of the listed pages holds which figure, and I did not open the papers). I have no source for a learner, or for mistakes made while putting text into a cipher. Parchment can be scraped, so mistakes left in are possible, not certain.
- **Would a learner show in a count?** Mistakes, one-off words and doubled words should get rarer through the book. But the page order is uncertain, there are several hands and two styles, and a writer with no message who gets used to his method gives the same trend. **It moves neither A nor B.** I would not run it.
- **Should the next finder be proven at a higher mistake rate?** Yes. Add rows with 2, 5 and 10 words in 100 spoilt beyond repair. It is a line in the proof table, not a round.

### 7. At most five next rounds, in order

| # | Round | The question | Goal | First proof on made-up books | What kills it | Chance of a lead or a firm "nothing" |
|---|---|---|---|---|---|---|
| 1 | Read-out of the frozen finder | What did the running text score, and every channel, on both copies? | B | Already done for the "nothing" side (sealed books). Add 40 empty books with the copy habit at full strength, to show an alarm cannot be trusted | Nothing kills the "nothing" side. The "lead" side is given up beforehand | 25 (all of it "nothing") |
| 2 | A no-message maker with all the habits (Round 46, first half) | Can one hand method give the five weak habits at full strength, with fewer settings than habits? | B, and it feeds round 3 | It is itself made-up books. Sealed list of new counts first | It misses its own predictions, or needs a rule for each habit | 15 for a pass within the year |
| 3 | Second finder on true look-alike books | With copies taken out first, does order remain? | B, A if it finds something | New sealed set that includes outside makers, two-words-back writers, spoilt words at 2, 5 and 10 in 100 | More than 1 false alarm in 10 on outside empty books; or full dressing destroys the message, which would itself be worth writing up | 35 |
| 4 | Small words and list fields (section 6c and 6d) | Do the commonest words act like grammar words, or like the fields of a list? | B mainly | The books listed in 6c | Latin word codes and the two new empty writers cannot be told apart | 30 |
| 5 | Round 31, same plant drawn twice | Does the same writing come back with the same drawing? | A | How many good pairs are needed, shown on made-up label sets, before any person is asked | Fewer than 20 good pairs | 25 (a lead: about 4) |

Rounds 2 and 3 are built together. Round 4's proof can run beside them. Round 5 starts as soon as people are free.

### 8. Odds

**This project, with its present means, over the next year:**

| | Chance in 100 |
|---|---|
| A reached | 1 |
| B reached, as SOLVED.md defines it | 4 |
| Neither | 95 |

B needs a working no-message method, a finder proven on books with the same habits, and a way to tell the book from the same method fed a real text. None exists yet, and each is hard.

- **What would move A most:** several drawn-twice plants with matching writing, at a chance rate under 1 in 20.
- **What would move B most:** a maker that gets sealed new counts right. After that, a running-text score under 0.53 on both copies.

**Apart from this project: about 40 in 100 that the text holds a real message** of any kind, thin or list-like ones included.

- Against a message: common words doubled, weak word order, the line as a unit, labels with no tie to the text, no set phrases.
- For: far word pairs above every fair empty book, sections whose words follow the pictures' subjects, and the fact that no empty maker fits either.
- **What would move it most:** order that survives after copies are taken out, at a real book's level, would take me to about 60. A running-text score under 0.53 would take me to about 30.

### 9. Where I differ from the earlier reviews and Round 35

- **Third review:** it put "no message" at 45 in 100. I put it at about 60. The finder work since then gave no sign of order beyond the line-start habit, and the doubled common words weigh more with me.
- **Third review:** it ranked the drawn-twice plants first. I rank them fifth of five only because they wait on people. As a way to A they are still the best there is.
- **Second and third reviews:** both asked for the far-pairs test to be rescued. I fold it into the second finder (order after copies are taken out).
- **Round 35:** the 13 models' middle value for "we reach either goal" was 12. Mine is 5. They judged before the finder met the book and before the engine read 0 of 14.
- **PATH.md:** it treats step 2 as done. I say it is half done: the line starts were answered, the running text was not.

AI wrote this review, and no person has checked it.
