"""Round 66: could the sequences of single signs on a few pages be part of a key? Five tests, proved on made-up pages.

    python -X utf8 -I src/round66_keypages.py --made-up check            # the fast count against a plain one
    python -X utf8 -I src/round66_keypages.py --made-up SET K OF         # SET = dev or proof -> work/par/r66/SET/*.jsonl (restart safe)
    python -X utf8 -I src/round66_keypages.py --made-up show SET         # planted cases found, false alarms -> work/par/r66/SET.json
    python -X utf8 -I src/round66_keypages.py --real                     # the one real run. Refuses unless ROUND66-PLAN.md is published

The tests (the plan says them in plain words):
  order    the sequence as an alphabet order. Its signs are laid on a 23-letter alphabet in order, both directions, every starting point, letters
           may be left out (so shorter alphabets are in it). The best fit on the searched pages is compared with the best fit of the same signs in
           shuffled order, found by the same search with the same number of tries. Read by every sign, or by the first sign of each word.
  setting  lines with the same margin sign share habits (signs, first signs, whole words) more than when the margin signs are dealt again.
  taken    the margin sign is something taken from its line. Best of 23 rules, against the best of 23 when the margin signs are dealt again.
  shared   the sequences agree in the order of the signs they share, beyond shuffled sequences.
  pairs    the sign and letter pairs in the faded columns of 1r, as published, give letters the judge accepts, beyond pairs dealt again.
The judge is held3 of round63_keysearch3 and the Latin model is that of round63_keysearch; both are imported unchanged.
"""
import ctypes
import gzip
import hashlib
import inspect
import json
import os
import random
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import round63_keysearch as ks  # noqa: E402
import round63_keysearch3 as k3  # noqa: E402
from round46_make import signs  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work/par/r66"
PLAN = "ROUND66-PLAN.md"
SEED = 20261266

# ---------------------------------------------------------------- the sequences, from our notes and the published typed readings (see the plan)
# Names are the usual typing letters for shapes, not sounds. p and f count as one. A name with a digit is a rare shape.
SEQ = {
    "57v": "o l d r v x k m p z1 t r z2 z3 y c z4".split(),                    # one turn of the ring
    "49v": "p o r y e z5 k s p o r y e z5 s p o r y e z5 d y e k y".split(),
    "66r": "y o s sh y d o p z6 x d sh y p p y o d s p c z4 x t o z7 l r t o x p d".split(),
    "76r": "s d q s o l k r s".split(),
    "69r": "d o l s z8 y".split()}
RINGS = ("57v", "69r")
LINE_OF = {"49v": list(range(1, 27)),                                          # the line each margin sign stands beside
           "66r": [*range(1, 11), *range(12, 18), 18, 18, *range(19, 26), 25, *range(26, 33)]}
LINES = {"49v": 26, "66r": 32}
# 1r, Lisa Fagin Davis, 2024: first column of letters beside the signs. The other column is one letter on. "u" has two readings there.
PAIRS_1R = {"d": "a", "a": "b", "r": "c", "o": "e", "in": "f", "n": "g", "e": "h", "ch": "i", "y": "k", "l": "l", "f": "o", "s": "p", "q": "r", "p": "s", "t": "x"}
U_1R = ("k", "g")
ALPHA23 = "abcdefghiklmnopqrstuxyz"
TO20 = np.array([ks.IDX[{"k": "c", "y": "i", "z": "s"}.get(c, c)] for c in ALPHA23], dtype=np.int64)      # as the judge's own Latin is spelt
ORDER_TESTS = [("57v", "every sign"), ("49v", "every sign"), ("66r", "every sign"), ("66r", "first sign")]     # the rest have too few signs: see the plan
PAIR_WAYS = ("every sign", "first sign", "last sign")
SHARED_PAIRS = [("49v", "66r"), ("49v", "76r"), ("49v", "69r"), ("57v", "66r"), ("57v", "76r"), ("57v", "69r"), ("66r", "76r"), ("66r", "69r"), ("76r", "69r")]

# ---------------------------------------------------------------- the marks, fixed before the proof
P_MARK = 0.001             # 16 counted tests in all, so about 1 chance in 60 of any false lead
ASIDE_MARK = -0.02         # tests "order" and "pairs": also a score above this (bits a letter) on the set-aside pages. True tables score about nought
POWER_MARK = 0.8           # "nothing" may be said only where at least this share of the planted cases was found
DEALS = 2999               # shuffles; a test stops early once so many shuffles did as well that the mark cannot be reached
LEAST, MISREAD = .005, .06    # a sign is read if it makes up this share of the signs looked at; share of misread signs the score allows for
COUNTED = {"order": 4, "pairs": 3, "setting": 6, "taken": 2, "shared": 1}
ENOUGH = 8                 # with fewer signs read, too few different orders exist for the chance mark to be reached


def listed(name):
    """The signs of a sequence in order of first appearance."""
    return list(dict.fromkeys(SEQ[name]))


# ---------------------------------------------------------------- the fast part of test "order"

