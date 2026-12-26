"""Dry run of HELDBACK-PLAN.md on FAKE held-back sets drawn from OPEN pages only. No held-back page is touched.

    cd C:/projects/voynich
    python -I src/heldback_dryrun.py power 1 8        # fake sets with seeds 1..8, full pipeline (primaries and secondaries)
    python -I src/heldback_dryrun.py null 101 108     # null fakes: each primary on its own boundary or shuffled copy
    python -I src/heldback_dryrun.py summary          # power and false-alarm table -> results/heldback_dryrun.json

Power sets: seeds 1 to 20. Null sets: seeds 101 to 120 (a fresh draw of pages for each). Run in chunks, one process at
a time. Each set's result is its own file, results/heldback_dry_<kind>_<seed>.json, so a chunk can be re-run alone.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import heldback_fake as hf  # noqa: E402
import heldback_run as h    # noqa: E402

RES = h.RESULTS
ALL8 = ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"]
POWER_SEEDS = range(1, 21)
NULL_SEEDS = range(101, 121)
GATE = 0.6


def compact(primary):
    return {c: {k: r.get(k) for k in ("value", "p", "direction right", "weak side", "floor met", "95% range",
                                       "pairs", "label tokens", "repeats", "line ends", "m words A", "m words B")
                if k in r} for c, r in primary.items()}


def run_power(a, b):
    for seed in range(a, b + 1):
        t = time.time()
        pages = hf.fake_set(seed)
        body = h.run_all(pages, secondary=True, primary=ALL8)
        out = {"kind": "power", "seed": seed, "pages": len(pages), "leaves": sorted({p.leaf for p in pages}),
               "primary": compact(body["primary"]), "holm over 8": body["holm"], "secondary": body["secondary"]}
        (RES / f"heldback_dry_power_{seed}.json").write_text(json.dumps(h.jsonable(out), indent=1), encoding="utf-8")
        print("power", seed, round(time.time() - t), [(r["claim"], r["verdict"][:4]) for r in body["holm"]], flush=True)


def run_null(a, b):
    for seed in range(a, b + 1):
        t = time.time()
        pages = hf.fake_set(seed)
        nulls = hf.null_pages(pages, seed)
        res = {c: h.run_primary(c, nulls[c]) for c in ALL8}
        out = {"kind": "null", "seed": seed, "pages": len(pages), "leaves": sorted({p.leaf for p in pages}),
               "primary": compact(res)}
        (RES / f"heldback_dry_null_{seed}.json").write_text(json.dumps(h.jsonable(out), indent=1), encoding="utf-8")
        print("null", seed, round(time.time() - t), {c: round(r["p"], 4) if r.get("p") is not None else None
                                                       for c, r in res.items()}, flush=True)


def verdicts(primary_results, claims):
    return {row["claim"]: row["verdict"] for row in h.decide(primary_results, claims)}


def summary():
    power = [json.loads((RES / f"heldback_dry_power_{s}.json").read_text(encoding="utf-8")) for s in POWER_SEEDS
             if (RES / f"heldback_dry_power_{s}.json").exists()]
    null = [json.loads((RES / f"heldback_dry_null_{s}.json").read_text(encoding="utf-8")) for s in NULL_SEEDS
            if (RES / f"heldback_dry_null_{s}.json").exists()]

    def table(claims):
        rows = {}
        for c in claims:
            conf = [verdicts(d["primary"], claims)[c] == "confirmed" for d in power]
            # false alarms: the claim's p on its null copy, (a) the other claims as found on the matching power set,
            # (b) at the most lenient Holm step (raw p <= 0.05), (c) at the strictest step (raw p <= 0.05 / k)
            fa_real, fa_len, fa_strict = [], [], []
            for i, d in enumerate(null):
                rn = d["primary"][c]
                ok = bool(rn.get("floor met") and rn.get("direction right"))
                p = rn["p"] if rn.get("p") is not None else 1.0
                if i < len(power):
                    mix = dict(power[i]["primary"])
                    mix[c] = rn
                    fa_real.append(verdicts(mix, claims)[c] == "confirmed")
                fa_len.append(ok and p <= h.ALPHA)
                fa_strict.append(ok and p <= h.ALPHA / len(claims))
            vals = [d["primary"][c].get("value") for d in power]
            vals = [v for v in vals if v is not None]
            rows[c] = {"title": h.TITLES[c], "power (share confirmed, Holm over these claims)": sum(conf) / len(conf),
                       "confirmed / sets": f"{sum(conf)}/{len(conf)}",
                       "floor met / sets": f"{sum(bool(d['primary'][c].get('floor met')) for d in power)}/{len(power)}",
                       "value on fake sets, low to high": [min(vals), max(vals)] if vals else None,
                       "false alarm, others as on the matching fake set": sum(fa_real) / max(len(fa_real), 1),
                       "false alarm, at the most lenient Holm step (p <= 0.05)": sum(fa_len) / max(len(fa_len), 1),
                       "false alarm, at the strictest Holm step": sum(fa_strict) / max(len(fa_strict), 1),
                       "null p, low to high": [min(d["primary"][c]["p"] for d in null if d["primary"][c].get("p") is not None),
                                               max(d["primary"][c]["p"] for d in null if d["primary"][c].get("p") is not None)]
                       if null else None,
                       "null value, low to high": [min(d["primary"][c]["value"] for d in null if d["primary"][c].get("value") is not None),
                                                   max(d["primary"][c]["value"] for d in null if d["primary"][c].get("value") is not None)]
                       if null else None}
        return rows
    # The gate (decision 2), applied step by step: if a held-open claim (7 or 8) is under 0.6 power, drop the one
    # with the lowest power, work Holm out again over the claims left, and look again; stop when none is under 0.6.
    first = table(ALL8)
    keep, steps, current = list(ALL8), [], first
    while True:
        low = [c for c in ("P7", "P8") if c in keep
               and current[c]["power (share confirmed, Holm over these claims)"] < GATE]
        if not low:
            break
        worst = min(low, key=lambda c: current[c]["power (share confirmed, Holm over these claims)"])
        steps.append({"dropped": worst, "its power": current[worst]["power (share confirmed, Holm over these claims)"],
                      "Holm over": len(keep)})
        keep.remove(worst)
        current = table(keep)
    final = current
    sec_ok = {}
    for d in power:
        for c, r in d["secondary"].items():
            sec_ok.setdefault(c, 0)
            sec_ok[c] += bool(r) and not ("note" in r and len(r) <= 2)
    out = {"what": "dry run on fake held-back sets drawn from OPEN pages (upper bound on power: these pages made the "
                   "findings)", "power sets": len(power), "null sets": len(null),
           "power seeds": [d["seed"] for d in power], "null seeds": [d["seed"] for d in null],
           "fake set sizes (pages)": sorted({d["pages"] for d in power}),
           "step 1: all eight claims, Holm over 8": first, "gate": GATE, "gate steps": steps, "kept as primary": keep,
           "moved to secondary": [c for c in ALL8 if c not in keep],
           f"step 2: Holm over the {len(keep)} kept claims": final,
           "secondary claims that gave a number (sets)": sec_ok}
    (RES / "heldback_dryrun.json").write_text(json.dumps(h.jsonable(out), indent=1), encoding="utf-8")
    for name, t in (("all eight", first), ("kept", final)):
        print(name)
        for c, r in t.items():
            print(f"  {c} power {r['power (share confirmed, Holm over these claims)']:.2f}  "
                  f"false alarm {r['false alarm, others as on the matching fake set']:.2f} / "
                  f"{r['false alarm, at the most lenient Holm step (p <= 0.05)']:.2f} / "
                  f"{r['false alarm, at the strictest Holm step']:.2f}   values {r['value on fake sets, low to high']}")
    print("kept:", keep)


if __name__ == "__main__":
    kind = sys.argv[1]
    if kind == "power":
        run_power(int(sys.argv[2]), int(sys.argv[3]))
    elif kind == "null":
        run_null(int(sys.argv[2]), int(sys.argv[3]))
    else:
        summary()
