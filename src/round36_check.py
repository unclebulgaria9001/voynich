"""Round 36: checks on the made-up books. Started from src/round36_books.py (tells, closeness, fingerprints, reading).

second_reading  Reads every message book from the files on disk alone and looks the plain text up in its old book.
carry_over  The simple program taught on the training set, scored on the sealed set, one figure only.
tells       Can a simple program tell books with a message from books without, by surface counts alone? It should not.
closeness   How near the dressed books come to the manuscript's published figures. The manuscript is not measured.
fingerprints  SHA-256 fingerprints of the sealed books and the answer file, for publishing.
"""
import hashlib
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np

import round36_books as B
from round36_dress import signs

ROOT = B.ROOT
RESULTS = ROOT / "results/round36"


# ------------------------------------------------------------------------------------------------ surface counts
def surface(path):
    """Plain counts of a book: word lengths, signs, reuse, different words. Nothing about order beyond the last few words."""
    _pages, book = B.load_book(path)
    words = B.flat(book)
    n, count = len(words), Counter(words)
    spell = {w: signs(w) for w in count}
    lens = np.array([len(spell[w]) for w in words])
    out = {f"length {k}": float((lens == k).mean()) for k in range(1, 9)}
    out.update({"length mean": float(lens.mean()), "length sd": float(lens.std())})
    s = Counter(x for w, c in count.items() for x in spell[w] for _ in range(c))
    tot = sum(s.values())
    out.update({f"sign {x}": s[x] / tot for x in ("a", "o", "e", "y", "d", "l", "r", "s", "i", "n", "m", "q", "k", "t", "p", "ch",
                                                  "sh", "ckh", "cth")})
    once = sum(c == 1 for c in count.values())
    top = [c for _w, c in count.most_common(300)]
    out.update({"different words": len(count) / n, "seen once": once / len(count), "seen twice": sum(c == 2 for c in count.values()) / len(count),
                "seen 3 to 10": sum(3 <= c <= 10 for c in count.values()) / len(count),
                "top word": top[0] / n, "top 10": sum(top[:10]) / n, "top 50": sum(top[:50]) / n, "top 300": sum(top) / n})
    firsts = {k: len(set(words[:k])) / k for k in (1000, 5000, 15000)}
    out.update({f"different in first {k}": v for k, v in firsts.items()})
    seen, again = {}, Counter()
    for i, w in enumerate(words):
        if w in seen:
            gap = i - seen[w]
            again["next"] += gap == 1
            again["10"] += gap <= 10
            again["60"] += gap <= 60
            again["300"] += gap <= 300
        seen[w] = i
    out.update({f"used again within {k}": v / n for k, v in again.items()})
    return out


def _surface(d):
    return surface(d["path"])


def answers(which):
    home = B.ANSWERS if which == "sealed" else B.OUT / "training_answers"
    out = []
    for row in (home / "answers.jsonl").read_text(encoding="utf-8").splitlines():
        d = json.loads(row)
        out.append({k: d.get(k) for k in ("book", "kind", "level", "message", "bare words right", "plain letters right", "settings",
                                          "facts", "bare words", "text", "words like")} | {"path": str(B.OUT / which / f"{d['book']}.tsv")})
    return out


# ------------------------------------------------------------------------------------------------ two simple classifiers
def auc(score, y):
    order = np.argsort(score, kind="stable")
    rank = np.empty(len(score))
    rank[order] = np.arange(1, len(score) + 1)
    pos = y.sum()
    return float((rank[y == 1].sum() - pos * (pos + 1) / 2) / (pos * (len(y) - pos)))


def straight(X, y, Z, pull=3.0, w=None):
    """Logistic regression with a pull towards zero."""
    m, s = X.mean(0), X.std(0) + 1e-9
    X, Z = np.c_[np.ones(len(X)), (X - m) / s], np.c_[np.ones(len(Z)), (Z - m) / s]
    w = np.ones(len(y)) if w is None else w
    b, R = np.zeros(X.shape[1]), pull * np.eye(X.shape[1])
    R[0, 0] = 1e-6
    for _ in range(30):
        p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30)))
        H = (X * (w * np.maximum(p * (1 - p), 1e-6))[:, None]).T @ X + R
        b = b + np.linalg.solve(H, X.T @ (w * (y - p)) - R @ b)
    return Z @ b


