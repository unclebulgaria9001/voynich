"""Round 53: does the rest that Round 52 left come from words that stand now as one, now as two? Once on each typed copy. It refuses to start until both plans are public.

    python -I src/round53_run.py --first-copy-once          # ROUND53-PLAN.md
    python -I src/round53_run.py --second-copy-once         # ROUND53-SECOND-COPY-PLAN.md; also gives the verdict

No figure is shown before both copies are done. No word and no graph is printed or stored: only the six figures of src/round53_joined.py.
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
import round53_joined as joined  # noqa: E402
import runlog  # noqa: E402

ROOT, SEED = runlog.ROOT, joined.SEED
FIRST, SECOND = "--first-copy-once", "--second-copy-once"
WAYS = {FIRST: ("ZL3b", "ROUND53-PLAN.md", "ROUND53", "results/round53/first_copy.json"),
        SECOND: ("IT2a", "ROUND53-SECOND-COPY-PLAN.md", "ROUND53-SECOND-COPY", "results/round53/second_copy.json")}
VERDICT = "results/round53/result.json"
FROZEN = ("src/round53_run.py", "src/round53_joined.py", "src/round53_trial.py", "results/round53/check.json", "results/round53/trial.json",
          "src/round52_strips.py", "src/round46_make3.py", "src/round46_make.py", "src/round51_proof.py", "src/round48_books.py",
          "src/round36_finder_text.py", "src/round34_core.py", "src/round38_run.py", "src/round38_second.py", "src/round38_core.py",
          "src/book.py", "src/loader.py", "src/runlog.py", "data/outside/fakebooks/layout.json")


def verdict(a, b):
    """Both typed copies must say the same, or it is cannot tell."""
    a, b = joined.says(a), joined.says(b)
    return a if a == b else "cannot tell"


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
        score = joined.score(pages_of(got if way == FIRST else r34.with_page_facts(got)))
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), "book": copy, **score}, f, indent=1)
        run.reported_figures = len(score)
        if way == FIRST:
            run.counted_tests, run.verdicts = 0, {}
            return "the first copy is done; run the second"
        a = json.loads(first.read_text(encoding="utf-8"))
        out = {"verdict": verdict(a, score), "scores": [{k: x[k] for k in score if k in x} for x in (a, score)]}
        with run.result(verdict_file).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.verdicts = 1, {"split words make the rest": out["verdict"]}
        return out


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WAYS:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(sys.argv[1]), indent=1))
