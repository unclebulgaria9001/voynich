"""Round 19, the salt loop: sum up the confirm stage of the proof (made-up books, frozen loop) -> salt_planted.json.

p mark = the lower of 0.05 and, over the five kinds of no-salt book, the smallest "largest p that at most 1 book in 20
reaches". Lead = p <= p mark and the named fall is at least
salt_core.FALL_FLOOR. Found = lead and the named combination has the planted type and source (or is exactly
equal to the planted one). Power for the verdict = found at medium salt, pooled over the loop's types.

    python -I src/salt_planted_summary.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import salt_core as sk

RESULTS = Path(__file__).resolve().parent.parent / "results"


def main():
    ch = json.loads((RESULTS / "salt_choice.json").read_text(encoding="utf-8"))
    cells = {p.stem.replace("salt_planted_confirm_", ""): json.loads(p.read_text(encoding="utf-8"))
             for p in sorted(RESULTS.glob("salt_planted_confirm_*.json"))}
    mark = sk.ALPHA
    for c in sk_nosalt(cells):
        ps = sorted(r["p"] for r in cells[c]["rows"])
        grid = [k / 100 for k in range(1, 6)]
        ok = [g for g in grid if sum(p <= g + 1e-9 for p in ps) <= 0.05 * len(ps)]
        mark = min(mark, max(ok) if ok else 0.0)
    out = {"what": "salt loop, planted proof on made-up books, confirm stage", "p mark": mark, "no salt": {},
           "salt": {}, "by source (strong and medium)": {}}
    for c in sk_nosalt(cells):
        R = cells[c]["rows"]
        lead = [r for r in R if sk.is_lead(r["p"], r["named"]["fall"], mark)]
        falls = [r["named"]["fall"] for r in R]
        out["no salt"][c] = {"books": len(R), "share p <= 0.05": mean(r["p"] <= 0.05 for r in R),
                             "p <= p mark, before the fall floor": sum(r["p"] <= mark + 1e-9 for r in R),
                             "highest fall of the named combination": round(max(falls), 2),
                             "lead": len(lead) / len(R), "leads that also pass the far check": sum(
                                 r["far_p"] <= 0.05 for r in lead)}
    med, src = [], {}
    for c, d in cells.items():
        if d["cell"] != "salt":
            continue
        R = d["rows"]
        L = [sk.is_lead(r["p"], r["named"]["fall"], mark) for r in R]
        out["salt"][c] = {"books": len(R), "lead": mean(L), "right source": mean(a and r["right_source"] for a, r in zip(L, R)),
                          "found": mean(a and r["right"] for a, r in zip(L, R)),
                          "leads that pass the far check": mean(r["far_p"] <= 0.05 for a, r in zip(L, R) if a)}
        for a, r in zip(L, R):
            if not d["noisy"] and d["strength"] != "weak":
                src.setdefault(r["planted"]["source"], []).append((a, a and r["right_source"], a and r["right"]))
            if not d["noisy"] and d["strength"] == "medium":
                med.append((a, a and r["right_source"], a and r["right"]))
    for s, v in src.items():
        out["by source (strong and medium)"][s] = {"books": len(v), "lead": mean(x[0] for x in v),
                                                   "right source": mean(x[1] for x in v), "found": mean(x[2] for x in v)}
    out["medium, pooled"] = {"books": len(med), "lead": mean(x[0] for x in med),
                             "right source": mean(x[1] for x in med), "found": mean(x[2] for x in med)}
    out["frozen loop"] = {"types": ch["types kept"], "sources": ch["sources kept"], "combinations": ch["combinations"],
                          "p mark": mark, "power for the verdict": out["medium, pooled"]["found"]}
    (RESULTS / "salt_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


def sk_nosalt(cells):
    return [c for c in cells if cells[c]["cell"] != "salt"]


def mean(x):
    x = [float(v) for v in x]
    return round(sum(x) / len(x), 3) if x else None


if __name__ == "__main__":
    main()
