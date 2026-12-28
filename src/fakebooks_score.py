"""Round 29, step 3: ask the frozen checks of made-up books. Nothing here reads the manuscript.

    cd C:/projects/voynich
    python -I src/fakebooks_score.py --run-round-29-once        # THE run. Only after ROUND29-PLAN.md is published

The checks themselves are not written here. They are imported unchanged from the two held-back plans' frozen programs
(src/heldback_run.py and src/heldback2_core.py), with those plans' own seeds and 10,000 shuffles, and the program stops
if either file, or the two results files the pass rules come from, is not the one named below.

The books of the outside makers are locked: score() refuses them unless this program itself was started with the flag,
the published plan holds the fingerprints of this file, of src/fakebooks_read.py and of the list of books, and no
earlier run is on record.
"""
import argparse
import hashlib
import json
import statistics
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import heldback2_core as h2  # noqa: E402
import heldback_run as h1  # noqa: E402
from fakebooks_read import KNOWN, LAYOUT, OUT, OUTSIDE, load_book, sha, split  # noqa: E402
from loader import ROOT, glyphs  # noqa: E402

FROZEN = {"src/heldback_run.py": "5a0065226abd64575e20d62fb128a68cb65a30cc35a864dc29c48b4e5607e703",
          "src/heldback2_core.py": "702f7e70f5540882295e699123cedd704410a16fbf9d5b08c6583a6174484b77",
          "src/sheet_core.py": "205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef",
          "data/structure/bifolios.tsv": "8f336511dafbd9604e7838bb9f4a1c2a8f27505c412c1961bd18c4fc1adcbf30",
          "results/heldback_results.json": "313302ebe984408a177cdfc1a34701ba8d57a19fefc41296b4196c1cfa99b895",
          "results/heldback2_results.json": "1ad03dc24881284e09dfc2828a84b8f1d68845e55842befac956494cad6ad4e6"}
SHUFFLES, SEED2 = 10000, 20261229                 # as in src/heldback2_real.py; the first plan's are inside h1
PLAN = ROOT / "ROUND29-PLAN.md"
STARTED = ROOT / "results/round29_run_started.txt"
RESULT = ROOT / "results/round29_results.json"
HABITS = {"P3": "a line avoids the first sign of the line above", "P4": "pages have their own spelling settings",
          "H1a": "the two leaves of a folded sheet are alike", "T7": "one opener starts paragraphs",
          "T8": "late plant pages lean to the recipe pages"}
# Makers that wrote only part of the book: the two line and page checks then use every page they wrote.
PART = ("skribe_odd", "markelov")
# Not asked: (maker, habit) -> why. Settled on the shape of the books and on known books only (results/round29_proof.json).
NOT_ASKED = {
    ("skribe_odd", "H1a"): "it writes even leaves only, and a sheet always joins an odd leaf and an even one",
    ("markelov", "P4"): "it writes Currier A plant pages only", ("markelov", "T7"): "it writes Currier A plant pages only",
    ("markelov", "T8"): "it writes no recipe pages and no late plant sheet pair to set against them",
    ("latin", "P4"): "the four spelling choices are choices between Voynich signs",
    ("latin", "T7"): "the opener is a Voynich word start"}
NO_MESSAGE = ("skribe_whole", "skribe_odd", "markelov", "linemaker2")
# A pass here is free: the maker took this habit off the very pages it writes. It is shown but never counts.
FREE = {("skribe_whole", "P3"), ("skribe_whole", "P4"), ("skribe_whole", "H1a"), ("skribe_whole", "T7"),
        ("linemaker2", "P4"), ("linemaker2", "T7")}
_open = False                                          # the lock on the outside books


def check_frozen():
    wrong = [f for f, want in FROZEN.items() if sha(ROOT / f) != want]
    if wrong:
        raise SystemExit(f"not the frozen files: {wrong}")


def fresh_page_values():
    a = json.loads((ROOT / "results/heldback_results.json").read_text(encoding="utf-8"))["primary"]
    b = json.loads((ROOT / "results/heldback2_results.json").read_text(encoding="utf-8"))["results"]
    return {"P3": a["P3"], "P4": a["P4"], "H1a": b["H1a"], "T7": b["T7"], "T8": b["T8"]}


# ------------------------------------------------------------------------------------------------ the checks
def measure(pages, habits, part=False):
    """The frozen checks on one made-up book. The background pages are the same book's other pages."""
    fresh, ref = split(pages)
    out, wide = {}, pages if part else fresh
    if "P3" in habits:
        out["P3"] = h1.strip_null(h1.stat_linestarts(wide, h1.SHUFFLES, h1.rng_for("P3")))
    if "P4" in habits:
        out["P4"] = h1.strip_null(h1.stat_pagetail(wide, h1.SHUFFLES, h1.rng_for("P4")))
    second = [t for t in ("H1a", "T7", "T8") if t in habits]
    if second:
        table = h2.read_table(ROOT / "data/structure/bifolios.tsv")
        out.update(h2.run_all(fresh, ref, table, glyphs, SHUFFLES, SEED2, tests=second))
    return h1.jsonable(out)


