"""Line maker, version 5. Versions 1 to 4 are left as they were. FIRST ("explore") HALF ONLY, Currier B.

The base is version 2 (line_make2.py), the best earlier maker (see LINEMAKER5.md for why). With every flag off,
version 5 makes text by exactly version 2's rules and setting. Each flag adds one change:

  a  page family    a changed copy is made from a word already on THIS page, chosen with a preference for recent
                    lines (a weight per line distance, counted from the first half), by one legal sign change
                    (swap, add or drop one sign; every step of the result is a step seen in real words). Version 2
                    took the parent from the last three words of the line and dropped in a random sign.
  b  never repeat   a built word (made by the sign chain or by a change) may not exactly repeat a word already in
                    the window (b: the page so far; b3: this line and the three lines above). If it does, it is made
                    again (up to 30 tries). Separately, with a small counted chance, the next word simply repeats
                    the word before it (the book repeats the word just before more often than chance; WORDCODE.md).
  c  page draw      each page draws its own rate for each of the four switches once, from a spread measured on the
                    first half (page-to-page spread left after taking off what stem mix and chance give), instead of
                    copying the rates of one real page.
  d  place slide    the chance of sh (against ch) falls, and of t (against k) rises, across the line, by share of the
                    line, on the log-odds scale, with slopes counted from the first half (PLACE.md).
  A  family rate   with a, also turn the counted share of fresh words into page-family changes (count(): page-new
                    words with a look-alike earlier on the page, minus the same with another page's words). Added
                    after the first ladder showed that a, at version 2's small copy rate, loses near copies.
  e  clean marks    version 3's clean stock (words seen inside lines only) and its cleaner place marks (no line or
                    paragraph sign on a word that already starts with one; first-line p/f not beside a tall sign).

It has no message: nothing is enciphered. The only fitted numbers are version 2's own (fitted on the first half in
LINEMAKER.md); every new number is counted (count() below), not searched against the measures.
"""
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

import line_make2 as v2
import line_make4 as v4
from line_make import GALLOWS, SW, set_switch, page_rows
from line_make2 import split, tie_weight
from line_make3 import FRONT, one_away
from loader import ROOT, glyphs

V2_SETTING = json.loads((ROOT / "results" / "line2_fit_B.json").read_text(encoding="utf-8"))["best"]["setting"]
MAXD = 12

VARIANTS = {
    "v5_base": "",
    "v5_a": "a", "v5_b": "b", "v5_b3": "b3", "v5_c": "c", "v5_d": "d", "v5_e": "e",
    "v5_ab": "ab", "v5_abc": "abc", "v5_abcd": "abcd",
    "v5_full": "abcde", "v5_full_b3": "ab3cde",
    "v5_full_no_a": "bcde", "v5_full_no_b": "acde",
    "v5_a_rate": "aA", "v5_full_rate": "aAbcde", "v5_full_rate_no_e": "aAbcd",
}


def flags_of(spec):
    f = {"a": "a" in spec, "b": "b" in spec, "b3": "b3" in spec, "c": "c" in spec, "d": "d" in spec, "e": "e" in spec,
         "A": "A" in spec}
    return f


# ---------- counting the new settings on the first half ----------

def logit(p):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return math.log(p / (1 - p))


