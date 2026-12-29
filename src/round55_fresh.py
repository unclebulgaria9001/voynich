"""Round 55, second try: the first rule failed its own check, so one half of it is dropped and the rest is tried on fresh made-up books.

    python -X utf8 -I src/round55_fresh.py make K OF     # -> results/round55/fresh_*.jsonl
    python -X utf8 -I src/round55_fresh.py table         # -> results/round55/fresh_table.json and fresh_books.json

What failed: 5 of 40 books with no message "showed" in batch 2, where 2 were allowed. All 7 false alarms of both batches came from the half
"score with all pairs over .11", which gaps in words push up by themselves. None came from the half "score without joined pairs .045 or more".

The new rule, fixed before the fresh books were made:
    a book SHOWS if its score without joined pairs is .045 or more
    a kind "would show" if at least 9 in 10 of its counted books show, in the 80 old books and in the fresh ones; "could hide" if fewer do, in
    both; else "cannot tell"; "not tested" if fewer than 30 fresh books could be counted
    the check stands only if at most 1 in 20 of the fresh books with no message show
Fresh books: new start numbers, and any of the 27 old texts from another place. For each kind books are made until 40 can be counted, 120 at most.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round55_hide as h  # noqa: E402

BATCH, COUNTED, MOST = 3, 40, 120
h.r36.TEXTS["both"] = h.r36.TEXTS["training"] + h.r36.TEXTS["sealed"]
h.SETS = {**h.SETS, BATCH: "both"}


def shows(r):
    return r["without"] >= h.WITHOUT


def read(pattern):
    return [json.loads(x) for p in sorted(h.OUT.glob(pattern)) for x in p.read_text(encoding="utf-8").splitlines()]


def table():
    old, new, out = json.loads((h.OUT / "books.json").read_text(encoding="utf-8")), read("fresh_*.jsonl"), {}
    new.sort(key=lambda r: (list(h.KINDS).index(r["kind"]), r["seed"]))
    for kind in h.KINDS:
        got = {}
        for name, rows in (("old", old), ("fresh", new)):
            mine = [r for r in rows if r["kind"] == kind]
            c = [r for r in mine if "all" in r]
            s = sorted(r["without"] for r in c)
            got[name] = {"books": len(mine), "counted": len(c), "show": sum(map(shows, c)), "lowest, middle, highest": [s[0], s[len(s) // 2], s[-1]] if s else None,
                         "different words, middle": sorted(r["different words"] for r in mine)[len(mine) // 2]}
        o, f = got["old"], got["fresh"]
        high = [g["show"] >= h.SHOW * g["counted"] for g in (o, f)]
        got["says"] = "not tested" if f["counted"] < 30 else "would show" if all(high) else "could hide" if not any(high) else "cannot tell"
        if kind == "no message":
            got["says"] = "the check stands" if f["show"] <= .05 * f["counted"] else "the check fails"
        out[kind] = got
    (h.OUT / "fresh_table.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")
    (h.OUT / "fresh_books.json").write_text("[" + chr(10) + ("," + chr(10)).join(map(json.dumps, new)) + chr(10) + "]" + chr(10), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "table":
        for kind, g in table().items():
            print(f"{kind:62} {g['says']:17}", *(f"{x['show']}/{x['counted']} of {x['books']} {x['lowest, middle, highest']}" for x in (g["old"], g["fresh"])), sep=" | ")
        raise SystemExit
    k, of = map(int, sys.argv[2:4])
    with (h.OUT / f"fresh_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
        for kind in list(h.KINDS)[k::of]:
            counted = 0
            for seed in range(MOST):
                got = h.one(kind, BATCH, seed)
                f.write(json.dumps(got) + chr(10))
                f.flush()
                counted += "all" in got
                if counted == COUNTED:
                    break
