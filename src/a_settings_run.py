"""Currier A: do the four page spelling settings go with the section of the book, and with page order?

Copies section_run.py and leaf_run.py with the language changed to A. Currier A pages with 15 or more cases of a
choice (pagetail_run.MIN_PAGE). A has 71 herbal pages, 10 pharmaceutical, 2 stars and 1 text-only, and nearly all
pages are hand 1, so a hand test is not possible and the section test is in practice herbal against pharmaceutical.

  1. share of page-to-page variation between sections, against sections dealt at random among the pages (2,000)
  2. page order: two sides of one leaf, back of one leaf and front of the next, two pages apart (leaf_run.py),
     each against page rates dealt at random (2,000); and the leaf links again with each section's mean taken out

    python -I src/a_settings_run.py
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetail_run as pt
from loader import ROOT, load
from section_run import share

SEED, N = 20261227, 2000
LANG = "A"


def main():
    pages = load()
    rng = random.Random(SEED)
    sec = {i: p.section for i, p in enumerate(pages)}
    out = {}
    for name, fn in pt.SWITCHES.items():
        rates, _n = pt.page_rates(pt.tokens(pages, LANG, fn))
        ps = sorted(rates)
        res = {"pages": len(ps), "pages by section": {}}
        for p in ps:
            res["pages by section"][sec[p]] = res["pages by section"].get(sec[p], 0) + 1
        obs = share(rates, sec)
        null = []
        for _ in range(N):
            gs = [sec[p] for p in ps]
            rng.shuffle(gs)
            null.append(share(rates, dict(zip(ps, gs))))
        res["share of page variation between sections"] = {"share": round(obs, 3), "if dealt at random": round(sum(null) / N, 3),
                                                           "p": round((1 + sum(x >= obs for x in null)) / (N + 1), 4)}
        means = defaultdict(list)
        for p in ps:
            means[sec[p]].append(rates[p])
        res["section means"] = {k: [len(v), round(sum(v) / len(v), 2)] for k, v in means.items()}
        left = {p: rates[p] - sum(means[sec[p]]) / len(means[sec[p]]) for p in ps}
        same = [(a, b) for a, b in zip(ps, ps[1:]) if b == a + 1 and pages[a].leaf == pages[b].leaf]
        nxt = [(a, b) for a, b in zip(ps, ps[1:]) if b == a + 1 and pages[a].leaf != pages[b].leaf]
        two = [(a, b) for a in ps for b in ps if b == a + 2]
        for tag, rt in (("", rates), ("section taken out: ", left)):
            vals = [rt[p] for p in ps]
            for label, pairs in (("two sides of one leaf", same), ("back of one leaf and front of the next", nxt),
                                 ("two pages apart", two)):
                f = lambda r: pt.corr([r[a] for a, _b in pairs], [r[b] for _a, b in pairs], [1] * len(pairs))
                o = f(rt)
                if o is None:
                    res[tag + label] = {"pairs": len(pairs)}
                    continue
                null = []
                for _ in range(N):
                    sh = vals[:]
                    rng.shuffle(sh)
                    x = f(dict(zip(ps, sh)))
                    if x is not None:
                        null.append(x)
                res[tag + label] = {"pairs": len(pairs), "r": round(o, 3),
                                    "p": round((1 + sum(x >= o for x in null)) / (len(null) + 1), 4)}
        out[name] = res
    (ROOT / "results" / "a_settings.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out.items():
        print(k)
        for a, b in v.items():
            print("   ", a, json.dumps(b))


if __name__ == "__main__":
    main()
