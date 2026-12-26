"""Cycles test, step 2: the real tests A to F, as fixed in results/cycles_plan.json.

    python -I src/cycles_run.py A      (and B, C, D, E, F; then: summary)

Each part writes results/cycles_<part>.json; 'summary' applies Holm and the lead rule -> cycles_summary.json.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cycles_common import (CYCLE_LAGS, LABEL_LAGS, NAMED_LAGS, ROOT, SEED, TEXT_LAGS, alignments, holm,
                           label_lines, label_seqs, label_table, p_of, position_stats, save, scan,
                           sim_matrices, text_seqs, zodiac_and_others)
from cycles_common import fold_scan
from cycles_plant import f_seq

S_MAIN = 10000
S_CONTROL = 2000


def part_a(by):
    out = []
    for p in by["zodiac"]:
        runs, cur, before = [], 0, True
        for l in p.lines:
            if l.kind[:1] == "C":
                if cur or not before:
                    runs.append(cur)
                cur, before = 0, False
            elif l.kind[:1] == "L" and l.words:
                cur += 1
        if cur:
            runs.append(cur)
        labs = label_lines(p)
        out.append({"page": p.name, "label lines": len(labs), "label words": sum(len(l.words) for l in labs),
                    "labels with more than one word": sum(len(l.words) > 1 for l in labs),
                    "circle text lines": sum(l.kind[:1] == "C" for l in p.lines),
                    "label runs between circle lines (file order)": runs})
    return {"pages": out,
            "note": "open zodiac pages only; f72 (six zodiac pages) and f69 are held back and never loaded"}


def scans(seqs, lags, S, rng, tag, fold=False):
    out = []
    for sq in seqs:
        rows, skipped = (fold_scan if fold else scan)(sq, lags, S, rng)
        out.append({"test": tag, "feature": sq.name, "rows": rows, "lags not run (too few pairs)": skipped})
        print(tag, sq.name, len(rows), flush=True)
    return out


def part_b(by, rng):
    zt = label_table(by["zodiac"])
    return {"scans": scans(label_seqs(zt, "page"), LABEL_LAGS, S_MAIN, rng, "B page") +
            scans(label_seqs(zt, "runs"), LABEL_LAGS, S_MAIN, rng, "B runs"),
            "labels": sum(len(l) for _p, l in zt), "pages": [p.name for p, _ in zt]}


def part_c(by, rng):
    zt = label_table(by["zodiac"])
    groups = {}
    for i, (_p, labs) in enumerate(zt):
        groups.setdefault(len(labs), []).append(i)
    pairs = [(a, b) for g in groups.values() for x, a in enumerate(g) for b in g[x + 1:]]
    obs, nulls, ranks = {}, {}, {}
    for a, b in pairs:
        la = [d["signs"] for d in zt[a][1]]
        lb = [d["signs"] for d in zt[b][1]]
        n = len(la)
        al = alignments(n)
        ident = np.arange(n)[None, :]
        pa = np.argsort(rng.random((S_MAIN, n)), axis=1)
        pb = np.argsort(rng.random((S_MAIN, n)), axis=1)
        for m, M in sim_matrices(la, lb).items():
            f0, b0, sc = position_stats(M, ident, ident, al)
            ranks.setdefault(m, []).append(sc[0])
            for ver, o in (("as written", f0[0]), ("best turn", b0[0])):
                obs.setdefault((m, ver), []).append(float(o))
            f, bst = [], []
            for k in range(0, S_MAIN, 1000):
                x, y, _ = position_stats(M, pa[k:k + 1000], pb[k:k + 1000], al)
                f.append(x); bst.append(y)
            nulls.setdefault((m, "as written"), []).append(np.concatenate(f))
            nulls.setdefault((m, "best turn"), []).append(np.concatenate(bst))
    out = []
    for (m, ver), o in obs.items():
        nl = np.mean(np.array(nulls[(m, ver)]), axis=0)
        p, p_emp, z, mu = p_of(float(np.mean(o)), nl)
        row = {"test": "C", "feature": f"{m} {ver}", "observed": float(np.mean(o)), "shuffle_mean": mu,
               "z": z, "p": p, "p_empirical": p_emp}
        if ver == "as written":
            # rank of as-written lay-out among all 2n, per pair, and on the mean over pairs of equal size
            per_pair = [int((s > s[0] + 1e-12).sum()) + 1 for s in ranks[m]]
            row["rank of as-written among all turns, per pair (1 = best)"] = per_pair
            row["number of lay-outs per pair"] = [len(s) for s in ranks[m]]
            row["as-written ranks first everywhere"] = all(r == 1 for r in per_pair)
        out.append(row)
    return {"rows": out, "pairs": [[zt[a][0].name, zt[b][0].name] for a, b in pairs]}


def part_d(by, rng):
    seqs, top, names = text_seqs(by["balneological"])
    bt = label_table(by["balneological"])
    return {"text scans": scans(seqs, TEXT_LAGS, S_MAIN, rng, "D text") +
            scans(seqs, TEXT_LAGS, S_MAIN, rng, "D fold", fold=True),
            "top words are": "the section's 5 most frequent paragraph words (not printed: words are not the point)",
            "pages": names,
            "label scans": scans(label_seqs(bt, "page"), LABEL_LAGS, S_MAIN, rng, "D labels page") +
            scans(label_seqs(bt, "runs"), LABEL_LAGS, S_MAIN, rng, "D labels runs"),
            "label count": sum(len(l) for _p, l in bt)}


def part_e(by, rng):
    out = {}
    for sec in ("herbal", "stars"):
        seqs, _top, names = text_seqs(by[sec])
        out[sec] = {"text scans": scans(seqs, TEXT_LAGS, S_CONTROL, rng, f"E {sec}") +
                    scans(seqs, TEXT_LAGS, S_CONTROL, rng, f"E fold {sec}", fold=True), "pages": len(names)}
    pt = label_table(by["pharmaceutical"])
    out["pharmaceutical labels"] = {
        "scans": scans(label_seqs(pt, "page"), LABEL_LAGS, S_CONTROL, rng, "E pharma page") +
        scans(label_seqs(pt, "runs"), LABEL_LAGS, S_CONTROL, rng, "E pharma runs"),
        "labels": sum(len(l) for _p, l in pt)}
    fr = []
    for name, sec in (("pharmaceutical labels", "pharmaceutical"), ("bathing labels", "balneological")):
        t = label_table(by[sec])
        for n in (2, 3):
            rows, _ = scan(f_seq(t, n), [1], S_CONTROL, rng)
            fr.append({"test": "E F", "feature": f"{name}: share first {n} signs", "rows": rows})
    out["F controls"] = fr
    return out


def part_f(by, rng):
    zt = label_table(by["zodiac"])
    out = []
    for n in (2, 3):
        rows, _ = scan(f_seq(zt, n), [1], S_MAIN, rng)
        out.append({"test": "F", "feature": f"share first {n} signs", "rows": rows,
                    "note": "labels shorter than n signs left out"})
    return {"rows": out}


def peak_ok(lag):
    """Amended lead rule: 27-31, or a whole multiple of it (54-62)."""
    return 27 <= lag <= 31 or 54 <= lag <= 62


def load_part(x):
    return json.loads((ROOT / "results" / f"cycles_{x}.json").read_text(encoding="utf-8"))


def summary():
    b, c, d, e, f = (load_part(x) for x in "BCDEF")
    main = []                                   # (key, p, row)
    for s in b["scans"] + d["text scans"] + d["label scans"]:
        for r in s["rows"]:
            main.append(((s["test"], s["feature"], r["lag"]), r["p"], r))
    for r in c["rows"]:
        main.append((("C", r["feature"], None), r["p"], r))
    for s in f["rows"]:
        for r in s["rows"]:
            main.append((("F", s["feature"], None), r["p"], r))
    ctrl = []
    for sec in ("herbal", "stars"):
        for s in e[sec]["text scans"]:
            for r in s["rows"]:
                ctrl.append(((s["test"], s["feature"], r["lag"]), r["p"], r))
    for s in e["pharmaceutical labels"]["scans"] + e["F controls"]:
        for r in s["rows"]:
            ctrl.append(((s["test"], s["feature"], r["lag"]), r["p"], r))
    adj_main = holm([p for _k, p, _r in main])
    adj_all = holm([p for _k, p, _r in main + ctrl])
    for (k, p, r), a, a2 in zip(main, adj_main, adj_all[:len(main)]):
        r["holm_main"] = a
        r["holm_all"] = a2
    for (k, p, r), a2 in zip(ctrl, adj_all[len(main):]):
        r["holm_all"] = a2
    ctrl_p = {k: p for k, p, _r in ctrl}

    def control_ps(test, feature, lag):
        if test.startswith("B"):
            ver = test.split()[1]
            return [ctrl_p.get((f"E pharma {ver}", feature, lag))]
        if test.startswith("D labels"):
            ver = test.split()[2]
            return [ctrl_p.get((f"E pharma {ver}", feature, lag))]
        if test == "D text":
            return [ctrl_p.get((f"E {sec}", feature, lag)) for sec in ("herbal", "stars")]
        if test == "D fold":
            return [ctrl_p.get((f"E fold {sec}", feature, lag)) for sec in ("herbal", "stars")]
        return []

    scans_all = b["scans"] + d["text scans"] + d["label scans"]
    per_scan, leads, named = [], [], []
    for s in scans_all:
        rows = s["rows"]
        if not rows:
            per_scan.append({"test": s["test"], "feature": s["feature"], "lags tested": 0})
            continue
        top = max(rows, key=lambda r: r["z"])
        sig = [r["lag"] for r in rows if r["holm_main"] < 0.01]
        raw = [r["lag"] for r in rows if r["p"] < 0.01]
        entry = {"test": s["test"], "feature": s["feature"], "lags tested": len(rows),
                 "lags": [rows[0]["lag"], rows[-1]["lag"]], "highest z lag": top["lag"], "highest z": top["z"],
                 "lags raw p < 0.01": raw, "lags Holm p < 0.01": sig,
                 "cycle lags tested": [r["lag"] for r in rows if r["lag"] in CYCLE_LAGS]}
        for r in rows:
            if r["lag"] in NAMED_LAGS:
                entry[f"lag {r['lag']}"] = {"z": r["z"], "p": r["p"], "holm_main": r["holm_main"]}
        per_scan.append(entry)
        for r in rows:
            if r["lag"] in (7, 14) and r["holm_main"] < 0.01:
                named.append((s["test"], s["feature"], r["lag"]))
            if r["lag"] in CYCLE_LAGS and r["holm_main"] < 0.01:
                isolated = peak_ok(top["lag"]) and not any(
                    x["holm_main"] < 0.01 and not peak_ok(x["lag"]) for x in rows)
                cps = [x for x in control_ps(s["test"], s["feature"], r["lag"]) if x is not None]
                ok_ctrl = all(x >= 0.01 for x in cps)
                leads.append({"test": s["test"], "feature": s["feature"], "lag": r["lag"],
                              "isolated peak": isolated, "controls quiet": ok_ctrl, "control p": cps,
                              "is a lead": isolated and ok_ctrl})
    c_leads = [{"feature": r["feature"], "holm_main": r["holm_main"],
                "is a lead": r["holm_main"] < 0.01 and r.get("as-written ranks first everywhere", True)}
               for r in c["rows"]]
    f_ctrl = {s["feature"]: s["rows"][0]["p"] for s in e["F controls"] if s["rows"]}
    f_leads = []
    for s in f["rows"]:
        r = s["rows"][0]
        n = s["feature"][-7]
        cp = f_ctrl.get(f"pharmaceutical labels: share first {n} signs")
        f_leads.append({"feature": s["feature"], "observed": r["observed"], "shuffle_mean": r["shuffle_mean"],
                        "p": r["p"], "holm_main": r["holm_main"], "control p (pharmaceutical)": cp,
                        "is a lead": r["holm_main"] < 0.01 and (cp is None or cp >= 0.01)})
    raw_main = sum(p < 0.01 for _k, p, _r in main)
    raw_ctrl = sum(p < 0.01 for _k, p, _r in ctrl)
    out = {"tests in main family": len(main), "control tests": len(ctrl), "all tests": len(main) + len(ctrl),
           "main: raw p < 0.01": raw_main, "main: Holm p < 0.01": sum(a < 0.01 for a in adj_main),
           "controls: raw p < 0.01": raw_ctrl, "all: Holm p < 0.01 (main + controls)": sum(a < 0.01 for a in adj_all),
           "scan summaries": per_scan, "cycle-lag candidates (Holm p < 0.01 at 28-30)": leads,
           "lags 7 or 14 with Holm p < 0.01": named, "C": c_leads, "F": f_leads,
           "leads": [x for x in leads if x["is a lead"]] + [x for x in c_leads if x["is a lead"]] +
           [x for x in f_leads if x["is a lead"]]}
    for sec in ("herbal", "stars"):
        out[f"control {sec}: lags raw p < 0.01 per feature"] = {
            f"{s['test']} {s['feature']}": [r["lag"] for r in s["rows"] if r["p"] < 0.01]
            for s in e[sec]["text scans"]}
    out["control pharmaceutical labels: lags raw p < 0.01 per scan"] = {
        f"{s['test']} {s['feature']}": [r["lag"] for r in s["rows"] if r["p"] < 0.01]
        for s in e["pharmaceutical labels"]["scans"]}
    print(save("cycles_summary.json", out))
    print(json.dumps({k: v for k, v in out.items() if k not in ("scan summaries",)}, indent=1)[:6000])


def main():
    part = sys.argv[1]
    if part == "summary":
        return summary()
    _pages, by = zodiac_and_others()
    rng = np.random.default_rng(SEED + ord(part))
    fn = {"A": lambda: part_a(by), "B": lambda: part_b(by, rng), "C": lambda: part_c(by, rng),
          "D": lambda: part_d(by, rng), "E": lambda: part_e(by, rng), "F": lambda: part_f(by, rng)}[part]
    print(save(f"cycles_{part}.json", fn()))


if __name__ == "__main__":
    main()
