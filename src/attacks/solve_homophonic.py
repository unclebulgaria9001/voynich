"""Attack bank: the homophonic solver. No manuscript page is loaded here.

This is the engine that cracked Zodiac-340 and Copiale: guess which letter each sign stands for,
score the decoded text with a language model, and keep improving the guess by simulated annealing
(accept a change if it helps, and sometimes accept a worse one early on to escape dead ends).
Several signs may map to the same letter, which is what "homophonic" means.

    from attacks.score import NgramScore
    from attacks.solve_homophonic import solve
    best = solve(signs, NgramScore(reference_text))

It returns the best sign->letter map, the decoded letters, and the model score. It knows nothing
about whether the answer is right; grade it with fakes.recovered on a known-answer fake.
"""
import numpy as np

ALPH = "abcdefghijklmnopqrstuvwxyz"
BOUND = 0  # word-gap sign, always decoded as "_" and never optimized


def _decode(signs, mp):
    return [mp[s] for s in signs]


ENG_FREQ = "etaoinshrdlcumwfgypbvkjxqz"


def _freq_start(signs, rng):
    """Most common sign -> most common english letter, with a little jitter for restarts."""
    from collections import Counter
    order = [s for s, _ in Counter(signs).most_common() if s != BOUND]
    letters = list(ENG_FREQ)
    mp = {}
    for i, s in enumerate(order):
        j = min(i + int(rng.integers(-1, 2)), 25)
        mp[s] = letters[max(0, j)]
    return mp


def anneal(signs, scorer, restarts=8, iters=80000, t0=10.0, t1=0.2, seed=0, **_ignore):
    """Simulated annealing homophonic solver. Greedy coordinate ascent collapses on a homophonic
    cipher (it maps many signs onto a few common letters), so this accepts some worse moves early to
    escape that trap, then cools. This is what was needed to break the Zodiac 408 (ROUND20)."""
    rng = np.random.default_rng(seed)
    uniq = sorted(set(signs))
    movable = [s for s in uniq if s != BOUND]
    arr = signs
    best_overall = None
    for r in range(restarts):
        mp = _freq_start(signs, rng) if r == 0 else {s: ALPH[int(rng.integers(26))] for s in uniq}
        mp[BOUND] = "_"
        cur = scorer.score("".join(mp[x] for x in arr))
        best, best_sc = dict(mp), cur
        for i in range(iters):
            temp = t0 + (t1 - t0) * i / iters
            s = movable[int(rng.integers(len(movable)))]
            old = mp[s]
            new = ALPH[int(rng.integers(26))]
            if new == old:
                continue
            mp[s] = new
            sc = scorer.score("".join(mp[x] for x in arr))
            if sc >= cur or rng.random() < np.exp((sc - cur) / temp):
                cur = sc
                if sc > best_sc:
                    best_sc, best = sc, dict(mp)
            else:
                mp[s] = old
        if best_overall is None or best_sc > best_overall[1]:
            best_overall = (best, best_sc)
    mp, sc = best_overall
    return {"map": mp, "letters": _decode(signs, mp), "score": sc}


import math


