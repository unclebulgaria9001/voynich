"""Round 51: are the word graphs of the manuscript's two halves alike? Once on each typed copy. It refuses to start until both plans are public.

    python -I src/round51_run.py --first-copy-once          # ROUND51-PLAN.md
    python -I src/round51_run.py --second-copy-once         # ROUND51-SECOND-COPY-PLAN.md; also gives the verdict

No figure is shown before both copies are done. No word and no graph is printed or stored: only the score at each number of pairs.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round34_core as r34  # noqa: E402
import round38_run as r38  # noqa: E402
import round38_second as r38b  # noqa: E402
import round51_trial as trial  # noqa: E402
import runlog  # noqa: E402

ROOT, SEED = runlog.ROOT, trial.SEED
FIRST, SECOND = "--first-copy-once", "--second-copy-once"
WAYS = {FIRST: ("ZL3b", "ROUND51-PLAN.md", "ROUND51", "results/round51/first_copy.json"),
        SECOND: ("IT2a", "ROUND51-SECOND-COPY-PLAN.md", "ROUND51-SECOND-COPY", "results/round51/second_copy.json")}
VERDICT = "results/round51/result.json"
MARKS = json.loads((ROOT / "results/round51/marks.json").read_text(encoding="utf-8"))
FROZEN = ("src/round51_run.py", "src/round51_trial.py", "src/round51_signs.py", "src/round51_proof.py", "results/round51/marks.json",
          "results/round51/check.json", "results/round51/trial.json", "src/round48_books.py", "src/round34_core.py", "src/round38_run.py",
          "src/round38_second.py", "src/round38_core.py", "src/round34_books.py", "src/book.py", "src/loader.py", "src/runlog.py",
          "data/outside/fakebooks/layout.json")


def under(got):
    """Is this copy under the mark, at the largest number of pairs it has? None if it has too few pairs for any."""
    if not got["alike"]:
        return None
    level = max(got["alike"], key=int)
    return got["alike"][level] < MARKS[level]["mark"]


def verdict(a, b):
    """nothing: both copies are under their mark. Anything else is cannot tell; there is no lead in this round."""
    return "nothing" if under(a) is True and under(b) is True else "cannot tell"


def pages_of(pages):
    """[(style, lines of words)] without the 4 sealed leaves. A word with an unreadable sign becomes a gap, as in the trial."""
    out = [(p.language or "A", [["?" if "?" in w else w for w in l.words if w] for l in p.lines if l.kind[0] == "P" and l.words])
           for p in pages if p.leaf not in r38.core.SEALED]
    return [(s, ls) for s, ls in out if ls]


def problems(ways):
    bad = []
    for copy, plan, name, _ in ways.values():
        path = ROOT / plan
        if not path.is_file():
            return [f"{plan} is not there"]
        text = path.read_text(encoding="utf-8")
        bad += [f"{plan} does not hold the line '{w}'" for w in ("Status: published", f"Plan id: {name}", f"Seed: {SEED}") if w not in text.splitlines()]
        bad += [f"the fingerprint of {f} is not in {plan}" for f in FROZEN if runlog.fingerprint(ROOT / f) not in text]
        if book.source(copy)["fingerprint"] not in text:
            bad.append(f"the fingerprint of {copy} is not in {plan}")
    return bad


def run_once(way, read=book.read, start=runlog.start, ways=WAYS, verdict_file=VERDICT):
    bad = problems(ways)
    copy, plan, _, result = ways[way]
    first = ROOT / ways[FIRST][3]
    if (ROOT / result).exists():
        bad.append(f"{copy} was already run")
    if way == SECOND and not first.exists():
        bad.append("the first copy comes first")
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    pages = [p for p in r38.PAGES if way == FIRST or p != r38b.GONE]
    reads = dict(pages=pages, copy=copy, line_kinds="all", loose_text=False, spaces="split", give="words")
    with start(kind="test", plan=plan, seed=SEED, real=True, reads=reads) as run:
        got = read(purpose="test", why=plan, **reads)
        score = trial.score(pages_of(got if way == FIRST else r34.with_page_facts(got)))
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), "book": copy, **score}, f, indent=1)
        run.reported_figures = 1 + len(score["alike"])
        if way == FIRST:
            run.counted_tests, run.verdicts = 0, {}
            return "the first copy is done; run the second"
        a = json.loads(first.read_text(encoding="utf-8"))
        out = {"verdict": verdict(a, score), "scores": [{k: x[k] for k in ("pairs", "alike")} for x in (a, score)]}
        with run.result(verdict_file).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.verdicts = 1, {"the covered kinds": out["verdict"]}
        return out


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WAYS:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(sys.argv[1]), indent=1))
