"""Round 56: does Round 53's rule take a few strong favourite pairs for split words? Made-up books only.

    python -X utf8 -I src/round56_pairs.py K OF      # -> results/round56/work_*.jsonl
    python -X utf8 -I src/round56_pairs.py table     # -> results/round56/pairs.json

The review of Round 56 found this in 8 books. Here it is tried again on 120 new ones. The writer has no message and splits no word. He likes
40 pairs of words: 5 of his 10 commonest words each like to stand after 8 of the 60 commonest. Words inside a line change places towards
those pairs, the more so the higher `strength` is.
"""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round46_make3 as make  # noqa: E402
import round48_books as b  # noqa: E402
import round51_proof as r51  # noqa: E402
import round53_joined as joined  # noqa: E402

OUT, STRENGTHS = Path(__file__).resolve().parent.parent / "results/round56", (.5, 1.0, 1.5)


def rows_of(seed, strength):
    rng = random.Random(f"r56 pairs {seed} {strength}")
    rows = [(a, l, list(ws)) for a, l, ws in make.rows(make.write(560000 + seed, {**make.SETTINGS, "split": 0.0}))]
    top = [w for w, _ in Counter(w for r in rows for w in r[2]).most_common(60)]
    like = {(x, y): strength for y in rng.sample(top[:10], 5) for x in rng.sample(top, 8) if x != y}
    f = lambda x, y: like.get((x, y), 0.0)  # noqa: E731
    out = []
    for page, line, ws in rows:
        for _ in range(6 * len(ws) if len(ws) > 3 else 0):
            i, j = sorted(rng.sample(range(1, len(ws) - 1), 2))
            new = ws[:i] + [ws[j]] + ws[i + 1:j] + [ws[i]] + ws[j + 1:]
            gain = sum(f(new[k], new[k + 1]) - f(ws[k], ws[k + 1]) for k in range(len(ws) - 1))
            if gain >= 0 or rng.random() < math.exp(gain):
                ws = new
        out.append((page, line, ws))
    return out


def pages_of(seed, strength):
    return r51.pages_of(b.typed(rows_of(seed, strength), f"r56 pairs {seed}", "first"))


def table():
    rows, out = [json.loads(x) for p in sorted(OUT.glob("work_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()], {}
    for s in STRENGTHS:
        g = [r for r in rows if r["strength"] == s]
        band = [r for r in g if joined.BAND[0] <= r.get("all", 0) <= joined.BAND[1]]
        out[str(s)] = {"books": len(g), "in Round 53's band": len(band), **{w: sum(joined.says(r) == w for r in band) for w in ("lead", "cannot tell", "nothing")}}
    (OUT / "pairs.json").write_text(json.dumps({"table": out, "books": sorted(rows, key=lambda r: (r["strength"], r["seed"]))}, indent=1) + chr(10), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "table":
        print(json.dumps(table(), indent=1))
        raise SystemExit
    k, of = int(sys.argv[1]), int(sys.argv[2])
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / f"work_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
        for seed in range(k, 40, of):
            for s in STRENGTHS:
                f.write(json.dumps({"seed": seed, "strength": s, **joined.score(pages_of(seed, s))}) + chr(10))
                f.flush()
