"""Recount of the sheet re-checks (RESHEET-RESULT.md), written fresh after the run. Does not use resheet_core.

Open pages only (loader.load). Same numbers as the plan, worked out again; other seed, 100,000 shuffles.
Then the label puzzle: extra share found with two different ways of working out the expected catch, on matched
sets of label words. Those figures are described only: no p value, no new test.

    python -I src/resheet_recount.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetail_run as pt
from loader import ROOT, glyphs, load

N, SEED = 100000, 987123
rng = np.random.default_rng(SEED)
pages = load()
sheet = [p.quire + p.bifolio for p in pages]
out = {"shuffles": N, "seed": SEED, "tests": {}}


def share(x, w, codes, G):
    """codes: shuffles x pages. Weighted between-group share of variation."""
    w = w / w.sum()
    m = (x * w).sum()
    tot = (w * (x - m) ** 2).sum()
    b = np.zeros(len(codes))
    for g in range(G):
        on = codes == g
        wg = on @ w
        mg = np.divide(on @ (w * x), wg, out=np.full(len(codes), m), where=wg > 0)
        b += wg * (mg - m) ** 2
    return b / tot


def share_test(lang, switch, by, weighted):
    n, s = defaultdict(int), defaultdict(int)
    for i, _stem, v in pt.tokens(pages, lang, pt.SWITCHES[switch]):
        n[i] += 1
        s[i] += v
    idx = [i for i in sorted(n) if n[i] >= 15 and getattr(pages[i], by)]
    x = np.array([s[i] / n[i] for i in idx])
    w = np.array([n[i] if weighted else 1 for i in idx], float)
    names = sorted({getattr(pages[i], by) for i in idx})
    lab = np.array([names.index(getattr(pages[i], by)) for i in idx])
    us = defaultdict(list)
    for k, i in enumerate(idx):
        us[sheet[i]].append(k)
    whole = [u for u in us.values() if len(set(lab[u])) == 1]
    obs = share(x, w, lab[None, :], len(names))[0]
    first = np.array([lab[u[0]] for u in whole])
    hits = tot = 0
    for _ in range(N // 5000):
        L = np.tile(lab, (5000, 1))
        d = rng.permuted(np.tile(first, (5000, 1)), axis=1)
        for j, u in enumerate(whole):
            L[:, u] = d[:, [j]]
        z = share(x, w, L, len(names))
        hits += int((z >= obs - 1e-9).sum())
        tot += z.sum()
    return {"pages": len(idx), "sheets that move": len(whole), "share": obs, "shuffled mean": tot / N, "p": (1 + hits) / (1 + N)}


T = out["tests"]
T["1 B one e / two e"] = share_test("B", "one e / two e", "section", False)
T["1 B ch / sh"] = share_test("B", "ch / sh", "section", False)
T["1 A k / t"] = share_test("A", "k / t", "section", False)
T["2 one e / two e"] = share_test("B", "one e / two e", "hand", True)


# ---------------------------------------------------------------- labels
def words(p, kinds):
    return [tuple(glyphs(w)) for l in p.lines if l.kind[0] in kinds for w in l.words]


def near(a, b):
    """same word, or one sign changed, added or dropped"""
    if len(a) > len(b):
        a, b = b, a
    if len(b) - len(a) > 1:
        return False
    k = 0
    while k < len(a) and a[k] == b[k]:
        k += 1
    return a[k + 1:] == b[k + 1:] if len(a) == len(b) else a[k:] == b[k + 1:]


keep = [i for i, p in enumerate(pages) if words(p, "PCR")]
labs = [words(pages[i], "L") for i in keep]
types = sorted({w for l in labs for w in l})
at = {w: k for k, w in enumerate(types)}
C = np.zeros((len(keep), len(types)))
for r, l in enumerate(labs):
    for w in l:
        C[r, at[w]] += 1
H = np.zeros((len(types), len(keep)))
for q, i in enumerate(keep):
    voc = set(words(pages[i], "PCR"))
    for k, w in enumerate(types):
        H[k, q] = any(near(w, v) for v in voc)
n = C.sum(1)
sh = np.array([sheet[i] for i in keep])
gr = np.array([pages[i].section + "|" + pages[i].language for i in keep])
same_sheet, same_group = sh[:, None] == sh[None, :], gr[:, None] == gr[None, :]
eye = np.eye(len(keep), dtype=bool)
A = C @ H                                                   # label words of row page found in column page's text


def expected(pool):
    """share of the label words on the pool pages (row: text page, column: label page) found in each text"""
    P = pool.astype(float)
    k = P @ n
    return np.divide(np.einsum("qr,rq->q", P, A), k, out=np.full(len(k), np.nan), where=k > 0)


book = expected(~same_sheet)
D = A - n[:, None] * book[None, :]
obs = np.trace(D) / n.sum()
blocks = [np.where(gr == g)[0] for g in sorted(set(gr)) if n[gr == g].sum() > 0 and (gr == g).sum() > 1]
hits = tot = 0
for _ in range(N // 5000):
    z = np.zeros(5000)
    for b in blocks:
        q = rng.permuted(np.tile(b, (5000, 1)), axis=1)
        z += D[b[None, :], q].sum(1)
    alone = [k for k in range(len(keep)) if not any(k in b for b in blocks)]
    z = (z + sum(D[k, k] for k in alone)) / n.sum()
    hits += int((z >= obs - 1e-9).sum())
    tot += z.sum()
T["4b labels"] = {"label words": int(n.sum()), "extra share found": obs, "shuffled mean": tot / N, "p": (1 + hits) / (1 + N)}

ps = sorted((v["p"], k) for k, v in T.items())
go, holm = True, []
for r, (p, k) in enumerate(ps):
    go = go and p <= 0.05 / (5 - r)
    holm.append({"test": k, "p": p, "mark": 0.05 / (5 - r), "passes": bool(go)})
out["holm"] = holm

# ---------------------------------------------------------------- the label puzzle (described only)
places = {"own page": eye, "other pages of the sheet": same_group & same_sheet & ~eye, "other sheets": same_group & ~same_sheet}


def describe(M, rows, exp):
    """mean over the row page's label words of (found - expected), averaged over the text pages in M"""
    ok = M & ~np.isnan(exp)[None, :]
    use = rows & (ok.sum(1) > 0) & (n > 0)
    X = A - n[:, None] * np.nan_to_num(exp)[None, :]
    return {"label words": int(n[use].sum()), "extra share found": float(((X * ok).sum(1)[use] / ok.sum(1)[use]).sum() / n[use].sum())}


