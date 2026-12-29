"""Round 47, a check on Round 38: does the line-start habit alone make the frozen finder ring? Made-up books only.

    python -I src/round47_finder_check.py       # results/round47/finder_check.json

Takes 24 books of Round 36 with no message (3 of each kind of writer), as typed in Round 38. The first signs of their lines are
swapped for those of a writer with no habit, or with the published habit at four strengths. Then the finder scores that one place.
Strength 1 is weaker than the book, because only the 24 strongest pairs of signs were published. The published sizes (same sign as
the line above 0.45 and 0.67 of chance in styles A and B, link among different signs 0.083 and 0.074 bits) are met at 1.25 to 1.5.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder as fd  # noqa: E402
import round36_finder_channels as ch  # noqa: E402
import round36_finder_order as O  # noqa: E402
import round36_finder_text as T  # noqa: E402
import round38_core as r38  # noqa: E402
import round38_proof as proof  # noqa: E402
import round47_books as b  # noqa: E402
import round47_core as core  # noqa: E402

PLACE = "first sign of each line"
OUT = b.ROOT / "results/round47/finder_check.json"


def swapped(shape, book, rng, **habit):
    page = np.concatenate([[k] * len(p["lines"]) for k, p in enumerate(shape)])
    start = np.concatenate([[bool(l[2]) or i == 0 for i, l in enumerate(p["lines"])] for p in shape])
    style = np.concatenate([["B" if p["language"] == "B" else "A"] * len(p["lines"]) for p in shape])
    old = b.PAGE, b.START, b.STYLE
    b.PAGE, b.START, b.STYLE = page, start, style
    try:
        x = iter(b.writer(rng, **habit).x)
    finally:
        b.PAGE, b.START, b.STYLE = old
    out = []
    for p in book:
        rows = []
        for words in p:
            g = T.spell(words[0])
            rows.append([core.SIGNS[next(x)] + "".join(g[1:]), *words[1:]])
        out.append(rows)
    return out


def reported(raw):
    """The raw score of the place, turned into the finder's own reported score (message starts at 2.54)."""
    L = r38.LIMITS
    m, d = L["usual"]["hidden channels"]
    return round(float((fd.channels({"channels": {PLACE: raw}}, {PLACE: L["bank"][PLACE]})[PLACE] - m) / d), 2)


def main():
    kinds = {}
    for name, a in sorted(proof.truth().items()):
        if not a["message"]:
            kinds.setdefault(fd.label(a), []).append(name)
    out = []
    for kind, names in kinds.items():
        for name in names[:3]:
            shape, book = r38.ready(proof.copy(name, "first"))
            row = {"kind": kind, "book": name}
            for what, habit in (("as made", None), ("no habit", dict(pull=0)), ("strength 1", {}), ("strength 1.25", dict(pull=1.25)), ("strength 1.5", dict(pull=1.5)), ("strength 2", dict(pull=2))):
                text = book if habit is None else swapped(shape, book, np.random.default_rng([47, len(out)]), **habit)
                row[what] = reported(float(ch.Channels(O.Book(shape, text)).score(PLACE)))
            out.append(row)
            print(row, flush=True)
    OUT.write_text(json.dumps({"what": __doc__.split("\n")[0], "books": out}, indent=1) + "\n", encoding="utf-8", newline="\n")
    for what in list(out[0])[2:]:
        v = sorted(r[what] for r in out)
        print(what, "rings in", sum(x > r38.LIMITS["message above"] for x in v), "of", len(v), "middle", v[len(v) // 2], "from", v[0], "to", v[-1])


if __name__ == "__main__":
    main()
