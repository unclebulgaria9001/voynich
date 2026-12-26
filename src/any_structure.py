"""Generic structure description for ANY text (step 4 of mystery-text-run-all), for the blind benchmark run.

A text is `lines`: pages -> lines -> words (one character per sign). No Voynich sign, no A/B split.

- frozen(): the ten frozen measures of measures.py (M1-M10) with a small number of shuffles. The ones used here:
  M2 the tie between neighbouring WORDS (word identity), M3 the tie last sign -> first sign of the next word,
  M4 that tie across a line end as a share of M3, M5 how well signs predict a space, M8 share of words seen
  once, M10 near copies (one sign away from one of the 10 words before) above a whole-text shuffle.
- rigidity(): how strongly a sign's place in the word (alone, first, middle, last) is fixed, as a share of the
  sign entropy.
- line_edges(): do line-first and line-last words differ from the rest (first-sign and last-sign distributions),
  against words moved at random inside their page.
- page_change(): the strongest single split of the text into a front part and a back part (sign counts), against
  page order shuffles. A text made of two different kinds shows a split far above its shuffles.
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measures as m  # noqa: E402  frozen, imported only
from any_cipher_checks import by_line, entropy, flat  # noqa: E402

# The pass marks actually used are all in any_bench_run.MARK (one place), set from the calibration files.
MARKS = None


def frozen(lines, n=5, seed=1):
    t = m.from_words(lines, signs=list)
    return m.measure_all(t, n=n, seed=seed)


def rigidity(lines):
    rows = []
    for w in flat(lines):
        if len(w) == 1:
            rows.append((w, "alone"))
            continue
        for i, ch in enumerate(w):
            rows.append((ch, "first" if i == 0 else "last" if i == len(w) - 1 else "middle"))
    hs = entropy(Counter(s for s, _ in rows).values())
    hp = entropy(Counter(p for _, p in rows).values())
    hsp = entropy(Counter(rows).values())
    return float((hs + hp - hsp) / hs) if hs else 0.0


def _js(c1, c2):
    keys = set(c1) | set(c2)
    p = np.array([c1.get(k, 0) for k in keys], dtype=float) + 0.5
    q = np.array([c2.get(k, 0) for k in keys], dtype=float) + 0.5
    p, q = p / p.sum(), q / q.sum()
    mm = (p + q) / 2
    return float(0.5 * (p * np.log2(p / mm)).sum() + 0.5 * (q * np.log2(q / mm)).sum())


def _edge_js(lines):
    first = Counter(line[0][0] for line in by_line(lines) if line and line[0])
    last = Counter(line[-1][-1] for line in by_line(lines) if line and line[-1])
    rest_first = Counter(w[0] for line in by_line(lines) for w in line[1:] if w)
    rest_last = Counter(w[-1] for line in by_line(lines) for w in line[:-1] if w)
    return _js(first, rest_first), _js(last, rest_last)


def line_edges(lines, shuffles=10, seed=3):
    rng = np.random.default_rng(seed)
    real = _edge_js(lines)
    base = []
    for _ in range(shuffles):
        out = []
        for page in lines:
            words = [w for line in page for w in line]
            perm = list(rng.permutation(len(words)))
            it = iter(perm)
            out.append([[words[next(it)] for _ in line] for line in page])
        base.append(_edge_js(out))
    base = np.array(base)
    return {"line-start excess (bits)": real[0] - float(base[:, 0].mean()),
            "line-end excess (bits)": real[1] - float(base[:, 1].mean()),
            "line-start shuffle sd": float(base[:, 0].std()), "line-end shuffle sd": float(base[:, 1].std())}


def _page_counts(lines):
    return [Counter(ch for line in page for w in line for ch in w) for page in lines]


def _best_split(counts, edge=3):
    best, at = 0.0, None
    for k in range(edge, len(counts) - edge + 1):
        a, b = Counter(), Counter()
        for c in counts[:k]:
            a.update(c)
        for c in counts[k:]:
            b.update(c)
        js = _js(a, b)
        if js > best:
            best, at = js, k
    return best, at


def page_change(lines, shuffles=40, seed=5):
    counts = [c for c in _page_counts(lines) if c]
    if len(counts) < 8:
        return {"pages": len(counts), "note": "too few pages"}
    real, at = _best_split(counts)
    rng = np.random.default_rng(seed)
    base = []
    for _ in range(shuffles):
        perm = rng.permutation(len(counts))
        base.append(_best_split([counts[i] for i in perm])[0])
    base = np.array(base)
    z = (real - base.mean()) / (base.std() + 1e-12)
    return {"pages": len(counts), "best split JS (bits)": real, "split after page": at, "shuffle mean": float(base.mean()),
            "shuffle sd": float(base.std()), "z": float(z)}


def describe(lines, n=5):
    return {"frozen": frozen(lines, n=n), "rigidity": rigidity(lines), "line edges": line_edges(lines),
            "page change": page_change(lines)}
