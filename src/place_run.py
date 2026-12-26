"""Follow-up to WIDTH.md section 3: does a spelling choice drift with place in the line?

WIDTH.md found, in Currier B paragraph lines of five or more words with the first and last word left out, that
among words whose first bench sign is ch or sh, sh falls from 40% (left third) to 24% (right third), and among
words whose first gallows is k or t, t rises from 25% to 39%. This program checks that finding:

  a  stems    : shuffle the 0/1 values among tokens of the same stem on the same page (as pagetail_run.py does).
                If the drift is only which words sit where, the shuffles keep it.
  b  index    : rates by word number from the left and from the right; logistic fits with page terms compare
                "count from the left", "count from the right", "relative place" and both counts.
  c  where    : Currier A, each section, each hand.
  d  which    : every bench / gallows in the word, not just the first; later ones only; ckh/cth, cph/cfh, p/f.
  e  previous : shuffles kept inside the previous word's last sign (and the next word's first sign).
  f  makers   : the real and made texts of blind reading 2 (results/read2), small fresh samples of line makers
                1 to 4 with their fitted settings, and the published copy-and-change sample of Timm and Schinner.

Measure: r between place in the line (word index / (words - 1)) and the 0/1 form, both with each page's mean
taken out. Shuffle nulls keep every page's counts. Seed fixed.

    python -I src/place_run.py
"""
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs
from pagetail_run import SWITCHES, sw_first

SEED = 20261226
N = 1000
MIN_WORDS = 5
OUT = ROOT / "results" / "place.json"


# ---------- switches ----------

def sw_all(pair, later_only=False):
    """Every occurrence of one of the pair in the word: [(stem, value), ...]. Stem = the word with that one
    place blanked, plus its place, so that the same slot of the same word is the same stem."""
    a, b = pair

    def f(g):
        out, seen = [], False
        for i, x in enumerate(g):
            if x in (a, b):
                if not (later_only and not seen):
                    out.append(("".join(g[:i]) + "_" + "".join(g[i + 1:]) + "@" + str(i), int(x == b)))
                seen = True
        return out
    return f


def single(fn):
    def f(g):
        r = fn(g)
        return [r] if r else []
    return f


MAIN = {"ch / sh": single(SWITCHES["ch / sh"]), "k / t": single(SWITCHES["k / t"])}
MORE = {
    "-ain / -aiin": single(SWITCHES["-ain / -aiin"]),
    "one e / two e": single(SWITCHES["one e / two e"]),
    "ch / sh, every one in the word": sw_all(("ch", "sh")),
    "ch / sh, second or later in the word": sw_all(("ch", "sh"), later_only=True),
    "k / t, every one in the word": sw_all(("k", "t")),
    "k / t, second or later in the word": sw_all(("k", "t"), later_only=True),
    "ckh / cth": single(sw_first(("ckh", "cth"))),
    "cph / cfh": single(sw_first(("cph", "cfh"))),
    "p / f": single(sw_first(("p", "f"))),
    "k or t / p or f (first gallows: plain or with loop)": None,   # filled below
}


def sw_gallows_kind(g):
    for i, x in enumerate(g):
        if x in ("k", "t", "p", "f"):
            return [("".join(g[:i]) + "_" + "".join(g[i + 1:]), int(x in ("p", "f")))]
    return []


MORE["k or t / p or f (first gallows: plain or with loop)"] = sw_gallows_kind


# ---------- tokens ----------

def text_lines_from_pages(pages, lang, skip_para_first=False):
    """[(page name, section, hand, starts paragraph, [words])] for paragraph lines."""
    out = []
    for p in pages:
        if p.language != lang:
            continue
        for l in p.lines:
            if l.kind[:1] == "P" and l.words:
                if skip_para_first and l.starts_paragraph:
                    continue
                out.append((p.name, p.section, p.hand, bool(l.starts_paragraph), list(l.words)))
    return out


