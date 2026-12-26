"""ALTLINES step 0: re-create the cycles test D find (one common bathing word comes back every second line)
with fresh code, not the cycles_common functions.

    python -I src/altlines_step0.py

What test D did (src/cycles_run.py part_d, src/cycles_common.py text_seqs/scan): bathing ("balneological")
open pages that have paragraph text; lines of paragraph text in file order; for the section's k-th most common
paragraph word, a 0/1 value per line (word present); values standardised (mean 0, sd 1); statistic at gap L =
mean of x[i]*x[i+L] over pairs in the same run of neighbouring leaves (pairs may cross paragraphs and pages);
null = 10,000 shuffles of the lines inside each page. Writes results/altlines_step0.json.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load  # noqa: E402

SEED = 20261226 + 0
S = 10000


def leafno(name):
    return int(re.match(r"f(\d+)", name).group(1))


def main():
    pages = [p for p in load() if p.section == "balneological"
             and any(l.kind[:1] == "P" and l.words for l in p.lines)]
    runs, r, last = [], 0, None
    for p in pages:
        n = leafno(p.name)
        if last is not None and n not in (last, last + 1):
            r += 1
        runs.append(r)
        last = n
    lines, page_id, run_id = [], [], []
    for i, p in enumerate(pages):
        for l in p.lines:
            if l.kind[:1] == "P" and l.words:
                lines.append(l)
                page_id.append(i)
                run_id.append(runs[i])
    page_id, run_id = np.array(page_id), np.array(run_id)
    freq = Counter(w for l in lines for w in l.words)
    top = freq.most_common(5)
    rng = np.random.default_rng(SEED)
    out = {"pages": [p.name for p in pages], "lines": len(lines), "top 5 words": top, "words": []}
    keys = rng.random((S, len(lines))) + page_id[None, :] * 2.0
    perm = np.argsort(keys, axis=1, kind="stable")
    for rank, (w, c) in enumerate(top, 1):
        x = np.array([float(w in l.words) for l in lines])
        x = (x - x.mean()) / x.std()
        res = {"rank": rank, "word": w, "tokens": c, "lines with it": int(sum(w in l.words for l in lines))}
        for L in (1, 2, 3, 4, 5, 6):
            same = run_id[:-L] == run_id[L:]
            obs = float((x[:-L] * x[L:])[same].mean())
            X = x[perm]
            null = (X[:, :-L] * X[:, L:])[:, same].mean(axis=1)
            k = int((null >= obs - 1e-12).sum())
            res[f"gap {L}"] = {"pairs": int(same.sum()), "observed": round(obs, 5),
                               "shuffle mean": round(float(null.mean()), 5),
                               "z": round(float((obs - null.mean()) / null.std()), 3),
                               "p (shuffles reaching it)": (k + 1) / (S + 1)}
        out["words"].append(res)
        print(rank, w, c, {g: (res[g]["observed"], res[g]["z"]) for g in res if g.startswith("gap")}, flush=True)
    (ROOT / "results/altlines_step0.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
