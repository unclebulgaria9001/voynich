# The salt loop: plan, proof on made-up books, and fixed pass marks

Plan written 27 December 2026. Round 19 ([ROUND19.md](ROUND19.md)).

**Update, 27 December 2026: the loop has now been run once. The result is in [SALT-RESULT.md](SALT-RESULT.md). The rest
of this page is the plan as it stood before the run.**

**This is a plan. The loop has not been scored on the real pages.** The facts about the real pages used here are
structure: leaves, sheets, pages, paragraphs, how many lines and words each has, the sign string on folio 57 verso, how
common each sign is overall, and blind counts of drawn flowers. Real words were used only as raw material for made-up
books. The file that allows the run, `results/salt_go.txt`, has not been created.

## The answer

The loop can be run fairly for two kinds of key change, a turning disc and a table row, with six salt sources. On
made-up books with a salt on half the sheets, it found the right kind and the right source 88 times in 100. With no
salt it raised no false lead in 220 books.

It cannot be run usefully for the other two kinds, a spelling switch and a swap of two signs. That matters, because
small spelling differences are what the sheet test actually found. So this loop tests the bold form of the salt idea (a
whole alphabet turned by a number). It does **not** test the mild form (a few spellings chosen sheet by sheet).

I expect "nothing". The pages of one section, style and scribe already use much the same common signs, and a disc
turned page by page would break that. The run is still worth its one minute, because it would rule out the bold form
with a stated strength.

In short:

- The whole loop had 4 kinds x 10 sources = 1,520 combinations. The frozen loop has 2 kinds x 6 sources = 432.
- One counted test: the best combination of the 432, against the best that shuffled salts can reach.
- Found on made-up books: all sheets salted 100%, half 88%, a quarter 15%. With a third of the counts one off, and all
  sheets salted: 90%.
- A first version of the proof was thrown out. Its scaling was unfair and gave false alarms 10 to 23 times in 100.
- Two choices were made after seeing made-up results, and are marked below. None was made after seeing real ones.

## Fixed method, changing setting

A "salt" is a number that changes from one part of the book to the next and is mixed with one fixed method. Here is
the idea with a disc of signs, the simplest such device a writer of the 1400s could have used:

```
  The fixed method: a disc with the signs in a fixed order.
  The changing setting (the salt): how many places the disc is turned for this part of the book.

      salt source           salt   setting (salt modulo 4)   what the writer does
      -------------------   ----   -----------------------   -----------------------------------
      sheet 1 of gathering    1      1                       turn the disc 1 place, then write
      sheet 2 of gathering    2      2                       turn it 2 places, then write
      sheet 3 of gathering    3      3                       turn it 3 places, then write
      sheet 4 of gathering    4      0                       do not turn it

  Written text:   sheet 1 looks one way, sheet 2 another, sheet 3 a third ... no single key fits.
  Undo with the right salt (turn each sheet back by its own setting): all four line up again.
  Undo with a wrong salt: they stay apart, or drift further apart.
```

"Modulo 4" means "the remainder after dividing by 4": a disc or a table with only a few settings would wrap round.

## Why the score needs no language

We cannot read the text, so the loop never asks "does this read as Latin?". It asks only whether the parts of the
book agree with each other.

If the parts were written with different settings of one device, then undoing the right change, set by the right
salt, makes their statistics agree: the same signs start words, end words and are used most, part after part. A wrong
undoing, or a salt that has nothing to do with the text, scrambles parts that were already alike, so they agree less.

So the score is a change in agreement, measured with the sheet test's own measures (see "The score"). No word list,
no language model and no meaning is used anywhere.

## What happens next

1. This plan is published before anything is run on the real pages.
2. Only after the owner says yes is `results/salt_go.txt` created. This plan did not create it.
3. The one command below is run, once. It writes `results/salt_real.json` and refuses to run a second time.
4. The result is read with the fixed rules in "Pass marks".
5. One row is added to `TRIED.csv` with a count of 1 test.

## The frozen command

From the top of the repository:

```
python -I src/salt_real.py
```

