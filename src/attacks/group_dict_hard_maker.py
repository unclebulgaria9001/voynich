"""Maker of HARDER made-up verbose ciphers, for testing group_dict.py. Never touches the manuscript.

Every plaintext letter becomes one sign group. Switchable features:

  head_tail=True : groups are built from parts. The sign pool (about 20 signs) is split into a "head" set, a "tail"
                   set, an "end" set and a "single" set. A 2-sign group is one head + one tail; a 3-sign group is
                   head + tail + end; a 1-sign group is one single sign. Most head+tail combinations are in use, so
                   groups share their parts (the hard case for a whole-group dictionary).
                   overlap=k lets k signs serve as both head and tail (harder still: the code can then be read
                   more than one way).
  head_tail=False: groups of 1 to 3 signs drawn at random from the pool (prefix-free, like group_dict_maker).
  skew           : odds for picking among a letter's groups, e.g. (0.7, 0.2, 0.1); None = even odds.
  word gaps      : the output is a list of words, each a list of signs (group cuts never cross a word gap).
  error_rate     : share of signs replaced by a random OTHER sign after enciphering (copying errors). Signs are
                   only replaced, never added or dropped, so the true group ends stay where they were.

make_hard(...) returns (words, true_words, key):
  words      : list of words, each a list of sign numbers (with copying errors)
  true_words : list of words, each a list of the TRUE groups (tuples, before errors) in order
  key        : letter -> list of groups (most likely first)

plain_words(name, start, n) gives the plaintext as a list of words, using exactly the letters of
verbose_lang.Lang(name).held[start:start+n] (same cleaning, same re-lettering), with the word gaps put back.
"""
import collections, random, sys, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as V

SKEW = {1: (1.0,), 2: (0.75, 0.25), 3: (0.7, 0.2, 0.1)}


def plain_words(name, start, n, lang=None):
    """The letters of Lang(name).held[start:start+n], cut into the words they came from."""
    lang = lang or V.Lang(name)
    raw = unicodedata.normalize("NFD", (V.ROOT / "data/compare" / f"{name}.txt").read_text(encoding="utf-8").lower())
    raw = raw.translate(V.FOLD)
    gap_after = []                                  # gap_after[i]: a word gap follows letter i
    for c in raw:
        if c.isalpha():
            gap_after.append(False)
        elif unicodedata.category(c).startswith("M"):
            continue                                # accent marks: not a gap
        elif gap_after:
            gap_after[-1] = True
    ntrain = int(len(gap_after) * 0.85)
    letters = lang.held[start:start + n]
    assert len(letters) == n, "slice runs past the held-out text"
    words, cur = [], []
    for i, ch in enumerate(letters):
        cur.append(ch)
        if gap_after[ntrain + start + i] or i == n - 1:
            words.append("".join(cur)); cur = []
    assert "".join(words) == letters
    return words


def _key_head_tail(letters, rng, pool, nhead, ntail, nend, nsingle, triple_share, overlap, max_hom):
    signs = list(range(100, 100 + pool)); rng.shuffle(signs)
    heads = signs[:nhead]
    tails = signs[nhead - overlap:nhead - overlap + ntail]
    rest = signs[nhead - overlap + ntail:]
    ends, singles = rest[:nend], rest[nend:nend + nsingle]
    nhom = {a: rng.randint(1, max_hom) for a in letters}
    total = sum(nhom.values())
    n1 = min(len(singles), max(1, total // 12))
    n3 = int(round(triple_share * total))
    n2 = total - n1 - n3
    pairs = [(h, t) for h in heads for t in tails if h != t]
    if n2 > len(pairs):
        n3 += n2 - len(pairs); n2 = len(pairs)
    rng.shuffle(pairs)
    triples = [(h, t, e) for h in heads for t in tails for e in ends if h != t]
    rng.shuffle(triples)
    groups = [(s,) for s in singles[:n1]] + pairs[:n2] + triples[:n3]
    rng.shuffle(groups)
    parts = dict(heads=heads, tails=tails, ends=ends, singles=singles)
    return nhom, groups, parts


def _is_prefix(a, b):
    return len(a) < len(b) and b[:len(a)] == a


def _key_random(letters, rng, pool, max_hom, len_weights=None):
    len_weights = len_weights or {1: 0.2, 2: 0.45, 3: 0.35}
    signs = list(range(100, 100 + pool))
    nhom = {a: rng.randint(1, max_hom) for a in letters}
    total = sum(nhom.values())
    lens = sorted(rng.choices(list(len_weights), weights=list(len_weights.values()), k=total))
    groups = []
    for L in lens:
        for _ in range(100000):
            g = tuple(rng.choice(signs) for _ in range(L))
            if g in groups or any(_is_prefix(g, h) or _is_prefix(h, g) for h in groups):
                continue
            break
        else:
            raise RuntimeError("could not place a group")
        groups.append(g)
    rng.shuffle(groups)
    return nhom, groups, {}


def make_hard(words, head_tail=True, skew=True, error_rate=0.0, seed=0, pool=20, nhead=6, ntail=6, nend=4,
              nsingle=4, triple_share=0.2, overlap=0, max_hom=3):
    rng = random.Random(seed)
    letters = sorted(set("".join(words)))
    if head_tail:
        nhom, groups, parts = _key_head_tail(letters, rng, pool, nhead, ntail, nend, nsingle, triple_share, overlap,
                                             max_hom)
    else:
        nhom, groups, parts = _key_random(letters, rng, pool, max_hom)
    key, k = {}, 0
    for a in letters:
        key[a] = groups[k:k + nhom[a]]; k += nhom[a]
    true_words = []
    for w in words:
        gw = []
        for ch in w:
            opts = key[ch]
            wts = SKEW[len(opts)] if skew else None
            gw.append(rng.choices(opts, weights=wts)[0])
        true_words.append(gw)
    erng = random.Random(10_000 + seed)
    allsigns = list(range(100, 100 + pool))
    out = []
    for gw in true_words:
        ws = []
        for s in (s for g in gw for s in g):
            if error_rate and erng.random() < error_rate:
                s = erng.choice([x for x in allsigns if x != s])
            ws.append(s)
        out.append(ws)
    return out, true_words, key


def inner_ends(true_or_found_words):
    """Set of (word index, position) group ends INSIDE words (word ends are given, so they are not counted)."""
    out = set()
    for wi, gw in enumerate(true_or_found_words):
        k = 0
        for g in gw[:-1]:
            k += len(g); out.add((wi, k))
    return out


if __name__ == "__main__":
    ws = plain_words("latin_1484_travel", 3000, 3000)
    print(len(ws), "words;", ws[:12])
    words, tw, key = make_hard(ws, error_rate=0.02, seed=1)
    print(sum(len(v) for v in key.values()), "groups;", len({g for w in tw for g in w}), "used")
    print(tw[:3]); print(words[:3])
    print(collections.Counter(len(g) for v in key.values() for g in v))
