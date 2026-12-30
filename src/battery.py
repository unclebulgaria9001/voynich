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
import json
import sys
import time
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))

import round46_habits3 as h3  # noqa: E402
import round46_habits4 as h4  # noqa: E402
import round46_make as mk  # noqa: E402

LAYOUT = json.loads(mk.LAYOUT.read_text(encoding="utf-8"))["pages"]


def record(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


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


# Left out on purpose: Round 51 (two halves alike). The manuscript itself came out "cannot tell" there, so it has no answer to be the same as.
FAMILIES = {"habits": habits, "round50": round50, "round53": round53, "round60": round60}


def run(path, only=None):
    book = load(path)
    pages = pages_of(book)
    rows, took, failed = [], {}, {}
    for name, f in FAMILIES.items():
        if only and name not in only:
            continue
        t = time.time()
        try:
            rows += f(book, pages)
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
