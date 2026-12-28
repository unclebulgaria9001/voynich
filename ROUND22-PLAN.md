# Round 22 — the verbose-cipher round (plan and pass marks)

*Written 27 December 2026 (UTC), before any run. Marks fixed here first.*

## Why this round

Rounds 20–21 and the language work point one way. The manuscript is meaningful at the document scale
(Round 21 lead), but its per-sign predictability is far lower, and its words far more uniform, than any of
eight real languages across six families (Latin, Italian, German, Hebrew, Finnish, Greek, Czech, Arabic) —
and that low entropy is language-independent, so no choice of base language explains it. A plain cipher of a
known language preserves that language's entropy; the manuscript's does not. The mechanism that lowers
per-sign entropy and lengthens words is a **verbose cipher**: each plaintext letter is written as a group of
several signs. This round attacks that idea the bank's way — prove the tool on made answers first, then run
once against controls with the marks fixed in advance.

## The ladder (each rung proved on a made answer before the next)

1. **Fixed-length verbose.** Every plaintext letter is written as a group of a fixed number of signs
   (start with 2). The reader does not know the grouping or the letter each group stands for. Attack: treat
   each fixed block of signs as one "super-sign" (try each starting phase), then run the proven homophonic
   breaker on the super-signs. This reuses `src/attacks/solve_homophonic.rs`.
2. **Homophonic verbose.** A letter may have more than one group (as Zodiac letters had more than one sign).
   Same attack; harder.
3. **Variable-length verbose.** Groups are 1–3 signs and the boundaries are unknown. This needs a new tool —
   a joint search for the grouping and the letter map. Not built yet; this round names it as the next tool if
   rungs 1–2 pass and the manuscript needs it.

## Pass marks — the fake-proof gate (must pass before any manuscript run)

Made from a held-out slice of each candidate language (known answer):

- **Fixed-length verbose:** the solver recovers **≥ 90%** of letters, on at least 3 seeds, and scores at
  least 30 points above the same solver run on shuffled super-signs. If it does not, the tool is not trusted
  and the manuscript run does not happen.
- A **power and false-alarm check:** the solver reads back a true verbose-cipher-of-Latin (power), and does
  **not** read back the Markov mimic or the volvelle hoax (false alarm). Record both rates.

## Pass marks — the manuscript run (fixed now)

Run once, on the manuscript's words (and separately on the label sets), for each of the 8 base languages
singly and as a Latin+Italian+German blend and a Latin+Hebrew blend:

- **"Reads back"** means: the solver reads at least 50% of a word list of that language back from the decoded
  text, and scores at least 30 points above the same solver on shuffled signs.
- Because many languages and blends are tried, a hit must survive a **Holm correction** across all the
  language/blend runs (the project's usual multiple-comparison guard). A raw hit that does not survive is
  reported as "not after correction".
- **Controls at identical settings:** shuffled manuscript (should not read back), the Markov and volvelle
  fakes (should not read back), and a true verbose-cipher-of-Latin of the same length (should read back —
  the power check).

## Added 27 December 2026, after the first half of the gate and before any manuscript run

The gate ([ROUND22-GATE.md](ROUND22-GATE.md)) showed that a wrong grouping can score almost as well as a right one,
because it has more signs to fit with. So one more mark is added to "reads back", for every manuscript run:

- **Half-and-half check.** Fit the letter map on the first half of the text only, then read the second half with
  that map and score it with a separate model of that language. To count, the second half must score closer to a
  real text of that language than to a random map: at least halfway between the two. On the made-up ciphers a right
  grouping reached the real-text score and a wrong one stayed well short of halfway.

## The manuscript run: exact settings, fixed 27 December 2026 before the run

These replace the looser wording above where they differ. The code is
[src/attacks/verbose_ms.py](src/attacks/verbose_ms.py) and [src/attacks/verbose_lang.py](src/attacks/verbose_lang.py).

- **Text.** Running text of the open pages only, in book order, split by writing style: Currier A and Currier B.
  The first 3,000 super-signs of each: 1,500 to fit on and 1,500 to check on. The held-back leaves are not loaded.
- **Five ways to group the signs** (signs are the usual EVA units, with ch, sh, cth, ckh, cph and cfh each one sign):
  pairs counted from the start of each word; pairs counted from the end of each word; pairs across the whole
  stream ignoring word gaps, starting at sign 0; the same starting at sign 1; threes from the start of each word.
- **Nine languages:** Latin, Italian, German, French of the late 1300s, Hebrew, Greek, Czech, Arabic, Finnish.
  The two blends in the earlier wording are dropped for this run; they wait for a result that calls for them.
- **So 90 counted runs on the book** (2 texts x 5 groupings x 9 languages).
- **The score** is the half-and-half score on a scale where 0 is a random map and 1 is real text of that language.
  **Pass mark: 0.5.** The fit score, the word-list mark and the 30-point mark above are not used, because the gate
  showed the fit score cannot tell a right grouping from a wrong one.
- **Controls, same settings, in Latin, Italian and German:** a meaningless text made by a published
  copy-and-change method (Timm and Schinner), a chain mimic of Currier A (each sign drawn from the two before it),
  and Currier A with its words in random order. 45 runs. None should pass.
- **Verdict.** "nothing" if no manuscript run reaches 0.5. "cannot tell" if a manuscript run reaches 0.5 but so
  does any control, or if the gate's language half fails for that language. "lead" only if a manuscript run
  reaches 0.5, no control does, and the same grouping and language reach 0.5 again in a repeat with a different
  solver seed and with the halves swapped (fit on the second half, check on the first).
- **Arabic failed the gate** ([ROUND22-GATE.md](ROUND22-GATE.md)): a wrong grouping passed there too. Its 10 runs are still done and
  shown, but they are reported as "cannot tell" whatever they score. The other eight languages passed.
- **No decoded text is printed or kept**, whatever the score. A lead here would mean "this grouping and language
  deserve a proper look", not a reading.
- With 90 runs and a fixed threshold, the false-alarm rate is judged from the 45 control runs, not from a p-value.

## Verdict

- **lead** — the manuscript reads back in some base language or blend, above all controls, and the hit
  survives correction.
- **nothing** — the manuscript does not read back above the shuffled and fake controls in any tried language.
- **cannot tell** — the fake-proof gate passes but the manuscript result is mixed or underpowered.

## Honest limits

We start with the fixed-length assumption; real verbose ciphers may use variable-length groups, which need a
tool we have not built. The manuscript's sign set and word segmentation are themselves open questions; this
round uses the EVA transcription's signs and spaces as given. No held-back leaf is loaded. No word is given a
meaning. A "nothing" means "not shown by these tools", never "ruled out". Verdict words only; a separate
recount; count each run in the ledger.
