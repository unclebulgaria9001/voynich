"""TIE3: the statistics. They are handed lines of words, the width of every space, and the page of every line.
This file never reads any text by itself.

Pairs: two neighbouring words in a line across a SURE space whose width is known (use=True). Each pair has:
  y   the first word ends in y          q   the second word starts with q
  w   the width of the space            half  narrow or wide: below or above the middle width of that page's pairs
The split into halves is made inside each page, so a page that is written tight or loose as a whole cannot pass for
the effect.

Statistics
  1. FADE.  theta = log odds ratio of (y, q) in the narrow half, and in the wide half (0.5 added to every cell).
     fade = theta_narrow - theta_wide. Calibrated by a shuffle of the widths among the pairs of the same page and the
     same place class (last space of the line or not), which keeps the width layout and breaks any tie between
     width and words: fade_z = (fade - shuffle mean) / shuffle spread.
     "Same part" = theta_wide; "fading part" = theta_narrow - theta_wide; "share same" = theta_wide / theta_narrow.
  2. NEIGHBOUR (habit against reverse cause). Logistic fit of q on: the own width, as tenths of its page's widths
     (ranked inside page and place class), each tenth with its own y effect; the place of the pair (first or last of
     the line, each also times y); and the mean width of the neighbouring sure spaces in the same line (clipped to
     0.3 to 3.5, centred on the page), alone and times y. gamma = the y-times-
     neighbour coefficient, as a z value. If the word follows the width (habit), the neighbours add nothing once the
     own width is known (or, if the hand follows the line's rhythm, they point the same way as the own width:
     gamma <= 0). If the width follows the word (reverse cause), a y-then-q space is narrower than its neighbours,
     so with the own width held, WIDER neighbours mean MORE q after y: gamma > 0.
  3. FAMILY (chosen or changed), from tie2_core: dLL = log-likelihood(changed) - log-likelihood(chosen) on the
     o-body / qo-body family counts. Worked out on all pairs, the narrow half and the wide half. Calibrated by a
     shuffle that keeps every word where it is and only moves the label "first word ends in y" among the pairs whose
     first word ends in y or in a sign other than n, l, r, inside the same place class and half. Pairs after n, l, r
     keep their own settings, so the background habits are the same in the real and the shuffled counts.
     cal = dLL - shuffle mean. diff = cal_narrow - cal_wide: above zero, the narrow (close) pairs lean more to
     "changed" than the wide ones, so the part that fades looks changed; below zero it looks chosen.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np

from tie2_core import families, stratum_dll

NLR = ("n", "l", "r")


def pairs(lines, widths, pages, use=None):
    """Arrays describing every usable pair. use: optional list of bool arrays (per line, per space)."""
    fams = families(lines)
    fidx = {b: i for i, b in enumerate(fams)}
    page_id = {p: i for i, p in enumerate(dict.fromkeys(pages))}
    cols = {k: [] for k in ("page", "y", "nlr", "q", "w", "last", "first", "fam", "form", "nb")}
    for li, line in enumerate(lines):
        w = widths[li]
        ok = ~np.isnan(w)
        if use is not None:
            ok = ok & use[li]
        n = len(line)
        for k in range(n - 1):
            if not ok[k]:
                continue
            a, b = line[k], line[k + 1]
            cols["page"].append(page_id[pages[li]])
            cols["y"].append(a[-1] == "y")
            cols["nlr"].append(a[-1] in NLR)
            cols["q"].append(b[0] == "q")
            cols["w"].append(w[k])
            cols["last"].append(k + 1 == n - 1)
            cols["first"].append(k == 0)
            if b[0] == "q" and b[1:] in fidx:
                cols["fam"].append(fidx[b[1:]]); cols["form"].append(0)
            elif b in fidx:
                cols["fam"].append(fidx[b]); cols["form"].append(1)
            else:
                cols["fam"].append(-1); cols["form"].append(-1)
            nb = [w[j] for j in (k - 1, k + 1) if 0 <= j < n - 1 and ok[j]]
            cols["nb"].append(np.mean(nb) if nb else np.nan)
    out = {k: np.array(v) for k, v in cols.items()}
    out["n_fam"] = len(fams)
    return out


def halves(page, w, rng=None):
    """True = narrow: below the page's middle width (ranks, ties broken at random)."""
    narrow = np.zeros(len(w), dtype=bool)
    rng = rng or np.random.default_rng(0)
    jitter = rng.random(len(w)) * 1e-6
    for p in np.unique(page):
        i = np.flatnonzero(page == p)
        order = np.argsort(w[i] + jitter[i], kind="stable")
        narrow[i[order[: len(i) // 2]]] = True
        if len(i) % 2 and rng.random() < 0.5:          # odd count: the middle pair goes to either half
            narrow[i[order[len(i) // 2]]] = True
    return narrow


def log_or(y, q):
    a = (y & q).sum() + 0.5
    b = (y & ~q).sum() + 0.5
    c = (~y & q).sum() + 0.5
    d = (~y & ~q).sum() + 0.5
    return float(np.log(a * d / (b * c)))


def fade(P, n_shuffle=200, seed=0):
    rng = np.random.default_rng(seed)
    narrow = halves(P["page"], P["w"], rng)
    tn, tw = log_or(P["y"][narrow], P["q"][narrow]), log_or(P["y"][~narrow], P["q"][~narrow])
    f = tn - tw
    groups = [np.flatnonzero((P["page"] == p) & (P["last"] == l))
              for p in np.unique(P["page"]) for l in (False, True)]
    groups = [g for g in groups if len(g) > 1]
    null = []
    for _ in range(n_shuffle):
        w = P["w"].copy()
        for g in groups:
            w[g] = w[rng.permutation(g)]
        nr = halves(P["page"], w, rng)
        null.append(log_or(P["y"][nr], P["q"][nr]) - log_or(P["y"][~nr], P["q"][~nr]))
    null = np.array(null)
    return {"theta_narrow": tn, "theta_wide": tw, "fade": f, "share_same": tw / tn if tn else float("nan"),
            "fade_z": float((f - null.mean()) / null.std()), "narrow": narrow}


def _logit_fit(X, yv, iters=30):
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b))
        Wt = p * (1 - p)
        H = X.T @ (X * Wt[:, None]) + 1e-6 * np.eye(X.shape[1])
        step = np.linalg.solve(H, X.T @ (yv - p))
        b += step
        if np.abs(step).max() < 1e-8:
            break
    p = 1 / (1 + np.exp(-X @ b))
    H = X.T @ (X * (p * (1 - p))[:, None]) + 1e-6 * np.eye(X.shape[1])
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return b, se


def neighbour(P, bins=10):
    """gamma: the y-times-neighbour-width coefficient, with the own width held FLEXIBLY (tenths of the page's
    widths, each with its own y effect), so a curved habit cannot leak into the neighbour term."""
    ok = ~np.isnan(P["nb"])
    page, w, nb = P["page"][ok], P["w"][ok], np.clip(P["nb"][ok], 0.3, 3.5)
    y, q = P["y"][ok].astype(float), P["q"][ok].astype(float)
    last, first = P["last"][ok].astype(float), P["first"][ok].astype(float)
    tenth = np.zeros(len(w), dtype=int)
    nc = nb.copy()
    for p in np.unique(page):
        i = page == p
        nc[i] -= nb[i].mean()
        for l in (0, 1):                                 # own width ranked within page AND place class
            j = np.flatnonzero(i & (last == l))
            if len(j):
                r = np.argsort(np.argsort(w[j], kind="stable"), kind="stable")
                tenth[j] = np.minimum(bins - 1, (r * bins) // len(j))
    D = np.eye(bins)[tenth]
    X = np.column_stack([D, D * y[:, None], last, first, y * last, y * first, nc, y * nc])
    b, se = _logit_fit(X, q)
    return {"gamma": float(b[-1]), "gamma_z": float(b[-1] / se[-1]), "pairs": int(ok.sum())}


def family_table(fam, form, setting, n_fam, min_family=4):
    n = np.zeros((n_fam, 2, 2))
    ok = fam >= 0
    np.add.at(n, (fam[ok], form[ok], setting[ok].astype(int)), 1)
    keep = n.sum(axis=(1, 2)) >= min_family
    return n[keep]


def family(P, sel, n_shuffle=10, rng=None):
    """Raw dLL and the shuffle-calibrated value, on the pairs picked by sel (bool array)."""
    rng = rng or np.random.default_rng(1)
    fam, form, y = P["fam"][sel], P["form"][sel], P["y"][sel]
    nlr, first, last = P["nlr"][sel], P["first"][sel], P["last"][sel]
    raw = stratum_dll(family_table(fam, form, y, P["n_fam"]))
    movable = ~nlr                                       # y or a clean other ending
    groups = [np.flatnonzero(movable & (first == a) & (last == b)) for a in (False, True) for b in (False, True)]
    null = []
    for _ in range(n_shuffle):
        ys = y.copy()
        for g in groups:
            ys[g] = y[rng.permutation(g)]
        null.append(stratum_dll(family_table(fam, form, ys, P["n_fam"]))["dll"])
    null = np.array(null)
    return {"dll": raw["dll"], "cal": float(raw["dll"] - null.mean()), "null_sd": float(null.std()),
            "pairs": raw["pairs"]}


def link(P, sel=None):
    """y-then-q seen against chance, on the usable pairs."""
    y, q = (P["y"], P["q"]) if sel is None else (P["y"][sel], P["q"][sel])
    return float((y & q).sum() * len(y) / max(y.sum() * q.sum(), 1))


def all_stats(lines, widths, pages, use=None, n_shuffle=10, seed=0):
    P = pairs(lines, widths, pages, use)
    F = fade(P, seed=seed)
    narrow = F.pop("narrow")
    rng = np.random.default_rng(seed + 7)
    every = np.ones(len(narrow), dtype=bool)
    out = {"pairs": int(len(narrow)), "link": link(P), "link_narrow": link(P, narrow), "link_wide": link(P, ~narrow)}
    out.update(F)
    out.update({f"nb_{k}": v for k, v in neighbour(P).items()})
    for name, sel in (("all", every), ("narrow", narrow), ("wide", ~narrow)):
        r = family(P, sel, n_shuffle, rng)
        out[f"fam_{name}_dll"] = r["dll"]
        out[f"fam_{name}_cal"] = r["cal"]
        out[f"fam_{name}_sd"] = r["null_sd"]
        out[f"fam_{name}_pairs"] = r["pairs"]
    out["fam_diff"] = out["fam_narrow_cal"] - out["fam_wide_cal"]
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in out.items()}
