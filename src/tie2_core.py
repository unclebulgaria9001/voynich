"""TIE2: the sharper "chosen or changed" test for the tie "word ends in y, next word starts with q".

This file holds the statistic only. It never reads any text by itself: it is handed lines of words.

    from tie2_core import score
    result = score(lines)        # lines: list of lines, a line is a list of words, a word is a tuple of signs

Words used here
- A "family" is a body B starting with o such that both B and q+B occur somewhere in the text (for example okeedy and
  qokeedy). q+B is the "front form", B the "bare form".
- A "pair" is two neighbouring words in the same line, across a sure space. Only pairs whose SECOND word is a
  family form are used. The "setting" of a pair is whether the FIRST word ends in y ("y") or not ("other").
- Pairs are split into 4 line strata by place: is the first word the first of its line, and is the second word
  the last of its line. Each stratum gets its own fit, so line-start and line-end habits cannot pass for the
  rule. The 4 results are added up.

The two models fitted to the counts n[b, form, setting] in each stratum (same number of free numbers each):

  CHOSEN   expected n[b, f, c] = w[b, f] * H[c, f]
           A form is picked with a pull that depends on its first sign and the setting, not on its body.
           So inside each form, body and setting are independent; the odds of the front form move by the same
           factor for every body.
  CHANGED  expected family total after setting c = u[b] * N[c]   (the body's frequency does not care about c)
           share of the bare form = x[b] * s[c],  s[other] = 1
           The word is chosen first, without looking back; then after some settings its front is added.
           So the bare share drops by the same FACTOR for every body, and the family total does not move.

The statistic is dLL = log-likelihood(CHANGED) - log-likelihood(CHOSEN), summed over strata.
Above zero leans to CHANGED, below zero to CHOSEN. It is also split into its two parts: the family totals
("total") and the choice of form inside the family ("form").
"""
import numpy as np

FIT_PSEUDO = 0.01            # added to every count while fitting CHANGED's form part only, to keep shares off 0 and 1


def families(lines):
    """Bodies B starting with o such that both B and q+B occur somewhere in these lines.

    Only o bodies: nearly every q word starts qo, and the realistic change rule (TIE.md section 4) is
    "q put in front of a word starting with o". Rare pairs such as aiin / qaiin are left out."""
    seen = {w for line in lines for w in line}
    return sorted({w[1:] for w in seen if len(w) >= 2 and w[0] == "q" and w[1] == "o" and w[1:] in seen})


def counts(lines, gaps=None, min_family=4, drop_ends=()):
    """n[stratum] arrays of shape (bodies, 2 forms [front, bare], 2 settings [other, y]).

    gaps: optional, same shape as lines minus one per line: True where the space may be used (sure space).
    drop_ends: last signs of the first word whose pairs are left out (for example ("n", "l", "r"), the endings
    with published pulls of their own on q and o words).
    """
    bodies = families(lines)
    index = {b: i for i, b in enumerate(bodies)}
    n = np.zeros((4, len(bodies), 2, 2))
    for li, line in enumerate(lines):
        last = len(line) - 1
        for k in range(last):
            if gaps is not None and not gaps[li][k]:
                continue
            a, w = line[k], line[k + 1]
            if a[-1] in drop_ends:
                continue
            if w[0] == "q" and w[1:] in index:
                b, f = index[w[1:]], 0
            elif w in index:
                b, f = index[w], 1
            else:
                continue
            stratum = 2 * (k == 0) + (k + 1 == last)
            n[stratum, b, f, int(a[-1] == "y")] += 1
    keep = n.sum(axis=(0, 2, 3)) >= min_family
    return n[:, keep], [b for b, k in zip(bodies, keep) if k]


def _poisson_ll(n, mu):
    mask = n > 0
    return float((n[mask] * np.log(mu[mask])).sum() - mu.sum())


def _binom_ll(k, m, p):
    """log-likelihood of k successes out of m, success chance p (constant term left out)."""
    out = 0.0
    a = k > 0
    out += float((k[a] * np.log(p[a])).sum())
    b = (m - k) > 0
    out += float(((m - k)[b] * np.log1p(-p[b])).sum())
    return out


def fit_chosen(n):
    """Inside each form, body and setting independent. Returns expected counts."""
    mu = np.zeros_like(n)
    for f in range(2):
        t = n[:, f, :]
        tot = t.sum()
        if tot > 0:
            mu[:, f, :] = np.outer(t.sum(1), t.sum(0)) / tot
    return mu


