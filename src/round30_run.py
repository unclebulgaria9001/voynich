"""Round 30, far word pairs: the ONE run on the manuscript. It refuses to start until ROUND30-PLAN.md is published.

    python -I src/round30_run.py --run-round-30-once        # the real run, once
    python -I src/round30_run.py --try skribe_whole 1       # the same steps on a made-up book of Round 29; stores nothing

The text comes through src/book.py only, as one real run of the published plan. It prints and stores numbers and one verdict,
no word of the book: results/round30_results.json.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round30_books as rb  # noqa: E402
import round30_core as core  # noqa: E402
import runlog  # noqa: E402

ROOT = runlog.ROOT
PLAN, RESULT = "ROUND30-PLAN.md", "results/round30_results.json"
READS = dict(pages="open", copy="ZL3b", line_kinds=["P*"], loose_text=False, spaces="split", give="words")
FROZEN = ("src/round30_run.py", "src/round30_core.py", "src/round30_books.py", "src/pairs_core.py", "src/book.py", "src/loader.py",
          "src/runlog.py", "data/outside/fakebooks/layout.json", "results/round30/rule.txt", "results/round30/proof.json")


def problems(plan=PLAN, result=RESULT):
    """Everything that is wrong before a word is read. Empty means the run may start."""
    path = ROOT / plan
    if not path.is_file():
        return [f"{plan} is not there"]
    text = path.read_text(encoding="utf-8")
    bad = [f"the plan does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND30") if w not in text.splitlines()]
    bad += [f"the fingerprint of {f} is not in the plan" for f in FROZEN if runlog.fingerprint(ROOT / f) not in text]
    if book.source("ZL3b")["fingerprint"] not in text:
        bad.append("the fingerprint of the typed copy is not in the plan")
    if f"{core.NOTHING} or less" not in text or f"{core.LEAD} or more" not in text or f"{core.HARDER} or more" not in text:
        bad.append("the marks in the program are not the marks in the plan")
    if (ROOT / result).exists():
        bad.append("Round 30 was already run")
    return bad


def measure(pages, whole=True):
    """pages: the door's pages, paragraph lines only -> numbers and a verdict."""
    quires, shape = {}, rb.shape()
    for p in rb.fr.layout():
        quires.setdefault(p["quire"], len(quires) + 1)
    words, sheets, names = [], [], []
    for p in pages:
        ws = [w for l in p.lines if l.kind[0] == "P" for w in l.words]
        if ws:
            words.append(ws)
            sheets.append(f"q{quires[p.quire]:02d}s{p.bifolio}")
            names.append(p.name)
    if whole and [(n, s, len(w)) for n, s, w in zip(names, sheets, words)] != [
            (s["page"], s["sheet"], sum(s["line_lengths"])) for s in shape]:
        raise SystemExit("the pages do not have the shape the proof used")
    got = core.score(words, sheets)
    return {**got, "verdict": core.verdict(got["score"], got["harder score"]), "marks": {"nothing, at or below": core.NOTHING, "lead, at or above": core.LEAD,
                                                                                           "and the harder score, at or above": core.HARDER},
            "shuffles": core.SHUFFLES, "seed": core.SEED}


def run_once(read=book.read, start=runlog.start, plan=PLAN, result=RESULT):
    bad = problems(plan, result)
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    with start(kind="test", plan=plan, seed=core.SEED, real=True, reads=READS) as run:
        got = measure(read(purpose="test", why=plan, **READS))
        out = run.result(result)
        with out.open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), **got}, f, indent=1)
        run.counted_tests, run.reported_figures = 1, 2
        run.verdicts = {"far word pairs": got["verdict"]}
    return got


def main():
    ap = argparse.ArgumentParser()
    one = ap.add_mutually_exclusive_group(required=True)
    one.add_argument("--run-round-30-once", action="store_true")
    one.add_argument("--try", nargs=2, metavar=("MAKER", "SEED"), dest="trial")
    a = ap.parse_args()
    if a.trial:
        held = {p["page"] for p in rb.shape()}
        got = measure([p for p in rb.fr.load_book(a.trial[0], int(a.trial[1])) if p.name in held], whole=False)
        print("a made-up book, not the manuscript")
    else:
        got = run_once()
    print(json.dumps(got, indent=1))


if __name__ == "__main__":
    main()