RUST = r"""
use std::collections::HashMap;
const N: usize = 20;
type Q = [[f64; N]; N];
/// Latin letter pairs once the letters not in 'mask' are left out: such a letter is gone through to the letter after it.
fn without(p: &[f64], mask: u32) -> Box<Q> {
    let mut q = Box::new([[0.0f64; N]; N]);
    for a in 0..N { for b in 0..N { q[a][b] = p[a * N + b]; } }
    for x in 0..N { if mask >> x & 1 == 0 {
        let row = q[x]; let stay = 1.0 / (1.0 - row[x]).max(1e-9);
        for a in 0..N { if a != x { let w = q[a][x] * stay; for b in 0..N { q[a][b] += w * row[b]; } } }
    } }
    q
}
/// The natural logarithm, right to about nine places; plain enough for the compiler to do four at once.
#[inline(always)]
fn ln(x: f64) -> f64 {
    let b = x.to_bits().wrapping_sub(0x3FE6A09E667F3BCD);             // the square root of a half
    let up = (b as i64 >> 52) as i32;
    let t = f64::from_bits((b & 0x000F_FFFF_FFFF_FFFF) + 0x3FE6A09E667F3BCD);
    let z = (t - 1.0) / (t + 1.0); let y = z * z;
    up as f64 * std::f64::consts::LN_2 + 2.0 * z * (1.0 + y * (1.0 / 3.0 + y * (0.2 + y * (1.0 / 7.0 + y / 9.0))))
}
/// Bits for each pair of signs next to each other: Latin letter pairs, with the letters the table cannot say left out, against the same letters with
/// their order forgotten. share: how common each sign is on the searched pages. e: the share of misread signs allowed for.
fn gain(c: &[f64], share: &[f64], total: f64, p: &[f64], k: &[usize], s: usize, e: f64, memo: &mut HashMap<u32, Box<Q>>) -> f64 {
    let (mut m, mut mask) = ([0.0f64; N], 0u32);
    for a in 0..s { m[k[a]] += share[a]; mask |= 1 << k[a]; }
    if memo.len() > 20000 { memo.clear(); }
    let q = memo.entry(mask).or_insert_with(|| without(p, mask));
    let (mut t, mut inv, mut v) = (0.0, [0.0f64; 32], [0.0f64; 32]);
    for b in 0..s { inv[b] = (1.0 - e) / m[k[b]]; }
    for a in 0..s {
        let (row, cs) = (&q[k[a]], &c[a * s..a * s + s]);
        for b in 0..s { v[b] = row[k[b]] * inv[b] + e; }
        for b in 0..s { v[b] = ln(v[b]); }
        for b in 0..s { t += cs[b] * v[b]; }
    }
    t / total / std::f64::consts::LN_2
}
#[no_mangle]
pub unsafe extern "C" fn tables(c: *const f64, share: *const f64, p: *const f64, s: usize, m: usize, e: f64, keys: *const i64, out: *mut f64) {
    let (c, share, p) = (std::slice::from_raw_parts(c, s * s), std::slice::from_raw_parts(share, s), std::slice::from_raw_parts(p, N * N));
    let total: f64 = c.iter().sum();
    let mut memo = HashMap::new();
    for r in 0..m {
        let mut k = [0usize; 32];
        for i in 0..s { k[i] = *keys.add(r * s + i) as usize; }
        *out.add(r) = gain(c, share, total, p, &k[..s], s, e, &mut memo);
    }
}
type P = [usize; 32];
/// For each of m orders (place of each read sign among n): the best table over both directions, every starting point and every way to leave letters
/// out. First three plain layouts of each are scored; the best 'keep' are improved by moving one sign, or a run of signs, along the alphabet.
#[no_mangle]
pub unsafe extern "C" fn orders(c: *const f64, share: *const f64, p: *const f64, map: *const i64, s: usize, n: usize, m: usize, e: f64,
                                places: *const i64, keep: usize, out: *mut f64, key: *mut i64) {
    let (c, share, p) = (std::slice::from_raw_parts(c, s * s), std::slice::from_raw_parts(share, s), std::slice::from_raw_parts(p, N * N));
    let map = std::slice::from_raw_parts(map, 23);
    let total: f64 = c.iter().sum();
    let mut memo = HashMap::new();
    for r in 0..m {
        let pl = std::slice::from_raw_parts(places.add(r * s), s);
        let mut val = |q: &P, w: &P| { let mut k = [0usize; 32]; for i in 0..s { k[w[i]] = map[q[i]] as usize; } gain(c, share, total, p, &k[..s], s, e, &mut memo) };
        let mut all: Vec<(f64, P, P, P)> = vec![];              // score, letters (rising), signs, places
        for dir in 0..2 { for rot in 0..n {
            let mut v: Vec<(usize, usize)> = (0..s).map(|a| { let x = pl[a] as usize; let x = if dir == 0 { x } else { n - 1 - x }; ((x + rot) % n, a) }).collect();
            v.sort();
            let (mut w, mut at) = ([0usize; 32], [0usize; 32]);
            for i in 0..s { at[i] = v[i].0; w[i] = v[i].1; }
            for start in 0..3 {
                let mut q = [0usize; 32];
                for i in 0..s { q[i] = match start { 0 => at[i] * 22 / (n - 1), 1 => at[i], _ => at[i] + 23 - n }; }
                all.push((val(&q, &w), q, w, at));
            }
        } }
        all.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap());
        let mut top = f64::MIN;
        for (x, q, w, at) in all.iter_mut().take(keep) {
            let ok = |q: &P| at[0] <= q[0] && (1..s).all(|i| q[i] >= q[i - 1] + at[i] - at[i - 1]) && q[s - 1] + (n - 1 - at[s - 1]) <= 22;
            loop {
                let mut better = false;
                for i in 0..s { for j in i..s { for d in 1..(if i == j { 23usize } else { 4 }) { for up in [false, true] {
                    let mut t = *q; let mut bad = false;
                    for y in i..=j { if up { t[y] += d } else if t[y] >= d { t[y] -= d } else { bad = true } }
                    if bad || t[j] > 22 || !ok(&t) { continue; }
                    let v = val(&t, w);
                    if v > *x + 1e-9 { *x = v; *q = t; better = true; }
                } } } }
                if !better { break; }
            }
            if *x > top { top = *x; for i in 0..s { *key.add(r * s + w[i]) = q[i] as i64; } }
        }
        *out.add(r) = top;
    }
}
"""


