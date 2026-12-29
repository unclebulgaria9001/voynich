"""Round 46: how often does the front of a word stand alone? A count for building the writer, no test.

    python -I src/round46_look.py       # -> results/round46/fronts.json: counts only

The writer of Round 46 leaves a gap after the front of a word now and then. In his books "qo" then stands alone about 550 times.
This counts the same in both typed copies, with unsure spaces as spaces and as none. The 4 sealed leaves are left out.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round38_run as r38  # noqa: E402
import round38_second as r38b  # noqa: E402
import runlog  # noqa: E402

WHY = "Round 46: how often the front of a word stands alone, to set the gap step of the no-message writer"
FRONTS = ("qo", "o", "d", "y", "s", "ch", "sh")


def count(pages):
    words = [w for p in pages if p.leaf not in r38.core.SEALED for l in p.lines if l.kind[0] == "P" for w in l.words if w]
    c = Counter(words)
    return {"words": len(words), "different": len(c), "alone": {f: c[f] for f in FRONTS}, "start with qo": sum(w.startswith("qo") for w in words)}


def main():
    out = {}
    with runlog.start(kind="exploration", reason=WHY, seed=None) as run:
        for copy in ("ZL3b", "IT2a"):
            for spaces in ("split", "join"):
                names = [p for p in r38.PAGES if copy == "ZL3b" or p != r38b.GONE]
                out[f"{copy}, {spaces}"] = count(book.read(purpose="exploration", why=WHY, pages=names, copy=copy, line_kinds=["P*"], loose_text=False,
                                                           spaces=spaces, give="words"))
        with run.result("results/round46/fronts.json").open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.reported_figures = 4 * (3 + len(FRONTS))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
