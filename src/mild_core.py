"""The mild salt (MILD-PLAN.md): shared machinery. Loads no page. Works on books, real or made up, as counts of the
four two-way spelling choices per leaf.

QUESTION (no meaning read into any word): are the sheet-to-sheet differences in four spelling choices taken from a FEW
fixed settings that come back on far-apart sheets, or are they a smooth spread of habits (with or without drift)?

CHOICES (fixed, from src/pagetail_run.py): -ain/-aiin; one e/two e before -dy or -y; first k/t; first ch/sh.

LEAN of a leaf on one choice: over its words that have the choice, sum(second form - the stem's own rate in that writing
style) / sum(rate * (1 - rate)). This is close to a shift in log-odds, with the mix of words taken out. "info" is the
bottom of that fraction: chance variance of the lean = 1 / info. Leans are divided by the published page-to-page spread
for the style (SIZE), so Currier A and B sit on one scale.

CANDIDATE STATISTICS, one number per book each:
  clump   log-likelihood of the best 2, 3 or 4 fixed settings (every sheet has exactly one) minus that of one smooth
          bell-shaped spread with free links between the four choices. Both allow for each sheet's own counting noise,
          for leaf-to-leaf noise, and for a free average in each group of one section, style and scribe.
  return  over pairs of sheets in DIFFERENT gatherings and the same group: how often the two agree as closely as two
          copies of one setting would, mean of exp(-d2 / 2), d2 = squared gap over its noise variance.

  onoff   (added after the first choose stage, where clump found the reference setting 15% of the time) as clump, but a
          setting is taken to be a list of four on/off choices, the plain form of the idea. The likelihood is averaged
          over every possible set of 2, 3 or 4 such lists, and over "all sheets" and "half the sheets", with the gap
          between on and off fixed by the spread fitted in the smooth model. Nothing is searched, so little is lost.

  sized   (added last, when onoff found 28 to 30% but the best possible test found 72% in the kinder case) the best possible
          test's own number, as near as a real run could get: on/off settings against bell-shaped habits linked in the
          same ways, both averaged over every set of 2 or 3 lists and over three sheet sizes (0.45, 0.65, 0.85 of the
          published spread). The smooth side is thus also averaged, not fitted.

CHANCE TEST (all): refill every sheet, as a whole, from the smooth spread fitted to that same book, with the same groups,
group averages, leaves, counts and noise; refit everything; p = (1 + refills at least as large) / (1 + refills).
Shuffling sheets cannot serve here: it moves settings about but leaves the set of settings, clumped or not, unchanged.
"""
import numpy as np

CHOICES = ["-ain / -aiin", "one e / two e", "k / t", "ch / sh"]
MIN_STEM = 5
J = 4


def leans(cnt, stem_style, skel):
    """cnt: list over choices of (leaf x stem x 2) counts for each style -> lean, info: (leaf, 4)."""
    L = skel["L"]
    y, I = np.zeros((L, J)), np.zeros((L, J))
    for s, idx in skel["style_idx"].items():
        for j in range(J):
            c = cnt[s][j]                                      # (leaves of style, stems, 2)
            tot = c.sum(0)
            n = tot.sum(1)
            ok = (n >= MIN_STEM) & (tot.min(1) > 0)
            b = tot[ok, 1] / n[ok]
            v = b * (1 - b) * n[ok] / (n[ok] - 1)
            m = c[:, ok].sum(2)
            I[idx, j] = m @ v
            y[idx, j] = (c[:, ok, 1] - m * b).sum(1)
    I = np.maximum(I, 0.25)
    return y / I, I


def to_sheets(y, I, skel, size):
    """Leaf leans -> sheet leans on the common scale, and their noise variance."""
    sz = size[skel["leaf_style"]]
    y = y / sz
    v = 1.0 / (I * sz ** 2)
    # leaf-to-leaf noise beyond counting, from sheets with two leaves (one number per choice)
    a, b = skel["pairs"].T
    w = np.maximum((((y[a] - y[b]) ** 2 - v[a] - v[b]) / 2).mean(0), 0.02)
    # (weights below use counting noise plus leaf noise)
    prec = 1.0 / (v + w)
    P = np.zeros((skel["S"], J))
    N = np.zeros((skel["S"], J))
    np.add.at(P, skel["leaf_sheet"], prec)
    np.add.at(N, skel["leaf_sheet"], prec * y)
    return N / P, 1.0 / P, w


def _offsets(R, W, G):
    """Weighted group averages. R, W: (B, S, J); G: (S, g) one-hot -> (B, S, J)."""
    num = np.einsum("bsj,sg->bgj", R * W, G)
    den = np.einsum("bsj,sg->bgj", W, G)
    return np.einsum("bgj,sg->bsj", num / den, G)


