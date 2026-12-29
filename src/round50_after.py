"""Round 50, after the run, made-up books only: can a plain habit with no message give the two leads?

    python -X utf8 -I src/round50_after.py       # -> results/round50/after_run.json

carry     a word with a k or t takes the choice of the one before it, now and then
sections  each section of the book has its own favourite pairs of common words: words inside a line change places towards them
"""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round50_paths as paths  # noqa: E402
import round50_trial as t  # noqa: E402

BOOKS = 10


def carry(pages, share, rng):
    out = []
    for s, ls in pages:
        last, new = None, []
        for ws in ls:
            row = []
            for w in ws:
                got = next((c for c in w if c in "kt"), None)
                if got and last and rng.random() < share:
                    w = w.replace(got, last, 1)
                last = next((c for c in w if c in "kt"), last)
                row.append(w)
            new.append(row)
        out.append((s, new))
    return out


def sections(pages, strength, rng, parts=8):
    """The pages are cut into runs; each run has 40 favourite pairs of its own."""
    top, out = [w for w, _ in Counter(w for _, ls in pages for ws in ls for w in ws if w != "?").most_common(60)], []
    for n, (s, ls) in enumerate(pages):
        if n % max(1, len(pages) // parts) == 0:
            like = {(x, y) for y in rng.sample(top[:10], 5) for x in rng.sample(top, 8) if x != y}
        new = []
        for ws in ls:
            score = lambda q: strength * sum(p in like for p in zip(q, q[1:]))  # noqa: E731
            for _ in range(6 * len(ws) if len(ws) > 3 else 0):
                i, j = sorted(rng.sample(range(1, len(ws) - 1), 2))
                q = ws[:i] + [ws[j]] + ws[i + 1:j] + [ws[i]] + ws[j + 1:]
                gain = score(q) - score(ws)
                if gain >= 0 or rng.random() < math.exp(gain):
                    ws = q
            new.append(ws)
        out.append((s, new))
    return out


if __name__ == "__main__":
    base, out = [t.own("no message", 4000 + i) for i in range(BOOKS)], []
    for share in (0, .05, .1, .2, .3, .4):
        got = [round(paths.k_or_t(carry(p, share, random.Random(f"carry {i} {share}"))), 5) for i, p in enumerate(base)]
        out.append({"habit": "carry", "share": share, "k or t": got})
        print("carry", share, sorted(got)[0], sorted(got)[BOOKS // 2], sorted(got)[-1], flush=True)
    for strength in (0, 1.5, 2.5, 4):
        got = [round(paths.bursts(sections(p, strength, random.Random(f"sections {i} {strength}"))), 5) for i, p in enumerate(base)]
        out.append({"habit": "sections", "strength": strength, "bursts": got})
        print("sections", strength, sorted(got)[0], sorted(got)[BOOKS // 2], sorted(got)[-1], flush=True)
    (t.OUT / "after_run.json").write_text(json.dumps({"what": "made after the run, on made-up books with no message", "books": out}, indent=1) + chr(10), encoding="utf-8", newline="")
