"""Round 37, a third picture: which word places hold the same word. Exploration, no test.

    python -I src/round37_threads.py        # writes results/round37/threads.json

Each word used 2 to 50 times in the body text gets a number, dealt by chance. Words used once or more often get 0.
No word is printed or stored.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import book  # noqa: E402
import round37_core as core  # noqa: E402
import runlog  # noqa: E402
from round37_run import PAGES  # noqa: E402

WHY = "Round 37, a picture: threads that join the same word from page to page"


def main():
    with runlog.start(kind="exploration", reason=WHY, seed=core.SEED) as run:
        b = core.Book(book.read(purpose="exploration", why=WHY, pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False,
                                spaces="split", give="words"))
        used = Counter(w for body in b.body for _, ws, _ in body for w in ws)
        some = sorted(w for w, n in used.items() if 2 <= n <= 50)
        deal = np.random.default_rng([core.SEED, 98]).permutation(len(some)) + 1
        number = dict(zip(some, map(int, deal)))
        pages = [[p.name, [[number.get(w, 0) for w in ws] for _, ws, _ in body]] for p, body in zip(b.pages, b.body)]
        with run.result("results/round37/threads.json").open("x", encoding="utf-8", newline="\n") as f:
            json.dump(dict(what=__doc__.split("\n\n")[2], pages=pages), f, separators=(",", ":"))
        run.reported_figures = 1
    print(len(some), sum(map(bool, (k for p in pages for l in p[1] for k in l))))


if __name__ == "__main__":
    main()
