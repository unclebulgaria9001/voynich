# Flair on the signs: the result

27 December 2026. The plan is [FLAIR-PLAN.md](FLAIR-PLAN.md) and the proof is [FLAIR-PROOF.md](FLAIR-PROOF.md), both
published first. No word is given a meaning, and no held-back leaf was loaded.

## The answer

**One weak lead, three nothings, and one test we could not run.** This is one sheet's two halves (the ring on folio
57 verso and the column on folio 66 recto), not a finding about the whole book.

- **R1 — a lead, but a weak one.** Five of the 32 signs in the column are among the ring's rare shapes. Against a
  chance rate of 1 in 100 that is p = 0.000016 (a separate binomial count agrees to the digit). But this mostly says
  again what lead 21 already said: these two pages are one folded sheet and share a small set of rare shapes. The 1-in-100
  rate is the book-wide rate; on this one sheet the rare shapes are plainly commoner, so the true chance is higher and
  the lead is softer than the number looks. It shows the ring and column were written from the same small shape stock,
  which "one sheet, one sitting" explains without any code.
- **R2 — nothing** (next-door neighbours, p = 0.46).
- **R3 — nothing** (pairs that share a shape, p = 0.97).
- **R4 — nothing** (pairs across pages, p = 0.37).
- **The decorated-first-letter test — could not run.** The proof already showed it cannot tell (the drawn shape is too
  tied to the typed letter). It was not run.

So: **nothing new.** The one pass is a re-reading of lead 21 under a generous null, not a fresh result.

## How it was run

One real run of the four sign tests on the frozen program (`src/flair_real.py`,
sha256 `d8b2e2377d6ef596…`), 9,999 shuffles, after a live check that the public copies matched the frozen fingerprints.
Each result word is "lead", "nothing" or "cannot tell" only. Full numbers: [results/flair_real.json](results/flair_real.json).

## Recount

- R1 was recomputed by a separate binomial count: P(5 or more of 32 at a 1-in-100 rate) = 0.000016, matching the run.
- The weakness is in the null, not the arithmetic: at a 1-in-20 rate the same five signs give p = 0.02, not a lead.

## Sources and credit

- Typed text: the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html
- Manuscript: Beinecke MS 408, https://collections.library.yale.edu/catalog/2002046

AI wrote and ran this, and no person has checked it.
