"""HANDS2, added after the planned run (not in results/hands2_plan.json): the same model inside Currier B only.

Why added: in the planned run, which mixes Currier A and B pages, "hand beyond section" inside the herbal pages is
mostly hand 1 (all Currier A) against the Currier B hands, so it measures language as much as scribe. This run keeps
the same habits, factors, shuffles and seed, but uses only Currier B pages of the explore half. It also counts how
many free columns hand adds once quire (and language) are in the model: if none, hand cannot be separated at all.

    python -I src/hands2_b_run.py
"""
import json
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hands2_run as h2
from loader import ROOT, load

SEED = 20261226


def free_columns(keys, info, add, given):
    base = [h2.dummies([info[k][g] for k in keys]) for g in given]
    X0 = np.column_stack([np.ones(len(keys))] + [b for b in base if b.shape[1]])
    X1 = np.column_stack([X0, h2.dummies([info[k][add] for k in keys])])
    return int(np.linalg.matrix_rank(X1) - np.linalg.matrix_rank(X0))


def main():
    rng = random.Random(SEED)
    nprng = np.random.default_rng(SEED)
    pages = load()
    explore = set(json.loads((ROOT / "data" / "tie_split.json").read_text(encoding="utf-8"))["explore"])
    E = [i for i, p in enumerate(pages) if p.leaf in explore]
    info = {}
    for i in E:
        p = pages[i]
        info[i] = {"name": p.name, "hand": p.hand or "none", "language": p.language or "none",
                   "section": p.section or "none", "quire": p.quire, "sheet": p.quire + p.bifolio,
                   "order": i, "words": sum(len(l.words) for l in h2.para(p))}
    units = h2.unit_values(pages, E)          # stem rates pooled over the explore half, as in the planned run
    used_all = [i for i in E if h2.page_ok_extra(pages[i])]
    used_b = [i for i in used_all if info[i]["language"] == "B"]
    out = {"status": "added after the planned run; exploratory; explore half only; Currier B pages",
           "free columns hand adds": {
               "all explore pages, after quire + language": free_columns(used_all, info, "hand", ["quire", "language"]),
               "all explore pages, after quire + language + section": free_columns(used_all, info, "hand",
                                                                                  ["quire", "language", "section"]),
               "Currier B, after quire": free_columns(used_b, info, "hand", ["quire"]),
               "Currier B, after section": free_columns(used_b, info, "hand", ["section"]),
               "section adds in Currier B, after hand": free_columns(used_b, info, "section", ["hand"]),
               "quire adds in Currier B, after hand": free_columns(used_b, info, "quire", ["hand"])},
           "models": {}}
    for name in h2.SWITCH_NAMES + h2.EXTRA_NAMES:
        vals = {i: v for i, v in h2.page_values(units, name, pages).items() if info[i]["language"] == "B"}
        m = h2.model_one(vals, info, rng)
        out["models"][name] = {"pages": m["pages"], "alone": m["alone"], "structured": m["structured"]}
        print(name, m["pages"], {t: (r["extra share"], r["p"]) for t, r in m["structured"].items()}, flush=True)

    h2.SIM_REPS = 20
    sims = {}
    for name in h2.SWITCH_NAMES:
        d, toks, base = units[name]
        keep = {i for i in d if info[i]["language"] == "B"}
        sub = ({i: v for i, v in d.items() if i in keep}, [t for t in toks if t[0] in keep], base)
        sims[name] = h2.simulate({name: sub}, name, info, pages, rng, nprng)
    out["planted answer, Currier B only (20 runs per design)"] = sims

    tests = []
    for name, m in out["models"].items():
        for f, r in m["alone"].items():
            tests.append((f"B only alone | {name} | {f}", r["p"]))
        for t, r in m["structured"].items():
            tests.append((f"B only structured | {name} | {t}", r["p"]))
    hl = h2.holm(tests)
    out["tests"] = {"count": len(tests), "raw p <= 0.05": sum(x["p"] <= 0.05 for x in hl),
                    "Holm p <= 0.05 (inside this family)": sum(x["holm p"] <= 0.05 for x in hl), "list": hl}
    (ROOT / "results" / "hands2_b.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out["free columns hand adds"]), out["tests"]["count"], out["tests"]["raw p <= 0.05"],
          out["tests"]["Holm p <= 0.05 (inside this family)"])


if __name__ == "__main__":
    main()
