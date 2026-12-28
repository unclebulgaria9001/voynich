"""Maker of made-up MIXED-length verbose ciphers, for testing group_joint.py.

Each plaintext letter gets 1 to 3 possible groups (homophones). Each group is 1, 2 or 3 signs long, drawn from a
pool of signs. No two letters share a group. The groups are written one after another with no marks between them.

Two kinds:
  prefix_free=True : no group is the start of another group, so the sign stream can be cut back into groups in
                     only one way (uniquely decodable, read left to right).
  prefix_free=False: groups are drawn freely, so one group may be the start of another and the stream may be
                     cut in more than one way.

make_mixed(plain, ...) returns (seq, units, key):
  seq   - the flat list of integer signs
  units - the true list of groups (tuples), one per plaintext letter
  key   - dict letter -> list of groups
"""
import random


def _groups_free(rng, n_needed, signs, len_weights):
    seen = set(); out = []
    while len(out) < n_needed:
        L = rng.choices([1, 2, 3], len_weights)[0]
        g = tuple(rng.choice(signs) for _ in range(L))
        if g not in seen:
            seen.add(g); out.append(g)
    return out


def _groups_prefix_free(rng, n_needed, signs, len_weights, n_single):
    """A prefix-free set: some signs stand alone (length-1 groups) and are never the start of a longer group."""
    signs = list(signs); rng.shuffle(signs)
    singles = signs[:n_single]; heads = signs[n_single:]
    seen = set(); out = [(s,) for s in singles]
    pairs_as_heads = set()                     # 2-sign starts reserved for 3-sign groups
    tries = 0
    while len(out) < n_needed:
        tries += 1
        if tries > 100000: raise RuntimeError("could not build a prefix-free code")
        L = rng.choices([2, 3], len_weights[1:])[0]
        if L == 2:
            g = (rng.choice(heads), rng.choice(signs))
            if g in seen or g in pairs_as_heads: continue
        else:
            g = (rng.choice(heads), rng.choice(signs), rng.choice(signs))
            if g in seen or g[:2] in seen: continue
            pairs_as_heads.add(g[:2])
        seen.add(g); out.append(g)
    rng.shuffle(out)
    return out


def make_mixed(plain, pool=18, prefix_free=False, seed=0, max_homophones=3, len_weights=(1, 2, 1), n_single=None):
    rng = random.Random(seed)
    letters = sorted(set(plain))
    nh = {a: rng.randint(1, max_homophones) for a in letters}
    need = sum(nh.values())
    signs = list(range(100, 100 + pool))
    if prefix_free:
        groups = _groups_prefix_free(rng, need, signs, len_weights, n_single if n_single is not None else max(3, pool // 4))
    else:
        groups = _groups_free(rng, need, signs, len_weights)
    # give the length-1 groups (if any) to letters at random; all groups are distinct, so no letter shares one
    key = {}; i = 0
    for a in letters:
        key[a] = groups[i:i + nh[a]]; i += nh[a]
    units = [rng.choice(key[ch]) for ch in plain]
    seq = [s for u in units for s in u]
    return seq, units, key


def is_prefix_free(key):
    gs = [g for v in key.values() for g in v]
    s = set(gs)
    return not any(g[:k] in s for g in gs for k in range(1, len(g)))


if __name__ == "__main__":
    for pf in (True, False):
        seq, units, key = make_mixed("thequickbrownfoxjumpsoverthelazydog" * 3, prefix_free=pf, seed=3)
        print("prefix_free", pf, "check", is_prefix_free(key), "signs", len(seq), "letters", len(units),
              "groups", sum(len(v) for v in key.values()))
