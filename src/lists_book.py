"""Follow-up: could the text be a list? Part 1, direct checks on the book (first half of the open leaves only).

    python -I src/lists_book.py

Only the FIRST ("explore") half of the open leaves is used. The second half is never loaded and no check log is
written. The held-back leaves are never loaded (ideas_common.load_half uses loader.load()).

Four checks, on Currier A and Currier B apart (paragraph lines only), and the same checks on control texts
whose answer we know: the list texts in their own lines (one entry a line), the same poured into the book's
line lengths, and a prose book poured into the book's line lengths.

 a. Sorted? Consecutive lines on a page: do their first words share a first sign more than when the lines of
    each page are shuffled? Do first signs rise along the page under (1) the order of first-sign frequency,
    (2) the EVA alphabet, (3) the best order that can be found for the data (searched again on every shuffle,
    so the search's own lift is in the null)?
 b. Unique, as headwords? Share of line-first words that come back as line-first elsewhere, against a
    within-line shuffle (which keeps every word's count); also the same for 2nd, 3rd and last place, and
    the share of line-first words seen only once in the whole text.
 c. Fixed shape? Spread of line lengths; for every common word, the share of its uses that fall in one place
    (first, second, inner, second-to-last, last) against what a within-line shuffle gives; the largest such
    lock is compared with the largest lock found in shuffled texts.
 d. Headings? Paragraph-first words: how often the word is seen anywhere else, against words at other places
    with the same first sign and the same length; and how often the word with its first sign taken off is.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np

import controls as c
import ideas_common as ic
from lists_make import list_entries
from loader import ROOT, glyphs
from make_compare_texts import read

OUT = ROOT / "results/lists_book_explore.json"
SHUFFLES_A, SHUFFLES = 1000, 200
MIN_USES = 30
PLACES = ["first", "second", "inner", "second-to-last", "last"]


# ---------- texts: pages -> lines, a line = (words, starts_paragraph) ----------

def book_text(pages, language):
    out = []
    for p in ic.book_pages(pages, language):
        lines = [(list(l.words), bool(l.starts_paragraph)) for l in p.lines if l.kind[0] == "P" and l.words]
        if lines:
            out.append(lines)
    return out


def own_lines(entries, shape):
    """One entry a line; pages hold as many lines as the book's pages do."""
    out, it = [], iter(entries)
    for page in shape:
        lines = []
        for _ in page:
            e = next(it, None)
            if e is None:
                return out + ([lines] if lines else [])
            lines.append((list(e), False))
        out.append(lines)
    return out


def poured(words, shape):
    return [[(line, False) for line in page] for page in c.pour(words, shape)]


# ---------- a. sorted ----------

def first_signs(text, signs):
    return [[signs(ws[0])[0] for ws, _ in page] for page in text]


def same_rate(fs):
    pairs = [(a, b) for page in fs for a, b in zip(page, page[1:])]
    return np.mean([a == b for a, b in pairs]) if pairs else float("nan")


def trend(fs, rank):
    up = down = 0
    for page in fs:
        for a, b in zip(page, page[1:]):
            ra, rb = rank.get(a, -1), rank.get(b, -1)
            up += rb > ra
            down += rb < ra
    return (up - down) / (up + down) if up + down else float("nan")


def best_order(fs):
    """Search an order of first signs that makes them rise along the page as much as possible."""
    signs = sorted({s for page in fs for s in page})
    idx = {s: i for i, s in enumerate(signs)}
    n = len(signs)
    C = np.zeros((n, n))
    for page in fs:
        for a, b in zip(page, page[1:]):
            if a != b:
                C[idx[a], idx[b]] += 1
    total = C.sum()
    if total == 0:
        return float("nan"), signs
    net = C - C.T
    order = list(np.argsort(-(C.sum(1) - C.sum(0))))     # start: signs that go out more than they come in

    def score(o):
        pos = np.empty(n, dtype=int)
        pos[o] = np.arange(n)
        return net[np.ix_(o, o)][np.triu_indices(n, 1)].sum(), pos

    best, _ = score(order)
    improved = True
    while improved:
        improved = False
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                o = order[:]
                x = o.pop(i)
                o.insert(j, x)
                s, _ = score(o)
                if s > best + 1e-9:
                    best, order, improved = s, o, True
    return best / total, [signs[k] for k in order]


def shuffle_pages(fs, rng):
    return [list(rng.permutation(page)) for page in fs]


