"""HELDBACK2 options: how much would the sheet test (H1a) gain from also opening the reserve leaves (option 3)?

    cd C:/projects/voynich && python -I src/heldback2_option3.py

The reserve leaves f49 and f51 (herbal A) would add 2 sheets with an open partner in blocks of 4 open leaves
(f56 and f54 in gathering 7); f8 (partner f1 is mixed) and f48 (partner f41, scribe 5, alone in its block) would add
none. On fake sets drawn from OPEN leaves only (src/heldback2_fake.py draws), H1a is run with the 7 sheets of the real
make-up, and again with 2 more herbal A sheets set aside the same way. Writes results/heldback2_option3.json.

Second check (H1b, both leaves fresh): in the real set, the herbal A block of gathering 6 holds ONLY the 4 fresh leaves
f42, f44, f45, f47 (no open leaf), so it has only 3 ways to pair them. The proof's fake blocks kept 1 to 3 open
leaves beside the 4 set-aside ones. Here H1b is run again with those extra open leaves taken out of the background,
so the fake block also holds exactly 4 leaves.
Names and open pages only; no held-back leaf is loaded.
"""
import json
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs  # noqa: E402
import heldback2_core as core  # noqa: E402
import heldback2_fake as hf  # noqa: E402

N = 100
SHUFFLES = 2000


def extra_singles(d, rng, k=2):
    b = hf.base()
    aside = set(d["aside"])
    used = {x for pr in d["both"] for x in pr} | {x for pr in d["singles"] for x in pr}
    pairs = [pr for pr in hf.usable_pairs(("herbal", "A", "1")) if not (set(pr) & used)]
    rng.shuffle(pairs)
    out = []
    for x, c in pairs:
        h, cc = (x, c) if rng.random() < 0.5 else (c, x)
        if len(hf.block_open(h, aside | {h} | {y for y, _ in out})) >= 3:
            out.append((h, cc))
        if len(out) == k:
            break
    return out


def main():
    b = hf.base()
    res = {"7 sheets": [], "9 sheets": []}
    for seed in range(1, N + 1):
        d = hf.draw(seed)
        rng = random.Random(seed + 5000)
        for label, extra in (("7 sheets", []), ("9 sheets", extra_singles(d, rng))):
            aside = set(d["aside"]) | {h for h, _ in extra}
            fresh = [p for p in b["pages"] if p.leaf in aside and p.name != d["drop_page"]]
            ref = [p for p in b["pages"] if p.leaf not in aside]
            r = core.test_h1a(core.leaf_facts(fresh, glyphs), core.leaf_facts(ref, glyphs), b["table"], SHUFFLES,
                              np.random.default_rng(seed), 20261228 + seed)
            res[label].append({"p": r["p"], "sheets": r["size"]})
        # H1b with the herbal A both-fresh block cut to its 4 fresh leaves
        aside = set(d["aside"])
        fresh = [p for p in b["pages"] if p.leaf in aside and p.name != d["drop_page"]]
        a0 = d["both"][0][0]
        key = core.block_key(b["facts"][a0], b["table"][a0])
        cut = {x for x in b["facts"] if x not in aside and b["table"].get(x) is not None
               and core.usable(b["facts"][x], b["table"][x]) and core.block_key(b["facts"][x], b["table"][x]) == key}
        ref = [p for p in b["pages"] if p.leaf not in aside and p.leaf not in cut]
        r = core.test_h1b(core.leaf_facts(fresh, glyphs), core.leaf_facts(ref, glyphs), b["table"], SHUFFLES,
                          np.random.default_rng(seed + 9), 20261230 + seed)
        res.setdefault("H1b, block of exactly 4", []).append({"p": r["p"], "sheets": r["size"], "cut": len(cut)})
    out = {"what": "H1a with the real make-up (7 sheets) and with the 2 usable reserve sheets added (9); H1b with the herbal A block cut to 4 leaves",
           "fake sets": N}
    for label, rows in res.items():
        p = np.array([x["p"] for x in rows])
        out[label] = {"sheets (median)": float(np.median([x["sheets"] for x in rows])),
                      **{f"share p <= {a}": float(np.mean(p <= a)) for a in (0.05, 0.025, 0.0167, 0.00714)}}
    (ROOT / "results/heldback2_option3.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
