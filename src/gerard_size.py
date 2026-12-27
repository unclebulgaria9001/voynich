"""Gerard proving ground: the same tests on draws the size of the manuscript's recipe-page tests (GERARD-PROOF.md).

Run:  cd C:/projects/voynich && python -I src/gerard_size.py <step>      (step: i ii iii iv v4 v3 vi vii)
Writes results/gerard_size_<step>.json.

For each of 100 draws (the same draws at every step), rules L1 and L2 (one label a woodcut, as in the manuscript):
  A_row  : 7 random blocks of 3 chapters (the manuscript test had 7 pages, 19 rows); recipe_core.test_A_row.
           Found if p <= 0.05 / 7 (the first Holm step of the recipe plan's 7 tests).
  B      : 143 labels from a run of odd-numbered chapters; 1,280 control words from those chapters' text; running
           text 6,720 words from a run of even-numbered chapters elsewhere; recipe_core.test_B.
           Found if B_unseen or B_atmost1 passes Holm with the plan's count of 7.
  ROWLAB : 7 random blocks, chapters as rows; rowlab_core.run_all. Row question found if any R test passes Holm
           over the 9 tests (rowlab_core.verdicts).
  PICREC : 6 random blocks (18 rows; the manuscript test had 17 rows on 6 pages); picrec_core.Q1, exact. Found if
           p <= 0.05 and below the page-position guard's p.
999 shuffles a test. Fixed seed.
"""
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import gerard_core as gc      # noqa: E402
import picrec_core as pc      # noqa: E402
import recipe_core as rc      # noqa: E402
import rowlab_core as rl      # noqa: E402

DRAWS = 100
NS = 999


def page(name, groups):
    gs = []
    for labs, text in groups:
        g = rc.Group()
        g.labels = [(w, "Lf") for w in labs]
        g.paras = [text] if text else []
        gs.append(g)
    return rc.RPage(name, gs, [])


def run_of(chapters_idx, start, need, count):
    """Consecutive chapters from position start (wrapping) until count(chosen) >= need."""
    out, total, k = [], 0, start
    while total < need and len(out) < len(chapters_idx):
        i = chapters_idx[k % len(chapters_idx)]
        out.append(i)
        total += count(i)
        k += 1
    return out


def main(step):
    t0 = time.time()
    book = gc.Herbal()
    deg = gc.Degrader(book, step)
    nb = len(book.blocks)
    odd = [i for i in range(len(book.chapters)) if i % 2 == 1]
    even = [i for i in range(len(book.chapters)) if i % 2 == 0]
    out = {"step": step, "step_name": gc.STEP_NAMES[step], "draws": DRAWS, "shuffles": NS, "rules": {}}
    for rule in ("L1", "L2"):
        ct, _pt, labels = deg.build(rule)
        by_ch = {}
        for i, _j, _p, w in labels:
            by_ch.setdefault(i, []).append(w)
        found = Counter()
        unseen_share, a_obs, q1_p = [], [], []
        for d in range(DRAWS):
            rng = np.random.default_rng([gc.SEED, 100 + d])          # same draws at every step
            # A_row
            blks = sorted(rng.choice(nb, 7, replace=False))
            rbook = rc.Book([page(f"b{k}", [(by_ch.get(i, []), ct[i]) for i in book.blocks[k]]) for k in blks],
                            Counter(), [])
            a = rc.test_A_row(rbook, NS, np.random.default_rng([gc.SEED, 200 + d]))
            a_obs.append(a["observed"] if a else None)
            found["A_row"] += bool(a and a["p"] <= 0.05 / 7)
            # B
            s_odd = int(rng.integers(len(odd)))
            chs = run_of(odd, s_odd, 143, lambda i: len(by_ch.get(i, [])))
            labs = [w for i in chs for w in by_ch.get(i, [])][:143]
            pool = [w for i in chs for w in ct[i]]
            ctrl = [pool[k] for k in rng.choice(len(pool), min(1280, len(pool)), replace=False)]
            s_even = int(rng.integers(len(even)))
            run = run_of(even, s_even, 6720, lambda i: len(ct[i]))
            running = Counter([w for i in run for w in ct[i]][:6720])
            bres = rc.test_B(rc.Book([page("odd", [(labs, ctrl)])], running, []), NS,
                             np.random.default_rng([gc.SEED, 300 + d]))
            hb = gc.holm_fixed({k: v["p"] for k, v in bres.items()}, m=7)
            found["B"] += any(hb.values())
            unseen_share.append(bres["B_unseen"]["observed"])
            # ROWLAB
            blks2 = sorted(rng.choice(nb, 7, replace=False))
            pages = {f"b{k}": [[tuple(w) for w in by_ch[i]] for i in book.blocks[k] if by_ch.get(i)] for k in blks2}
            ls = rl.LabelSet(pages)
            rres = rl.run_all(ls, NS, gc.SEED + d, chunk=200)
            v = rl.verdicts(rres)["verdicts"]
            found["ROWLAB row"] += v["row"] == "lead"
            found["ROWLAB page"] += v["page"] == "lead"
            # PICREC (rule-independent, counted under L1 only)
            if rule == "L1":
                blks3 = sorted(rng.choice(nb, 6, replace=False))
                idx = [i for k in blks3 for i in book.blocks[k]]
                page_of = [k for k in blks3 for _ in book.blocks[k]]
                q = pc.Q1(page_of)
                dr = [len(book.chapters[i]["figs"]) for i in idx]
                wd = [max(len(ct[i]), 1) for i in idx]
                _o, p = q.p(dr, wd)
                _og, pg = q.p(pc.top_first(q), wd)
                q1_p.append(p)
                found["PICREC"] += (p <= 0.05 and p < pg)
        out["rules"][rule] = {
            "share of draws found": {k: round(v / DRAWS, 3) for k, v in sorted(found.items())},
            "B: share of labels never in the 6,720-word running text (mean over draws)":
                round(float(np.mean(unseen_share)), 4),
            "B: range over draws": [round(float(np.min(unseen_share)), 3), round(float(np.max(unseen_share)), 3)],
            "A_row: mean share of labels found in own chapter":
                round(float(np.mean([x for x in a_obs if x is not None])), 4),
        }
        if q1_p:
            out["rules"][rule]["PICREC: median p"] = round(float(np.median(q1_p)), 4)
        print(rule, out["rules"][rule], round(time.time() - t0), "s", flush=True)
    out["seconds"] = round(time.time() - t0)
    (ROOT / "results" / f"gerard_size_{step}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