def collect(lines, fn, cut=1, min_words=MIN_WORDS):
    rec = defaultdict(list)
    for page, section, hand, starts, ws in lines:
        gs = [tuple(glyphs(w)) for w in ws]
        gs = [g for g in gs if g]
        n = len(gs)
        if n < min_words:
            continue
        for i in range(cut, n - cut):
            for stem, v in fn(gs[i]):
                rec["page"].append(page)
                rec["section"].append(section)
                rec["hand"].append(hand)
                rec["i"].append(i)
                rec["n"].append(n)
                rec["v"].append(v)
                rec["stem"].append(stem)
                rec["prev"].append(gs[i - 1][-1] if i > 0 else "^")
                rec["next"].append(gs[i + 1][0] if i < n - 1 else "$")
    T = {k: np.array(v) for k, v in rec.items()}
    if not rec:
        return None
    T["x"] = T["i"] / (T["n"] - 1)
    T["v"] = T["v"].astype(float)
    return T


def gid(*cols):
    keys = list(zip(*cols))
    m = {}
    return np.array([m.setdefault(k, len(m)) for k in keys])


def demean(vals, g):
    s = np.bincount(g, weights=vals)
    c = np.bincount(g)
    return vals - (s / c)[g]


class Shuffler:
    """Shuffle a vector inside groups, many times, fast."""

    def __init__(self, g, rng):
        self.g, self.rng = g, rng
        self.order = np.argsort(g, kind="stable")

    def __call__(self, y):
        perm = np.lexsort((self.rng.random(len(self.g)), self.g))
        out = np.empty_like(y)
        out[self.order] = y[perm]
        return out


def thirds(x, y):
    return [float(y[x < 1 / 3].mean()) if (x < 1 / 3).any() else None,
            float(y[(x >= 1 / 3) & (x <= 2 / 3)].mean()) if ((x >= 1 / 3) & (x <= 2 / 3)).any() else None,
            float(y[x > 2 / 3].mean()) if (x > 2 / 3).any() else None]


def rnd(v, k=3):
    return None if v is None else round(float(v), k)


def place_test(T, rng, nulls=("page",), shuffles=N):
    """r of place against form inside pages, against shuffles kept inside the given groupings (all nested in page)."""
    pg = gid(T["page"])
    x, y = T["x"], T["v"]
    xd = demean(x, pg)
    yd = demean(y, pg)
    sx, sy = np.sqrt((xd ** 2).sum()), np.sqrt((yd ** 2).sum())
    out = {"words": int(len(y)), "pages": int(pg.max() + 1), "share of second form": rnd(y.mean()),
           "share by third (left, middle, right)": [rnd(t) for t in thirds(x, y)]}
    if sx == 0 or sy == 0 or len(y) < 30:
        out["r"] = None
        return out
    obs = float(xd @ yd / (sx * sy))
    out["r"] = rnd(obs)
    lo, mid, hi = x < 1 / 3, (x >= 1 / 3) & (x <= 2 / 3), x > 2 / 3
    groups = {"page": pg, "page and stem": gid(T["page"], T["stem"]),
              "page and previous word's last sign": gid(T["page"], T["prev"]),
              "page and next word's first sign": gid(T["page"], T["next"]),
              "page, stem and previous word's last sign": gid(T["page"], T["stem"], T["prev"])}
    for name in nulls:
        sh = Shuffler(groups[name], rng)
        rs, th = np.empty(shuffles), np.empty((shuffles, 3))
        for k in range(shuffles):
            ys = sh(y)
            rs[k] = xd @ ys / (sx * sy)         # page means of y are unchanged by these shuffles
            th[k] = [ys[lo].mean() if lo.any() else np.nan, ys[mid].mean() if mid.any() else np.nan,
                     ys[hi].mean() if hi.any() else np.nan]
        m, sd = rs.mean(), rs.std()
        same_side = np.mean(np.sign(obs - m) * (rs - m) >= abs(obs - m)) if sd > 0 else None
        out[f"shuffled inside {name}"] = {
            "r expected (mean of shuffles)": rnd(m), "sd of shuffles": rnd(sd, 4),
            "r left over (seen minus expected)": rnd(obs - m),
            "z": None if sd == 0 else rnd((obs - m) / sd, 1),
            "share of shuffles as far out (one side)": None if same_side is None else rnd((same_side * shuffles + 1) / (shuffles + 1), 4),
            "share by third expected": [rnd(t) for t in np.nanmean(th, axis=0)]}
    return out


