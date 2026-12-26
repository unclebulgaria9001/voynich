"""Round 11 follow-up: inside one page, does narrower writing go with the long spelling forms?

Three questions from the panel (GPT-5, Grok 4.7, Gemini 3.1 Pro), Currier B, open pages only:

  lines    : inside a page, do lines with narrower letters use more long forms (-aiin, two e)?
             The two same-length choices (k / t, ch / sh) are the control: they should show nothing.
  halves   : the same, comparing the top half of each page with the bottom half.
  margin   : is the long form likelier toward the right end of a line? (typed text only)
  pages    : across pages, is the measured line width the same whether letters are narrow or wide, and do
             narrow pages fit more signs on a line? Also: does the page link between narrow letters and long
             forms survive inside one section of the book?

Letter width comes from the glyph map's letter boxes. To keep it apart from the forms being tested, only the
letters o, y, d, l and r are measured (none is part of a switch). Each width is divided by the page's middle
"o" height (the scale of the photograph) and by that letter's middle width over Currier B.

    python -I src/width_run.py
"""
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, held_back_leaves, leaf_of, load, glyphs
from pagetail_run import SWITCHES
from strokes_run import MAP

SEED = 20261226
N = 2000
MEASURED = ("o", "y", "d", "l", "r")
LENGTH = ("-ain / -aiin", "one e / two e")


