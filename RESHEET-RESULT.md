# Re-checking earlier results with whole sheets kept together: the result

27 December 2026. The plan is [RESHEET-PLAN.md](RESHEET-PLAN.md), published first. No word is given a meaning, and no
held-back leaf was loaded.

## The answer

Four of the five results survive a fairer chance test. The fifth, about the picture labels, is now only a weak hint.

- In Currier B, the choice of one `e` or two, and of `ch` or `sh`, goes with the section of the book by more than
  pages on one sheet being alike can explain. In Currier A the same is true of `k` or `t`.
- In Currier B, one `e` or two also goes with the scribe by more than that.
- Label words turn up in their own page's text slightly more than chance. This passed, but the plan had already said
  it could at best be "weakened". A closer look after the run makes us trust it less, not more.

These are re-checks on pages we had already seen. They are **not fresh evidence**, and "stands" does not mean "proved".

## The five tests

"Published" is the number we gave before, with a chance test that moved single pages or single label words. "New p" is
how often pure chance does as well when whole sheets (or, for labels, a page's labels as a group) move together.

| Claim | Published | New p | Pass mark | Verdict |
|---|---|---|---|---|
| Currier B, one `e` / two `e`: share of page variation that goes with the section | 46%, p 0.0005 | 0.0010 | 0.0100 | Stands |
| Currier A, `k` / `t`: share that goes with the section | 25%, p 0.0005 | 0.0033 | 0.0125 | Stands |
| Currier B, one `e` / two `e`: share that goes with the scribe | 41%, p 0.0005 | 0.0044 | 0.0167 | Stands |
| Currier B, `ch` / `sh`: share that goes with the section | 37%, p 0.0005 | 0.0076 | 0.0250 | Stands |
| Label words are in their own page's text more than in other texts of the section | 1.11 times, p 0.0005 | 0.0285 | 0.0500 | Weakened |

The pass marks follow the Holm rule (a stricter mark when several tests are run). The smallest p meets the strictest
mark, the next a slightly easier one, and so on. All five pass.

The new p values are 2 to 57 times larger than the published ones. The old tests made chance look tidier than it is.

The four shares are the same as before, because only the chance test changed. The label number did change: it is now
the extra share of label words found, 0.068, against 0.042 when labels are moved. That is about 2.5 more label words in
every 100.

## What each verdict changes

- Section, one `e` / two `e` and `ch` / `sh`: we keep 46% and 37% and add "also with whole sheets kept together".
- Section, Currier A: the 25% stays in [CURRIER-A.md](CURRIER-A.md).
- Scribe: we keep 41%, with the note that scribe and gathering (sheets sewn together) cannot be told apart.
- Labels: "on their own page" becomes "on their own page or sheet", and we call it a weak hint.

Some sentences change whatever this run said, because the plan fixed those parts at "cannot tell":

- section shares for `-ain` / `-aiin` (32%) and `k` / `t` (22%) in Currier B, so "a fifth to nearly a half" goes;
- the scribe share for `ch` / `sh` (19%);
- "inside one scribe's work the settings change between sections" ([HANDS2.md](HANDS2.md)), except for scribe 1's
  `k` / `t`, which the Currier A test covers;
- guessing a page's section from its habits.

"Cannot tell" does not mean those are wrong. It means these pages cannot settle them.

## The recount

A second program was written from scratch, without the run's own test code, with a different random seed and 100,000
shuffles in place of 10,000. It reuses the page loader and the rule that picks out each spelling choice, so a mistake
in those two would not show.

| Test | Number, run | Number, recount | p, run | p, recount |
|---|---|---|---|---|
| Section, B, one `e` / two `e` | 0.4639 | 0.4639 | 0.0010 | 0.0010 |
| Section, A, `k` / `t` | 0.2459 | 0.2459 | 0.0033 | 0.0035 |
| Scribe, B, one `e` / two `e` | 0.4121 | 0.4121 | 0.0044 | 0.0036 |
| Section, B, `ch` / `sh` | 0.3669 | 0.3669 | 0.0076 | 0.0063 |
| Labels | 0.0680 | 0.0680 | 0.0285 | 0.0303 |

All five numbers agree, and every Holm step and verdict comes out the same. The recount is a check, not a new test.

## The label puzzle

The run also described where label words are found, without a chance test. One figure looked wrong:

| Where we look | Label words | Extra share found |
|---|---|---|
| Their own page | 799 | 0.068 |
| Other pages of the same sheet | 736 | 0.019 |
| Other sheets of the same section | 492 | 0.064 |

If labels were truly tied to their own page or sheet, "other sheets" should be near zero. It is almost as high as the
own page. There are two reasons, and neither is a tie.

First, the zero point is in the wrong place. "Extra" means more than expected. The run worked out what to expect from
the label words of the whole book, all sections mixed. But it then looked only at texts of the label's own section.
Taken together, those texts hold more of their own section's label words than of labels from elsewhere. So the table
does not start at zero.

Second, the lines use different label words. For 307 of the 799 words there is no other sheet in the same section and
style: 157 are on the big fold-out (fRos) and 150 on the star and moon pages. They count in the first two lines and
not in the third. Another 63 words, 49 of them on folio 66 recto, have another sheet to compare with but no second
page of the section on their own sheet. They count in the third line and not in the second.

Here are the same places with both problems taken away, one at a time:

| Label words compared | Expected share taken from | Own page | Same sheet | Other sheets |
|---|---|---|---|---|
| The 429 words that have all three places | Whole book | 0.057 | 0.038 | 0.033 |
| The same words (one fewer in the first two places) | Same section, other sheets | 0.027 | 0.014 | 0.002 |
| All words with another sheet in the section (491, 428 and 492 words) | Same section, other sheets | 0.013 | 0.014 | 0.000 |

On the same words, the order is the one a small tie would give. But when the zero is set by the section, "other
sheets" comes out near zero because of the way it is worked out, so that zero proves nothing. What is left for the own
page is 1 to 3 label words in 100, depending on which words are counted.

### Is this a flaw in the label test?

It is a flaw in the description, and it limits what the test can mean. It does not by itself explain the p value. The
chance test also moves labels only inside a section, so both sides of that comparison start equally high. On fake
books whose labels came from the right section with no tie, the test raised a false alarm only 1.3 times in 100.

Two limits are real, though:

- For the 307 words with no other sheet, the test only compared a page with other pages **of the same sheet**. So for
  38 in 100 of the words it could not ask "own sheet or elsewhere" at all.
- The expected share allows for long texts by using the whole book's labels, not the section's. When the section's are
  used, the own-page extra shrinks a lot, as the table shows.

Our reading after the run: the plan's verdict stays "weakened". We treat the label lift as a weak hint of unknown
cause and build nothing on it. This reading was made after seeing the numbers. The figures in this section have no p
value, are not tests, and are not counted as evidence for or against.

## Limits

- Not fresh evidence. The questions, spelling choices and sizes all came from these same pages.
- A gathering habit would look the same. On fake books with only a gathering habit planted, the corrected Currier B
  tests fired 38 to 46 times in 100. So "goes with the section" and "goes with the scribe" could both be "goes with
  the gathering".
- The scribe test and the section test for one `e` / two `e` use nearly the same pages (52 and 53). They are close to
  one result seen twice, not two results that support each other.
- The Currier A test rests on two sheets of recipe pages. One more or one less could change it a lot.
- With a strong sheet effect, the plan expected to find a real scribe effect only 57 times in 100 at the strictest
  mark.
- The published shares probably run high, as small samples exaggerate.
- One typed copy of the text, and one scholar's list of scribes.

## How it was run

The plan was public in both copies of the project at commit `a9688bbb0436f459c09cb4072bc2918a3bf61cc0`. Both were
checked, then checked again ten minutes later, and the run started at 08:34:25 UTC on 27 December 2026. It ran once,
with 10,000 shuffles and the seed fixed in the plan. No change from the plan was found.

Test count: 5. The floor in [TESTS-LEDGER.md](TESTS-LEDGER.md) rises to at least about 5,482, and the run is row 347 in
[TRIED.csv](TRIED.csv).

## Files

- The run: [results/resheet_real.json](results/resheet_real.json) (SHA-256, a code that changes if the file changes:
  `f0aba6ea7c9edea3acef59426ccc4907e3f0b87d239ef865c0a3e3b5461ee1da`) and
  [results/resheet_real.out](results/resheet_real.out).
- The checks before it: [results/resheet_plan_live.txt](results/resheet_plan_live.txt) and
  [results/resheet_go.txt](results/resheet_go.txt).
- The recount and the label figures: [src/resheet_recount.py](src/resheet_recount.py),
  [results/resheet_recount.json](results/resheet_recount.json) and
  [results/resheet_recount.out](results/resheet_recount.out).

## Sources and credit

- Typed text, with its sheet and gathering tags: the Zandbergen-Landini transliteration,
  https://www.voynich.nu/transcr.html , of Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046 .
- Scribes: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- The two writing styles: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Holm rule: S. Holm, 1979, https://www.jstor.org/stable/4615733 .

AI wrote and ran this, and no person has checked it.
