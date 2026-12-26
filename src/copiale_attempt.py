"""ATTEMPT: a bounded homophonic-substitution hill climb on the Copiale cipher, against German letter statistics.

    python -I -X utf8 src/copiale_attempt.py data/copiale/copiale.txt --seed 1 [--steps 400000]
    python -I -X utf8 src/copiale_attempt.py data/copiale/copiale.txt --null --seed 1     # signs shuffled
    python -I -X utf8 src/copiale_attempt.py --summary

Reads the cipher transcription's OPEN pages (explore + check; the held-back quarter is left out) and the German
shelf book (Tucher's building-works book, 1464, data/compare/german_1464_building*.txt, public domain). Never reads
the deciphered file.

Method (generic; nothing here is taken from the solvers' paper):
- Plain alphabet: the 26 letters and the word space (27 symbols). Spaces are allowed as a plain symbol because the
  transcription has no word breaks: if the writer hid the spaces inside the signs, some signs will map to space;
  if spaces were simply dropped, the climb is free not to use it.
- Every sign may map to any symbol (several signs to one letter: homophonic). No sign is forced to be used.
- Score: sum of log P(letter | three letters before) over the decoded open text (letter 4-grams, interpolated with
  3-grams and 2-grams, from the German book with every non-letter turned into a space).
- Search: simulated annealing, one sign changed at a time (sometimes two signs swapped), score change computed only
  on the 4-gram windows the sign touches. Fixed budget: --steps per seed, the same for every seed.
- Null: the same climb on the same signs shuffled into random order (word lengths are not involved).
- Blind self-check, before any answer is seen: split the decoded text on spaces and count words of 3+ letters found
  in the German book's word list, against the null.
Outputs results/copiale_attempt_seed<N>.json (key, score, check numbers, first 300 decoded letters).
"""
import argparse
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from any_loader import load  # noqa: E402
from loader import ROOT  # noqa: E402

ALPHA = " abcdefghijklmnopqrstuvwxyz"
K = len(ALPHA)
GERMAN = [ROOT / "data" / "compare" / "german_1464_building.txt",
          ROOT / "data" / "compare" / "german_1464_building.train.txt"]
RESULTS = ROOT / "results"


def german_text():
    raw = " ".join(p.read_text(encoding="utf-8") for p in GERMAN).lower()
    return " ".join("".join(ch if ch in ALPHA[1:] else " " for ch in raw).split())


def model(text):
    ids = np.array([ALPHA.index(c) for c in text], dtype=np.int64)
    n4 = np.zeros((K,) * 4)
    np.add.at(n4, (ids[:-3], ids[1:-2], ids[2:-1], ids[3:]), 1)
    n3 = n4.sum(axis=0)                     # (b, c, d)
    n2 = n3.sum(axis=0)                     # (c, d)
    n1 = n2.sum(axis=0) + 1                 # (d)
    p1 = n1 / n1.sum()
    p2 = (n2 + p1[None, :]) / (n2.sum(axis=1, keepdims=True) + 1)
    p3 = (n3 + 2 * p2[None, :, :]) / (n3.sum(axis=2, keepdims=True) + 2)
    p4 = (n4 + 3 * p3[None, :, :, :]) / (n4.sum(axis=3, keepdims=True) + 3)
    words = Counter(text.split())
    return np.log(p4).reshape(-1), words


def open_stream(path):
    pages = load(path, "open", signs="sep:|")
    back = {v: k for k, v in pages.signs.items()}
    stream = [back[ch] for p in pages for l in p.lines if l.kind[:1] == "P" for w in l.words for ch in w]
    return stream


