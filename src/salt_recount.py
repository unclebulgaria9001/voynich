"""Round 19: a recount of the one real run (results/salt_real.json), written from scratch.

It does not import src/salt_core.py. It shares only the page loader, the paragraph splitter, the frozen structure file
and the merged flower counts, so a mistake in those would not show. Differences from the run: every unit is really
turned back by its own setting and every pair of settings is worked out directly (the run used a shortcut that turns
only one unit of a pair), its own shuffle code, another seed, and 9,999 shuffles in place of 999.
A check on the run, not a new test. Open pages only. No word is saved or printed.

    python -I src/salt_recount.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import glyphs, held_back_leaves, load
from salt_structure import paragraphs_of

SHUF, SEED, STEP = 9999, 7310, 500
MODS = [2, 3, 4, 5, 6, 8, 12, None]

st = json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8"))
flowers = {p: v["flowers"] for p, v in json.loads((ROOT / "data/salt/drawn_counts.json").read_text(
    encoding="utf-8"))["values"].items() if "flowers" in v}
leaves = st["leaves"]
pages = load()
assert not {p.leaf for p in pages} & set(held_back_leaves())
text = {p.name: [[tuple(glyphs(w)) for w in para] for para in paragraphs_of(p)] for p in pages}


def counts(words, style):
    """3 x 21 table: first signs, last signs, all signs, in the style's frequency order (last place = other)."""
    place = {g: i for i, g in enumerate(st["orders"][style]["freq"])}
    t = np.zeros((3, 21))
    for w in words:
        t[0, place.get(w[0], 20)] += 1
        t[1, place.get(w[-1], 20)] += 1
        for g in w:
            t[2, place.get(g, 20)] += 1
    return t / t.sum(1, keepdims=True)


def moved(style, order, kind, k):
    """Where the sign at each place goes when setting k is undone."""
    freq, row = st["orders"][style]["freq"], st["orders"][style][order]
    at = [freq.index(g) for g in row]
    to = list(range(21))
    if kind == "disc":
        for i in range(20):
            to[at[i]] = at[(i - k) % 20]
    elif k > 0:
        for i in range(10):
            j = 10 + (i + k - 1) % 10
            to[at[i]], to[at[j]] = at[j], at[i]
    return to


def ent(x):
    return -np.sum(np.where(x > 0, x * np.log2(np.where(x > 0, x, 1.0)), 0.0), -1)


def alike(a, b):
    return 1 - (ent((a + b) / 2) - (ent(a) + ent(b)) / 2)


# units: whole leaves, whole pages, pages without their first word
units = {"leaf": [], "page": [], "page-1": []}
for li, l in enumerate(leaves):
    rank = {g: i for i, g in enumerate(st["ranking"][l["style"]])}
    paras = [text[p["page"]] for p in l["pages"]]
    units["leaf"].append(dict(leaf=li, page=0, prof=counts([w for pg in paras for q in pg for w in q], l["style"]),
                              depth=l["depth"], folio=l["folio"]))
    for pj, (p, pg) in enumerate(zip(l["pages"], paras)):
        ws = [w for q in pg for w in q]
        base = dict(leaf=li, page=pj)
        units["page"].append(dict(base, prof=counts(ws, l["style"]), lines=p["lines"], paragraphs=len(pg),
                                  drawn_flowers=flowers.get(p["page"], -1)))
        units["page-1"].append(dict(base, prof=counts(ws[1:], l["style"]), page_first=rank.get(ws[0][0], len(rank))))
GRAIN = {"depth": "leaf", "folio": "leaf", "lines": "page", "paragraphs": "page", "drawn_flowers": "page",
         "page_first": "page-1"}

# shuffles: inside a stratum, sheets with equally many leaves trade places as blocks
rng = np.random.default_rng(SEED)
blocks = {}
for li in sorted(range(len(leaves)), key=lambda i: leaves[i]["position_in_quire"]):
    blocks.setdefault((leaves[li]["stratum"], leaves[li]["sheet"]), []).append(li)