def fast():
    lib = OUT / "build" / f"orders_{hashlib.sha256(RUST.encode()).hexdigest()[:16]}.dll"
    if not lib.exists():
        lib.parent.mkdir(parents=True, exist_ok=True)
        src, tmp = lib.with_name(f"tmp{os.getpid()}.rs"), lib.with_name(f"tmp{os.getpid()}.dll")
        src.write_text(RUST, encoding="utf-8")
        subprocess.run(["rustc", "+stable-x86_64-pc-windows-gnu", "--edition", "2021", "-O", "-C", "target-cpu=x86-64-v3", "-C", "panic=abort", "-C", "strip=symbols",
                        "--crate-type", "cdylib", "-o", str(tmp), str(src)], check=True, capture_output=True)
        src.unlink()
        if not lib.exists():
            tmp.rename(lib)
    f = ctypes.CDLL(str(lib))
    d, i, n, x = ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int64), ctypes.c_size_t, ctypes.c_double
    f.orders.argtypes, f.orders.restype = [d, d, d, i, n, n, n, x, i, n, d, i], None
    f.tables.argtypes, f.tables.restype = [d, d, d, n, n, x, i, d], None
    return f


def dp(a):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_double))


def ip(a):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))


class Tools:
    def __init__(self):
        self.lp3 = np.ascontiguousarray(ks.latin_model())
        p3, q = np.exp(self.lp3), np.full((20, 20), 1 / 400)
        for _ in range(200):                                                   # letter pairs that go with the judge's own triples
            q = np.einsum("ab,abc->bc", q, p3)
        self.p2 = np.ascontiguousarray(q / q.sum(1, keepdims=True))
        self.fast = fast()

    def orders(self, c2, share, n, places, keep=999):
        """Best score of each order, and the letter (0..22) of each sign."""
        places = np.ascontiguousarray(places, dtype=np.int64)
        m, s = places.shape
        out, key = np.empty(m), np.empty((m, s), dtype=np.int64)
        self.fast.orders(dp(c2), dp(share), dp(self.p2), ip(TO20), s, n, m, MISREAD, ip(places), keep, dp(out), ip(key))
        return out, key

    def tables(self, c2, share, keys):
        """Score of each table; keys: tables x signs, letters 0..19."""
        keys = np.ascontiguousarray(keys, dtype=np.int64)
        out = np.empty(len(keys))
        self.fast.tables(dp(c2), dp(share), dp(self.p2), keys.shape[1], len(keys), MISREAD, ip(keys), dp(out))
        return out


# ---------------------------------------------------------------- the text, as rows (page, style, [words], opens a paragraph)

def plain_f(x):
    return "p" if x == "f" else x


def of_word(w, way, joined=False):
    """The signs of one word that a way of reading looks at. joined: i and n together are one item, as in the 1r columns."""
    g = signs(w)
    if joined:
        g = [x for i, x in enumerate(g) if not (x == "i" and g[i + 1:i + 2] == ["n"])]
        k = 0
        for i, x in enumerate(signs(w)):
            if x == "i" and signs(w)[i + 1:i + 2] == ["n"]:
                g[k] = "in"
            else:
                k += 1
    return {"every sign": g, "first sign": g[:1], "last sign": g[-1:]}[way]


