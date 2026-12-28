"""RETURNS test: the proof run on texts whose answer is known. Never touches manuscript text beyond the layout.

Usage: python -I src/returns_proof.py "<sample>" (all, Currier A, Currier B, herbal, stars, balneological,
pharmaceutical), optionally followed by a part (message, none1, none2, planted) to split the work. Writes one line per scored text to results/returns/proof_<sample>.jsonl:
  group      "message" (real book), "none" (no message) or "planted" (no-message text with returns planted)
  kind       book file name, or maker name
  half       "fix" or "check": decision marks are fixed on "fix" only, error rates read on "check"
  sample     "all" or a sub-sample name (Currier A, Currier B, herbal, stars, balneological, pharmaceutical)
  habit      planted spelling-habit strength (0, 1, 2), merge (True/False), and the figures from returns_core.

Halves: real books alternate by sorted file name; makers by seed (odd seeds "fix", even "check"); outside fakes by
stretch; planted texts by repeat number.
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

import returns_core as C  # noqa: E402
import returns_texts as T  # noqa: E402
from loader import ROOT  # noqa: E402

OUT = ROOT / "results" / "returns" / "proof.jsonl"
SEEDS = range(1, 7)
STRENGTHS = (0.02, 0.05, 0.10, 0.20)
REPS = 10


def books_long_enough(n):
    names = sorted(p.name for p in (ROOT / "data/compare").glob("*.txt") if ".train." not in p.name)
    return [b for b in names if len(T.book_words(b)) >= n]


def samples(meta):
    groups = {"all": list(range(len(meta)))}
    for lang in ("A", "B"):
        groups["Currier " + lang] = [i for i, p in enumerate(meta) if p["language"] == lang]
    for sec in ("herbal", "stars", "balneological", "pharmaceutical"):
        groups[sec] = [i for i, p in enumerate(meta) if p["section"] == sec]
    return groups


def main(only=None, part=None):
    meta_all, _ = T.layout()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tag = only.replace(' ', '_') + (f"_{part}" if part else "")
    f = (OUT.parent / f"proof_{tag}.jsonl").open("w", encoding="utf-8")
    want = lambda p: part is None or part == p
    t0 = time.time()

    def emit(row, pages, sheets, merge):
        r = C.score_text(pages, sheets, merge=merge, rng=np.random.default_rng(7))
        row.update(r)
        f.write(json.dumps(row) + "\n")
        f.flush()

    for sname, idx in samples(meta_all).items():
        if only is not None and sname != only:
            continue
        meta = [meta_all[i] for i in idx]
        sz = T.sizes(meta)
        sheets = [p["bifolio"] for p in meta]
        n = sum(sz)
        full = sname == "all"
        # ---- texts with a message
        for k, b in enumerate(books_long_enough(n) if want("message") else []):
            half = "fix" if k % 2 == 0 else "check"
            base = {"group": "message", "kind": b, "half": half, "sample": sname}
            pages = T.book(b, sz)
            emit(dict(base, variant="plain", habit=0, merge=False), pages, sheets, None)
            hp, mp = T.plant_generic(pages, sheets, 1, seed=k)
            emit(dict(base, variant="habits", habit=1, merge=False), hp, sheets, None)
            emit(dict(base, variant="habits", habit=1, merge=True), hp, sheets, mp)
            if full:
                emit(dict(base, variant="substitution", habit=0, merge=False), T.substitute(pages, k), sheets, None)
                emit(dict(base, variant="homophonic", habit=0, merge=False), T.homophonic(pages, k), sheets, None)
        # ---- texts with no message
        makers = {"selfcopy": lambda s: T.selfcopy(meta, s), "linemaker": lambda s: T.linemaker(meta, s),
                  "markov": lambda s: T.outside("markov", sz, s - 1),
                  "volvelle": lambda s: T.outside("volvelle", sz, s - 1),
                  "freqmatch": lambda s: T.freqmatch(sz, s), "drift": lambda s: T.drift(sz, s)}
        habits = (0, 1, 2) if full else (1,)
        for mi, (name, mk) in enumerate(makers.items()):
            if not want("none%d" % (1 + mi // 3)):
                continue
            for s in SEEDS:
                half = "fix" if s % 2 == 1 else "check"
                pages = mk(s)
                for h in habits:
                    hp = T.plant_eva(pages, sheets, h, seed=100 + s)
                    for merge in ((False, True) if full else (True, False)):
                        emit({"group": "none", "kind": name, "seed": s, "half": half, "sample": sname,
                              "habit": h, "merge": merge}, hp, sheets, "eva" if merge else None)
        if n <= 10800 and want("none1"):
            pages = T.timm(sz)
            for merge in (False, True):
                emit({"group": "none", "kind": "timm_sample", "seed": 0, "half": "fix", "sample": sname,
                      "habit": 0, "merge": merge}, pages, sheets, "eva" if merge else None)
        # ---- planted returns
        for basename in (("freqmatch", "linemaker") if want("planted") else ()):
            for share in STRENGTHS if full else (0.10, 0.20):
                for rep in range(REPS):
                    seed = 1000 + rep
                    pages = makers[basename](seed)
                    pages = T.plant_eva(pages, sheets, 1, seed=2000 + rep)
                    pages = T.plant_returns(C.merge_pages(pages, "eva"), sheets, share, seed=3000 + rep)
                    emit({"group": "planted", "kind": basename, "share": share, "rep": rep,
                          "half": "fix" if rep % 2 == 0 else "check", "sample": sname, "habit": 1,
                          "merge": True}, pages, sheets, "eva")
        print(sname, "done", round(time.time() - t0), "s", flush=True)
    f.close()


if __name__ == "__main__":
    main(only=sys.argv[1] if len(sys.argv) > 1 else "all", part=sys.argv[2] if len(sys.argv) > 2 else None)
