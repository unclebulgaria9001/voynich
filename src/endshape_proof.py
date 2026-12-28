"""ENDSHAPE: the proof on made-up books only. Writes results/endshape/proof.json.

    python -I src/endshape_proof.py            # the proof
    python -I src/endshape_proof.py scribes    # check on the real medieval scribes (not the Voynich): P, G3

No real last line is read. The layout (open pages, line counts, widths of non-final lines, the manuscript's own
non-final word widths) comes from src/paraend_core.real_layout(), exactly as the earlier PARAEND proof used it.

Steps:
  1. Tune: makers meant to look like the manuscript are tuned so that their one-word share comes out near 1.6%
     and their full share near 7.5% (the manuscript's known figures, PARAEND-RESULT.md). Tuning uses its own
     seeds (90000+), never the sets below.
  2. Make 40 books per maker (seeds 0-39). Each book is measured against 20 free pours of itself.
  3. Marks are fixed on seeds 0-19 only; how often each maker is called right is counted on seeds 20-39.
"""
import json
import math
import statistics as st
import sys
import time
import zlib
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from endshape_core import measures, raw  # noqa: E402
import endshape_gen as G  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "endshape"
TARGET_ONE, TARGET_FULL = 0.016, 0.075
SETS, TRAIN = 40, 20
REPS = 20

# name: (kind, fixed settings, what is tuned, class)
#   class "pack" = copyist with a fixed text who moves the ending by repacking lines for both kinds of bad
#                  ending; class "pack_weak" = repacks only to rescue too-short endings (the full-line
#                  shortage has another cause), or has too little slack to match the manuscript;
#   class "end"  = the ending changed at the end itself (writer shaping, or words added or dropped there);
#   class "ref"  = a reference maker that cannot match the manuscript's shares; class "mix" = a mixture.
MAKERS = {
    "free":            ("free", {}, (), "ref"),
    "filler":          ("filler", {"q_short": 0.7}, (), "ref"),
    "free_tr":         ("free", {}, ("miss",), "ref"),
    "free_lastroom":   ("free", {"lastroom": "page"}, (), "ref"),
    "steer_3":         ("steer", {"slack": 0.03}, ("q_short", "q_full"), "pack_weak"),
    "steer_6":         ("steer", {"slack": 0.06}, ("q_short", "q_full"), "pack"),
    "steer_10":        ("steer", {"slack": 0.10}, ("q_short", "q_full"), "pack"),
    "steer_late_10":   ("steer_late", {"slack": 0.10}, ("q_short", "q_full"), "pack"),
    "steer_abbr_6":    ("steer_abbr", {"slack": 0.06}, ("q_short", "q_full"), "pack_weak"),
    "steer_tr_6":      ("steer_tr", {"slack": 0.06}, ("q_short", "miss"), "pack_weak"),
    "shape":           ("shape", {}, ("q_short", "q_full"), "end"),
    "shape_tr":        ("shape_tr", {}, ("q_short", "miss"), "end"),
    "mix_steer6_free": ("steer", {"slack": 0.06, "mix": 0.5}, (), "mix"),
    "mix_shape_free":  ("shape", {"mix": 0.5}, (), "mix"),
    "mix_steer6_shape": ("steer", {"slack": 0.06, "mix": 0.5, "other": "shape"}, ("q_short", "q_full"), "mix"),
}

_S = None


def _init():
    global _S
    _S = G.setup()


def _shares(args):
    kind, kw, seed = args
    r = raw(G.make_book(kind, seed, setup_=_S, **kw))
    return r["share_one"], r["share_full"]


def tune(pool, name, kind, fixed, knobs, nseed=6):
    """Bisection on each knob in turn (two rounds): q_short aims the one-word share at TARGET_ONE; q_full or
    miss aims the full share at TARGET_FULL. A knob that cannot reach its target stays at its strongest (1.0)."""
    kw = dict(fixed)
    for k in knobs:
        kw[k] = 1.0 if k != "miss" else 0.5
    if "q_short" not in knobs and kind != "free":
        kw["q_short"] = kw.get("q_short", 1.0)
    reached = {}

    def mean_shares(kw_):
        seeds = [90000 + zlib.crc32(name.encode()) % 1000 * 10 + i for i in range(nseed)]
        res = pool.map(_shares, [(kind, kw_, s) for s in seeds])
        return st.mean(r[0] for r in res), st.mean(r[1] for r in res)
    for _ in range(2):
        for k in knobs:
            idx, target = (0, TARGET_ONE) if k == "q_short" else (1, TARGET_FULL)
            lo, hi = 0.0, 1.0
            if mean_shares({**kw, k: hi})[idx] > target:      # cannot reach even at full strength
                kw[k], reached[k] = hi, False
                continue
            for _ in range(9):
                mid = (lo + hi) / 2
                if mean_shares({**kw, k: mid})[idx] > target:
                    lo = mid
                else:
                    hi = mid
            kw[k], reached[k] = round((lo + hi) / 2, 4), True
    one, full = mean_shares(kw)
    return kw, {"tuned_share_one": round(one, 4), "tuned_share_full": round(full, 4), "reached": reached}


def _run(args):
    name, kind, kw, s = args
    seed = zlib.crc32(f"endshape|{name}|{s}".encode())
    book = G.make_book(kind, seed, setup_=_S, **kw)
    m = measures(book, reps=REPS, seed=seed % 100000)
    m["seed_index"] = s
    return name, m


