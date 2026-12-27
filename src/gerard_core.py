"""Gerard proving ground (GERARD-PROOF.md): the shared machinery.

Loads the parsed Herball (data/herbal/gerard1633_parsed.json, made by src/gerard_parse.py), picks the label words by
the three declared rules, applies the degradation steps, and builds the inputs the project's own test code expects
(src/recipe_core.py, src/rowlab_core.py, src/picrec_core.py). Tests d, e and f are written here, following the
picrec Q1 statistic and the PICWORD family E and F statistics.

Words are Python strings; a "sign" is one character. Homophone signs are private-use characters.
Nothing here reads the manuscript's pages.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

SEED = 20261227
STOP = set("""the and with his her its that which this for from are was our their into called other also or of in to
by as at on is de et cum sive seu vel aut aliis quae qui quod siue alia alius alter""".split())
RULES = ["L1", "L2", "L3"]
STEPS = ["i", "ii", "iii", "iv", "v4", "v3", "vi", "vii"]
STEP_NAMES = {
    "i": "plain, spelling as printed",
    "ii": "one-to-one word code",
    "iii": "endings varied at random",
    "iv": "homophones (3 signs a letter, chosen at random)",
    "v4": "labels cut to 4 letters, text full",
    "v3": "labels cut to 3 letters, text full",
    "vi": "labels replaced by catalogue numbers",
    "vii": "text shuffled among chapters (true nothing)",
}
ENDINGS = ["", "e", "s", "es", "en", "ed", "y", "ie"]
BLOCK = 3


def toks(text):
    return [sys.intern(w) for w in re.findall(r"[^\W\d_]+", text.lower())]


def content(ws):
    return [w for w in ws if len(w) >= 3 and w not in STOP]


class Herbal:
    """Plain book. chapters: list of dicts with
         text: list of (page, [words]) stretches; words: all text words; figs: list of (page, [caption words])."""

    def __init__(self, path=None):
        path = path or ROOT / "data" / "herbal" / "gerard1633_parsed.json"
        d = json.loads(Path(path).read_text(encoding="utf-8"))
        self.chapters = []
        for c in d["chapters"]:
            text = [(p, toks(t)) for p, t in c["parts"]]
            figs = [(p, toks(cap)) for p, cap in c["figures"]]
            self.chapters.append({"id": f"{c['book']}.{c['n']}", "text": text, "figs": figs,
                                  "words": [w for _p, ws in text for w in ws]})
        del d
        self.freq = Counter()
        for c in self.chapters:
            self.freq.update(c["words"])
            for _p, ws in c["figs"]:
                self.freq.update(ws)
        # chapters with 1+ figures, in book order: the index space of blocks and of tests d, e, f
        self.fig_ch = [i for i, c in enumerate(self.chapters) if c["figs"]]
        self.blocks = [self.fig_ch[k:k + BLOCK] for k in range(0, len(self.fig_ch) - BLOCK + 1, BLOCK)]
        # catalogue numbers: one per figure, in book order
        self.catno = {}
        k = 0
        for i, c in enumerate(self.chapters):
            for j in range(len(c["figs"])):
                k += 1
                self.catno[(i, j)] = f"{k:04d}"

    def label_words(self, cap, rule):
        cw = content(cap)
        if not cw:
            return []
        if rule == "L1":
            return [cw[0]]
        if rule == "L2":
            return [min(cw, key=lambda w: (self.freq[w], cw.index(w)))]
        return cw

    def labels(self, rule):
        """list of (chapter index, figure index, page, word) in book order (plain words)."""
        out = []
        for i, c in enumerate(self.chapters):
            for j, (p, cap) in enumerate(c["figs"]):
                for w in self.label_words(cap, rule):
                    out.append((i, j, p, w))
        return out

    def head_words(self):
        """chapter index -> set of head words (L1 of each caption)."""
        return {i: {ws[0] for _p, cap in c["figs"] for ws in [content(cap)] if ws} for i, c in enumerate(self.chapters)}


# ----------------------------------------------------------------------------------------------- degradations
class Degrader:
    """Builds the degraded text and labels for one step. All randomness from a fixed seed."""

    def __init__(self, book, step, seed=SEED):
        self.b, self.step = book, step
        self.rng = np.random.default_rng([seed, STEPS.index(step)])
        if step == "ii":
            self.code = self._make_code()
        if step == "iv":
            letters = sorted({ch for w in book.freq for ch in w})
            self.homo = {ch: [chr(0xE000 + 3 * k + v) for v in range(3)] for k, ch in enumerate(letters)}

    def _make_code(self):
        letters = np.array(list("abcdefghijklmnopqrstuvwxyz"))
        used, code = set(), {}
        for w in sorted(self.b.freq):
            while True:
                c = "".join(letters[self.rng.integers(0, 26, len(w))])
                if c not in used:
                    break
            used.add(c)
            code[w] = sys.intern(c)
        return code

    def _ending(self, w):
        if len(w) < 4:
            return w
        return w[:-2] + ENDINGS[self.rng.integers(0, len(ENDINGS))]

    def _homo(self, w):
        pick = self.rng.integers(0, 3, len(w))
        return "".join(self.homo[ch][k] for ch, k in zip(w, pick))

    def text_word(self, w):
        s = self.step
        if s == "ii":
            return self.code[w]
        if s == "iii":
            return self._ending(w)
        if s == "iv":
            return self._homo(w)
        return w

    def label_word(self, w, i, j):
        s = self.step
        if s in ("ii", "iii", "iv"):
            return self.text_word(w)
        if s == "v4":
            return w[:4]
        if s == "v3":
            return w[:3]
        if s == "vi":
            return self.b.catno[(i, j)]
        return w

    def build(self, rule):
        """Returns (chapter_text, page_text, labels):
             chapter_text: list (per chapter) of word lists; page_text: dict page -> word list;
             labels: list of (chapter, figure, page, word)."""
        b = self.b
        if self.step in ("iii", "iv"):
            stretches = [[(p, [self.text_word(w) for w in ws]) for p, ws in c["text"]] for c in b.chapters]
        elif self.step == "ii":
            stretches = [[(p, [self.code[w] for w in ws]) for p, ws in c["text"]] for c in b.chapters]
        else:
            stretches = [c["text"] for c in b.chapters]
        chapter_text = [[w for _p, ws in st for w in ws] for st in stretches]
        page_text = {}
        for st in stretches:
            for p, ws in st:
                page_text.setdefault(p, []).extend(ws)
        if self.step == "vii":
            perm = self.rng.permutation(len(chapter_text))
            chapter_text = [chapter_text[k] for k in perm]
            keys = sorted(page_text)
            vals = [page_text[k] for k in keys]
            pp = self.rng.permutation(len(keys))
            page_text = {k: vals[pp[n]] for n, k in enumerate(keys)}
        labels = []
        seen_fig = set()
        for i, j, p, w in b.labels(rule):
            if self.step == "vi":                   # one catalogue number per figure, whatever the rule
                if (i, j) in seen_fig:
                    continue
                seen_fig.add((i, j))
            labels.append((i, j, p, self.label_word(w, i, j)))
        return chapter_text, page_text, labels


# ----------------------------------------------------------------------------------------------- recipe_core inputs
def recipe_books(book, chapter_text, page_text, labels, rng):
    """Books for recipe_core: by chapter (A_chap), by block (A_row), by printed page (A_page), and the claim B book."""
    import recipe_core as rc
    by_ch = {}
    for i, _j, p, w in labels:
        by_ch.setdefault(i, []).append(w)

    def page(name, groups):
        gs = []
        for labs, text in groups:
            g = rc.Group()
            g.labels = [(w, "Lf") for w in labs]
            g.paras = [text] if text else []
            gs.append(g)
        return rc.RPage(name, gs, [])

    chap = rc.Book([page(str(i), [(by_ch[i], chapter_text[i])]) for i in sorted(by_ch)], Counter(), [])
    rows = rc.Book([page(f"b{k}", [(by_ch.get(i, []), chapter_text[i]) for i in blk])
                    for k, blk in enumerate(book.blocks)], Counter(), [])
    by_pg = {}
    for _i, _j, p, w in labels:
        by_pg.setdefault(p, []).append(w)
    pages = rc.Book([page(f"p{p}", [(by_pg[p], page_text.get(p, []))]) for p in sorted(by_pg)], Counter(), [])
    # claim B: odd-numbered chapters give labels and controls, even-numbered chapters give the running text
    odd = [i for i in range(len(book.chapters)) if i % 2 == 1]
    even = [i for i in range(len(book.chapters)) if i % 2 == 0]
    running = Counter(w for i in even for w in chapter_text[i])
    labs = [w for i in odd for w in by_ch.get(i, [])]
    pool = [w for i in odd for w in chapter_text[i]]
    ctrl = [pool[k] for k in rng.choice(len(pool), 5000, replace=False)]
    bbook = rc.Book([page("odd", [(labs, ctrl)])], running, [])
    return chap, rows, pages, bbook


def holm_fixed(pvals, m, alpha=0.05):
    """Holm with a fixed count m (the manuscript plan's count), over the p values given."""
    items = sorted((p, k) for k, p in pvals.items() if p is not None)
    out, ok = {}, True
    for n, (p, k) in enumerate(items):
        ok = ok and p <= alpha / (m - n)
        out[k] = ok
    for k in pvals:
        out.setdefault(k, False)
    return out


def test_A_typed(rbook, n, rng, chunk=100):
    """The same statistic and chance test as recipe_core.test_A_page (exact matching), worked out with a table of
    distinct label words instead of one row per label, so that it stays light when there are many labels (rule L3).
    It draws the same random numbers in the same order, so on the same input it gives the same result."""
    import recipe_core as rc
    ps = [p for p in rbook.pages if p.paras and p.labels()]
    vocab = [set(p.paras) for p in ps]
    words = [w for p in ps for w, _k, _g in p.labels()]
    slots = np.array([i for i, p in enumerate(ps) for _ in p.labels()])
    types = sorted(set(words))
    tid = {w: k for k, w in enumerate(types)}
    Mt = np.array([[w in v for v in vocab] for w in types], dtype=bool)
    ty = np.array([tid[w] for w in words])
    k = len(words)
    obs = float(Mt[ty, slots].sum())
    null = np.empty(n)
    for s in range(0, n, chunk):
        m = min(chunk, n - s)
        perms = np.argsort(rng.random((m, k)), axis=1)
        null[s:s + m] = Mt[ty[perms], slots[None, :]].sum(axis=1)
    return rc._out(obs / k, null / k) | {"label_words": k}


# ----------------------------------------------------------------------------------------------- rowlab inputs
def rowlab_pages(book, labels, blocks):
    """dict page name -> list of rows (label words as tuples of letters), for the given blocks; rows = chapters."""
    by_ch = {}
    for i, _j, _p, w in labels:
        by_ch.setdefault(i, []).append(tuple(w))
    return {f"b{k}": [by_ch[i] for i in blk if by_ch.get(i)] for k, blk in blocks}


def rowlab_sample(book, rule, target=500, seed=SEED):
    """Blocks drawn at random (fixed seed) until about `target` plain labels; returned in book order."""
    rng = np.random.default_rng([seed, 7])
    cnt = Counter(i for i, _j, _p, _w in book.labels(rule))
    order = rng.permutation(len(book.blocks))
    chosen, total = [], 0
    for k in order:
        if total >= target:
            break
        chosen.append(int(k))
        total += sum(cnt[i] for i in book.blocks[k])
    return [(k, book.blocks[k]) for k in sorted(chosen)]


# ----------------------------------------------------------------------------------------------- test d (picrec Q1)
def zscore_groups(x, groups):
    z = np.zeros(len(x))
    for idx in groups:
        v = x[idx]
        sd = v.std()
        if sd > 0:
            z[idx] = (v - v.mean()) / sd
    return z


def q1_mc(drawings, words, groups, n, rng):
    """picrec Q1 statistic (sum over groups of z(drawings) . z(log words)), with n random rearrangements of the word
    counts inside each group. groups: list of index arrays, all of the same size."""
    d = np.asarray(drawings, float)
    w = np.log(np.maximum(np.asarray(words, float), 1))
    zd, zw = zscore_groups(d, groups), zscore_groups(w, groups)
    obs = float(zw @ zd)
    G = np.array(groups)                       # (blocks, size)
    null = np.empty(n)
    for s in range(0, n, 1000):
        m = min(1000, n - s)
        perm = np.argsort(rng.random((m, G.shape[0], G.shape[1])), axis=2)
        src = np.take_along_axis(np.broadcast_to(G, (m,) + G.shape), perm, axis=2)
        null[s:s + m] = (zw[src] * zd[G][None]).sum(axis=(1, 2))
    p = float((1 + np.sum(null >= obs - 1e-9)) / (1 + n))
    return {"statistic": round(obs, 4), "null_mean": round(float(null.mean()), 4), "p": p}


def test_d(book, chapter_text, n, rng):
    groups = [np.array(b) for b in book.blocks]
    idx = np.concatenate(groups)
    drawings = np.zeros(len(book.chapters))
    words = np.zeros(len(book.chapters))
    for i in idx:
        drawings[i] = len(book.chapters[i]["figs"])
        words[i] = len(chapter_text[i])
    res = q1_mc(drawings, words, groups, n, rng)
    pos = np.zeros(len(book.chapters))
    for g in groups:
        pos[g] = -np.arange(len(g))
    guard = q1_mc(pos, words, groups, n, rng)
    found = res["p"] <= 0.05 and res["p"] < guard["p"]
    return {"Q1_words": res, "position guard": guard, "rows (chapters)": int(len(idx)), "blocks": len(groups),
            "found": bool(found)}


# ----------------------------------------------------------------------------------------------- tests e and f
def presence(texts, min_docs=2):
    """Binary chapter x word matrix (uint8, to stay light) for words in at least min_docs chapters."""
    df = Counter(w for t in texts for w in set(t))
    vocab = {w: k for k, w in enumerate(w for w, c in sorted(df.items()) if c >= min_docs)}
    X = np.zeros((len(texts), len(vocab)), dtype=np.uint8)
    for r, t in enumerate(texts):
        ids = [vocab[w] for w in set(t) if w in vocab]
        X[r, ids] = 1
    return X, vocab


CHUNK = 20000


def matmul_chunks(A, X):
    """A (float32, a x N) @ X (uint8, N x V), done in column chunks; returns float32 (a x V)."""
    out = np.empty((A.shape[0], X.shape[1]), dtype=np.float32)
    for c in range(0, X.shape[1], CHUNK):
        out[:, c:c + CHUNK] = A @ X[:, c:c + CHUNK].astype(np.float32)
    return out


def kinds(book, min_ch=3):
    """Plant kinds: head words found in captions of min_ch or more chapters. Returns dict head -> sorted positions
    in book.fig_ch."""
    hw = book.head_words()
    pos = {i: k for k, i in enumerate(book.fig_ch)}
    out = {}
    for i in book.fig_ch:
        for h in hw[i]:
            out.setdefault(h, []).append(pos[i])
    return {h: v for h, v in sorted(out.items()) if len(v) >= min_ch}


def test_e(book, chapter_text, n_off=199, seed=SEED):
    texts = [chapter_text[i] for i in book.fig_ch]
    X, vocab = presence(texts)
    inv = {k: w for w, k in vocab.items()}
    N = len(texts)
    K = kinds(book)
    names = list(K)
    sizes = np.array([len(K[h]) for h in names], dtype=np.float32)
    tot = X.sum(axis=0, dtype=np.float32)

    def scores(off, describe=False):
        S = np.zeros((len(names), N), dtype=np.float32)
        for r, h in enumerate(names):
            S[r, (np.array(K[h]) + off) % N] = 1.0
        best = np.full(len(names), -np.inf, dtype=np.float32)
        arg = np.zeros(len(names), dtype=np.int64)
        allrare = np.zeros(len(names), dtype=bool)
        for c in range(0, X.shape[1], CHUNK):
            inside = S @ X[:, c:c + CHUNK].astype(np.float32)          # kinds x words in this chunk
            out = (tot[None, c:c + CHUNK] - inside) / (N - sizes[:, None])
            gap = inside / sizes[:, None] - out
            m, am = gap.max(axis=1), gap.argmax(axis=1) + c
            arg = np.where(m > best, am, arg)
            best = np.maximum(best, m)
            if describe:
                allrare |= np.any((inside >= sizes[:, None] - 0.5) & (out < 0.10), axis=1)
        return best, arg, allrare

    best, arg, allrare = scores(0, describe=True)
    obs = float(best.mean())
    rng = np.random.default_rng([seed, 5])
    offs = rng.choice(np.arange(1, N), n_off, replace=False)
    null = np.array([scores(int(o))[0].mean() for o in offs])
    p = float((1 + np.sum(null >= obs - 1e-9)) / (1 + n_off))
    # descriptive (no test): kinds with a word in ALL their chapters and in under 10% of the others
    n_all_rare = int(allrare.sum())
    per_kind = {h: {"chapters": int(sizes[r]), "best_gap": round(float(best[r]), 3)} for r, h in enumerate(names)}
    return {"statistic (mean best gap)": round(obs, 4), "null_mean": round(float(null.mean()), 4),
            "null_95": round(float(np.quantile(null, 0.95)), 4), "p": p, "kinds": len(names),
            "kinds with a word in all their chapters and under 10% of others": n_all_rare,
            "best word is the head word itself (plain step only meaningful)":
                int(sum(1 for r, h in enumerate(names) if inv[int(arg[r])] == h)),
            "found": bool(p <= 0.0125), "per_kind_sample": dict(list(per_kind.items())[:15])}


def rank_avg(x):
    u, inv, cnt = np.unique(x, return_inverse=True, return_counts=True)
    cum = np.cumsum(cnt)
    return (cum - (cnt - 1) / 2.0)[inv]


def test_f(book, chapter_text, n_off=199, seed=SEED, cap=400, min_gap=5):
    rng = np.random.default_rng([seed, 6])
    N = len(book.fig_ch)
    samples = []
    for i in book.fig_ch:
        t = chapter_text[i]
        samples.append([t[k] for k in rng.choice(len(t), cap, replace=False)] if len(t) > cap else list(t))
    X, _v = presence(samples)
    size = np.array([len(set(s)) for s in samples], dtype=np.float32)
    inter = np.zeros((N, N), dtype=np.float32)
    for c in range(0, X.shape[1], CHUNK):
        Xc = X[:, c:c + CHUNK].astype(np.float32)
        inter += Xc @ Xc.T
    W = inter / np.maximum(size[:, None] + size[None, :] - inter, 1)
    del X, inter
    hw = book.head_words()
    heads = sorted({h for i in book.fig_ch for h in hw[i]})
    hid = {h: k for k, h in enumerate(heads)}
    H = np.zeros((N, len(heads)), dtype=np.float32)
    for r, i in enumerate(book.fig_ch):
        H[r, [hid[h] for h in hw[i]]] = 1.0
    hi = H @ H.T
    hs = H.sum(axis=1)
    PJ = hi / np.maximum(hs[:, None] + hs[None, :] - hi, 1)
    I, J = np.triu_indices(N, k=min_gap)
    rw = rank_avg(W[I, J])
    rw = (rw - rw.mean()) / rw.std()

    def corr(off):
        pv = PJ[(I + off) % N, (J + off) % N]
        rp = rank_avg(pv)
        sd = rp.std()
        return float(((rp - rp.mean()) / sd * rw).mean()) if sd > 0 else 0.0

    obs = corr(0)
    offs = np.random.default_rng([seed, 8]).choice(np.arange(1, N), n_off, replace=False)
    null = np.array([corr(int(o)) for o in offs])
    p = float((1 + np.sum(null >= obs - 1e-9)) / (1 + n_off))
    share = PJ[I, J] > 0
    return {"statistic (rank correlation)": round(obs, 4), "null_mean": round(float(null.mean()), 4),
            "null_95": round(float(np.quantile(null, 0.95)), 4), "p": p, "pairs": int(len(I)),
            "pairs sharing a head word": int(share.sum()),
            "word overlap, pairs sharing a head word": round(float(W[I, J][share].mean()), 4),
            "word overlap, pairs sharing none": round(float(W[I, J][~share].mean()), 4),
            "found": bool(p <= 0.0125)}
