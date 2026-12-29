# The next rounds, in order

*28 December 2026. The goal is to read the book (A) or show there is no message of the kinds we searched for (B): see [SOLVED.md](SOLVED.md). The reasons for this order are in [PATH.md](PATH.md). Every idea in the queue is in [BACKLOG.md](BACKLOG.md).*

## The picture

```
 ROAD 1: is there a message?          ROAD 2: can labels and pictures give us a way in?

 36 finder: PASSED                    37 labels: NOTHING               31 same plant drawn twice
          |                                                               (needs people)
 38 finder on the book: CANNOT TELL            |                               |
 47 line starts: message or habit? (next)      |                               |
          |                           43 plants make a jar: NO                 |
          |                                    |                               |
          |        key-search engine ----------+-------------------------------+
          |        and bank of old keys        |
          |                 |                  |
          |        39 engine on the book  40 names on their own pages
          |                 |             41 plant names on labels that come back
          |                 |             42 jar words as keys
          +-----------------+------------------+
                            |
                 44 outside review: is this still the best path?
                            |
         something found?   |   nothing found?
         45 try to read it  |   46 one no-message method that predicts new counts
```

## The rounds

| Round | What we ask | Leads to | Waits for | We stop if |
|---|---|---|---|---|
| **36** (done: [it works](ROUND36-FINDER.md)) | Can a program tell books with a hidden message from books without? It also searches a fixed list of hidden channels ([PATH.md](PATH.md)) | A and B | Nothing. The [880 test books](ROUND36-BOOKS.md) are ready | It does no better than simple counts, about 0.7 |
| **37** (done: [nothing](ROUND37-RESULT.md)) | Do labels that come back in the text act like names? Are labels hidden in the text in a changed form? | A | - | - |
| **38** (done: [cannot tell](ROUND38-RESULT.md)) | Run the finder once on the book, on both typed copies. It rang only at the first sign of each line | A and B | - | - |
| **47** (next) | Do the first signs of the lines, read down the page, hold a message or only a writing habit? If a message is possible there, the key search looks at that stream alone | A and B | Made-up books of both kinds: a message down the line starts, and a writer with only the habit | The two kinds cannot be told apart in made-up books |
| **39** | Run the key-search engine on the book, with keys built like real ones of the 1400s | A | The engine finds hidden keys in made-up books | It finds as good a "key" in scrambled text |
| **40** | Is there one key that puts the name of the thing drawn on its own page, for many pages? | A | The engine, and a proof of how many right names it needs | Names dealt to the wrong pages do as well |
| **41** (moved to the end of the list) | The same with plant names and the labels that come back | A | A lead in 40. Round 37 found no tie between labels and text | The same check |
| **42** | Is a jar's word the key for the passage beside it? | A | The engine | Another jar's word does as well |
| **43** (done: [five times nothing, one cannot tell](ROUND43-RESULT.md)) | Is a jar's word built from the plant words in its row? Is the passage a list of them? | A | - | - |
| **31** | If the same plant is drawn twice, does the same writing come back? | A | A list of pairs made by people with the writing covered. The word test starts only with enough good pairs | Fewer than 20 good pairs with labels |
| **44** | Outside review by a strong AI model: is this still the best path, and what are the odds? | Checks the road | 36 and the engine report | - |
| **45** | Try to read what was found. Fix the method on one half, try it on the other | A | 38 to 42 find something | It reads no better than the same work on an empty book |
| **46** | One no-message method, for both writing styles, that says beforehand what new counts will show | B | 38 finds nothing | It misses its own predictions |

## What decides the turns

- **If the finder fails (36), we cannot claim B.** Then road 2 and the engine carry on, and we say plainly that B is closed for now.
- **The engine is built** ([engine/README.md](engine/README.md), 28 December 2026). It finds plain keys. It read none of 14 made-up books dressed in the book's own habits. A second try did no better: it still read none of 14, and once took an empty book for a reading. When filler is made of copied words, the search finds a wrong key that scores better than the true one. So Round 39 waits until it can undo those habits, or searches for plain keys only and says so.
- **If the engine cannot find a kind of key in made-up books, that kind stays untested.** A search that finds nothing says nothing about kinds it cannot see.
- **Round 37 found no tie between labels and text, so round 41 has dropped to the end of the list.** The names have nothing firm to hold on to.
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
