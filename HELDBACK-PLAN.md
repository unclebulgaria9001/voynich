# The one-time plan for opening the held-back leaves

Final plan, 26 December 2026. Approved by the project owner (decisions in section 1) and frozen with the code named
below. Nothing in this plan has been run on the held-back leaves. They stay sealed until the run in section 7.

No word was given a meaning and nothing was decoded. The held-back leaves were not loaded, opened, read or counted
while this plan and its code were built: only their names, and the group counts in `data/holdout.json`, were read.
Every test in this file ran on open pages. This is not a solution of the manuscript, and it does not claim one.

## The answer

21 of the 25 held-back leaves will be opened once, to check 7 fixed claims about how the text sits on the page. The
run uses these leaves to confirm or fail claims made earlier on open pages. It does not try to decode anything.

Each claim has a pass mark fixed now. The Holm correction (a standard way of raising the bar when several claims are
tested at once) is used across the 7, at an overall error rate of 0.05, one-sided.

The other 4 leaves stay sealed in reserve: f8, f49 and f51 (herbal, Currier A) and f48 (herbal, Currier B), picked by
seed 20261227.

Claim 7 (near copies straight under their source) left the primary list and moved to the secondary (exploratory)
list. The dry run gave it a power of 0.05, far under the 0.6 the owner asked for. Claim 8 (labels against names)
stayed, with a power of 0.60 to 0.70.

The run happens once, no earlier than 24 hours after the commit time of this plan. Whatever it gives is published,
including "not confirmed" (failed) and "cannot tell".

The run is one command, given in section 7. The code is `src/heldback_run.py`, SHA-256
`5a0065226abd64575e20d62fb128a68cb65a30cc35a864dc29c48b4e5607e703`.

A pass on 21 leaves confirms structure only: habits of where signs and words sit. It says nothing about meaning.

The weak points of this plan are listed together near the end, under "Known weak points".

## 1. The owner's five decisions

1. The held-back leaves are used for this confirmation plan. This replaces the one decoding test they were first
   kept for (PLAN.md step 8).
2. The eight primary claims of the draft are approved. Claims 7 and 8 are kept only if the dry run shows a power of
   at least 0.6.
3. Overall error rate 0.05, one-sided, with Holm across the primary claims.
4. Four leaves stay sealed in reserve (3 herbal Currier A, 1 herbal Currier B), picked by a published seed. The
   other 21 are opened.
5. After the frozen plan and code are published, there is a 24-hour wait for outside comment before the run.

Not approved: fetching any new data, such as the glyph-map rows (word places on the page photographs) for the
held-back leaves. So no claim uses where a held-back word sits on the photograph.

## 2. What will be opened

21 leaves, 47 usable pages (f116v is later writing and the loader drops it). The make-up comes from names only.

| Group | Leaves opened | Pages | Leaves |
|---|---|---|---|
| Herbal, Currier A | 9 | 18 | f6, f18, f19, f32, f36, f42, f44, f45, f47 |
| Herbal, Currier B | 3 | 6 | f31, f46, f50 |
| Pharmaceutical, Currier A | 2 | 6 | f99, f102 |
| Bathing, Currier B | 2 | 4 | f80, f83 |
| Sky, no language | 2 | 8 | f69, f72 |
| Stars, Currier B | 3 | 5 | f105, f114, f116 |
| Reserve, kept sealed | 4 | 8 | f8, f49, f51 (herbal A); f48 (herbal B) |

How the herbal leaves were split into A and B without reading them. `data/holdout.json` says 12 held-back herbal
leaves are Currier A and 4 are Currier B, but not which. The split was taken from Currier's published classification
of the herbal folios (Currier 1976), and checked two ways: its open leaves match the loader's open herbal-B group
exactly (11 leaves), and its held-back leaves number exactly 4. The list in the code was written from memory of that
published classification, not copied from a downloaded file, and it was not read from the held-back pages. The code is `src/heldback_select.py`; its output is
`results/heldback_reserve.json`.

The reserve was drawn with `random.Random(20261227)`, 3 leaves from the 12 herbal-A leaves and then 1 from the 4
herbal-B leaves, each list sorted by folio number.

