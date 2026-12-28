"""Round 37, labels and body text: the ONE run on the manuscript. It refuses to start until ROUND37-PLAN.md is published.

    python -I src/round37_run.py --run-round-37-once        # the real run, once
    python -I src/round37_run.py --try 7                    # the same steps on a made-up book with a tie in it; stores nothing

The text comes through src/book.py only, as one real run of the published plan. The 4 sealed leaves are not asked for. It prints
and stores numbers, verdicts and places. No word of the book is printed or stored, and no word is given a meaning.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round37_core as core  # noqa: E402
import runlog  # noqa: E402

ROOT = runlog.ROOT
PLAN, RESULT, LINKS = "ROUND37-PLAN.md", "results/round37/result.json", "results/round37/links.json"
PAGES = [p["name"] for p in json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]
         if p["leaf"] not in core.SEALED]
READS = dict(pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False, spaces="split", give="words")
FROZEN = ("src/round37_run.py", "src/round37_core.py", "src/round37_proof.py", "src/recipe_core.py", "src/round34_books.py",
          "src/fakebooks_read.py", "src/heldback_run.py", "src/heldback2_core.py", "src/book.py", "src/loader.py", "src/runlog.py",
          "data/outside/fakebooks/layout.json", "results/round37/books.jsonl", "results/round37/proof.json")
# The marks, fixed from the proof (results/round37/proof.json) before any run:
# the fewest cases, the least size of a lead, and whether the test may say "nothing"
MARKS = {"GATHER": dict(cases=45, size=.31, nothing=True), "ALIKE": dict(cases=160, size=.12, nothing=True),
         "KIND": dict(cases=20, size=.17, nothing=True), "BESIDE": dict(cases=150, size=.11, nothing=True),
         "PAGE": dict(cases=40, size=.12, nothing=True)}


def mark_lines():
    """The marks as they must stand in the plan, one table row for each test."""
    return [f"| {name} ({t}) | {MARKS[t]['cases']} | {MARKS[t]['size']:.2f} | {'yes' if MARKS[t]['nothing'] else 'no'} |"
            for t, name in core.TESTS.items()]


def problems(plan=PLAN, results=(RESULT, LINKS)):
    """Everything that is wrong before a word is read. Empty means the run may start."""
    path = ROOT / plan
    if not path.is_file():
        return [f"{plan} is not there"]
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    bad = [f"the plan does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND37", f"Seed: {core.SEED}") if w not in lines]
    bad += [f"the fingerprint of {f} is not in the plan" for f in FROZEN if runlog.fingerprint(ROOT / f) not in text]
    if book.source("ZL3b")["fingerprint"] not in text:
        bad.append("the fingerprint of the typed copy is not in the plan")
    bad += [f"the plan does not hold the mark of {t}" for t, line in zip(core.TESTS, mark_lines()) if line not in lines]
    if any((ROOT / r).exists() for r in results):
        bad.append("Round 37 was already run")
    return bad


def answer(pages, shuffles=core.SHUFFLES):
    got, links = core.measure(pages, shuffles)
    judged = core.judge(got, MARKS)
    return ({"verdicts": {t: v["verdict"] for t, v in judged.items()}, "questions": {q: judged[t]["verdict"] for q, t in core.QUESTION.items()},
             "judged": judged, "measured": got, "marks": MARKS, "shuffles": shuffles, "seed": core.SEED},
            {t: ls for t, ls in links.items() if judged[t]["verdict"] == "lead"})


def run_once(read=book.read, start=runlog.start, plan=PLAN, results=(RESULT, LINKS), **size):
    bad = problems(plan, results)
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    with start(kind="test", plan=plan, seed=core.SEED, real=True, reads=READS) as run:
        got, links = answer(read(purpose="test", why=plan, **READS), **size)
        about = {"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan)}
        for path, what in zip(results, (got, {"what": "Links between places, for a key search. Not a reading.", "links": links})):
            with run.result(path).open("x", encoding="utf-8", newline="\n") as f:
                json.dump({**about, **what}, f, indent=1)
        run.counted_tests, run.reported_figures = len(core.TESTS), 18   # jars and small plants alone (8), pairs with a jar (1), forms (9)
        run.verdicts = {name: got["verdicts"][t] for t, name in core.TESTS.items()}
    return got


def main():
    ap = argparse.ArgumentParser()
    one = ap.add_mutually_exclusive_group(required=True)
    one.add_argument("--run-round-37-once", action="store_true")
    one.add_argument("--try", type=int, metavar="SEED", dest="trial")
    a = ap.parse_args()
    if a.trial:
        import round37_proof as proof
        m = proof.Maker(a.trial, "skribe")
        m.hide("split", .8)
        got = answer(m.pages(), 2000)[0]
        print("a made-up book, not the manuscript")
    else:
        got = run_once()
    print(json.dumps(got["judged"], indent=1))


if __name__ == "__main__":
    main()
