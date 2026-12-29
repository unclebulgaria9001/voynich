"""Round 48: write down the finder's running-text score, once on each typed copy. It refuses to start until both plans are public.

    python -I src/round48_run.py --first-copy-once          # ROUND48-PLAN.md
    python -I src/round48_run.py --second-copy-once         # ROUND48-SECOND-COPY-PLAN.md; also gives the verdict

The finder and its scale are those of Round 36, unchanged. Its hidden-channel scores are not worked out here. No figure is shown
before both copies are done. No word is printed or stored.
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
import round48_books as rb48  # noqa: E402
import round48_marks as marks  # noqa: E402
import runlog  # noqa: E402

ROOT, SEED = runlog.ROOT, 20261248
FIRST, SECOND = "--first-copy-once", "--second-copy-once"
WAYS = {FIRST: ("ZL3b", "ROUND48-PLAN.md", "ROUND48", "results/round48/first_copy.json"),
        SECOND: ("IT2a", "ROUND48-SECOND-COPY-PLAN.md", "ROUND48-SECOND-COPY", "results/round48/second_copy.json")}
VERDICT = "results/round48/result.json"
FROZEN = ("src/round48_run.py", "src/round48_books.py", "src/round48_marks.py", "results/round48/proof.json", "results/round48/books_0.jsonl",
          "results/round48/books_1.jsonl", "src/round34_core.py", "src/round38_second.py", "src/fakebooks_read.py", *r38.FROZEN)


def verdict(a, b):
    """nothing (all covered kinds), nothing (the four plain kinds only), or cannot tell. The higher of the two copies decides."""
    top = max(a, b)
    if top < marks.LOW:
        return {"the four plain kinds": "nothing", "the other covered kinds": "nothing"}
    if top < marks.PLAIN_MARK:
        return {"the four plain kinds": "nothing", "the other covered kinds": "cannot tell"}
    return {"the four plain kinds": "cannot tell", "the other covered kinds": "cannot tell"}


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
    if r38.core.fd.prints() != r38.core.FROZEN:
        bad.append("the finder is not the frozen one")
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
        score = rb48.running(got if way == FIRST else r34.with_page_facts(got))
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), "book": copy, "running text score": score}, f, indent=1)
        run.reported_figures = 1
        if way == FIRST:
            run.counted_tests, run.verdicts = 0, {}
            return "the first copy is done; run the second"
        scores = [json.loads(first.read_text(encoding="utf-8"))["running text score"], score]
        out = {"verdict": verdict(*scores), "scores": scores}
        with run.result(verdict_file).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.verdicts = 1, out["verdict"]
        return out


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WAYS:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(sys.argv[1]), indent=1))
