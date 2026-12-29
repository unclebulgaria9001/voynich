"""Round 38, the second typed copy again. ONE run, under ROUND38-SECOND-COPY-AGAIN-PLAN.md.

    python -I src/round38_second.py proof       # made-up books: does it matter that the second copy lacks these things?
    python -I src/round38_second.py --once      # the second copy, then the verdict of the round

The first try stopped before any word was handed over: IT2a has no page fRos (the fold-out), and the page list asked for it.
Looking into that showed a second fault: IT2a gives no gathering, folded sheet, section or style for its pages, and the
finder needs the sheets. They are filled in from the layout of the first copy by with_page_facts of Round 34, unchanged.
Only the page list, the plan and this filling in differ from src/round38_run.py, which stays as it was frozen.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round34_core as r34  # noqa: E402
import round38_core as core  # noqa: E402
import round38_proof as proof  # noqa: E402
import round38_run as r38  # noqa: E402
import runlog  # noqa: E402

GONE = "fRos"
FIRST, SECOND = r38.WAYS
PLAN, NAME = "ROUND38-SECOND-COPY-AGAIN-PLAN.md", "ROUND38-SECOND-COPY-AGAIN"
WAYS = {FIRST: r38.WAYS[FIRST], SECOND: (r38.WAYS[SECOND][0], PLAN, NAME, r38.WAYS[SECOND][3])}
OUT = runlog.ROOT / "results/round38/without_page.json"
MORE = ("src/round38_second.py", "src/round34_core.py", "src/fakebooks_read.py", "results/round38/without_page.json")


def blank(pages):
    """The pages as IT2a gives them: without the fold-out, and with no page details."""
    out = [p for p in pages if p.name != GONE]
    for p in out:
        p.quire = p.bifolio = p.section = p.language = p.hand = ""
    return out


def filled(**asked):
    return r34.with_page_facts(book.read(**asked))


def check():
    """Every fifth book of set 1: the verdict as it was, and with the second copy as IT2a gives it, then filled in."""
    ans, out = proof.truth(), []
    for g in core.fd.read_lines(proof.BOOKS[1])[::5]:
        first, second = g["copies"]
        pages = proof.copy(g["book"], "second")
        shape = {q["name"]: q["sheet"] for q in core.ready(pages)[0]}
        less = r34.with_page_facts(blank(pages))
        assert len(less) == len(pages) - 1
        groups = [{}, {}]                       # the same pages must share a sheet as before
        for q in core.ready(less)[0]:
            groups[0].setdefault(q["sheet"], []).append(q["name"])
            groups[1].setdefault(shape[q["name"]], []).append(q["name"])
        assert sorted(groups[0].values()) == sorted(groups[1].values()) and len(groups[0]) > 20
        now = core.look(less, f"{g['book']} second")
        out.append({"message": ans[g["book"]]["message"], "before": core.together(first, second), "without": core.together(first, now),
                    "score before": second["score"], "score without": now["score"]})
        print(len(out), flush=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"books": len(out), "same verdict": sum(o["before"] == o["without"] for o in out), "changed": [o for o in out if o["before"] != o["without"]],
                      "largest change of score": max(abs(o["score before"] - o["score without"]) for o in out)}, indent=1))


def once():
    text = (runlog.ROOT / PLAN).read_text(encoding="utf-8") if (runlog.ROOT / PLAN).is_file() else ""
    missing = [f for f in MORE if not (runlog.ROOT / f).is_file() or runlog.fingerprint(runlog.ROOT / f) not in text]
    if missing:
        raise SystemExit(f"refused: the fingerprint of {missing} is not in {PLAN}")
    r38.PAGES = [p for p in r38.PAGES if p != GONE]
    return r38.run_once(SECOND, read=filled, ways=WAYS)


if __name__ == "__main__":
    if sys.argv[1:] == ["proof"]:
        check()
    elif sys.argv[1:] == ["--once"]:
        print(json.dumps(once(), indent=1))
    else:
        raise SystemExit(__doc__)
