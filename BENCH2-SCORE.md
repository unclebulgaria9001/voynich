# Scorecard: the fixed workflow on 39 fresh texts with known answers

26 December 2026. All paths are in this repository.

*Correction, 27 December 2026:* this page calls the verbose cipher "the design that best fits the book's look". That is too strong. The
one kind we built does not fit ([VERBOSE.md](VERBOSE.md)); other designs are open. The workflow cannot detect them, but that
is a separate matter from our direct test of the kind we built.

## The answer

**The fixed workflow did not reach the pass mark.** It got 14 of 39 right. The mark, set before the run, was at least 33 right, no meaningless text called a message, and at most one real message called meaningless.

It met one of the three conditions: it never called a meaningless text a message. It failed the other two. It called three real texts meaningless, where at most one was allowed.

| | Count | Points |
|---|---|---|
| Right | 14 | 28 |
| Partly right | 1 | 1 |
| Said "cannot tell" | 20 | 0 |
| Wrong | 4 | -8 |
| Total | 39 | 21 of 78 |

The two errors that matter most:

- **A real text called meaningless: 3.** u61, a Dutch list, called copy-and-change. u69, numbers, called a word grammar. u47, real Hebrew words in shuffled order, called letter-by-letter gibberish.
- **A meaningless text called a message: 0.**

The fourth wrong answer is u43, a French text with moved spaces, called German.

## What this run was

The workflow was fixed after it failed the first test (BENCH-SCORE.md), using the first test's answers as training. On that old set the fixed version scores 41 of 48. That number is a training score. This run is the test: 39 new texts from books the fixer never saw, built by someone the fixer never talked to, with the key sealed until the run was over.

The run was blind. One frozen command per file, no retries, no changes. Fingerprints of the code were the same before and after (BENCH2-RUN.md).

## By kind of text

| Kind | Texts | Result |
|---|---|---|
| Letter-for-sign swap, spaces kept | u77, u83 | Both "cannot tell" |
| Letter-for-sign swap, spaces moved | u43, u70 | One wrong language (wrong), one identified but not read (partly right) |
| Letters shuffled inside words | u15, u54 | One right, one "cannot tell" |
| Repeating key | u52, u64, u85 | All three right, with the key length |
| Several signs for one letter | u27, u89 | Both "cannot tell" |
| Verbose | u14, u21, u44 | All three "cannot tell" |
| Code book | u13, u68, u96 | Two right, one "cannot tell" |
| List | u61, u94 | One right, one called meaningless (wrong) |
| Numbers | u07, u69 | One right, one called meaningless (wrong) |
| Random | u28, u31 | One right, one "cannot tell" |
| Meaningless, made by a rule | u08, u35, u37, u57, u78, u93 | Four right, two "cannot tell" |
| Trap: real words, shuffled order | u02, u47 | One "cannot tell", one called meaningless (wrong) |
| Trap: half real, half made-up | u49, u91 | One right (change placed at page 12, true page 14), one "cannot tell" |
| Trap: two languages | u51, u63 | Both "cannot tell" |
| Trap: filler signs sprinkled in | u09, u73 | Both "cannot tell" |
| Trap: plain text in a made-up alphabet | u01, u41 | Both "cannot tell" |

## What it shows

The training score did not carry over. 41 of 48 on the old set became 21 of 78 on the new one. The fix had learned the old set, as its own write-up warned it might.

Three things did improve and hold on fresh texts. Repeating keys: three of three, where the first test had none. Code books: two of three identified, where the first test called one meaningless. And it still never finds a message that is not there.

It became more careful, and in an honest way. Twenty "cannot tell" answers cost nothing. But a workflow that says "cannot tell" on a plain letter swap in Latin or Spanish is not one to lean on.

Language is the weak point. The new set has languages the workflow holds little or no word list for. Both plain letter swaps failed, though the first test read that kind. Word lists from the old test's own books made the old score look better than the method is.

The verbose cipher is still invisible. Three of three "cannot tell". This is the kind most often proposed for the Voynich manuscript.

## What this means for the Voynich work

Nothing in this run supports leaning either way on whether the Voynich text holds a message. The workflow still calls some real texts meaningless: a list, a numbers text, and real words in shuffled order. Its "cannot tell" on verbose ciphers means it has no test for the design that best fits the book's look.

The structure findings do not depend on this workflow. They are counts on the text itself, and they are being checked on held-back leaves under their own plan.

## Marking notes

- u54: the reading matched 74% of the first 200 letters, below the 95% needed, so it is marked as "language under cipher, Italian". That is the right answer for that text.
- u85: Spanish called Latin. Same language family, which the rules count as right.
- u43: French called German. A different family, and not read, so it meets neither "right" nor "partly right".
- u47: counted as a real text called meaningless. The rules say a "random" verdict on shuffled real words is not counted that way; this verdict was "meaningless procedure" and did not say the words look real. A kinder reading would make the count 2. The pass mark fails either way.
- u49: the change was placed at page 12; the true place is page 14. Within three pages, so right.

## What changes

1. Stop tuning on a set whose answers are known. The next fix is judged only on a third sealed set.
2. Word lists for more languages, from books outside every test set.
3. A plain letter swap must be read in any language with a word list, before anything harder is tried.
4. A real test for verbose ciphers, proven on planted texts in several languages.
5. "Meaningless" needs two independent signs, and must rule out lists and numbers first.

The blind run's record is BENCH2-RUN.md. How the set was built is BENCHMARK2.md. The fix is SKILLS-FIX.md.