## 3. The primary claims

Seven claims. Each gives one one-sided p-value. Holm across the seven: sort the p-values from smallest up; the
smallest must be at most 0.05 / 7 (about 0.0071), the next at most 0.05 / 6, and so on; stop at the first that fails.

Shuffle tests and page re-draws use 10,000 draws, with p = (1 + draws at least as extreme) / 10,001. The smallest p
a shuffle test can give is then about 0.0001. The strictest bar the draft allowed for (0.05 / 8 = 0.00625) needs at
least 160 draws; 10,000 measure a p near the bar to about plus or minus 0.0008.

Running text means paragraph lines, the main transliteration (Zandbergen-Landini), uncertain spaces split, signs
counted the loader's way. Only opened held-back pages enter any number.

### The verdict rules (the same for every claim, written into the code)

- Confirmed: the floor is met, the direction is right, and the Holm-adjusted p is at most 0.05.
- Not confirmed: the floor is met, and either the direction is wrong or the 95% range lies wholly on the weak side of
  the claim's "half size". For the two claims judged against a fixed mark (2 and 8), only the range counts: it must
  lie wholly on the wrong side of the mark.
- Cannot tell: anything else, including a floor not met. A claim below its floor enters Holm with p = 1.

### The table

Power is the share of 20 fake held-back sets, drawn from open pages, on which the claim came out "confirmed" with
Holm over the 7. False alarm is the share of 20 "null" fake sets, where the claim's structure was removed or set to
its borderline, on which it came out "confirmed" (section 5 explains both).

| # | Claim | Statistic | Chance yardstick (null) | Pass mark and direction | "Not confirmed" if | Floor | Power | False alarm |
|---|---|---|---|---|---|---|---|---|
| 1 | `sh` early and `t` late in a line, Currier B | Within-page correlation r of place in the line with the choice, for `ch`/`sh` and `k`/`t`; combined (−z of `sh` + z of `t`) / √2 | Choice dealt again among words of the same stem across the opened Currier B pages | Holm; `sh` r below 0 and `t` r above 0 | Either r's 95% range wholly on the weak side of half the open size (−0.075, +0.065), or a wrong direction | 500 words in each choice | 1.00 | 0.00 |
| 2 | The tie between neighbouring words is cut at the line end, Currier B | M4: the tie across a line end inside a paragraph, divided by the tie inside a line (each with its page-shuffle value taken off) | z = (0.5 − M4) / spread from leaving out one page at a time | M4 below 0.5 | 95% range wholly above 0.5 | 250 line ends; inside-line tie at least 0.005 bits | 1.00 | 0.05 |
| 3 | A line avoids starting with the first sign of the line above, Currier A and B pooled | Matches between neighbouring lines of a paragraph, divided by matches expected | Lines shuffled inside their paragraph (the paragraph's first line never the upper line) | Ratio below 1 | 95% range wholly above 0.79 | 300 line pairs | 1.00 | 0.15 (see note) |
| 4 | Currier B pages have spelling settings | Spread of page rates for four choices (`-ain`/`-aiin`, one `e`/two `e`, `k`/`t`, `ch`/`sh`), as z; sum of z / √(choices kept) | The two forms dealt again among uses of the same stem | Holm; z above 0 in at least 3 of 4 | Sum + 1.96 below half the open z scaled to the set's size | A choice needs 8 pages with 15+ cases; at least 2 choices | 1.00 | 0.00 |
| 5 | Currier B repeats the word just before more than any real prose we measured | Repeats on the same page, divided by the mean of 10,000 within-page shuffles | A count drawn around 0.73 times the shuffle mean (Poisson), 0.73 being the highest real prose | Ratio above 0.73 | 95% range wholly below 1.03 | 15 repeats expected by chance | 0.90 | 0.00 |
| 6 | Words ending in `m` end their line more often in Currier B than in A | Share of `m`-final words last in their line, B minus A | Whole pages re-drawn inside each language (bootstrap) | B minus A above 0 | 95% range wholly below 0.17 | 25 `m` words in A, 50 in B | 0.95 | 0.00 |
| 8 | Labels do not behave like names of their section | Near-match rate of label words in their own section's other writing, divided by the rate with labels dealt at random among sections | Whole pages re-drawn inside each section; p = share of re-draws at or above 1.10 | Ratio below 1.10 | 95% range wholly above 1.10 | 150 label words in at least 3 sections | 0.70 (0.60 with Holm over 8) | 0.00 (see note) |

Notes on the table:

- Claim numbers keep the draft's numbering, so claim 7 is missing here. It is secondary item 12.
- Claim 3's false alarm: 3 of 20 null sets had a raw p under 0.05, against about 1 expected. At the strictest Holm
  step it was 1 in 20. With 20 sets this is within chance, but I'm not sure it is not a slight lean, so the full
  figures are kept in `results/heldback_dryrun.json`.
- Claim 8's false alarm is too kind. The planted "borderline" labels came out at 1.14 to 1.27 on the fake sets, above
  the 1.10 they were tuned to on all open pages, so the null sets sat beyond the borderline, not on it.
- Claims 2, 5, 6 and 8 have nulls set at the borderline (M4 = 0.5, ratio 0.73, difference 0, ratio 1.10); the others
  use the plain shuffle.

### Claim 7: its mark was set properly, then it failed the power gate

UNDER2.md settled the statistic: the pooled ratio of look-alike pairs directly under each other (sideways distance
under 5% of the line width, source one line up, Currier A and B, exact and one-sign look-alikes) against the "own
third of the line" yardstick, in which the words of the line above move only within their own third (start, middle,
end).

