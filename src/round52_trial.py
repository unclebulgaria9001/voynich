"""Round 52, the trial: do the strips take habits out and leave word order in? Made-up books only.

    python -I src/round52_trial.py score 0|1|more|habits|order 0..2     # the books the mark comes from -> results/round52/work_*.jsonl
    python -I src/round52_trial.py mark                                 # -> results/round52/mark.json
    python -I src/round52_trial.py score 2|fresh|habits2|order2 0..2    # books that had no part in the mark
    python -I src/round52_trial.py check                                # -> results/round52/check.json and trial.json

0, 1, 2 and more are the books of Round 51's trial. "habits" are 90 books of words with no order at all, by a writer who has every known
habit at a strength drawn at random: two styles, five sections, page moods, repeats, look-alikes, a tie between the last two and first
two signs, and places in the line. "order" is the same writer with a true habit between whole words on top: it stands in for a message.
"fresh" are word codes of the same old texts from another stretch of each. "habits2" and "order2" are new books by the same writer.
The writer comes from the review of Round 51 (results/round51/review/sim.py).
"""
import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round48_books as b  # noqa: E402
import round51_proof as r51  # noqa: E402
import round51_trial as t51  # noqa: E402
import round52_strips as strips  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COVERED = ("word code", "sign groups, spaces real", "sign groups, spaces ignored", "syllables", "list over lines", "message in filler, 100%",
           "many signs, copying clerk")
LEVEL, SHARE, MOST_WRONG = "1500", .8, .05     # the mark is this share of the lowest covered book; the check allows this share on the wrong side
OUT, LEVELS, SIGNS = ROOT / "results/round52", (1000, 1500), "oedaiklrty"


def writer():
    spec = importlib.util.spec_from_file_location("sim", ROOT / "results/round51/review/sim.py")
    sim = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sim)
    return sim


def habit_book(seed, order):
    r = np.random.default_rng([20261252, seed])
    how = dict(sty=r.uniform(0, 1.5), sec=r.uniform(0, 1), page=r.uniform(0, 1), repeat=r.uniform(0, .05), family=r.uniform(0, .03),
               two_sign=r.uniform(0, .8), place=r.uniform(1, 10), order=order * r.uniform(1.5, 4))
    new = lambda w: "".join(SIGNS[int(c)] if c.isdigit() else "a" if c == "x" else c for c in w)  # noqa: E731
    return [(s, [[new(w) for w in ws] for ws in ls]) for s, ls, _ in writer().book(5200 + seed, **how)], {k: round(float(v), 2) for k, v in how.items()}


def jobs(part):
    if part[:5] in ("habit", "order"):
        order, first, many = part[:5] == "order", 200 if part[-1] == "2" else 0, 45 if part == "order" else 90 if part == "habits" else 60 if part == "habits2" else 30
        for i in range(first, first + many):
            yield f"{part}_{i:03}", order, "every habit" + (", and word order" if order else ""), lambda i=i: habit_book(i, int(order))
        return
    if part == "fresh":
        yield from fresh()
        return
    ans = b.proof.truth()
    for n, make in t51.books(part):
        a = ans.get(n)
        kind = "word code, " + n.split(" | ", 1)[1] if a is None else b.fd.label(a)
        yield n, a is None or a["message"], kind, lambda n=n, m=make: (r51.pages_of(b.typed(m(), n, "first")), None)


def fresh():
    """Round 51's word codes again, from the start of each text instead of its end. Only texts long enough for both."""
    import round36_books as r36
    import small_language as sl
    shape = b.rows("book_001")
    need = sum(len(r[2]) for r in shape)
    for name in [t for part in ("training", "sealed") for t in r36.TEXTS[part]]:
        words = r36.book_words(name)
        if len(words) < 2 * need:
            continue
        words, forms = words[:need], sl.bank(name)
        for stock, names, slips in (("all", 1, 0), (1000, 1, .25), (1000, 4, 0), (1000, 4, .25), (300, 4, .5)):
            yield (f"{name} | fresh | {stock} | {names} | {slips}", True, f"word code, {stock} | {names} | {slips}",
                   lambda s=stock, n=names, z=slips, w=words, fo=forms, t=name: (r51.pages_of(b.typed(b.changed(sl.written(sl.cut_down(w, s), shape, fo, n, z, t + " fresh"), b.COPYING, 0, f"r52 {t}"), t, "first")), None))


def load(*parts):
    return [json.loads(x) for p in parts for k in range(3) for x in (OUT / f"work_{p}_{k}.jsonl").read_text(encoding="utf-8").splitlines()]


def last(g):
    return g["alike"][LEVEL][strips.STRIPS[-1]]


def covered(g):
    return g["kind"].split(",")[0] == "word code" or g["kind"] in COVERED


def mark():
    got = [g for g in load("0", "1", "more", "habits", "order") if LEVEL in g["alike"]]
    yes, no = [last(g) for g in got if covered(g)], [last(g) for g in got if not g["message"]]
    out = {"pairs in each half": int(LEVEL), "mark": round(SHARE * min(yes), 4), "covered books": len(yes), "lowest covered": min(yes),
           "books with no message": len(no), "of these at or over the mark": sum(x >= SHARE * min(yes) for x in no)}
    (OUT / "mark.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="")
    return out


def check():
    m = json.loads((OUT / "mark.json").read_text(encoding="utf-8"))["mark"]
    new = [g for g in load("2", "fresh", "habits2", "order2") if LEVEL in g["alike"]]
    yes, empty = [g for g in new if covered(g)], [g for g in new if g["kind"] == "every habit"]
    out = {"new covered books": len(yes), "of these under the mark": sum(last(g) < m for g in yes),
           "new books with every habit": len(empty), "of these at or over the mark": sum(last(g) >= m for g in empty)}
    out["holds"] = out["of these under the mark"] <= MOST_WRONG * len(yes) and out["of these at or over the mark"] <= MOST_WRONG * len(empty)
    (OUT / "check.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="")
    rows = [{"set": p, "message": g["message"], "kind": g["kind"], "how": g["how"], "pairs": g["pairs"], "alike": g["alike"]}
            for p in ("0", "1", "more", "habits", "order", "2", "fresh", "habits2", "order2") for g in load(p)]
    rows.sort(key=lambda r: (r["set"], r["message"], r["kind"], r["pairs"]))          # no book names: they would give away the sealed answers
    lines = ("," + chr(10)).join(map(json.dumps, rows))
    (OUT / "trial.json").write_text("[" + chr(10) + lines + chr(10) + "]" + chr(10), encoding="utf-8", newline="")
    return out


def run(part, k=0):
    path = OUT / f"work_{part}_{k}.jsonl"
    done = {json.loads(x)["book"] for x in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
    with path.open("a", encoding="utf-8", newline="") as f:
        for i, (name, message, kind, make) in enumerate(jobs(part)):
            if i % 3 == k and name not in done:
                pages, how = make()
                f.write(json.dumps({"book": name, "message": message, "kind": kind, "how": how, **strips.score(pages, LEVELS)}) + chr(10))
                f.flush()


if __name__ == "__main__":
    if sys.argv[1] == "score":
        run(sys.argv[2], int(sys.argv[3]))
    else:
        print(json.dumps({"mark": mark, "check": check}[sys.argv[1]](), indent=1))