def corr(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 5 or x.std() == 0 or y.std() == 0:
        return None
    return float(np.corrcoef(x, y)[0, 1])


def perm_p(x, y, rng, groups=None):
    """Two-sided chance of an r this far from zero when x is dealt at random (inside each group if given)."""
    obs = corr(x, y)
    if obs is None:
        return None, None
    x = np.asarray(x, float)
    idx = defaultdict(list)
    for i, g in enumerate(groups if groups is not None else [0] * len(x)):
        idx[g].append(i)
    idx = [np.array(v) for v in idx.values()]
    hit = 0
    for _ in range(N):
        sh = x.copy()
        for v in idx:
            sh[v] = x[rng.permutation(v)]
        r = corr(sh, y)
        hit += r is not None and abs(r) >= abs(obs)
    return obs, (hit + 1) / (N + 1)


def demean(vals, groups):
    vals = np.asarray(vals, float)
    out = vals.copy()
    by = defaultdict(list)
    for i, g in enumerate(groups):
        by[g].append(i)
    for v in by.values():
        out[v] -= vals[v].mean()
    return out


def main():
    held = held_back_leaves()
    rng = np.random.default_rng(SEED)
    info, section = {}, {}
    typed = defaultdict(dict)                         # page -> line number -> words
    for p in load():
        section[p.name] = p.section
        for l in p.lines:
            info[(p.name, str(l.number))] = (p.language, l.kind[:1])
            if p.language == "B" and l.kind[:1] == "P":
                typed[p.name][str(l.number)] = list(l.words)

    words = {}                                        # word id -> (page, line, index, glyphs, ink x0, ink x1)
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if leaf_of(r["page"]) in held:
                raise PermissionError("a held-back leaf is in the map folder")
            line = r["locus"].split(".", 1)[1]
            got = info.get((r["page"], line))
            if got and got == ("B", "P") and r["ink_x0"] and r["ink_x1"]:
                words[r["word_id"]] = (r["page"], line, int(r["word"]), tuple(glyphs("".join(r["reading"].split()))),
                                       int(r["ink_x0"]), int(r["ink_x1"]))
    letters = defaultdict(list)                       # (page, line) -> (letter, width, height)
    with (MAP / "letters.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            w = words.get(r["word_id"])
            if w and r["eva"] in MEASURED and r["x0"] and r["x1"]:
                letters[(w[0], w[1])].append((r["eva"], int(r["x1"]) - int(r["x0"]) + 1, int(r["y1"]) - int(r["y0"]) + 1))

    scale = {}                                        # page -> middle "o" height
    o_h, o_w = defaultdict(list), defaultdict(list)
    for (page, _l), ls in letters.items():
        for e, w, h in ls:
            if e == "o":
                o_h[page].append(h)
                o_w[page].append(w)
    for page in o_h:
        if len(o_h[page]) >= 20:
            scale[page] = float(np.median(o_h[page]))
    base = defaultdict(list)
    for (page, _l), ls in letters.items():
        if page in scale:
            for e, w, _h in ls:
                base[e].append(w / scale[page])
    base = {e: float(np.median(v)) for e, v in base.items()}

    line_w, line_n = {}, {}                           # (page, line) -> width index, letters measured
    for (page, line), ls in letters.items():
        if page in scale and len(ls) >= 4:
            line_w[(page, line)] = float(np.median([w / scale[page] / base[e] for e, w, _h in ls]))
            line_n[(page, line)] = len(ls)

    def order(page):
        return sorted({l for (p, l) in line_w if p == page}, key=lambda k: (not k.isdigit(), int(k) if k.isdigit() else 0, k))

    out = {"pages with letter widths": len(scale), "lines with a width": len(line_w),
           "letters measured": {e: len([1 for ls in letters.values() for x in ls if x[0] == e]) for e in MEASURED}}

    # --- lines and halves -------------------------------------------------------------------------------
    by_line = defaultdict(list)
    for page, line, _i, g, _a, _b in words.values():
        by_line[(page, line)].append(g)
    res_lines, res_halves = {}, {}
    for name, fn in SWITCHES.items():
        x, y, grp = [], [], []
        for key, ws in by_line.items():
            if key not in line_w:
                continue
            for g in ws:
                r = fn(g)
                if r:
                    x.append(line_w[key]); y.append(r[1]); grp.append(key[0])
        keep = defaultdict(int)
        for g in grp:
            keep[g] += 1
        sel = [i for i, g in enumerate(grp) if keep[g] >= 10]
        x, y, grp = [x[i] for i in sel], [y[i] for i in sel], [grp[i] for i in sel]
        r, p = perm_p(demean(x, grp), demean(y, grp), rng, grp)
        res_lines[name] = {"words": len(x), "pages": len(set(grp)),
                           "r, line width against second form, inside pages": None if r is None else round(r, 3),
                           "chance of this from line order alone (p)": None if p is None else round(p, 4)}
        dx, dy = [], []
        for page in scale:
            ls = order(page)
            if len(ls) < 6:
                continue
            half = len(ls) // 2
            got = []
            for part in (ls[:half], ls[half:]):
                vals = [fn(g) for l in part for g in by_line[(page, l)]]
                vals = [v[1] for v in vals if v]
                wd = [line_w[(page, l)] for l in part]
                got.append((vals, wd))
            if all(len(v) >= 6 for v, _w in got):
                dx.append(np.mean(got[1][1]) - np.mean(got[0][1]))
                dy.append(np.mean(got[1][0]) - np.mean(got[0][0]))
        r, p = perm_p(dx, dy, rng)
        res_halves[name] = {"pages": len(dx), "mean change in width, bottom minus top": round(float(np.mean(dx)), 4) if dx else None,
                            "mean change in second-form share, bottom minus top": round(float(np.mean(dy)), 4) if dy else None,
                            "r, change in width against change in share": None if r is None else round(r, 3),
                            "p": None if p is None else round(p, 4)}
    out["inside a page, line by line"] = res_lines
    out["inside a page, top half against bottom half"] = res_halves

    # --- margin (typed text) ----------------------------------------------------------------------------
    res_margin = {}
    for name, fn in SWITCHES.items():
        for label, lo_cut in (("all words", 0), ("first and last word of the line left out", 1)):
            x, y, grp = [], [], []
            for page, ls in typed.items():
                for ws in ls.values():
                    n = len(ws)
                    if n < 5:
                        continue
                    for i, w in enumerate(ws):
                        if i < lo_cut or i > n - 1 - lo_cut:
                            continue
                        r = fn(tuple(glyphs(w)))
                        if r:
                            x.append(i / (n - 1)); y.append(r[1]); grp.append(page)
            r, p = perm_p(demean(x, grp), demean(y, grp), rng, grp)
            xa, ya = np.array(x), np.array(y)
            res_margin[f"{name}, {label}"] = {
                "words": len(x), "second-form share, left third": round(float(ya[xa < 1 / 3].mean()), 3),
                "middle third": round(float(ya[(xa >= 1 / 3) & (xa <= 2 / 3)].mean()), 3),
                "right third": round(float(ya[xa > 2 / 3].mean()), 3),
                "r, place in line against second form, inside pages": None if r is None else round(r, 3),
                "p": None if p is None else round(p, 4)}
    out["place in the line"] = res_margin

    # --- pages ------------------------------------------------------------------------------------------
    spans = defaultdict(lambda: defaultdict(list))
    for page, line, _i, g, a, b in words.values():
        spans[page][line].append((a, b, len(g)))
    rows = []
    for page in sorted(scale):
        widths = {l: (max(b for _a, b, _n in v) - min(a for a, _b, _n in v)) / scale[page] for l, v in spans[page].items() if len(v) >= 3}
        if len(widths) < 6:
            continue
        full = float(np.percentile(list(widths.values()), 75))
        fl = [l for l, w in widths.items() if w >= 0.8 * full]
        row = {"page": page, "section": section[page],
               "letter width": float(np.median([line_w[k] for k in line_w if k[0] == page])),
               "o width over o height": float(np.median(o_w[page])) / scale[page],
               "full line width (o heights)": full,
               "signs on a full line": float(np.median([sum(n for _a, _b, n in spans[page][l]) for l in fl])),
               "words on a full line": float(np.median([len(spans[page][l]) for l in fl])),
               "signs in a word": float(np.mean([n for l in fl for _a, _b, n in spans[page][l]]))}
        for name, fn in SWITCHES.items():
            vals = [fn(tuple(glyphs(w))) for ws in typed[page].values() for w in ws]
            vals = [v[1] for v in vals if v]
            row[name] = float(np.mean(vals)) if len(vals) >= 15 else None
        rows.append(row)
    res_pages = {"pages": len(rows), "sections": dict(sorted(defaultdict(int, {s: sum(r["section"] == s for r in rows) for s in {r["section"] for r in rows}}).items()))}

    def pair(a, b, within=False):
        rs = [r for r in rows if r[a] is not None and r[b] is not None]
        x, y, g = [r[a] for r in rs], [r[b] for r in rs], [r["section"] for r in rs]
        if within:
            cnt = defaultdict(int)
            for s in g:
                cnt[s] += 1
            sel = [i for i, s in enumerate(g) if cnt[s] >= 4]
            x, y, g = [x[i] for i in sel], [y[i] for i in sel], [g[i] for i in sel]
            r, p = perm_p(demean(x, g), demean(y, g), rng, g)
        else:
            r, p = perm_p(x, y, rng)
        return {"pages": len(x), "r": None if r is None else round(r, 3), "p": None if p is None else round(p, 4)}

    for b in ("full line width (o heights)", "signs on a full line", "words on a full line", "signs in a word"):
        res_pages[f"letter width against {b}"] = pair("letter width", b)
    for name in SWITCHES:
        res_pages[f"letter width against share of second form, {name}"] = pair("letter width", name)
        res_pages[f"the same inside one section, {name}"] = pair("letter width", name, within=True)
        res_pages[f"full line width against share of second form, {name}"] = pair("full line width (o heights)", name)
    res_pages["letter width, mean by section"] = {s: round(float(np.mean([r["letter width"] for r in rows if r["section"] == s])), 3)
                                                  for s in sorted({r["section"] for r in rows})}
    out["across pages"] = res_pages
    out["page rows"] = [{k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()} for r in rows]
    (ROOT / "results" / "width.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out.items():
        if k != "page rows":
            print(k, json.dumps(v, indent=1) if isinstance(v, dict) else v)


if __name__ == "__main__":
    main()
