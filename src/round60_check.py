"""Round 60, the last check before the plan: made-up books only. Reads no page of the manuscript.

    python -X utf8 -I src/round60_check.py K OF       # share K of OF: 40 new books of each writer with no message -> results/round60/work_check_K.jsonl
    python -X utf8 -I src/round60_check.py table      # -> results/round60/rule.json

The trial (src/round60_two_apart.py) showed that three counts do nearly all the work: "order", two apart, for the whole word, for its first sign and
for its last sign. So the rule uses only those three. Their marks sit just above the highest of the 960 books with no message of the trial, the two
writers made to look like taking turns included. They were fixed before the books of this file were made.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round60_two_apart as two  # noqa: E402
import round46_make5 as five  # noqa: E402

MARKS = {"whole word": .55, "first sign": 5.5, "last sign": 3.6}
FIRST, BOOKS = 640000, 40
CAREFUL = {**five.SETTINGS, "care": .84, "odd": .78, "steep": 1.02, "bare": 1.21, "use heart": .25, "new on slip": .34, "tie": 2.5, "remember": .19, "use slip": .69,
           "change": {"A": .72, "B": .89}, "look back": {"A": .25, "B": .16}}
WRITERS = (*two.EMPTY, *two.STRESS, "the fifth writer, with a careful hand")


def over(figures):
    return [s for s, m in MARKS.items() if figures[s]["order"] is not None and figures[s]["order"] > m]


def book(kind, seed):
    if kind == WRITERS[-1]:
        return two.finished(five.rows(five.write(seed, CAREFUL)), f"round 60 {kind} {seed}")
    return two.empty(kind, seed)


def table():
    new = [json.loads(x) for p in sorted(two.OUT.glob("work_check_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()]
    out = {"marks": MARKS, "new books with no message, over any mark": {}, "fresh books with a message, over any mark": []}
    for k in WRITERS:
        g = [r["figures"] for r in new if r["kind"] == k]
        out["new books with no message, over any mark"][k] = {"books": len(g), "over": sum(bool(over(f)) for f in g), "by which": dict(Counter(s for f in g for s in over(f))), "highest": {s: max(f[s]["order"] for f in g) for s in MARKS}}
    cells = {}
    for r in two.read("fresh"):
        if r["share"]:
            cells.setdefault((r["kind"], r["group"], r["share"]), []).append(r["figures"])
    for (k, g, s), v in sorted(cells.items(), key=lambda x: (list(two.KINDS).index(x[0][0]), two.GROUPS.index(x[0][1]), -x[0][2])):
        n = sum(bool(over(f)) for f in v)
        out["fresh books with a message, over any mark"].append({"kind": k, "text": g, "share of the pages": s, "books": len(v), "over": n, "says": "would show" if n >= .9 * len(v) else "can hide"})
    (two.OUT / "rule.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "table":
        t = table()
        print(*t["new books with no message, over any mark"].items(), sep="\n")
        for r in t["fresh books with a message, over any mark"]:
            print(*r.values(), sep=" | ")
        raise SystemExit
    k, of = map(int, sys.argv[1:3])
    with (two.OUT / f"work_check_{k}.jsonl").open("x", encoding="utf-8", newline="") as f:
        for seed in range(BOOKS):
            if seed % of == k:
                for kind in WRITERS:
                    f.write(json.dumps({"kind": kind, "seed": seed, "figures": two.figures(book(kind, FIRST + seed))}) + "\n")
                    f.flush()