def pct(xs, q):
    xs = sorted(x for x in xs if not math.isnan(x))
    i = q * (len(xs) - 1)
    a, b = int(i), min(int(i) + 1, len(xs) - 1)
    return xs[a] + (xs[b] - xs[a]) * (i - a)


def call(m, marks):
    """The decision rule (the plan copies it). Only P decides; the others are reported."""
    if m["P"] > marks["P_lead"]:
        return "lead"
    if m["P"] < marks["P_nothing"]:
        return "nothing"
    return "cannot tell"


def main():
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    with Pool(12, initializer=_init) as pool:
        settings, tuning = {}, {}
        for name, (kind, fixed, knobs, cls) in MAKERS.items():
            if knobs:
                kw, info = tune(pool, name, kind, fixed, knobs)
            else:
                kw, info = dict(fixed), {}
            settings[name], tuning[name] = kw, info
            print(f"tuned {name}: {kw} {info} ({time.time() - t0:.0f}s)", flush=True)
        jobs = [(n, MAKERS[n][0], settings[n], s) for n in MAKERS for s in range(SETS)]
        res = {n: [None] * SETS for n in MAKERS}
        for n, m in pool.imap_unordered(_run, jobs, chunksize=2):
            res[n][m["seed_index"]] = m
        print(f"made {len(jobs)} books ({time.time() - t0:.0f}s)", flush=True)

    keys = ("share_one", "share_two", "share_full", "G", "G1", "G3", "P", "L", "bad_ratio_short",
            "bad_ratio_long", "P_pagefill", "P_words", "Q_low")
    summary = {n: {k: {"mean": round(st.mean(m[k] for m in res[n] if not math.isnan(m[k])), 4),
                       "sd": round(st.pstdev([m[k] for m in res[n] if not math.isnan(m[k])]), 4)} for k in keys}
               for n in MAKERS}

    # marks, from training seeds only
    tr = {n: [m for m in res[n] if m["seed_index"] < TRAIN] for n in MAKERS}
    te = {n: [m for m in res[n] if m["seed_index"] >= TRAIN] for n in MAKERS}
    not_pack = [n for n in MAKERS if MAKERS[n][3] in ("ref", "end")]
    pack_strong = [n for n in MAKERS if MAKERS[n][3] == "pack"]
    # P_lead: above the 95th percentile of every maker that does not repack (so each is wrongly called "lead"
    # about 1 time in 20 or less). P_nothing: below the 5th percentile of every strong repacking maker (so each is
    # wrongly called "nothing" about 1 time in 20 or less). If they cross, one cut half way.
    p_lead = max(pct([m["P"] for m in tr[n]], 0.95) for n in not_pack)
    p_nothing = min(pct([m["P"] for m in tr[n]], 0.05) for n in pack_strong)
    if p_nothing > p_lead:
        p_lead = p_nothing = (p_nothing + p_lead) / 2
    marks = {"P_lead": round(p_lead, 4), "P_nothing": round(p_nothing, 4)}
    g_fixed = max(pct([m["G"] for m in tr[n]], 0.95) for n in not_pack)
    marks_report = {"G_95th_of_non_packing (report only)": round(g_fixed, 4)}

    calls = {}
    for n in MAKERS:
        cs = [call(m, marks) for m in te[n]]
        calls[n] = {c: cs.count(c) / len(cs) for c in sorted(set(cs))}
        calls[n]["G_above_mark"] = st.mean(m["G"] > g_fixed for m in te[n])
    out = {"what": "ENDSHAPE proof on made-up books only; no real last line read",
           "targets": {"share_one": TARGET_ONE, "share_full": TARGET_FULL},
           "settings": settings, "tuning": tuning, "classes": {n: MAKERS[n][3] for n in MAKERS},
           "sets": SETS, "train_seeds": f"0-{TRAIN - 1}", "test_seeds": f"{TRAIN}-{SETS - 1}", "free_pours_per_set": REPS,
           "marks": marks, "marks_report_only": marks_report, "summary": summary, "test_calls": calls,
           "per_set": res}
    (OUT / "proof.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({"marks": marks, **marks_report}, indent=1))
    for n in MAKERS:
        s = summary[n]
        print(f"{n:<17} one {s['share_one']['mean']:.3f} full {s['share_full']['mean']:.3f} two {s['share_two']['mean']:.3f}"
              f" | P {s['P']['mean']:+.3f} ({s['P']['sd']:.3f}) G {s['G']['mean']:+.3f} ({s['G']['sd']:.3f})"
              f" G3 {s['G3']['mean']:+.3f} L {s['L']['mean']:+.3f} | {calls[n]}")
    print(f"done ({time.time() - t0:.0f}s)")


def scribes_check():
    """The same measures on the real medieval scribes read by src/scribes_read.py (these are not the Voynich and
    were measured before; this adds no test on the manuscript). The sources keep no page structure that fits, so
    each scribe counts as one page: tightness is against the scribe's other paragraphs. Writes
    results/endshape/scribes_check.json."""
    import scribes_read as R
    out = {}
    for name, paras in R.read_all().items():
        keep = [[[R.sign_len(w) for w in l["words"]] for l in p] for p in paras
                if len(p) >= 2 and all(l["words"] for l in p)]
        if sum(len(p) >= 3 for p in keep) < 20:
            continue
        m = measures([keep], reps=200, seed=zlib.crc32(name.encode()) % 100000)
        out[name] = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in m.items()}
        print(name, {k: out[name][k] for k in ("paragraphs", "share_one", "share_full", "P", "G3")}, flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "scribes_check.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "scribes":
        scribes_check()
    else:
        main()
