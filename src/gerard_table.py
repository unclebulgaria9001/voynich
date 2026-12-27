"""Gerard proving ground: gather the step results into the degradation tables (GERARD-PROOF.md).

Run:  cd C:/projects/voynich && python -I src/gerard_table.py
Reads results/gerard_step_<step>.json and results/gerard_size_<step>.json; writes results/gerard_table.json and
prints the tables as Markdown.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import gerard_core as gc     # noqa: E402

R = ROOT / "results"


def fl(x):
    return "still found" if x else "lost"


def cells(d, rule):
    v = d["rules"][rule]
    ph = v["recipe_passes_holm_m7"]
    rec = v["recipe"]
    out = {
        "a. labels in own chapter's text (A_chap)": (ph["A_chap"], rec["A_chap"]),
        "a. same, row form: chapters inside a block (A_row)": (ph["A_row"], rec["A_row"]),
        "a. same, page form: printed pages (A_page)": (ph["A_page"], rec["A_page"]),
        "b. labels rarer than running text (B)": (ph["B_unseen"] or ph["B_atmost1"], rec["B_unseen"]),
        "c. labels in one chapter alike (ROWLAB row)": (v["rowlab_verdicts"]["row"] == "lead",
                                                        max((v["rowlab"][f"R_{m}"] for m in ("first", "last", "spell")),
                                                            key=lambda t: t["observed"] - t["null_mean"])),
        "c. labels on one block alike (ROWLAB page)": (v["rowlab_verdicts"]["page"] == "lead", v["rowlab"]["P_first"]),
        "c. next-door labels alike (ROWLAB neighbour)": (v["rowlab_verdicts"]["neighbour"] == "lead",
                                                         v["rowlab"]["N_last"]),
    }
    if rule == "L1":
        out["d. more woodcuts, more text (PICREC)"] = (d["d"]["found"], d["d"]["Q1_words"])
        out["e. a drawn thing has a word"] = (d["e"]["found"], d["e"])
        out["f. alike pictures share words"] = (d["f"]["found"], d["f"])
    return out


def num(t):
    for k in ("observed", "statistic", "statistic (mean best gap)", "statistic (rank correlation)"):
        if k in t:
            return f"{t[k]:.3f} vs {t['null_mean']:.3f}, p {t['p']:.4f}"
    return ""


def main():
    steps = [s for s in gc.STEPS if (R / f"gerard_step_{s}.json").exists()]
    data = {s: json.loads((R / f"gerard_step_{s}.json").read_text()) for s in steps}
    table = {}
    lines = []
    for rule in gc.RULES:
        rows = list(cells(data[steps[0]], rule))
        lines.append(f"\n### Rule {rule}\n")
        lines.append("| Test | " + " | ".join(steps) + " |")
        lines.append("|---|" + "---|" * len(steps))
        table[rule] = {}
        for r in rows:
            vals = [cells(data[s], rule)[r] for s in steps]
            table[rule][r] = {s: {"found": bool(v[0]), "numbers": num(v[1])} for s, v in zip(steps, vals)}
            lines.append(f"| {r} | " + " | ".join(fl(v[0]) for v in vals) + " |")
    lines.append("\n### Numbers (rule L1): the book's value vs the shuffles' average, and p\n")
    for r in table["L1"]:
        lines.append(f"- {r}: " + "; ".join(f"{s}: {table['L1'][r][s]['numbers']}" for s in steps))
    lines.append("\n### Labels never in any running text of the book\n")
    for rule in gc.RULES:
        lines.append(f"- {rule}: " + "; ".join(
            f"{s}: {data[s]['rules'][rule]['labels never in any running text'][2]:.3f}" for s in steps))
    size = {}
    for s in gc.STEPS:
        f = R / f"gerard_size_{s}.json"
        if f.exists():
            size[s] = json.loads(f.read_text())
    if size:
        lines.append("\n### Manuscript-sized draws: share of 100 draws found\n")
        ss = list(size)
        for rule in ("L1", "L2"):
            keys = list(size[ss[0]]["rules"][rule]["share of draws found"])
            lines.append(f"\nRule {rule}\n")
            lines.append("| Test | " + " | ".join(ss) + " |")
            lines.append("|---|" + "---|" * len(ss))
            for k in keys:
                lines.append(f"| {k} | " + " | ".join(
                    f"{size[s]['rules'][rule]['share of draws found'].get(k, 0):.2f}" for s in ss) + " |")
            k2 = "B: share of labels never in the 6,720-word running text (mean over draws)"
            lines.append(f"| B: share of labels never in running text | " + " | ".join(
                f"{size[s]['rules'][rule][k2]:.2f}" for s in ss) + " |")
    un = R / "gerard_unitnull.json"
    unit = json.loads(un.read_text()) if un.exists() else {}
    if unit:
        lines.append("\n### Claim A with the whole-text chance test (found if p <= 0.05 / 7)\n")
        for rule in gc.RULES:
            lines.append(f"\nRule {rule}\n")
            lines.append("| Test | " + " | ".join(steps) + " |")
            lines.append("|---|" + "---|" * len(steps))
            for k in ("A_chap", "A_row", "A_page"):
                lines.append(f"| {k} | " + " | ".join(
                    f"{fl(unit[s][rule][k]['found'])} ({unit[s][rule][k]['observed']:.3f} vs "
                    f"{unit[s][rule][k]['null_mean']:.3f})" for s in steps) + " |")
    out = {"steps": steps, "unitnull": unit, "step_names": {s: gc.STEP_NAMES[s] for s in steps}, "table": table,
           "size": {s: size[s]["rules"] for s in size}}
    (R / "gerard_table.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
