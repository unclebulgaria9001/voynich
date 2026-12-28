"""Maker of made-up MIXED-LENGTH verbose ciphers, for testing group_dict.py (approach B).

Each plaintext letter gets 1 to 3 possible groups (homophones). Each group is 1, 2 or 3 signs long, drawn from a
pool of signs. No two letters share a group. Groups are written one after another with no mark between them.

prefix_free=True : no group is the start of another group, so the stream can be read back in only one way.
prefix_free=False: groups are drawn freely (still all different), so one group may be the start of another and the
                   stream may be cut in more than one way.

Returns (seq, units, key): the sign stream (list of ints), the true list of groups (tuples) in order, and the key
letter -> list of groups.
"""
import random

LEN_WEIGHTS = {1: 0.2, 2: 0.45, 3: 0.35}


def _is_prefix(a, b):
    return len(a) < len(b) and b[:len(a)] == a


def make_mixed(plain, pool=18, prefix_free=True, seed=0, max_homophones=3, len_weights=LEN_WEIGHTS):
    rng = random.Random(seed)
    signs = list(range(100, 100 + pool))
    letters = sorted(set(plain))
    nhom = {a: rng.randint(1, max_homophones) for a in letters}
    total = sum(nhom.values())
    lens = rng.choices(list(len_weights), weights=list(len_weights.values()), k=total)
    lens.sort()                                    # short groups first, so a prefix-free code still has room for them
    groups, seen = [], set()
    for L in lens:
        for _ in range(100000):
            g = tuple(rng.choice(signs) for _ in range(L))
            if g in seen:
                continue
            if prefix_free and any(_is_prefix(g, h) or _is_prefix(h, g) for h in groups):
                continue
            break
        else:
            raise RuntimeError("could not place a group; try a bigger pool")
        groups.append(g); seen.add(g)
    rng.shuffle(groups)
    key, k = {}, 0
    for a in letters:
        key[a] = groups[k:k + nhom[a]]; k += nhom[a]
    units = [rng.choice(key[ch]) for ch in plain]
    seq = [s for u in units for s in u]
    return seq, units, key


def is_prefix_free(key):
    gs = [g for v in key.values() for g in v]
    return not any(_is_prefix(a, b) for a in gs for b in gs)
