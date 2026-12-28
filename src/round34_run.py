"""Round 34, a second typed copy: the ONE run on the manuscript. It refuses to start until ROUND34-PLAN.md is published.

    python -I src/round34_run.py --run-round-34-once        # the real run, once
    python -I src/round34_run.py --try 101                  # the same steps on a made-up book typed twice; stores nothing

The text comes through src/book.py only, as one real run of the published plan, and only the second copy is read. The first
copy's sizes are taken from its published results. It prints and stores numbers and verdicts, no word of the book.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round34_core as core  # noqa: E402
import runlog  # noqa: E402

ROOT = runlog.ROOT
PLAN, RESULT = "ROUND34-PLAN.md", "results/round34_results.json"
READS = dict(pages="all", copy="IT2a", line_kinds="all", loose_text=False, spaces="split", give="words")
FROZEN = ("src/round34_run.py", "src/round34_core.py", "src/round34_books.py", "src/round34_proof.py", "src/heldback_run.py",
          "src/heldback2_core.py", "src/sheet_core.py", "src/paraend_core.py", "src/paraend_sim.py", "src/paraend_ms.py",
          "src/fakebooks_read.py", "src/book.py", "src/loader.py", "src/runlog.py", "data/structure/bifolios.tsv",
          "data/outside/fakebooks/layout.json", "results/heldback_reserve.json", "results/heldback_results.json",
          "results/heldback2_results.json", "results/paraend/ms_result.json", "results/round34/places.json", "results/round34/proof.json")


def mark_lines():
    """The marks as they must stand in the plan: one table row for each habit, with the least size that counts as holding."""
    sizes = core.first_copy_sizes()
    return [f"| {name} ({h}) | {sizes[h]:.3f} | {core.SHARE * sizes[h]:.3f} |" for h, name in core.HABITS.items()]


def problems(plan=PLAN, result=RESULT):
    """Everything that is wrong before a word is read. Empty means the run may start."""
    path = ROOT / plan
    if not path.is_file():
        return [f"{plan} is not there"]
    text = path.read_text(encoding="utf-8")
    bad = [f"the plan does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND34") if w not in text.splitlines()]
    bad += [f"the fingerprint of {f} is not in the plan" for f in FROZEN if runlog.fingerprint(ROOT / f) not in text]
    if book.source("IT2a")["fingerprint"] not in text:
        bad.append("the fingerprint of the typed copy is not in the plan")
    bad += [f"the plan does not hold the mark of {h}" for h, line in zip(core.HABITS, mark_lines()) if line not in text.splitlines()]
    if (ROOT / result).exists():
        bad.append("Round 34 was already run")
    return bad


def answer(pages, shuffles=core.SHUFFLES, pours=core.POURS):
    known = json.loads((ROOT / "results/heldback_reserve.json").read_text(encoding="utf-8"))
    pages = [p for p in pages if p.leaf not in known["reserve leaves"]]
    lost = set(known["opened leaves"]) - {p.leaf for p in pages}
    if lost:
        raise SystemExit("the second copy lacks some of the 21 leaves")
    sizes = core.first_copy_sizes()
    got = core.measure(pages, shuffles, pours)
    plain = core.ends(core.with_page_facts(pages), pours, ordinary=True)
    judged = core.judge(got, sizes)
    return {"verdicts": {h: v["verdict"] for h, v in judged.items()}, "judged": judged, "second copy": got, "first copy's sizes": sizes,
            "ordinary last lines only (reported, no verdict)": plain, "shuffles": shuffles, "pours": pours, "seed": core.SEED2}


def run_once(read=book.read, start=runlog.start, plan=PLAN, result=RESULT, **size):
    bad = problems(plan, result)
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    with start(kind="test", plan=plan, seed=core.SEED2, real=True, reads=READS) as run:
        got = answer(read(purpose="test", why=plan, **READS), **size)
        out = run.result(result)
        with out.open("x", encoding="utf-8", newline="\n") as f:
            json.dump(core.h1.jsonable({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), **got}), f, indent=1)
        run.counted_tests, run.reported_figures = len(core.HABITS), 1
        run.verdicts = {core.HABITS[h]: v for h, v in got["verdicts"].items()}
    return got


def main():
    ap = argparse.ArgumentParser()
    one = ap.add_mutually_exclusive_group(required=True)
    one.add_argument("--run-round-34-once", action="store_true")
    one.add_argument("--try", type=int, metavar="SEED", dest="trial")
    a = ap.parse_args()
    if a.trial:
        import round34_books as rb
        got = answer(rb.typed(rb.plant(rb.bare(a.trial), a.trial), (0.03,) * 3, a.trial))
        print("a made-up book, not the manuscript")
    else:
        got = run_once()
    print(json.dumps(got["verdicts"], indent=1))


if __name__ == "__main__":
    main()
