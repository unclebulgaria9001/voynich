"""SAME TESTS ON THE VOYNICH: the Copiale cipher's numbers beside the Voynich first-half numbers, same code.

    python -I -X utf8 src/copiale_compare.py data/copiale/copiale.txt results/copiale_attempt_real_seed<N>.json

Copiale: explore half only (as in the blind pass). Word breaks for the word-level measures are taken from the
ATTEMPT's key (signs the blind climb mapped to the space), not from the answer; those signs are then removed.
Voynich: the open pages, first (explore) half, through any_first_look.voynich_pages() (loader.load(), held-back
leaves never loaded). Its frozen measures M1-M10 are NOT re-run: they are read from results/any_voynich_explore.json.
Shelf ranges: plain-text controls in results/any_bench_calib_cheap.json (5 languages x 2 samples, already run).

Sign-level numbers (spaces removed for both texts, same code):
  different signs, signs covering 99%, flatness (IoC x signs covering 99%), h1, h2, order information,
  repeating-key period scan, share of very rare signs, and the tie across a line end against a shuffle of the line
  order inside each page (excess bits; a text whose lines run on carries the tie across the break).
Output: results/copiale_compare.json
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any_cipher_checks as cc  # noqa: E402
import any_first_look as afl  # noqa: E402
import measures as m  # noqa: E402
from any_loader import load  # noqa: E402
from loader import ROOT  # noqa: E402

RES = ROOT / "results"


def entropy(counts):
    c = np.array([x for x in counts if x > 0], dtype=float)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def tie_excess(by_page, rng, shuffles=50):
    """MI(last sign of a line, first sign of the next line, same page), minus the mean over copies with the line
    order shuffled inside each page; and the same for neighbours inside a line (minus a sign-shuffle mean)."""
    def across(pages):
        return cc.mutual_info((p[i][-1], p[i + 1][0]) for p in pages for i in range(len(p) - 1) if p[i] and p[i + 1])
    real = across(by_page)
    base = []
    for _ in range(shuffles):
        sh = []
        for p in by_page:
            idx = rng.permutation(len(p))
            sh.append([p[i] for i in idx])
        base.append(across(sh))
    inside = cc.mutual_info((a, b) for p in by_page for l in p for a, b in zip(l, l[1:]))
    flat = [s for p in by_page for l in p for s in l]
    ib = []
    for _ in range(5):
        it = iter(rng.permutation(np.array(flat, dtype=object)))
        sh = [[[next(it) for _ in l] for l in p] for p in by_page]
        ib.append(cc.mutual_info((a, b) for p in sh for l in p for a, b in zip(l, l[1:])))
    ex_across = real - float(np.mean(base))
    ex_inside = inside - float(np.mean(ib))
    return {"across line end, excess (bits)": ex_across, "across shuffle sd": float(np.std(base)),
            "inside line, excess (bits)": ex_inside,
            "across as share of inside": ex_across / ex_inside if ex_inside else None}


def sign_level(by_page, rng):
    lines = [l for p in by_page for l in p if l]
    stream = [s for l in lines for s in l]
    c = Counter(stream)
    total = len(stream)
    run, k99 = 0, 0
    for _, n in c.most_common():
        run += n
        k99 += 1
        if run >= 0.99 * total:
            break
    arr = np.array(list(c.values()), dtype=float)
    ioc = float((arr * (arr - 1)).sum() / (total * (total - 1)))
    pairs = [(a, b) for l in lines for a, b in zip(l, l[1:])]
    ids = {s: chr(0xE000 + i) for i, s in enumerate(c)}
    order = afl.order_info([["".join(ids[s] for s in l)] for l in lines], rng)[0]
    ps = cc.period_scan(stream[:20000])
    return {"signs (tokens)": total, "different signs": len(c), "signs covering 99%": k99,
            "flatness (IoC x signs covering 99%)": ioc * k99, "IoC x all signs": ioc * len(c),
            "h1 (bits)": entropy(c.values()),
            "h2, spaces removed (bits)": entropy(Counter(pairs).values()) - entropy(Counter(a for a, _ in pairs).values()),
            "order information (bits)": order, "period scan best ratio": ps["best ratio"],
            "rare-sign share (under 0.05% of text)": sum(v / total < 0.0005 for v in c.values()) / len(c),
            "same sign twice in a row": sum(a == b for a, b in pairs) / len(pairs),
            "line end": tie_excess(by_page, rng)}


def copiale_pages(path):
    pages = load(path, "explore", signs="sep:|")
    back = {v: k for k, v in pages.signs.items()}
    return [[[back[ch] for ch in l.words[0]] for l in p.lines if l.kind[:1] == "P" and l.words] for p in pages]


def voynich_pages():
    pages, raw, decode = afl.voynich_pages()
    out = []
    for p in pages:
        page_words = [[w for w in l.words] for l in p.lines if l.kind[:1] == "P" and l.words]
        if page_words:
            out.append(page_words)
    return out


def main():
    path, attempt = sys.argv[1], sys.argv[2]
    rng = np.random.default_rng(20261226)
    key = json.loads(Path(attempt).read_text(encoding="utf-8"))["key"]
    space_signs = sorted(s for s, v in key.items() if v == " ")
    cop = copiale_pages(path)
    rec = {"copiale space signs (from the attempt's key)": space_signs}
    rec["copiale sign level"] = sign_level(cop, rng)
    # Copiale words: split at the space signs, drop them
    cop_words = []
    for p in cop:
        pl = []
        for l in p:
            words, cur = [], []
            for s in l:
                if s in space_signs:
                    if cur:
                        words.append(cur)
                    cur = []
                else:
                    cur.append(s)
            if cur:
                words.append(cur)
            if words:
                pl.append(words)
        cop_words.append(pl)
    table = {}
    coded = [[["".join(table.setdefault(s, chr(0xE000 + len(table))) for s in w) for w in l] for l in p]
             for p in cop_words]
    t = m.from_words(coded, signs=list)
    fz = m.measure_all(t, n=5, seed=1)
    wl = [len(w) for p in coded for l in p for w in l]
    rec["copiale word level (breaks from the attempt)"] = {"measures": fz, "words": len(wl),
                                                            "mean word length (signs)": float(np.mean(wl)),
                                                            "word length sd": float(np.std(wl))}
    # Voynich, first half: sign level from the same code; spaces removed for the sign level
    voy = voynich_pages()
    voy_signs = [[[ch for w in l for ch in w] for l in p] for p in voy]
    rec["voynich sign level (explore half, spaces removed)"] = sign_level(voy_signs, rng)
    vw = [len(w) for p in voy for l in p for w in l]
    vres = json.loads((RES / "any_voynich_explore.json").read_text(encoding="utf-8"))
    rec["voynich word level (from results/any_voynich_explore.json)"] = {
        "measures": vres["measures"], "mean word length (signs)": float(np.mean(vw)), "word length sd": float(np.std(vw))}
    # shelf plain-text ranges from the calibration controls
    cal = json.loads((RES / "any_bench_calib_cheap.json").read_text(encoding="utf-8"))
    rows = [r for r in cal["rows"] if r["kind"] == "plain_sub" and r.get("frozen")]
    rng_ = {}
    for k in ["M1", "M2", "M3", "M4", "M5", "M8", "M10"]:
        v = [r["frozen"][k] for r in rows if r["frozen"].get(k) is not None and r["frozen"][k] == r["frozen"][k]]
        rng_[k] = [min(v), max(v)]
    rng_["mean word length"] = [min(r["basic"]["mean word length"] for r in rows),
                                max(r["basic"]["mean word length"] for r in rows)]
    rec["shelf plain range (calibration controls)"] = rng_
    out = RES / "copiale_compare.json"
    out.write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=float), encoding="utf-8", newline="\n")
    print(json.dumps(rec, indent=1, ensure_ascii=False, default=float)[:6000])


if __name__ == "__main__":
    main()
