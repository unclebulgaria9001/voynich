"""How loose can a word code be before the frozen finder stops seeing it? Made-up books only, a method trial, no verdict.

    python -I src/loose_code.py       # -> results/loose_code/scores.json

The 14 word-code books of Round 48's trial are loosened, then given the manuscript's amount of copying, and typed once.
    several    each word has 2, 4 or 8 code words and the writer picks one at random each time
    forgets    1 word in 4, 2 in 4 or 3 in 4 gets a code word made up on the spot, never used again on purpose
A new code word is the old one with half of its signs (two at least) changed at random.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_finder_text as T  # noqa: E402
import round48_books as b  # noqa: E402
import round48_marks as marks  # noqa: E402

WAYS = [("strict", 1, 0)] + [(f"{k} code words each", k, 0) for k in (2, 4, 8)] + [(f"forgets {int(f * 100)} in 100", 1, f) for f in (.25, .5, .75)]


def loosened(book, codes, forgets, name):
    rng, made = random.Random(f"loose {name} {codes} {forgets}"), {}
    signs = sorted({s for r in book for w in r[2] for s in T.spell(w)})

    def new(w):
        g = list(T.spell(w))
        for k in rng.sample(range(len(g)), min(len(g), max(2, len(g) // 2))):
            g[k] = rng.choice(signs)
        return "".join(g)

    def write(w):
        if forgets and rng.random() < forgets:
            return new(w)
        j = rng.randrange(codes)
        return made.setdefault((w, j), new(w) if j else w)
    return [(p, l, [write(w) for w in ws]) for p, l, ws in book]


if __name__ == "__main__":
    out = {}
    for name in [r["book"] for part in (0, 1) for r in marks.table(part)[(True, "word code")]]:
        base, out[name] = b.rows(name), {}
        for way, k, f in WAYS:
            book = b.changed(loosened(base, k, f, name), b.COPYING, 0, name)
            words = [w for r in book for w in r[2]]
            out[name][way] = {"score": b.running(b.typed(book, name, "first")), "different words": len(set(words))}
        print(name, {w: x["score"] for w, x in out[name].items()}, flush=True)
    for way, *_ in WAYS:
        s = sorted(x[way]["score"] for x in out.values())
        d = sorted(x[way]["different words"] for x in out.values())
        print(f"{way}: lowest {s[0]:.1f} middle {s[len(s) // 2]:.1f} highest {s[-1]:.1f}; under 5.0: {sum(x < 5 for x in s)}; at or under the manuscript's 1.0: {sum(x <= .991 for x in s)} of {len(s)}; different words {d[len(d) // 2]}")
    path = Path(__file__).resolve().parent.parent / "results/loose_code/scores.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, indent=1), encoding="utf-8", newline="")
