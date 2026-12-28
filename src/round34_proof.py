"""Round 34: the rule tried on made-up books that were typed twice. Reads no page of the manuscript.

    python -I src/round34_proof.py run        # 20 books a case -> results/round34/books.jsonl
    python -I src/round34_proof.py sum        # -> results/round34/proof.json

Cases
    book         the habits are in the book; two typists copy it, each with their own mistakes at the same rate
    typist       the habits are put in by the first typist only; the second types the plain book
    whole        a skribe book with its own habits, typed twice
    both drift   the plain book, but both typists' spelling drifts from page to page, each in their own way
Each time the rule is the real one: the first copy's size sets the mark, the second copy is judged.
"""
import json
import os
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import round34_books as rb  # noqa: E402
import round34_core as core  # noqa: E402

OUT = core.ROOT / "results/round34"
RATES = (0.0, 0.01, 0.03, 0.05, 0.10, 0.20)
SEEDS, SHUFFLES, POURS = range(1, 21), 2000, 400
CASES = [(c, (r, r, r)) for c in ("book", "typist", "whole") for r in RATES] + [("both drift", (0.03,) * 3)]
CASES += [("book", tuple(0.1 if i == k else 0.0 for i in range(3))) for k in range(3)]


def one(job):
    case, rates, seed = job
    plain = rb.whole(seed) if case == "whole" else rb.bare(seed)
    if case == "book":
        a = b = rb.plant(plain, seed)
    elif case == "typist":
        a, b = rb.plant(plain, seed), plain
    elif case == "both drift":
        a, b = rb.drift(plain, f"first {seed}"), rb.drift(plain, f"second {seed}")
    else:
        a = b = plain
    first = core.measure(rb.typed(a, rates, f"{case} {rates} {seed} first"), SHUFFLES, POURS)
    second = core.measure(rb.typed(b, rates, f"{case} {rates} {seed} second"), SHUFFLES, POURS)
    sizes = {h: first[h]["size"] or 0.0 for h in core.HABITS}
    return {"case": case, "rates": rates, "seed": seed, "first": {h: v["verdict"] for h, v in core.judge(first, sizes).items()},
            "second": {h: v["verdict"] for h, v in core.judge(second, sizes).items()},
            "first sizes": sizes, "second sizes": {h: second[h]["size"] for h in core.HABITS}}


def run():
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(c, r, s) for c, r in CASES for s in SEEDS]
    with ProcessPoolExecutor(14) as pool, (OUT / "books.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for n, row in enumerate(pool.map(one, jobs), 1):
            f.write(json.dumps(row) + "\n")
            f.flush()
            if n % 40 == 0:
                print(n, "of", len(jobs), flush=True)


def summary():
    rows = [json.loads(l) for l in (OUT / "books.jsonl").read_text(encoding="utf-8").splitlines()]
    out = {"what": "For books in which the first copy shows the habit: how often the second copy came out as lead, nothing, cannot tell",
           "rates": "signs, spaces, paragraph marks", "shuffles": SHUFFLES, "pours": POURS, "strength": rb.STRENGTH, "cases": []}
    for case, rates in CASES:
        mine = [r for r in rows if r["case"] == case and tuple(r["rates"]) == rates]
        table = {}
        for h in core.HABITS:
            seen = [r for r in mine if r["first"][h] == "lead"]
            got = Counter(r["second"][h] for r in seen)
            sizes = sorted(r["first sizes"][h] for r in mine)
            table[h] = {"first copy shows it": len(seen), **{v: got[v] for v in ("lead", "nothing", "cannot tell")},
                        "first copy's middle size": round(sizes[len(sizes) // 2], 4) if sizes else None}
        out["cases"].append({"case": case, "rates": rates, "books": len(mine), "habits": table})
    (OUT / "proof.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    for c in out["cases"]:
        print(c["case"], c["rates"], c["books"], {h: "/".join(str(t[v]) for v in ("first copy shows it", "lead", "nothing", "cannot tell"))
                                                   for h, t in c["habits"].items()})


if __name__ == "__main__":
    {"run": run, "sum": summary}[sys.argv[1]]()
