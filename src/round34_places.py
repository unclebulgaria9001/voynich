"""Round 34: do the places of the two typed copies line up? Places only: page names, line numbers, line kinds. No word is asked for.

    python -I src/round34_places.py

It does not compare word counts, spaces or paragraph marks between the copies: those are ways the copies differ, and nobody may
know them before the plan is published. Writes results/round34/places.json.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import book  # noqa: E402
import runlog  # noqa: E402

WHY = "Round 34 design: do page names, line numbers and line kinds match between the two typed copies, places only"


def main():
    known = json.loads((runlog.ROOT / "results/heldback_reserve.json").read_text(encoding="utf-8"))
    sealed, tested = set(known["reserve leaves"]), set(known["opened leaves"])
    with runlog.start(kind="exploration", reason=WHY, seed=None) as run:
        got = {c: [p for p in book.read(purpose="exploration", why=WHY, pages="all", copy=c, line_kinds="all", loose_text=False,
                                        spaces="split", give="places") if p.leaf not in sealed] for c in book.COPIES}
        a, b = ({p.name: p for p in got[c]} for c in ("ZL3b", "IT2a"))
        out = {"pages in the first copy": len(a), "pages in the second copy": len(b), "pages in both": len(a.keys() & b.keys()),
               "pages whose facts differ": {f: sum(getattr(a[n], f) != getattr(b[n], f) for n in a.keys() & b.keys())
                                            for f in ("leaf", "quire", "bifolio", "section", "language", "hand")}}
        for name, leaves in (("the 21 leaves", tested), ("all pages but the 4 sealed leaves", None)):
            x, y = ({l.name: l.kind for p in pages.values() if leaves is None or p.leaf in leaves for l in p.lines} for pages in (a, b))
            both = x.keys() & y.keys()
            out[name] = {"lines in the first copy": len(x), "lines in the second copy": len(y), "same page and line number": len(both),
                         "and the same kind (first letter)": sum(x[n][0] == y[n][0] for n in both),
                         "second copy, lines by kind": dict(Counter(k[0] for k in y.values())),
                         "first copy, lines by kind": dict(Counter(k[0] for k in x.values()))}
        lines = [l for p in b.values() for l in p.lines]
        out["the second copy has any"] = {"paragraph start mark": any(l.starts_paragraph for l in lines),
                                          "paragraph end mark": any(l.ends_paragraph for l in lines),
                                          "unsure space": any("," in l.gaps for l in lines), "drawing mark": any(any(l.marks) for l in lines),
                                          "second reading": any(any(l.other_readings) for l in lines)}
        out_file = run.result("results/round34/places.json")
        out_file.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
