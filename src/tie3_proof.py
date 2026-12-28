"""TIE3: prove the width tests on made-up texts only, and fix their pass marks.

    python -I src/tie3_proof.py              # tune, make all texts, write results/tie3_raw.json, then analyse
    python -I src/tie3_proof.py --analyse    # analyse results/tie3_raw.json again (marks, error rates)
    python -I src/tie3_proof.py --redo-hx-mixtures   # rebuild the six changed-habit mixtures (fault in run 1)

Nothing here is computed on real word pairs. The manuscript gives only its layout (tie3_gen.Layout).

Steps
1. Tune each kind on two tuning texts (seeds 9001, 9002): the y-then-q link over sure spaces is set to 1.68 times
   chance (TIE.md). Kinds that fade (habit, reverse cause) are also set so that, split at the middle width, the
   link is 1.72 in the narrow half and 1.52 in the wide half (GAPS.md, Currier B, both halves of the leaves averaged:
   a fall of 0.124 on a log scale).
2. Make 40 texts of each kind. Seeds 1-20: CALIBRATION half (marks). Seeds 21-40: TEST half (error rates).
   Every text is scored twice: FULL size (all sure spaces) and REDUCED size (only the spaces with a measured width).
3. Background habits: the main texts use the TIE.md sizes (strength 1). Texts of six kinds are also made with
   strength 0, 0.5 and 2 (test seeds only), and scored with the marks fixed at strength 1.
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np

from loader import ROOT
from tie3_core import all_stats
from tie3_gen import Layout, Maker3

RAW = ROOT / "results/tie3_raw.json"
OUT = ROOT / "results/tie3_proof.json"
TARGET = 1219 / 725
TARGET_FADE = float(np.log(1.72 / 1.52))
CAL, TEST = list(range(1, 21)), list(range(21, 41))
TUNE_SEEDS = (9001, 9002)
SHARES = (25, 50, 75)
BG_KINDS = ("none", "R", "P", "Hc", "Hx", "revP")
BG_LEVELS = (0.0, 0.5, 2.0)

_MK = None


def _init():
    global _MK
    _MK = Maker3(Layout())


def quick(lines, widths):
    """Link over sure spaces, and the log fall of the link from the narrow to the wide half (global middle)."""
    y, q, w = [], [], []
    for line, wl in zip(lines, widths):
        for k in range(len(line) - 1):
            if not np.isnan(wl[k]):
                y.append(line[k][-1] == "y"); q.append(line[k + 1][0] == "q"); w.append(wl[k])
    y, q, w = np.array(y), np.array(q), np.array(w)
    nar = w < np.median(w)

    def lk(s):
        return (y[s] & q[s]).sum() * s.sum() / max(y[s].sum() * q[s].sum(), 1)
    every = np.ones(len(y), dtype=bool)
    return float(lk(every)), float(np.log(lk(nar)) - np.log(lk(~nar)))


def measure(mk, kw):
    out = [quick(*mk.make(np.random.default_rng(s), **kw)) for s in TUNE_SEEDS]
    return float(np.mean([o[0] for o in out])), float(np.mean([o[1] for o in out]))


def bisect(f, lo, hi, target, steps=11):
    """f rises with its argument. Returns the argument where f hits the target (clipped to [lo, hi])."""
    flo, fhi = f(lo), f(hi)
    if fhi < target:
        return hi
    if flo > target:
        return lo
    for _ in range(steps):
        mid = (lo + hi) / 2
        if f(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def settings(mk):
    s = {"none": {}}
    base = measure(mk, {})[0]
    s["P"] = {"K": bisect(lambda v: measure(mk, {"K": v})[0], 1.0, 8.0, TARGET)}
    mR = bisect(lambda v: measure(mk, {"rate": 0.5, "m": v})[0], -0.9, 1.0, TARGET)
    s["R"] = {"rate": 0.5, "m": mR}

    def habit_tune(kind):
        def build(A, B):
            return {"hc": (A, B, 1.0)} if kind == "Hc" else {"hx": (A, B, 1.0), "m": mR}

        def level(B):
            hi = 4.0 if kind == "Hc" else 1.0
            return bisect(lambda A: measure(mk, build(A, B))[0], 0.0, hi, TARGET, steps=9)

        def fall(B):
            return measure(mk, build(level(B), B))[1]
        B = bisect(fall, 0.0, 3.0 if kind == "Hc" else 1.5, TARGET_FADE, steps=8)
        return build(level(B), B)
    s["Hc"] = habit_tune("Hc")
    s["Hx"] = habit_tune("Hx")
    for base_kind in ("R", "P"):
        kw = s[base_kind]
        d = bisect(lambda v: measure(mk, {**kw, "delta": v})[1], 0.0, 2.0, TARGET_FADE, steps=9)
        s["rev" + base_kind] = {**kw, "delta": d}
    A_c, B_c = s["Hc"]["hc"][:2]
    A_x, B_x = s["Hx"]["hx"][:2]
    first = {"R": lambda v: {"rate": v}, "Hc": lambda v: {"hc": (A_c, B_c, v)}, "Hx": lambda v: {"hx": (A_x, B_x, v)}}
    second = {"Hc": lambda v: {"hc": (A_c, B_c, v)}, "Hx": lambda v: {"hx": (A_x, B_x, v)}, "P": lambda v: {"K": v}}
    hi1 = {"R": 1.0, "Hc": 1.5, "Hx": 1.5}
    hi2 = {"Hc": 3.0, "Hx": 3.0, "P": 8.0}
    lo2 = {"Hc": 0.0, "Hx": 0.0, "P": 1.0}
    for a, b in (("R", "Hc"), ("R", "P"), ("Hc", "P")):
        for share in SHARES:
            part = base + share / 100 * (TARGET - base)
            v1 = bisect(lambda v: measure(mk, first[a](v))[0], 0.0, hi1[a], part, steps=9)
            kw1 = first[a](v1)
            v2 = bisect(lambda v: measure(mk, {**kw1, **second[b](v)})[0], lo2[b], hi2[b], TARGET, steps=9)
            s[f"{a}+{b} {share}"] = {**kw1, **second[b](v2)}
    s.update(changed_habit_mixtures(mk, s))
    return s, base


def changed_habit_mixtures(mk, s):
    """Mixtures with the changed habit. Changing cannot raise the link far without un-q'ing underneath (the chance
    saturates at 1), so these are built with the pure kinds' own un-q'ing:
      R+Hx at share x (share of rule): change chance 0.5*x/100 + (1 - x/100) * habit chance(w), un-q'ing m of R;
      Hx+P at share x (share of habit): change chance x/100 * habit chance(w), un-q'ing x/100 * m, and the picking
      pull K tuned to bring the link to its target."""
    out = {}
    A, B, _ = s["Hx"]["hx"]
    m = s["R"]["m"]
    for share in SHARES:
        x = share / 100
        out[f"R+Hx {share}"] = {"rate": 0.5 * x, "hx": (A, B, 1 - x), "m": m}
        kw = {"hx": (A, B, x), "m": x * m}
        K = bisect(lambda v: measure(mk, {**kw, "K": v})[0], 1.0, 8.0, TARGET, steps=9)
        out[f"Hx+P {share}"] = {**kw, "K": K}
    return out


def redo_changed_habit_mixtures():
    """Replace the six changed-habit mixture kinds in results/tie3_raw.json (built wrongly in the first run)."""
    raw = json.loads(RAW.read_text(encoding="utf-8"))
    mk = Maker3(Layout())
    new = changed_habit_mixtures(mk, raw["settings"])
    for k, kw in new.items():
        print(k, json.dumps(kw), [round(v, 3) for v in measure(mk, kw)], flush=True)
    raw["first-run settings, replaced"] = {k: raw["settings"][k] for k in new}
    raw["settings"].update(new)
    raw["rows"] = [r for r in raw["rows"] if r["kind"] not in new]
    jobs = [(k, kw, seed, 1.0) for k, kw in new.items() for seed in CAL + TEST]
    with Pool(14, initializer=_init) as pool:
        raw["rows"] += list(pool.imap_unordered(job, jobs, chunksize=2))
    RAW.write_text(json.dumps(raw) + "\n", encoding="utf-8", newline="\n")
    print("redone", len(jobs), "texts", flush=True)


def job(args):
    kind, kw, seed, bg = args
    x, w = _MK.make(np.random.default_rng([seed, 17]), bg=bg, **kw)
    lay = _MK.lay
    use = [~np.isnan(m) for m in lay.measured]
    return {"kind": kind, "seed": seed, "bg": bg,
            "full": all_stats(x, w, lay.pages, None, seed=seed),
            "reduced": all_stats(x, w, lay.pages, use, seed=seed)}


def run():
    t0 = time.time()
    lay = Layout()
    mk = Maker3(lay)
    s, base = settings(mk)
    print("settings", round(time.time() - t0), "s", json.dumps(s), flush=True)
    for k, kw in s.items():
        print(k, [round(v, 3) for v in measure(mk, kw)], flush=True)
    jobs = [(k, kw, seed, 1.0) for k, kw in s.items() for seed in CAL + TEST]
    jobs += [(k, s[k], seed, bg) for k in BG_KINDS for bg in BG_LEVELS for seed in TEST]
    with Pool(14, initializer=_init) as pool:
        rows = []
        for i, r in enumerate(pool.imap_unordered(job, jobs, chunksize=2)):
            rows.append(r)
            if i % 100 == 0:
                print(i, "of", len(jobs), round(time.time() - t0), "s", flush=True)
    RAW.write_text(json.dumps({"settings": s, "no-pull link": base, "layout": lay.counts(), "rows": rows}) + "\n",
                   encoding="utf-8", newline="\n")
    print("made", len(rows), "texts", round(time.time() - t0), "s", flush=True)


# ---------------- analysis ----------------

NO_FADE = ("none", "R", "P", "R+P 25", "R+P 50", "R+P 75")
PURE_HABIT = ("Hc", "Hx")
REVERSE = ("revR", "revP")
FADE_CHOSEN = ("Hc", "R+Hc 50", "Hc+P 50")                 # the part that fades is chosen
FADE_CHANGED = ("Hx", "R+Hx 50", "Hx+P 50")                # the part that fades is changed
NO_CHANGE = ("none", "P", "Hc", "Hc+P 50", "revP")         # nothing is changed anywhere
ONLY_CHANGE = ("R", "Hx", "R+Hx 50", "revR")                # everything is changed


def verdict(v, hi, lo, up=True):
    """up: large values mean 'lead'. Marks hi (lead beyond) and lo (nothing beyond)."""
    if not up:
        v, hi, lo = -v, -hi, -lo
    return "lead" if v > hi else ("nothing" if v < lo else "cannot tell")


def analyse():
    raw = json.loads(RAW.read_text(encoding="utf-8"))
    rows = raw["rows"]
    kinds = list(raw["settings"])

    def get(kind, seeds, size, key, bg=1.0):
        return np.array([r[size][key] for r in rows if r["kind"] == kind and r["seed"] in seeds and r["bg"] == bg])

    def fraction_fading(kind, seeds, size, bg=1.0):
        tn = get(kind, seeds, size, "theta_narrow", bg)
        tw = get(kind, seeds, size, "theta_wide", bg)
        return (tn - tw) / np.maximum(tn, 1e-3)

    report = {"layout": raw["layout"], "settings": raw["settings"], "no-pull link": raw["no-pull link"],
              "targets": {"link": TARGET, "narrow half": 1.72, "wide half": 1.52}, "sizes": {}}
    tests = {
        # name: (statistic, kinds that must not say lead, kinds that must not say nothing, large = lead?)
        "1 fade (does part of the link fade with width?)": ("fade_z", NO_FADE, PURE_HABIT + REVERSE, True),
        "2 neighbour (width follows the word?)": ("nb_gamma_z", PURE_HABIT, REVERSE, True),
        "3 family difference (is the fading part changed?)": ("fam_diff", FADE_CHOSEN, FADE_CHANGED, True),
        "4 family overall, calibrated (changed?)": ("fam_all_cal", NO_CHANGE, ONLY_CHANGE, True),
        "4b family overall, raw tie2 figure (changed?)": ("fam_all_dll", NO_CHANGE, ONLY_CHANGE, True),
    }
    for size in ("full", "reduced"):
        block = {"pairs": float(np.mean([r[size]["pairs"] for r in rows])),
                 "pairs with a neighbour": float(np.mean([r[size]["nb_pairs"] for r in rows])), "tests": {}}
        for name, (key, no_lead, no_nothing, up) in tests.items():
            cal_nl = np.concatenate([get(k, CAL, size, key) for k in no_lead])
            cal_nn = np.concatenate([get(k, CAL, size, key) for k in no_nothing])
            if up:
                hi, lo = float(cal_nl.max()), float(cal_nn.min())
                if lo > hi:
                    lo = hi = (lo + hi) / 2
            else:
                hi, lo = float(cal_nl.min()), float(cal_nn.max())
            t = {"marks": {"lead if above": round(hi, 3), "nothing if below": round(lo, 3)}, "test half": {},
                 "background strength (test seeds)": {}}
            for k in kinds:
                v = get(k, TEST, size, key)
                calls = [verdict(x, hi, lo, up) for x in v]
                t["test half"][k] = {"mean": round(float(v.mean()), 2), "low": round(float(v.min()), 2),
                                     "high": round(float(v.max()), 2),
                                     **{c: calls.count(c) for c in ("lead", "cannot tell", "nothing")}}
            for k in BG_KINDS:
                for bg in BG_LEVELS + (1.0,):
                    v = get(k, TEST, size, key, bg)
                    calls = [verdict(x, hi, lo, up) for x in v]
                    t["background strength (test seeds)"][f"{k} @ {bg}"] = {
                        "mean": round(float(v.mean()), 2), **{c: calls.count(c) for c in ("lead", "cannot tell", "nothing")}}
            block["tests"][name] = t
        # share of R mixed with habit: "a part does not fade" if the fraction fading is below every pure-habit
        # calibration text
        cal_h = np.concatenate([fraction_fading(k, CAL, size) for k in PURE_HABIT])
        mark = float(cal_h.min())
        rr = {"mark: a part does not fade if the fraction fading is below": round(mark, 3)}
        for k in kinds:
            v = fraction_fading(k, TEST, size)
            rr[k] = {"fraction fading, mean": round(float(np.nanmean(v)), 3),
                     "said 'a part does not fade'": int((v < mark).sum()), "of": len(v)}
        block["5 share of rule mixed with habit"] = rr
        # what each kind looks like
        look = {}
        for k in kinds:
            look[k] = {key: round(float(get(k, TEST, size, key).mean()), 3) for key in
                       ("link", "link_narrow", "link_wide", "theta_narrow", "theta_wide", "share_same",
                        "fam_narrow_cal", "fam_wide_cal", "fam_all_dll", "fam_all_cal")}
        block["averages, test half"] = look
        report["sizes"][size] = block
    OUT.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({s: {n: {"marks": t["marks"]} for n, t in b["tests"].items()} for s, b in report["sizes"].items()},
                     indent=1))


if __name__ == "__main__":
    if "--redo-hx-mixtures" in sys.argv:
        redo_changed_habit_mixtures()
    elif "--analyse" not in sys.argv:
        run()
    analyse()
