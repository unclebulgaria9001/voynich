"""Round 46: how a made-up book does on the PUBLISHED habits. Works on made-up books only; opens no text itself.

    python -X utf8 -I src/round46_habits.py quick 3        # books 1 to 3, the fast habits
    python -X utf8 -I src/round46_habits.py full 1001 1010 out.jsonl     # every habit, one book a line, carries on after a stop

TARGETS: name -> (published value, page it is published on, tolerance, "rule" or "free").
"rule": a rule of the method makes it directly. "free": nothing in the method names it; it was only looked at while tuning.
"open" habits are counted on the pages that were open when the figure was published (the 21 leaves of the held-back runs left out).
"""
import json
import math
import random
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import fakebooks_read as fr  # noqa: E402
import heldback2_core as h2  # noqa: E402
import heldback_run as h1  # noqa: E402
import measures as ms  # noqa: E402
import round30_core as r30  # noqa: E402
import round46_make as mk  # noqa: E402
from loader import glyphs  # noqa: E402

ROOT = mk.ROOT
TARGETS = {
    # letters and words
    "letters easy to guess, A (M1)": (2.17, "RESULTS.md, step 3", .15, "free"),
    "letters easy to guess, B (M1)": (2.00, "RESULTS.md, step 3", .15, "free"),
    "letters easy to guess, both (M1)": (2.11, "RESULTS.md, step 3", .15, "free"),
    "mean word length": (4.80, "ROUND36-BOOKS.md", .30, "free"),
    "spread of word length": (1.71, "ROUND36-BOOKS.md", .25, "free"),
    "different words": (7915, "ROUND36-BOOKS.md", 900, "free"),
    "words seen once, share of different words": (.70, "RESULTS.md, step 3 and ROUND36-BOOKS.md", .04, "free"),
    "different words, A, open pages (8,227 words)": (2690, "CURRIER-A.md, section 2", 350, "free"),
    "different words, B, open pages (18,714 words)": (4150, "CURRIER-A.md, section 2", 550, "free"),
    "different words in a page's first 80, A": (66.7, "CURRIER-A.md, section 2", 3, "free"),
    "different words in a page's first 80, B": (65.3, "CURRIER-A.md, section 2", 3, "free"),
    # neighbours
    "neighbour link, A (M3)": (.133, "RESULTS.md, step 3", .05, "rule"),
    "neighbour link, B (M3)": (.253, "RESULTS.md, step 3", .06, "rule"),
    "neighbour link over a line end, share (M4)": (-.07, "RESULTS.md, step 3", .15, "free"),
    "space rule (M5)": (.74, "RESULTS.md, step 3", .08, "free"),
    "split words (M6)": (.172, "RESULTS.md, step 3", .06, "free"),
    "endings of neighbours (M7)": (.014, "RESULTS.md, step 3", .012, "free"),
    "word order (M2)": (.007, "RESULTS.md, step 3", .012, "free"),
    "word pairs that come back (M9)": (.078, "RESULTS.md, step 3", .05, "free"),
    "far word pairs, score": (7.8, "ROUND30-RESULT.md", 3.0, "free"),
    "far word pairs, harder score": (3.8, "ROUND30-RESULT.md", 2.0, "free"),
    "same word twice running, A, per 1,000": (7.9, "CURRIER-A.md, section 2", 3, "rule"),
    "same word twice running, B, per 1,000": (9.9, "CURRIER-A.md, section 2", 3, "rule"),
    # near copies
    "near copies of the last ten words (M10)": (.089, "RESULTS.md, step 3", .025, "free"),
    "near copies of the last ten words, A": (.074, "RESULTS.md, step 3", .025, "free"),
    "near copies of the last ten words, B": (.066, "RESULTS.md, step 3", .025, "free"),
    "look-alike earlier on the page, %": (64.5, "ROUND36-BOOKS.md", 5, "free"),
    "near-twin in 3 lines above, A": (.412, "NEARCOPY.md", .06, "free"),
    "near-twin in 3 lines above, B": (.473, "NEARCOPY.md", .06, "free"),
    "the same against a page shuffle, A": (1.01, "NEARCOPY.md", .03, "free"),
    "the same against a page shuffle, B": (1.04, "NEARCOPY.md", .03, "free"),
    "once-only word with commoner twin on its page, A": (.27, "CURRIER-A.md, section 1", .07, "free"),
    "the same on another page, A": (.15, "CURRIER-A.md, section 1", .06, "free"),
    "once-only word with commoner twin on its page, B": (.34, "CURRIER-A.md, section 1", .07, "free"),
    "the same on another page, B": (.22, "CURRIER-A.md, section 1", .06, "free"),
    "the commoner twin comes first, over a deal, A": (-.027, "CURRIER-A.md, section 1", .06, "free"),
    "the commoner twin comes first, over a deal, B": (.009, "CURRIER-A.md, section 1", .06, "free"),
    # lines, pages, sheets
    "line avoids the first sign above, 21 leaves": (.55, "ROUND34-RESULT.md", .15, "rule"),
    "page spelling score, 21 leaves": (21.1, "ROUND34-RESULT.md", 6, "rule"),
    "the two leaves of a sheet alike": (1.32, "ROUND34-RESULT.md", .6, "rule"),
    "line starts with d, s or y, %": (48.0, "ROUND36-BOOKS.md", 6, "rule"),
    "line ends in m, %": (15.9, "ROUND36-BOOKS.md", 4, "rule"),
    "m words that end their line, A": (.46, "CURRIER-A.md, section 4", .12, "rule"),
    "m words that end their line, B": (.81, "CURRIER-A.md, section 4", .12, "rule"),
    "paragraph starts with a tall sign, %": (93.2, "ROUND36-BOOKS.md", 5, "rule"),
    "pol opens paragraphs, over chance": (.062, "ROUND34-RESULT.md", .03, "rule"),
    "p and f signs a word, first lines, B": (.17, "SWAP.md", .06, "rule"),
    "p and f signs a word, first lines, A": (.20, "SWAP.md", .06, "rule"),
    "p and f signs a word, other lines": (.01, "SWAP.md", .015, "free"),
    "sh leans left, B (r)": (-.15, "PLACE.md", .05, "rule"),
    "t leans right, B (r)": (.13, "PLACE.md", .05, "rule"),
    # labels, rings, late plant pages, paragraph ends
    "labels open with o, over chance": (.106, "ROUND34-RESULT.md", .055, "rule"),
    "labels avoid q, under chance": (.067, "ROUND34-RESULT.md", .035, "rule"),
    "label words are rare": (.462, "ROUND34-RESULT.md", .24, "rule"),
    "ring text opens with o, over chance": (.103, "ROUND34-RESULT.md", .055, "rule"),
    "late plant pages lean to recipe pages": (.451, "ROUND34-RESULT.md", .226, "free"),
    "one-word last lines, below chance": (.847, "ROUND34-RESULT.md", .2, "page shape"),
}