# ---------- b: left count, right count or relative place ----------

def logit_fit(X, y, ridge=1e-4, iters=50):
    beta = np.zeros(X.shape[1])
    for _ in range(iters):
        eta = X @ beta
        p = 1 / (1 + np.exp(-eta))
        w = np.clip(p * (1 - p), 1e-9, None)
        H = X.T @ (X * w[:, None]) + ridge * np.eye(X.shape[1])
        g = X.T @ (y - p) - ridge * beta
        step = np.linalg.solve(H, g)
        beta += step
        if np.abs(step).max() < 1e-8:
            break
    p = np.clip(1 / (1 + np.exp(-(X @ beta))), 1e-12, 1 - 1e-12)
    return float((y * np.log(p) + (1 - y) * np.log(1 - p)).sum()), beta


def cats(v, lo, hi):
    v = np.clip(v, lo, hi)
    return np.stack([(v == k).astype(float) for k in range(lo + 1, hi + 1)], axis=1)


def index_models(T):
    pg = gid(T["page"])
    P = np.eye(pg.max() + 1)[pg]
    y = T["v"]
    left = T["i"] + 1                   # word number from the left (2 = second word)
    right = T["n"] - T["i"]             # word number from the right (2 = second-to-last word)
    x = T["x"]
    n = T["n"].astype(float)
    xb = np.minimum((x * 6).astype(int), 5)
    models = {
        "page only": None,
        "count from the left, straight line": left[:, None].astype(float),
        "count from the right, straight line": right[:, None].astype(float),
        "relative place, straight line": x[:, None],
        "line length only": n[:, None],
        "count from the left and from the right, straight lines": np.stack([left, right], 1).astype(float),
        "count from the left, each word number its own (2 to 7+)": cats(left, 2, 7),
        "count from the right, each word number its own (2 to 7+)": cats(right, 2, 7),
        "relative place, six bins": cats(xb, 0, 5),
        "both counts, each word number its own": np.hstack([cats(left, 2, 7), cats(right, 2, 7)]),
    }
    base_ll = None
    out = {}
    for name, Z in models.items():
        X = P if Z is None else np.hstack([P, Z - Z.mean(0)])
        ll, beta = logit_fit(X, y)
        k = 0 if Z is None else Z.shape[1]
        if base_ll is None:
            base_ll = ll
        row = {"extra numbers": k, "gain in log-likelihood over page only": rnd(ll - base_ll, 2),
               "AIC gain (higher is better)": rnd(2 * (ll - base_ll) - 2 * k, 2)}
        if Z is not None and k <= 2:
            row["slopes (log-odds per step)"] = [rnd(b, 4) for b in beta[-k:]]
        out[name] = row
    return out


def index_tables(T):
    left, right, n, y = T["i"] + 1, T["n"] - T["i"], T["n"], T["v"]
    tab = {}
    for name, v in (("by word number from the left", left), ("by word number from the right", right)):
        row = {}
        for k in range(2, 10):
            m = (v == k) if k < 9 else (v >= 9)
            if m.sum() >= 20:
                row[str(k) if k < 9 else "9+"] = [rnd(y[m].mean()), int(m.sum())]
        tab[name] = row
    grp = (("5-6", 5, 6), ("7-8", 7, 8), ("9-10", 9, 10), ("11+", 11, 99))
    for name, v in (("word 2 from the left, by line length", left), ("word 2 from the right, by line length", right)):
        row = {}
        for lab, a, b in grp:
            m = (v == 2) & (n >= a) & (n <= b)
            if m.sum() >= 20:
                row[lab] = [rnd(y[m].mean()), int(m.sum())]
        tab[name] = row
    # middle words of long lines: if the count from either end were what matters, words far from both ends
    # in long lines would look alike
    m = (n >= 9) & (left >= 4) & (right >= 4)
    tab["words at least 4 from both ends in lines of 9+, by relative place (left half, right half)"] = (
        [rnd(y[m & (T["x"] < 0.5)].mean()), rnd(y[m & (T["x"] > 0.5)].mean()), int(m.sum())] if m.sum() >= 40 else None)
    return tab


