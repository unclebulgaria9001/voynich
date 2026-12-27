# Round 19: a loop over keys and salts

**Run once. Result: nothing.** The plan was proved on made-up books and published first. No way of undoing a changing key made the pages agree better ([SALT-RESULT.md](SALT-RESULT.md)).

## The idea

The sheet test ([SHEET-RESULT.md](SHEET-RESULT.md)) found that the two leaves of one folded sheet share spelling habits more than leaves on different sheets, with section, writing style and scribe held fixed. Something that shapes spelling was fixed one sheet at a time.

The project's owner asked: what if that something is a "salt"? A salt is a number that changes from one part of the book to the next (sheet, page, paragraph) and is mixed with one fixed method, so that no single key fits the whole text. The salt could be something countable drawn on the page (leaves, petals, roots, stars), the first sign of the page or paragraph, the part's place in the book, or a setting listed somewhere in the book.

The owner wants a loop: for each kind of key change, for each kind of salt, undo it and see whether the text lines up.

We cannot read the text, so the score must not need a language. It asks one plain question: if every page is "turned back" by its own salt, do the pages' spelling statistics agree better than before? If the pages were written with different settings of one device, the right undoing makes them agree; a wrong one makes them disagree more.

## The plan

| Plan | What it covers | Run script | Go file |
|---|---|---|---|
| [SALT-PLAN.md](SALT-PLAN.md) | The whole loop: two kinds of key change, six salt sources, 432 combinations, one counted test | `src/salt_real.py` | `results/salt_go.txt` |

## What is in the loop

Four kinds of key change and ten salt sources were tried on made-up books first. Only those the loop can really see
were kept.

| Kind of key change | What it does | In the frozen loop? |
|---|---|---|
| A disc | Turn a fixed ordered row of 20 signs by a number of places set by the salt | Yes |
| A table row | Pick one row of a fixed table that swaps signs in pairs | Yes |
| A switch | Flip one of the known spelling choices that change from page to page | No: too weak to see |
| A swap | Swap two of the six commonest signs | No: seen well only when every sheet is salted |

The six salt sources kept: depth from the centre fold, folio number, lines on the page, paragraphs on the page, first
sign of the page, and flowers drawn on the plant (where two blind counters agree).

Dropped: sheet number, gathering number, first sign of each paragraph, and stars. Leaf and root counts were dropped
because two blind counters agree on under half the pages.

On made-up books with a salt on half the sheets, the loop found the right answer 88 times in 100. With no salt, it gave
no false lead in 220 books.

## What is not being searched

- No word is given a meaning, a sound or a translation, whatever the result. A best match, if one ever turns up, is a candidate to test elsewhere, never a reading.
- The held-back leaves are not used.
- Small spelling changes set sheet by sheet are **not** tested. They are the closest match to what the sheet test found, but this loop is too weak to see them. They need their own plan.
- Keys that change with every letter, or that depend on the message itself, are not in this loop. Neither are codes where one letter becomes a group of signs.

## Rules

- Everything is fixed before any real page is scored: the kinds of key change, the salt sources, the numbers they are taken modulo, the score, the chance tests and the pass marks.
- The chance test repeats the whole loop with the salts swapped between whole sheets, so the loop's own freedom is paid for. A second check repeats it on made-up books with the real structure.
- One test is counted for the whole round.
- The run happens once, only after the owner's yes, and refuses to run a second time.
- Verdicts are only "lead", "nothing" or "cannot tell". A lead that may be slow drift through the book is marked so.

## Results

Nothing ([SALT-RESULT.md](SALT-RESULT.md)). All 432 combinations made the pages agree worse, the best by 2.00 and the
highest-scoring one by 4.93. A lead needed -1 or better. The other rule was close: p 0.011 against a mark of 0.010.

This makes the bold form of the idea unlikely. The mild form, a few spellings chosen sheet by sheet, is still
untested. A test aimed at it is now being built on made-up books. It is not run on the real pages unless it passes there.

AI wrote this, and no person has checked it.
