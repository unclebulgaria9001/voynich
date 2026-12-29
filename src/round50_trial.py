"""Round 50, the trial of the finder along hidden paths (src/round50_paths.py). Made-up books only; reads nothing of the manuscript.

    python -X utf8 -I src/round50_trial.py make marks|check|final K OF     # -> results/round50/second_*.jsonl
    python -X utf8 -I src/round50_trial.py marks                      # -> results/round50/marks.json
    python -X utf8 -I src/round50_trial.py final                      # -> results/round50/check.json and books.json

The rules, fixed before these books were made:
    Books with no message: 60 by our own writer, 100 by the eight methods of Round 36, and 60 by our writer with an odd habit turned up
    (short after long, like endings, shunned fronts, copied pairs, or 40 strong favourite pairs), for the marks, and as many others for the check.
    Every book has 10 to 20 in 100 of its splittable words written with a gap, as in Round 55.
    The odd habits and the gaps in all books came in after the two reviews of Round 56. The first start of this trial was stopped for that, and
    its figures (results/round50/work_*) are not used.
    Mark of each measure: over all the marks books with no message, the highest figure, or the middle plus three and a half spreads if that is higher.
    The finder passes only if at most 1 in 10 of the check books with no message is over ANY mark, for each of the three groups apart.
    A measure covers a kind of message if at least 9 in 10 of 40 check books of that kind are over its mark.

The finder failed that first check: 7 of the 60 books with an odd habit were over a mark (results/round50/first_*.json). What was changed, and then
fixed before the "final" books were made:
    "few letters" is dropped. It gave 3 of the 7 false alarms and covered no kind that another measure does not.
    Each mark is worked out in the same way, but from all 440 books with no message, marks and check together.
    The final books are new: 60 by our writer, 100 with an odd habit, 60 of each of the four hidden paths and 40 of each of 8 plain kinds. The 100
    books by the methods of Round 36 are the ones the first check used, copied and split anew: there are no others that are open.
    The rules for passing and for covering a kind are the same. If it fails again, it is not run on the manuscript.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder as fd  # noqa: E402
import round48_books as b  # noqa: E402
import round50_paths as paths  # noqa: E402
import round51_proof as r51  # noqa: E402
import round55_fresh as fresh  # noqa: E402
import round56_pairs as pairs  # noqa: E402
import round55_hide as h  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results/round50"
KINDS, NAMES = [k for k in h.KINDS if k != "no message"], ("every other", "down", "line starts", "bursts", "k or t")
FIRST = {"marks": 1000, "check": 2000, "final": 3000}
PATHS = ("word code in every other word", "word code, read down the columns", "word code in the first word of each line", "spelling choice, k or t")
PLAIN = ("word code, one code word each", "word code, two code words each", "word code, a new code word 1 time in 4", "small language, 1,000 words, 1 in 4 misspelt", "list over several lines",
         "two-letter pieces, one code word each", "two-letter pieces, as many code words as the book has", "two-letter pieces, word ends ignored, as many as the book has")
HABITS = {"short after long": {"rhythm": 1.0}, "like endings": {"echo end": 1.9}, "shunned fronts": {"echo front": -1.5}, "copied pairs": {"phrase": .07}}   # as in results/round53/after_run.json


def gaps(rows, name):
    rng = random.Random(f"r50 gaps {name}")
    return h.gapped(rows, rng.uniform(.10, .20), rng)


def odd(kind, seed):
    if kind == "favourite pairs":
        return r51.pages_of(b.typed(gaps(pairs.rows_of(seed, 1.5), f"{kind} {seed}"), f"r50 {kind} {seed}", "first"))
    rows = [(a, l, list(w)) for a, l, w in h.make.rows(h.make.write(570000 + seed, {**h.make.SETTINGS, "split": 0.0, **HABITS[kind]}))]
    return r51.pages_of(b.typed(gaps(rows, f"{kind} {seed}"), f"r50 {kind} {seed}", "first"))


def own(kind, seed):
    """One book of Round 55, given to the measures in place of Round 55's own score."""
    box = {}
    h.joined.score = lambda pages: box.setdefault("pages", pages) and {}
    h.one(kind, fresh.BATCH, seed)
    return box["pages"]