It refuses to start if the go file is missing, if a result already exists, if the proof or the frozen plan is missing,
if any file below has changed, or if the units or paragraph lengths differ from the frozen structure. I checked the
first refusal: it stopped with exit code 1 before loading any page. A dry run of the same analysis on two made-up books
took 12 seconds each: "nothing" with no salt, and a "lead" naming the exact planted disc with a salt on half the sheets.

SHA-256 fingerprints (they change if one character of a file changes), all checked by the run:

| File | SHA-256 |
|---|---|
| `src/salt_real.py` | `047354a844315325d5fe21c099ccc417dce696929264334e3dcce9830b77623c` |
| `src/salt_core.py` | `4580a54c49f8ac7bc10f552f7dc4c5acb53563052064b7759b3678d545f2383c` |
| `src/salt_structure.py` | `6bac9cacd18b1af87fc5a84d3ae1bb318af263e18f3e8c3634f7106b8de19e6b` |
| `src/sheet_core.py` | `205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef` |
| `src/sheet_structure.py` | `7be977ec7a6f0ffe654b9e49180011b3c38b71b48614dea9afe717e8d211beed` |
| `src/loader.py` | `a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea` |
| `data/salt/salt_structure.json` | `a91cf51ce1d23cd17cfa9226f1c1fffd1f68ff0c5af7760948046188863f4fa4` |
| `data/salt/drawn_counts.json` | `b0858b2216e25429a701477d7ee1dd317e0dda350598d685635f36216b1c3478` |
| `data/holdout.json` | `315d8c4ec523a766a13b81f798f19c9cbaa346c71fe81301f3911f014ddbf40e` |
| `results/salt_planted.json` | `0c0d3e6e460abfa99141431d0578d9a0122be76c3138ad65465ef6dbbb6dcc17` |

## The units

Open pages only, through the project's loader. A leaf is usable by the sheet test's own rule (open, not a fold-out,
one section, one writing style, one scribe, some paragraph text). Only strata (section, writing style and scribe
together) with at least 6 usable leaves are used:

| Stratum (section / writing style / scribe) | Usable leaves | Sheets |
|---|---|---|
| herbal / Currier A / scribe 1 | 33 | 21 |
| herbal / Currier B / scribe 2 | 7 | 5 |
| bathing / Currier B / scribe 2 | 7 | 4 |
| stars / Currier B / scribe 3 | 8 | 5 |
| All | 55 leaves, 110 pages, 413 paragraphs | 35 |

"Bathing" is the section the transliteration calls balneological. A "sheet" here can be one leaf if its other leaf is
held back, lost or not usable.

Every comparison is between two units of the same stratum, so section, writing style and scribe are always held
fixed.

The unit compared depends on the salt source:

- A salt that is the same on a whole leaf (depth, folio number, and the dropped sheet and gathering numbers): the
  units are whole leaves, 598 pairs.
- A salt that changes page by page (lines, paragraphs, first sign of the page, flowers, and the dropped star counts): the units are
  pages, 2,447 pairs.
- A salt that changes paragraph by paragraph (tried in the proof only): the units are paragraphs, each compared
  with 8 fixed partners drawn once (seed 19019) from other pages of its stratum, 3,166 pairs.

In every case the chance test moves salts between whole sheets (see "The chance tests").

## The score

For two units, their likeness is the sheet test's sign measures (`src/sheet_core.py`): 1 minus the Jensen-Shannon
divergence (a standard 0-to-1 measure of how different two sets of shares are) between their shares of

- first signs of words (how words start),
- last signs of words (how words end),
- all signs (which signs are used),

each divided by its spread over all pairs of untransformed units of the same kind, then averaged over the three.
Signs are counted the project's usual way (`ch`, `sh`, `cth`, `ckh`, `cph`, `cfh` one sign each); the 20 commonest
signs of the writing style are counted one by one, all rarer signs together as one.

The sheet test's fourth measure, words in common, is left out. The loop needs the likeness under hundreds of settings
for every pair, which only works with measures that can be added up part by part, and words in common carried almost
none of the sheet effect (+0.001, against +0.013 to +0.021 for the three sign measures).

The fall for one combination = the average likeness of all pairs after each unit is undone by its own setting, minus
the average before. A positive fall means the units agree better after undoing.

## The kinds of key change

