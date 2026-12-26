"""ALTLINES exploration, as fixed in results/altlines_plan.json. Explore halves only (never the bathing check half).

    python -I src/altlines_explore.py q1   (q1 .. q8, then: summary)   -> results/altlines_<part>.json
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from altlines_common import (CLASSES, IT, ROOT, SEED, SWITCHES, WORD, M, bands_of, blocks_text, clean,  # noqa: E402
                             explore_cuts, from_pages, holm, lag_stats, oddeven, pages_of, pair_index, pour,
                             present, run_stats, save, share, switch_share, top_words)

BIG, SMALL = 10000, 2000


def bath():
    return from_pages(pages_of("balneological", "explore"))


def rows(group, feature, res, extra=None):
    out = []
    for k, r in res.items():
        d = {"group": group, "feature": feature, "stat": k, **r}
        if extra:
            d.update(extra)
        out.append(d)
    return out


def q1(rng):
    t = bath()
    x = present(t, WORD)
    st = lag_stats(t, ks=(1, 2, 3, 4))
    st["M2 page (paragraphs ignored)"] = lambda V, ab=pair_index(t, 2, "page"): M(V, ab)
    st["odd/even in paragraph"] = lambda V: oddeven(V, t.pos)
    nf = t.pos > 1
    st["odd/even in paragraph, first lines left out"] = lambda V: oddeven(V[:, nf], t.pos[nf])
    st["odd/even in page"] = lambda V: oddeven(V, t.pline)
    two = ("M1", "M3", "odd/even in paragraph", "odd/even in paragraph, first lines left out", "odd/even in page")
    res = run_stats(x, st, t.page, BIG, rng, two_sided=two)
    # descriptive: chance of the word k lines later given it is here, vs overall
    desc = {}
    for k in (1, 2, 3, 4):
        a, b = pair_index(t, k)
        desc[f"gap {k}"] = {"pairs": int(len(a)), "P(word at i+k | word at i)": round(float(x[b][x[a] == 1].mean()), 3),
                            "P(word at i+k | not at i)": round(float(x[b][x[a] == 0].mean()), 3)}
    rate_by_pos = {int(p): [int(x[t.pos == p].sum()), int((t.pos == p).sum())] for p in range(1, 13)}
    return {"lines": len(t), "paragraphs": int(len(np.unique(t.para))), "lines with qokedy": int(x.sum()),
            "line rate": round(float(x.mean()), 3), "conditional rates (descriptive)": desc,
            "lines with it / lines, by line number in paragraph": rate_by_pos,
            "rows": rows("bathing explore", WORD, res)}


def q2(rng):
    t = bath()
    out = []
    for w in top_words(t, 50):
        x = present(t, w)
        st = lag_stats(t, ks=(2,))
        a1, a2, a3 = (pair_index(t, k) for k in (1, 2, 3))
        st["C"] = lambda V: M(V, a2) - (M(V, a1) + M(V, a3)) / 2
        res = run_stats(x, st, t.page, SMALL, rng)
        out += rows("bathing explore top 50", w, res, {"lines with it": int(x.sum())})
    feats = {f"share {k}": share(t, f) for k, f in CLASSES.items()}
    feats.update({f"switch {k}": switch_share(t, f) for k, f in SWITCHES.items()})
    for name, x in feats.items():
        res = run_stats(x, lag_stats(t), t.page, SMALL, rng, two_sided=("M1", "M3"))
        out += rows("bathing explore classes", name, res, {"lines with a value": int(np.sum(~np.isnan(x)))})
    print(len(out), flush=True)
    return {"rows": out}


def q3(rng):
    t = bath()
    first = last = tok = 0
    exp_first = exp_last = 0.0
    rel = []
    lens = []
    for ws in t.words:
        for i, w in enumerate(ws):
            if w == WORD:
                tok += 1
                first += i == 0
                last += i == len(ws) - 1
                exp_first += 1 / len(ws)
                exp_last += 1 / len(ws)
                rel.append(i / (len(ws) - 1) if len(ws) > 1 else 0.5)
                lens.append(len(ws))
    # draws: each token at a uniform place in its line
    L = np.array(lens)
    D = (rng.random((BIG, len(L))) * L[None, :]).astype(int)
    fd = (D == 0).sum(axis=1)
    ld = (D == L[None, :] - 1).sum(axis=1)
    tests = [{"group": "bathing explore", "feature": WORD, "stat": "share line-first vs uniform place",
              "observed": first / tok, "shuffle_mean": float(fd.mean()) / tok,
              "p": (int((fd >= first).sum()) + 1) / (BIG + 1)},
             {"group": "bathing explore", "feature": WORD, "stat": "share line-last vs uniform place",
              "observed": last / tok, "shuffle_mean": float(ld.mean()) / tok,
              "p": (int((ld >= last).sum()) + 1) / (BIG + 1)}]
    for where in ("interior", "first", "last"):
        x = present(t, WORD, where)
        if x.sum() < 5:
            tests.append({"group": "bathing explore", "feature": f"{WORD} {where} only", "stat": "M2",
                          "skipped": f"only {int(x.sum())} lines"})
            continue
        st = {"M2": lag_stats(t, ks=(2,), contrast=False)["M2"], "C": lag_stats(t)["C"]}
        tests += rows("bathing explore", f"{WORD} {where} only", run_stats(x, st, t.page, BIG, rng),
                      {"lines": int(x.sum())})
    hist = np.histogram(rel, bins=5, range=(0, 1))[0].tolist()
    return {"tokens": tok, "line-first": first, "line-last": last, "expected first (uniform)": exp_first,
            "relative place histogram (5 bins, 0 = start)": hist, "mean relative place": float(np.mean(rel)),
            "rows": tests}


def q4(rng):
    t = bath()
    out = []
    for name, x in (("words per line", t.nwords), ("signs per line", t.nsigns)):
        out += rows("bathing explore", name, run_stats(x, lag_stats(t), t.page, BIG, rng, two_sided=("M1", "M3")))
    cuts = explore_cuts()
    band = bands_of(t.nwords, cuts)
    strata = t.page * 100 + band * 10 + t.place()
    x = present(t, WORD)
    st = {"M2": lag_stats(t, ks=(2,), contrast=False)["M2"], "C": lag_stats(t)["C"]}
    out += rows("bathing explore, matched null (page x length band x place in paragraph)", WORD,
                run_stats(x, st, strata, BIG, rng))
    # length bands: rate of the word by band, and lag-2 co-presence inside a band (descriptive)
    a, b = pair_index(t, 2)
    desc = {}
    for bd in range(3):
        m = (band[a] == bd) & (band[b] == bd)
        desc[f"band {bd}"] = {"lines": int((band == bd).sum()), "word rate": round(float(x[band == bd].mean()), 3),
                              "pairs both in band": int(m.sum()),
                              "P(word at i+2 | at i)": round(float(x[b][m & (x[a] == 1)].mean()), 3) if (m & (x[a] == 1)).any() else None,
                              "P(word at i+2 | not at i)": round(float(x[b][m & (x[a] == 0)].mean()), 3) if (m & (x[a] == 0)).any() else None}
    sizes = Counter(strata.tolist())
    return {"band cut points (words per line)": cuts, "descriptive by band": desc,
            "strata": len(sizes), "lines in strata of size 1 (cannot move)": sum(v == 1 for v in sizes.values()),
            "rows": out}


def q5(rng):
    out, info = [], {}
    groups = [("herbal", dict(section="herbal")), ("stars (recipes)", dict(section="stars")),
              ("other sections", dict(not_section=("herbal", "stars", "balneological"))),
              ("Currier A", dict(lang="A")), ("Currier B outside bathing", dict(lang="B", not_section=("balneological",)))]
    hands = Counter(p.hand for p in pages_of(lang="B", not_section=("balneological",)))
    for h in sorted(hands):
        groups.append((f"Currier B hand {h} outside bathing", dict(lang="B", hand=h, not_section=("balneological",))))
    for name, kw in groups:
        t = from_pages(pages_of(half="explore", **kw))
        x = present(t, WORD)
        info[name] = {"lines": len(t), "lines with qokedy": int(x.sum())}
        if x.sum() < 15:
            continue
        st = {"M2": lag_stats(t, ks=(2,), contrast=False)["M2"], "C": lag_stats(t)["C"]}
        out += rows(name, WORD, run_stats(x, st, t.page, BIG, rng))
    for name, kw in groups[:3]:
        t = from_pages(pages_of(half="explore", **kw))
        for w in top_words(t, 20):
            st = {"M2": lag_stats(t, ks=(2,), contrast=False)["M2"], "C": lag_stats(t)["C"]}
            out += rows(f"{name} top 20", w, run_stats(present(t, w), st, t.page, SMALL, rng))
    return {"groups": info, "rows": out}


def q6(rng):
    zl = pages_of("balneological", "explore")
    it = pages_of("balneological", "explore", path=IT)
    counts = {p.name: sum(1 for l in p.lines if l.kind[:1] == "P" and l.words) for p in zl}
    counts_it = {p.name: sum(1 for l in p.lines if l.kind[:1] == "P" and l.words) for p in it}
    t = from_pages(it)
    tz = from_pages(zl)
    same_words = sum(a == b for a, b in zip(t.words, tz.words)) if len(t) == len(tz) else None
    x = present(t, WORD)
    out = rows("bathing explore, IT transliteration", WORD, run_stats(x, lag_stats(t), t.page, SMALL, rng,
                                                                       two_sided=("M1", "M3")))
    out += rows("bathing explore, IT transliteration", "words per line",
                run_stats(t.nwords, {"M2": lag_stats(t, ks=(2,), contrast=False)["M2"]}, t.page, SMALL, rng))
    return {"lines per page ZL": counts, "lines per page IT": counts_it, "lines with qokedy IT": int(x.sum()),
            "lines with qokedy ZL": int(present(tz, WORD).sum()),
            "lines identical word for word": same_words, "lines": len(t), "rows": out}


def scan_text(name, t, rng, extra_word=None):
    out = []
    st = {"M2": lag_stats(t, ks=(2,), contrast=False)["M2"], "C": lag_stats(t)["C"]}
    ws = top_words(t, 20)
    for w in ws:
        out += rows(name, w, run_stats(present(t, w), st, t.page, SMALL, rng))
    if extra_word and extra_word not in ws and present(t, extra_word).sum() >= 15:
        out += rows(name, extra_word, run_stats(present(t, extra_word), st, t.page, SMALL, rng))
    return out


def text_lines(path, n=576):
    raw = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    lines = [clean(l) for l in raw if not l.startswith("#")]
    lines = [l for l in lines if l]
    return lines[:n]


def q7(rng):
    out, info = [], {}
    for name, path in (("Timm-Schinner generated text", ROOT / "data/timm_schinner/generated_text.txt"),
                       ("self_copy.1 (repository copy-and-change control)", ROOT / "data/controls/self_copy.1.txt")):
        lines = text_lines(path)
        t = blocks_text(lines)
        info[name] = {"lines": len(t), "lines with qokedy": int(present(t, WORD).sum())}
        out += scan_text(name, t, rng, WORD)
    return {"texts": info, "rows": out}


def q8(rng):
    out, info = [], {}
    raw = (ROOT / "data/raw/pg7000.txt").read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(raw) if re.match(r"^  Mieleni minun tekevi,", l))
    lines, breaks, blank = [], set(), False
    for l in raw[start:]:
        if len(lines) >= 576:
            break
        if not l.strip():
            blank = True
            continue
        c = clean(l)
        if not c or re.match(r"^\s*\w+ runo\s*$", l, re.I):
            blank = True
            continue
        if blank and lines:
            breaks.add(len(lines))
        blank = False
        lines.append(c)
    t = blocks_text(lines, para_breaks=breaks)
    info["Kalevala, own verse lines"] = {"lines": len(t), "paragraphs": int(len(np.unique(t.para))),
                                         "first line": " ".join(lines[0])}
    out += scan_text("Kalevala, own verse lines", t, rng)
    lay = bath()
    for name, f in (("Kalevala poured into bathing layout", "finnish_1849_verse.txt"),
                    ("Latin 1484 travel poured into bathing layout", "latin_1484_travel.txt")):
        words = (ROOT / "data/compare" / f).read_text(encoding="utf-8").split()
        t = pour(words, lay)
        info[name] = {"lines": len(t)}
        out += scan_text(name, t, rng)
    return {"texts": info, "rows": out}


def summary():
    parts = {p: json.loads((ROOT / "results" / f"altlines_{p}.json").read_text(encoding="utf-8"))
             for p in ("q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8")}
    allrows = [(p, r) for p, d in parts.items() for r in d["rows"] if "p" in r]
    adj = holm([r["p"] for _p, r in allrows])
    for (p, r), a in zip(allrows, adj):
        r["holm_explore"] = a
        r["part"] = p
    out = {"tests in explore family": len(allrows), "raw p < 0.01": sum(r["p"] < 0.01 for _p, r in allrows),
           "expected by luck at 0.01": round(0.01 * len(allrows), 1),
           "Holm p < 0.01": [r for _p, r in allrows if r["holm_explore"] < 0.01],
           "all rows": [r for _p, r in allrows]}
    # habit counts
    for p, grp in (("q2", "bathing explore top 50"),):
        rr = [r for r in parts[p]["rows"] if r["group"] == grp and r["stat"] == "M2"]
        out["top 50: words with M2 raw p<0.01"] = [r["feature"] for r in rr if r["p"] < 0.01]
        rr = [r for r in parts[p]["rows"] if r["group"] == grp and r["stat"] == "C"]
        out["top 50: words with C raw p<0.01"] = [r["feature"] for r in rr if r["p"] < 0.01]
    for p in ("q5", "q7", "q8"):
        g = {}
        for r in parts[p]["rows"]:
            g.setdefault(r["group"], {"tests": 0, "M2 raw<0.01": [], "C raw<0.01": []})
            g[r["group"]]["tests"] += 1
            if r["p"] < 0.01:
                g[r["group"]][f"{r['stat']} raw<0.01"].append(r["feature"])
        out[f"{p} by group"] = g
    print(save("altlines_explore_summary.json", out))
    print(json.dumps({k: v for k, v in out.items() if k != "all rows"}, indent=1, default=float)[:5000])


def main():
    part = sys.argv[1]
    if part == "summary":
        return summary()
    rng = np.random.default_rng(SEED + sum(map(ord, part)))
    fn = {"q1": q1, "q2": q2, "q3": q3, "q4": q4, "q5": q5, "q6": q6, "q7": q7, "q8": q8}[part]
    res = fn(rng)
    print(save(f"altlines_{part}.json", res))
    for r in res["rows"]:
        if r.get("p", 1) < 0.05 or part in ("q1", "q3", "q4", "q6"):
            print({k: r.get(k) for k in ("group", "feature", "stat", "observed", "shuffle_mean", "z", "p")})


if __name__ == "__main__":
    main()
