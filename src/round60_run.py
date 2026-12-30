"""Round 60: does a word, or its first or last sign, stand for a letter? Order between words two apart, once on each typed copy.
It refuses to start until both plans are public.

    python -I src/round60_run.py --first-copy-once          # ROUND60-PLAN.md
    python -I src/round60_run.py --second-copy-once         # ROUND60-SECOND-COPY-PLAN.md; also gives the verdict

No figure is shown before both copies are done. No word and no table is printed or stored: only the figures of src/round60_two_apart.py.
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
import runlog  # noqa: E402

DOOR = {k: sys.modules[k] for k in ("book", "loader")}
import round60_place as trial  # noqa: E402  (the trial programs shut the door for themselves, so the door is opened first and put back)
import round60_two_apart as two  # noqa: E402

sys.modules.update(DOOR)

ROOT, SEED = runlog.ROOT, 20261260
FIRST, SECOND = "--first-copy-once", "--second-copy-once"
WAYS = {FIRST: ("ZL3b", "ROUND60-PLAN.md", "ROUND60", "results/round60/first_copy.json"),
        SECOND: ("IT2a", "ROUND60-SECOND-COPY-PLAN.md", "ROUND60-SECOND-COPY", "results/round60/second_copy.json")}
MARKS = json.loads(trial.MARKS_FILE.read_text(encoding="utf-8"))["marks"]
ORDER = [p["name"] for p in two.PAGES if p["leaf"] not in r38.core.SEALED]
VERDICT = "results/round60/result.json"
FROZEN = ("src/round60_run.py", "src/round60_two_apart.py", "src/round60_check.py", "src/round60_place.py", "results/round60/place_marks.json", "results/round60/place_rule.json",
          "src/round36_books.py", "src/round36_dress.py", "src/round36_finder_text.py", "src/round46_make.py", "src/round46_make3.py", "src/round46_make4.py", "src/round46_make5.py",
          "src/round34_core.py", "src/round34_books.py", "src/round48_books.py", "src/round55_hide.py", "src/round56_pairs.py", "src/round38_run.py", "src/round38_second.py", "src/round38_core.py", "src/round38_proof.py",
          "src/book.py", "src/loader.py", "src/runlog.py", "data/outside/fakebooks/layout.json")


def verdict(a, b):
    """{stream: lead, nothing or cannot tell}. Both typed copies must say the same."""
    out = {}
    for s, mark in MARKS.items():
        x = [c[s].get("once") for c in (a, b)]
        out[s] = "cannot tell" if None in x else "lead" if min(x) > mark else "nothing" if max(x) <= mark else "cannot tell"
    return out


def pages_of(pages):
    """[(style, lines of words)] in the first copy's page order, without the 4 sealed leaves. A page this copy lacks stays in the list, empty, so that both
    copies deal their pages to the same halves. A word with an unreadable sign becomes a gap, as in the trial."""
    here = {p.name: p for p in pages if p.leaf not in r38.core.SEALED}
    lines = lambda p: [["?" if "?" in w else w for w in l.words if w] for l in p.lines if l.kind[0] == "P" and l.words]  # noqa: E731
    return [(two.STYLE[n] or "A", lines(here[n]) if n in here else []) for n in ORDER]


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
        score = two.figures(pages_of(got if way == FIRST else r34.with_page_facts(got)), place=True)
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), "book": copy, **score}, f, indent=1)
        run.reported_figures = 4 * len(score)
        if way == FIRST:
            run.counted_tests, run.verdicts = 0, {}
            return "the first copy is done; run the second"
        a = json.loads(first.read_text(encoding="utf-8"))
        out = {"verdicts": verdict(a, score), "marks": MARKS, "scores": [{k: x[k] for k in score} for x in (a, score)]}
        with run.result(verdict_file).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.verdicts = len(out["verdicts"]), out["verdicts"]
        return out


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WAYS:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(sys.argv[1]), indent=1))
