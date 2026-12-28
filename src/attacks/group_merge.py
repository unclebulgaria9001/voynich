"""Approach A for mixed-length verbose ciphers: "merge the commonest neighbours" (like byte-pair encoding).

A verbose cipher writes each plaintext letter as a group of 1, 2 or 3 signs with no marks between groups. This file
tries to recover the groups from the sign sequence alone:

  start with every sign as its own unit; again and again join the most frequent adjacent pair of units into one new
  unit (never longer than max_len signs); stop when the text uses a chosen number of distinct units.

Also here: a maker of made-up mixed-length verbose ciphers (with a "prefix-free" variant, where no group is the start
of another, so the cipher can be read back in only one way), boundary scoring against the true grouping, and a
cheap no-fit way to choose the stopping point (a description-length count, see mdl_bits).

Nothing here reads the manuscript.
"""
import collections, math, random


# ---------------------------------------------------------------- made-up ciphers

def make_mixed_code(letters, pool=16, prefix_free=True, max_homophones=3, len_weights=(0.25, 0.45, 0.30), seed=0):
    """Return {letter: [group, ...]} where each group is a tuple of 1 to 3 sign ids (100..100+pool-1).

    Each letter gets 1 to max_homophones groups; no two letters share a group. If prefix_free, no group is the start
    of another group (so the sign stream splits back into groups in exactly one way)."""
    rng = random.Random(seed)
    signs = list(range(100, 100 + pool))
    used = []                                                  # all groups handed out so far

    def clashes(g):
        if g in used: return True
        if not prefix_free: return False
        for u in used:
            n = min(len(u), len(g))
            if u[:n] == g[:n]: return True                     # one is the start of the other
        return False

    code = {}
    for a in letters:
        k = rng.randint(1, max_homophones); code[a] = []
        for _ in range(k):
            for _try in range(2000):
                L = rng.choices((1, 2, 3), len_weights)[0]
                g = tuple(rng.choice(signs) for _ in range(L))
                if not prefix_free and used and rng.random() < 0.5:
                    # make the code truly ambiguous: build the group on top of (or as the start of) an existing one
                    base = rng.choice(used)
                    g = base[:len(base) - 1] if (len(base) > 1 and rng.random() < 0.4) else \
                        (base + (rng.choice(signs),) if len(base) < 3 else g)
                if not clashes(g): break
            else:
                continue                                       # no room left for this homophone; skip it
            used.append(g); code[a].append(g)
        if not code[a]:
            raise RuntimeError("code space ran out; use a bigger pool or fewer short groups")
    return code


def encipher(plain, code, seed=0):
    """Returns (sign sequence, true group list) for the plaintext."""
    rng = random.Random(seed + 777)
    groups = [rng.choice(code[ch]) for ch in plain]
    return [s for g in groups for s in g], groups


# ---------------------------------------------------------------- the grouping tool

def _merge_pass(units, pair, new):
    out = []; i = 0; n = len(units)
    while i < n:
        if i + 1 < n and units[i] == pair[0] and units[i + 1] == pair[1]:
            out.append(new); i += 2
        else:
            out.append(units[i]); i += 1
    return out


def merge_path(seq, max_len=3, max_merges=400, min_count=2):
    """Run the merges and yield (merge number, units) after each merge, starting with merge 0 (single signs).
    units is the list of units (tuples of signs) covering seq in order."""
    units = [(s,) for s in seq]
    yield 0, units
    for m in range(1, max_merges + 1):
        pc = collections.Counter()
        prev_pair = None; skip = False
        for a, b in zip(units, units[1:]):
            if len(a) + len(b) > max_len: prev_pair = None; continue
            # do not double-count overlapping runs like x x x
            if skip and (a, b) == prev_pair: skip = False; continue
            pc[(a, b)] += 1
            skip = (a == b); prev_pair = (a, b)
        if not pc: return
        pair, c = max(pc.items(), key=lambda kv: (kv[1], kv[0]))  # ties broken in a fixed way
        if c < min_count: return
        units = _merge_pass(units, pair, pair[0] + pair[1])
        yield m, units


def segment(seq, size=60, max_len=3):
    """Group seq by merging the commonest neighbours until the text uses at least `size` distinct units.
    Returns a list of units (tuples of signs) whose concatenation is seq."""
    last = None
    for _, units in merge_path(seq, max_len=max_len):
        last = units
        if len(set(units)) >= size: break
    return last


def segment_many(seq, sizes, max_len=3):
    """One merge run, snapshots at several inventory sizes. Returns {size: units}."""
    want = sorted(sizes); out = {}; last = None
    for _, units in merge_path(seq, max_len=max_len):
        last = units; inv = len(set(units))
        while want and inv >= want[0]: out[want.pop(0)] = units
        if not want: break
    for s in want: out[s] = last                               # ran out of merges before reaching that size
    return out


# ---------------------------------------------------------------- scoring helpers

def number_units(units):
    m = {}
    return [m.setdefault(u, len(m)) for u in units]


def boundaries(units):
    """Set of positions (sign index) where a new unit starts, not counting 0."""
    out = set(); p = 0
    for u in units[:-1]:
        p += len(u); out.add(p)
    return out


def boundary_match(found_units, true_units):
    """(share of true boundaries found = recall, share of found boundaries that are true = precision)."""
    f, t = boundaries(found_units), boundaries(true_units)
    hit = len(f & t)
    return hit / max(len(t), 1), hit / max(len(f), 1)


def mdl_bits(units, nsigns):
    """A no-fit way to choose the stopping point: bits to write the text as units plus bits to spell out the unit
    list (each unit as its signs plus an end mark). Smaller is better. It never looks at the answer or at a fit."""
    cnt = collections.Counter(units); n = len(units)
    data = -sum(c * math.log2(c / n) for c in cnt.values())
    model = sum((len(u) + 1) * math.log2(nsigns + 1) for u in cnt)
    return data + model
