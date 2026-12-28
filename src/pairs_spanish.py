"""PAIRS test: why does the Spanish medical book score at chance on the reviewer's first try? Real books only.

    python -I src/pairs_spanish.py

Uses the manuscript only for its layout (results/returns/layout.json: words per page and folded sheets). No
manuscript word is read. Writes results/pairs/spanish_diagnosis.json.

What it looks at, for the Spanish book and three books that pass, at full size (27,455 words, 159 pages):
  * every candidate figure of pairs_core, against the class shuffle and against a plain shuffle;
  * the share of words the class shuffle cannot move ("frozen");
  * how many far pairs the real text has that the shuffles lack, and the reverse, split by whether the pair uses
    one of the 50 most common words;
  * how the far pairs are spread: does the real text pile its repeats into fewer pairs used many times?
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

import pairs_core as C  # noqa: E402
import returns_texts as T  # noqa: E402
from loader import ROOT  # noqa: E402

OUT = ROOT / "results" / "pairs"


def far_pairs(Tx, pages):
    V = Tx.V
    where = defaultdict(set)
    use = Counter()
    for pi, ws in enumerate(pages):
        for k in (ws[:-1] * V + ws[1:]).tolist():
            where[k].add(pi)
            use[k] += 1
    out = {}
    for k, ps in where.items():
        a, b = divmod(k, V)
        if len(ps) >= 2 and not Tx.near(a, b) and C._far(sorted(ps), Tx.sheets):
            out[k] = use[k]
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    meta, _ = T.layout()
    sizes = T.sizes(meta)
    sheets = [m["bifolio"] for m in meta]
    res = {}
    for name in ("spanish_1545_medicine_sevillana-medicina.txt", "latin_0030_medicine_celsus.txt",
                 "german_1350_plants_megenberg-bavarian.txt", "italian_1568_plants_mattioli.txt"):
        pages = T.book(name, sizes)
        r = {"class": C.score(pages, sheets, kind="class"), "plain": C.score(pages, sheets, kind="plain")}
        Tx = C.Text(pages, sheets)
        r["frozen share (class shuffle)"] = round(C.frozen_share(Tx), 3)
        real = far_pairs(Tx, Tx.pages)
        rng = np.random.default_rng(3)
        sh = far_pairs(Tx, C.shuffle_class(Tx, rng))
        def split(keys, d):
            com = sum(1 for k in keys if Tx.common[k // Tx.V] or Tx.common[k % Tx.V])
            return {"pairs": len(keys), "with a top-50 word": com, "uses": int(sum(d[k] for k in keys))}
        r["far pairs only in the real text"] = split(set(real) - set(sh), real)
        r["far pairs only in one class shuffle"] = split(set(sh) - set(real), sh)
        r["far pairs in both"] = split(set(real) & set(sh), real)
        r["uses per far pair, real"] = round(float(np.mean(list(real.values()))), 2)
        r["uses per far pair, class shuffle"] = round(float(np.mean(list(sh.values()))), 2)
        top = Counter(w for p in pages for w in p).most_common(12)
        r["top 12 words with share"] = [(w, round(n / sum(sizes), 3)) for w, n in top]
        # the real pairs used most, and how many uses the shuffle keeps of them
        best = sorted(real, key=lambda k: -real[k])[:12]
        r["real far pairs used most (uses real / uses in shuffle)"] = [
            (Tx.words[k // Tx.V] + " " + Tx.words[k % Tx.V], real[k], sh.get(k, 0)) for k in best]
        res[name] = r
        print(name, json.dumps({k: r[k] for k in list(r)[2:]}, ensure_ascii=False)[:1500], flush=True)
        print("   class:", {f: r["class"][f + " score"] for f in C.FIGURES},
              " plain:", {f: r["plain"][f + " score"] for f in C.FIGURES}, flush=True)
    (OUT / "spanish_diagnosis.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
