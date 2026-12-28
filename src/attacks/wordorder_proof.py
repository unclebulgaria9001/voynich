"""A pass mark that regular word shapes cannot fool: does the reading lose score when its words are shuffled?

Fit the letter map on the first half of a cipher (as before). Read the second half with it, keeping the word
gaps. Score it in its real word order, then again with the words in 200 random orders (same map, no refit).
A true reading has sensible joins between words, so its real order should beat nearly all the shuffles.
A text with word shapes but no sentences should land anywhere among them.

Proof on made-up verbose ciphers (pairs, three per letter) that keep their word gaps:
  TRUE  = cipher of real text;  NULL = cipher of the same text with its words shuffled before enciphering.
"""
import collections, random, statistics, sys, unicodedata
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as vl

LANGS = sys.argv[1:] or ["latin_1484_travel", "italian_1350s_chronicle", "french_1370s_chronicle", "german_1464_building"]


def held_words(lang, nletters=3000):
    raw = unicodedata.normalize("NFD", (vl.ROOT / "data/compare" / f"{lang.name}.txt").read_text(encoding="utf-8").lower()).translate(vl.FOLD)
    words = ["".join(c for c in w if c.isalpha()) for w in raw.split()]; words = [w for w in words if w]
    full = "".join(words); nt = int(len(full) * 0.85)
    order = [c for c, _ in collections.Counter(full[:nt]).most_common()]
    sw = {c: "abcdefghijklmnopqrstuvwxyz"[min(i, 25)] for i, c in enumerate(order)}
    out = []; n = 0; seen = 0
    for w in words:
        seen += len(w)
        if seen <= nt + 3000: continue                     # stay inside the part the model never saw
        out.append("".join(sw.get(c, "z") for c in w)); n += len(w)
        if n >= nletters: break
    return out


def word_order_test(lang, word_ids, tag, nshuffle=200, seed=1):
    """word_ids: list of words, each a list of super-sign ids. Returns (real score, shuffle mean, sd, rank)."""
    flat = [s for w in word_ids for s in w]; h = len(flat) // 2
    key = vl.fit(lang, flat[:h], tag, seed)
    second = []; n = 0
    for w in word_ids:
        if n >= h: second.append("".join(key.get(s, "?") for s in w))
        n += len(w)
    real = lang.per_letter("".join(second)); rnd = random.Random(seed); sh = []
    for _ in range(nshuffle):
        t = second[:]; rnd.shuffle(t); sh.append(lang.per_letter("".join(t)))
    return real, statistics.mean(sh), statistics.pstdev(sh), sum(real > x for x in sh)


def one(name):
    lang = vl.Lang(name); words = held_words(lang); out = []
    for kind in ("TRUE", "NULL"):
        w = words[:]
        if kind == "NULL": random.Random(5).shuffle(w)
        # encipher letter by letter, keep the word gaps, then join each pair into one super-sign
        seq = vl.make_verbose("".join(w), seed=7); ids = vl.collapse(seq, 2, 0)
        wid = []; i = 0
        for x in w: wid.append(ids[i:i + len(x)]); i += len(x)
        real, m, sd, rank = word_order_test(lang, wid, f"wo_{name}_{kind}")
        out.append(f"{name:<26} {kind}: real order {real:.3f} | shuffled {m:.3f} (sd {sd:.3f}) | {(real - m) / sd:+.1f} sd | beats {rank}/200")
    return "\n".join(out)


if __name__ == "__main__":
    with ThreadPoolExecutor(2) as ex:
        for block in ex.map(one, LANGS): print(block, flush=True)
