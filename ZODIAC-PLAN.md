Run on 26 December 2026 (27 December UTC): result in [ZODIAC-RESULT.md](ZODIAC-RESULT.md).

# The zodiac-name test: plan, proof on fake pages, and fixed pass marks

Plan written 26 December 2026.

**This is a plan. The test has NOT been run on the manuscript.** Nothing has been searched on the real zodiac pages
yet. The code is written and frozen, and the exact command is given below. This page should be made public first, with a commit time. Then anyone can check later that
the pass marks were not moved after the result was seen.

## The answer

Only six zodiac pages are open, showing five signs. That is enough for a test, but only a narrow one.

Page names such as f70v2 are the manuscript's leaf numbers: leaf 70, back side (v; r is the front), second panel of
a fold-out.

- Open pages: f70v2 (the Fishes), f70v1 and f71r (the Ram, two halves), f71v (the Bull, first half), f73r (the
  Scorpion) and f73v (the Archer).
- Held back, never loaded: the six panels of leaf f72 (f72r1, f72r2, f72r3, f72v3, f72v2, f72v1). They show the
  Bull's second half, the Twins, the Crab, the Lion, the Virgin and the Scales.
- Words available: 160 label words on 135 label lines, plus 442 ring words, so 602 words in all.

We proved the test on fake pages built to the same shape as these six. It works only when a name is on nearly every
page:

| Writing system (family) | Names on all 6 pages | On 3 pages (half) | On 2 pages | On 1 page |
|---|---|---|---|---|
| a. One sign for one letter | 76% to 85% | 1% to 2% | 0% | 0% |
| b. The same, vowels left out | 2% to 3% | 0% | 0% to 1% | 0% |
| c. The same, one group of letters sharing a sign | 88% | 1% to 2% | 0% | 0% |

The two numbers in a cell are for labels only and for labels plus ring text.

It did not give a single false alarm. On 2,800 fake cases with no names in them, it called "a lead" 0 times.

My judgement is that the test is worth running once, for families a and c. It is cheap, the chance test is fair, and
it answers one clear question. It is not worth reading anything into family b. Its power is about 3%, so its 16
runs (8 languages, 2 word sets each) will be reported as "cannot tell" whatever they show. And a "nothing" overall would only rule out the strong
case: a name tied to its sign on every open page.

## What happens next

1. This plan is published (committed) before anything is run on the real zodiac pages.
2. The owner says yes, and only then is the file `results/zodiac_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/zodiac_real.json`. It refuses to run a second time.
4. The result is read with the fixed rules under "The three possible reports". No word is given a meaning, whatever
   happens.
5. Add one row to `TRIED.csv` with the count of 48 tests, as the rules of 26 December ask.

## The frozen command

From the project's top folder:

```
python -I src/zodiac_real.py
```

Or the same thing in eight smaller runs, one language each, in any order. Whichever finishes last writes the result:

```
python -I src/zodiac_real.py --part latin
python -I src/zodiac_real.py --part italian
python -I src/zodiac_real.py --part german
python -I src/zodiac_real.py --part occitan_catalan
python -I src/zodiac_real.py --part french
python -I src/zodiac_real.py --part spanish
python -I src/zodiac_real.py --part hebrew
python -I src/zodiac_real.py --part arabic
```

The script refuses to start in three cases: `results/zodiac_go.txt` does not exist, `results/zodiac_real.json`
already exists, or the planted proof (`results/zodiac_planted.json`) is missing. I checked the first refusal: run
without the go file, it stopped with exit code 1 before loading any page.

The SHA-256 fingerprints (a fingerprint changes if even one character of the file changes) of the code the real run
uses:

| File | SHA-256 |
|---|---|
| `src/zodiac_real.py` | `ce35b903dd9a2662478bd76dbd2b283dfa36040df7260c77bde22d356e595b18` |
| `src/zodiac_core.py` | `6145787b469e4b973d3a04f50b0726632c80818b1c74b76b7ea4ca3d6044dfa9` |
| `src/zodiac_cribs.py` | `4e90b0c6e5fa1bfee5f1ecf5b51c04d6d0c72a333fe632d8ae9b34dc1be36d56` |
| `src/loader.py` | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |

The same fingerprints are in `results/zodiac_plan.json`.

## The idea in plain words

Each zodiac page has a sign in the middle, ringed by small figures, each with a short label, plus rings of text. If
any of those words is a name tied to what the page shows, these are the pages where we know which name to expect.