def anneal_fast(signs, scorer, restarts=15, iters=400000, t0=4.0, t1=0.05, seed=0,
                uni=None, lam=0.0, start=None, **_ignore):
    """Fast simulated annealing: only re-score the n-grams the changed sign touches (incremental),
    so it can run the millions of steps a homophonic cipher needs. Objective = n-gram log-probs over
    the full windows, MINUS lam * L * KL(decoded letter mix || real-language letter mix). The KL term
    stops the known collapse where every sign is mapped onto a handful of common letters; a real
    message uses all letters in set proportions. Pass `uni` (letter->probability from the corpus) and
    a `lam` > 0 to switch it on; with lam=0 it is pure n-gram (ROUND20 needed lam>0 to break Z408)."""
    rng = np.random.default_rng(seed)
    n, logp, floor = scorer.n, scorer.logp, scorer.floor
    L = len(signs)
    uniq = sorted(set(signs))
    movable = [s for s in uniq if s != BOUND]
    pos = {s: [i for i, x in enumerate(signs) if x == s] for s in uniq}
    nlet = sum(len(pos[s]) for s in movable)
    peng = {c: max((uni or {}).get(c, 1e-6), 1e-6) for c in ALPH}
    last = list(range(n - 1, L))                       # window = signs[i-n+1 .. i]
    win_of = {}                                        # position -> window last-indices it sits in
    for i in last:
        for p in range(i - n + 1, i + 1):
            win_of.setdefault(p, []).append(i)

    def win_val(dec, i):
        return logp.get("".join(dec[i - n + 1:i + 1]), floor)

    def kl(cnt):
        if lam == 0.0 or nlet == 0:
            return 0.0
        d = 0.0
        for c in ALPH:
            ph = cnt.get(c, 0) / nlet
            if ph > 0:
                d += ph * math.log(ph / peng[c])
        return d

    best_overall = None
    for r in range(restarts):
        mp = _freq_start(signs, rng) if r == 0 else {s: ALPH[int(rng.integers(26))] for s in uniq}
        if start is not None and r == 0:
            mp = {s: start.get(s, mp[s]) for s in uniq}
            mp[BOUND] = "_"
        dec = [mp[x] for x in signs]
        wv = {i: win_val(dec, i) for i in last}
        cnt = {}
        for s in movable:
            cnt[mp[s]] = cnt.get(mp[s], 0) + len(pos[s])
        ng = sum(wv.values())
        cur = ng - lam * L * kl(cnt)
        best, best_sc = dict(mp), cur
        nmov = len(movable)
        for it in range(iters):
            temp = t0 + (t1 - t0) * it / iters
            # move: usually change one sign's letter; sometimes swap two signs' letters (crosses
            # barriers a single change cannot, which is what breaks a homophonic cipher)
            if rng.random() < 0.35 and nmov > 1:
                a = movable[int(rng.integers(nmov))]
                b = movable[int(rng.integers(nmov))]
                la, lb = mp[a], mp[b]
                if a == b or la == lb:
                    continue
                changes = [(p, la, lb) for p in pos[a]] + [(p, lb, la) for p in pos[b]]
            else:
                s = movable[int(rng.integers(nmov))]
                old_letter = mp[s]
                new = ALPH[int(rng.integers(26))]
                if new == old_letter:
                    continue
                changes = [(p, old_letter, new) for p in pos[s]]
            for p, o, nw in changes:
                cnt[o] -= 1
                cnt[nw] = cnt.get(nw, 0) + 1
                dec[p] = nw
            newvals = {}
            for p, _o, _nw in changes:
                for i in win_of.get(p, ()):
                    if i not in newvals:
                        newvals[i] = win_val(dec, i)
            delta_ng = sum(v - wv[i] for i, v in newvals.items())
            cand = (ng + delta_ng) - lam * L * kl(cnt)
            delta = cand - cur
            if delta >= 0 or rng.random() < np.exp(delta / temp):
                for p, _o, nw in changes:
                    mp[signs[p]] = nw
                wv.update(newvals)
                ng += delta_ng
                cur = cand
                if cur > best_sc:
                    best_sc, best = cur, dict(mp)
            else:
                for p, o, nw in changes:
                    cnt[nw] -= 1
                    cnt[o] += 1
                    dec[p] = o

        # polish: greedy coordinate ascent on the best map found, to climb the last of the basin
        def full_obj(m2):
            d = [m2[x] for x in signs]
            g = 0.0
            for i in last:
                g += logp.get("".join(d[i - n + 1:i + 1]), floor)
            c2 = {}
            for s2 in movable:
                c2[m2[s2]] = c2.get(m2[s2], 0) + len(pos[s2])
            return g - lam * L * kl(c2)

        pm = dict(best)
        po = full_obj(pm)
        for _ in range(5):
            moved = False
            for s in movable:
                old = pm[s]
                bl, bo = old, po
                for l in ALPH:
                    if l == old:
                        continue
                    pm[s] = l
                    o = full_obj(pm)
                    if o > bo:
                        bo, bl = o, l
                pm[s] = bl
                if bl != old:
                    po, moved = bo, True
            if not moved:
                break
        if po > best_sc:
            best, best_sc = dict(pm), po
        if best_overall is None or best_sc > best_overall[1]:
            best_overall = (best, best_sc)
    mp, sc = best_overall
    return {"map": mp, "letters": _decode(signs, mp), "score": sc}