def text_of(rows):
    return ms.Text(rows, signs=glyphs)


def paras(pages):
    return [(p, [l for l in p.lines if l.kind[0] == "P" and l.words]) for p in pages]


def as_rows(pages, lang=None):
    return [(i, l.words, None, l.starts_paragraph) for i, (p, ls) in enumerate(paras(pages)) if lang is None or p.language == lang for l in ls]


def near_index(vocab):
    """word -> the words of the vocab one sign away."""
    spell = {w: tuple(glyphs(w)) for w in vocab}
    back, groups, near = {g: w for w, g in spell.items()}, defaultdict(list), defaultdict(set)
    for w, g in spell.items():
        for i in range(len(g)):
            cut = g[:i] + g[i + 1:]
            groups[i, cut].append(w)
            if cut in back and back[cut] != w:
                near[w].add(back[cut])
                near[back[cut]].add(w)
    for ws in groups.values():
        for w in ws:
            near[w].update(x for x in ws if x != w)
    return near


def twins_above(pages, lang, near, rng, shuffles=20):
    def share(lines):
        hit = n = 0
        for i, ws in enumerate(lines):
            up = {w for l in lines[max(0, i - 3):i] for w in l}
            if up:
                for w in ws:
                    if len(glyphs(w)) > 1:
                        n += 1
                        hit += not near[w].isdisjoint(up)
        return hit, n
    seen, tot, null = 0, 0, 0.0
    for p, ls in paras(pages):
        if p.language != lang or not ls:
            continue
        lines = [l.words for l in ls]
        h, n = share(lines)
        seen, tot = seen + h, tot + n
        flat = [w for l in lines for w in l]
        for _ in range(shuffles):
            rng.shuffle(flat)
            it = iter(flat)
            null += share([[next(it) for _ in l] for l in lines])[0] / shuffles
    return seen / tot, seen / null