def others(part):
    """The 200 open training books of Round 36 with no message: every second one for the marks, the rest for the check."""
    got = [g for p in sorted((fd.ROOT / "data/round36/training_answers").glob("*")) for g in map(json.loads, p.read_text(encoding="utf-8").splitlines()) if not g["message"]]
    for g in got[(part != "marks")::2]:
        yield g["kind"], g["book"]


def other_book(name, part):
    again = " final" if part == "final" else ""
    rows = [(a, l, w.split(" ")) for a, l, w in (r.split("\t") for r in (fd.TRAIN / f"{name}.tsv").read_text(encoding="utf-8").splitlines())]
    return r51.pages_of(b.typed(gaps(b.changed(rows, b.COPYING, 0, f"r50 {name}{again}"), name + again), f"r50 {name}{again}", "first"))


def jobs(part):
    for i in range(60):
        yield "ours", "no message", FIRST[part] + i, lambda i=i: own("no message", FIRST[part] + i)
    for i in range(20 if part == "final" else 12):
        for kind in (*HABITS, "favourite pairs"):
            yield "odd habits", kind, FIRST[part] + i, lambda k=kind, i=i: odd(k, FIRST[part] + i)
    for kind, name in others(part):
        yield "others", kind, name, lambda n=name: other_book(n, part)
    if part == "check":
        for i in range(40):
            for kind in KINDS:
                yield "message", kind, FIRST[part] + i, lambda k=kind, i=i: own(k, FIRST[part] + i)


    if part == "final":
        for i in range(60):
            for kind in PATHS + PLAIN * (i < 40):
                yield "message", kind, FIRST[part] + i, lambda k=kind, i=i: own(k, FIRST[part] + i)


def load(part):
    """A few books have no pairs on a path. The programs that made them wrote NaN there; it is read as no figure."""
    return [json.loads(x, parse_constant=lambda _: None) for p in sorted(OUT.glob(f"second_{part}_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()]


def marks():
    rows, out = load("marks") + [r for r in load("check") if r["who"] != "message"], {}
    for m in NAMES:
        v = np.array([r[m] for r in rows if r[m] is not None])
        spread = 1.4826 * np.median(np.abs(v - np.median(v)))
        out[m] = {"mark": round(float(max(v.max(), np.median(v) + 3.5 * spread)), 5), "middle": round(float(np.median(v)), 5), "highest": float(v.max()), "books": len(v)}
    (OUT / "marks.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")
    return out


def final():
    M = {m: x["mark"] for m, x in json.loads((OUT / "marks.json").read_text(encoding="utf-8")).items()}
    rows, out = load("final"), {"no message": {}, "message": {}}
    over = lambda r, m: r[m] is not None and r[m] > M[m]  # noqa: E731
    for who in ("ours", "others", "odd habits"):
        g = [r for r in rows if r["who"] == who]
        out["no message"][who] = {"books": len(g), "over any mark": sum(any(over(r, m) for m in NAMES) for r in g), **{m: sum(over(r, m) for r in g) for m in NAMES}}
    out["passes"] = all(x["over any mark"] <= .1 * x["books"] for x in out["no message"].values())
    for kind in PATHS + PLAIN:
        g = [r for r in rows if r["who"] == "message" and r["kind"] == kind]
        got = {m: sum(over(r, m) for r in g) for m in NAMES}
        out["message"][kind] = {"books": len(g), **got, "covered by": [m for m in NAMES if g and got[m] >= .9 * len(g)]}
    (OUT / "check.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")
    rows = load("marks") + load("check") + rows
    (OUT / "books.json").write_text("[" + chr(10) + ("," + chr(10)).join(map(json.dumps, rows)) + chr(10) + "]" + chr(10), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] != "make":
        print(json.dumps({"marks": marks, "final": final}[sys.argv[1]](), indent=1))
        raise SystemExit
    part, k, of = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / f"second_{part}_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
        for i, (who, kind, name, make) in enumerate(jobs(part)):
            if i % of == k:
                f.write(json.dumps({"set": part, "who": who, "kind": kind, "book": name, **paths.measures(make())}) + chr(10))
                f.flush()