def count(pages, shuffles=200, seed=20261226):
    import pagetail_run as pt
    rng = random.Random(seed)
    rows = page_rows(pages)
    out = {"half": "explore (first) only, Currier B", "pages": len(rows)}

    # a: how much more often a word's one-sign look-alike sits d lines up than a word d lines up in general
    hits, cands = Counter(), Counter()
    for pg in rows:
        lines = [ws for _s, ws in pg]
        for li, ws in enumerate(lines):
            for wi, w in enumerate(ws):
                if len(w) < 2:
                    continue
                for d in range(0, min(li, MAXD) + 1):
                    up = lines[li - d] if d else ws[:wi]
                    for x in up:
                        cands[d] += 1
                        hits[d] += one_away(w, x)
    h = {d: hits[d] / cands[d] for d in range(MAXD + 1) if cands[d]}
    top = max(h.values())
    out["a: weight by line distance (0 = same line)"] = {str(d): round(v / top, 4) for d, v in h.items()}
    out["a: look-alike pairs and word pairs by distance"] = {str(d): [hits[d], cands[d]] for d in h}

    # b: repeats of the word just before, against a page shuffle
    same = pairs = 0
    for pg in rows:
        for _s, ws in pg:
            pairs += max(len(ws) - 1, 0)
            same += sum(a == b for a, b in zip(ws, ws[1:]))
    sh = []
    for _ in range(shuffles):
        s2 = 0
        for pg in rows:
            flat = [w for _s, ws in pg for w in ws]
            rng.shuffle(flat)
            i = 0
            for _s, ws in pg:
                part = flat[i:i + len(ws)]
                i += len(ws)
                s2 += sum(a == b for a, b in zip(part, part[1:]))
        sh.append(s2)
    rep, rep0 = same / pairs, float(sum(sh)) / len(sh) / pairs
    out["b: repeat share, book"] = round(rep, 5)
    out["b: repeat share, page shuffle"] = round(rep0, 5)
    out["b: repeat step chance (book minus shuffle)"] = round(max(0.0, rep - rep0), 5)

    # c: each switch's overall share and the page-to-page spread left after stem mix and chance
    c = {}
    for name, fn in SW:
        toks = [(pi, r[0], r[1]) for pi, pg in enumerate(rows) for _s, ws in pg for w in ws for r in [fn(w)] if r]
        rates, n = pt.page_rates(toks)
        obs = pt.wvar(rates, n)
        by_stem = defaultdict(list)
        for i, (_p, stem, _v) in enumerate(toks):
            by_stem[stem].append(i)
        nv = []
        for _ in range(shuffles):
            vals = [v for _p, _s, v in toks]
            for idxs in by_stem.values():
                picks = [vals[i] for i in idxs]
                rng.shuffle(picks)
                for i, pk in zip(idxs, picks):
                    vals[i] = pk
            r2, n2 = pt.page_rates([(p, s, vals[i]) for i, (p, s, _v) in enumerate(toks)])
            nv.append(pt.wvar(r2, n2))
        mean = sum(v for _p, _s, v in toks) / len(toks)
        true_sd = max(0.0, obs - sum(nv) / len(nv)) ** 0.5
        c[name] = {"share": round(mean, 4), "page sd seen": round(obs ** 0.5, 4),
                   "sd from stem mix and chance": round((sum(nv) / len(nv)) ** 0.5, 4),
                   "page sd to draw": round(true_sd, 4), "pages": len(rates)}
    out["c: switches"] = c

    # d: share of the second form in the left and right thirds of the line (lines of 5+ words, ends left out)
    d = {}
    for name, fn in SW:
        if name not in ("k / t", "ch / sh"):
            continue
        left, right = [0, 0], [0, 0]
        for pg in rows:
            for _s, ws in pg:
                n = len(ws)
                if n < 5:
                    continue
                for i in range(1, n - 1):
                    r = fn(ws[i])
                    if not r:
                        continue
                    x = i / (n - 1)
                    if x < 1 / 3:
                        left[0] += r[1]
                        left[1] += 1
                    elif x > 2 / 3:
                        right[0] += r[1]
                        right[1] += 1
        pl, pr = left[0] / left[1], right[0] / right[1]
        d[name] = {"left third": round(pl, 4), "right third": round(pr, 4), "words": [left[1], right[1]],
                   "slope (log-odds, left end to right end)": round((logit(pr) - logit(pl)) / (2 / 3), 4)}
    out["d: place slide"] = d

    # A: how many of a page's new words look like a change of an earlier word on the same page, beyond what the
    # same number of words from a random other page gives (the page-family excess)
    same = other = total = 0
    flat = [[w for _s, ws in pg for w in ws] for pg in rows]
    for pi, ws in enumerate(flat):
        seen = set()
        for i, w in enumerate(ws):
            if w in seen:
                continue
            seen.add(w)
            if len(w) < 2 or i == 0:
                continue
            total += 1
            same += any(one_away(w, x) for x in ws[:i])
            oj = rng.choice([k for k in range(len(flat)) if k != pi])
            o = flat[oj]
            other += any(one_away(w, x) for x in (o[:i] if len(o) >= i else o))
    out["A: page-new words with a look-alike earlier on the page"] = round(same / total, 4)
    out["A: same, earlier words taken from another page"] = round(other / total, 4)
    out["A: page-family change chance (the difference)"] = round(max(0.0, (same - other) / total), 4)
    return out