classes = {}
for (s, _), b in blocks.items():
    classes.setdefault((s, len(b)), []).append(b)
source_leaf = np.tile(np.arange(len(leaves)), (SHUF + 1, 1))
for q in range(1, SHUF + 1):
    for bs in classes.values():
        for a, o in enumerate(rng.permutation(len(bs))):
            source_leaf[q, bs[a]] = bs[o]

top = np.full(SHUF + 1, -np.inf)
rec, keep = [], {}
for g, us in units.items():
    pairs = np.array([(a, b) for a in range(len(us)) for b in range(a) if leaves[us[a]["leaf"]]["stratum"] ==
                      leaves[us[b]["leaf"]]["stratum"]])
    A, B = pairs[:, 0], pairs[:, 1]
    prof = np.array([u["prof"] for u in us])
    raw = alike(prof[A], prof[B])
    width = raw.std(0)
    before = (raw / width).mean()
    where = {(u["leaf"], u["page"]): x for x, u in enumerate(us)}
    take = np.zeros((SHUF + 1, len(us)), int)
    for x, u in enumerate(us):
        for lj in range(len(leaves)):
            n = 1 if g == "leaf" else len(leaves[lj]["pages"])
            take[source_leaf[:, u["leaf"]] == lj, x] = where[(lj, u["page"] % n)]
    for kind, size in (("disc", 20), ("row", 11)):
        for order in ("freq", "f57v", "eva"):
            turned = np.zeros((size,) + prof.shape)
            for k in range(size):
                for x, u in enumerate(us):
                    turned[k, x][:, moved(leaves[u["leaf"]]["style"], order, kind, k)] = us[x]["prof"]
            tab = np.array([[(alike(turned[a, A], turned[b, B]) / width).mean(-1) for b in range(size)]
                            for a in range(size)], dtype=np.float32)
            for src in [s for s in GRAIN if GRAIN[s] == g]:
                own = np.array([u[src] for u in us])
                for m in MODS:
                    for way in ((1, -1) if kind == "disc" else (1,)):
                        k = np.where(own >= 0, (own % (m or size)) % size * way % size, 0)
                        f = np.empty(SHUF + 1)
                        for i in range(0, SHUF + 1, STEP):
                            kk = k[take[i:i + STEP]]
                            f[i:i + STEP] = tab[kk[:, A], kk[:, B], np.arange(len(A))].mean(1, dtype=float) - before
                        z = (f - f.mean()) / f.std() if f.std() > 1e-9 else np.zeros_like(f)
                        top = np.maximum(top, z)
                        rec.append(dict(kind=kind, source=src, order=order, modulus=m or "raw", way=way,
                                        z=float(z[0]), fall=float(f[0]), chance_mean=float(f.mean()),
                                        chance_sd=float(f.std())))
    print(g, len(us), "units", len(pairs), "pairs", flush=True)

best = max(rec, key=lambda r: r["z"])
bar = float(np.percentile(top[1:], 95))
named = max([r for r in rec if r["z"] >= bar] or [best], key=lambda r: r["fall"])
out = {"what": "recount of the salt loop's one real run, separate code", "combinations": len(rec), "shuffles": SHUF,
       "seed": SEED, "max z": float(top[0]), "p": float((1 + (top[1:] >= top[0] - 1e-6).sum()) / (SHUF + 1)),
       "95 in 100 mark on max z": bar, "named": named, "combinations past that mark": sum(r["z"] >= bar for r in rec),
       "largest fall of any combination": max(rec, key=lambda r: r["fall"]),
       "combinations with fall at least -1": sum(r["fall"] >= -1 for r in rec),
       "combinations with fall above 0": sum(r["fall"] > 0 for r in rec),
       "best five by z": sorted(rec, key=lambda r: -r["z"])[:5]}
(ROOT / "results/salt_recount.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