def anneal_multi(signs, scorers, weights, restarts=10, iters=1500000, t0=6.0, t1=0.03,
                 seed=0, uni=None, lam=0.5, start=None):
    """Simulated annealing against an INTERPOLATED model: several n-gram orders summed with weights.
    Low orders give a dense gradient to guide the search; high orders make the true key dominate. This
    is what single-order annealing lacked. Incremental over every order, plus the letter-mix (KL)
    penalty and a greedy polish. scorers: list of NgramScore; weights: one per scorer."""
    rng = np.random.default_rng(seed)
    L = len(signs)
    uniq = sorted(set(signs))
    movable = [s for s in uniq if s != BOUND]
    nmov = len(movable)
    pos = {s: [i for i, x in enumerate(signs) if x == s] for s in uniq}
    nlet = sum(len(pos[s]) for s in movable)
    peng = {c: max((uni or {}).get(c, 1e-6), 1e-6) for c in ALPH}
    orders = [(sc.n, sc.logp, sc.floor, float(w)) for sc, w in zip(scorers, weights)]
    LAST, WOF, WT = {}, {}, {}
    for (nn, lp, fl, w) in orders:
        LAST[nn] = list(range(nn - 1, L))
        WT[nn] = w
        wof = {}
        for i in LAST[nn]:
            for p in range(i - nn + 1, i + 1):
                wof.setdefault(p, []).append(i)
        WOF[nn] = wof

    def wval(dec, nn, lp, fl, i):
        return lp.get("".join(dec[i - nn + 1:i + 1]), fl)

    def kl(cnt):
        if lam == 0.0 or nlet == 0:
            return 0.0
        d = 0.0
        for c in ALPH:
            ph = cnt.get(c, 0) / nlet
            if ph > 0:
                d += ph * math.log(ph / peng[c])
        return d

    def full_obj(mp2):
        d = [mp2[x] for x in signs]
        g = 0.0
        for (nn, lp, fl, w) in orders:
            g += w * sum(lp.get("".join(d[i - nn + 1:i + 1]), fl) for i in LAST[nn])
        c2 = {}
        for s2 in movable:
            c2[mp2[s2]] = c2.get(mp2[s2], 0) + len(pos[s2])
        return g - lam * L * kl(c2)

    best_overall = None
    for r in range(restarts):
        if r == 0 and start is not None:
            mp = {s: start.get(s, ALPH[int(rng.integers(26))]) for s in uniq}
        elif r == 0:
            mp = _freq_start(signs, rng)
        else:
            mp = {s: ALPH[int(rng.integers(26))] for s in uniq}
        mp[BOUND] = "_"
        dec = [mp[x] for x in signs]
        wv = {}
        ng = 0.0
        for (nn, lp, fl, w) in orders:
            for i in LAST[nn]:
                v = wval(dec, nn, lp, fl, i)
                wv[(nn, i)] = v
                ng += w * v
        cnt = {}
        for s in movable:
            cnt[mp[s]] = cnt.get(mp[s], 0) + len(pos[s])
        cur = ng - lam * L * kl(cnt)
        best, best_sc = dict(mp), cur
        for it in range(iters):
            temp = t0 + (t1 - t0) * it / iters
            if rng.random() < 0.35 and nmov > 1:
                a = movable[int(rng.integers(nmov))]
                b = movable[int(rng.integers(nmov))]
                la, lb = mp[a], mp[b]
                if a == b or la == lb:
                    continue
                changes = [(p, la, lb) for p in pos[a]] + [(p, lb, la) for p in pos[b]]
            else:
                s = movable[int(rng.integers(nmov))]
                ol = mp[s]
                nw = ALPH[int(rng.integers(26))]
                if nw == ol:
                    continue
                changes = [(p, ol, nw) for p in pos[s]]
            for p, o, nw in changes:
                cnt[o] -= 1
                cnt[nw] = cnt.get(nw, 0) + 1
                dec[p] = nw
            newvals = {}
            for (nn, lp, fl, w) in orders:
                wof = WOF[nn]
                for p, _o, _nw in changes:
                    for i in wof.get(p, ()):
                        k = (nn, i)
                        if k not in newvals:
                            newvals[k] = wval(dec, nn, lp, fl, i)
            delta_ng = sum(WT[k[0]] * (v - wv[k]) for k, v in newvals.items())
            cand = (ng + delta_ng) - lam * L * kl(cnt)
            delta = cand - cur
            if delta >= 0 or rng.random() < np.exp(delta / temp):
                for p, _o, nw in changes:
                    mp[signs[p]] = nw
                wv.update(newvals)
                ng += delta_ng
                cur = cand
                if cur > best_sc:
                    best_sc, best = cur, dict(mp)
            else:
                for p, o, nw in changes:
                    cnt[nw] -= 1
                    cnt[o] += 1
                    dec[p] = o
        # polish
        pm = dict(best)
        po = full_obj(pm)
        for _ in range(4):
            moved = False
            for s in movable:
                old = pm[s]
                bl, bo = old, po
                for l in ALPH:
                    if l == old:
                        continue
                    pm[s] = l
                    o = full_obj(pm)
                    if o > bo:
                        bo, bl = o, l
                pm[s] = bl
                if bl != old:
                    po, moved = bo, True
            if not moved:
                break
        if po > best_sc:
            best, best_sc = dict(pm), po
        if best_overall is None or best_sc > best_overall[1]:
            best_overall = (best, best_sc)
    mp, sc = best_overall
    return {"map": mp, "letters": _decode(signs, mp), "score": sc}


def solve(signs, scorer, restarts=6, sweeps=8, seed=0, **_ignore):
    """Greedy coordinate ascent with frequency-seeded random restarts. For each sign, try every
    letter and keep the one that most improves the whole-text model score; sweep until stable."""
    rng = np.random.default_rng(seed)
    uniq = sorted(set(signs))
    movable = [s for s in uniq if s != BOUND]
    best_overall = None
    for r in range(restarts):
        mp = _freq_start(signs, rng) if r == 0 else {s: ALPH[int(rng.integers(26))] for s in uniq}
        mp[BOUND] = "_"
        cur = scorer.score("".join(mp[x] for x in signs))
        for _ in range(sweeps):
            improved = False
            for s in rng.permutation(movable):
                s = int(s)
                old = mp[s]
                best_l, best_sc = old, cur
                for l in ALPH:
                    if l == old:
                        continue
                    mp[s] = l
                    sc = scorer.score("".join(mp[x] for x in signs))
                    if sc > best_sc:
                        best_sc, best_l = sc, l
                mp[s] = best_l
                if best_l != old:
                    cur, improved = best_sc, True
            if not improved:
                break
        if best_overall is None or cur > best_overall[1]:
            best_overall = (dict(mp), cur)
    mp, sc = best_overall
    return {"map": mp, "letters": _decode(signs, mp), "score": sc}