def fit_smooth(Y, D, G, iters=40):
    """Bell-shaped spread: Y ~ N(group average, C + diag D). Returns log-likelihood (B,), offsets, C."""
    B, S, _ = Y.shape
    Dm = np.zeros((S, J, J))
    Dm[:, range(J), range(J)] = D
    C = np.tile(np.eye(J) * 0.4, (B, 1, 1))
    W0 = np.broadcast_to(1.0 / (D + 0.4), Y.shape)
    off = _offsets(Y, W0, G)
    dof = S / (S - G.shape[1])
    for it in range(iters):
        V = np.linalg.inv(C[:, None] + Dm[None])
        r = Y - off
        z = np.einsum("bij,bsjk,bsk->bsi", C, V, r)
        post = C[:, None] - np.einsum("bij,bsjk,bkl->bsil", C, V, C)
        C = (np.einsum("bsi,bsj->bij", z, z) * dof + post.sum(1)) / S
        d = np.einsum("bii->bi", C)[:, None]
        off = _offsets(Y, 1.0 / (D[None] + d), G)
    V = C[:, None] + Dm[None]
    r = Y - off
    q = np.einsum("bsi,bsi->bs", r, np.linalg.solve(V, r[..., None])[..., 0])
    ll = -0.5 * (q + np.linalg.slogdet(V)[1]).sum(1)
    return ll, off, C


def fit_settings(Y, D, G, off0, K, rng, starts=6, iters=30):
    """K fixed settings, noise only around them. Best log-likelihood over starts, (B,)."""
    B, S, _ = Y.shape
    best = np.full(B, -np.inf)
    iD = 1.0 / D
    ld = np.log(D).sum(1)
    for _ in range(starts):
        off = off0.copy()
        r = Y - off
        # spread-out starting sheets
        mu = np.empty((B, K, J))
        pick = rng.integers(S, size=B)
        mu[:, 0] = r[np.arange(B), pick]
        dmin = ((r - mu[:, :1]) ** 2 @ np.ones(J))
        for k in range(1, K):
            pr = dmin / dmin.sum(1, keepdims=True)
            pick = (pr.cumsum(1) > rng.random((B, 1))).argmax(1)
            mu[:, k] = r[np.arange(B), pick]
            dmin = np.minimum(dmin, ((r - mu[:, k:k + 1]) ** 2).sum(2))
        logpi = np.full((B, K), -np.log(K))
        for it in range(iters + 1):
            r = Y - off
            d = ((r[:, :, None] - mu[:, None]) ** 2 * iD[None, :, None]).sum(3)
            lp = logpi[:, None] - 0.5 * d
            m = lp.max(2, keepdims=True)
            e = np.exp(lp - m)
            t = e.sum(2, keepdims=True)
            if it == iters:
                break
            q = e / t
            w = np.einsum("bsk,sj->bkj", q, iD) + 0.3          # light pull to the middle keeps settings sane
            mu = np.einsum("bsk,bsj,sj->bkj", q, r, iD) / w
            logpi = np.log((q.sum(1) + 1.0) / (S + K))
            off = _offsets(Y - np.einsum("bsk,bkj->bsj", q, mu), np.broadcast_to(iD, Y.shape), G)
        ll = (m[..., 0] + np.log(t[..., 0]) - 0.5 * ld).sum(1)
        best = np.maximum(best, ll)
    return best


def _code_sets():
    """Every set of 2, 3 or 4 different on/off lists in which each choice is used both ways -> {K: index array (sets, K, 4)}
    into VALUES, the levels scaled to average 0 and spread 1."""
    import itertools
    vals, out = [], {}
    verts = np.array(list(itertools.product((0, 1), repeat=4)), float)
    for K in (2, 3, 4):
        rows = []
        for c in itertools.combinations(range(16), K):
            x = verts[list(c)]
            if (x.std(0) == 0).any():
                continue
            z = np.round((x - x.mean(0)) / x.std(0), 6)
            for v in np.unique(z):
                if v not in vals:
                    vals.append(v)
            rows.append([[vals.index(v) for v in r] for r in z])
        out[K] = np.array(rows)
    return np.array(vals), out


VALUES, SETS = _code_sets()


def _lme(x, axis):
    m = x.max(axis, keepdims=True)
    return np.squeeze(m, axis) + np.log(np.exp(x - m).mean(axis))


def onoff(Y, D, G, off, C, ls):
    r = (Y - off).astype(np.float32)
    amp = np.sqrt(np.einsum("bii->bi", C))
    T = (-0.5 * ((r[..., None] - amp[:, None, :, None] * VALUES) ** 2 / D[None, :, :, None]
                 + np.log(D)[None, :, :, None])).astype(np.float32)           # (B, S, 4, values)
    V = C[:, None] + (D[:, :, None] * np.eye(J))[None]
    e = Y - off
    lg = -0.5 * (np.einsum("bsi,bsi->bs", e, np.linalg.solve(V, e[..., None])[..., 0]) + np.linalg.slogdet(V)[1])
    parts = []
    for K, sets in SETS.items():
        got = []
        for i in range(0, len(sets), 150):
            x = sets[i:i + 150]
            lp = sum(T[:, :, j][:, :, x[:, :, j]] for j in range(J))           # (B, S, sets, K)
            one = _lme(lp, 3)
            got.append(np.stack([one.sum(1), (np.logaddexp(one, lg[..., None]) - np.log(2)).sum(1)], 2))
        parts.append(_lme(np.concatenate(got, 1).reshape(len(Y), -1), 1))
    return _lme(np.stack(parts, 1), 1) - ls