def once_only(pages, lang, near, rng):
    """src/a_once_run.py: words used once and their commoner one-sign twins on the page."""
    ps = [[w for l in ls for w in l.words] for p, ls in paras(pages) if p.language == lang]
    ps = [p for p in ps if len(p) >= 30]
    freq = Counter(w for p in ps for w in p)
    vocab = [{w for w in set(p) if freq[w] >= 2} for p in ps]
    once = has = other = before = null = 0
    for k, p in enumerate(ps):
        for i, w in enumerate(p):
            if freq[w] != 1 or len(w) < 3:
                continue
            once += 1
            other += sum(not near[w].isdisjoint(vocab[rng.choice([j for j in range(len(ps)) if j != k])]) for _ in range(5)) / 5
            ns = near[w] & vocab[k]
            if ns:
                has += 1
                before += min(p.index(x) for x in ns) < i
                m = sum(x in ns for x in p)                          # dealt at random, one of the m uses comes before it m times in m + 1
                null += m / (m + 1)
    return has / once, other / once, (before - null) / has


def far_pairs(pages, shuffles=100):
    ps = [(p, [w for l in ls for w in l.words]) for p, ls in paras(pages)]
    ps = [(p, ws) for p, ws in ps if ws]
    got = r30.score([ws for _p, ws in ps], [f"{p.quire}.{p.bifolio}" for p, _ in ps], shuffles)
    return got["score"], got["harder score"]