def answer(habit, r, part=False, real=None):
    """The rules of the plan. "shown": passes the pass rule. "there": misses it, but the habit is there by the two old
    plans' own standard (chance test at 0.05 and at least half the size). "not there", or "cannot be asked"."""
    real = real or fresh_page_values()
    if not r.get("floor met"):
        return "cannot be asked"
    likely = r["p"] <= 0.05
    if habit == "P3":
        lo, hi = real[habit]["95% range"]
        half = likely and r["value"] <= 0.79                        # the first plan's own mark
        passed = lo <= r["value"] <= hi
    elif habit == "P4":
        lo, hi = real[habit]["95% range"]
        half = likely and r["value"] >= r["half size (z)"]
        passed = half if part else lo <= r["value"] <= hi           # its size grows with the number of words
    else:
        half = likely and r["effect"] >= real[habit]["effect"] / 2
        passed = half
        if habit == "H1a":
            ranks = [s["partner rank"] for s in r["sheets"]]
            need = -(-5 * len(ranks) // 7)                          # 5 of 7, and the same share when sheets are fewer
            passed = sum(k <= 2 for k in ranks) >= need
    return "shown" if passed else "there" if half else "not there"


def verdicts(table):
    """{maker: {habit: [answers]}} -> {habit: verdict}. "lead" cannot come out: it needs a cipher with its own lines and
    pages, and no such book could be made (see the plan)."""
    out = {}
    for h in HABITS:
        shown = [m for m in NO_MESSAGE if (m, h) not in FREE and table.get(m, {}).get(h, []).count("shown") >= 4]
        out[h] = {"verdict": "nothing" if shown else "cannot tell", "shown by": shown}
    return out


def last_lines(pages):
    """Ordinary last lines (kind P0) of paragraphs of 3 or more lines, counted as in src/paraend_kinds.py."""
    def width(l):
        return sum(len(glyphs(w)) for w in l.words) + max(len(l.words) - 1, 0)
    n = one = full = 0
    for p in pages:
        cur = []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 3 and cur[-1].kind == "P0":
                    mid = statistics.median(width(x) for x in cur[:-1])
                    n, one = n + 1, one + (len(cur[-1].words) == 1)
                    full += bool(mid) and width(cur[-1]) / mid >= 0.9
                cur = []
    return {"paragraphs": n, "one word": one, "full": full}


def score(maker, seed):
    if maker not in KNOWN and not (_open and maker in OUTSIDE):
        raise PermissionError(f"the books of {maker} are locked until the plan is published")
    pages, part = load_book(maker, seed), maker in PART
    habits = [h for h in HABITS if (maker, h) not in NOT_ASKED]
    got = measure(pages, habits, part)
    return {"maker": maker, "seed": seed, "answers": {h: answer(h, got[h], part) for h in habits},
            "last lines (copied with the page shape, no pass possible)": last_lines(pages), "checks": got}


# ------------------------------------------------------------------------------------------------ the one run
def guards():
    if not PLAN.exists():
        return ["ROUND29-PLAN.md is not there"]
    text = PLAN.read_text(encoding="utf-8")
    bad = [f"the plan does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND29")
           if w not in text.splitlines()]
    for f in ("src/fakebooks_score.py", "src/fakebooks_read.py", "data/outside/fakebooks/list.json"):
        if sha(ROOT / f) not in text:
            bad.append(f"the fingerprint of {f} is not in the plan")
    listed = json.loads((OUT / "list.json").read_text(encoding="utf-8"))
    if listed["layout.json"] != sha(LAYOUT):
        bad.append("the page shape is not the listed one")
    bad += [f"{b} is not the listed book" for b, want in listed["books"].items() if sha(OUT / b) != want]
    if STARTED.exists() or RESULT.exists():
        bad.append("Round 29 was already run")
    return bad


def main():
    global _open
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-round-29-once", action="store_true", required=True)
    ap.parse_args()
    check_frozen()
    problems = guards()
    if problems:
        raise SystemExit("refused: " + "; ".join(problems))
    import runlog
    with runlog.start(kind="test", plan="ROUND29-PLAN.md", seed=SEED2, real=False) as run:
        STARTED.write_text(runlog.now().isoformat(timespec="seconds") + "\n", encoding="utf-8")
        _open = True
        books = [b.split("/") for b in json.loads((OUT / "list.json").read_text(encoding="utf-8"))["books"]]
        rows = []
        for maker, name in books:
            rows.append(score(maker, int(name[5:-4])))
            print(maker, name, "done", flush=True)
        table = {}
        for r in rows:
            for h, a in r["answers"].items():
                table.setdefault(r["maker"], {}).setdefault(h, []).append(a)
        RESULT.write_text(json.dumps({"plan": sha(PLAN), "verdicts": verdicts(table), "answers": table, "books": rows}, indent=1), encoding="utf-8",
                          newline="\n")
        run.result(RESULT)
        run.verdicts = {HABITS[h]: v["verdict"] for h, v in verdicts(table).items()}
        run.counted_tests = sum(len(v) for v in table.values())


if __name__ == "__main__":
    main()
