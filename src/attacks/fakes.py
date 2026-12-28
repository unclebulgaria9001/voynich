"""Attack bank: known-answer fakes. No manuscript page is loaded here.

Every tool in the bank must be PROVED on texts whose answer we already know, before it is trusted on
the real book. This is the project's own rule and the reason the Copiale team "confirmed that our
computer attack does in fact work on a synthetic homophonic cipher before applying it to the real text".

make_cipher turns a plain text into one of four kinds of cipher, and hands back the cipher AND the true
key, so a solver can be graded on how much of the truth it recovers:
  plain        one sign per letter (the easy code our label tests already ruled out)
  homophonic   one letter -> several signs (what cracked Zodiac-408, Zodiac-340 and Copiale)
  nulls        homophonic, plus meaningless signs sprinkled in (Copiale's roman-letter nulls)
  transposed   homophonic, then the signs are read in a scrambled column order (Zodiac-340)

Signs are written as integers so nothing here looks like real glyphs.
"""
import numpy as np


def _letters(text):
    return [c for c in text.lower() if c.isalpha()]


BOUND = 0  # the word-gap sign; visible in the manuscript too, so we keep it


def make_cipher(plain, kind="homophonic", homophones=3, null_rate=0.1, cols=7, seed=0, spaces=True):
    rng = np.random.default_rng(seed)
    alph = sorted(set(_letters(plain)))
    # assign each letter one or more sign-ids; signs are numbered from 100 up
    sign = 100
    letter_signs = {}
    k = 1 if kind == "plain" else homophones
    for a in alph:
        letter_signs[a] = list(range(sign, sign + k))
        sign += k
    null_signs = list(range(sign, sign + 5))

    seq = []
    truth = []  # the plaintext letter each emitted sign stands for ('' null, '_' word gap)
    prev_bound = True
    for ch in plain.lower():
        if ch.isalpha():
            if kind == "nulls" and rng.random() < null_rate:
                seq.append(int(rng.choice(null_signs)))
                truth.append("")
            seq.append(int(rng.choice(letter_signs[ch])))
            truth.append(ch)
            prev_bound = False
        elif spaces and not prev_bound:
            seq.append(BOUND)
            truth.append("_")
            prev_bound = True

    order = None
    if kind == "transposed":
        order = _columnar_order(len(seq), cols, rng)
        seq = [seq[i] for i in order]
        truth = [truth[i] for i in order]

    return {"kind": kind, "signs": seq, "truth": truth, "alphabet": alph,
            "letter_signs": letter_signs, "null_signs": null_signs, "cols": cols, "order": order}


def _columnar_order(n, cols, rng):
    rows = (n + cols - 1) // cols
    grid = list(range(n)) + [None] * (rows * cols - n)
    perm = rng.permutation(cols)
    out = []
    for c in perm:
        for r in range(rows):
            idx = grid[r * cols + c]
            if idx is not None:
                out.append(idx)
    return out


def recovered(decoded_letters, truth):
    """Share of real (non-null) positions the solver got right."""
    good = tot = 0
    for d, t in zip(decoded_letters, truth):
        if t in ("", "_"):
            continue
        tot += 1
        if d == t:
            good += 1
    return good / tot if tot else 0.0