def sized(Y, D, off):
    r = Y - off
    B, S, _ = Y.shape
    on, sm = [], []
    yy = (r[..., None] * r[:, :, None]).reshape(B, -1)
    for K in (2, 3):
        sets = SETS[K]
        z = VALUES[sets]
        c = np.einsum("nki,nkj->nij", z, z) / K
        for a in (0.45, 0.65, 0.85):
            T = -0.5 * ((r[..., None] - a * VALUES) ** 2 / D[None, :, :, None] + np.log(D)[None, :, :, None])
            lp = sum(T[:, :, j][:, :, sets[:, :, j]] for j in range(J))
            on.append(_lme(_lme(lp, 3).sum(1), 1))
            V = a * a * c[:, None] + (D[:, :, None] * np.eye(J))[None]
            q = yy @ np.linalg.inv(V).reshape(len(sets), -1).T
            sm.append(_lme(-0.5 * (q + np.linalg.slogdet(V)[1].sum(1)), 1))
    return _lme(np.stack(on, 1), 1) - _lme(np.stack(sm, 1), 1)


def statistics(Y, D, skel, rng, clump_too=True):
    """Y: (B, S, J) -> dict of (B,) arrays, plus the smooth fit of book 0."""
    G = skel["G"]
    ls, off, C = fit_smooth(Y, D, G)
    clump = np.zeros(len(Y))                                   # slow, and dropped after the choose stage
    if clump_too:
        per = {K: fit_settings(Y, D, G, off, K, rng) - ls for K in (2, 3, 4)}
        pen = {2: 0.0, 3: 2.5, 4: 5.0}                         # half of 5 further free numbers per extra setting
        clump = np.max([per[K] - pen[K] for K in per], axis=0)
    a, b = skel["far"].T
    d2 = ((Y[:, a] - Y[:, b]) ** 2 / (D[a] + D[b])).sum(2)
    ret = np.exp(-d2 / 2).mean(1)
    oo = onoff(Y, D, G, off, C, ls)
    return {"clump": clump, "return": ret, "onoff": oo, "sized": sized(Y, D, off)}, off[0], C[0]


def test_book(y, I, skel, size, refills, rng, clump_too=True):
    Y, D, w = to_sheets(y, I, skel, size)
    G = skel["G"]
    _, off, C = fit_smooth(Y[None], D, G)
    Lc = np.linalg.cholesky(C[0] + 1e-6 * np.eye(J))
    S = skel["S"]
    Z = rng.standard_normal((refills, S, J)) @ Lc.T + rng.standard_normal((refills, S, J)) * np.sqrt(D) + off[0]
    st, _, _ = statistics(np.concatenate([Y[None], Z]), D, skel, rng, clump_too)
    return {k: float((1 + (v[1:] >= v[0] - 1e-12).sum()) / (1 + refills)) for k, v in st.items()}, \
           {k: float(v[0]) for k, v in st.items()}


def skeleton(struct):
    L = struct["leaves"]
    sheets = sorted({(l["stratum"], l["sheet"]) for l in L})
    si = {s: i for i, s in enumerate(sheets)}
    groups = sorted({s[0] for s in sheets})
    ls = np.array([si[(l["stratum"], l["sheet"])] for l in L])
    quire = {ls[i]: L[i]["quire"] for i in range(len(L))}
    folio = np.array([np.mean([l["folio"] for i, l in enumerate(L) if ls[i] == s]) for s in range(len(sheets))])
    G = np.array([[float(s[0] == g) for g in groups] for s in sheets])
    pairs = [(i, k) for i in range(len(L)) for k in range(i + 1, len(L)) if ls[i] == ls[k]]
    far = [(a, b) for a in range(len(sheets)) for b in range(a + 1, len(sheets))
           if sheets[a][0] == sheets[b][0] and quire[a] != quire[b]]
    st = np.array([l["style"] for l in L])
    return {"L": len(L), "S": len(sheets), "sheets": sheets, "leaf_sheet": ls, "G": G, "pairs": np.array(pairs),
            "far": np.array(far), "leaf_style": np.array([0 if x == "A" else 1 for x in st]), "folio": folio,
            "style_idx": {s: np.where(st == s)[0] for s in ("A", "B")},
            "words": np.array([sum(sum(p["paragraph_words"]) for p in l["pages"]) for l in L]),
            "sheet_style": np.array([0 if s[0].split("/")[1] == "A" else 1 for s in sheets])}