has = lambda m: (m.sum(1) > 0) & (n > 0)
every = n > 0
both = has(places["other sheets"])
all3 = both & has(places["other pages of the sheet"])
sect = expected(same_group & ~same_sheet)
diff_group = expected(~same_group & ~same_sheet)
puzzle = {}
for tag, rows in (("each place's own word set (as in the run)", every), ("only words that have another sheet in their section", both),
                  ("only words that have all three places", all3), ("words with no other sheet in their section", every & ~both)):
    puzzle[tag] = {"expected from the whole book": {k: describe(M, rows, book) for k, M in places.items() if (rows & has(M)).any()}}
    if (rows & both).any():
        puzzle[tag]["expected from the same section only"] = {k: describe(M, rows & both, sect) for k, M in places.items()}
puzzle["label words by section and writing style"] = {
    g: {"label words": int(n[gr == g].sum()), "sheets": len(set(sh[gr == g])), "labelled sheets": len(set(sh[(gr == g) & (n > 0)])),
        "own page": describe(eye, gr == g, book)["extra share found"],
        "other sheets": describe(places["other sheets"], gr == g, book)["extra share found"] if (both & (gr == g)).any() else None}
    for g in sorted(set(gr)) if n[gr == g].sum() > 0}
puzzle["labels from a different section met by these texts, expected from the whole book"] = describe(~same_group & ~same_sheet, every, book)
out["label puzzle, described only"] = puzzle
(ROOT / "results/resheet_recount.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8", newline="\n")
print(json.dumps(out, indent=1, default=float))
