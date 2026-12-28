"""Round 34, a second typed copy: the measuring and the rule. Nothing here opens a text; it works on the pages it is given.

The measuring programs are the frozen ones, imported unchanged: src/heldback_run.py, src/heldback2_core.py, src/paraend_ms.py.
What is new here is small: a chance test for the neighbour link (its frozen program gives only the size), and the rule for "holds".
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import heldback2_core as h2  # noqa: E402
import heldback_run as h1  # noqa: E402
import paraend_ms as pm  # noqa: E402
from fakebooks_read import ROOT, layout, split  # noqa: E402
from loader import glyphs  # noqa: E402

SHUFFLES, POURS, SEED2, ALPHA, SHARE = 10000, 2000, 20261229, 0.05, 0.5
HABITS = {"P3": "a line avoids the first sign of the line above", "P4": "pages have their own spelling settings",
          "H1a": "the two leaves of a folded sheet are alike", "T2": "labels share one opener", "T3": "labels avoid one opener",
          "T4": "label words are rare words", "T5": "ring text starts like labels", "T7": "one word opens paragraphs",
          "T8": "late plant pages lean to the recipe pages", "LINK": "neighbouring words are linked",
          "END": "paragraphs hardly ever end in a one-word line"}


def first_copy_sizes():
    """What the frozen programs gave on the same leaves of the first copy. Published results, read from their files."""
    a = json.loads((ROOT / "results/heldback_results.json").read_text(encoding="utf-8"))
    b = json.loads((ROOT / "results/heldback2_results.json").read_text(encoding="utf-8"))["results"]
    e = json.loads((ROOT / "results/paraend/ms_result.json").read_text(encoding="utf-8"))["main typed copy (ZL)"]
    return {"P3": 1 - a["primary"]["P3"]["value"], "P4": a["primary"]["P4"]["value"], **{t: b[t]["effect"] for t in
            ("H1a", "T2", "T3", "T4", "T5", "T7", "T8")}, "LINK": a["secondary"]["S8"]["B"] if "B" in a["secondary"]["S8"]
            else a["secondary"]["S8"]["value"]["B"], "END": 1 - e["observed"]["all 667"]["one"] / e["expected"]["all 667"]["one"]}


def with_page_facts(pages):
    """Only pages of the first copy's layout (the 4 sealed leaves are not in it), with section, style, scribe and sheet from there."""
    facts, out = {p["name"]: p for p in layout()}, []
    for p in pages:
        f = facts.get(p.name)
        if f is None:
            continue
        p.leaf, p.quire, p.bifolio, p.section, p.language, p.hand = (f[k] for k in ("leaf", "quire", "bifolio", "section", "language", "hand"))
        hands = {l["number"]: l["hands"] for l in f["lines"]}
        for l in p.lines:
            l.section, l.language = p.section, p.language
            l.hands = list(hands.get(l.number) or [p.hand])
            l.hand = l.hands[0]
        out.append(p)
    return out


def link(pages, shuffles):
    """The frozen size (M3, Currier B), and how often words shuffled inside their page are linked as strongly."""
    text = h1.TieText([p for p in pages if p.language == "B" and h1.para_lines(p)])
    rng, real = np.random.default_rng(SEED2), text.raw(text.word, text.at3)
    null = [text.raw(text.word[np.argsort(text.page + rng.random(text.n), kind="stable")], text.at3) for _ in range(shuffles)]
    return {"size": text.m3_m4(h1.SEEDS["S8"])[0], "p": h1.emp_p(null, real, "high"), "floor met": len(text.at3) >= 1000, "pairs": len(text.at3)}


def ends(pages, pours, ordinary=False):
    """One-word last lines of paragraphs of 3 lines or more, against text that simply runs out (the frozen pours)."""
    paras = []
    for p in pages:
        cur = []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 3 and (not ordinary or l.kind == "P0"):
                    paras.append((pm.group_of(p.section), p.name, [[pm.vwidth(w) for w in x.words] for x in cur]))
                cur = []
    if len(paras) < 100:
        return {"size": None, "p": 1.0, "floor met": False, "paragraphs": len(paras)}
    seen = pm.measure(paras)["all 667"]["one"]
    runs = [r["all 667"]["one"] for r in pm.free_pours(paras, reps=pours)]
    expected = sum(runs) / len(runs)
    return {"size": 1 - seen / expected, "p": h1.emp_p(runs, seen, "low"), "floor met": True, "paragraphs": len(paras),
            "one-word share": seen, "expected share": expected}


def measure(pages, shuffles=SHUFFLES, pours=POURS):
    """pages: loader pages -> {habit: size, p, floor met, ...}. The 21 leaves are tested; the end of paragraphs uses all pages."""
    pages = with_page_facts(pages)
    tested, others = split(pages)
    a = h1.stat_linestarts(tested, shuffles, h1.rng_for("P3"))
    b = h1.stat_pagetail(tested, shuffles, h1.rng_for("P4"))
    out = {"P3": {"size": 1 - a["value"] if "value" in a else None, "p": a.get("p", 1.0), "floor met": a["floor met"], "pairs": a["pairs"]},
           "P4": {"size": b.get("value"), "p": b.get("p", 1.0), "floor met": b["floor met"], "choices kept": b.get("choices kept")}}
    table = h2.read_table(ROOT / "data/structure/bifolios.tsv")
    got = h2.run_all(tested, others, table, glyphs, shuffles, SEED2, tests=["H1a", "T2", "T3", "T4", "T5", "T7", "T8"])
    for t, r in got.items():
        out[t] = {"size": r.get("effect"), "p": r["p"], "floor met": r["floor met"], "how many": r["size"]}
    out["LINK"], out["END"] = link(tested, min(shuffles, 2000)), ends(pages, pours)
    return h1.jsonable({h: out[h] for h in HABITS})


def judge(got, sizes):
    """lead: right direction, Holm-corrected chance 0.05 or less, at least half the first copy's size. nothing: under half the size
    and no sign of it even before correction (chance above 0.05). cannot tell: anything else."""
    fixed = h2.holm({h: got[h]["p"] if got[h]["floor met"] else 1.0 for h in HABITS})
    out = {}
    for h in HABITS:
        r, half = got[h], SHARE * sizes[h]
        if not r["floor met"] or r["size"] is None:
            v = "cannot tell"
        elif fixed[h] <= ALPHA and r["size"] >= half > 0:
            v = "lead"
        else:
            v = "nothing" if r["p"] > ALPHA and r["size"] < half else "cannot tell"
        out[h] = {"verdict": v, "corrected p": fixed[h], "share of the first copy's size": r["size"] / sizes[h] if r["size"] is not None and sizes[h] else None}
    return out