The "under 1.10" in UNDER2.md was written after seeing results, so it was not used. The mark was set here, before any
held-back data, from the open-page effect and its spread: on all open pages the ratio is 1.0794 (1,163 pairs against
1,077 expected, from 10,086 look-alike pairs), with a page re-draw standard error of 0.0233. The mark is the top of
that 95% range, 1.0794 + 1.96 × 0.0233 = 1.1251, rounded up to 1.13. The claim would have been "the ratio is below
1.13".

The dry run then gave it a power of 0.05 (1 of 20 fake sets). On the fake sets the ratio ran from 1.05 to 1.20, and
its spread on a set this size (about 0.04) is too wide to show "below 1.13" at the Holm bar. So under decision 2 it
moved to the secondary list, and Holm was worked out again across the 7 left.

## 4. The secondary list (exploratory)

These run in the same single run and every number is reported. They are labelled exploratory, carry no pass mark,
are not corrected, and none can earn the grade "confirmed on fresh held-back data". They use 2,000 shuffles (200 for
item 7).

1. `qokedy` two lines down on the bathing pages (ALTLINES.md): gap-2 and alternation tests.
2. The word-level tie across the line break, Currier B (LINEBREAK.md, matched sample size).
3. Label words on their own page (LABELREF.md, page level).
4. Paragraph openers: share starting with a tall sign, and the rest of the word against random words (OPENER.md).
5. First-line `p`: tall signs per word on paragraph-first lines against other lines (SWAP.md).
6. No page ending setting in Currier A: do stems on an A page lean together for `-ain`/`-aiin` (PAGETAIL.md).
7. Near copies from the three lines above, B and A (NEARCOPY.md).
8. The tie in A against B (M3).
9. The `m` gap inside the herbal section only.
10. Stems on a Currier B page lean together, four choices (PAGETAIL.md).
11. `sh` early and `t` late in Currier A (PLACE.md).
12. Claim 7, moved here: near copies directly under their source, with 1.13 shown only as a reference.

Two items in the draft's lists were dropped. The line maker's score on the held-back B pages (version 2) needs the
heavy maker code, which is not part of the frozen run. The repeat of every primary on the second transliteration
would need a second opening of the held-back leaves (a second line in the access log), which the procedure forbids.
The repeat ratio of claim 5 against 1.0 is still reported inside claim 5, marked as not used.

## 5. How the code was checked

### Every statistic gives back the published open-page number

