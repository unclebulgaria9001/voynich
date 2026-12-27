"""Round 19, the salt loop: write the frozen plan file results/salt_plan.json (STRUCTURE ONLY, no score on any real
unit). It records the units and pairs the real run must find again, the frozen loop (from the planted proof), the
fixed lists, and the SHA-256 fingerprints the real run checks before it loads anything.

    python -I src/salt_plan.py
"""
import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import salt_core as sk
import salt_plant as pl
import salt_real
import sheet_plant as sp
from loader import ROOT

RESULTS = ROOT / "results"
FINGERPRINTED = ["src/salt_real.py", "src/salt_core.py", "src/salt_structure.py", "src/sheet_core.py",
                 "src/sheet_structure.py", "src/loader.py", "data/salt/salt_structure.json",
                 "data/salt/drawn_counts.json", "data/holdout.json",
                 "results/salt_planted.json"]
FOR_THE_RECORD = ["src/salt_plant.py", "src/salt_planted_summary.py", "src/salt_plan.py", "src/salt_counts.py",
                  "src/salt_choose.py", "src/sheet_plant.py",
                  "data/salt/star_counts.tsv", "results/salt_choice.json"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    struct = json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8"))
    skel = sk.Skeleton(struct)
    planted = json.loads((RESULTS / "salt_planted.json").read_text(encoding="utf-8"))
    frozen = planted["frozen loop"]
    plan = {"what": "salt loop frozen plan (SALT-PLAN.md). Structure only; no score on any real unit.",
            "shape": json.loads(json.dumps(skel.summary())),
            "frozen loop": frozen,
            "lists": {"orders": sk.ORDERS, "T1 moduli": sk.T1_MOD, "T2 moduli": sk.T2_MOD, "T3 moduli": sk.T3_MOD,
                      "T4 moduli": sk.T4_MOD, "switches": sk.SWITCHES, "all sources (with grain)": sk.SOURCES},
            "loop sizes": {"per type per source": {t: len(sk.combos_for(t)) for t in sk.TYPES},
                           "whole loop, 4 types x 10 sources": sk.loop_size(), "frozen": frozen["combinations"]},
            "orders used (structure only)": struct["orders"], "f57v signs": struct["f57v signs"],
            "sha256": {rel: sha(rel) for rel in FINGERPRINTED},
            "for the record": {rel: sha(rel) for rel in FOR_THE_RECORD if (ROOT / rel).exists()}}
    (RESULTS / "salt_plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
    print(json.dumps(plan["loop sizes"], indent=1))
    for k, v in plan["sha256"].items():
        print(v, k)
    print("record")
    for k, v in plan["for the record"].items():
        print(v, k)
    dry_run(skel, frozen)


def dry_run(skel, frozen):
    """The real script's own analysis on two MADE-UP books: one with no salt, one with a planted disc by lines."""
    lists = sp.word_lists()
    makers = {s: sp.FieldMaker(lists[s][0]) for s in lists}
    drawn = pl.drawn_counts()
    for name in ("no salt", "disc set by lines, half the sheets"):
        rng = np.random.default_rng(424242)
        book = pl.make_words(skel, lists, makers, 0.3, rng)
        if name != "no salt":
            book = sk.forward_book(book, skel, sk.salts(book, skel, drawn), "T1 disc",
                                   {"order": "f57v", "dir": 1, "m": 5}, "lines", pl.salted_leaves(skel, 0.5, rng))
        t = time.time()
        print("dry run,", name, ":", salt_real.analyse(book, skel, frozen, drawn, sk, np), f"{time.time() - t:.0f}s")


if __name__ == "__main__":
    main()
