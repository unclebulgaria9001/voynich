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