def test_sorted(text, signs, seed):
    rng = np.random.default_rng(seed)
    fs = first_signs(text, signs)
    allf = [s for page in fs for s in page]
    vals, counts = np.unique(allf, return_counts=True)
    freq_rank = {s: r for r, s in enumerate(vals[np.argsort(-counts)])}
    alpha_rank = {s: r for r, s in enumerate(sorted(vals))}
    obs = {"same first sign": same_rate(fs), "rise, frequency order": trend(fs, freq_rank),
           "rise, alphabet order": trend(fs, alpha_rank)}
    b, order = best_order(fs)
    obs["rise, best order found"] = b
    null = {k: [] for k in obs}
    for i in range(SHUFFLES_A):
        sh = shuffle_pages(fs, rng)
        null["same first sign"].append(same_rate(sh))
        null["rise, frequency order"].append(trend(sh, freq_rank))
        null["rise, alphabet order"].append(trend(sh, alpha_rank))
        if i < SHUFFLES:
            null["rise, best order found"].append(best_order(sh)[0])
    out = {"line pairs": sum(max(0, len(p) - 1) for p in fs), "best order": " ".join(order[:12])}
    for k, v in obs.items():
        nv = np.array(null[k], dtype=float)
        out[k] = {"seen": float(v), "shuffle mean": float(nv.mean()), "shuffle sd": float(nv.std()),
                  "ratio": float(v / nv.mean()) if nv.mean() else float("nan"),
                  "p two-sided": float(min(1.0, 2 * min(((nv >= v).sum() + 1) / (len(nv) + 1),
                                                       ((nv <= v).sum() + 1) / (len(nv) + 1))))}
    return out


# ---------- b. unique ----------

def slot_word(ws, slot):
    if slot == "first":
        return ws[0]
    if slot == "second":
        return ws[1] if len(ws) >= 4 else None
    if slot == "third":
        return ws[2] if len(ws) >= 4 else None
    if slot == "last":
        return ws[-1] if len(ws) >= 4 else None


def repeat_share(lines, slot):
    words = [slot_word(ws, slot) for ws in lines]
    words = [w for w in words if w is not None]
    vals, counts = np.unique(words, return_counts=True)
    cnt = dict(zip(vals, counts))
    return float(np.mean([cnt[w] > 1 for w in words])) if words else float("nan")


def hapax_first(lines, total):
    return float(np.mean([total[ws[0]] == 1 for ws in lines]))


def test_unique(text, seed):
    rng = np.random.default_rng(seed)
    lines = [ws for page in text for ws, _ in page]
    total = {}
    for ws in lines:
        for w in ws:
            total[w] = total.get(w, 0) + 1
    out = {}
    for slot in ("first", "second", "third", "last"):
        seen = repeat_share(lines, slot)
        null = [repeat_share([list(rng.permutation(ws)) for ws in lines], slot) for _ in range(SHUFFLES)]
        out[f"comes back in the same place: {slot}"] = summary(seen, null)
    seen = hapax_first(lines, total)
    out["line-first words seen once in the whole text"] = summary(
        seen, [hapax_first([list(rng.permutation(ws)) for ws in lines], total) for _ in range(SHUFFLES)])
    return out


def summary(seen, null):
    nv = np.array(null, dtype=float)
    return {"seen": float(seen), "shuffle mean": float(nv.mean()), "shuffle sd": float(nv.std()),
            "ratio": float(seen / nv.mean()) if nv.mean() else float("nan"),
            "p two-sided": float(min(1.0, 2 * min(((nv >= seen).sum() + 1) / (len(nv) + 1),
                                                 ((nv <= seen).sum() + 1) / (len(nv) + 1))))}


# ---------- c. shape ----------

def place_of(i, n):
    if i == 0:
        return 0
    if i == n - 1:
        return 4
    if i == 1:
        return 1
    if i == n - 2:
        return 3
    return 2


def slots_in(n):
    k = np.zeros(5)
    for i in range(n):
        k[place_of(i, n)] += 1
    return k


def locks(lines):
    """For each word used MIN_USES times or more (lines of 4 words or more): its uses by place, and the uses
    expected there if it stood anywhere in its line."""
    seen, expect = {}, {}
    for ws in lines:
        n = len(ws)
        if n < 4:
            continue
        e = slots_in(n) / n
        for i, w in enumerate(ws):
            seen.setdefault(w, np.zeros(5))[place_of(i, n)] += 1
            expect[w] = expect.get(w, 0) + e
    out = {}
    for w, s in seen.items():
        if s.sum() >= MIN_USES:
            share, exp = s / s.sum(), expect[w] / s.sum()
            k = int(np.argmax(share / exp))
            out[w] = (k, float(share[k]), float(exp[k]), float(share[k] / exp[k]), int(s.sum()))
    return out


