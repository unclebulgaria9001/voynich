"""The battery: run the tests we ran on the manuscript on ANY made-up book, and say test by test whether the book answers as the manuscript did.

    python -X utf8 -I src/battery.py run BOOK.json.gz [REPORT.json]     # one book -> a report
    python -X utf8 -I src/battery.py many OUT.jsonl K OF BOOK...        # many books, restart safe
    python -X utf8 -I src/battery.py list                               # the tests, and what the manuscript answered

This file never reads the manuscript. It reads only what is already published about it: the habits' values (round46_habits3.TARGETS) and the
verdicts in results/. A made-up book is a file with "lines": [[page, line, [words]], ...] that uses the manuscript's page and line names
(data/outside/fakebooks/layout.json), as all our writers make.

Two kinds of test, two rules for "the same":
  habit     a figure with the manuscript's value and an allowed gap. The same = inside the gap.
  verdict   a test with a pass mark fixed before it was run on the manuscript. The same = the same word (lead or nothing) under the same rule.
A test the manuscript itself left at "cannot tell" is reported but not counted.
"""
import gzip
import hashlib
import json
import sys
import time
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))

import fakebooks_read as fbr  # noqa: E402  (page objects in the shape the held-back code takes; makes no book here)
# Imported here, at the start: round60_two_apart, once imported, makes every later import of the reading modules fail, and these
# modules import them (only their counting functions are used here; nothing that reads is ever called).
import heldback2_core  # noqa: E402,F401
import heldback_run  # noqa: E402,F401
import round47_run  # noqa: E402,F401
import round46_habits3 as h3  # noqa: E402
import round46_habits4 as h4  # noqa: E402
import round46_make as mk  # noqa: E402

LAYOUT = json.loads(mk.LAYOUT.read_text(encoding="utf-8"))["pages"]