def aside_pages(rows):
    """A third of the pages of each style, by a fixed draw."""
    out = set()
    for s in "AB":
        pages = sorted({p for p, t, _w, _o in rows if t == s})
        random.Random(f"round 66 set-aside pages {SEED} {s}").shuffle(pages)
        out |= set(pages[:len(pages) // 3])
    return out


def stream(rows, way, joined=False):
    """-> signs in reading order and whether each is on a searched page. The first word of a paragraph is left out, as in the key search."""
    aside, out, on = aside_pages(rows), [], []
    for page, _s, words, opens in rows:
        for w in words[1 if opens else 0:]:
            g = of_word(w, way, joined)
            out += g
            on += [page not in aside] * len(g)
    return out, np.array(on)


def pairs_of(ids, S):
    """How often each sign of the table follows each other one, once all other signs are taken out; and how common each is."""
    f, c = ids[ids < S], np.zeros((S, S))
    np.add.at(c, (f[:-1], f[1:]), 1)
    n = np.bincount(f, minlength=S) + .5
    return c, n / n.sum()


def early(real, more, deals=DEALS):
    """Chance of a shuffle doing as well: (count + 1) / (shuffles + 1). more(k) gives k new shuffled scores. Stops when the mark is out of reach."""
    most, count, done = int(P_MARK * (deals + 1)) - 1, 0, 0
    while done < deals:
        k = min(1000 if done >= 1000 else 100, deals - done)
        count += int((more(k) >= real - 1e-9).sum())
        done += k
        if count > most and done >= 200:
            break
    return (count + 1) / (done + 1), done


def judged(ids, on, letters, tools):
    """The set-aside pages: our own score with letters left out, and the key search's judge (held3), which expects whole Latin.
    ids: sign numbers, S for 'not in the table'; letters: letter (0..19) of each sign."""
    S, key = len(letters), np.array([*letters, ks.NL])
    c, _ = pairs_of(ids[~on], S)
    _, share = pairs_of(ids[on], S)
    x = k3.held3(key, ids[~on], np.bincount(ids[on], minlength=S + 1).astype(float), tools.lp3, k3.SET["misread"])
    return {"aside": round(float(tools.tables(c, share, [letters])[0]), 4), "judge": None if x is None else round(x, 3)}


def test_order(rows, order, way, tools, rng):
    """order: the distinct signs of a sequence. A sign too rare in the text keeps its place in the alphabet but is not read."""
    text, on = stream(rows, way)
    text = [plain_f(x) for x in text]
    seen = Counter(text)
    active = [x for x in order if seen[x] >= LEAST * len(text)]
    S, n = len(active), len(order)
    if S < ENOUGH:
        return {"p": None, "aside": None, "judge": None, "signs read": S}
    at = {x: i for i, x in enumerate(active)}
    ids = np.array([at.get(x, S) for x in text])
    c, share = pairs_of(ids[on], S)
    real, key = tools.orders(c, share, n, [[order.index(x) for x in active]])
    p, deals = early(real[0], lambda k: tools.orders(c, share, n, [rng.sample(range(n), n)[:S] for _ in range(k)])[0])
    return {"p": p, "deals": deals, "searched": round(float(real[0]), 4), **judged(ids, on, TO20[key[0]], tools), "signs read": S,
            "share of signs read": round(float((ids < S).mean()), 3), "_key": dict(zip(active, (ALPHA23[i] for i in key[0])))}


# ---------------------------------------------------------------- test "pairs": 1r

def test_pairs(rows, way, tools, rng, pairs=None):
    pairs = pairs or PAIRS_1R
    text, on = stream(rows, way, joined=True)
    names = [*pairs, *U_1R]
    seen = Counter(text)
    use = [i for i, x in enumerate(names) if seen[x] >= LEAST * len(text)]     # a sign too rare in the text is not read
    S, at = len(use), {names[i]: j for j, i in enumerate(use)}
    ids = np.array([at.get(x, S) for x in text])
    base, u_letter = [ALPHA23.index(c) for c in pairs.values()], ALPHA23.index("u")
    full, sides = np.array([*base, u_letter, u_letter]), []
    for u in range(2):                                                         # two readings of the sign at u; the other one is then not in the table
        t = np.where(ids == at.get(U_1R[1 - u], -1), S, ids)
        sides.append((t, *pairs_of(t[on], S)))

    def best(tables):                                                          # both columns (the letter, or the next one) and both readings of u
        return np.array([[tools.tables(c, share, TO20[(tables[:, use] + col) % 23]) for _t, c, share in sides] for col in range(2)])

    def more(k):
        deal = [rng.sample([*base, u_letter], len(base) + 1) for _ in range(k)]
        return best(np.array([[*t, t[-1]] for t in deal])).max((0, 1))
    got = best(full[None])[:, :, 0]
    col, u = np.unravel_index(int(got.argmax()), got.shape)
    p, deals = early(float(got.max()), more)
    t = sides[u][0]
    return {"p": p, "deals": deals, "searched": round(float(got.max()), 4), **judged(t, on, TO20[(full[use] + col) % 23], tools), "signs read": S,
            "share of signs read": round(float((t < S).mean()), 3), "column": int(col) + 1}


# ---------------------------------------------------------------- tests on the lines beside a margin column

def by_label(labels):
    names = sorted(set(labels))
    return np.array([names.index(x) for x in labels]), len(names)


def table_of(lines, what):
    """Counts of each thing in each line: rows are lines."""
    look = {"signs": signs, "first signs": lambda w: signs(w)[:1], "words": lambda w: [w]}[what]
    things = [[y for w in ws for y in look(w)] for ws in lines]
    names = {x: i for i, x in enumerate(dict.fromkeys(y for t in things for y in t))}
    out = np.zeros((len(lines), len(names)))
    for i, t in enumerate(things):
        for y in t:
            out[i, names[y]] += 1
    return out


def test_setting(lines, labels, what, rng):
    """How much better lines are described when they are pooled by margin sign (a likelihood ratio), against margin signs dealt again."""
    T, (lab, K) = table_of(lines, what), by_label(labels)
    g = np.random.default_rng(rng.getrandbits(64))
    size = T.sum(1)

    def score(L):                                                              # L: deals x lines
        hot = (L[:, None, :] == np.arange(K)[None, :, None]).astype(float)
        n, m = hot @ T, hot @ size
        return (n * np.log(np.maximum(n, 1))).sum((1, 2)) - (m * np.log(np.maximum(m, 1))).sum(1)
    p, deals = early(float(score(lab[None])[0]), lambda k: score(g.permuted(np.tile(lab, (k, 1)), axis=1)))
    return {"p": p, "deals": deals}


FOLD = {"f": "p", "cph": "p", "cfh": "p", "cth": "t", "ckh": "k"}


def rules(lines):
    """What could be taken from a line: rules that give a sign, and rules that give a number."""
    G = [[[FOLD.get(x, x) for x in signs(w)] for w in ws] for ws in lines]
    flat = [[x for w in g for x in w] for g in G]
    page = Counter(x for f in flat for x in f)
    total = sum(page.values())
    first = [g[0][0] for g in G]
    give = {"first sign": first, "last sign": [g[-1][-1] for g in G], "last sign of first word": [g[0][-1] for g in G], "first sign of last word": [g[-1][0] for g in G],
            "first sign of second word": [g[1][0] if len(g) > 1 else "" for g in G], "second sign": [f[1] if len(f) > 1 else "" for f in flat],
            "commonest sign": [max(sorted(set(f)), key=lambda x: (f.count(x), page[x])) for f in flat],
            "rarest sign": [min(sorted(set(f)), key=lambda x: page[x]) for f in flat],
            "most above its usual share": [max(sorted(set(f)), key=lambda x: f.count(x) / len(f) - page[x] / total) for f in flat],
            "first sign of the line above": ["", *first[:-1]], "first sign of the line below": [*first[1:], ""]}
    number = {"words in the line": [len(g) for g in G], "signs in the line": [len(f) for f in flat],
              **{f"how many {x}": [f.count(x) for f in flat] for x in "oydealrskt"}}
    return give, number


def test_taken(lines, labels, rng):
    give, number = rules(lines)
    lab, K = by_label(labels)
    names, n, g = sorted(set(labels)), len(lab), np.random.default_rng(rng.getrandbits(64))
    M = np.array([[[x == y for y in names] for x in v] for v in give.values()], dtype=float)                      # rule x line x margin sign
    V = np.array([[sum((b < a) + .5 * (b == a) for b in v) for a in v] for v in number.values()])                 # ranks, ties shared
    V -= V.mean(1, keepdims=True)
    size = np.bincount(lab, minlength=K)

    def score(L):                                                              # matches for each sign rule; share of the ranks' spread that lies between margin signs
        hot = (L[:, None, :] == np.arange(K)[None, :, None]).astype(float)
        same = np.einsum("dkn,rnk->dr", hot, M)
        between = (np.einsum("dkn,vn->dvk", hot, V) ** 2 / size).sum(2) / np.maximum((V ** 2).sum(1), 1e-9)
        return np.concatenate([same, between], 1)
    deal = lambda k: g.permuted(np.tile(lab, (k, 1)), axis=1)  # noqa: E731
    trial = score(deal(2000))                                                  # one set of deals only to put the 23 rules on one scale
    mean, sd = trial.mean(0), trial.std(0)
    sd = np.where(sd < 1e-6, np.inf, np.maximum(sd, [.5] * len(give) + [0] * len(number)))
    real = ((score(lab[None]) - mean) / sd)[0]
    p, deals = early(float(real.max()), lambda k: ((score(deal(k)) - mean) / sd).max(1))
    return {"p": p, "deals": deals, "rule": [*give, *number][int(real.argmax())]}


# ---------------------------------------------------------------- test "shared"

def agreement(a, b, ring_a, ring_b):
    """Best share of sign pairs in the same order, over the starting points of a ring and, for a ring, both directions."""
    both = [x for x in a if x in b]
    A, B = np.array([a.index(x) for x in both]), np.array([b.index(x) for x in both])
    i, j = np.triu_indices(len(both), 1)
    X = (A + np.arange(len(a) if ring_a else 1)[:, None]) % len(a)
    Y = (B + np.arange(len(b) if ring_b else 1)[:, None]) % len(b)
    x, y = (X[:, i] < X[:, j]).astype(float), (Y[:, i] < Y[:, j]).astype(float)
    t = (x @ y.T + (1 - x) @ (1 - y).T) / len(i)
    return max(t.max(), 1 - t.min()) if ring_a or ring_b else float(t.max())


def test_shared(lists, rng, scale=300, deals=DEALS):
    """lists: {name: distinct signs in order}. Sum over the pairs that share four signs or more of how far each stands above its own shuffles."""
    pairs = [(a, b) for a, b in SHARED_PAIRS if len(set(lists[a]) & set(lists[b])) >= 4]
    raw = lambda L: np.array([agreement(L[a], L[b], a in RINGS, b in RINGS) for a, b in pairs])  # noqa: E731
    mix = lambda: raw({k: rng.sample(v, len(v)) for k, v in lists.items()})  # noqa: E731
    trial = np.array([mix() for _ in range(scale)])
    mean, sd = trial.mean(0), np.maximum(trial.std(0), .02)
    p, deals = early(float(((raw(lists) - mean) / sd).sum()), lambda k: np.array([((mix() - mean) / sd).sum() for _ in range(k)]), deals)
    return {"p": p, "deals": deals, "pairs used": len(pairs)}


# ---------------------------------------------------------------- made-up pages

def empty_book(seed):
    """A book with no message by our fourth writer; every third one has its word parts drawn each from the one before (round63_keysearch3.chain)."""
    path = OUT / "books" / f"{seed}.json.gz"
    if path.exists():
        return json.load(gzip.open(path))
    import round46_make4 as m4
    b = m4.write(seed)
    if seed % 3 == 2:
        d = k3.chain({"lines": [[p, l, ws] for (p, l), ws in b.items()]}, seed, "a no-message book")
        b = {(p, l): ws for p, l, ws in d["lines"]}
    rows = []
    for p in ks.LAYOUT:
        fresh = True
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                rows.append((p["name"], p["language"] or "A", b[p["name"], l["number"]], bool(l["starts"]) or fresh))
                fresh = False
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}")
    tmp.write_bytes(gzip.compress(json.dumps(rows).encode()))
    os.replace(tmp, path)
    return rows


COMMON = "o y d e a l r s k t p ch sh i n q".split()


def slips(rows, rng, rate=.03):
    """Three signs in a hundred read as another common sign."""
    return [(p, s, ["".join(rng.choice(COMMON) if rng.random() < rate else x for x in signs(w)) for w in ws], o) for p, s, ws, o in rows]


def wrong(seq, rng, rate=.03):
    return [rng.choice(COMMON) if rng.random() < rate else x for x in seq]


def latin(rng):
    import round63_scribe as sc
    t = sc.plain("plants")
    i = rng.randrange(len(t))
    return t[i:] + t[:i]


def plant_table(rows, table, way, rng, speak=1.0):
    """Latin hidden by a table of single signs. Wherever the way of reading meets a sign of the table, the writer puts the next letter there: its sign
    (every sign), or a word of the same style that shows its sign at the right place. A letter with no sign in use is left out. speak: the share of
    those places that really carry a letter; the rest stay as they were."""
    joined = "in" in table
    text, f = iter(latin(rng) * 20), (lambda x: x) if joined else plain_f
    pool, used = {}, Counter()
    for p, s, ws, _o in rows:
        for w in ws:
            for x in map(f, of_word(w, way, joined)):
                used[x] += 1
                pool.setdefault((s, x), []).append(w)
    say = {}
    for x, c in table.items():
        if used[x] >= 1.5 * LEAST * sum(used.values()) and (way == "every sign" or all((s, x) in pool for s in "AB")):
            say.setdefault(ks.ALPHA[TO20[ALPHA23.index(c)]], []).append(x)

    def put():
        while True:
            c = next(text)
            if c in say:
                return rng.choice(say[c])
    out = []
    for p, s, ws, o in rows:
        new = ws[:1] if o else []
        for w in ws[len(new):]:
            if way == "every sign":
                new.append("".join(put() if f(x) in table and rng.random() < speak else x for x in of_word(w, way, joined)))
            else:
                g = of_word(w, way, joined)
                new.append(rng.choice(pool[s, put()]) if g and f(g[0]) in table and rng.random() < speak else w)
        out.append((p, s, new, o))
    return out


def some_order(order, rng):
    """The sequence laid on the alphabet: a chance start, direction and set of letters left out."""
    k = rng.randrange(len(order))
    o = order[k:] + order[:k]
    o = o[::-1] if rng.random() < .5 else o
    return dict(zip(o, (ALPHA23[i] for i in sorted(rng.sample(range(23), len(o))))))


def page_lines(rows, name, rng):
    """As many running lines as the real page has, one after the other, from a chance place in the right style."""
    want, own = LINES[name], [r[2] for r in rows if r[1] == ("A" if name == "49v" else "B") and len(r[2]) > 3]
    i = rng.randrange(len(own) - want)
    return own[i:i + want]


def beside(name, seq):
    """(line numbers from 0, margin sign) with one sign a line."""
    got = {}
    for line, x in zip(LINE_OF[name], seq):
        got.setdefault(line - 1, x)
    return list(got), list(got.values())


def cycle(name, rng):
    """A column that means nothing: a short run of signs again and again, with slips."""
    k, n = rng.randrange(5, 9), len(SEQ[name])
    run = rng.sample(sorted(set(SEQ[name])), k)
    return wrong([run[i % k] for i in range(n)], rng, .15)


SHARE = {"all": 1, "half": .5, "quarter": .25}


def keyed_line(ws, x, how, share, rng, book_key, vocabulary):
    """A line written with the alphabet its margin sign names. signs: each sign changed by that alphabet. words: each word is a Latin letter, by that
    alphabet's own list of ordinary words, one for a letter. share: how many of the line's words follow it."""
    own = random.Random(f"{book_key} {x}")
    if how == "signs":
        t = dict(zip(COMMON, own.sample(COMMON, len(COMMON))))
        return ["".join(t.get(y, y) for y in signs(w)) if rng.random() < share else w for w in ws]
    t = dict(zip(ks.ALPHA, own.sample(vocabulary, 20)))
    text = iter(latin(rng))
    return [t[next(text)] if rng.random() < share else w for w in ws]


def one(job):
    kind, name, how, seed = job
    rng, rows, tools = random.Random(f"round 66 {kind} {name} {how} {seed}"), empty_book(seed), one.tools
    planted = how.split(": ")[1] if ": " in how else None
    speak = .5 if how.startswith("half") else 1
    if kind == "order":
        order = listed(name)
        if planted:
            table = some_order(order, rng)
            rows = plant_table(rows, table, planted, rng, speak)
        elif how == "another order":                                           # the text does hide Latin, by the same signs in an order that is not the sequence's
            rows = plant_table(rows, some_order(rng.sample(order, len(order)), rng), rng.choice([w for n, w in ORDER_TESTS if n == name]), rng)
        elif how == "shuffled sequence":
            order = rng.sample(order, len(order))
        rows, read, out = slips(rows, rng), list(dict.fromkeys(wrong(order, rng))), {}
        for way in (planted,) if planted else [w for n, w in ORDER_TESTS if n == name]:       # a planted case is judged by its own way
            r = out[way] = test_order(rows, read, way, tools, rng)
            key = r.pop("_key", {})
            if planted:
                r["right"] = [sum(key[x] == table.get(x) for x in key), len(key)]
        return out
    if kind == "pairs":
        if planted:
            col = rng.randrange(2)
            rows = plant_table(rows, {x: ALPHA23[(ALPHA23.index(c) + col) % 23] for x, c in {**PAIRS_1R, "k": "u"}.items()}, planted, rng, speak)
        elif how == "another table":
            c = [*PAIRS_1R.values()]
            rows = plant_table(rows, dict(zip(PAIRS_1R, rng.sample(c, len(c)))), rng.choice(PAIR_WAYS), rng)
        rows = slips(rows, rng)
        read = {x: rng.choice(ALPHA23) if rng.random() < .03 else c for x, c in PAIRS_1R.items()}
        return {way: test_pairs(rows, way, tools, rng, read) for way in ((planted,) if planted else PAIR_WAYS)}
    if kind == "shared":
        lists = {k: listed(k) for k in SEQ}
        if how == "shuffled sequences":
            lists = {k: rng.sample(v, len(v)) for k, v in lists.items()}
        else:                                                                  # one hidden order; each sequence keeps its own signs, put in that order
            hidden = sorted({x for v in lists.values() for x in v})
            rng.shuffle(hidden)
            move = {"one order": 0, "a quarter moved": .25, "half moved": .5}[how]
            for k, v in lists.items():
                v = sorted(v, key=hidden.index)
                loose = [i for i in range(len(v)) if rng.random() < move]
                for i, x in zip(loose, rng.sample([v[i] for i in loose], len(loose))):
                    v[i] = x
                r = rng.randrange(len(v)) if k in RINGS else 0
                lists[k] = v[r:] + v[:r]
        return {"all pairs": test_shared({k: list(dict.fromkeys(wrong(v, rng))) for k, v in lists.items()}, rng)}
    seq = SEQ[name]
    if how == "list marker":
        seq = rng.sample(seq, len(seq))
    elif how == "short cycle":
        seq = cycle(name, rng)
    at, lab = beside(name, seq)
    lines = page_lines(rows, name, rng)
    lines = [lines[i] for i in at]
    if kind == "setting" and planted:
        words = Counter(w for _p, s, ws, _o in rows if s == ("A" if name == "49v" else "B") for w in ws)
        lines = [keyed_line(ws, x, planted, SHARE[how.split(":")[0]], rng, f"{name} {how} {seed}", [w for w, _n in words.most_common(150)]) for ws, x in zip(lines, lab)]
    if kind == "taken" and " / " in how:                                       # the margin sign made by a rule, right in so many lines of a hundred
        rule, sure = how.split(" / ")
        give, number = rules(lines)
        stock = sorted(set(seq))
        said = give[rule] if rule in give else [stock[x % len(stock)] for x in number[rule]]
        lab = [x if rng.random() < int(sure) / 100 else rng.choice(stock) for x in said]
    lines, lab = [r[2] for r in slips([("", "", ws, False) for ws in lines], rng)], wrong(lab, rng)
    if kind == "taken":
        return {"all rules": test_taken(lines, lab, rng)}
    return {what: test_setting(lines, lab, what, rng) for what in ("signs", "first signs", "words")}


NO = ("the sequence", "shuffled sequence", "another order", "the pairs", "another table", "list marker", "short cycle", "shuffled sequences")
RULES_PLANTED = ("first sign", "rarest sign", "commonest sign", "last sign", "words in the line", "how many o")


def jobs(which):
    """(kind, sequence, how, book number). dev and proof use different books and different draws."""
    base, n = {"dev": (97000, 4), "proof": (98000, 12)}[which]
    out = []

    def add(kind, name, how, count, first=0):
        out.extend((kind, name, how, base + first + i) for i in range(count))
    for size in ("all", "half"):
        for name, way in ORDER_TESTS:
            add("order", name, f"{size}: {way}", n)
        for way in PAIR_WAYS:
            add("pairs", "1r", f"{size}: {way}", n)
    for name in ("57v", "49v", "66r"):
        for how in ("the sequence", "shuffled sequence"):
            add("order", name, how, 2 * n, n)
        add("order", name, "another order", n)
    add("pairs", "1r", "the pairs", 2 * n, n)
    add("pairs", "1r", "another table", n)
    for name in LINES:
        for how in ("all: signs", "half: signs", "quarter: signs", "all: words", "half: words"):
            add("setting", name, how, 3 * n)
        for rule in RULES_PLANTED:
            for sure in (100, 70, 40):
                add("taken", name, f"{rule} / {sure}", 3 * n)
        for how in ("the sequence", "list marker", "short cycle"):
            add("setting", name, how, 3 * n)
            add("taken", name, how, 3 * n)
    for how in ("one order", "a quarter moved", "half moved"):
        add("shared", "all", how, 3 * n)
    add("shared", "all", "shuffled sequences", 3 * n)
    return sorted(out, key=lambda j: j[0] == "order")                          # the slow ones last


def lead(kind, r):
    return r["p"] is not None and r["p"] <= P_MARK and (kind not in ("order", "pairs") or r["aside"] > ASIDE_MARK)


def made_up(which, k, of):
    one.tools = Tools()
    (OUT / which).mkdir(parents=True, exist_ok=True)
    done = {tuple(json.loads(x)["job"]) for p in (OUT / which).glob("*.jsonl") for x in p.read_text(encoding="utf-8").splitlines()}
    with (OUT / which / f"part{k}of{of}.jsonl").open("a", encoding="utf-8") as fh:
        for i, job in enumerate(jobs(which)):
            if i % of == k and job not in done:
                t = time.time()
                fh.write(json.dumps({"job": job, "got": one(job), "seconds": round(time.time() - t, 1)}) + "\n")
                fh.flush()


def show(which):
    """Prints the counts and writes them, with the fingerprints of the code, to work/par/r66/SET.json."""
    got = {}
    for p in sorted((OUT / which).glob("*.jsonl")):
        for x in p.read_text(encoding="utf-8").splitlines():
            r = json.loads(x)
            got.setdefault(tuple(r["job"][:3]), []).append(r)
    cases, false = [], {}
    for (kind, name, how), rs in sorted(got.items(), key=lambda t: (t[0][0], t[0][1], t[0][2] in NO, t[0][2])):
        for what in rs[0]["got"]:
            xs = [r["got"][what] for r in rs]
            c = {"test": kind, "sequence": name, "case": how, "planted": how not in NO, "read": what, "books": len(xs), "leads": sum(lead(kind, x) for x in xs),
                 "chance mark alone": sum(x["p"] is not None and x["p"] <= P_MARK for x in xs)}
            for k in ("aside", "judge"):
                v = sorted(x[k] for x in xs if x.get(k) is not None)
                if v:
                    c[f"{k} low, middle, high"] = [v[0], v[len(v) // 2], v[-1]]
            if "right" in xs[0]:
                c["letters right"] = [sum(x["right"][j] for x in xs) for j in (0, 1)]
            cases.append(c)
            if how in NO:
                f = false.setdefault(kind, {"tests": 0, "leads": 0, "chance mark alone": 0, "chance under 5 in 100": 0})
                f["tests"] += len(xs)
                f["leads"] += c["leads"]
                f["chance mark alone"] += c["chance mark alone"]
                f["chance under 5 in 100"] += sum(x["p"] is not None and x["p"] <= .05 for x in xs)
            print(" ".join(f"{v}" if k in ("test", "sequence", "case", "read") else f"| {k} {v}" for k, v in c.items() if k != "planted"))
    print("no cases:", false, "| seconds:", round(sum(r["seconds"] for rs in got.values() for r in rs)), "| jobs done", sum(map(len, got.values())), "of", len(jobs(which)))
    (OUT / f"{which}.json").write_text(json.dumps({"code": marks_of_code(), "cases": cases, "no cases": false}, indent=1), encoding="utf-8")


def check():
    """The fast count against a plain one, and the search against every table for a small case. -> (fast, plain, found, best of all)"""
    from itertools import combinations
    tools, rng = Tools(), random.Random(1)
    text = [t for t in [ks.IDX[c] for c in latin(rng)[:20000]] if t in (0, 4, 8, 14, 17)]                      # Latin with five letters kept: a, e, i, r, u
    say = {0: 0, 4: 1, 8: 2, 14: 3, 17: 4}
    c, share = pairs_of(np.array([say[t] for t in text]), 5)
    U = [0, 4, 8, 14, 17]
    rest = [x for x in range(20) if x not in U]
    P = tools.p2
    Q = P[np.ix_(U, U)] + P[np.ix_(U, rest)] @ np.linalg.solve(np.eye(15) - P[np.ix_(rest, rest)], P[np.ix_(rest, U)])
    plain = float((c * np.log2((1 - MISREAD) * Q / share + MISREAD)).sum() / c.sum())
    quick = float(tools.tables(c, share, [U])[0])
    found = float(tools.orders(c, share, 5, [[0, 1, 2, 3, 4]])[0][0])
    every = [[TO20[lets[(r + d * i) % 5]] for i in range(5)] for lets in combinations(range(23), 5) for r in range(5) for d in (1, -1)]
    best = float(tools.tables(c, share, every).max())
    print(f"score of the true table: fast {quick:.6f}, plain {plain:.6f} | search {found:.4f}, best of all {len(every)} tables {best:.4f}")
    return quick, plain, found, best


# ---------------------------------------------------------------- the real run

def marks_of_code():
    h = lambda s: hashlib.sha256(s.encode()).hexdigest()  # noqa: E731
    return {"this program": h(Path(__file__).read_text(encoding="utf-8")), "the judge": h(inspect.getsource(k3.held3)),
            "the Latin model": h(inspect.getsource(ks.latin_model) + inspect.getsource(ks.plain))}


def problems(plan=PLAN):
    """Why the real run may not start. Empty when it may."""
    path, proof = ROOT / plan, OUT / "proof.json"
    if not path.is_file():
        return [f"{plan} is not there: the plan must be published first"]
    text = path.read_text(encoding="utf-8")
    bad = [f"{plan} does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND66", f"Seed: {SEED}") if w not in text.splitlines()]
    bad += [f"the fingerprint of {k} is not in {plan}" for k, v in marks_of_code().items() if v not in text]
    if not proof.is_file() or json.loads(proof.read_text(encoding="utf-8"))["code"] != marks_of_code():
        bad.append("the proof on made-up pages was not made with this program")
    return bad


def can_say_nothing(proof):
    """{(test, sequence, read)} whose planted cases at full strength were found often enough. 'words' is asked only for the plant made of whole words.
    'taken' is judged on the four rules that give a sign, together; rules that give a number are not covered by a 'nothing'."""
    out = set()
    for kind, name, what in every_test():
        cases = {"order": [f"all: {what}"], "pairs": [f"all: {what}"], "shared": ["one order"], "taken": [f"{r} / 100" for r in RULES_PLANTED[:4]],
                 "setting": ["all: words"] if what == "words" else ["all: signs", "all: words"]}[kind]
        full = [c for c in proof["cases"] if (c["test"], c["sequence"], c["read"]) == (kind, name, what) and c["case"] in cases]
        if kind == "taken" and full:
            full = [{"leads": sum(c["leads"] for c in full), "books": sum(c["books"] for c in full)}]
        if full and all(c["leads"] >= POWER_MARK * c["books"] for c in full):
            out.add((kind, name, what))
    return out


def every_test():
    return ([("order", *t) for t in ORDER_TESTS] + [("pairs", "1r", w) for w in PAIR_WAYS]
            + [("setting", n, w) for n in LINES for w in ("signs", "first signs", "words")] + [("taken", n, "all rules") for n in LINES] + [("shared", "all", "all pairs")])


def results(rows, page):
    """Every counted test on a text. page: {'49v': its running lines, '66r': ...}. No letters and no table are kept."""
    tools, out = Tools(), {}
    for kind, name, what in every_test():
        rng = random.Random(f"round 66 real {SEED} {kind} {name} {what}")
        if kind == "order":
            r = test_order(rows, listed(name), what, tools, rng)
        elif kind == "pairs":
            r = test_pairs(rows, what, tools, rng)
        elif kind == "shared":
            r = test_shared({k: listed(k) for k in SEQ}, rng)
        elif len(page[name]) != LINES[name]:                                   # a page that does not have the lines we expect is not tested
            r = {"p": None, "lines": len(page[name])}
        else:
            at, lab = beside(name, SEQ[name])
            lines = [page[name][i] for i in at]
            r = test_setting(lines, lab, what, rng) if kind == "setting" else test_taken(lines, lab, rng)
        r.pop("_key", None)
        out[kind, name, what] = r
    assert len(out) == sum(COUNTED.values())
    return out


def verdict(key, r, able):
    if lead(key[0], r):
        return "lead"
    return "nothing" if r["p"] is not None and key in able else "cannot tell"


def real():
    bad = problems()
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    import book
    import runlog
    able = can_say_nothing(json.loads((OUT / "proof.json").read_text(encoding="utf-8")))
    reads = dict(pages="all", copy="ZL3b", line_kinds=["P*"], loose_text=False, spaces="split", give="words")
    with runlog.start(kind="test", plan=PLAN, seed=SEED, real=True, reads=reads) as run:
        rows, page = [], {}
        for p in book.read(purpose="test", why=PLAN, **reads):
            lines = [l for l in p.lines if l.words]
            rows += [(p.name, p.language or "A", list(l.words), l.starts_paragraph) for l in lines]
            page[p.name.removeprefix("f")] = [list(l.words) for l in lines]
        got = results(rows, page)
        said = {" / ".join(k): verdict(k, r, able) for k, r in got.items()}
        target = run.result("results/round66/keypages.json")
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": PLAN, "verdicts": said, "figures": {" / ".join(k): r for k, r in got.items()}}, f, indent=1)
        run.counted_tests, run.reported_figures, run.verdicts = len(got), 2 * len(got), said
        print(json.dumps(said, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--real"]:
        real()
    elif a[:1] == ["--made-up"] and len(a) > 1:
        if a[1] == "check":
            check()
        elif a[1] == "show":
            show(a[2])
        else:
            made_up(a[1], int(a[2]), int(a[3]))
    else:
        raise SystemExit(__doc__)
