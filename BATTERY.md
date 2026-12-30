# The battery: every test, on any text

**30 December 2026.** Made-up books only. The manuscript was not read for this page. AI did this work. No person has checked it.

## The idea

Over 63 rounds we asked the manuscript many questions and wrote down each answer before going on. Those answers are now a fingerprint. The battery asks any other text the same questions and says, one by one, whether it answers as the manuscript did.

It has two uses.

1. **Parity.** Does a made-up book behave like the manuscript? No book of ours does yet.
2. **Checking a key.** If a search ever finds a key, a book written with that key must answer as the manuscript did. A key that fails this is not believed, whatever its score.

## Read this first: what a review found

A review by a Claude Fable model, the same day, says "the same on N tests" is **not sound as one number**. It is right.

- **The tests overlap.** Seven are about the two halves being alike, three about near copies, and one figure is counted twice. The review's rough count is about 16 separate things, not 93.
- **There is no ceiling.** We do not know what one half of the manuscript would score against the other half. Another project measured that for its own tests: the real text failed 3 or 4 of 17 against itself.
- **The gaps were set by hand.**
- **The battery cannot confirm a key.** A book with no message scores best. It can only veto one: write books with the found key and books with its letters dealt again, and count only the tests where those two groups differ.

So read the tables below as "where does this book differ", test by test, and not as a score.

## How to run it

```
python -X utf8 -I src/battery.py list                       # the tests, and what the manuscript answered
python -X utf8 -I src/battery.py run BOOK.json.gz REPORT.json
```

One book takes about half a minute. The program is [src/battery.py](src/battery.py). It never opens the manuscript: it uses only figures and verdicts that are already published here.

A book is a file of lines, each with a page name, a line number and its words, using the manuscript's own page and line names. All our writers make that.

## What is in it today: 103 tests

| Kind | How many | What "the same" means |
|---|---|---|
| Habit | 84 | A figure of the manuscript with an allowed gap, such as how easy the next sign is to guess. The same = inside the gap |
| Verdict | 19 | A test with a pass mark that was fixed before it was run on the manuscript. The same = the same word by the same rule |

The nine verdicts are the five word-order paths of [Round 50](ROUND50-RESULT.md), split words in [Round 53](ROUND53-RESULT.md), and order two words apart in [Round 60](ROUND60-RESULT.md) for three ways of looking at a word.

Ten verdicts were added later the same day: two claims of the first held-back plan (line starts, page spelling), seven of the second (sheets, labels, rings, openers, late plant pages), and the first signs of lines from Round 47.

A test where the manuscript itself came out "cannot tell" has no answer to copy, so it is listed but not counted. Round 51 and five held-back claims are such. The neighbour-repeat and list tests stay out: their marks were not fixed before they were run.

## The first proof, on 40 made-up books, with the first 93 tests

| Kind of book | Books | Habits the same, of 84 | Verdicts the same, of 9 |
|---|---|---|---|
| No message, our fourth writer | 5 | 51 to 69 | 7 to 8 |
| No message, our third writer | 5 | 57 to 68 | 6 to 7 |
| Latin in a quarter of the words | 4 | 57 to 60 | 6 to 7 |
| Latin in half the words | 6 | 51 to 59 | 6 to 7 |
| Latin in half the words, nine spellings a letter | 4 | 48 to 54 | 6 |
| Latin in half the words, first library book, not tuned | 6 | 45 to 52 | 6 to 7 |
| The same scribe, letters shuffled | 6 | 43 to 50 | 6 |
| Latin, the whole word carries the letter | 4 | 39 to 45 | 5 to 7 |

- **The best book reaches 76 of 93.** It is a book with no message.
- **The same book gives the same report twice.**
- **The battery tells kinds apart.** The kinds we already knew to be far from the manuscript score lowest.
- **Two tests no book passes** (0 of 40): the lean of late plant pages towards recipe pages, and the "k or t" lead of Round 50. Any book that claims parity must explain these two.
- 11 tests every book passes. They tell us little.

Ten small checks of the rules are in [tests/test_battery.py](tests/test_battery.py).

## The grown battery, on 20 made-up books

| Kind of book (5 each) | Habits, of 84 | First verdicts, of 9 | Added verdicts, of 10 | All, of 103 |
|---|---|---|---|---|
| No message, our third writer | 57 to 68 | 6 to 7 | 6 to 9 | 72 to 83 |
| No message, our fourth writer | 51 to 69 | 7 to 8 | 7 to 9 | 66 to 84 |
| Latin in half the words | 54 to 59 | 6 to 7 | 8 to 9 | 68 to 74 |
| The same scribe, letters shuffled | 43 to 50 | 6 | 6 to 9 | 56 to 65 |

Of the added tests, no book passes the late-plant-pages one, every book passes five (line starts, three label tests, Round 47), and the sheet test passes in 5 of 20. One book takes 41 to 56 seconds.

## What it does not do yet

- **It holds 103 tests, not all of them.** [TESTS-LEDGER.md](TESTS-LEDGER.md) counts about 5,700 tests on the manuscript. Most were written to run on the manuscript only and must be turned round one by one.
- **To be kept away from any tuning loop** (the review's list): all the verdicts, the two tests no book passes, and every test about place in the line.
- **Left out for good reason:** tests that need the pictures or the ink, tests that need two typed copies, and tests that need outside collections of old books.
- **A pass is not proof.** A book that passes every test only fails to differ on these tests.

## A second battery, for text that a key reads out

The battery above looks at the book as written. If a key is ever found there is a second thing to test: the Latin it reads out. Ideas, from our attack bank's records of how real ciphers were confirmed and from the project's owner:

| Test | What a true reading should show |
|---|---|
| Words at the start of paragraphs and lines | The same few openers again and again, as recipes and herbals have |
| Words at the end | Closing phrases that repeat. One old cipher fell to "the same frame of words at the end of 17 sections" |
| Words by section | Plant words on plant pages, vessel and measure words by the jars, star words on the star pages |
| Words about a person or a material | They sit where grammar wants them, next to the small words that go with them |
| Place relative to known words | A word found once should be found again where the same picture or label returns |
| Groups of like meaning | Words of one family (plants, parts of the body, measures) keep the same company |
| Plain Latin shape | Share of vowels, doubled letters, real endings, word lengths |

Each would be run the same way: marks fixed first, and the same test on text read out with a wrong key, so that we know what chance gives. None is built yet.

## Sources

- The habits and their gaps: the pages named by `python src/battery.py list`; the code is [src/round46_habits3.py](src/round46_habits3.py).
- The made-up books: [ROUND63-LIBRARY.md](ROUND63-LIBRARY.md) and [ROUND63-KEYSEARCH.md](ROUND63-KEYSEARCH.md).
