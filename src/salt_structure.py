"""Round 19, the salt loop (SALT-PLAN.md): STRUCTURE ONLY.

Writes data/salt/salt_structure.json with what the loop needs to know about the real book that is not its score:

  * the usable leaves (same rule as the sheet test, sheet_core.usable) and their strata (section, Currier style,
    scribe), keeping only strata with at least MIN_LEAVES usable leaves;
  * for each leaf: gathering, sheet, sheet number from the outside, depth from the centre fold, folio number, the
    other leaf of its sheet; for each of its pages: the number of paragraph lines and, for each paragraph, its number
    of words (counts only, no word is stored);
  * the three fixed sign orders for the disc and table transformations, for each Currier style:
      freq   the 20 commonest signs of the style's pooled open paragraph text, commonest first
      f57v   the signs of the 17-sign string on folio 57 verso, in the order they first appear there, kept only if
             they are among the style's 20 commonest signs; then the rest of the 20 in frequency order
      eva    the same 20 signs in the alphabetical order of their EVA spelling
    and the style's full frequency ranking of all signs (used to turn a first sign into a number);
  * the star counts typed from results/relay/NOTES.md, pass 6 (data/salt/star_counts.tsv).

No statistic of the salt loop is computed here, and nothing here compares one leaf with another.
Held-back leaves are never loaded: load() returns open pages only.

    python -I src/salt_structure.py
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_core as sc
import sheet_structure as ss
from loader import ROOT, glyphs, held_back_leaves, load

OUT = ROOT / "data/salt/salt_structure.json"
STARS = ROOT / "data/salt/star_counts.tsv"
MIN_LEAVES = 6
K = 20


def paragraphs_of(page):
    """Paragraph lines of one page -> list of paragraphs, each a list of words (in reading order)."""
    paras = []
    for l in page.lines:
        if l.kind[:1] != "P":
            continue
        ws = [w for w in l.words if w]
        if not paras or l.starts_paragraph:
            paras.append([])
        paras[-1].extend(ws)
    return [p for p in paras if p]


def f57v_string(pages):
    """The 17-item sign string on folio 57 verso: the circle line made mostly of one-sign items; its first 17 items."""
    page = next(p for p in pages if p.name == "f57v")
    best = None
    for l in page.lines:
        if not l.words:
            continue
        short = sum(len(glyphs(w)) <= 2 for w in l.words) / len(l.words)
        if len(l.words) >= 34 and (best is None or short > best[0]):
            best = (short, l)
    items = best[1].words[:17]
    return items, [g for w in items for g in glyphs(w)]


def main():
    pages = load()                                      # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    leaves, mismatches = ss.build_leaves(pages)
    use = [l for l in leaves if sc.usable(l)]
    strata = {}
    for l in use:
        strata.setdefault("/".join((l["section"], l["language"], l["hand"])), []).append(l["leaf"])
    strata = {k: v for k, v in strata.items() if len(v) >= MIN_LEAVES}
    keep = {x for v in strata.values() for x in v}
    by_leaf = {}
    for p in pages:
        by_leaf.setdefault(p.leaf, []).append(p)

    # sign orders, per style, from pooled open paragraph text (counts of signs only)
    counts = {"A": Counter(), "B": Counter()}
    for p in pages:
        if p.language in counts:
            for l in p.lines:
                if l.kind[:1] == "P":
                    for w in l.words:
                        if w:
                            counts[p.language].update(glyphs(w))
    items, f57 = f57v_string(pages)
    orders, ranking = {}, {}
    for s, c in counts.items():
        rank = [g for g, _ in sorted(c.items(), key=lambda t: (-t[1], t[0]))]
        top = rank[:K]
        first = []
        for g in f57:
            if g in top and g not in first:
                first.append(g)
        orders[s] = {"freq": top, "f57v": first + [g for g in top if g not in first], "eva": sorted(top)}
        ranking[s] = rank

    stars = {}
    with STARS.open(encoding="utf-8") as f:
        for r in csv.DictReader((x for x in f if not x.startswith("#")), delimiter="\t"):
            stars["f" + r["page"]] = int(r["stars"])

    table = ss.read_table()
    out_leaves = []
    for l in use:
        if l["leaf"] not in keep:
            continue
        row = table[l["leaf"]]
        n_sheets = int(row["leaves_in_quire"]) // 2
        sheet_no = int(row["sheet_in_quire"])
        pgs = []
        for p in sorted(by_leaf[l["leaf"]], key=lambda q: q.name):
            paras = paragraphs_of(p)
            if not paras:
                continue
            pgs.append({"page": p.name,
                        "lines": sum(1 for x in p.lines if x.kind[:1] == "P" and x.words),
                        "paragraph_words": [len(x) for x in paras],
                        "stars": stars.get(p.name)})
        out_leaves.append({"leaf": l["leaf"], "stratum": "/".join((l["section"], l["language"], l["hand"])),
                           "style": l["language"], "quire": l["quire"], "sheet": l["sheet"],
                           "conjugate": l["conjugate"], "position_in_quire": l["position_in_quire"],
                           "sheet_no": sheet_no, "depth": n_sheets - sheet_no + 1,
                           "folio": int(re.match(r"f(\d+)", l["leaf"]).group(1)), "pages": pgs})
    doc = {"what": "salt loop (SALT-PLAN.md), structure only: units, strata, positions, counts of lines, paragraphs "
                   "and words, sign orders. No score of the salt loop on any real unit.",
           "header mismatches": mismatches, "min leaves per stratum": MIN_LEAVES,
           "strata": strata, "leaves": out_leaves, "orders": orders, "ranking": ranking,
           "f57v items": items, "f57v signs": f57,
           "star counts source": "results/relay/NOTES.md pass 6, table 1b (typed into data/salt/star_counts.tsv)"}
    OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=True), encoding="utf-8")
    print("strata:", {k: len(v) for k, v in strata.items()}, "leaves:", len(out_leaves))
    print("f57v signs:", f57)
    for s in orders:
        print(s, orders[s])


if __name__ == "__main__":
    main()
