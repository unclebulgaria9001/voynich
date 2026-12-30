"""Round 63, a forecast: does a word's middle and ending follow itself? Made-up books only; reads no page of the manuscript.

    python -X utf8 -I src/round63_double.py books K OF       # work/par/r63/double/KIND_SEED.json (made-up books, kept for later counts)
    python -X utf8 -I src/round63_double.py show

Latin letters are seldom doubled. So a middle and ending that stands for such a letter should seldom stand next to itself. Luck is worked out inside each page.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import naibbe_check as nc  # noqa: E402
import round63_make as mk  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "work/par/r63/double"
KINDS = {"none": (0, 0), "quarter": (.25, 0), "half": (.5, 0), "half, commonest silent": (.5, 12)}
SEEDS = range(65000, 65020)
LEAST, LOW = 5, .25                                 # a kind counts when luck gives it LEAST or more; it is low at LOW of luck or less


def kinds(lines):
    """lines: (page, [words]) -> {core: (seen next to itself, by luck)}"""
    pages = defaultdict(list)
    for p, ws in lines:
        pages[p].append([mk.core(w) for w in ws])
    seen, luck = Counter(), Counter()
    for ls in pages.values():
        c = Counter(x for l in ls for x in l)
        n, pairs = c.total(), sum(max(0, len(l) - 1) for l in ls)
        if n > 1:
            for x, k in c.items():
                luck[x] += pairs * k * (k - 1) / (n * (n - 1))
        for l in ls:
            seen.update(a for a, b in zip(l, l[1:]) if a == b)
    return {x: (seen[x], e) for x, e in luck.items() if e >= LEAST}


def score(lines):
    k = kinds(lines)
    return sum(s <= LOW * e for s, e in k.values()), len(k), sorted(round(s / e, 2) for s, e in k.values())


if __name__ == "__main__":
    if sys.argv[1] == "books":
        OUT.mkdir(parents=True, exist_ok=True)
        k, of = int(sys.argv[2]), int(sys.argv[3])
        for n, (seed, kind) in enumerate((s, x) for s in SEEDS for x in KINDS):
            path = OUT / f"{kind.replace(', ', '_').replace(' ', '_')}_{seed}.json"
            if n % of != k or path.exists():
                continue
            speak, silent = KINDS[kind]
            if speak:
                book, key, sent, tell = mk.message_book(seed, speak, nc.NAMES[seed % 2], silent=silent)
                assert mk.read(book, key) == sent
            else:
                book, sent, tell = mk.write(seed), "", {"gave_up": 0}
            path.write_text(json.dumps({"kind": kind, "seed": seed, "letters": len(sent), "gave_up": tell["gave_up"], "lines": [(p, ws) for p, _l, ws in mk.rows(book)]}), encoding="utf-8")
    else:
        R = defaultdict(list)
        for p in sorted(OUT.glob("*.json")):
            b = json.loads(p.read_text(encoding="utf-8"))
            R[b["kind"]].append(score(b["lines"]))
        for kind, v in R.items():
            print(kind, len(v), "books | low kinds:", sorted(x[0] for x in v), "| kinds counted:", sorted(x[1] for x in v), "| lowest shares, first books:", [x[2][:4] for x in v[:3]])