`python -I src/heldback_run.py --set open` reruns each statistic from `src/heldback_run.py` on the same open pages as
the published figure (`results/heldback_repro.json`).

| Number | Published | New code | Why any difference |
|---|---|---|---|
| Claim 1: r for `ch`/`sh`, all open B | −0.150 | −0.1502 | Same |
| Claim 1: r for `k`/`t`, all open B | 0.126 | 0.1256 | Same |
| Claim 1: z for `ch`/`sh` | −8.9 | −8.89 | Different random shuffles |
| Claim 1: z for `k`/`t` | 7.8 | 7.96 | Different random shuffles |
| Claim 2: inside-line tie M3, all open B | 0.25282 | 0.25282 | Exact |
| Claim 2: M4, all open B | −0.06469 | −0.06469 | Exact |
| Claim 3: ratio, all open A | 0.45 | 0.4463 | Same (published rounded) |
| Claim 3: ratio, all open B | 0.67 | 0.6729 | Same |
| Claim 4: page-rate spread, four choices | 0.203, 0.120, 0.103, 0.123 | 0.2033, 0.1200, 0.1029, 0.1227 | Same |
| Claim 4: spread z, four choices | 34.4, 11.7, 15.4, 25.4 | 32.7, 11.5, 15.0, 24.0 | Different random shuffles: with three other seeds the first one gave 31.2, 34.8 and 34.0; the expected spread (0.0789) matches |
| Claim 5: repeats, first-half B | 82 | 82 | Exact |
| Claim 5: ratio, first-half B | 1.32 | 1.313 | Different random shuffles |
| Claim 6: `m` last share, B and A | 0.807, 0.461 | 0.807, 0.461 | Exact |
| Claim 7: pairs directly under, first half | 633 | 633 | Exact |
| Claim 7: ratio against own third, first half | 1.067 | 1.0664 | The yardstick is now worked out exactly instead of from 2,000 random draws |
| Claim 8: near rate in own section, all open | 0.7057 | 0.7057 | Exact |
| Claim 8: ratio, all open | 0.99 | 0.994 | Yardstick worked out exactly instead of from 2,000 draws |
| Secondary 1: `qokedy` two below, if here / if not | 0.28, 0.10 | 0.28, 0.099 | Same |
| Secondary 2: word-level tie across the break, as a share of inside-line | 0.241 | 0.256 | Different random subsamples (200 of them) |
| Secondary 3: label page-level rate and ratio | 0.4906, 1.11 | 0.4906, 1.11 | Exact |
| Secondary 4: openers with a tall sign, B and A | 0.868, 0.849 | 0.868, 0.849 | Exact |
| Secondary 5: `p`-type signs per word, first and other lines, B | 0.1742, 0.0121 | 0.1742, 0.0121 | Exact |
| Secondary 6: A, `-ain`/`-aiin` lean-together r | 0.132 | 0.132 | Exact |
| Secondary 7: near-copy ratio, B and A | 1.04, 1.01 | 1.035, 1.013 | Different random shuffles |
| Secondary 8: M3, all open A | 0.13273 | 0.1327 | Exact |
| Secondary 10: lean-together r, B (`-ain`/`-aiin`, `ch`/`sh`) | 0.651, 0.483 | 0.651, 0.483 | Exact |
| Secondary 11: r in Currier A (`ch`/`sh`, `k`/`t`) | −0.113, 0.103 | −0.1126, 0.1026 | Same |

Secondary 9 has no exactly matching published figure: CURRIER-A.md cut both languages to 2,063 words. Uncut, the new
code gives 0.69 (B) against 0.46 (A) on the open herbal pages.

### The dry run on fake held-back sets

A fake held-back set takes open leaves with the same make-up as the 21 leaves to be opened: in each group the same
number of leaves, matched to the same number of pages (47 in all). The code is `src/heldback_fake.py` and
`src/heldback_dryrun.py`; the summary is `results/heldback_dryrun.json`, one file per set beside it.

20 fake sets (seeds 1 to 20) were run through the whole pipeline, the secondary list included; every secondary item
gave a number on all 20. 20 null sets (seeds 101 to 120) were drawn the same way, and each primary claim was run on
its own copy with its structure removed by the matching shuffle, or set to its borderline.

