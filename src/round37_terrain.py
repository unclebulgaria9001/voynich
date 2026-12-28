"""Round 37, a second picture: every word place of the body text as a height. Exploration, no test.

    python -I src/round37_terrain.py        # writes results/round37/terrain.json

Each word place gets one letter, never the word:
    0 used once in the whole body text    1 used 2 to 5 times    2 used 6 to 50 times    3 used more often
    j, J  also the word on a jar          p, P  also a small plant's label          l, L  also another label
    (small letter: 15 uses or fewer in the body text, capital: more)
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round37_core as core  # noqa: E402
import runlog  # noqa: E402
from round37_run import PAGES  # noqa: E402

WHY = "Round 37, a picture: each word place as label word, reused word or word used once"


def main():
    with runlog.start(kind="exploration", reason=WHY, seed=core.SEED) as run:
        b = core.Book(book.read(purpose="exploration", why=WHY, pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False,
                                spaces="split", give="words"))
        used = Counter(w for body in b.body for _, ws, _ in body for w in ws)
        kind = {}
        for _, w, k, _, _ in b.labels:
            new = {"Lc": "j", "Lf": "p"}.get(k, "l")
            kind[w] = min(kind.get(w, "z"), new, key="jplz".index)

        def letter(w):
            n = used[w]
            if w in kind:
                return kind[w] if n <= core.COMMON else kind[w].upper()
            return "0" if n == 1 else "1" if n < 6 else "2" if n < 51 else "3"
        pages = [[p.name, part, ["".join(map(letter, ws)) for _, ws, _ in body]] for p, part, body in zip(b.pages, b.part, b.body)]
        words = {k: [sum(kind[w] == k for w in kind), sum(kind[w] == k and w in used for w in kind)] for k in "jpl"}
        with run.result("results/round37/terrain.json").open("x", encoding="utf-8", newline="\n") as f:
            json.dump(dict(what=__doc__.split("\n\n")[2], label_words_and_how_many_are_in_the_text=words, pages=pages), f, separators=(",", ":"))
        run.reported_figures = 6
    print(words, Counter("".join("".join(p[2]) for p in pages)))
    for p in pages:
        t = "".join(p[2])
        if "j" in t.lower():
            print(p[0], p[1], len(t), "jar words", sum(c in "jJ" for c in t), sum(c == "j" for c in t))


if __name__ == "__main__":
    main()