# ---------- e: the previous word ----------

def previous_word(T):
    y, x = T["v"], T["x"]
    lo, hi = x < 1 / 3, x > 2 / 3
    c = Counter(T["prev"])
    rows = {}
    for s, k in c.most_common(8):
        m = T["prev"] == s
        rows[s] = {"words": int(k), "share of second form": rnd(y[m].mean()),
                   "share of left-third words with this before": rnd((m & lo).sum() / lo.sum()),
                   "share of right-third words with this before": rnd((m & hi).sum() / hi.sum())}
    return rows


# ---------- f: texts not from the book ----------

def lines_from_text(pages_of_lines):
    """pages -> lines -> words (strings) into the line records used above."""
    out = []
    for pi, page in enumerate(pages_of_lines):
        for ws in page:
            out.append((f"p{pi}", "", "", False, list(ws)))
    return out


def read2_text(which, key):
    inv = {v: k for k, v in key["signs"].items()}
    pages, cur = [], None
    for raw in (ROOT / "results" / "read2" / f"text_{which}.txt").read_text(encoding="utf-8").splitlines():
        if raw.startswith("==="):
            cur = []
            pages.append(cur)
        elif raw.strip():
            cur.append(["".join(inv[ch] for ch in w) for w in raw[2:].split()])
    return pages