A setting k is worked out from the unit's salt s. "s modulo m" is the remainder after dividing s by m.

| Kind | The fixed method | Setting | Combinations per source | Frozen loop |
|---|---|---|---|---|
| T1, a disc | The 20 commonest signs of the style in a fixed order, turned k places, either way round | s modulo 2, 3, 4, 5, 6, 8, 12 or 20 | 3 orders x 2 directions x 8 = 48 | **in** |
| T2, a table row | 11 rows. Row 0 changes nothing. Each other row swaps every sign in the first half of the order with one in the second half, the partner moving one place per row | s modulo 2, 3, 4, 5, 6, 8, 12 or 11 | 3 orders x 8 = 24 | **in** |
| T3, a switch | One of the known page spelling choices (`src/pagetail_run.py`): `-ain` or `-aiin`; one `e` or two before `-dy` or `-y`; the first `k` or `t`; the first `ch` or `sh`; or all four | flipped where s modulo m is in the upper half; m in 2, 3, 4, 5, 6, 8, 12 | 5 x 7 = 35 | out |
| T4, a swap | Two of the six commonest signs trade places | flipped where s modulo m is in the upper half; m in 2, 3, 4 | 15 x 3 = 45 | out |

The three orders, fixed before any score: how common the signs are; the order of the folio 57 verso string (its signs
that are among the 20 commonest, `o l d r k m t y` in Currier A and `o l d r k m f t y` in Currier B, then the rest by
how common they are); and the alphabetical order of the EVA letters (EVA is the typed alphabet used for the signs).

T4 is a change from the brief, which asked for the best swap for each pair of units with no salt. That form cannot use
this loop's chance test, because shuffling salts does not touch it. So T4 here is a swap set by a salt, and the
salt-free form is listed under "Left for later".

The cipher disk as a key device is usually dated to Alberti, about 1467, a generation or two after the vellum. I'm not
sure any lettered wheel was used as a cipher key before then.

## The salt sources

| Salt source | Unit | Where the value comes from | Frozen loop |
|---|---|---|---|
| Depth from the centre fold | leaf | `data/structure/bifolios.tsv` | **in** |
| Folio number | leaf | the leaf's name | **in** |
| Lines of text on the page | page | the loader | **in** |
| Paragraphs on the page | page | the loader | **in** |
| First sign of the page (its rank by how common it is) | page | the loader; the first word is left out of the score | **in** |
| Flowers drawn on the plant | page | two blind counters, 61 pages where they agree | **in** |
| Sheet number in the gathering | leaf | the sheet table | out: named in 35% of planted books |
| Gathering number | leaf | the sheet table | out: 35% |
| First sign of each paragraph | paragraph | the loader | out: 10% |
| Stars on folios 103 to 115 | page | `results/relay/NOTES.md` pass 6 | out: 0% (only 8 leaves have stars) |

In a gathering of one size, depth is the sheet number counted from the other end. So with a disc, a sheet-number salt
is still largely covered by depth.

A page with no value (for example, no agreed flower count) is left as it is.

### The drawn counts

Both blind counters have finished: 88 open plant pages can be matched to typed pages. A count is used only where both
gave the same number and neither called it rough. A count one off gives a wrong setting.

| Count | Exact agreement (round 18) | Used? |
|---|---|---|
| Flowers | 79% | Yes. 62 agreed pages, values from 0 to 29; 61 after dropping a page with no plant |
| Leaves, root parts, root tips, branch points | 47%, 48%, 42%, 44% | No. The counters agree on under half the pages |
| Petals | 72% | No. Where they agree, it is 0 on 40 of 46 pages |
| Plants, stems | 97%, 86% | No. They are 1 on 79 of 85 and 57 of 74 agreed pages, so they hardly change |
| Text blocks | 79% | No. It is close to the paragraph count, already in the loop |

## The statistic

1. For each combination, work out the fall with the real salts and with each set of shuffled salts.
2. Put each fall on one scale, z: the fall minus the average of all its falls, divided by their spread. The real one is
   included in the average, so it is treated exactly like the shuffles.
3. The loop's number is the largest z over all 432 combinations.
4. p = (1 + shuffles whose own largest z is as large) / (1 + shuffles).