Names of different signs share many letters ("taurus" and "aries" share a, r and s). So under a simple code, where
each sign of the script always stands for the same letter, the names cannot be fitted page by page with a fresh
code each time. One code must fit every page at once. That shared code is the heart of the test.

The test asks how many of the five signs can be matched with one shared code, and whether that beats chance.

## The crib lists (the names searched for)

These were fixed before any search was run on a real page. They are in `src/zodiac_cribs.py`, and after the spelling
clean-up in `results/zodiac_plan.json`.

For each sign and language there are three kinds of name:

- the sign's own name (at most two spellings);
- the month that the later hand wrote beside that sign: the Ram goes with April, the Bull with May, and so on to the
  Fishes with March (at most two spellings);
- the sign's traditional ruling planet, one spelling. In Ptolemy's scheme Mars rules the Ram and the Scorpion, Venus
  the Bull and the Scales, Mercury the Twins and the Virgin, the Moon the Crab, the Sun the Lion, Jupiter the Archer
  and the Fishes, and Saturn the Goat and the Water-bearer.

The element (fire, earth, air, water) is left out. Each element belongs to three signs, so it would make every list
longer while pointing at no single sign.

Spelling clean-up: lower case, no accents, letters only, and j written as i and v as u (the usual medieval habit).
Names shorter than 4 letters are dropped, because they fit too many words. In family b a name is kept only if its
consonants number at least 3.

The lists for the five open signs, after clean-up (the other seven signs' lists are used only by the wrong-sign
check, and are in the code):

| Language | Fishes | Ram | Bull | Scorpion | Archer |
|---|---|---|---|---|---|
| Latin | pisces, martius, iupiter | aries, aprilis, mars | taurus, maius, uenus | scorpio, scorpius, nouember, mars | sagittarius, arcitenens, december, iupiter |
| Italian | pesci, marzo, gioue | ariete, montone, aprile, marte | toro, maggio, uenere | scorpione, nouembre, marte | sagittario, dicembre, gioue |
| German | fische, uisch, merz, lenzmonat, iupiter | widder, april, ostermonat, mars | stier, meie, uenus | scorpion, wintermonat, mars | schutze, christmonat, iupiter |
| Occitan or Catalan | peisses, peixos, mars, marc, iupiter | aries, moton, abril, mart | taur, taure, maig, uenus | escorpio, escorpi, nouembre, mart | sagitari, decembre, desembre, iupiter |
| French | poissons, mars, iupiter | mouton, belier, auril, mars | taureau, uenus | scorpion, nouembre, mars | sagittaire, decembre, iupiter |
| Spanish | piscis, marzo, iupiter | aries, carnero, abril, marte | tauro, toro, mayo, uenus | escorpion, nouiembre, marte | sagitario, diciembre, iupiter |
| Hebrew (in Latin letters) | dagim, adar, tzedek | taleh, nisan, maadim | shor, iyar, nogah | akrau, heshuan, maadim | keshet, kisleu, tzedek |
| Arabic (in Latin letters) | alhut, adhar, mushtari, almushtari | hamal, alhamal, nisan, mirrikh, almirrikh | thawr, althawr, ayyar, zuhara, alzuhara | aqrab, alaqrab, tishrin, mirrikh, almirrikh | qaws, alqaws, kanun, mushtari, almushtari |

That is 2 to 5 names a sign, mostly 3 or 4. Some short forms were dropped by the 4-letter rule, such as French "mai"
and "tor", Arabic "hut" and Latin "sol".

Where the names come from, and how sure they are:

- Latin, Italian, French, Spanish, German, Occitan and Catalan names were written from general knowledge of the
  standard medieval and modern forms. No list was downloaded. Spellings varied a great deal in the 1400s, and the
  test only finds the spellings on the list.