Power is an upper bound, and probably well above the truth. The fake sets are made of the very pages the claims were
found on, so the effects in them are the effects that made the claims look good.

| # | Power, Holm over 8 | Power, Holm over 7 (final) | False alarm: other claims as found | At the most lenient Holm step (p ≤ 0.05) | At the strictest step | Value on fake sets |
|---|---|---|---|---|---|---|
| 1 | 1.00 | 1.00 | 0.00 | 0.05 | 0.00 | z 3.5 to 7.5 |
| 2 | 1.00 | 1.00 | 0.05 | 0.05 | 0.00 | M4 −0.28 to 0.07 |
| 3 | 1.00 | 1.00 | 0.15 | 0.15 | 0.05 | 0.49 to 0.73 |
| 4 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | z 14 to 22 |
| 5 | 0.90 | 0.90 | 0.00 | 0.00 | 0.00 | 0.77 to 1.52 |
| 6 | 0.80 | 0.95 | 0.00 | 0.00 | 0.00 | 0.22 to 0.52 |
| 7 | 0.05 | moved to secondary | 0.00 | 0.05 | 0.00 | 1.05 to 1.20 |
| 8 | 0.60 | 0.70 | 0.00 | 0.00 | 0.00 | 0.99 to 1.10 |

How the gate was applied. If a held-open claim (7 or 8) is under 0.6, the one with the lowest power is dropped, Holm
is worked out again over the claims left, and the gate is looked at again. Claim 7 (0.05) was dropped; claim 8 then
had 0.70. Claim 8 also passes on the stricter reading, Holm over all 8 (0.60). The step-by-step rule was written down
while the dry run was going, after the first 16 fake sets had been seen; it did not change the outcome.

The null sets: claims 1 and 4, the choices dealt again among words of the same stem; claim 2, about 45% of line breaks
moved by one or two words (tuned so all open B pages give M4 = 0.5); claim 3, lines shuffled inside their paragraph;
claim 5, words shuffled inside each page and about 23% of repeats broken (tuned to 0.73); claim 6, the A and B labels
dealt again among pages; claim 7, straight-down copies planted in about 0.4% of words (tuned to 1.13); claim 8, about
76% of label words replaced by words of their own section (tuned to 1.10). The tuning used all open pages
(`results/heldback_null_calibration.json`).

One rehearsal of the run's own output format was made on fake set 1 with the frozen code
(`results/heldback_fake_1.json`).

## 6. What each verdict will mean, claim by claim

The same frame for all: "confirmed" earns the grade "confirmed on fresh held-back data" in TESTS-LEDGER.md. "Not
confirmed" counts against the claim, and the README must say so. "Cannot tell" leaves the old grade, and the write-up
says the fresh check was too small. No verdict says anything about meaning.

1. `sh` and `t` along the line. Confirmed: on fresh pages, `sh` is still commoner early and `t` late, beyond what
   the words themselves explain. It will not say why, and it was found first by outside work on the whole book, these
   leaves included. Not confirmed: the slide is much weaker or absent on fresh pages, and our open-page size was
   inflated.
2. The tie at the line end. Confirmed: on fresh Currier B pages, less than half of the tie between neighbouring
   words crosses a line end. It will not show the tie is fully gone; the open pages already found a small leftover.
   Not confirmed: the tie crosses line ends at half strength or more, so the line is not the break we thought.
3. Line starts. Confirmed: on fresh pages a line still avoids the first sign of the line above. It will not say what
   causes it. Not confirmed: the habit is much weaker on fresh pages. Note that the opened Currier B pages lean to
   the star section, where the habit is weakest.
4. Page spelling settings. Confirmed: fresh Currier B pages differ from each other in these four spellings beyond
   what their words explain. It will not say whether this follows the scribe, the section or the time of writing.
   Not confirmed: the page effect is less than half the expected size.
