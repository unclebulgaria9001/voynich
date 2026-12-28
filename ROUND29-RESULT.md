# Round 29, the fake book test: the result

*28 December 2026. Run once at 15:18 UTC, after the [plan](ROUND29-PLAN.md) was public (public copy checked at 15:18:12, run started 15:18:13). No page of the manuscript was read. No word is given a meaning.*

## The answer

**Books with no message in them pass four of the five checks we could ask.** So these four habits cannot tell a message from no message. The verdict for each is "nothing". The fifth is "cannot tell".

This does not say the manuscript is fake. It says four of our best clues can't settle it.

| Habit we confirmed in the real book | A no-message book that has it | Verdict |
|---|---|---|
| A line avoids the first sign of the line above | the skribe, 5 of 5 books (0.52 to 0.67; real 0.55) | nothing |
| Pages have their own spelling settings | the skribe, 5 of 5 (20.4 to 25.2, half size about 17) | nothing |
| The two leaves of a folded sheet are alike | the copying program, 5 of 5 (partner first or second on all 5 sheets it writes) | nothing |
| One word opening starts paragraphs | the skribe, 5 of 5 (0.092 to 0.180; real 0.062) | nothing |
| Late plant pages lean to the recipe pages | none (0 of 15 books) | cannot tell |

The skribe figures are for the fairer version, which learned from the odd leaves and wrote only the even ones.

## What this means, and what it does not

- **Three of the four passes were built in.** The makers saw the habit in the real book and wrote a rule for it. That shows a person with no message *could* have these habits. It does not show that they come by themselves. For the paragraph opening, the program copied its rate from other real pages.
- **Our own line maker shows what happens without a rule.** It has no rule for the line above or for sheets, and it had neither habit in any of 5 books.
- **The one habit no fake has is the late plant pages leaning to the recipe pages.** Nobody wrote a rule for it. That may be the only reason they lack it. In the real book it was scored on pages we had already seen, so it is also our weakest confirmed claim.
- **We still have no cipher that writes its own lines and pages.** The poured cipher text and the poured Latin book had none of the habits. That says nothing, because a poured text knows nothing about our lines and pages.
- **Four confirmed habits were not asked:** how labels start, what they avoid, how rare they are, and how ring text starts. No maker writes labels.

## All the answers

"Shown" means it passed the pass rule. "There" means the habit is present but outside the range. Each cell counts books out of 5 (Latin: 1).

| Habit | skribe, whole | skribe, odd to even | copying program | our line maker | Naibbe cipher, poured | Latin, poured |
|---|---|---|---|---|---|---|
| Line above | 5 shown (free) | 5 shown | 0 | 0 | 0 | 0 |
| Page spelling | 0 shown, 3 there (free) | 5 shown | not asked | 1 shown, 4 there (free) | 0 | not asked |
| Folded sheets | 4 shown (free) | not asked | 5 shown | 0 | 0 | 0 |
| Paragraph opening | 5 shown (free) | 5 shown | not asked | 1 shown (free) | 0 | not asked |
| Late plant pages | 0 | 0 | not asked | 0 | 0 | 0 |

"Free" means the program learned the habit from the very pages it writes. Those passes don't count.

A small surprise: the skribe that learned from the whole book had weaker page spelling (8.4 to 16.6) than the real book (21.1). Its own maker's measures do not test this in the same way.

## What changed in the map

As the plan said beforehand:

- The line habit no longer counts for "a writer making text up on the page". It now says nothing either way.
- The page spelling habit no longer counts for a cipher, or for no message. It now says nothing either way.
- The rows for sheets, paragraph openings and late plant pages already said nothing either way. They stay, and now name this test.
- The copying program did not have the line habit in any book, so that row against copying programs stands.

## What we learn for the next test

A clue about a message has to be something a no-message writer would not produce, even one who knows all the habits. Matching habits is not enough. That is why Round 30 looks for the same two words side by side on pages far apart, which a book with something to say does and a fair no-message text does not.

## Files

- Plan, pass marks and fingerprints: [ROUND29-PLAN.md](ROUND29-PLAN.md)
- Programs: [fakebooks_read.py](src/fakebooks_read.py), [fakebooks_score.py](src/fakebooks_score.py), [fakebooks_proof.py](src/fakebooks_proof.py)
- Raw results: [round29_results.json](results/round29_results.json), [round29_proof.json](results/round29_proof.json)
- 108 answers on made-up books. They are counted apart from the tests on the manuscript, which do not go up.

Thank you to the makers, who shared their work openly: [Quim Quadrada](https://github.com/quimqu/voynich-scribe) (the skribe), [Andrey Markelov](https://doi.org/10.5281/zenodo.25258611) (the copying program) and [Michael A. Greshko](https://github.com/greshko/naibbe-cipher) (the Naibbe cipher).

AI wrote and ran this, and no person has checked it.