def record(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def fingerprint(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def same_code(frozen):
    """{file: fingerprint} as written in a published record or plan. A family whose code has changed since the manuscript run must not run."""
    wrong = [f for f, want in frozen.items() if fingerprint(f) != want]
    if wrong:
        raise RuntimeError(f"not the code or data the manuscript was run with: {wrong}")


_shaped = {}


def shaped(book):
    """The book as page objects with every kind of line (paragraphs, labels, rings), made once per book."""
    if _shaped.get("book") is not book:
        _shaped.clear()
        _shaped.update(book=book, pages=fbr.as_pages(book))
    return _shaped["pages"]


def load(path):
    """-> {(page, line): [words]}"""
    d = json.load(gzip.open(path)) if str(path).endswith(".gz") else json.loads(Path(path).read_text(encoding="utf-8"))
    return {(p, l): ws for p, l, ws in d["lines"]}


def pages_of(book):
    """[(style, lines of words)] of the running text, page by page, as the rounds take it."""
    out = [(p["language"] or "A", [book[p["name"], l["number"]] for l in p["lines"] if l["count"] and l["kind"][0] == "P" and book.get((p["name"], l["number"]))])
           for p in LAYOUT]
    return [(s, ls) for s, ls in out if ls]


def row(group, test, value, theirs, same, rule, where):
    return {"group": group, "test": test, "this book": value, "the manuscript": theirs, "the same": same, "rule": rule, "where": where}


# ---- the families. Each returns rows; "the same" is True, False, or None (not counted).

def habits(book, pages):
    got = h4.habits(book)
    out = []
    for name, (want, where, gap, kind) in h4.TARGETS.items():
        v = got.get(name)
        if kind == "page shape":
            continue
        same = None if v is None else abs(v - want) <= gap
        out.append(row("habit", name, v, want, same, f"within {gap} of the manuscript's figure", where))
    return out


def round50(book, pages):
    import round50_paths as paths
    marks, theirs = record("results/round50/marks.json"), record("results/round50/result.json")["paths"]
    got = paths.measures(pages)
    out = []
    for m, x in marks.items():
        v = got.get(m)
        mine = "cannot tell" if v is None else "lead" if v > x["mark"] else "nothing"
        out.append(row("verdict", f"Round 50, {m}", v, theirs[m], None if theirs[m] == "cannot tell" or v is None else mine == theirs[m],
                       f"lead if over {x['mark']}, else nothing", "ROUND50-RESULT.md"))
    return out


def round53(book, pages):
    import round53_joined as joined
    theirs = record("results/round53/result.json")["verdict"]
    got = joined.score(pages)
    mine = joined.says(got)
    return [row("verdict", "Round 53, split words make the rest", got.get("without"), theirs, None if theirs == "cannot tell" else mine == theirs,
                "the round's own rule (round53_joined.says)", "ROUND53-RESULT.md")]


def round60(book, pages):
    import round60_two_apart as two
    r = record("results/round60/result.json")
    order = {p["name"]: p["language"] or "A" for p in LAYOUT}
    full = [(order[p["name"]], [book[p["name"], l["number"]] for l in p["lines"] if l["count"] and l["kind"][0] == "P" and book.get((p["name"], l["number"]))]) for p in LAYOUT]
    got = two.figures(full, place=True)
    out = []
    for s, mark in r["marks"].items():
        v = got[s].get("once")
        mine = "cannot tell" if v is None else "lead" if v > mark else "nothing"
        theirs = r["verdicts"][s]
        out.append(row("verdict", f"Round 60, order two words apart, {s}", v, theirs, None if theirs == "cannot tell" or v is None else mine == theirs,
                       f"lead if over {mark}, else nothing", "ROUND60-RESULT.md"))
    return out


def same_verdict(mine, theirs, floor_met=True):
    """None when the manuscript said "cannot tell" or this book has too little to ask (under the test's own floor). Otherwise the same word."""
    if theirs.startswith("cannot tell") or not floor_met:
        return None
    return mine == theirs


def heldback(book, pages):
    """The first held-back plan (HELDBACK-PLAN.md): its seven primary claims on the pages of the 21 leaves it opened, with its own seeds,
    shuffles, floors, Holm over the seven and verdict rule. The rest of the book is not used, as on the manuscript."""
    import heldback_run as h1
    rec = record("results/heldback_results.json")
    same_code({"src/heldback_run.py": rec["script sha256"]})
    if rec["settings"]["primary"] != h1.PRIMARY or rec["settings"]["alpha"] != h1.ALPHA:
        raise RuntimeError("the claims or the error rate are not the published ones")
    fresh, _ = fbr.split(shaped(book))
    got = h1.run_all(fresh, secondary=False)["primary"]
    out = []
    for t in rec["holm"]:                                      # the secondary list had no pass mark: not here
        c, r = t["claim"], got[t["claim"]]
        x = row("verdict", f"Held-back plan 1, {c}: {t['title']}", r["verdict"], t["verdict"],
                same_verdict(r["verdict"], t["verdict"], bool(r.get("floor met"))),
                "confirmed if floor met, direction right and Holm p (over the 7 claims) at most 0.05; see results/heldback_results.json 'verdict rules'",
                "HELDBACK-PLAN.md, results/heldback_results.json")
        x["figures"] = {"value": r.get("value"), "p": r.get("p"), "p Holm": r.get("p Holm"), "floor met": r.get("floor met")}
        out.append(x)
    return out


def heldback2(book, pages):
    """The second held-back plan (HELDBACK2-PLAN.md): sheets, labels, rings, pol, late plant pages, on the same 21 leaves against the
    book's other pages, with the published seed, shuffles, kept tests, open sizes, Holm and verdict rule."""
    import heldback2_core as h2
    import heldback_run as h1                                  # only for its sign splitter, the one the real run used
    rec = record("results/heldback2_results.json")
    same_code({f: rec["frozen files"][f] for f in ("src/heldback2_core.py", "src/sheet_core.py", "data/structure/bifolios.tsv",
                                                   "results/heldback_reserve.json")})
    s = rec["settings"]
    fresh, ref = fbr.split(shaped(book))
    res = h2.run_all(fresh, ref, h2.read_table(ROOT / "data/structure/bifolios.tsv"), h1.glyphs, s["shuffles"], s["seed"], tests=s["kept"])
    mine = h2.verdicts(res, s["kept"], s["open size"])
    out = []
    for t, x in rec["holm and verdicts"].items():
        theirs = x["verdict"]
        if t not in s["kept"]:                                 # H1b: under the power bar, no grade on the manuscript either
            out.append(row("verdict", f"Held-back plan 2, {t}", None, theirs, None, "not graded (dropped before the run)", "HELDBACK2-PLAN.md"))
            continue
        r = res[t]
        y = row("verdict", f"Held-back plan 2, {t}", mine[t]["verdict"], theirs, same_verdict(mine[t]["verdict"], theirs, bool(r.get("floor met"))),
                f"confirmed if floor met and Holm p (over the {len(s['kept'])} kept tests) at most {s['alpha']}; "
                f"not confirmed if the effect is at most half of {s['open size'][t]}", "HELDBACK2-PLAN.md, results/heldback2_results.json")
        y["figures"] = {"effect": r.get("effect"), "p": r.get("p"), "p Holm": mine[t]["p Holm"], "floor met": r.get("floor met")}
        out.append(y)
    return out


def round47(book, pages):
    """Round 47, the first signs of the lines read down the page, with the round's own stream, seed, marks and rule."""
    import numpy as np
    import round47_core as core
    import round47_run as r47                                  # for stream() and SEED only; its reading step is never called
    rec, marks = record("results/round47/result.json"), record("results/round47/marks.json")
    if rec["marks"] != marks:
        raise RuntimeError("the marks file is not the one the manuscript was judged by")
    s = r47.stream(shaped(book))
    got = core.look(s, np.random.default_rng(r47.SEED))
    mine = core.verdict(got, marks)
    x = row("verdict", "Round 47, first signs of the lines hold a message", mine, rec["verdict"], same_verdict(mine, rec["verdict"]),
            "the round's own rule (round47_core.verdict) with results/round47/marks.json", "ROUND47-RESULT.md")
    x["figures"] = {k: round(v, 3) for k, v in got.items()}
    return [x]


# Left out on purpose: Round 51 (two halves alike). The manuscript itself came out "cannot tell" there, so it has no answer to be the same as.
# Also left out: the first held-back plan's secondary list (no pass mark), neighbour repeats (its range was taken from the manuscript's own
# figures, and its verdict is about comparison texts), the list test (exploratory, no plan or mark).
FAMILIES = {"habits": habits, "round50": round50, "round53": round53, "round60": round60,
            "heldback": heldback, "heldback2": heldback2, "round47": round47}


def run(path, only=None):
    book = load(path)
    pages = pages_of(book)
    rows, took, failed = [], {}, {}
    for name, f in FAMILIES.items():
        if only and name not in only:
            continue
        t = time.time()
        try:
            rows += [{**r, "family": name} for r in f(book, pages)]
        except Exception as e:                                         # a family that cannot run on this book is said, never hidden
            failed[name] = f"{type(e).__name__}: {e}"
        took[name] = round(time.time() - t, 1)
    counted = [r for r in rows if r["the same"] is not None]
    sums = {}
    for g in ("habit", "verdict"):
        c = [r for r in counted if r["group"] == g]
        sums[g] = {"the same": sum(r["the same"] for r in c), "counted": len(c), "not counted": sum(r["group"] == g and r["the same"] is None for r in rows)}
    return {"book": Path(path).name, "the same": sum(r["the same"] for r in counted), "counted": len(counted), "by kind": sums,
            "could not run": failed, "seconds": took, "rows": rows}


def show(rep):
    print(f"{rep['book']}: the same as the manuscript on {rep['the same']} of {rep['counted']} counted tests "
          f"(habits {rep['by kind']['habit']['the same']} of {rep['by kind']['habit']['counted']}, verdicts {rep['by kind']['verdict']['the same']} of {rep['by kind']['verdict']['counted']})")
    for name, why in rep["could not run"].items():
        print(f"  COULD NOT RUN {name}: {why}")
    for r in rep["rows"]:
        if r["the same"] is False:
            print(f"  differs: {r['test']}: this book {r['this book']}, the manuscript {r['the manuscript']} ({r['rule']})")


if __name__ == "__main__":
    if sys.argv[1] == "list":
        for name, (want, where, gap, kind) in h4.TARGETS.items():
            if kind != "page shape":
                print(f"habit    {name}: {want} within {gap}  [{where}]")
        for m, v in record("results/round50/result.json")["paths"].items():
            print(f"verdict  Round 50, {m}: {v}")
        print("verdict  Round 53, split words make the rest:", record("results/round53/result.json")["verdict"])
        for m, v in record("results/round60/result.json")["verdicts"].items():
            print(f"verdict  Round 60, order two words apart, {m}: {v}")
        for t in record("results/heldback_results.json")["holm"]:
            print(f"verdict  Held-back plan 1, {t['claim']}: {t['title']}: {t['verdict']}")
        for t, x in record("results/heldback2_results.json")["holm and verdicts"].items():
            print(f"verdict  Held-back plan 2, {t}: {x['verdict']}")
        print("verdict  Round 47, first signs of the lines hold a message:", record("results/round47/result.json")["verdict"])
    elif sys.argv[1] == "run":
        rep = run(sys.argv[2])
        show(rep)
        if len(sys.argv) > 3:
            Path(sys.argv[3]).write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    elif sys.argv[1] == "many":
        out, k, of = Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        part = out.with_name(f"{out.stem}_{k}{out.suffix}")
        done = {json.loads(x)["book"] for x in part.read_text(encoding="utf-8").splitlines()} if part.exists() else set()
        for i, b in enumerate(sys.argv[5:]):
            if i % of != k or Path(b).name in done:
                continue
            rep = run(b)
            show(rep)
            with part.open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(rep, ensure_ascii=False) + "\n")
