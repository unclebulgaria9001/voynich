"""Round 37, a fourth picture: simple patterns of every word place. Exploration, no test.

    python -I src/round37_patterns.py        # writes results/round37/patterns.json

Two letters for each word place, never the word. First: how many signs long it is (1 to 9, then a, b, c ...).
Second: 48 plus the sum of
    1 the same word stands next to it in the line
    2 it is one sign different from the word before it, or from a word up to two places away in the line above
    4 its first tall sign is a t      8 its first tall sign is a k      12 its first tall sign is a p or an f
Each line also says whether it starts a paragraph.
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

WHY = "Round 37, a picture: words twice in a row, near copies, tall signs, word length and line edges"
TALL = {"t": 4, "k": 8, "p": 12, "f": 12}


def one_apart(a, b):
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) > len(b):
        a, b = b, a
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), len(a))
    return a[i + (len(a) == len(b)):] == b[i + 1:]


def main():
    with runlog.start(kind="exploration", reason=WHY, seed=None) as run:
        b = core.Book(book.read(purpose="exploration", why=WHY, pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False,
                                spaces="split", give="words"))
        pages, n = [], Counter()
        for p, body in zip(b.pages, b.body):
            lines, above = [], []
            for _, ws, first in body:
                out = ""
                for i, w in enumerate(ws):
                    twice = (i > 0 and ws[i - 1] == w) or (i + 1 < len(ws) and ws[i + 1] == w)
                    near = (i > 0 and one_apart(ws[i - 1], w)) or any(one_apart(v, w) for v in above[max(0, i - 2):i + 3])
                    tall = next((TALL[c] for s in w for c in s if c in TALL), 0)
                    out += "0123456789abcdefghijklmnopqrstuvwxyz"[min(len(w), 35)] + chr(48 + twice + 2 * near + tall)
                    n.update(["twice"] * twice + ["near"] * near + [(tall, bool(first))])
                lines.append([int(bool(first)), out])
                above = ws
            pages.append([p.name, lines])
        with run.result("results/round37/patterns.json").open("x", encoding="utf-8", newline="\n") as f:
            json.dump(dict(what=__doc__.split("\n\n")[2], pages=pages), f, separators=(",", ":"))
        run.reported_figures = 10
    print(n)


if __name__ == "__main__":
    assert one_apart("abc", "abd") and one_apart("abc", "ab") and one_apart("bc", "abc") and not one_apart("abc", "acb") and not one_apart("a", "a")
    main()
