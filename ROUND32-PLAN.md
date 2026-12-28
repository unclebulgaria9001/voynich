# Round 32: does a real cipher have the line habit too?

Status: published
Plan id: ROUND32

*Written 28 December 2026, before any of these cipher books was scored. The program will not start before this page is
published.*

## The question

In the Voynich manuscript, a line tends not to start with the same sign as the line above it.
[Round 29](ROUND29-RESULT.md) found this "line habit" in a made-up book with no message.

Now we ask it of ciphers (secret writing that can be read back). Does a cipher that starts again on every line have the
habit as well?

This test reads no page of the manuscript. No word is given a meaning.

## The books

Every kind has 5 books, one for each of 5 plain texts: three in Latin (a travel book of 1484, Pliny on plants, Celsus on
medicine) and two in Italian (a chronicle of the 1350s, Mattioli on plants, 1568). That makes 40 books.

All these ciphers use the word tables of the [Naibbe cipher by Michael A. Greshko](https://github.com/greshko/naibbe-cipher).
Each word of the cipher stands for one or two letters.

| Name in our files | What it is | Lowest and highest share of letters read back |
|---|---|---|
| `lexxx_reset` | [Lexxx-Pro's cipher](https://github.com/Lexxx-Pro/voynich-boundary-analysis). The last sign of a word points to the tables for the next word. Each line starts again. | 98.9% to 99.1% |
| `lexxx_noreset` | The same, but it carries on over the line break | 98.8% to 99.1% |
| `coforfe_reset` | [coforfe's cipher](https://github.com/coforfe/voynich-decipherment-tests). The key starts again on each line. Nearly half of the words are filler, copied from words already written. | **67.1% to 75.0%** |
| `coforfe_noreset` | The same, with no new start | **70.4% to 78.9%** |
| `coforfe_nofill_reset` | The same cipher without filler and without shortened line ends | 99.5% to 99.8% |
| `coforfe_nofill_noreset` | The same, with no new start | 99.6% to 99.8% |
| `naibbe_ordinary` | The ordinary Naibbe cipher, with tables drawn from playing cards. It has no rule for lines. | 99.1% to 99.3% |
| `coforfe_rule` | Our extra: `coforfe_nofill_reset` plus the maker's own later rule, used half the time. If a line would start like the line above, a filler word goes in front. | 99.4% to 99.7% |

## Which ones count as a cipher

A book counts as a cipher if at least 95 of 100 letters come back from the text and the key alone. The bar was set before
any book was read back.

**coforfe's cipher with filler does not pass.** Our reader cannot tell a filler word from a real one. If it is told which
words are filler, 99% comes back. So the filler does the damage, not the key. A cleverer reader might do better. These
books are scored and shown, but they do not count for the verdict.

Our first reader had a mistake: it allowed readings that the cipher's own rules forbid, and it read the ordinary Naibbe
books at only 89%. We mended the reader. The books and the bar did not change.

## Lines, paragraphs and settings

- Each cipher breaks its own lines. Lexxx-Pro's program picks 7 to 11 words at random. coforfe's program picks from the
  line lengths of a real text, so we gave it the lengths of the Currier B lines from the empty page shape. It
  saw no manuscript words.
- No cipher here knows paragraphs. Finished lines are dealt out whole, in order, over the real paragraphs. This matters,
  because the line check looks only inside paragraphs.
- Lexxx-Pro's program stops at 23,500 words, so its books fill about two thirds of the lines.
- coforfe's settings are the ones the maker's own search put first. The program is otherwise unchanged.
- To switch the new start off, one line of Lexxx-Pro's program and one step of coforfe's were changed.

## Had the makers seen the habit?

- **Lexxx-Pro**: we found no rule for the line above and no mention of it. The program does give the first word of a
  line a push towards some signs, because the real book has them there. That push does not look at the line above.
- **coforfe, the cipher itself**: no rule to avoid the sign above. It has a rule that pulls the other way: a filler word at
  the start of a line often copies the first word of the line above. The maker later found the habit in the real book and
  reported that **this cipher does the opposite** of the book (test 50 in that report). So we already know what
  to expect from `coforfe_reset`.
- **coforfe, the added rule** (`coforfe_rule`): built in on purpose, after the maker had seen the habit. The maker reports that this
  version moves the cipher the right way. We chose "half the time" because the real book avoids about half of the
  repeats. We expect it to pass. It shows what a rule can do, and it does not decide the verdict.

## The questions and the pass rules

**The line habit, all 40 books.** The rule is the one from Round 29, unchanged. A book passes ("shown") if its value is
between 0.3523 and 0.7533. The real book has 0.55, and 1 means no habit. If it misses that range, it is "there" when the
chance test gives 0.05 or less and the value is 0.79 or less. Otherwise it is "not there". All pages the book fills
are used.

**Page spelling, only the 10 books with filler.** Those writers copy from their last 50 words, so nearby words can grow
alike, and the question is fair. A book passes between 19.18 and 23.10, as in Round 29. The other ciphers look back one
word at most, so a page means nothing to them. These books cannot be read back, so this result is only described.

**Folded sheets are not asked.** No program here knows about sheets.

**The link between neighbouring words, no pass rule.** We report how strongly the last sign of a word goes with the first
sign of the next, inside a line and over the line break. In bits (a unit of information), 0 means no link.

## The verdict, and what each outcome would mean

Three kinds decide: `lexxx_reset`, `coforfe_nofill_reset` and, if it could be read back, `coforfe_reset`. A kind has the
habit when at least 4 of its 5 books are "shown".

- **nothing**: one of these ciphers has the habit. Then the habit fits a cipher as well as it fits a book with no message.
  It cannot tell them apart.
- **cannot tell**: none of them has it. That counts only against those ciphers as they are built, not against
  ciphers in general.
- **lead** cannot come out. A few ciphers without the habit cannot show that no cipher has it.

Other outcomes, said beforehand:

- A cipher has the habit with its new start on, but not with it off: the new start makes the habit.
- It has the habit both ways: the new start is not the cause.
- Only `coforfe_rule` has it: a cipher writer can have the habit if they follow a rule for it. That is the same kind of
  pass the no-message program had in Round 29. The verdict stays "cannot tell", and both facts are reported side by side.

## What the answer would change in `model/evidence.csv`

- **nothing**: the rows for the line habit (F17) already say "nothing either way". They stay, and the reason names this
  test.
- **cannot tell**: no row about ciphers in general changes. A note is added for that cipher only: Lexxx-Pro's
  (`CI.VRB.LR`) or coforfe's (`CI.KEY.LN.CP`).

## The proof on known books

The numbers are in `results/round32_proof.json`.

- Four books from Round 29 gave their recorded values again, for the line habit and for page spelling.
- A Latin book cut into its own lines of 7 to 11 words has no habit: 0.96 to 1.11 in 5 books, all "not there".
- With the habit planted by us at half strength, all 5 books were "shown" (0.56 to 0.68). With every repeat removed the
  value is 0, which is "there": too strong for the pass range.
- Our line maker with every word shuffled: 1.01, "not there". Its link between words fell from 0.20 to 0.
- The cipher books are locked, and the lock held.

## Limits

- All these ciphers use one set of tables, made to look like the manuscript.
- The paragraphs are ours, not the ciphers'.
- The 5 books of a kind differ in text and in random numbers, but the kinds share the same 5 texts.
- The reading-back score for Lexxx-Pro's books compares with the stretch of plain text that fits best, because the program
  does not say where it stopped. This could flatter it by a small fraction of 1%.

## Counting the tests

The run gives 50 answers: 40 for the line habit and 10 for page spelling. They are tests on made-up books, counted
apart from the tests on the manuscript, which do not go up.

## Fingerprints (SHA-256)

A fingerprint is a code worked out from a file. It changes if the file changes.

| File | Fingerprint |
|---|---|
| `src/round32_make.py` | `7a701ca45ceea61a9c06f0ef0332d8f2e079418d245850e31c4145442cafa990` |
| `src/round32_score.py` | `7990c0aba5d06eaaceda764a159517d546aa57c7b69cc5788d567ab24965e506` |
| `data/outside/fakebooks32/list.json` | `f97ea7b4e5045d7851b2ace30bf0cf807084e1a72632926e7f184a1c8bce04d3` |
| `results/round32_proof.json` | `5556db17917d42333001b358731f81f50788ddff82d8c5826721a54be2948dac` |
| `src/fakebooks_score.py` | `ae251341979f9f8d95fc7b2520a7dec5fc36f99ef0dcb6bcb6f4d6afc5712a9e` |
| `src/fakebooks_read.py` | `4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475` |
| `data/outside/naibbe/naibbe_tables.csv` | `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec` |
| `data/outside/lexxxpro/x/scripts/stage14_line_reset_and_2layer.py` | `71e791d641bab11f62fe94125f07d8138429669ac8676fd1633676960d689daa` |
| `data/outside/coforfe/x/analisis/escriba_cifrador.py` | `ef1dbc32eed9aaf32c8942d38f1e2c0a1c9515159f9315ecba36844e8fc4a981` |
| `data/outside/coforfe/x/analisis/prueba_clave_por_linea.py` | `46614edff18c116d2a9dc9f3fdd7ad61cb9b9831c3c2bb4131ca61370fb6878d` |
| `data/outside/coforfe/x/analisis/prueba_alternancia_iniciales.py` | `39477c2daa6cb21ceb2a57b53b91d5e7b30509a7951c546a6795236f969a9f40` |
| `data/outside/coforfe/x/resultados/prueba_busqueda_comprobacion.csv` | `b0f3581088d58e8b73e9a06f49e20160f3bfe384438042caeed7498c885b7a0e` |
| `data/compare/latin_1484_travel.txt` | `09c42139d06905f29be881906776840d9785edfc851ed1d03aa03628ad3fa306` |
| `data/compare/latin_0077_plants_pliny.txt` | `114f686503487f9ab679ee8f5248ce0ec8d7eb0feaf78d925cc4786276a92ebc` |
| `data/compare/latin_0030_medicine_celsus.txt` | `99e3579787a656d9cead4cb4b9842d66ed87309771a8afafa8df57bb1540b9b9` |
| `data/compare/italian_1350s_chronicle.txt` | `000cabe9f1d51cab0c1a90b2be8b562467378afa926a81567abe62a7aa2007dd` |
| `data/compare/italian_1568_plants_mattioli.txt` | `3f3c5c10ffecae3828531fde6952297caac8c9693f7e35c9b6b9f42a162f25d0` |

`list.json` holds the fingerprint of each of the 40 books, of the reading-back results and of the page shape. The program
checks them all before it starts, and also checks that the Round 29 programs are unchanged.
