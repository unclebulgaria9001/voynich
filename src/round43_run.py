"""Round 43, is a row of plants a recipe for its jar: the ONE run on the manuscript. It refuses to start until ROUND43-PLAN.md is published.

    python -I src/round43_run.py --run-round-43-once        # the real run, once
    python -I src/round43_run.py --try 7                    # the same steps on a made-up book with a rule in it; stores nothing

The text comes through src/book.py only. It prints and stores numbers and verdicts. No word is printed, stored or given a meaning.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round43_core as core  # noqa: E402
import runlog  # noqa: E402

ROOT = runlog.ROOT
PLAN, RESULT, PROOF = "ROUND43-PLAN.md", "results/round43/result.json", "results/round43/proof.json"
PAGES = [p["name"] for p in json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]
         if p["section"] == "pharmaceutical" and p["leaf"] not in core.SEALED]
READS = dict(pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False, spaces="split", give="words")
FROZEN = ("src/round43_run.py", "src/round43_core.py", "src/round43_proof.py", "src/round37_core.py", "src/round37_proof.py", "src/recipe_core.py",
          "src/round34_books.py", "src/fakebooks_read.py", "src/heldback_run.py", "src/heldback2_core.py", "src/book.py", "src/loader.py", "src/runlog.py", "data/outside/fakebooks/layout.json", "results/round43/books.jsonl", PROOF)
# The marks, fixed from the proof before any run: the least size of a lead. Fewest cases: 20 rows.
MARKS = {t: dict(cases=20, size=s, nothing=True) for t, s in json.loads((ROOT / PROOF).read_text(encoding="utf-8"))["least_size"].items()}


def mark_lines():
    return [f"| {name} ({t}) | {MARKS[t]['cases']} | {MARKS[t]['size']:.2f} |" for t, name in core.TESTS.items()]


def problems(plan=PLAN, result=RESULT):
    """Everything that is wrong before a word is read. Empty means the run may start."""
    path = ROOT / plan
    if not path.is_file():
        return [f"{plan} is not there"]
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    bad = [f"the plan does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND43", f"Seed: {core.SEED}") if w not in lines]
    bad += [f"the fingerprint of {f} is not in the plan" for f in FROZEN if runlog.fingerprint(ROOT / f) not in text]
    if book.source("ZL3b")["fingerprint"] not in text:
        bad.append("the fingerprint of the typed copy is not in the plan")
    bad += [f"the plan does not hold the mark of {t}" for t, line in zip(core.TESTS, mark_lines()) if line not in lines]
    if (ROOT / result).exists():
        bad.append("Round 43 was already run")
    return bad


def answer(pages, shuffles=core.SHUFFLES):
    got = core.measure(pages, shuffles)
    judged = core.judge(got, MARKS)
    return {"verdicts": {t: v["verdict"] for t, v in judged.items()}, "judged": judged, "measured": got, "marks": MARKS, "shuffles": shuffles,
            "seed": core.SEED}


def run_once(read=book.read, start=runlog.start, plan=PLAN, result=RESULT, **size):
    bad = problems(plan, result)
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    with start(kind="test", plan=plan, seed=core.SEED, real=True, reads=READS) as run:
        got = answer(read(purpose="test", why=plan, **READS), **size)
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), **got}, f, indent=1)
        run.counted_tests, run.reported_figures = len(core.TESTS), 5          # the four ways of BUILD, the kind of JOIN
        run.verdicts = {name: got["verdicts"][t] for t, name in core.TESTS.items()}
    return got


def main():
    ap = argparse.ArgumentParser()
    one = ap.add_mutually_exclusive_group(required=True)
    one.add_argument("--run-round-43-once", action="store_true")
    one.add_argument("--try", type=int, metavar="SEED", dest="trial")
    a = ap.parse_args()
    if a.trial:
        import round43_proof as proof
        m = proof.r37.Maker(a.trial, "skribe")
        proof.plant(m, "front and back", 1.)
        got = answer(m.pages(), 2000)
        print("a made-up book, not the manuscript")
    else:
        got = run_once()
    print(json.dumps({"judged": got["judged"], "ways": got["measured"]["BUILD"].get("ways"), "joining": got["measured"]["JOIN"].get("kind")}, indent=1))


if __name__ == "__main__":
    main()
