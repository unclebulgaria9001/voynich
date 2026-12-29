# The next rounds, in order

*28 December 2026. The goal is to read the book (A) or show there is no message of the kinds we searched for (B): see [SOLVED.md](SOLVED.md). The reasons for this order are in [PATH.md](PATH.md). Every idea in the queue is in [BACKLOG.md](BACKLOG.md).*

## The picture

```
 DONE                                         NEXT, in this order

 36 finder: PASSED, on books of our make      46 a no-message method with all the habits
 37 labels: NOTHING                                      |
 38 finder on the book: CANNOT TELL           50 a second finder, proven on those better books
 43 plants make a jar: NO                     49 do common words act like "and" and "the",
 44 outside review: road is right,               or like the fields of a list?   (can run beside 50)
    but the job is half done                  31 same plant drawn twice   (needs people)
 47 line starts hold a message: NOTHING
 48 running text: NOTHING for four plain
    kinds of message, else CANNOT TELL

 something found at any step  ->  45 try to read it
 DROPPED: 39 (key search on the whole book), 42 (jar words as keys).   ON HOLD: 40, 41 (names)
```

## The rounds

| Round | What we ask | Leads to | Waits for | We stop if |
|---|---|---|---|---|
| **36** (done: [it works](ROUND36-FINDER.md)) | Can a program tell books with a hidden message from books without? It also searches a fixed list of hidden channels ([PATH.md](PATH.md)) | A and B | Nothing. The [880 test books](ROUND36-BOOKS.md) are ready | It does no better than simple counts, about 0.7 |
| **37** (done: [nothing](ROUND37-RESULT.md)) | Do labels that come back in the text act like names? Are labels hidden in the text in a changed form? | A | - | - |
| **38** (done: [cannot tell](ROUND38-RESULT.md)) | Run the finder once on the book, on both typed copies. It rang loudest at the first sign of each line | A and B | - | - |
| **47** (done: [nothing](ROUND47-RESULT.md)) | Do the first signs of the lines, read down the page, hold a message or only a writing habit? | A and B | - | - |
| **39** (dropped) | Run the key-search engine on the book, with keys built like real ones of the 1400s | A | The engine finds hidden keys in made-up books | It finds as good a "key" in scrambled text |
| **40** (on hold) | Is there one key that puts the name of the thing drawn on its own page, for many pages? | A | The engine, and a proof of how many right names it needs | Names dealt to the wrong pages do as well |
| **41** (moved to the end of the list) | The same with plant names and the labels that come back | A | A lead in 40. Round 37 found no tie between labels and text | The same check |
| **42** (dropped) | Is a jar's word the key for the passage beside it? | A | The engine | Another jar's word does as well |
| **43** (done: [five times nothing, one cannot tell](ROUND43-RESULT.md)) | Is a jar's word built from the plant words in its row? Is the passage a list of them? | A | - | - |
| **31** | If the same plant is drawn twice, does the same writing come back? | A | A list of pairs made by people with the writing covered. The word test starts only with enough good pairs | Fewer than 20 good pairs with labels |
| **44** (done: [the review](ROUND44-REVIEW.md)) | Outside review by a strong AI model: is this still the best path, and what are the odds? | Checks the road | - | - |
| **48** (done: [nothing for four plain kinds, cannot tell for the others](ROUND48-RESULT.md)) | What did the running text score? Same frozen finder, same two copies | B | - | - |
| **51** (done: [cannot tell](ROUND51-RESULT.md)) | Do the two halves of the book have the same word map? | B | - | - |
| **52** (done: [nothing for word codes; close for the loosest](ROUND52-RESULT.md)) | Are the two halves still alike once the known habits are taken out? | B | - | - |
| **53** (done: [lead, unsteady spaces](ROUND53-RESULT.md)) | Is the rest of Round 52 made by words that stand now as one, now as two? | B | - | - |
| **54** ([stopped on made-up books](ROUND54-STOPPED.md)) | Can the width of a gap show that a word was split? | B | It failed its trial | - |
| **49** | Do the 30 commonest words act like small words ("and", "the"), or like the fields of a list? | B, and A a little | A proof on made-up books, with writers who sprinkle or copy common words, and lists over several lines | Word codes and those writers cannot be told apart |
| **50** | A second finder. With the copies taken out first, does any order remain? | B, and A if it finds something | The better made-up books from 46, some with 2, 5 and 10 words in 100 spoilt beyond repair | More than 1 false alarm in 10 on empty books made by others |
| **45** | Try to read what was found. Fix the method on one half, try it on the other | A | 38 to 42 find something | It reads no better than the same work on an empty book |
| **46** | One no-message method, for both writing styles, that says beforehand what new counts will show | B | Nothing. B needs it whatever the finder says, and 50 needs its books | It misses its own predictions |

## What decides the turns

- **If the finder fails (36), we cannot claim B.** Then road 2 and the engine carry on, and we say plainly that B is closed for now.
- **The engine is built** ([engine/README.md](engine/README.md), 28 December 2026). It finds plain keys. It read none of 14 made-up books dressed in the book's own habits. A second try did no better: it still read none of 14, and once took an empty book for a reading. When filler is made of copied words, the search finds a wrong key that scores better than the true one. So Round 39 waits until it can undo those habits, or searches for plain keys only and says so.
- **If the engine cannot find a kind of key in made-up books, that kind stays untested.** A search that finds nothing says nothing about kinds it cannot see.
- **Round 37 found no tie between labels and text, so round 41 has dropped to the end of the list.** The names have nothing firm to hold on to.
- **The finder of Round 36 does not carry claim B by itself.** Five habits were too weak in its made-up books, and it gave 5 false alarms in 20 on empty books made by others. That is why 46 and 50 come next ([ROUND44-REVIEW.md](ROUND44-REVIEW.md)).
- **A "lead" in any round is tried a second time, a different way, before anyone tries to read it.**

- **If one hidden channel stands out, the key search looks at that stream alone.** It is far smaller than the whole book.

## Every run on the book follows the same rules

1. The plan and pass marks are public before the run.
2. It is proven on made-up books first.
3. It runs once and gets one of three answers: lead, nothing, or cannot tell.
4. The same search on scrambled or wrongly dealt material shows what luck gives.
5. It is added to the count of tests ([TESTS-LEDGER.md](TESTS-LEDGER.md)), whatever it gives.

## What waits, and why

| Group in the backlog | What we do with it |
|---|---|
| Labels: rare words, first signs, rings that start like labels | Mostly answered on the held-back pages. No new round |
| Same drawing, same word; passages paired with jars | Folded into rounds 31 and 43 |
| A key that changes with the page; small sign swaps between sheets | Kept for the engine: a key that changes by sheet is a kind it should try after round 39 |
| The single-sign columns and the 17-sign ring (folios 49 verso, 57 verso, 66 recto, 76 recto) | Kept beside round 42, as other places that could hold a key. Very little text, so probably "cannot tell" |
| Counting pools, tubes, stars and figures against words | Parked. It does not lead to A or B by itself |
| Where writing styles change, folds, sheets and sittings | Parked. It tells how the book was made, which is only a stop on the way |

AI wrote this plan, and no person has checked it.