Every shuffle goes through the whole loop, so the freedom to pick the best of 432 is paid for.

If there is a lead, the combination named is the one with the largest fall among those whose z passes the shuffles' 95 in
100 mark. In the pilot, naming by the largest z often gave the right source but the wrong kind.

## The chance tests

(a) Salts moved between whole sheets. Inside each section, style and scribe, sheets with the same number of usable leaves
trade their salts as a block, leaf by leaf and page by page. The text stays put, so the sheet effect stays put. 999
shuffles in the real run (seed 19191919); 99 a book in the proof, to keep it light.

(b) The same loop on 220 made-up books with the real structure and no salt. They set the pass mark on p.

## Pass marks

One counted test. It is a "lead" only if all three hold:

- p is at most 0.01. This is stricter than 0.05 because of (b): at 0.05 the made-up books gave too many false alarms.
- The named fall is at least -1. After undoing, the pages must agree about as well as they do as written.
- The loop's power at half the sheets is at least 0.6 (it is 0.875).

If the power bar failed it would be "cannot tell". Otherwise it is "nothing". If a lead does not hold between pages in
different gatherings (p over 0.05 on those pairs alone), it is reported as "lead, but slow drift is not ruled out".

## The planted proof

Made-up books copy the real structure: the same leaves, sheets, pages and paragraph lengths. Words are drawn from each
style's pooled word list with random spelling habits for each leaf, as in the sheet test (`src/sheet_plant.py`).
Salted books also have a medium sheet habit, like the real one, and then a known change set by a known salt.

### Stage 1: what is worth running (200 books, whole loop)

Found = p at most 0.05, with the right kind and the right source named. This table uses the six sources kept.

| Kind | All sheets salted (12 books each) | Half the sheets (18 books each) |
|---|---|---|
| T1, disc | 100% | 28% |
| T2, table row | 100% | 50% |
| T3, switch | 25% | 0% |
| T4, swap | 92% | 33% |

No kind reached 60% at half the sheets in the whole loop. My rule, written first, would then have kept T2 alone.
**I changed that rule after seeing this table** and kept T1 too: the disc is the main idea under test, and most of its
wrong names were swaps or switches, which are dropped. Stage 2 uses new books, so it is a fair test of that choice.

### Stage 2: the frozen loop (460 new books)

| Salted books | Books | Any lead | Right source | Right kind and source |
|---|---|---|---|---|
| Disc, all sheets | 24 | 100% | 100% | 100% |
| Disc, half | 48 | 90% | 85% | 81% |
| Disc, a quarter | 24 | 29% | 4% | 0% |
| Disc, all sheets, counts one off in a third of pages | 24 | 96% | 92% | 92% |
| Table row, all sheets | 24 | 100% | 100% | 100% |
| Table row, half | 48 | 96% | 94% | 94% |
| Table row, a quarter | 24 | 38% | 29% | 29% |
| Table row, all sheets, counts one off in a third | 24 | 96% | 92% | 88% |
| **Half the sheets, both kinds (sets the power)** | 96 | 93% | 90% | **88%** |

By source, all and half together (24 books each): lines 100%, first sign of the page 100%, flowers 96%, paragraphs 88%,
folio 88%, depth 79%.

| Books with no salt | Books | p at most 0.05 | p at most 0.01 | False lead (all rules) |
|---|---|---|---|---|
| Nothing shared | 60 | 18% | 2 books | 0 |
| Sheet habit, medium | 40 | 8% | 0 | 0 |
| Sheet habit, strong | 40 | 8% | 0 | 0 |
| Sheet habit plus drift over about 5 folios | 40 | 8% | 0 | 0 |
| Sheet habit plus drift over about 20 folios | 40 | 8% | 0 | 0 |

No false lead in 220 books means the true rate is probably under about 1.5 in 100, for books like these.

Why p at 0.05 is not trusted: 7 of the 11 false alarms in the first row came from the first sign of the page. That
sign follows the page's own spelling habits, so pages with the same first sign really are a little more alike. In every
false alarm, undoing made the pages agree much worse (falls of -3.9 to -8.7), only less badly than shuffled salts did.

