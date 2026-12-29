"""Round 58, a later check: do the writers who reuse phrases also fit Round 30's far word pairs (7.8, and 3.8 on the harder score)? Made-up books only.

    python -X utf8 -I src/round58_far.py K OF       # the same fresh books as src/round58_check.py, 12 of each writer
    python -X utf8 -I src/round58_far.py            # -> results/round58/far.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round30_core as r30  # noqa: E402
import round46_make4 as make  # noqa: E402
import round51_proof as r51  # noqa: E402
import round58_check as check  # noqa: E402
import round58_clumps as c  # noqa: E402

BANDS = {"far": (4.8, 10.8), "far, harder": (1.8, 5.8)}      # Round 46's allowed gaps, written before Round 58


def far(typed):
    sheet = {p["name"]: (p["quire"], p["bifolio"]) for p in json.loads(make.LAYOUT.read_text(encoding="utf-8"))["pages"]}
    pages = [(sheet[p.name], [w for l in p.lines if l.kind[0] == "P" for w in l.words if "?" not in w]) for p in typed]
    pages = [(s, ws) for s, ws in pages if ws]
    out = {}
    for name, hold in (("far", 1), ("far, harder", 2)):
        b, rng = r30.Book([ws for _, ws in pages], [str(s) for s, _ in pages]), np.random.default_rng(r30.SEED)
        b.hold(hold)
        seen, other = b.count(b.word), [b.count(b.shuffled(rng)) for _ in range(40)]
        out[name] = round(float((seen - np.mean(other)) / np.std(other)), 3)
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1:
        k, of = map(int, sys.argv[1:])
        keep = []
        real, c.r51.pages_of = r51.pages_of, lambda typed: keep.append(typed) or typed
        with (c.OUT / f"far_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
            for kind, m, seed in [(a, m, 5000 + i) for i in range(12) for a, m in check.KINDS][k::of]:
                f.write(json.dumps({"kind": kind, "seed": seed, **far(c.book(kind, m, seed))}) + chr(10))
                f.flush()
    else:
        rows = [json.loads(x) for p in sorted(c.OUT.glob("far_*.jsonl")) for x in p.open(encoding="utf-8")]
        old = {(r["kind"], r["seed"]): r for r in json.loads((c.OUT / "check.json").read_text(encoding="utf-8"))["books"]}
        ok = lambda r: all(a <= r[k] <= b for k, (a, b) in BANDS.items())  # noqa: E731
        out = {"bands": BANDS, "table": {kind: {"books": len(g), "far, lowest middle highest": [round(float(x), 1) for x in np.percentile([r["far"] for r in g], [0, 50, 100])],
                                                 "harder": [round(float(x), 1) for x in np.percentile([r["far, harder"] for r in g], [0, 50, 100])], "fits far": sum(map(ok, g)),
                                                 "fits far and the four": sum(ok(r) and all(check.fits(old[kind, r["seed"]], k) for k in check.BANDS) for r in g)}
                                          for kind, _ in check.KINDS for g in [[r for r in rows if r["kind"] == kind]]}, "books": rows}
        (c.OUT / "far.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")
        print(json.dumps(out["table"], indent=1))
