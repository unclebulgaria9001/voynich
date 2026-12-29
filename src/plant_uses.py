"""What were these plants used for, and would the use show in the words of a page? Real printed herbals only, never the manuscript.

    python -I src/plant_uses.py

Uses come from Gerard's herbal (1633). The pages come from another book, Culpeper's herbal: the "virtues" part of one entry is one page, cut to
80 words. That is kinder than the manuscript: plain English, right names, and only the part about use.
Score: how much more alike (shared words, rare ones count more) are pages of plants with the same use than other pages? Compared with
1,000 shuffles of the uses. Repeated with some plants given a wrong name, as may be so for the manuscript.
"""
import json
import random
import re
from collections import Counter
from math import log
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USES = {"purges": r"purg\w*|vomit\w*|loosen\w*", "wounds": r"wound\w*|vlcers?|ulcers?|sores?", "sleep or poison": r"sleep\w*|poyson\w*|poison\w*|venom\w*",
        "urine and stone": r"vrine|urine|kidn\w+|stone", "cough and chest": r"cough\w*|lungs?|brest|chest", "swellings": r"swell\w*|tumou?rs?|inflam\w*",
        "women's courses": r"termes|courses|menstru\w*|matrix|mother", "stops bleeding": r"bloud|blood|bleed\w*|flix|flux\w*"}
HEAD = r"\n{2,} {2,}([A-Z][A-Z ,’-]{2,60})[.]\n"
DO = {"boil": r"boil\w*|boyl\w*|decoct\w*|seeth\w*|sodden", "crush": r"stamp\w*|bruis\w*|beat\w*|pound\w*|powder\w*", "drink": r"drunk\w*|drink\w*|dranke?",
      "lay on": r"applied|laid|plaister\w*|pultis\w*|anoint\w*|ointment\w*"}
PART = {"root": r"roots?", "leaf": r"lea[uv]e?s|leafe?", "seed": r"seeds?", "flower": r"flou?w?e?r?e?s"}


def rate(text, table):
    n = max(1, len(text.split()))
    return {k: len(re.findall(rf"\b(?:{p})\b", text, re.I)) / n for k, p in table.items()}


def gerard():
    out = []
    for c in json.loads((ROOT / "data/herbal/gerard1633_parsed.json").read_text(encoding="utf-8"))["chapters"]:
        text = " ".join(p[1] for p in c["parts"])
        out.append((c["title"], " ".join(f[1] for f in c["figures"]), text))
    return out


def culpeper():
    text = (ROOT / "data/lists_raw/pg49513.txt").read_text(encoding="utf-8", errors="replace").replace("\r", "")
    parts = re.split(HEAD, text)
    return {re.sub(r"\s+", " ", h).strip(): b for h, b in zip(parts[1::2], parts[2::2]) if "Government and virtues" in b or "virtues" in b.lower()}


def alike(pages):
    df = Counter(w for p in pages for w in set(p))
    n = len(pages)
    sets = [set(p) for p in pages]
    w = {x: log(n / c) for x, c in df.items()}
    m = [[0.0] * n for _ in pages]
    size = [sum(w[x] ** 2 for x in s) ** .5 or 1 for s in sets]
    for i in range(n):
        for j in range(i):
            m[i][j] = m[j][i] = sum(w[x] ** 2 for x in sets[i] & sets[j]) / size[i] / size[j]
    return m


def test(m, use, rng, times=1000):
    n = len(m)

    def gap(u):
        a = [m[i][j] for i in range(n) for j in range(i) if u[i] == u[j]]
        b = [m[i][j] for i in range(n) for j in range(i) if u[i] != u[j]]
        return sum(a) / max(1, len(a)) - sum(b) / max(1, len(b))
    real, u, beat = gap(use), use[:], 0
    for _ in range(times):
        rng.shuffle(u)
        beat += gap(u) >= real
    return (beat + 1) / (times + 1)


if __name__ == "__main__":
    book = gerard()
    allv = [rate(v, USES) for _, _, v in book if len(v.split()) > 60]
    usual = {k: sum(r[k] for r in allv) / len(allv) for k in USES}

    def main_use(v):
        r = rate(v, USES)
        return max(USES, key=lambda k: r[k] / usual[k])
    import plant_votes
    seen, rows = set(), []
    for r in plant_votes.ranked()[0]:
        g = r["plant"]
        if r["voices"] < 2 or r["american"] or g in seen:
            continue
        seen.add(g)
        hit = [v for t, f, v in book if re.search(rf"\b{g[:-2]}\w*", f, re.I) and len(v.split()) > 40]
        if not hit:
            rows.append((r["page"], g, r["english"], "not found in Gerard", "", ""))
            continue
        v = " ".join(hit)
        top = lambda t: ", ".join(k for k, x in sorted(rate(v, t).items(), key=lambda q: -q[1])[:2] if x)
        rows.append((r["page"], g, r["english"], main_use(v), top(PART), top(DO)))
    for x in rows:
        print(" | ".join(x))
    print("uses:", Counter(x[3] for x in rows))
    # the check: uses from Gerard, words from Culpeper
    pages = []
    for h, b in culpeper().items():
        name = re.sub(r"\W+", " ", h.split(",")[0].split(" OR ")[0]).strip().lower()
        hit = [v for t, f, v in book if re.search(rf"\b{re.escape(name[:7])}", t, re.I) and len(v.split()) > 40]
        v = re.split(r"virtues", b, maxsplit=1, flags=re.I)[1]
        words = re.findall(r"[a-z]+", v.lower())
        if hit and len(words) >= 80:
            pages.append((h, main_use(" ".join(hit)), words[:80], set(name.split())))
    print(len(pages), "plants in both herbals;", Counter(p[1] for p in pages))
    rng = random.Random(4801)
    for size in (44, len(pages)):
        for wrong in (0, .5):
            low = 0
            for _ in range(40):
                pick = rng.sample(pages, min(size, len(pages)))
                use = [p[1] for p in pick]
                bad = rng.sample(range(len(pick)), int(wrong * len(pick)))
                new = [use[i] for i in bad]
                rng.shuffle(new)
                for i, u in zip(bad, new):
                    use[i] = u
                low += test(alike([p[2] for p in pick]), use, rng, 200) <= .05
            print(f"{len(pick)} pages, {wrong:.0%} of the names wrong: seen in {low} of 40 tries (2 expected by luck)")
