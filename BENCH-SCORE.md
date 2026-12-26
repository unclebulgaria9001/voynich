# Scorecard: the workflow on 24 texts with known answers

26 December 2026. Repository: adourish/voynich.

## The answer

**The workflow did not reach the pass mark.** It got 10 of 24 right and 4 partly right. The mark set in advance (ROUND12.md) was at least 20 of 24, with no meaningless text called a message.

It met the second half of the mark: it never called a meaningless text a message. It failed the first half, and it made the worse kind of mistake twice: it called a text with a real message meaningless.

| | Count | Points |
|---|---|---|
| Right | 10 | 20 |
| Partly right | 4 | 4 |
| Said "cannot tell" | 7 | 0 |
| Wrong | 3 | -6 |
| **Total** | 24 | **18 of 48** |

The two errors that matter most:

- **A message thrown away (called meaningless): 2.** Text t13, a real Latin text under a code book (the 60 commonest words swapped for code signs), and text t11, which is half real text and half made-up.
- **A message found that was not there: 0.**

## By kind of text

| Kind | Texts | Result |
|---|---|---|
| Letter-for-sign swap, spaces kept | t04, t09 | Both read correctly, but marked partly right (see below) |
| Letter-for-sign swap, spaces moved | t10, t14 | Both read correctly; t14 marked partly right (see below) |
| Letters shuffled inside words, then swapped | t01, t07 | One read back to sorted letters, one "cannot tell" |
| Repeating-key cipher | t05, t12 | Both "cannot tell" |
| Several signs for one letter | t17, t18 | Both read |
| Several-sign groups for one letter (verbose) | t16, t22 | Both "cannot tell" |
| Code book for common words | t13, t19 | **One called meaningless (wrong)**, one "cannot tell" |
| Plant catalogue (a list) | t02, t08 | Both called a list |
| Numbers | t20, t23 | One right, **one called Hebrew under a cipher (wrong)** |
| Meaningless, made by a rule | t06, t15, t21, t24 | Three right, one "cannot tell" |
| Trap: real words in shuffled order | t03 | Partly right: it saw real Finnish words with no order, but filed it under "meaningless" |
| Trap: half real, half made-up | t11 | **Called meaningless (wrong)** |

## What this means for the Voynich work

The workflow is good at the easy kinds and blind to the hard ones. The kinds it could not see (verbose ciphers, code books, repeating keys) are the ones people most often propose for the Voynich manuscript.

One result matters more than the rest. A real message under a code book was called "real words in random order", which is close to how the Voynich text looks to our tests. So our tests cannot yet tell a code-book message from a meaningless text. Any lean towards "no message" in our Voynich write-ups has to be read with that in mind.

## Things that make this score kinder than it should be

- The runner had to build eight new scripts to get this far. The skills as first published would have done worse: their first check called shuffled-letter texts random, and their "reads back" mark let three meaningless or number texts through.
- The word lists come from the same books the test texts were cut from (the other half of each book). A truly unknown text would not have that help.
- Two small leaks, reported by the runner: it recognised the start of the plant catalogue (t02), and t08 was probably cut from the half its word lists use.
- The languages were limited to five, and the runner knew that.

## One place where the score is harsher than the work

The scoring rules, written before the run, say a reading only counts as "read" if it matches the first 200 letters of the text. The run held back some pages, as the workflow requires, and gave its reading from the first page it was allowed to look at. For t04, t09 and t14 that was page 2 or 3, so the reading did not match the first 200 letters and is marked partly right.

Those three readings are in fact correct: each matches the true text at the start of its page with no wrong letters. Counting them as right would give 13 right and 21 of 48. We keep the rules as written, so the score stands at 18. The fault is in the run, which should give its reading from the start of the file. The key is correct.

Either way the workflow is well short of the pass mark.

## What changes

1. The skills need runnable checks for code books, verbose ciphers and repeating keys. Today they have none.
2. "Meaningless" must be harder to reach: a text of real words must not be called meaningless on word order alone.
3. A check for a text that changes kind part-way.
4. Word lists that do not come from the test books.
5. Run the test again after the fixes, on new texts, with the same pass mark.

The blind run's own notes, with 28 faults tied to file and step, are in BENCH-RUN.md. How the test set was built is in BENCHMARK.md.