**The -1 rule was added after seeing this.** It can only remove leads, never add one. It cost 1 lead of 90 at half
strength, and did not change the 88%. The pass mark on p was set from these same no-salt books, so the zero is a little
kind to the loop.

### The pilot that was thrown out

A first proof of about 500 books compared the real salt with shuffles on slightly different scales. Books with no salt
then gave p at most 0.05 in 10 to 23 of 100. No number in this plan comes from it. Its summary files are kept in
`results/salt_pilot/`.

## Is it drift, not a setting that comes back?

The sheet effect could come from habits that slide slowly through the book. Depth and folio number follow the book's
order, so drift could look like a salt. Three guards:

1. 80 of the made-up books above have a sheet habit and a drift, with no salt. None gave a false lead. How strong the
   real drift is has not been measured, so these books only match it by assumption.
2. A lead is checked again on pairs of pages in different gatherings. This is a weak guard: both no-salt books that
   reached p 0.01 passed it. Do not lean on it alone.
3. Before trusting any lead, a separate planned test must ask whether sheet habits come back on far-apart sheets. It
   should use made-up books that keep the drift measured in the real book. That measurement needs its own plan.

## What a "lead" would and would not mean

It would mean: turning the signs back by one fixed method, set by one salt source, lines the pages up better than the
same loop does with shuffled salts. It would be a reason to plan a narrow test of that one combination.

It would not mean that any word has a meaning, that the text is a cipher, or that the source named is the cause. Line
and paragraph counts go with page layout, which goes with many things. A lead on the first sign of the page needs extra
care: if a salt from another source changed the first word too, the page's first sign would follow that salt.

## What a "nothing" would and would not mean

It would make unlikely a disc or table of these forms, set by one of these six sources, on half or more of the sheets.

It would not rule out:

- the mild form: a few spelling choices set sheet by sheet (T3 and T4 are too weak to test here);
- a salt on a quarter of the sheets or fewer;
- the dropped sources, other orders of signs, other moduli, or a disc turned two places per unit of salt;
- a salt mixed in before a later step that hides it, or codes where one letter becomes several signs;
- the sheet effect itself, which stands whatever this loop says.

## Round 18's shortlist: taken, left out, and why

| Idea ([ROUND18.md](ROUND18.md)) | Decision |
|---|---|
| Drop leaf and root counts | Taken. Petals, plants and stems were dropped too, because they hardly vary |
| Drift against a setting that comes back | Taken in part: the drift books above. The direct test is later work |
| Swaps between pairs of sheets that chain (A to B, then B to C, equals A to C) | Later, on its own. It has no salt, so this loop's shuffles do not touch it. It needs its own chance test and proof |
| One swap of word endings for a whole sheet | Later. It is not proved. The nearest kind here, the switch, was found 0% of the time at half strength, so I would expect it to be weak too |
| Word shapes that no sign swap can change | Later, on its own. A cheap count with no salt |
| Paragraphs grouped by how they open | Left out. The first sign of each paragraph was found only 10% of the time, and finer groups would be smaller |

A bigger loop costs power, so nothing was added.

## Not worth running

- Kinds: the switch and the swap. A swap is found well only when every sheet is salted.
- Sources: stars, first sign of each paragraph, gathering number, sheet number (partly covered by depth), and the
  drawn counts of leaves, roots, petals, plants and stems.

## Overlap with earlier work

- PERIOD.md: no table that comes round every 2 to 6 pages. That covers a salt that simply counts pages. New here: salts
  that are not in page order.
- CIPHERS2.md: the Alberti disk on a plain language does not look like the book (first half of the leaves only). That
  asked whether the text looks like such a cipher. This loop asks whether pages line up after undoing.
- `TRIED.csv` row 273: a key for each line, 20 settings, did not match the book.
- PAGETAIL.md, HANDS.md, HANDS2.md, SHEETS.md: the four spelling switches change by page, section and sheet. Whether a
  countable salt sets them was the idea behind T3, which is not run.
- [SHEET-RESULT.md](SHEET-RESULT.md): the finding this builds on, on the same leaves, so this is not independent of it.
- VERBOSE.md and POWER.md: other cipher families; no overlap beyond the habit of planting a known answer.

