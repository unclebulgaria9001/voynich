"""Picture-count recipe tests: build and check the join between the two picture counts and the typed copy.

STRUCTURE ONLY. The typed side comes from results/recipe_structure.json (counts and lengths only, made from open pages
for RECIPE-PLAN.md): label runs with their label counts, and paragraphs with their LINE counts. Paragraph word counts
are not written anywhere by this script. No word is compared with anything and no Q1 to Q3 statistic is worked out.

It also checks that the real run's page reader (picrec_real.typed_from_pages) gives the same shape on stand-in pages
built from the structure file.

Writes results/picrec_join.json.

    python -I src/picrec_join.py
"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import picrec_core as pc
import picrec_real
from loader import ROOT

RESULTS = ROOT / "results"
STRUCT = RESULTS / "recipe_structure.json"
COUNTS = {c: RESULTS / "blindcount" / f"counter_{c}.json" for c in pc.COUNTERS}


def typed_shapes(struct):
    out = {}
    for name, d in struct["pages"].items():
        lines = [(l["kind"], l["words"], l["starts_par"], l["ends_par"]) for l in d["line order"]]
        out[name] = pc.shape_only(pc.typed_structure(lines))
    return out


def stand_in_pages(struct):
    return [SimpleNamespace(name=name, lines=[
        SimpleNamespace(kind=l["kind"], words=["o"] * l["words"], starts_paragraph=l["starts_par"],
                        ends_paragraph=l["ends_par"]) for l in d["line order"]])
            for name, d in struct["pages"].items()]


def main():
    struct = json.loads(STRUCT.read_text(encoding="utf-8"))
    counts = {c: pc.read_counter(p) for c, p in COUNTS.items()}
    typed = typed_shapes(struct)
    dry = {k: pc.shape_only(v) for k, v in picrec_real.typed_from_pages(stand_in_pages(struct)).items()}
    assert dry == typed, "the real script's reader gives a different shape"
    table, checks = pc.build_join(counts, typed)

    # agreement of line counts (typed paragraph lines against the counter's text block lines)
    def tally(rows):
        return {"checks": len(rows), "same": sum(r["typed lines"] == r["counter lines"] for r in rows),
                "off by one": sum(abs(r["typed lines"] - r["counter lines"]) == 1 for r in rows),
                "off by more": sum(abs(r["typed lines"] - r["counter lines"]) > 1 for r in rows)}
    single = [r for r in checks if not r["columns"]]
    cols = [r for r in checks if r["columns"]]
    # labels against drawings
    lab = []
    for r in table:
        for c in r["counted by"]:
            lab.append({"page": r["page"], "group": r["group"], "counter": c, "typed plant labels": r["typed plant labels"],
                        "drawings": r[f"drawings ({c})"],
                        "drawings with a word beside (yes)": r[f"drawings with a word beside, yes ({c})"]})
    units = pc.q1_units(counts)
    out = {
        "what": "join of the two picture counts to the typed copy (PICREC-PLAN.md). Structure only: label counts and "
                "paragraph line counts; no paragraph word count, no statistic.",
        "panel to page": {f"{f} panel {k + 1}": p for (f, k), p in pc.PANEL_PAGE.items()},
        "counter folio guesses": {c: {p: v["folio guess"] for p, v in counts[c].items()} for c in pc.COUNTERS},
        "typed shape (label runs; paragraph lines)": typed,
        "join table": table,
        "line checks": checks,
        "line agreement, single-column blocks": tally(single),
        "line agreement, blocks in side-by-side columns": tally(cols),
        "labels against drawings": lab,
        "groups where typed labels equal drawings with a word beside": {
            c: sum(1 for x in lab if x["counter"] == c and x["typed plant labels"] == x["drawings with a word beside (yes)"])
            for c in pc.COUNTERS},
        "groups compared": {c: sum(1 for x in lab if x["counter"] == c) for c in pc.COUNTERS},
        "Q1 units": [{"page": p, "group": g + 1, "drawings (one)": d["one"], "drawings (two)": d["two"],
                      "typed paragraphs": [x + 1 for x in paras]} for p, g, d, paras in units],
        "Q1 counts": {"units": len(units), "pages": len(pc.q1_pages(counts)),
                      "pages that vary in drawings": {c: pc.Q1([u[0] for u in units]).n_informative_pages(
                          [u[2][c] for u in units]) for c in pc.COUNTERS},
                      "rows of drawings behind the units": sum(len(pc.JOIN[p]["groups"][g]["rows"]) for p, g, _, _ in units),
                      "drawings behind the units": {c: sum(u[2][c] for u in units) for c in pc.COUNTERS},
                      "arrangements in the exact null": int(len(pc.Q1([u[0] for u in units]).perms))},
        "Q2 counts": pc.q2_counts(counts),
        "Q3 counts": pc.q3_counts(counts, typed),
    }
    (RESULTS / "picrec_join.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("line agreement single:", out["line agreement, single-column blocks"])
    print("line agreement columns:", out["line agreement, blocks in side-by-side columns"])
    print("labels == labelled drawings:", out["groups where typed labels equal drawings with a word beside"],
          "of", out["groups compared"])
    print("Q1 counts:", out["Q1 counts"])
    print("Q2 counts:", json.dumps(out["Q2 counts"], indent=1))
    print("Q3 counts:", json.dumps(out["Q3 counts"], indent=1))


if __name__ == "__main__":
    main()