def timm_text(per_page=29):
    text = (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8")
    ls = [l.split() for l in text.splitlines() if l.strip() and not l.startswith("#")]
    return [ls[i:i + per_page] for i in range(0, len(ls), per_page)]


def maker_texts(pages_B, seeds=(1, 2)):
    import line_make as m1
    import line_make2 as m2
    import line_make3 as m3
    import line_make4 as m4
    rows = m1.page_rows(pages_B)
    shape = [[(s, len(ws)) for s, ws in pg] for pg in rows]
    got = {}
    for name, mod, fit in (("line maker 1", m1, "line_fit_B.json"), ("line maker 2", m2, "line2_fit_B.json"),
                           ("line maker 3", m3, "line3_fit_B.json"), ("line maker 4", m4, "line4_fit_B.json")):
        setting = json.loads((ROOT / "results" / fit).read_text(encoding="utf-8"))["best"]["setting"]
        t0 = time.time()
        L = mod.learn(pages_B)
        for s in seeds:
            got[f"{name}, seed {s}"] = mod.make(setting, L, shape, seed=SEED + s)
        print(f"  {name}: {time.time() - t0:.0f}s", flush=True)
    return got


def text_summary(lines, rng):
    out = {}
    for name, fn in MAIN.items():
        T = collect(lines, fn)
        out[name] = place_test(T, rng, nulls=("page", "page and stem"), shuffles=500) if T is not None else None
    return out


# ---------- main ----------

def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    pages = load()
    out = {"settings": {"seed": SEED, "shuffles": N, "lines of at least": MIN_WORDS,
                        "first and last word of each line": "left out unless said",
                        "place": "word index / (words in line - 1), 0 = first word, 1 = last word",
                        "r": "correlation of place with the 0/1 form, each page's mean taken out of both"}}
    tests = 0
    L = {lang: text_lines_from_pages(pages, lang) for lang in ("B", "A")}

    # a: stems (and e: the neighbours) for the two main switches
    allnulls = ("page", "page and stem", "page and previous word's last sign", "page and next word's first sign",
                "page, stem and previous word's last sign")
    sec_a = {}
    for lang in ("B", "A"):
        for name, fn in MAIN.items():
            T = collect(L[lang], fn)
            sec_a[f"{name}, Currier {lang}"] = place_test(T, rng, nulls=allnulls)
            tests += len(allnulls)
            print(lang, name, json.dumps(sec_a[f"{name}, Currier {lang}"])[:400], flush=True)
    out["a and e: shuffle nulls"] = sec_a
    print(f"[{time.time() - t0:.0f}s] a, e done", flush=True)

    # b: index from the left or right
    sec_b = {}
    for lang in ("B", "A"):
        for name, fn in MAIN.items():
            T = collect(L[lang], fn)
            sec_b[f"{name}, Currier {lang}"] = {"tables": index_tables(T), "fits": index_models(T)}
            # also with the first and last words put back, to see the whole curve
            T2 = collect(L[lang], fn, cut=0)
            sec_b[f"{name}, Currier {lang}"]["tables, first and last word kept"] = index_tables(T2)
    out["b: count from the left, from the right, or relative place"] = sec_b
    tests += 8
    print(f"[{time.time() - t0:.0f}s] b done", flush=True)

    # c: where
    sec_c = {}
    for lang in ("B", "A"):
        for name, fn in MAIN.items():
            T = collect(L[lang], fn)
            for col in ("section", "hand"):
                for val in sorted(set(T[col])):
                    m = T[col] == val
                    if m.sum() < 150:
                        sec_c[f"{name}, Currier {lang}, {col} {val or '(none)'}"] = {"words": int(m.sum()), "note": "too few"}
                        continue
                    sub = {k: v[m] for k, v in T.items()}
                    sec_c[f"{name}, Currier {lang}, {col} {val or '(none)'}"] = place_test(sub, rng, nulls=("page", "page and stem"))
                    tests += 2
    # robustness: paragraph-first lines left out; all words kept; long lines only
    for lang in ("B", "A"):
        lines_np = text_lines_from_pages(pages, lang, skip_para_first=True)
        for name, fn in MAIN.items():
            sec_c[f"{name}, Currier {lang}, paragraph-first lines left out"] = place_test(collect(lines_np, fn), rng, nulls=("page", "page and stem"))
            sec_c[f"{name}, Currier {lang}, first and last word kept"] = place_test(collect(L[lang], fn, cut=0), rng, nulls=("page",))
            sec_c[f"{name}, Currier {lang}, lines of 8 or more words"] = place_test(collect(L[lang], fn, min_words=8), rng, nulls=("page", "page and stem"))
            tests += 5
    out["c: where in the book"] = sec_c
    print(f"[{time.time() - t0:.0f}s] c done", flush=True)

    # d: which switches
    sec_d = {}
    for lang in ("B", "A"):
        for name, fn in MORE.items():
            T = collect(L[lang], fn)
            sec_d[f"{name}, Currier {lang}"] = None if T is None else place_test(T, rng, nulls=("page", "page and stem"))
            tests += 2
    out["d: other switches and later places in the word"] = sec_d
    print(f"[{time.time() - t0:.0f}s] d done", flush=True)

    # e: previous word table
    out["e: previous word's last sign"] = {f"{name}, Currier B": previous_word(collect(L["B"], fn)) for name, fn in MAIN.items()}

    # f: texts
    sec_f = {}
    key = json.loads((ROOT / "results" / "read2" / "key.json").read_text(encoding="utf-8"))
    for which in ("X", "Y"):
        label = f"blind reading 2, text {which} ({'real' if key['real'] == which else 'line maker 2'})"
        sec_f[label] = text_summary(lines_from_text(read2_text(which, key)), rng)
    real_pages = set(key["pages"])
    sec_f["the same 15 real pages read straight from the transliteration (check)"] = text_summary(
        [r for r in L["B"] if r[0] in real_pages], rng)
    sec_f["Timm and Schinner published sample (pages of 29 lines)"] = text_summary(lines_from_text(timm_text()), rng)
    pagesB = [p for p in pages if p.language == "B"]
    for name, text in maker_texts(pagesB).items():
        sec_f[name + " (all open Currier B page shapes)"] = text_summary(lines_from_text(text), rng)
    tests += 2 * 2 * len(sec_f)
    out["f: texts not from the book"] = sec_f
    for k, v in sec_f.items():
        print(k, {n: (r or {}).get("r") for n, r in v.items()}, flush=True)

    out["tests run (shuffle comparisons and fits, counted roughly)"] = tests
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"[{time.time() - t0:.0f}s] wrote {OUT}; about {tests} tests")


if __name__ == "__main__":
    main()
