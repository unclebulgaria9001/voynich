"""Round 19: how much does the run's p move with the shuffle seed? The run's own code, open pages, 12 other seeds,
999 shuffles each. A check on the size of the chance error, not a new test; the run's own p stays the result.

    python -I src/salt_seedcheck.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import salt_core as sk
import salt_real as sr
from loader import glyphs, load
from salt_structure import paragraphs_of

read = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
skel = sk.Skeleton(read("data/salt/salt_structure.json"))
fr = read("results/salt_plan.json")["frozen loop"]
drawn = {"drawn_flowers": {p: x["flowers"] for p, x in read("data/salt/drawn_counts.json")["values"].items()}}
book = sr.real_book(load(), skel, glyphs, paragraphs_of)
salt = sk.salts(book, skel, drawn)
tables = sk.Tables(book, skel, fr["types"])
rows = []
for seed in [sr.SEED] + list(range(1, 13)):
    r = sk.run_loop(tables, skel, salt, skel.perm_anchors(999, np.random.default_rng(seed)), fr["sources"], fr["types"])
    rows.append({"seed": seed, "max z": r["max_z"], "p": r["p"], "fall": r["named"]["fall"], "source": r["named"]["source"],
                 "type": r["named"]["type"], "order": r["named"]["combo"]["order"], "m": r["named"]["combo"]["m"],
                 "far p": r["far_p"],
                 "verdict": sk.verdict(r["p"], r["named"]["fall"], r["far_p"], fr["p mark"], fr["power for the verdict"])})
    print(json.dumps(rows[-1]), flush=True)
print("mean p of the 12 other seeds", np.mean([r["p"] for r in rows[1:]]))
(ROOT / "results/salt_seedcheck.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
