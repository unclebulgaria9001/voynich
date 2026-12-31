# Round 66 plan: are the lists of single signs part of a key?

Status: published
Plan id: ROUND66
Seed: 20261266

*Written 30 December 2026. AI wrote this. No person has checked it.*

## The question

A few pages of the manuscript carry signs that stand alone, in a ring or down the margin. They look like they could belong to a key (a table that says which sign means which letter). Do they?

| Page | What is there |
|---|---|
| 57v | A ring of 17 signs, written four times round |
| 49v | A margin column of 26 signs, one before each line |
| 66r | A margin column of 33 signs, one before nearly every line |
| 76r | 9 signs beside the first paragraph |
| 69r | 6 signs round the star in the middle |
| 1r | Faded columns of ordinary letters with manuscript signs between them, probably added in the 1600s |

## What we had seen before writing this

We had already looked at all these signs. So a pattern spotted by eye does not count as a test. That covers:

- the five-sign run that comes three times on 49v;
- the two rare signs that stand side by side on both 57v and 66r;
- "o, then r, then y" on 49v, 57v and 69r.

**One slip.** Test 4 needs only the signs and no other text. A rehearsal of the real run, on a made-up book, left the true signs in by mistake. So test 4 has in effect been run once, and its answer was seen: "nothing". The program and its marks had been fixed before that and were not changed after it. The real run will give the same answer again. The other tests were not touched, because they need the manuscript's text and the rehearsal had none.

## The five tests

**How chance is measured.** Each test gives a score. We then shuffle the signs up to 2,999 times and score each shuffle in the same way, with the same number of tries. The mark is: **at most 1 shuffle in 1,000 does as well.** There are 16 counted tests, so the risk of any false lead in the whole round is about 1 in 60.

### 1. Is the sequence an alphabet in order? (4 counted tests)

We lay the signs on a medieval alphabet of 23 letters, in their order. We try both directions and every starting point, and letters may be skipped. Skipping covers shorter alphabets too. The best table is chosen on two thirds of the pages.

- Tried on: 57v, 49v and 66r, where every sign in the text may stand for a letter. Also 66r where only the first sign of each word counts.
- **Second mark:** on the third of the pages set aside, the letters must score above -0.02 bits a letter. (A bit is a unit of information. Nought means "no better than the same letters in any order".)

**What such a table can reach.** Only 8 or 9 of the listed signs are common in ordinary text. The rest hardly occur there. So a table of single signs can say 8 or 9 letters at most, and most of the Latin is lost.

It says nothing about the tables our main key search looks for, where a whole middle and ending of a word stands for a letter. A list of single signs cannot give the order of those.

**The key search's own judge cannot be used as a mark here.** It expects whole Latin. On made-up pages it turned down every true table, because so many letters are missing. We still print its score. The mark uses a second score that allows for the missing letters. It is built from the same Latin.

### 2. Is the margin sign the setting for its line? (6 counted tests)

If each sign names an alphabet, lines with the same sign should share habits. We compare signs, first signs and whole words, on 49v (26 lines) and 66r (31 lines).

### 3. Is the margin sign taken from its line? (2 counted tests)

We try 23 rules on each page: the first sign of the line, the last, the commonest, the rarest, the number of words, the count of one sign, and so on. The best of the 23 is compared with the best of 23 in each shuffle.

### 4. Do the sequences share one order? (1 counted test)

For nine pairs of sequences we count how often two shared signs come in the same order. Rings may start anywhere and run either way. The shuffles keep each sequence's own signs, so common signs get no credit for being common.