def test_shape(text, seed):
    rng = np.random.default_rng(seed)
    lines = [ws for page in text for ws, _ in page]
    lengths = np.array([len(ws) for ws in lines])
    lk = locks(lines)
    top = sorted(lk.items(), key=lambda x: -x[1][3])[:10]
    top_share = sorted(lk.items(), key=lambda x: -x[1][1] * (x[1][0] in (0, 1, 3, 4)))[:5]
    max_null, n_over = [], []
    nulls = []
    for _ in range(SHUFFLES):
        sh = locks([list(rng.permutation(ws)) for ws in lines])
        nulls.append(sh)
        max_null.append(max(v[3] for v in sh.values()) if sh else float("nan"))
    cut = float(np.nanpercentile(max_null, 95))
    over = [w for w, v in lk.items() if v[3] > cut]
    return {"lines": int(len(lines)), "words a line, mean": float(lengths.mean()),
            "words a line, spread (sd/mean)": float(lengths.std() / lengths.mean()),
            "common words tested": len(lk),
            "largest lock in shuffles, 95th percentile": cut,
            "words more locked than that": len(over),
            "most locked words": [{"word": w, "place": PLACES[v[0]], "share there": v[1], "expected share": v[2],
                                   "lock": v[3], "uses": v[4]} for w, v in top],
            "highest share in one edge place": [{"word": w, "place": PLACES[v[0]], "share there": v[1],
                                                 "expected share": v[2], "uses": v[4]} for w, v in top_share]}


# ---------- d. paragraph-first words ----------

def test_headings(text, signs, seed):
    rng = np.random.default_rng(seed)
    toks = []                          # (word, is paragraph-first)
    for page in text:
        for ws, para in page:
            for i, w in enumerate(ws):
                toks.append((w, para and i == 0))
    count = {}
    for w, _ in toks:
        count[w] = count.get(w, 0) + 1
    heads = [w for w, h in toks if h]
    others = [w for w, h in toks if not h]
    pool = {}
    for w in others:
        g = signs(w)
        pool.setdefault((g[0], len(g)), []).append(w)
    seen_else = np.mean([count[w] > 1 for w in heads])
    head_counts = {}
    for w in heads:
        head_counts[w] = head_counts.get(w, 0) + 1
    reused_as_head = np.mean([head_counts[w] > 1 for w in heads])
    rest_words = set(count)
    rest_seen = np.mean([("".join(signs(w)[1:]) in rest_words) for w in heads])
    matched, matched_rest = [], []
    for _ in range(SHUFFLES):
        pick = []
        for w in heads:
            g = signs(w)
            cands = pool.get((g[0], len(g)))
            if cands:
                pick.append(cands[rng.integers(len(cands))])
        matched.append(np.mean([count[w] > 1 for w in pick]))
        matched_rest.append(np.mean([("".join(signs(w)[1:]) in rest_words) for w in pick]))
    return {"paragraph-first words": len(heads),
            "seen anywhere else": summary(seen_else, matched),
            "first sign taken off, the rest is a word seen in the text": summary(rest_seen, matched_rest),
            "comes back as a paragraph-first word": float(reused_as_head),
            "note": "the 'shuffle' here is words from other places with the same first sign and the same length"}


# ---------- run ----------

def run_all(name, text, signs, seed, headings=False):
    row = {"text": name, "words": int(sum(len(ws) for page in text for ws, _ in page))}
    row["a. sorted"] = test_sorted(text, signs, seed)
    row["b. unique"] = test_unique(text, seed)
    row["c. shape"] = test_shape(text, seed)
    if headings:
        row["d. headings"] = test_headings(text, signs, seed)
    a, b = row["a. sorted"], row["b. unique"]
    print(f"{name:40} same-first {a['same first sign']['seen']:.3f}/{a['same first sign']['shuffle mean']:.3f} "
          f"best-rise {a['rise, best order found']['seen']:.3f}/{a['rise, best order found']['shuffle mean']:.3f} "
          f"first-repeat {b['comes back in the same place: first']['seen']:.3f}/"
          f"{b['comes back in the same place: first']['shuffle mean']:.3f} "
          f"locked {row['c. shape']['words more locked than that']}", flush=True)
    return row


def main():
    pages = ic.load_half("explore")
    out = []
    for n, language in enumerate("AB", 1):
        text = book_text(pages, language)
        shape = [[len(ws) for ws, _ in page] for page in text]
        size = sum(map(sum, shape))
        out.append(run_all(f"book, Currier {language}", text, glyphs, n, headings=True))
        ic.save_json(OUT, out)
        controls = {
            "glossary, own lines": own_lines(list_entries("glossary_oe"), shape),
            "glossary, poured into the book's lines": poured([w for e in list_entries("glossary_oe") for w in e][:size], shape),
            "inventory (made up), own lines": own_lines(list_entries("inventory_synthetic"), shape),
            "herbal index, own lines": own_lines(list_entries("names_index"), shape),
            "Latin prose 1484, poured into the book's lines": poured(read("latin_1484_travel")[:size], shape),
        }
        for k, (cname, ctext) in enumerate(controls.items()):
            out.append(run_all(f"{cname} (Currier {language} layout)", ctext, list, 10 * n + k))
            ic.save_json(OUT, out)


if __name__ == "__main__":
    main()
