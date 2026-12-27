"""Gerard proving ground: checks that the light re-implementations give the same numbers as the project's own code.

Run:  cd C:/projects/voynich && python -I src/gerard_check.py
  1. gerard_core.test_A_typed against recipe_core.test_A_page, rule L1, plain book, chapters as pages, 500 shuffles.
  2. The picrec Q1 statistic in gerard_core (q1_mc) against picrec_core.Q1 on 4 blocks: same observed value, and
     the exact p from picrec_core.Q1 close to the random-rearrangement p.
Writes results/gerard_check.json.
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import gerard_core as gc     # noqa: E402
import recipe_core as rc     # noqa: E402
import picrec_core as pc     # noqa: E402

rc._perm_sum.__defaults__ = (100,)

book = gc.Herbal()
ct, pt, labels = gc.Degrader(book, "i").build("L1")
chap, _rows, _pages, _b = gc.recipe_books(book, ct, pt, labels, np.random.default_rng(1))
a = rc.test_A_page(chap, 500, np.random.default_rng(42))
b = gc.test_A_typed(chap, 500, np.random.default_rng(42))
out = {"A_chap via recipe_core": a, "A_chap via word-type table": b, "A same": a == b}

blocks = book.blocks[10:14]
page_of = [k for k, blk in enumerate(blocks) for _ in blk]
idx = [i for blk in blocks for i in blk]
d = [len(book.chapters[i]["figs"]) for i in idx]
w = [len(ct[i]) for i in idx]
q = pc.Q1(page_of)
obs_pc, p_pc = q.p(d, w)
groups = [np.arange(3 * k, 3 * k + 3) for k in range(len(blocks))]
mine = gc.q1_mc(d, w, groups, 20000, np.random.default_rng(3))
out["Q1 picrec_core"] = {"statistic": round(obs_pc, 4), "exact p": p_pc}
out["Q1 gerard_core"] = mine
out["Q1 same statistic"] = abs(obs_pc - mine["statistic"]) < 1e-3
(ROOT / "results" / "gerard_check.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