def habits(book, full=True, seed=46, light=False):
    """book: {(page, line number): words}, with labels and rings or without."""
    pages = fr.as_pages(book)
    for p in pages:
        p.language = p.language or "A"
    fresh, open_ = fr.split(pages)
    rng, nrng = random.Random(seed), np.random.default_rng(seed)
    out = {}
    T = {k: text_of(as_rows(pages if k == "all" else open_, None if k in ("both", "all") else k)) for k in ("A", "B", "both", "all")}
    lens = np.array([len(s) for s in T["all"].spell])
    f = T["all"].freq
    mean = float((lens * f).sum() / f.sum())
    out["mean word length"], out["spread of word length"] = mean, math.sqrt(float((lens ** 2 * f).sum() / f.sum()) - mean ** 2)
    out["different words"], out["words seen once, share of different words"] = len(T["all"].vocab), T["all"].m8()
    for s, n in (("A", "8,227"), ("B", "18,714")):
        out[f"different words, {s}, open pages ({n} words)"] = len(set(T[s].word[:int(n.replace(",", ""))].tolist()))
        firsts = [len(set(ws[:80])) for ws in ([w for l in ls for w in l.words] for p, ls in paras(open_) if p.language == s) if len(ws) >= 80]
        out[f"different words in a page's first 80, {s}"] = float(np.mean(firsts))
    for k in ("A", "B", "both"):
        t, name = T[k], {"A": ", A", "B": ", B", "both": ""}[k]
        out[f"letters easy to guess, {k} (M1)"] = t.m1()
        m3 = t.raw_m3(t.word) - np.mean([t.raw_m3(t.shuffle_line(nrng)) for _ in range(10)])
        if k != "both":
            out[f"neighbour link{name} (M3)"] = m3
            at = np.flatnonzero(t.link)
            out[f"same word twice running{name}, per 1,000"] = 1000 * float((t.word[at] == t.word[at + 1]).mean())
        else:
            out["neighbour link over a line end, share (M4)"] = (t.raw_m4(t.word) - np.mean([t.raw_m4(t.shuffle_page(nrng)) for _ in range(20)])) / m3
            out["space rule (M5)"] = t.m5()
            out["split words (M6)"] = t.raw_m6(t.word) - np.mean([t.raw_m6(t.shuffle_page(nrng)) for _ in range(5)])
            out["endings of neighbours (M7)"] = t.raw_m7(t.word) - np.mean([t.raw_m7(t.shuffle_line(nrng)) for _ in range(10)])
            out["word order (M2)"] = t.raw_m2(t.word) - np.mean([t.raw_m2(t.shuffle_line(nrng)) for _ in range(10)])
        m10 = t.raw_m10(t.word) - np.mean([t.raw_m10(t.shuffle_all(nrng)) for _ in range(3)])
        out["near copies of the last ten words (M10)" if k == "both" else f"near copies of the last ten words{name}"] = m10
    near = near_index(T["all"].vocab)
    hit = n = 0
    for p, ls in paras(pages):
        before = set()
        for w in (w for l in ls for w in l.words):
            hit, n = hit + (w in before or not near[w].isdisjoint(before)), n + 1
            before.add(w)
    out["look-alike earlier on the page, %"] = 100 * hit / n
    for s in "AB":
        out[f"near-twin in 3 lines above, {s}"], out[f"the same against a page shuffle, {s}"] = twins_above(open_, s, near, rng, 5 if light else 20)
        a, b, c = once_only(open_, s, near, rng)
        out[f"once-only word with commoner twin on its page, {s}"], out[f"the same on another page, {s}"] = a, b
        out[f"the commoner twin comes first, over a deal, {s}"] = c
    # lines
    lines = [(p.language, l) for p, ls in paras(pages) for l in ls]
    out["line starts with d, s or y, %"] = 100 * np.mean([glyphs(l.words[0])[0] in ("d", "s", "y", "sh") for _s, l in lines])
    out["line ends in m, %"] = 100 * np.mean([l.words[-1][-1] == "m" for _s, l in lines if len(l.words) > 1])
    out["paragraph starts with a tall sign, %"] = 100 * np.mean([l.words[0][0] in "ktpf" for _s, l in lines if l.starts_paragraph])
    for s in "AB":
        m = [i + 1 == len(l.words) for x, l in lines if x == s for i, w in enumerate(l.words) if w[-1] == "m"]
        out[f"m words that end their line, {s}"] = float(np.mean(m or [0]))
        ws = [w for x, l in lines if x == s and l.starts_paragraph for w in l.words[1:]]
        out[f"p and f signs a word, first lines, {s}"] = sum(w.count("p") + w.count("f") for w in ws) / len(ws)
    ws = [w for _s, l in lines if not l.starts_paragraph for w in l.words[1:]]
    out["p and f signs a word, other lines"] = sum(w.count("p") + w.count("f") for w in ws) / len(ws)
    for name, sw in (("sh leans left, B (r)", "ch / sh"), ("t leans right, B (r)", "k / t")):
        got = h1.place_r(h1.place_tokens(open_, "B", h1.SWITCHES[sw]), 2, nrng)
        out[name] = got[0] if got else None
    n_shuf = 300
    out["line avoids the first sign above, 21 leaves"] = h1.stat_linestarts(fresh, n_shuf, np.random.default_rng(1)).get("value")
    out["page spelling score, 21 leaves"] = h1.stat_pagetail(fresh, n_shuf, np.random.default_rng(1)).get("value")
    if full:
        table = h2.read_table(ROOT / "data/structure/bifolios.tsv")
        labels = any(l.kind[0] == "L" for p in pages for l in p.lines)
        tests = ["H1a", "T7", "T8"] + (["T2", "T3", "T4", "T5"] if labels else [])
        got = h2.run_all(fresh, open_, table, glyphs, 200, 20261229, tests=tests)
        for t, name in (("H1a", "the two leaves of a sheet alike"), ("T7", "pol opens paragraphs, over chance"), ("T8", "late plant pages lean to recipe pages"),
                        ("T2", "labels open with o, over chance"), ("T3", "labels avoid q, under chance"), ("T4", "label words are rare"),
                        ("T5", "ring text opens with o, over chance")):
            if t in got:
                out[name] = got[t].get("effect")
        import round34_core as r34
        out["one-word last lines, below chance"] = r34.ends(pages, 100)["size"] if not light else None
        t = T["both"]
        out["word pairs that come back (M9)"] = t.m9(nrng, 10 if light else 30)
        out["far word pairs, score"], out["far word pairs, harder score"] = far_pairs(pages, 25 if light else 100)
    return {k: None if v is None else round(float(v), 4) for k, v in out.items()}


def show(got):
    """got: a list of habit tables. Prints the target, the mean and the range, and which are missed."""
    miss = []
    for name, (want, _where, tol, kind) in TARGETS.items():
        x = [g[name] for g in got if g.get(name) is not None]
        if not x:
            continue
        mid = float(np.median(x))
        ok = abs(mid - want) <= tol
        miss += [] if ok else [name]
        print(f"{'  ' if ok else 'X '}{name:55}{want:>9} | {mid:9.3f}  ({min(x):.3f} to {max(x):.3f}) {kind}")
    print("missed:", len(miss), "of", sum(any(g.get(n) is not None for g in got) for n in TARGETS))
    return miss


if __name__ == "__main__":
    if sys.argv[1] == "quick":
        show([habits(mk.write(s), full=False) for s in range(1, int(sys.argv[2]) + 1)])
    elif sys.argv[1] == "table":
        show([json.loads(r) for r in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines()])
    else:
        a, b, path = int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
        done = {json.loads(r)["book"] for r in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
        for s in range(a, b + 1):
            if s not in done:
                got = {"book": s, **habits(mk.write(s))}
                with path.open("a", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps(got) + "\n")
                print(s, flush=True)