- Left out: 49v with 57v, because a [Czech project](https://voynich.rfox.eu/site/d/docs/pozorovani/cisla.html) has published that answer. Nearly half of all orders did as well.
- Left out: 1r. It was compared with 49v, 57v and 66r by others, who saw no match.

### 5. Do the letters on 1r work as a key? (3 counted tests)

The pairs come from Lisa Fagin Davis, [Multispectral Imaging and the Voynich Manuscript](https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/) (2024). We read them off the picture of her table.

- Two columns of letters: the second is one letter further on. We try both.
- One sign has two possible readings. We try both.
- Signs she marks as unseen, and two rare signs found nowhere else, are left out. So is the sign beside "d", which she doubts.
- We read every sign, the first sign of each word, or the last sign of each word.
- The same second mark as in test 1.

She has already said that the pairs give nonsense. We know of no published measurement of that.

## Dropped before the proof, and why

- **76r and 69r as an alphabet.** Too few signs. The six signs on 69r can stand in only 60 different ring orders. Chance alone is then at least 1 in 60, whatever we find.
- **57v and 49v by first sign, and all of them by last sign or middle sign.** Only 3 to 7 of the listed signs are common in those places. Fewer than 8 signs give too few different orders to reach the mark.
- **Margin signs that work half the time.** Tests 1 and 5 cannot see a table when half the signs carry no letter.

## The proof on made-up pages

All marks were fixed first. The proof then used 36 fresh made-up books: no message in them, a third of them with the order of neighbouring word parts kept. We planted an effect in some and left the others alone. In every book 3 signs in 100 were misread, in the text and in the sequences.

**Planted cases found, at full strength**

| Test | Case | Found | Can it say "nothing"? |
|---|---|---|---|
| 1 | 57v, every sign | 6 of 12 | No |
| 1 | 49v, every sign | 2 of 12 | No |
| 1 | 66r, every sign | 6 of 12 | No |
| 1 | 66r, first sign | 9 of 12 | No |
| 2 | 49v, each line has its own alphabet for signs | 36 of 36 | Yes |
| 2 | 66r, the same | 36 of 36 | Yes |
| 2 | 49v, each line has its own list of words for letters | 36 of 36 | Yes |
| 2 | 66r, the same | 36 of 36 | Yes |
| 3 | 49v, four rules that give a sign | 134 of 144 | Yes, for such rules |
| 3 | 66r, the same | 135 of 144 | Yes, for such rules |
| 4 | All sequences follow one order | 36 of 36 | Yes |
| 5 | 1r, every sign | 11 of 12 | Yes |
| 5 | 1r, first sign | 11 of 12 | Yes |
| 5 | 1r, last sign | 8 of 12 | No |

For test 2 the table shows the best of the three things compared: signs for the first kind, whole words for the second.

**Weaker effects**

- Tests 1 and 5, half of the signs carry no letter: 0 of 48 and 0 of 36 found.
- Test 2, only half of the words in a line follow its alphabet: 22 of 36 (49v) and 26 of 36 (66r) by signs. With word lists, 30 and 34 of 36 by whole words. At a quarter: 2 and 4 of 36.
- Test 3, the rule is right in 7 lines of 10: 115 of 144 (49v) and 127 of 144 (66r).
- Test 3, rules that give a number, right in every line: words in the line 32 and 35 of 36, "how many o" 11 and 31 of 36.
- Test 4, a quarter of the signs moved: 17 of 36. Half moved: 3 of 36.

**False alarms: 1 in 1,248 tests** on cases with nothing to find. At this mark we expect about one.

| Test | Tests on empty cases | False alarms |
|---|---|---|
| 1 | 240 | 0 |
| 2 | 648 | 1 |
| 3 | 216 | 0 |
| 4 | 36 | 0 |
| 5 | 108 | 0 |

The empty cases were the true sequences beside made-up text, shuffled sequences, a text with a table in another order, list markers that mean nothing, and short cycles with slips.

**What this tells us.** Tests 2 to 5 can give an answer. Test 1 is weak: it can give a lead, but never a "nothing". On 49v it finds only 2 planted cases in 12, so expect "cannot tell" there. Even when the search found the right table, too many shuffled orders did almost as well.

## The verdict, fixed now

- **Lead:** the chance mark is met, and in tests 1 and 5 the second mark too.
- **Nothing:** no lead, and the same test found at least 8 in 10 of the planted cases at full strength.
- **Cannot tell:** everything else. A page that does not have the number of lines we expect (26 on 49v, 32 on 66r) is also "cannot tell".

A lead is not a reading. It would first be repeated on the second typed copy, under its own plan. We give no word a meaning and keep no letters that come out.

## What a "nothing" would not cover

- A key where the listed signs stand for something other than letters, such as days or parts of a wheel.
- A margin sign that changes only some of the words in its line.
- A rule that turns a number into a sign. Test 3 finds some of these and misses others.
- Any language other than Latin.
- Signs that we or the typists misread in more than about 3 places in 100.

## What others have done

- The [Czech project](https://voynich.rfox.eu/site/d/docs/pozorovani/cisla.html) typed out these sequences, tested the order of 49v against 57v, and shuffled the 49v column. A six-sign run coming back never happened in 2,000 shuffles. On 66r it found repeats no longer than chance gives.
- The same project treats 57v as a [cipher wheel](https://voynich.rfox.eu/site/d/remotefox/remotefox_f57v_cipher_machine.html) and the 66r column as its settings. It reports no reading.
- We found no published test of the ring or the columns as an alphabet order with shuffled orders beside it. We may have missed one.

## The real run

    python -X utf8 -I src/round66_keypages.py --real

It runs once, in a few minutes. It refuses to start unless this plan is published with the lines and fingerprints below, and unless the proof was made with the same program.

The text is the main typed copy (Zandbergen-Landini), all pages, paragraph lines only, read through `src/book.py`. The first word of each paragraph is skipped in tests 1 and 5. The signs of the sequences are written in the program.

Fingerprints (a changed file gives a different one):

- this program: `795178f53e5332dae07766ecb49d0f0c6334d6eb836ec00aed9c5f41abd4976c`
- the judge: `a5cb2a141d8c6accafa8e708fabaa9836fbd6fefc7dc2ae201a94a910f6e18a4`
- the Latin model: `284a7e76c7b7a808675bdfaa81f0888575d9249bcc95362a029a636cd2b8a7e1`
