# Round 65 plan: one key search on the manuscript

Status: published
Plan id: ROUND65
Seed: 20261265

*Written 31 December 2026, before the run. AI wrote this. No person has checked it. After publishing, nothing is added or changed.*

## The question

Is there one fixed table that turns parts of the manuscript's words into Latin letters, with the other words or parts silent?

## The search

- **Program:** `src/round63_keysearch3.py` and `.rs`, frozen. The run itself: `src/round65_run.py`. Fingerprints are listed under "Fingerprints" at the end.
- **24 readings:** six cuts of the word (middle and ending; front and ending; whole word; ending without its tall signs; front; one or two parts of a word, learned) by two line orders by Latin forward or backward.
- **Tries:** fixed at 100 for each first guess and size, and 60 for the reading that learns one or two parts of a word. No clock. Streams of words too small to judge are skipped.
- **What the search knows about the script:** which signs are tall, which are bench signs, and that one tall sign is read as another. These are public facts about the script. The program file also holds a short list of common endings of the script; none of the 24 readings uses it. No count from the manuscript set any number in the search.
- **Text:** the 199 pages with running text (out of 218 in our page list), main typed copy, paragraph lines only, read through `src/book.py`. Page 49v is not in that list, so it is not searched; its margin is used only as an outside check. Labels are left out: the two typed copies differ there in about 7 signs in 100, more than the search can stand. A page with no known writing style counts as style A. The first word of each paragraph is dropped. The two writing styles are searched apart. The second typed copy is the repeat.
- **Pages set aside:** a third of each style, drawn from the whole book by a published start number and listed under "Set-aside pages" at the end. That is 39 of 118 pages in style A and 27 of 81 in style B. Start number 20261265. Fingerprint 82aafe6c30f81e10e7ab91ca13b2fe7afdfe97e3ef32e73c291d851e67986007.
- **Answer:** in each style, the one reading with the best gain over "all silent" on the searched pages. The set-aside pages play no part in the choice.
- **Thrown out:** the share of words too rare to judge is reported. Over 40 in 100 the answer is "cannot tell". If no key is found, the worst of the six cuts decides. This is strict: in style A it may put "nothing" out of reach. The share for every cut is reported, with the verdict the milder rule would give, marked as not the verdict.

## Controls, with the same readings, tries and choice

| Control | How many | What it is for |
|---|---|---|
| The manuscript's words shuffled inside each line | 20 | Chance, when word order is lost |
| Empty copies that keep neighbours: each word part drawn from the one before it | 20 | Habit from word to word, with no message |
| Latin planted in line-shuffled copies, half of the words | 12 | Could we have seen a message of this size here? |
| The same, a quarter of the words | 12 | The same, smaller |
| The found table with its letters dealt again | 200 | Is it better than any table of the same shape? |

An empty copy is scored by the best of all 24 readings, believed or not. Half of the planted copies use one spelling rule and half the other. A plant counts as found only if the right reading is chosen, it is over the mark, and it is above every empty copy. A copy that fails to run is reported and can only push a verdict towards "cannot tell".

About 15 minutes a copy: 5 to 6 hours on three processes.

## Verdicts, fixed now

**A lead**, all in one style:
1. The set-aside pages score +0.25 or more (see "How the mark was set").
2. That is above all 40 empty copies.
3. It is above all 200 tables dealt again.
4. The second typed copy chooses the same reading and is also over the mark. This checks for the same way of reading, not the same table.

**Nothing:** no lead, the text's own score under the mark, no empty copy over the mark, not too much thrown out, and the planted Latin found in at least 10 of 12 at both sizes.

**Cannot tell:** anything else.

A lead goes next to the outside checks, then to a person. It is not announced as a reading.

## Outside checks for any table

- **The margin columns on 49v and 66r**, by the rule fixed in ROUND67-PLAN.md: at least 8 lines agree, and shuffled columns and dealt-again tables do as well at most 5 times in 1,000. It cannot judge a table with one spelling a letter.
- **Line 3 of 116v, which holds the two words in the book's script:** a count of the parts that speak, for the whole line. A figure only, never a reading.

Neither can raise a verdict.

## What a "nothing" would not cover