# ---------- learning and making ----------

def learn(pages, counts):
    L2 = v2.learn(pages)
    L3 = v4.learn(pages)          # version 3's clean stock and chain, plus version 4's sign list for legal changes
    return {"v2": L2, "clean": L3, "counts": counts,
            "dist": {int(k): v for k, v in counts["a: weight by line distance (0 = same line)"].items()}}


def draw_rates(L, rng):
    out = {}
    for name, _fn in SW:
        c = L["counts"]["c: switches"][name]
        mu, sd = c["share"], c["page sd to draw"]
        if sd <= 0:
            out[name] = mu
            continue
        k = mu * (1 - mu) / (sd * sd) - 1            # a beta draw with this mean and spread
        out[name] = rng.betavariate(max(mu * k, 0.05), max((1 - mu) * k, 0.05)) if k > 0 else mu
    return out


def apply_switches(w, rates, slide, x, rng):
    for name, fn in SW:
        if fn(w):
            p = rates[name]
            if slide and name in slide:
                p = 1 / (1 + math.exp(-(logit(p) + slide[name] * (x - 0.5))))
            w = set_switch(name, w, int(rng.random() < p))
    return w


def make(spec, L, shape, seed, setting=V2_SETTING):
    f = flags_of(spec)
    rng = random.Random(seed)
    g = lambda k: setting[k]
    W = L["clean"] if f["e"] else L["v2"]
    E = L["clean"]                                    # legal-change tables
    rep_p = L["counts"]["b: repeat step chance (book minus shuffle)"] if (f["b"] or f["b3"]) else 0.0
    slide = ({k: v["slope (log-odds, left end to right end)"] for k, v in L["counts"]["d: place slide"].items()}
             if f["d"] else None)
    v2_rates = L["v2"]["settings"]
    q_family = L["counts"].get("A: page-family change chance (the difference)", 0.0)
    out = []
    for page in shape:
        rates = draw_rates(L, rng) if f["c"] else rng.choice(v2_rates)
        page_lines, lines = [], []                    # page_lines: base words of each finished line
        for starts, n in page:
            base, shown, wait = [], [], None
            for j in range(n):
                x = j / (n - 1) if n > 1 else 0.5

                def window():
                    if f["b3"]:
                        return set(base).union(*page_lines[-3:]) if page_lines else set(base)
                    return set(base).union(*page_lines) if page_lines else set(base)

                def fresh():
                    """Version 2's fresh word: a stock word, or one built by the chain; page switches set.
                    A: with the counted page-family chance, a family change instead."""
                    if f["A"] and rng.random() < q_family:
                        w, ok = family()
                        if w is not None:
                            return w, ok
                    built = rng.random() < g("p_chain")
                    w = v2.chain_word(W, rng) if built else rng.choices(*W["stock"])[0]
                    return apply_switches(w, rates, slide, x, rng), built

                def changed(src):
                    """A changed copy of a word in src, version 2's way (random sign dropped in)."""
                    w = rng.choice(src)
                    if rng.random() < g("p_change") and len(w) > 1:
                        i = rng.randrange(len(w))
                        return w[:i] + (rng.choices(*W["signs"])[0],) + w[i + 1:], True
                    return w, False

                def family():
                    """a: a legal one-sign change of a word already on this page, recent lines preferred."""
                    pool, wts = [], []
                    for d, ln in enumerate([base] + page_lines[::-1]):
                        wt = L["dist"].get(min(d, MAXD), 0.0)
                        for w in ln:
                            if len(w) > 1:
                                pool.append(w)
                                wts.append(wt)
                    if not pool or sum(wts) <= 0:
                        return None, False
                    parent = rng.choices(pool, wts)[0]
                    w = v4.edit(E, parent, rng)
                    return w, w != parent

                if wait is not None:
                    w, wait = wait, None
                elif j and rep_p and rng.random() < rep_p:
                    w = base[-1]                       # b: repeat the word just before, as a step of its own
                else:
                    cands = []
                    for _ in range(g("k") if j else 1):
                        for _try in range(30):
                            r = rng.random()
                            w, built = None, False
                            if page_lines and r < g("p_above"):
                                above = page_lines[-1]
                                i = j + rng.choice((-2, -1, 0, 0, 1, 2))
                                if 0 <= i < len(above):
                                    w = above[i]
                                    if rng.random() < g("p_change") and len(w) > 1:
                                        k = rng.randrange(len(w))
                                        w, built = w[:k] + (rng.choices(*W["signs"])[0],) + w[k + 1:], True
                            elif r < g("p_above") + g("p_recent") and (base or (f["a"] and page_lines)):
                                if f["a"]:
                                    w, built = family()
                                else:
                                    w, built = changed(base[-3:])
                            elif page_lines and r < g("p_above") + g("p_recent") + g("p_reuse"):
                                w = rng.choice([x for ln in page_lines for x in ln] + base)
                            if w is None:
                                w, built = fresh()
                            if not built or not (f["b"] or f["b3"]) or w not in window():
                                break
                        cands.append(w)
                    if j and g("gamma") > 0:
                        w = rng.choices(cands, [tie_weight(L["v2"], base[-1], c[0]) ** g("gamma") for c in cands])[0]
                    else:
                        w = cands[0]
                    if j < n - 1 and len(w) >= 4 and rng.random() < g("p_split"):
                        two = split(w, L["v2"], rng)
                        if two:
                            w, wait = two
                base.append(w)
                s = w
                front = FRONT if f["e"] else GALLOWS
                if j == 0 and starts:
                    if s[0] not in front and rng.random() < W["para"][0] / 0.9:
                        s = (rng.choices(W["para"][1], W["para"][2])[0],) + s
                elif j == 0:
                    if (not f["e"] or s[0] not in FRONT) and rng.random() < W["line"][0]:
                        s = (rng.choices(W["line"][1], W["line"][2])[0],) + s
                elif starts and rng.random() < W["first line p"]:
                    sign = "f" if rng.random() < W["f share"] else "p"
                    at = [i for i, y in enumerate(s) if y in ("t", "k")]
                    i = 2 if s[:2] == ("q", "o") else (1 if s[0] == "o" else 0)
                    if f["e"]:
                        if at and (rng.random() < 0.3 or i in at or i - 1 in at):
                            s = s[:at[0]] + (sign,) + s[at[0] + 1:]
                        elif not any(y in GALLOWS for y in s[max(0, i - 1):i + 1]):
                            s = s[:i] + (sign,) + s[i:]
                    else:
                        if at and rng.random() < 0.3:
                            s = s[:at[0]] + (sign,) + s[at[0] + 1:]
                        else:
                            s = s[:i] + (sign,) + s[i:]
                if j == n - 1 and n > 1 and rng.random() < W["end m"] and s[-1] in ("n", "r", "l", "y"):
                    s = (s[:-4] if s[-4:] == ("a", "i", "i", "n") else s[:-3] if s[-3:] == ("a", "i", "n") else s[:-1])
                    s = s + (("a", "m") if not s or s[-1] != "a" else ("m",))
                shown.append("".join(s))
            lines.append(shown)
            page_lines.append(base)
        out.append(lines)
    return out