class Climb:
    def __init__(self, stream, logp, rng):
        self.signs = [s for s, _ in Counter(stream).most_common()]
        self.sid = {s: i for i, s in enumerate(self.signs)}
        self.x = np.array([self.sid[s] for s in stream], dtype=np.int64)
        self.n = len(self.signs)
        self.logp = logp
        self.rng = rng
        self.pos = [np.flatnonzero(self.x == i) for i in range(self.n)]
        L = len(self.x)
        self.windows = []
        for p in self.pos:                                        # 4-gram windows (start index) touching the sign
            w = (p[:, None] + np.arange(-3, 1)[None, :]).reshape(-1)
            self.windows.append(np.unique(w[(w >= 0) & (w <= L - 4)]))

    def wscore(self, key, starts):
        d = key[self.x]
        a, b, c, e = d[starts], d[starts + 1], d[starts + 2], d[starts + 3]
        return self.logp[((a * K + b) * K + c) * K + e].sum()

    def total(self, key):
        return self.wscore(key, np.arange(len(self.x) - 3))

    def run(self, steps, t0=40.0):
        rng = self.rng
        freq = np.exp(self.logp.reshape((K,) * 4)).sum(axis=(0, 1, 2))
        freq = freq / freq.sum()
        key = rng.choice(K, size=self.n, p=freq)
        cur = self.total(key)
        best, best_key = cur, key.copy()
        for step in range(steps):
            T = t0 * (1 - step / steps) + 1e-3
            i = int(rng.integers(self.n))
            if rng.random() < 0.15:                                  # swap two signs' letters
                j = int(rng.integers(self.n))
                if key[i] == key[j]:
                    continue
                starts = np.union1d(self.windows[i], self.windows[j])
                old = self.wscore(key, starts)
                key[i], key[j] = key[j], key[i]
                delta = self.wscore(key, starts) - old
                if delta >= 0 or rng.random() < math.exp(delta / T):
                    cur += delta
                else:
                    key[i], key[j] = key[j], key[i]
            else:
                new = int(rng.integers(K))
                if new == key[i]:
                    continue
                starts = self.windows[i]
                old_l = key[i]
                old = self.wscore(key, starts)
                key[i] = new
                delta = self.wscore(key, starts) - old
                if delta >= 0 or rng.random() < math.exp(delta / T):
                    cur += delta
                else:
                    key[i] = old_l
            if cur > best:
                best, best_key = cur, key.copy()
        return best_key, float(self.total(best_key))


def found_share(text, words):
    ws = [w for w in text.split() if len(w) >= 3]
    return sum(w in words for w in ws) / max(1, len(ws)), len(ws)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--steps", type=int, default=400000)
    ap.add_argument("--null", action="store_true")
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args()
    if a.summary:
        rows = []
        for p in sorted(RESULTS.glob("copiale_attempt_*seed*.json")):
            r = json.loads(p.read_text(encoding="utf-8"))
            rows.append({k: r[k] for k in ("run", "seed", "steps", "score per sign", "words found (3+ letters)",
                                           "space share", "seconds")})
        out = RESULTS / "copiale_attempt_summary.json"
        out.write_text(json.dumps(rows, indent=1), encoding="utf-8", newline="\n")
        for r in rows:
            print(r)
        return
    t0 = time.time()
    rng = np.random.default_rng(1000 + a.seed)
    logp, words = model(german_text())
    stream = open_stream(a.file)
    if a.null:
        stream = list(np.random.default_rng(7).permutation(np.array(stream, dtype=object)))
    c = Climb(stream, logp, rng)
    key, score = c.run(a.steps)
    text = "".join(ALPHA[k] for k in key[c.x])
    fs, nw = found_share(text, words)
    run = "null" if a.null else "real"
    rec = {"run": run, "seed": a.seed, "steps": a.steps, "signs": c.n, "open signs": len(c.x),
           "score per sign": score / (len(c.x) - 3), "words found (3+ letters)": fs, "words counted": nw,
           "space share": text.count(" ") / len(text),
           "key": {s: ALPHA[key[i]] for i, s in enumerate(c.signs)},
           "first 300 decoded": text[:300], "seconds": round(time.time() - t0, 1),
           "made": time.strftime("%Y-%m-%d")}
    out = RESULTS / f"copiale_attempt_{run}_seed{a.seed}.json"
    out.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    print({k: rec[k] for k in ("run", "seed", "score per sign", "words found (3+ letters)", "space share", "seconds")})
    print(rec["first 300 decoded"])


if __name__ == "__main__":
    main()