**Copying mistakes.** With 0 to 2 wrong signs in 100 the search found 6 of 6 keys; with 3 in 100, 4 of 6; with 5 in 100, none. It was told the right way of reading in that test, so the real search will do no better. The two typed copies differ in about 3 signs in 100 in paragraph lines, and mistakes both copies share cannot be counted. A "nothing" could therefore mean that the typed text holds too many mistakes.

**A thin message.** In books built like keys of about 1400, the search found 40 of 40 keys with half of the words speaking and 21 of 24 with a quarter. In the three misses the key was there and scored over the mark, but the search did not reach it.

**Signs for two or three letters.** The key is found, but only one letter of each is read (73 letters in 100 for the hardest kind tried).

**Not tried or not covered.** Spaces dropped or faked. Clerks' shortened Latin. Other languages. Fewer than a quarter of the words speaking. A table that changes.

## How the mark was set

The first mark was +0.20, from 46 no-message books. In 22 fresh ones none went over. Then a no-message book in the full practice set scored +0.223. It is a scrambled book made with the published Naibbe cipher, and it fooled the reading that learns one or two parts of a word. That is a false alarm, so the first mark failed.

The mark was set again by the same kind of rule, from all 100 no-message books searched so far: +0.25. The highest of them scored +0.223. None of the 137 keys the search found rightly is lost at the new mark. The rule was written after that score was seen, so only the 12 fresh books made afterwards test it. If one of them had gone over, there would have been no run. The search itself was not changed.

**The margin is thin.** None of the 12 went over, but the highest scored +0.228, and two were over the first mark. For the kind that fooled the search, a rough curve says about 1 such book in 100 could still reach +0.25. All of these alarms came from the reading that learns one or two parts of a word. So a score just over +0.25 from that reading is weak on its own, and tests 2 and 3 for a lead matter most there.

## Before the run

1. No fresh empty book over the new mark: passed, 0 of 12. The highest scored +0.228.
2. No-message books in the full practice set: 1 of 18 over the old mark, none over the new one.
3. The full practice set with the final settings: 76 of 78 keys found in 39 books. In one miss the wrong key scored +0.17, under the mark. In the other, every word was read right, but the reading was given another name that tied with it. Two books searched twice gave the same keys. A reading is kept only if it is found in three quarters of its fresh books. (The first draft said 9 of 12. The practice set holds 8 for most readings, so the same share is used. This was written before any of that set had finished.)
4. A check by a second model that nothing about the real text reached the search: done. It found no forbidden read and no way to save a word, a letter or the table. It could not fully clear the sign lists named under "The search", so they are declared there.
5. Freeze. The practice set in step 3 was made of fresh books and searched with the frozen program, so it is the proof.
6. Publish this plan and the marks. Then one run, straight away. The project owner said yes to this on 31 December 2026 ("run as soon as we publish"), so there is no 24-hour wait. NEXT-ROUNDS.md had promised one. If a step above fails, or the plan has to change in a way that matters, the owner is asked again first. A step did fail (the false alarm, under "How the mark was set"). The owner was asked again and said yes to one run if the new mark passes.

It adds two counted tests, one for each style.

## Set-aside pages

**Style A (39 of 118):** f1r f1v f4r f5v f9v f13r f14r f14v f16r f16v f17v f20r f23r f23v f25r f27r f28r f28v f32r f32v f36r f36v f38v f42r f52r f53r f54v f67r2 f68r2 f68v3 f87v f89v2 f90v2 f93v f96r f96v f101r f102r2 f102v1

**Style B (27 of 81):** f31v f34v f40r f41v f46r f46v f55v f75v f76v f78v f79r f82r f82v fRos f86v6 f86v5 f86v3 f94r f95v2 f103v f104r f107r f108v f112v f114r f114v f115v

## Fingerprints

- `src/round65_run.py`: 4d286e9cc40951241446357170dde79b4bc23f79d11a1f4630881e9610a90876
- `src/round63_keysearch3.py`: 892ea48df6c8e53ae4935ee7f7c3ac1983ecca01773e1fa11acf0543eed5f6b3
- `src/round63_keysearch3.rs`: aa3101a66a54d1a010d11a254067c7d4c6420b4bb2469132f9f2ad7cd3b8fb00
- `src/round67_margin.py`: c6faa9eefea82276fde6134dfb5b9755b085c90285a489f1bfd4ae0c2a18fa39
