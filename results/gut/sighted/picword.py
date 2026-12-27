"""Round 16, sighted half: plain counts for the models' "words that go with pictures" claims.

Open pages only (loader.load()). No shuffles, no tests: rates per 1,000 words on the cited pages
against the rest of the open pages, and label-line shares against paragraph-line shares.
These counts were chosen after reading the claims, so they are leads, not tests.

Run:  cd C:/projects/voynich && python -I <this file>
Writes picword.json beside this file.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load  # noqa: E402

OUT = Path(__file__).with_name("picword.json")
pages = load()
names = [p.name for p in pages]
byname = {p.name: p for p in pages}


def fol(name):
    m = re.match(r"f(\d+)([rv])", name)
    return (int(m.group(1)), m.group(2)) if m else (85, "r")  # fRos sits on the f85-86 sheet


def span(a, b):
    """Open pages from folio a to folio b inclusive, e.g. span('75r','84v')."""
    fa, fb = fol("f" + a), fol("f" + b)
    key = lambda t: (t[0], 0 if t[1] == "r" else 1)
    return [n for n in names if key(fa) <= key(fol(n)) <= key(fb)]


def pg(*items):
    out = []
    for it in items:
        if isinstance(it, list):
            out += it
        elif it in byname:
            out.append(it)
    return list(dict.fromkeys(out))


def missing(*items):
    return [it for it in items if isinstance(it, str) and it not in byname]


def words_of(pnames, kinds=None):
    ws = []
    for n in pnames:
        for l in byname[n].lines:
            if kinds is None or l.kind[:1] in kinds:
                ws += l.words
    return ws


ALL = names


def rate(match, cited, kinds=None, against=None):
    rest = [n for n in (against or ALL) if n not in cited]
    a = words_of(cited, kinds)
    b = words_of(rest, kinds)
    ca = sum(1 for w in a if match(w))
    cb = sum(1 for w in b if match(w))
    ra = 1000 * ca / len(a) if a else 0
    rb = 1000 * cb / len(b) if b else 0
    return {"cited_pages": len(cited), "cited_words": len(a), "cited_hits": ca, "cited_per_1000": round(ra, 1),
            "rest_words": len(b), "rest_hits": cb, "rest_per_1000": round(rb, 1),
            "ratio": round(ra / rb, 2) if rb else None}


def label_share(match, cited):
    """Share of label words matching, on cited pages, against labels elsewhere and paragraph words everywhere."""
    lab = words_of(cited, "L")
    lab_rest = words_of([n for n in ALL if n not in cited], "L")
    par = words_of(ALL, "P")
    f = lambda ws: (sum(1 for w in ws if match(w)), len(ws))
    a, b, c = f(lab), f(lab_rest), f(par)
    pct = lambda t: round(100 * t[0] / t[1], 1) if t[1] else None
    return {"labels_cited": f"{a[0]}/{a[1]}", "labels_cited_pct": pct(a),
            "labels_elsewhere": f"{b[0]}/{b[1]}", "labels_elsewhere_pct": pct(b),
            "paragraph_words_all": f"{c[0]}/{c[1]}", "paragraph_pct": pct(c)}


W = lambda *ws: (lambda w: w in ws)
PRE = lambda *ps: (lambda w: w.startswith(ps))
SUF = lambda *ss: (lambda w: w.endswith(ss))
HAS = lambda *ss: (lambda w: any(s in w for s in ss))

BATH = span("75r", "84v")
STARS = span("103r", "116v")
HERB_EARLY = span("1r", "25v")
PHARMA = [n for n in ALL if byname[n].section == "pharmaceutical"]
ZOD = [n for n in ALL if byname[n].section == "zodiac"]
SKY = span("67r", "73v")

R = {}

# ---- Fable 5.2
R["F52-1 ot/ok labels on star, zodiac and jar pages"] = label_share(
    PRE("ot", "ok"), pg("f68r1", "f70v1", "f70v2", "f71r", "f73r", "f88r", "f89r1"))
for w in ["ol", "qol", "sol", "lchedy", "olkeedy", "olshedy"]:
    R[f"F52-2 {w} on bath pages"] = rate(W(w), BATH)
R["F52-2 -edy on bath pages"] = rate(SUF("edy"), BATH)
R["F52-3 -eol on jar pages"] = rate(SUF("eol"), pg(span("88r", "89v"), span("100r", "101v")))
R["F52-3 eo on jar pages"] = rate(HAS("eo"), pg(span("88r", "89v"), span("100r", "101v")))
R["F52-3 cheol/qokeol/okeol/sheol on jar pages"] = rate(W("cheol", "qokeol", "okeol", "sheol"),
                                                         pg(span("88r", "89v"), span("100r", "101v")))
R["F52-3 eo on late plants f87r f90r f93r f96r"] = rate(HAS("eo"), pg("f87r", "f90r1", "f90r2", "f93r", "f96r"))
R["F52-4 -edy on f1r-f25v (claim: never)"] = rate(SUF("edy"), HERB_EARLY)
R["F52-4 chol/chor/shol on f1r-f25v"] = rate(W("chol", "chor", "shol"), HERB_EARLY)
R["F52-4 cth/ckh words on f1r-f25v"] = rate(HAS("cth", "ckh"), HERB_EARLY)
R["F52-5 -al/-aly/-alal on f58r f58v f70v2 f71r"] = rate(SUF("al", "aly", "alal"), pg("f58r", "f58v", "f70v2", "f71r"))
R["F52-6 op/of labels on fRos"] = label_share(PRE("op", "of"), pg("fRos"))

# p/f in first line of paragraph, -m at line end (all pages)
first, other = [0, 0], [0, 0]
mend, mall = 0, 0
for p in pages:
    for l in p.lines:
        if l.kind[:1] != "P" or not l.words:
            continue
        t = first if l.starts_paragraph else other
        t[0] += sum(1 for w in l.words if "p" in w or "f" in w)
        t[1] += len(l.words)
        for i, w in enumerate(l.words):
            if w.endswith("m"):
                mall += 1
                mend += i == len(l.words) - 1
R["F52-7 p or f in paragraph-first lines vs other lines (per 1000 words)"] = {
    "first_lines": round(1000 * first[0] / first[1], 1), "other_lines": round(1000 * other[0] / other[1], 1)}
R["F52-7 words ending m that end their line"] = f"{mend}/{mall}"

# ---- Fable 5
R["F5-1 ot/ok labels on sky and zodiac pages"] = label_share(
    PRE("ot", "ok"), pg("f68r1", "f68r2", "f68r3", "f68v1", "f68v2", "f68v3", "f70v1", "f70v2", "f71r", "f73r", "f73v"))
R["F5-2 qokedy/qokeedy/shedy/chedy on bath pages"] = rate(W("qokedy", "qokeedy", "shedy", "chedy"), BATH)
R["F5-2 qokedy/qokeedy/shedy/chedy on f1v-f25v"] = rate(W("qokedy", "qokeedy", "shedy", "chedy"), span("1v", "25v"))
c53 = pg("f1v", "f3r", "f3v", "f15v", "f17v", "f24r", "f56r", "f56v", span("87r", "102v"))
R["F5-3 chol/chor on cited plant pages"] = rate(W("chol", "chor"), c53)
R["F5-3 chol/chor on bath pages"] = rate(W("chol", "chor"), BATH)
R["F5-3 chol/chor on starred pages"] = rate(W("chol", "chor"), STARS)
R["F5-4 o- labels on f88r f89r1 f89r2 f100r"] = label_share(PRE("o"), pg("f88r", "f89r1", "f89r2", "f100r"))
R["F5-5 okal/okar/otar on zodiac pages f70v2 f71r f73r f73v"] = rate(W("okal", "okar", "otar"), pg("f70v2", "f71r", "f73r", "f73v"))
R["F5-5 okal/okar/otar on zodiac pages, against paragraph words only"] = rate(
    W("okal", "okar", "otar"), pg("f70v2", "f71r", "f73r", "f73v"), against=None)
R["F5-5 okal/okar/otar, rest counted on paragraph lines only"] = {
    "zodiac_all_words": rate(W("okal", "okar", "otar"), pg("f70v2", "f71r", "f73r", "f73v"))["cited_per_1000"],
    "rest_paragraph_lines": rate(W("okal", "okar", "otar"), pg("f70v2", "f71r", "f73r", "f73v"), kinds="P")["rest_per_1000"]}

# ---- Opus 5.5
o551 = pg("f68r1", "f70v1", "f70v2", "f71r", "f71v", "f73r", "f73v", "f88r", "f88v", "f89r1", "f89v1", "f100r",
          "f101v", "f77r", "f78r", "f82r", "f84r")
R["O55-1 o-/y- labels on cited pages"] = label_share(PRE("o", "y"), o551)
R["O55-1 o- labels on cited pages"] = label_share(PRE("o"), o551)
R["O55-2 -al/-ar/-am on f67r-f73v, f58, f86v5"] = rate(SUF("al", "ar", "am"), pg(SKY, "f58r", "f58v", "f86v5"))
R["O55-3 -edy on bath, starred and cited B plant pages"] = rate(
    SUF("edy"), pg(BATH, STARS, "f26r", span("33r", "34v"), span("39r", "43v")))
R["O55-4 cth/ckh/cph/cfh on f1r-f25v and f87r-f96v"] = rate(HAS("cth", "ckh", "cph", "cfh"), pg(HERB_EARLY, span("87r", "96v")))
R["O55-5 eo on jar pages and cited round charts"] = rate(
    HAS("eo"), pg(span("88r", "90v"), "f96r", "f100r", "f101r", "f67r1", "f68r1", "f68r2", "f68r3"))
R["O55-7 ytaiin by page"] = {n: c for n in ALL if (c := words_of([n]).count("ytaiin"))}

# ---- Opus 4.8
R["O48-1 qok- words on cited bath and starred pages"] = rate(
    PRE("qok"), pg("f75r", "f75v", "f76r", "f77r", "f77v", "f103r", "f104r", "f108v", "f111r"))
R["O48-1 qok- words on all herbal pages"] = rate(PRE("qok"), [n for n in ALL if byname[n].section == "herbal"])
R["O48-2 ot/ok labels on cited pages (f72r held back, left out)"] = label_share(
    PRE("ot", "ok"), pg("f66r", "f68r1", "f68r2", "f68r3", "f70r1", "f70r2", "f70v1", "f70v2", "f71r", "f77r", "f84r",
                        "f88r", "f89r1", "f89r2"))
R["O48-3 dar/okar on f67r1 f70r2 f107r f111v"] = rate(W("dar", "okar"), pg("f67r1", "f70r2", "f107r", "f111v"))


def bigram_rate(a, b, cited):
    def count(ns):
        hits = tot = 0
        for n in ns:
            for l in byname[n].lines:
                tot += len(l.words)
                hits += sum(1 for x, y in zip(l.words, l.words[1:]) if x == a and y == b)
        return hits, tot
    h1, t1 = count(cited)
    h2, t2 = count([n for n in ALL if n not in cited])
    return {"cited": f"{h1} in {t1} words", "cited_per_1000": round(1000 * h1 / t1, 2),
            "rest": f"{h2} in {t2} words", "rest_per_1000": round(1000 * h2 / t2, 2)}


R["O48-3 'ar aiin' on f67r1 f70r2 f107r f111v"] = bigram_rate("ar", "aiin", pg("f67r1", "f70r2", "f107r", "f111v"))

# ---- Opus 4.7


def para_first(pnames):
    out = []
    for n in pnames:
        for l in byname[n].lines:
            if l.kind[:1] == "P" and l.starts_paragraph and l.words:
                out.append(l.words[0])
    return out


herb = [n for n in ALL if byname[n].section == "herbal"]
pf = para_first(pg(herb, "f75r", "f76r", "f78r", "f81r"))
R["O47-1 paragraph-first words starting p (herbal + f75r f76r f78r f81r)"] = {
    "starts_p": f"{sum(w.startswith('p') for w in pf)}/{len(pf)}",
    "starts_p_t_k_f": f"{sum(w[:1] in 'ptkf' for w in pf)}/{len(pf)}",
    "all_paragraph_words_starting_p_pct": round(100 * sum(w.startswith('p') for w in words_of(ALL, 'P')) / len(words_of(ALL, 'P')), 1)}
R["O47-2 qokeedy/qokedy/qotedy/okeedy on f103r-f113r and f88r (f99r f102r held back)"] = rate(
    W("qokeedy", "qokedy", "qotedy", "okeedy"), pg(span("103r", "113r"), "f88r"))
R["O47-2 same four words on f88r alone"] = rate(W("qokeedy", "qokedy", "qotedy", "okeedy"), pg("f88r"))
R["O47-2 same four words on herbal pages"] = rate(W("qokeedy", "qokedy", "qotedy", "okeedy"), herb)
pfb = {n: para_first([n]) for n in pg("f75v", "f76r", "f77r")}
R["O47-3 paragraphs opening with shedy on f75v f76r f77r"] = {n: f"{sum(w == 'shedy' for w in v)}/{len(v)}" for n, v in pfb.items()}
R["O47-3 shedy on bath pages vs herbal"] = {"bath": rate(W("shedy"), BATH)["cited_per_1000"],
                                             "herbal": rate(W("shedy"), herb)["cited_per_1000"]}
R["O47-5 labels ending -y on f67r1 f67r2 f71r"] = label_share(SUF("y"), pg("f67r1", "f67r2", "f71r"))

# ---- Opus 4.5
R["O45-1 -ol/-dal on f25r f26v f35v"] = rate(SUF("ol", "dal"), pg("f25r", "f26v", "f35v"))
R["O45-2 cheol/keol/sheol on f88r-f89v"] = rate(W("cheol", "keol", "sheol"), span("88r", "89v"))
R["O45-3 otar/ytar on sky and zodiac labels f68r f70v f71r"] = label_share(
    W("otar", "ytar"), pg("f68r1", "f68r2", "f68r3", "f70v1", "f70v2", "f71r"))
R["O45-4 okaiin/daiin on f78r-f82v"] = rate(W("okaiin", "daiin"), span("78r", "82v"))
R["O45-4 daiin alone on f78r-f82v"] = rate(W("daiin"), span("78r", "82v"))
R["O45-5 chockhy/cthy on f16v f17v"] = rate(W("chockhy", "cthy"), pg("f16v", "f17v"))

# ---- Opus 4.1
o411 = pg("f67r2", "f70v1", "f70v2", "f71r", "f71v", "f73r", "f73v")
oshape = lambda w: w.startswith("o") and w.endswith(("al", "ar", "y"))
R["O41-1 labels o...al/ar/y on zodiac and f67r2"] = label_share(oshape, o411)
R["O41-2 labels o...al/ar/y on f88r f88v f89r1"] = label_share(oshape, pg("f88r", "f88v", "f89r1"))
R["O41-2 where otaly occurs"] = {n: c for n in ALL if (c := words_of([n]).count("otaly"))}
R["O41-3 l- words, qol, qokeedy on f75r-f84r"] = rate(lambda w: w.startswith("l") or w in ("qol", "qokeedy"), span("75r", "84r"))
R["O41-3 l- words alone on f75r-f84r"] = rate(PRE("l"), span("75r", "84r"))
R["O41-4 cth/cph/ckh words on f1r-f25v"] = rate(HAS("cth", "cph", "ckh"), HERB_EARLY)
R["O41-4 daiin on f1r-f25v"] = rate(W("daiin"), HERB_EARLY)
f66 = byname["f66r"]
R["O41-5 f66r margin column"] = {
    "single-word label lines": sum(1 for l in f66.lines if l.kind[:1] == "L" and len(l.words) == 1 and len(l.words[0]) > 2),
    "single-sign label lines (incl. empty or rare-sign lines)": sum(1 for l in f66.lines if l.kind[:1] == "L" and (not l.words or len(l.words[0]) <= 2)),
    "paragraph lines": sum(1 for l in f66.lines if l.kind[:1] == "P")}

# ---- Sonnet 5.5
R["S55-2 labels o...al/am/ar/y on f70v1 f70v2 f71r f73r f88r f89r1 f89r2"] = label_share(
    lambda w: w.startswith("o") and w.endswith(("al", "am", "ar", "y")),
    pg("f70v1", "f70v2", "f71r", "f73r", "f88r", "f89r1", "f89r2"))
R["S55-3 chol/chor/shol/cth/ckh on f1r-f30v"] = rate(lambda w: w in ("chol", "chor", "shol") or "cth" in w or "ckh" in w,
                                                     span("1r", "30v"))
R["S55-4 words ending m on f3r"] = rate(SUF("m"), pg("f3r"))
mpages = sorted(((1000 * sum(w.endswith("m") for w in words_of([n])) / max(1, len(words_of([n]))), n) for n in ALL), reverse=True)
R["S55-4 top ten pages for -m words per 1000"] = [(n, round(r, 1)) for r, n in mpages[:10]]

# ---- Haiku 5.5
R["H55-2 chol/daiin on f1v f2r f3r"] = rate(W("chol", "daiin"), pg("f1v", "f2r", "f3r"))
R["H55-2 chol/daiin on herbal pages f1-f66"] = rate(W("chol", "daiin"), [n for n in herb if fol(n)[0] <= 66])
R["H55-3 otal/okal/dar on f88-f102"] = rate(W("otal", "okal", "dar"), span("88r", "102v"))

# ---- Haiku 4.5
lastw, allw, lineend = [], [], [0, 0]
for p in pages:
    pl = [l for l in p.lines if l.kind[:1] == "P" and l.words]
    for i, l in enumerate(pl):
        allw += l.words
        lineend[1] += 1
        lineend[0] += l.words[-1] == "daiin"
        if l.ends_paragraph or i == len(pl) - 1 or (i + 1 < len(pl) and pl[i + 1].starts_paragraph):
            lastw.append(l.words[-1])
R["H45-4 daiin/dain as last word of a paragraph"] = {
    "paragraph_last_words": f"{sum(w in ('daiin', 'dain') for w in lastw)}/{len(lastw)}",
    "all_paragraph_words_pct": round(100 * sum(w in ('daiin', 'dain') for w in allw) / len(allw), 2)}
R["H45 (sect. 4) lines ending in daiin"] = f"{lineend[0]}/{lineend[1]}"
R["H45-5 words containing sal on pharma pages"] = rate(HAS("sal"), PHARMA)

# ---- Sonnet 4.6: zodiac labels unique within a wheel?
dup = {}
for n in ZOD + pg("f68r1", "f67r1", "f67r2"):
    lab = Counter(words_of([n], "L"))
    dup[n] = {"label_words": sum(lab.values()), "repeated": {w: c for w, c in lab.items() if c > 1}}
R["S46 zodiac and star labels repeated within a page"] = dup

R["H45-6 chol/shey on sky and zodiac pages f67r-f73v (claim: fewer)"] = rate(W("chol", "shey"), SKY)
R["O55-5 eo on the round charts alone (f67r1 f68r1 f68r2 f68r3)"] = rate(HAS("eo"), pg("f67r1", "f68r1", "f68r2", "f68r3"))
R["O55-7 ytaiin on the three fold-out text panels f86v3 f86v5 f86v6"] = rate(W("ytaiin"), pg("f86v3", "f86v5", "f86v6"))

R["held back and so not checkable (cited by a model)"] = missing(
    "f72r", "f99r", "f102r", "f80r", "f83r", "f105r", "f114r", "f116r")

# commonest words, open pages, all line kinds
cnt = Counter(words_of(ALL))
R["top 25 words, open pages"] = cnt.most_common(25)
R["total words, open pages"] = sum(cnt.values())

OUT.write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")
for k, v in R.items():
    print(k, "=>", v)
