"""The word-order mark with its sharper settings, on made-up ciphers.

Same test as wordorder_relabel.py (map fitted on the first half, word order tested on the second), but the
second half is scored with a 6-letter model that knows word gaps, built from OTHER books than the one enciphered.
Kinds: TRUE, RELABEL (real word order, wrong spellings), SHUFFLED.
"""
import collections, math, random, statistics, sys, unicodedata
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as vl
import wordorder_relabel as wr

MODEL_BOOKS = ["latin_1310_trial", "latin_0400_confessions", "latin_1484_travel_vol2", "latin_0077_plants_pliny"]
TESTS = sys.argv[1:] or ["latin_1484_travel", "latin_1521_medicine", "latin_0400_cookery"]
N = 6


def book_words(name):
    raw = unicodedata.normalize("NFD", (vl.ROOT / "data/compare" / f"{name}.txt").read_text(encoding="utf-8").lower()).translate(vl.FOLD)
    return [w for w in ("".join(c for c in x if c.isalpha()) for x in raw.split()) if w]


def one(name):
    lang = vl.Lang(name); words = book_words(name); full = "".join(words); nt = int(len(full) * 0.85)
    order = [c for c, _ in collections.Counter(full[:nt]).most_common()]
    sw = {c: "abcdefghijklmnopqrstuvwxyz"[min(i, 25)] for i, c in enumerate(order)}
    rl = lambda ws: ["".join(sw.get(c, "z") for c in w) for w in ws]
    text = " ".join(w for b in MODEL_BOOKS for w in rl(book_words(b)))
    cnt = collections.Counter(text[i:i + N] for i in range(len(text) - N + 1)); ctx = collections.Counter(text[i:i + N - 1] for i in range(len(text) - N + 1))
    def score(ws):
        t = " ".join(ws); tot = 0
        for i in range(N - 1, len(t)):
            g = t[i - N + 1:i + 1]; tot += math.log10((cnt[g] + 0.1) / (ctx[g[:-1]] + 2.7))
        return tot / (len(t) - N + 1)
    held = []; n = 0; seen = 0
    for w in rl(words):
        seen += len(w)
        if seen <= nt + 500: continue
        held.append(w); n += len(w)
        if n >= 12000: break
    out = [f"{name}: {n} letters enciphered, order tested on the second half"]
    for kind in ("TRUE", "RELABEL", "SHUFFLED"):
        w = held[:]
        if kind == "RELABEL": w = wr.relabel(w, 3)
        if kind == "SHUFFLED": random.Random(5).shuffle(w)
        seq = vl.make_verbose("".join(w), seed=7); ids = vl.collapse(seq, 2, 0)
        wid = []; i = 0
        for x in w: wid.append(ids[i:i + len(x)]); i += len(x)
        flat = [s for x in wid for s in x]; h = len(flat) // 2
        key = vl.fit(lang, flat[:h], f"ws_{name[6:11]}_{kind}", 1)
        second = []; k = 0
        for x in wid:
            if k >= h: second.append("".join(key.get(s, "z") for s in x))
            k += len(x)
        real = score(second); rnd = random.Random(1); sh = []
        for _ in range(200):
            t = second[:]; rnd.shuffle(t); sh.append(score(t))
        out.append(f"   {kind:<8}: {(real - statistics.mean(sh)) / statistics.pstdev(sh):+5.1f} sd | beats {sum(real > x for x in sh)}/200")
    return "\n".join(out)


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        for block in ex.map(one, TESTS): print(block, flush=True)