5. Repeats of the word just before. Confirmed: fresh Currier B text repeats the word just before more often than the
   most repetitive real prose we measured (0.73 of chance). It will not show the repeats are more than chance (that
   is the exploratory number against 1.0), nor that the text is not a language. Not confirmed: the rate is down at
   real-prose level.
6. `m` at the line end. Confirmed: on fresh pages `m`-final words end their line more often in Currier B than in A.
   It will not separate language from section or scribe, because Currier A here is mostly herbal and one scribe.
   Not confirmed: the gap is under half its open size.
8. Labels against names. Confirmed: on fresh pages, labels match their own section's writing no more than 1.10 times
   what chance gives, so the labels do not behave like names of their pictures at the section level. It will not show
   that labels mean nothing, and it says nothing about the page level, where open pages found same-page reuse. Not
   confirmed: the whole range is above 1.10, a real sign that labels go with their section.
7. Near copies under their source (now secondary). Whatever number comes out is exploratory and earns no grade.

Confirmation on 21 leaves confirms structure only. It does not support or rule out any reading, translation or
cipher, and none of these results is a solution.

## 7. The procedure

### Before the run

1. This plan and the frozen code are published first, with a commit time. The commit records: the SHA-256 of
   `src/heldback_run.py` (`5a0065226abd64575e20d62fb128a68cb65a30cc35a864dc29c48b4e5607e703`), of
   `data/holdout.json` (`315d8c4ec523a766a13b81f798f19c9cbaa346c71fe81301f3911f014ddbf40e`, written into the code)
   and of the transliteration file (`bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`, as in
   SOURCES.md, written into the code); the reserve file `results/heldback_reserve.json`; the seeds (20261227 for the
   reserve and as the run's base seed, with fixed offsets per claim in the code); the row count of `TRIED.csv`; and
   the access log, `logs/heldback_access.log`, which has 7 lines today, all setup on 24 December 2026.
2. A 24-hour wait for outside comment follows. A comment can lead to a published change only before the run, and a
   changed file means a new checksum, a new commit and a new 24-hour wait.

### The run

3. After the wait, the person running it makes the file `results/heldback_go.txt` (no code makes it) and runs, once,
   from the project's top folder:

   `python -I src/heldback_run.py --set real --open-heldback-once`

4. The program refuses, before reading any held-back page, unless: the flag is given; the go file exists; no earlier
   run has started (`results/heldback_run_started.txt` and `results/heldback_results.json` do not exist); its own
   SHA-256 is written in this plan; `data/holdout.json` and the transliteration match their frozen checksums; the
   access log has exactly its 7 setup lines; and the reserve file exists.
5. It writes the start time to `results/heldback_run_started.txt` before any held-back text is read. Then it loads
   the held-back leaves once through the loader, which adds one line to the access log, and drops the 4 reserve
   leaves before any statistic.
6. It writes one results file, `results/heldback_results.json`: for each claim the statistic, a summary of its null
   distribution, the one-sided p, the Holm-adjusted p and the verdict; the secondary list; the sizes and hand of every
   opened page; the start and end times; and the SHA-256 of the code and of this plan. It prints only "done", or on a
   failure the error type and line number, with no data.

### After the run

7. Everything is reported in plain words, failures included: every primary with its verdict, the Holm table, every
   secondary labelled exploratory, the data sizes.
8. Nothing is tuned afterwards: no second run, no new statistic chosen on these leaves while they are fresh, no
   changed mark.
9. TESTS-LEDGER.md gets the new grades. The 21 opened leaves are marked "used" and count as open pages from then on.
   `TRIED.csv` gets one row per claim run (7 primaries and 12 secondaries). The 4 reserve leaves stay sealed.

## 8. What would make the run void

- The code, data, seeds or marks differ from the frozen commit.
- `logs/heldback_access.log` shows any loading of held-back leaves after the 7 setup lines of 24 December 2026 and
  before the run, or more than one run line.
- Anyone looked at held-back text, numbers or pictures while building or testing the code.
- The run is repeated, or a statistic or mark is chosen after its output was seen.
- A crash: if the run stops before the results file is written and no output was seen, one re-run is allowed, with a
  fix limited to the cause, published as its own commit with the change shown. The started-file must then be moved
  aside by hand, and that is reported. A second crash makes the run void.

A void run is reported as void. The opened leaves still count as used, and only the 4 reserve leaves stay fresh.

## 9. What is not spent on the held-back leaves

- Anything still exploratory: page favourites (LINEMAKER5.md), blind-reading leads, new line maker versions.
- Anything about decoding or meaning: plant names, cipher families, number codes, word codes beyond the repeat count,
  and the day-count test on the zodiac pages.
- Anything measured from the photographs, since no new data may be fetched.

## How many tests this plan ran

All on open pages, to check the method. No claim about the manuscript is made from them.

- Reproduction: 41 published open-page numbers recomputed (re-runs, not new tests).
- Dry run: 20 fake sets times (8 primaries + 11 secondaries), and 20 null sets times 8 primaries.
- Tuning: 4 planting rates, each fitted on a grid of 4 or 5 values on all open pages.
- The run itself will add 7 primary tests (Holm-corrected) and 12 exploratory ones.

## Known weak points

- Dry-run power is an upper bound. The fake sets come from the pages the claims were found on, so their effects are
  as big as the effects that made the claims. True power on fresh pages is lower, and I can't say by how much.
- Only 20 fake sets were run for each figure, so a power of 0.70 could be anywhere from about 0.5 to 0.9.
- The labels claim (claim 8) sits right at the power gate: 0.60 with Holm over 8 and 0.70 with Holm over 7, on 20
  sets. Its borderline null sets came out above its mark (1.14 to 1.27 against 1.10), so its false-alarm figure of
  0.00 is too kind.
- The line-start claim (claim 3) had a raw p under 0.05 on 3 of 20 null sets, against about 1 expected. I'm not sure
  whether that is chance or a slight lean.
- The step-by-step gate rule (drop the weakest held-open claim, work out Holm again, look again) was written after the
  first 16 fake sets had been seen. It did not change the outcome: claim 7 fails the gate and claim 8 passes it on
  either reading.
- Two draft items were dropped. The line maker's score on the held-back B pages needs heavy code that is not part of
  the frozen run. Repeating every primary on the second transliteration would need a second opening of the held-back
  leaves, which the procedure forbids.
- The split of the held-back herbal leaves into Currier A and B was taken from a published list (Currier 1976)
  written into the code from memory. It was checked against the open leaves and the group counts, and was not read
  from the held-back pages.
- The loader reads the whole transliteration file and keeps open pages only. So held-back bytes pass through memory,
  as they did in every earlier script in the project, but nothing of them was kept, looked at or counted. The access
  log had 7 lines before this work and 7 after.
- In the real run, the 4 reserve leaves also pass through the loader before the code drops them. Nothing of theirs is
  counted or written.
- Claim 2's p uses a normal curve with a spread from leaving out one page at a time; with about 15 Currier B pages
  that spread is itself rough.
- Some outside work found claims 1, 2 and 3 first on the whole book, held-back leaves included, so the leaves are fresh
  only for this project.
- Section labels, Currier languages and scribe hands are other people's judgement.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046
- Currier A and B, and the herbal folios in each: P. Currier, 1976, https://www.voynich.nu/extra/curr_main.html
- Scribe hands: L. F. Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, as carried in the transliteration file.
- The `sh`/`t` slide: P. Feaster, "Rightward and Downward Grapheme Distributions in the Voynich Manuscript", 2022,
  https://ceur-ws.org/Vol-3313/paper12.pdf (as cited in PLACE.md).
- The line-start habit: tavie, Voynich Ninja forum, 2024, https://www.voynich.ninja/thread-4343.html (as cited in
  README.md).
- Near copies: T. Timm, 2014, https://arxiv.org/abs/1407.6639 (as cited in README.md).
- Holm correction: S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of
  Statistics, 1979, https://www.jstor.org/stable/4615733
- Every other number comes from the project's own write-ups named above (PLAN.md, TESTS-LEDGER.md, UNDER2.md and the
  claim pages) and result files. Written and run with Claude Opus.

AI wrote and ran this, and no person has checked it.
