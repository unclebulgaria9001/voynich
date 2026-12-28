"""Can the word-order mark be fooled by word order that has structure but no language?

Panel round 14 asked for this control. RELABEL = take real text, keep the exact order of its word types (so
repeats, favourite neighbours and topic clusters all stay), but give every word type the spelling of a different
word type of similar frequency. The result has real word-to-word structure and no language in its joins.
It is then enciphered and tested exactly like the TRUE text. A sound mark stays near zero on RELABEL.
STUTTER = RELABEL plus an immediate repeat of the word just before, one time in ten.
"""
import collections, random, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as vl
import wordorder_proof as wp

LANGS = sys.argv[1:] or ["latin_1484_travel", "italian_1350s_chronicle"]


def relabel(words, seed):
    rnd = random.Random(seed); ranked = [w for w, _ in collections.Counter(words).most_common()]; swap = {}
    for a in range(0, len(ranked), 8):                 # shuffle spellings inside bands of 8 neighbours in rank
        band = ranked[a:a + 8]; other = band[:]; rnd.shuffle(other); swap.update(zip(band, other))
    return [swap[w] for w in words]


def one(name):
    lang = vl.Lang(name); words = wp.held_words(lang, 6000); out = []
    for kind in ("TRUE", "RELABEL", "STUTTER", "SHUFFLED"):
        w = words[:]
        if kind in ("RELABEL", "STUTTER"): w = relabel(w, 3)
        if kind == "STUTTER":
            rnd = random.Random(4); v = []
            for x in w:
                v.append(x)
                if rnd.random() < 0.1: v.append(x)
            w = v
        if kind == "SHUFFLED": random.Random(5).shuffle(w)
        seq = vl.make_verbose("".join(w), seed=7); ids = vl.collapse(seq, 2, 0)
        wid = []; i = 0
        for x in w: wid.append(ids[i:i + len(x)]); i += len(x)
        real, m, sd, rank = wp.word_order_test(lang, wid, f"wr_{name[:5]}_{kind}")
        out.append(f"{name:<26} {kind:<8}: real order {real:.3f} | shuffled {m:.3f} (sd {sd:.3f}) | {(real - m) / sd:+.1f} sd | beats {rank}/200")
    return "\n".join(out)


if __name__ == "__main__":
    with ThreadPoolExecutor(2) as ex:
        for block in ex.map(one, LANGS): print(block, flush=True)
