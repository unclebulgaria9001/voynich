# Round 60: we found no sign that a word, or its first or last sign, stands for a letter

*Run once on each typed copy on 29 December 2026, after the plans were public: [first copy](ROUND60-PLAN.md), [second copy](ROUND60-SECOND-COPY-PLAN.md). No word is given a meaning. AI wrote this, and no person has checked it.*

## In short

Maybe each word of the book hides one letter. If so, words two places apart should follow each other in a fixed way, much as vowels and consonants take turns. We looked for that, and **found nothing**, on both typed copies.

This speaks against such a message **running through the whole book**. A message in a small part of the book could still be there.

## The figures

| What could stand for a letter | First copy | Second copy | Mark | Verdict |
|---|---|---|---|---|
| the whole word | 0.07 | 0.16 | 1.1 | nothing |
| its first sign | 1.59 | 1.82 | 4.3 | nothing |
| its last sign | 0.71 | 0.51 | 5.6 | nothing |

A higher figure means more order. In 500 made-up books with no message, one was over a mark. The plan had said to expect "nothing" three times, because that is what our writers with no message give.

The figures are not near the marks. For comparison, a first sign for each letter of a Latin book, all through the book, gave 20 or more in every one of 20 new made-up books.

## What this speaks against

Only the kinds that showed in at least 18 of 20 made-up books:

| Kind, all through the book | Latin in full | Real clerks' Latin | Other languages |
|---|---|---|---|
| a word for each letter, 1 code word | yes | yes | yes |
| a word for each letter, 3 code words | yes | no, 17 of 20 | yes |
| first sign, a sign for each letter | yes | yes | yes |
| first sign, letters share 12 signs | yes | no, 13 of 20 | yes |
| last sign, a sign for each letter | yes | yes | yes |
| last sign, letters share 12 signs | yes | no, 2 of 20 | no, 17 of 20 |

In **half** of the book it speaks against a first or last sign for each letter in Latin in full and in other languages, and against one code word for each letter in other languages. The rest can hide there.

## What it does not speak against

- a word for each letter with very many code words for each. That is the biggest hole.
- a message in a quarter of the book or less, in any of these forms
- real clerks' Latin when letters share signs
- a letter at another place in the word, empty words mixed in, or letters put in another order first

## A second AI broke the first rule

Before anything was run on the manuscript, a second AI, working alone, tried to fool our test. It did. Signs that like line ends or the top of a page set it off, with no message there. So did set phrases that keep coming back.

We changed the test, set new marks, and tried it on new made-up books. The plan tells what was changed. Order from exact columns, or from lists of words that take turns, would still set it off. As it did not go off, that does not matter here.

## One thing to keep in mind

The first signs of words that stand **side by side** are strongly tied to each other (18.5 and 16.7, where about 1 is luck). This was known, and our no-message writers have such ties as well, mostly weaker. That tie may be why our finder in [Round 38](ROUND38-RESULT.md) rang for first signs on one copy. We have not tested that.

## Files

- The rule and the made-up books: `src/round60_place.py`, `results/round60/place_rule.json`, `results/round60/place_marks.json`
- The run: `src/round60_run.py`, `results/round60/first_copy.json`, `results/round60/second_copy.json`, `results/round60/result.json`
