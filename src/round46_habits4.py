"""Round 46, fourth method: the 84 habits of src/round46_habits3.py and one more, Round 50's "bursts" (0.110 and 0.105 in the manuscript).

    python -X utf8 -I src/round46_habits4.py FIRST LAST OUT.jsonl ['{"setting": value}'] [full]
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round46_habits3 as h3  # noqa: E402
import round46_make4 as mk  # noqa: E402
import round58_clumps as r58  # noqa: E402

BURSTS = "word order where it is strongest"
TARGETS = {**h3.TARGETS, BURSTS: (.1075, "ROUND50-RESULT.md", .025, "rule")}


def habits(book, light=True):
    out = h3.habits(book, light=light)
    language = {p["name"]: p["language"] or "A" for p in json.loads(mk.LAYOUT.read_text(encoding="utf-8"))["pages"]}
    pages = {}
    for page, _line, ws in mk.rows(book):
        pages.setdefault(page, []).append(ws)
    pages = [(language[p], ls) for p, ls in pages.items()]
    out.update({BURSTS: r58.parts(pages)["bursts"], "runs of 3 come back": r58.back(pages, 3)})
    return out


if __name__ == "__main__":
    a, b, path, change = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3]), json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}
    with path.open("a", encoding="utf-8", newline="") as f:
        for s in range(a, b + 1):
            t = time.time()
            f.write(json.dumps({"book": s, "change": change, **habits(mk.write(s, change), light="full" not in sys.argv), "seconds": round(time.time() - t)}) + chr(10))
            f.flush()