def trees(X, y, Z, rng, n=120, depth=5):
    """A small random forest."""
    total = np.zeros(len(Z))

    def grow(idx, zi, d):
        if d == 0 or len(idx) < 8 or y[idx].min() == y[idx].max():
            total[zi] += y[idx].mean()
            return
        best = None
        for f in rng.choice(X.shape[1], max(2, int(X.shape[1] ** .5)), replace=False):
            v = np.sort(X[idx, f])
            for t in v[[len(v) // 4, len(v) // 2, 3 * len(v) // 4]]:
                L = X[idx, f] <= t
                if 3 <= L.sum() <= len(idx) - 3:
                    a, b = y[idx][L], y[idx][~L]
                    g = len(a) * a.mean() * (1 - a.mean()) + len(b) * b.mean() * (1 - b.mean())
                    if best is None or g < best[0]:
                        best = g, f, t
        if best is None:
            total[zi] += y[idx].mean()
            return
        _g, f, t = best
        grow(idx[X[idx, f] <= t], zi[Z[zi, f] <= t], d - 1)
        grow(idx[X[idx, f] > t], zi[Z[zi, f] > t], d - 1)
    for _ in range(n):
        grow(rng.integers(0, len(X), len(X)), np.arange(len(Z)), depth)
    return total / n


def held_out(X, y, folds=5, seed=36, repeats=3):
    """Every book is scored by programs that never saw it. Returns the two scores as 0.5 (chance) to 1 (perfect)."""
    got = {"straight line": [], "trees": []}
    for r in range(repeats):
        rng = np.random.default_rng(seed + r)
        part = np.empty(len(y), dtype=int)
        for c in (0, 1):
            i = np.flatnonzero(y == c)
            part[rng.permutation(i)] = np.arange(len(i)) % folds
        a, b = np.zeros(len(y)), np.zeros(len(y))
        for k in range(folds):
            tr, te = part != k, part == k
            wt = np.where(y[tr] == 1, 1 / max(y[tr].sum(), 1), 1 / max((1 - y[tr]).sum(), 1)) * tr.sum() / 2
            a[te] = straight(X[tr], y[tr], X[te], w=wt)
            b[te] = trees(X[tr], y[tr].astype(float), X[te], rng, n=60)
        got["straight line"].append(auc(a, y))
        got["trees"].append(auc(b, y))
    return {k: round(float(np.mean(v)), 3) for k, v in got.items()}


def tells(which="training", save="tells.json"):
    A = answers(which)
    with Pool(8) as pool:
        S = pool.map(_surface, A)
    names = list(S[0])
    X, y = np.array([[s.get(k, 0) for k in names] for s in S]), np.array([int(a["message"]) for a in A])
    kinds = np.array([a["kind"] for a in A])
    single = sorted(((round(auc(X[:, i], y), 3), names[i]) for i in range(len(names))), key=lambda t: -abs(t[0] - .5))
    out = {"what": "0.5 is chance, 1 is perfect. Scored on books the program was not trained on.", "set": which, "books": len(A),
           "all books": held_out(X, y), "strongest single counts": single[:12], "one kind against all no-message books": {},
           "one no-message writer against all message books": {}}
    for k in B.MESSAGE:
        i = (kinds == k) | (y == 0)
        out["one kind against all no-message books"][k] = held_out(X[i], y[i])
    like = np.array([str(a["words like"] or a["level"] if a["kind"].startswith("shortened") else a["words like"] or a["kind"]) for a in A])
    out["one kind against no-message books with the same kind of words"] = {}
    for k in ("word code", "list over lines", "many signs, copying clerk", "sign groups, spaces real", "sign groups, spaces ignored",
              "shortened", "syllables"):
        i = like == k
        out["one kind against no-message books with the same kind of words"][k] = held_out(X[i], y[i]) | {
            "books": [int((y[i] == 1).sum()), int((y[i] == 0).sum())]}
    for k in B.EMPTY:
        i = (kinds == k) | (y == 1)
        out["one no-message writer against all message books"][k] = held_out(X[i], 1 - y[i])
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / save).write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    by = defaultdict(list)
    for a, s in zip(A, S):
        by[a["kind"]].append(s)
    show = ("different words", "seen once", "length mean", "length sd", "top word", "top 50", "used again within next",
            "used again within 60", "used again within 300", "seen twice")
    print(f"{'kind':32}", *[f"{s[-12:]:>12}" for s in show])
    for k, v in by.items():
        print(f"{k:32}", *[f"{statistics.mean(s.get(x, 0) for s in v):12.4f}" for x in show])
    print(json.dumps(out, indent=1, ensure_ascii=False))


# ------------------------------------------------------------------------------------------------ closeness
PUBLISHED = {                              # figure: (manuscript, where it is published)
    "words (paragraphs)": ("32,284", "skribe table"), "different words": (7915, "skribe table"),
    "words seen once, % of different words": (71.3, "skribe table; RESULTS.md has 69"),
    "mean word length, signs": (4.80, "skribe table"), "spread of word length": (1.71, "skribe table"),
    "how hard the next letter is to guess (M1)": (2.11, "RESULTS.md"), "tie between neighbours (M3)": (.199, "RESULTS.md"),
    "tie over the line end, share of M3 (M4)": (-.07, "RESULTS.md"), "space rule (M5)": (.74, "RESULTS.md"),
    "endings of neighbours (M7)": (.014, "RESULTS.md"), "near copies of the last ten words (M10)": (.089, "RESULTS.md"),
    "same word twice running, %": (.90, "skribe table"), "a look-alike earlier on the page, %": (64.5, "skribe table"),
    "line avoids the first sign above (1 = no habit)": (.55, "HELDBACK-RESULT.md, claim 3"),
    "page spelling score": (21.1, "HELDBACK-RESULT.md, claim 4"),
    "sheet partners alike": (1.32, "HELDBACK-RESULT.md, H1a"), "pol opens paragraphs, over chance": (.062, "ROUND29-RESULT.md"),
    "line's last word ends in m, %": (15.9, "skribe table"), "line's first word starts d, s or y, %": (48.0, "skribe table"),
    "paragraph starts with a tall sign, %": (93.2, "skribe table")}


def close_one(a):
    import fakebooks_read as fr
    import heldback2_core as h2
    import heldback_run as h1
    import measures as ms
    from loader import glyphs
    pages, book = B.load_book(a["path"])
    words, count = B.flat(book), Counter(B.flat(book))
    rows = [(i, ws, None, x[2]) for i, (p, body) in enumerate(zip(pages, book)) for x, ws in zip(p["lines"], body)]
    t, rng = ms.Text(rows, signs=signs), np.random.default_rng(36)
    line = [t.shuffle_line(rng) for _ in range(5)]
    page = [t.shuffle_page(rng) for _ in range(20)]
    allw = [t.shuffle_all(rng) for _ in range(5)]
    m3 = t.raw_m3(t.word) - np.mean([t.raw_m3(t.shuffle_all(rng)) for _ in range(5)])
    lens = [len(signs(w)) for w in words]
    twin = tokens = 0
    for body in book:
        seen, near = set(), set()
        for w in (signs(w) for ws in body for w in ws):
            drops = {w[:i] + w[i + 1:] for i in range(len(w))}
            stars = {(i, w[:i] + w[i + 1:]) for i in range(len(w))}
            twin += bool(drops & seen or w in near or any(("*",) + (s,) in near for s in stars))
            tokens += 1
            seen.add(w)
            near |= drops | {("*",) + (s,) for s in stars}
    firsts = [ws[0] for body in book for ws in body]
    lasts = [ws[-1] for body in book for ws in body if len(ws) > 1]
    paras = [ws[0] for p, body in zip(pages, book) for x, ws in zip(p["lines"], body) if x[2]]
    P = fr.as_pages({(p["name"], x[0]): ws for p, body in zip(pages, book) for x, ws in zip(p["lines"], body)})
    fresh, ref = fr.split(P)
    table = h2.read_table(ROOT / "data/structure/bifolios.tsv")
    two = h2.run_all(fresh, ref, table, glyphs, 200, 20261229, tests=["H1a", "T7"])
    out = {"different words": len(count), "words seen once, % of different words": 100 * sum(c == 1 for c in count.values()) / len(count),
           "mean word length, signs": statistics.mean(lens), "spread of word length": statistics.pstdev(lens),
           "how hard the next letter is to guess (M1)": t.m1(), "tie between neighbours (M3)": m3,
           "tie over the line end, share of M3 (M4)": (t.raw_m4(t.word) - np.mean([t.raw_m4(x) for x in page])) / m3 if m3 > .005 else None,
           "space rule (M5)": t.m5(), "endings of neighbours (M7)": t.raw_m7(t.word) - np.mean([t.raw_m7(x) for x in line]),
           "near copies of the last ten words (M10)": t.raw_m10(t.word) - np.mean([t.raw_m10(x) for x in allw]),
           "same word twice running, %": 100 * sum(x == y for body in book for ws in body for x, y in zip(ws, ws[1:])) / len(words),
           "a look-alike earlier on the page, %": 100 * twin / tokens,
           "line avoids the first sign above (1 = no habit)": h1.stat_linestarts(fresh, 200, np.random.default_rng(1))["value"],
           "page spelling score": h1.stat_pagetail(fresh, 200, np.random.default_rng(1)).get("value"),
           "sheet partners alike": two["H1a"]["effect"], "pol opens paragraphs, over chance": two["T7"].get("effect", 0),
           "line's last word ends in m, %": 100 * sum(w[-1] == "m" for w in lasts) / len(lasts),
           "line's first word starts d, s or y, %": 100 * sum(w[0] in "dy" or signs(w)[0] == "s" for w in firsts) / len(firsts),
           "paragraph starts with a tall sign, %": 100 * sum(w[0] in "ktpf" for w in paras) / len(paras)}
    return {k: None if v is None else round(float(v), 4) for k, v in out.items()}


def closeness(which="training", per=6, save="closeness.json"):
    by = defaultdict(list)
    for a in answers(which):
        by[a["kind"]].append(a)
    todo = [a for v in by.values() for a in v[::max(1, len(v) // int(per))][:int(per)]]
    with Pool(8) as pool:
        got = pool.map(close_one, todo)
    rows, table = defaultdict(list), {}
    for a, g in zip(todo, got):
        rows[a["kind"]].append(g)
        rows["message" if a["message"] else "no message"].append(g)
    for name, (real, where) in PUBLISHED.items():
        if name in got[0]:
            line = {"manuscript (published)": real, "where": where}
            for k, v in rows.items():
                x = [g[name] for g in v if g[name] is not None]
                line[k] = [round(statistics.median(x), 3), round(min(x), 3), round(max(x), 3)] if x else None
            table[name] = line
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / save).write_text(json.dumps({"what": "middle, lowest and highest of the books looked at", "set": which,
                                            "books": len(todo), "table": table}, indent=1), encoding="utf-8", newline="\n")
    for name, line in table.items():
        print(f"{name:50} real {line['manuscript (published)']!s:>7} | message {line['message']} | none {line['no message']}")
    for name in table:
        print(name, {k: v[0] for k, v in table[name].items() if isinstance(v, list)})


# ------------------------------------------------------------------------------------------------ fingerprints
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fingerprints():
    books = {p.name: sha(p) for p in sorted((B.OUT / "sealed").glob("*.tsv"))}
    train = {p.name: sha(p) for p in sorted((B.OUT / "training").glob("*.tsv"))}
    out = {"what": "SHA-256 fingerprints of Round 36. The sealed answers may be opened only after the finder's own answers are fixed.",
           "sealed answer file": sha(B.ANSWERS / "answers.jsonl"), "secret number file": sha(B.ANSWERS / "secret.txt"),
           "programs": {f"src/{n}": sha(ROOT / "src" / n) for n in ("round36_books.py", "round36_dress.py", "round36_check.py")},
           "sealed books": books, "training books": train}
    (B.OUT / "fingerprints.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
    print(len(books), "sealed books,", len(train), "training books")


def reading(which="training"):
    """How well each kind reads back. For the sealed set this prints one line for the whole set, nothing by kind."""
    A = [a for a in answers(which)]
    if which == "sealed":
        r = [a["plain letters right"] for a in A if a["message"]]
        print("sealed: lowest", min(r), "middle", statistics.median(r), "books under 0.99:", sum(x < .99 for x in r))
        return
    by = defaultdict(lambda: [])
    for a in A:
        by[a["kind"], a["level"] if isinstance(a["level"], (str, float)) else a["level"][0] if a["kind"] == "far-run copier" else ""].append(a)
    for k, v in by.items():
        r = [a["plain letters right"] for a in v if a["message"]]
        print(f"{k[0]:32}{k[1]!s:12} books {len(v):3} bare words right, lowest {min(a['bare words right'] for a in v):.4f}",
              f"plain letters right: lowest {min(r):.4f} middle {statistics.median(r):.4f}" if r else "")


# ------------------------------------------------------------------------------------------------ the second reading
def read_from_files(which, d):
    """Reads one book with nothing but the book file and its line in the answer file. Returns (kind, share of plain letters
    right, does the plain text stand in the old book it is said to come from)."""
    import round36_dress as D
    pages, book = B.load_book(B.OUT / which / f"{d['book']}.tsv")
    got, shown = D.undress(pages, book, [signs(w) for w in d["word list"]])
    got, key, s = B.flat(got), d["key"], d["settings"]
    kind, text = d["kind"], "".join(B.book_words(d["text"]))
    lists = {**key.get("words", {}), **key.get("parts of words", {})}
    name = "".join
    if kind == "spelling choice":
        page_of = [i for i, p in enumerate(book) for ws in p for _ in ws]
        tall = [i for i, g in enumerate(got) if g and ("k" in g or "ckh" in g)][::key["every"]]
        bits = name(str((B.flat(shown)[i] or 0) ^ d["favourites"][page_of[i]]) for i in tall)
        back = {b: c for c, b in key["letters"].items()}
        n = len(next(iter(back)))
        out = name(back.get(bits[i:i + n], "?") for i in range(0, len(d["plain"]) * n, n))
    elif "place" in s:
        out = name((key.get("letters") or lists).get(name(got[i]), "?") for i in B.set_places(pages, s["place"]))
    elif "fronts" in key:
        out = ""
        for g in D.single_words(got):
            cut = B.cut_form(g)
            out += key["alone"].get(name(g), "?") if cut is None else \
                key["fronts"].get(name(cut[0]), "?") + key["backs"].get(name(cut[1]), "?")
        out = out.replace("|", " ")
        if kind == "shortened or syllables":
            words, old = d["plain"].split(" "), [w if len(w) < 2 else w[0] + w[-1] for w in B.book_words(d["text"])]
            return kind, B.share_right(d["plain"].replace(" ", ""), out), " " + " ".join(words) + " " in " " + " ".join(old) + " "
        out, d["plain"] = out.replace(" ", ""), d["plain"].replace(" ", "")
    else:
        if "order" in s:
            got = [got[i] for i in B.reading_order(pages, s["order"])]
        out = name(lists.get(name(g), "" if "filler" in s else "?") for g in D.single_words(got))
    return kind, B.share_right(d["plain"], out), kind == "list over lines" or d["plain"] in text


def _again(job):
    return read_from_files(*job)


def second_reading(which="training"):
    home = B.ANSWERS if which == "sealed" else B.OUT / "training_answers"
    D = [json.loads(r) for r in (home / "answers.jsonl").read_text(encoding="utf-8").splitlines()]
    with Pool(12) as pool:
        got = pool.map(_again, [(which, d) for d in D if d["message"]])
    bad = [g for g in got if g[1] < .999 or not g[2]]
    print(which, len(got), "books read from the files alone. Lowest share of letters right:", round(min(g[1] for g in got), 5),
          "| plain text found in its old book:", sum(g[2] for g in got), "| not perfect:", len(bad))
    if which == "training":
        print(Counter(g[0] for g in bad))


def carry_over():
    """The simple program taught on the training set and scored on the sealed set. Prints one figure for the whole set."""
    A, Z = answers("training"), answers("sealed")
    with Pool(12) as pool:
        S = pool.map(_surface, A + Z)
    names = [*S[0]]
    X = np.array([[s.get(k, 0) for k in names] for s in S])
    y, z = (np.array([int(a["message"]) for a in P]) for P in (A, Z))
    out = {"straight line": round(auc(straight(X[:len(A)], y, X[len(A):]), z), 3),
           "trees": round(auc(trees(X[:len(A)], y.astype(float), X[len(A):], np.random.default_rng(36)), z), 3)}
    (RESULTS / "tells_carry_over.json").write_text(json.dumps(out), encoding="utf-8", newline="\n")
    print("taught on training, scored on sealed:", out)