- The later hand's month names on the open pages are reported as "mars", "abril", "abril", "may", "novembre" and
  "decembre" (see voynich.nu's page on quire 11, under "Sources and credit"). That gives the sign-to-month pairing
  used for all languages. I took these from memory of published descriptions, not from the typed text, so I'm not
  sure of every letter. Only the pairing (which month goes with which sign) is used.
- Hebrew and Arabic names are in Latin letters, written from general knowledge with no list on disk. A scribe writing
  in Hebrew or Arabic would not have used these Latin-letter spellings. The test only asks whether a code over these
  spellings fits. The Hebrew months follow the traditional sign pairing (Nisan with the Ram, through Adar with the
  Fishes). The Arabic months are the Syriac month names used in Arabic, paired by the later hand's months. "Tishrin"
  and "kanun" each stand for two months, so they appear under two signs.
- The ruling planets follow Ptolemy's Tetrabiblos, book 1, as commonly given.

## The three writing systems (families)

| Family | What the code allows |
|---|---|
| a | Each sign of the script always stands for the same letter, on every page, and no two signs stand for the same letter |
| b | The same, but vowels (a, e, i, o, u, y) are not written: a name is matched by its consonants only. Here j and v count as consonants |
| c | The same as a, but one group of letters may share one sign. The search may pick any one of eight fixed groups: i and y; e and i; o and u; c, k and q; s and z; b and p; d and t; m and n |

Two sets of words are tried on each page (the "units"):

- labels: every label word, plus each label line of two or more words joined into one word;
- all: the labels as above, plus every ring word.

Eight languages × 3 families × 2 units = 48 counted runs. That is the whole test count on the real book.

## How a match is scored

A word matches a name if it has exactly the same pattern of repeats: the same length, with repeated signs in the same
places as the name's repeated letters. For example, a four-sign word whose 2nd and 4th signs are the same fits
"mama". Each match fixes part of a code (this sign is that letter).

Two matches agree if no sign gets two letters and no letter gets two signs.

The score is for the best set of matches that all agree, with at most one match for each sign:

- 1,000 points for each of the five signs matched, plus 1 point for each letter the match fixes;
- 100 more points if the second Ram page also matches (it may use the same name as the first Ram page);
- each name may be used once only. Without this rule, one common four-sign word could fit "mars" on both Ram pages and
  the Scorpion page for free, because Mars rules both signs.

So the score is mostly "how many of the five signs fit one shared code". The extra points only break ties.

## The chance test (the null)

The main test moves words between the six pages and redoes the whole search each time, 4,000 times. A word only
swaps with another word of the same length (lengths of 8 signs or more count as one length, and 1 counts with 2).
Labels swap only with labels, and ring words only with ring words. Each page keeps its number of labels and its exact
mix of length groups. The chance value (p) is (1 + shuffles scoring at least the real score) ÷ (1 + 4,000).

The check moves the names instead. Each open sign is given a wrong sign's whole list, never its own or its planet
twin (the sign with the same ruling planet), 1,000 times. This check must also give p at most 0.05.

Why the main test moves words and not names: that is a change I made while building the plan, on fake pages only. At
first the main test gave pages the wrong signs. On 300 to 500 fake cases with no names it gave p at or below 0.01
about 2.0% to 2.7% of the time, where a fair test gives 1%. The cause is that the five true signs' lists happen to be
richer than the seven absent signs' lists. For example, the Lion keeps only one Latin name of 4 or more letters
("augustus"). Moving words keeps the true lists fixed, so that problem goes away. It came out fair or a little
cautious: in every fake no-name set, p at or below 0.05 came up 0.3% to 4% of the time.

## The fixed pass marks

- Holm correction across all 48 runs on the main test's p, with an overall false-alarm limit of 0.05. The Holm method
  sorts the p values from smallest up. The smallest must be at most 0.05 ÷ 48 = 0.00104, the next at most 0.05 ÷ 47,
  and so on, stopping at the first that fails.
- The check (wrong signs) must give p at most 0.05 in the same run.
- The best code must fit at least 3 of the 5 signs.
- The planted proof for that run's family and unit must show power of at least 0.6 with names on all pages. The
  false-alarm rate across all fake no-name cases must also be at most 0.1 ÷ 48 = 0.0021 a run. That rate was met (0
  of 2,800). The power was met by families a and c, not by family b.
- Shuffles: 4,000 (main) and 1,000 (check) each run. Seed 20261227.

## The three possible reports

The result is one of three words, "lead", "cannot tell" or "nothing", with numbers. No reading of any word is
allowed in any case.

"Lead": at least one run meets every mark above. It would mean that one shared code fits the expected names on at
least 3 of the 5 signs more often than chance gives. It would **not** mean that anything has been read. It would be
a statistical match, to be checked by a separate plan, written and published in advance, on other pages. The real run
does not write down the code or the matched words, only counts and page names.

"Cannot tell": no lead, and either some run passes the Holm mark but fails another rule, or no run could have seen a
name (no run from a family and unit with enough planted power). Family b's 16 runs always count as unable to see a
name, so family b on its own can only ever give "cannot tell".

"Nothing": no run passes and the runs that could see a name were done.

## What a "nothing" would and would not mean

It would rule out only this: a name for each sign (its name, month or planet, in one of the eight languages as
spelled on the lists) on nearly every open zodiac page, written in a simple one-sign-for-one-letter code, possibly
with one group of letters sharing a sign.

It would not rule out:

- names on only some pages (the proof finds almost nothing below 6 of 6);
- a code that leaves vowels out, or any code that is not a letter-for-sign swap (a code where a letter becomes a
  group of signs, a word code, a code book);
- other spellings or other languages;
- labels that are something else: numbers, star names, degree marks, women's names, or not names at all.

## What a "lead" would and would not mean

It would mean that the pairing of names and pages beats chance under one shared code, on at least 3 of 5 signs. It
would not tell us what any other word means, and it would not show that the rest of the book uses the same code. It
would need checking on other pages, by its own plan. The held-back f72 panels would be the natural place, but they can
be opened only once, with the owner's yes.

## The planted proof

The fake pages copy only the shape of the six open pages: how many label lines, how many words on each, the length of
every word, and the ring words' lengths. I loaded the open zodiac pages only to count these. No word or sign on them
was printed or used, and no search was run on them (`src/zodiac_structure.py`, `results/zodiac_structure.json`).

The words on the fake pages are real plain text, picked to match each length. The main proof uses Latin (Felix Fabri's
pilgrim journal), with checks in Italian (Matteo Villani's chronicle) and German (the deciphered German text of the
Copiale cipher). The text is put into code under the family being tested, with a fresh random code each time.

On the chosen number of pages, one label (picked at random) is replaced by that page's own sign name, in one of its
listed spellings.

Copying errors are added at the rate at which the project's two typed copies of the manuscript disagree, measured on
open pages that are not zodiac pages (`src/zodiac_noise.py`):

- 1.3% of signs changed;
- 3.9% of words with a sign added or lost.

Altogether, 8.7% of words differ between the two copies. That is a generous guess at the error in one copy.

A fake case counts as "a lead" by the full rule, made a little cheaper to run:

- at least 3 signs matched;
- not one of 1,000 word shuffles reaches the planted score, so p = 1/1,001, under the first Holm step of 0.00104;
- at most 9 of 200 wrong-sign shuffles reach it.

This is the strictest Holm step, so the power shown is a floor if only the right language's runs carry a signal.

### Power: names in the labels, Latin, 100 fake cases in each cell

| Family and unit | 6 of 6 pages | 3 of 6 | 2 of 6 | 1 of 6 |
|---|---|---|---|---|
| a, labels | 76% | 2% | 0% | 0% |
| a, labels + ring | 85% | 1% | 0% | 0% |
| b, labels | 3% | 0% | 0% | 0% |
| b, labels + ring | 2% | 0% | 0% | 1% |
| c, labels | 88% | 2% | 0% | 0% |
| c, labels + ring | 88% | 1% | 0% | 0% |

The request was for names on "a quarter of the pages". With six pages, the nearest are 2 pages (a third) and 1 page (a sixth). Both
give 0% to 1%.

Why the cases with names on all pages fail, family a, labels: 21 of 100 because one word shuffle tied the planted
score, and 3 because fewer than 3 signs matched (copying errors broke the name). Family b fails because its consonant
skeletons are too short: "aries" becomes "rs" and is dropped, and three-letter skeletons such as "trs" fit too many
words. In 96 of 100 cases a word shuffle tied the score.

### Other planted cases (names on all 6 pages unless stated, 100 cases each)

| Case | Called a lead |
|---|---|
| Name in the ring text, searched in labels only | 0% |
| Name in the ring text, searched in labels + ring | 76% |
| Fake words taken from real labels on other (non-zodiac) open pages, labels | 80% |
| The same, labels + ring | 83% |
| The same, names on 3 of 6 pages | 0% to 1% |
| Italian text and lists, family a, labels | 70% |
| Italian, family c, labels | 85% |
| German text and lists, family a, labels | 89% |
| German, family c, labels | 86% |

So the test behaves about the same with Voynich-like fake words and in other languages.

### False alarms (no names anywhere)

| Fake no-name set | Cases | Called a lead | Main test p at or below 0.05 (200 shuffles) | Check p at or below 0.05 |
|---|---|---|---|---|
| Latin, family a, labels | 300 | 0 | 0.3% | 0.3% |
| Latin, family a, labels + ring | 300 | 0 | 3.0% | 4.7% |
| Latin, family b, labels | 300 | 0 | 1.7% | 15.7% |
| Latin, family b, labels + ring | 300 | 0 | 2.0% | 6.3% |
| Latin, family c, labels | 300 | 0 | 1.3% | 0.7% |
| Latin, family c, labels + ring | 300 | 0 | 3.0% | 3.7% |
| Voynich-like words, family a, labels | 300 | 0 | 4.0% | 3.7% |
| Voynich-like words, family a, labels + ring | 300 | 0 | 1.0% | 3.0% |
| Italian, family a, labels | 200 | 0 | 2.5% | 10% |
| German, family a, labels | 200 | 0 | 3.0% | 18% |

Total: 0 false alarms in 2,800 cases. A fair test would put about 5% of p values at or below 0.05. The main test
stays at or under that everywhere. The wrong-sign check runs high in some sets (up to 18%), which is why it is only a
check and not the main test.

## Caveats

- Six open pages showing five signs is very little. The test can only see names on nearly every page. A third or
  fewer of the pages gives essentially no power.
- The fake pages are built from plain text and from labels on other pages. Real zodiac labels may repeat words or
  patterns in ways the fakes do not, which could change both power and false alarms. The main test keeps each real
  page's own word lengths, which guards against the most obvious case, but I'm not sure it guards against all.
- The power above is for Latin, Italian and German, the languages with plain text on disk. For the other five
  languages the same machinery runs, but its power was not measured.
- Most names come from general knowledge. A missing or wrong spelling lowers power. The month pairing rests on
  published descriptions of the later hand, which I did not re-check against the images.
- The test was changed twice on fake data before freezing: the score now counts signs, not pages, and uses each name
  once; and the main and check nulls swapped roles (both explained above). Both changes were made before any search
  on a real page.
- The label-line joining, the 4-letter minimum, the length classes and the eight letter groups were my choices. Other
  reasonable choices would give a slightly different test.
- The Ram's two pages count as one sign. The Bull's second half (f72r1) is held back, so the Bull has one page.
- The check gives each open sign the list of another sign, drawn from all twelve (never its own or its planet twin),
  so an open sign can be given another open sign's list. The Lion's list is nearly empty after the 4-letter rule.
- Earlier work used these same open zodiac pages for the day-count tests (`CYCLES.md`). They are open, not fresh.
- No test has been run on the real pages here. The test count on the real book for this plan is 0 so far, and 48
  when the run is done.

## Files

- Plan, frozen settings and fingerprints: `results/zodiac_plan.json` (written by `src/zodiac_plan.py`).
- Code: `src/zodiac_cribs.py` (crib lists), `src/zodiac_core.py` (search, score, nulls), `src/zodiac_real.py` (the
  one real run), `src/zodiac_plant.py` (fake pages and the proof), `src/zodiac_planted_summary.py`,
  `src/zodiac_structure.py` (counts and lengths only), `src/zodiac_noise.py` (copy disagreement rate).
- Planted proof: `results/zodiac_planted.json` (summary) and 44 `results/zodiac_planted_*.json` part files (every
  case).
- Shape and noise: `results/zodiac_structure.json`, `results/zodiac_noise.json`.

## Corrections made before publishing

A check of this plan against its code and result files, before it was published on 26 December 2026, corrected
three statements in this page. The code, the pass marks and the result files did not change.

- The no-name fake cases add up to 2,800, not 2,600 (the table always summed to 2,800).
- Family b has 16 counted runs (8 languages, 2 word sets), not 6.
- The wrong-sign check draws from all twelve signs, not only the seven with no open page.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Second typed copy (for the error rate): Takahashi's transliteration, as kept on voynich.nu,
  https://www.voynich.nu/data/IT2a-n.txt .
- Zodiac pages, signs and the later hand's month names: René Zandbergen's description of quire 11,
  https://www.voynich.nu/q11/index.html .
- Ruling planets: Ptolemy, Tetrabiblos, book 1 (the traditional scheme, from general knowledge).
- Latin fake text: Felix Fabri's pilgrim journal, volume 1, Project Gutenberg, https://www.gutenberg.org/ebooks/58528
  (public domain in the USA).
- Italian fake text: Matteo Villani's chronicle, volume 1, Project Gutenberg, https://www.gutenberg.org/ebooks/69898
  (public domain in the USA).
- German fake text: the Copiale cipher's deciphered German text, from the researchers' project page,
  https://www.su.se/english/research/research-catalogue/research-projects/d/decipherment-of-historical-manuscripts/the-copiale-cipher
  (as recorded in `data/copiale/README.md`).
- The test's discipline (plan first, planted proof, frozen command, refusal to run twice) follows the project's
  plant-name test, `CRIB-PLAN.md`, and the rules of 26 December in `TESTS-LEDGER.md`.

AI wrote and ran this, and no person has checked it.
