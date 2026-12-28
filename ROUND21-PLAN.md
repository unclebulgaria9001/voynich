# Round 21 — the long-range test (plan and pass marks)

*Written 27 December 2026 (UTC), before the run. Marks fixed here first; the run comes after.*

## The question

Round 20 built and proved a homophonic breaker (it broke the real Zodiac 408). But the quick cipher-or-not
pass (see `FINDINGS-2026-12-27.md` notes) showed the manuscript's **local** statistics — next-letter
predictability (h2) and word-length spread — look less like an enciphered European language and more like
the output of a local-pattern generator: a meaningless Markov mimic matches the manuscript on both, while
Latin, Italian and German do not.

Local statistics cannot tell "unusual real language or cipher" from "local-pattern generation (possible
hoax)". The test that can is **long-range structure**: does the real manuscript carry information across
the document — the way meaningful text does — beyond what a short-memory generator can make? Montemurro
and Zanette (2013) found such structure in the manuscript at the word level. This round runs a quick,
controlled version of that test.

## What we measure

On the full EVA Basic transcription (and controls), two measures:

1. **Mutual information by distance, MI(d).** How much knowing the letter at one spot tells you about the
   letter d spots away, for d = 1 to 60. Meaningful text keeps some MI far out (slow decay). A short-memory
   generator drops to its noise floor quickly. The noise floor for each corpus is its own word-shuffled
   version (same words, order destroyed).

2. **Word burstiness.** For each word used at least 5 times, the coefficient of variation (CV) of the gaps
   between its uses. Content words in real text cluster (bursty, CV well above 1 and above the word-shuffled
   control). A generator with no document-scale structure sits near its shuffle.

## Controls (run at identical settings)

- Real manuscript: EVA Basic, and Currier A and B separately.
- `voynich-like-markov.txt` — a local-pattern mimic (no meaning).
- `voynich-like-volvelle.txt` — a wheel/table hoax generator (no meaning).
- Latin, Italian, German — real meaningful language.
- Each corpus's own word-shuffled version — the noise floor.

All corpora cut to the same token count so the numbers compare fairly.

## Pass marks (fixed now)

- A corpus **"has long-range structure"** if its MI(d) stays clearly above its own shuffled floor out to
  d ≥ 20 (the mean MI over d = 20–40 is at least twice the shuffled floor), and its word burstiness is
  clearly above its word-shuffled control (ratio ≥ 1.3).
- **Verdict for the manuscript:**
  - **lead** — the real manuscript shows long-range structure clearly beyond what *both* the Markov and
    volvelle fakes show (i.e. it behaves like the real languages, not like the local-pattern fakes). Reading
    it as meaningful text, by cipher or otherwise, stays on the table.
  - **nothing** — the real manuscript's long-range signal is no greater than the fakes'. A local-pattern
    generator reproduces it; a naive breaker run is not justified.
  - **cannot tell** — mixed or underpowered.

## Honest limits

This is a quick version. Montemurro and Zanette used word-level information measures over the whole book
with more care. A "nothing" here means **"not shown by this quick test"**, never "ruled out". No decode is
attempted; no held-back leaf is touched. Verdict words only; a separate recount; count each corpus×measure
in the ledger.