def _inner_a(no, nq, d, iters=60):
    """For each body: best log bare-share a, given log factor d for the y setting.

    no, nq: arrays (bodies, 2 settings). P(bare | body, setting) = exp(a + [0, d][setting]).
    """
    shift = np.array([0.0, d])
    bound = -max(0.0, d)                                     # a + shift must stay below 0
    share = (no[:, 0] + no[:, 1]) / (no + nq).sum(1)
    a = np.minimum(np.log(np.clip(share, 1e-6, 1 - 1e-6)), bound - 1e-6)
    for _ in range(iters):
        t = a[:, None] + shift[None, :]
        e = np.exp(t)
        g = (no - nq * e / (1 - e)).sum(1)
        h = -(nq * e / (1 - e) ** 2).sum(1)
        step = -g / np.minimum(h, -1e-12)
        new = a + step
        bad = new >= bound
        new[bad] = (a[bad] + bound) / 2                      # stay inside: halfway to the edge
        a = new
    return a


def _form_ll_changed(no, nq, d):
    a = _inner_a(no, nq, d)
    t = a[:, None] + np.array([0.0, d])[None, :]
    e = np.exp(t)
    return float((no * t).sum() + (nq * np.log1p(-e)).sum()), a


def fit_changed_form(n):
    """Fit x[b], s by profile search over d = log s. Returns (P bare array (bodies, 2), d)."""
    nq = n[:, 0, :] + FIT_PSEUDO
    no = n[:, 1, :] + FIT_PSEUDO
    lo, hi = -9.0, 3.0
    phi = (np.sqrt(5) - 1) / 2
    x1, x2 = hi - phi * (hi - lo), lo + phi * (hi - lo)
    f1, f2 = _form_ll_changed(no, nq, x1)[0], _form_ll_changed(no, nq, x2)[0]
    for _ in range(60):
        if f1 < f2:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + phi * (hi - lo)
            f2 = _form_ll_changed(no, nq, x2)[0]
        else:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - phi * (hi - lo)
            f1 = _form_ll_changed(no, nq, x1)[0]
    d = (lo + hi) / 2
    _, a = _form_ll_changed(no, nq, d)
    return np.exp(a[:, None] + np.array([0.0, d])[None, :]), d


def stratum_dll(n):
    """dLL and its two parts for one stratum's counts (bodies, 2, 2)."""
    if n.sum() == 0:
        return {"dll": 0.0, "total": 0.0, "form": 0.0, "pairs": 0}
    T = n.sum(1)                                              # family totals (bodies, settings)
    m = T
    k = n[:, 0, :]                                            # front forms
    # CHOSEN
    mu = fit_chosen(n)
    muT = mu.sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        pq = np.where(muT > 0, mu[:, 0, :] / np.where(muT > 0, muT, 1), 0.5)
    pq = np.clip(pq, 1e-12, 1 - 1e-12)
    cho_total = _poisson_ll(T, np.where(muT > 0, muT, 1e-300))
    cho_form = _binom_ll(k, m, pq)
    # CHANGED
    muT2 = np.outer(T.sum(1), T.sum(0)) / T.sum()
    pbare, d = fit_changed_form(n)
    chg_total = _poisson_ll(T, np.where(muT2 > 0, muT2, 1e-300))
    chg_form = _binom_ll(k, m, np.clip(1 - pbare, 1e-12, 1 - 1e-12))
    return {"dll": (chg_total + chg_form) - (cho_total + cho_form), "total": chg_total - cho_total,
            "form": chg_form - cho_form, "pairs": int(n.sum()), "log_s": float(d)}


def score(lines, gaps=None, strata=(0, 1, 2, 3), drop_ends=()):
    """The statistic for one text. strata=(0,) gives the 'middle of the line only' version."""
    n, bodies = counts(lines, gaps, drop_ends=drop_ends)
    parts = [stratum_dll(n[s]) for s in strata]
    out = {k: float(sum(p[k] for p in parts)) for k in ("dll", "total", "form")}
    out["pairs"] = int(sum(p["pairs"] for p in parts))
    out["bodies"] = len(bodies)
    out["log_s_middle"] = parts[0].get("log_s", float("nan"))
    return out


def pooled_score(lines, gaps=None):
    """The same statistic with no line strata (all pairs in one table): the version that ignores line place."""
    n, bodies = counts(lines, gaps)
    p = stratum_dll(n.sum(0))
    p["bodies"] = len(bodies)
    return p


def link_ratio(lines):
    """How much more often y is followed by q than chance, over pairs inside lines (a check on made-up texts)."""
    a = np.array([w[-1] == "y" for line in lines for w in line[:-1]])
    b = np.array([w[0] == "q" for line in lines for w in line[1:]])
    return float((a & b).sum() * len(a) / max(a.sum() * b.sum(), 1))
