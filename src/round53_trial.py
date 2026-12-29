"""Round 53, the trial: can the joined-word check tell split words from a little true word order? Made-up books only.

    python -I src/round53_trial.py score split|order|both FIRST LAST     # -> results/round53/work_*.jsonl
    python -I src/round53_trial.py check                                 # -> results/round53/trial.json and check.json

split   the third no-message writer of Round 46 (src/round46_make3.py): sometimes he writes a word with a gap in it, where both pieces are
        words he already uses. How often is drawn at random.
order   the same writer without the gaps. Then words inside a line change places so that favourite pairs of common words come together
        more often. The favourites are drawn at random for each book, and so is their strength. This stands for a thin message, or a clerk
        with favourite pairs: the joined form has nothing to do with it.
both    split words and favourite pairs, one laid over the other.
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

OUT = Path(__file__).resolve().parent.parent / "results/round53"


def favourites(rows, strength, rng, rounds=6):
    """Swap words inside a line, first and last word left in place, towards pairs this book likes. How often each word is used stays."""
    top = [w for w, _ in Counter(w for _, _, ws in rows for w in ws).most_common(100)]
    like = {(x, y): rng.gauss(0, strength) for x in top for y in top}
    f = lambda x, y: like.get((x, y), 0.0)  # noqa: E731
    out = []
    for page, line, ws in rows:
        ws = list(ws)
        for _ in range(rounds * len(ws) if len(ws) > 3 else 0):
            i, j = sorted(rng.sample(range(1, len(ws) - 1), 2))
            new = ws[:i] + [ws[j]] + ws[i + 1:j] + [ws[i]] + ws[j + 1:]
            gain = sum(f(new[k], new[k + 1]) - f(ws[k], ws[k + 1]) for k in range(len(ws) - 1))
            if gain >= 0 or rng.random() < math.exp(gain):
                ws = new
        out.append((page, line, ws))
    return out


def one(kind, seed):
    rng = random.Random(f"round 53 {kind} {seed}")
    how = {"split": round(rng.uniform(.3, .9), 2) if kind != "order" else 0.0, "strength": round(rng.uniform(.2, .8), 2) if kind != "split" else 0.0}
    rows = [(a, l, list(ws)) for a, l, ws in make.rows(make.write(530000 + seed, {**make.SETTINGS, "split": how["split"]}))]
    if how["strength"]:
        rows = favourites(rows, how["strength"], rng)
    return {"kind": kind, "seed": seed, "how": how, **joined.score(r51.pages_of(b.typed(rows, f"r53 {kind} {seed}", "first")))}


def check():
    """Books 1 to 60 of each kind gave the marks; books 61 to 120 check them."""
    rows = [json.loads(x) for k in ("split", "order", "both") for p in sorted(OUT.glob(f"work_{k}_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()]
    rows.sort(key=lambda r: (r["kind"], r["seed"]))
    out = {}
    for name, part in (("books the marks came from", range(1, 61)), ("fresh books", range(61, 121))):
        for k in ("split", "order", "both"):
            said = [joined.says(r) for r in rows if r["kind"] == k and r["seed"] in part and joined.BAND[0] <= r.get("all", 0) <= joined.BAND[1]]
            out[f"{name}, {k}"] = {"books in the band": len(said), **{w: said.count(w) for w in ("lead", "cannot tell", "nothing")}}
    (OUT / "check.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="")
    (OUT / "trial.json").write_text("[" + chr(10) + ("," + chr(10)).join(map(json.dumps, rows)) + chr(10) + "]" + chr(10), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "check":
        print(json.dumps(check(), indent=1))
        raise SystemExit
    kind, first, last = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / f"work_{kind}_{first}.jsonl").open("w", encoding="utf-8", newline="") as f:
        for seed in range(first, last + 1):
            f.write(json.dumps(one(kind, seed)) + "\n")
            f.flush()