I found no earlier test here of a disc or table set by a count, a page's first sign, depth or folio number.

## Limits

- Made-up books stand in for the real one. If real pages differ from each other in other ways, the power and
  false-alarm numbers will be off.
- 18 to 48 books a cell: a rate of 88% could truly be about 80% to 93%.
- The disc and table change every common sign. A gentler device would be harder to see.
- Three of the four groups of pages have only 4 or 5 sheets, so most of the weight comes from herbal Currier A.
- Depth uses the gathering as first made. Bound order may not be writing order.
- The sheet test's fourth measure, shared words, is left out for speed.

## Slots still to fill

- Blind plant counts: filled, with flowers only. The other counts would need a clearer counting rule and a new blind count.
- After the project's held-back run, the last page will be considered as a source of candidate settings. Nothing more
  is said here about it.

## Left for later

Each needs its own plan and proof: chained swaps between sheets, word shapes, one map of word endings per sheet, and
whether sheet habits come back far away. The first three are aimed at the mild form that this loop cannot see.

## Files

- Data: `data/salt/salt_structure.json`, `data/salt/drawn_counts.json`, `data/salt/star_counts.tsv`.
- Code: `src/salt_structure.py`, `src/salt_counts.py`, `src/salt_core.py`, `src/salt_plant.py`, `src/salt_choose.py`,
  `src/salt_planted_summary.py`, `src/salt_plan.py`, `src/salt_real.py` (not run).
- Proof: `results/salt_choice.json`, `results/salt_planted.json`, `results/salt_planted_choose_*.json`,
  `results/salt_planted_confirm_*.json`, `logs/salt_plant.log`. Frozen plan: `results/salt_plan.json`.

For the record, not checked by the run. In this public copy one line of `src/salt_counts.py` was changed (the folder it
reads the counts from), so its fingerprint differs from the one stored in `results/salt_plan.json`:

| File | SHA-256 |
|---|---|
| `src/salt_plant.py` | `7146ff591a2a26eb696750dcb197489f6fe51e78e19ee915f35cf195b87ca800` |
| `src/salt_planted_summary.py` | `dcd71835ad34edb0328820f2107cc712b4d48895073f6d056259c4929e610299` |
| `src/salt_plan.py` | `ddfa667f9316ac726e2f5dda826fe15652c9134b4d1570f60536bf5cc59e3c9f` |
| `src/salt_counts.py` | `1925e2ff4c61e29030d561ff4a2ce560dfb6175411996c1b033495ecf6514a19` |
| `src/salt_choose.py` | `293a649c68f3eebbb1f4462708d82f2129be1541a6b5d849e6d54bb16b568988` |
| `src/sheet_plant.py` | `1bf491cc438cfd9ab21543106f59aa038a45235092e2062217337b8ae6b85057` |
| `data/salt/star_counts.tsv` | `c5e54d9da2faea5aa07be76c1feb8d1fb44305e9d8f348d325447d95fac960af` |
| `results/salt_choice.json` | `e74ff30b505293786351930eef2e43d7d02d428dc9fb1cca295104cc6cb760f5` |

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  https://collections.library.yale.edu/catalog/2002046 .
- Gatherings and sheets: René Zandbergen's quire description on voynich.nu, https://www.voynich.nu/descr.html , as
  typed into `data/structure/bifolios.tsv`.
- Scribes: Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript",
  Manuscript Studies 5(1), 2020, https://muse.jhu.edu/article/754633 , as carried in the transliteration.
- The two writing styles A and B: Currier 1976, https://www.voynich.nu/extra/curr_main.html .
- Alberti's disk, about 1467, and its capital-letter index: Wikipedia, "Alberti cipher",
  https://en.wikipedia.org/wiki/Alberti_cipher .
- Jensen-Shannon divergence: J. Lin, "Divergence measures based on the Shannon entropy", IEEE Transactions on
  Information Theory, 1991 (a standard method; no outside code was used).
- Max statistic with a shuffle null: P. H. Westfall and S. S. Young, "Resampling-Based Multiple Testing", Wiley, 1993
  (a standard method; no outside code was used).

AI wrote and ran this, and no person has checked it.
