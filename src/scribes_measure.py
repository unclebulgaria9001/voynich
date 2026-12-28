"""SCRIBES: do real medieval scribes avoid ending a paragraph on a one-word line? (the measurement, run once)

    python -I src/scribes_measure.py              # the real run: needs SCRIBES-PLAN.md with "Status: published";
                                                  # runs once only (results/scribes/RUN-ONCE.flag)
    python -I src/scribes_measure.py --fake DIR   # made-up check files only; no plan check, no flag;
                                                  # writes DIR/result_fake.json

Same definitions as the Voynich paragraph-ends plan (PARAEND-PLAN.md), reusing src/paraend_core.py:
- only paragraphs of 3 or more lines, every line holding at least one word;
- widths in letters (a space counts as one letter);
- S1 one-word share, S2 two-word share, S3 full share (last line at least 0.9 of the middle width of the other
  lines), S4 over-long share (more than 1.1), S5 penultimate excess (reported only);
- the expected rate is the "free pour": the scribe's own words (from NON-FINAL lines) are poured into the same
  paragraphs, keeping each paragraph's line count; each line's room is what was written on it plus part of one
  more word; the last line gets the room of the line above and text of a length drawn evenly between nothing
  and that room (at least one word) - paraend_sim.pour_cond. 2,000 pours per scribe.

Verdict rule (copied from the plan; the plan is the authority):
- per unit (a scribe with 60+ paragraphs, or a fixed pool of smaller scribes, pours added up pour by pour):
    "avoids"          observed one-word share below half the pour mean AND fewer than 1% of pours as low or lower;
    "avoids strongly" "avoids" AND observed share at most 0.30 of the pour mean (the manuscript: about 0.15);
    "does not avoid"  observed one-word count inside the middle 95% of the pours AND observed share at least
                      0.6 of the pour mean (so a weak habit is not called "does not avoid" by chance);
    "unclear"         anything else.
- overall (units only): fewer than 3 units -> "cannot tell"; more than half "does not avoid" -> "lead";
  more than half "avoids strongly" -> "nothing"; otherwise "cannot tell".
"""
import json
import random
import statistics as st
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paraend_core import SP, Stream, line_width, para_stats, summary  # noqa: E402
from paraend_sim import pour_cond  # noqa: E402
import scribes_read as R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "SCRIBES-PLAN.md"
OUT = ROOT / "results" / "scribes"
FLAG = OUT / "RUN-ONCE.flag"
REPS = 2000
MIN_UNIT = 60


def to_widths(paras):
    """Keep paragraphs of 3+ lines; turn words into letter widths. Returns (width paragraphs, source paragraphs)."""
    keep = [p for p in paras if len(p) >= 3 and all(l["words"] for l in p)]
    return [[[R.sign_len(w) for w in l["words"]] for l in p] for p in keep], keep


def pixel_stats(src):
    fills = []
    for p in src:
        body = [l["px"] for l in p[:-1] if l.get("px")]
        if len(body) == len(p) - 1 and p[-1].get("px") and body:
            fills.append(p[-1]["px"] / st.median(body))
    if not fills:
        return {"n": 0}
    n = len(fills)
    return {"n": n, "short_under_0.2": sum(f < 0.2 for f in fills) / n,
            "full_0.9_or_more": sum(f >= 0.9 for f in fills) / n,
            "over_1.1": sum(f > 1.1 for f in fills) / n}


def pours(name, real, reps=REPS):
    """Free pours of the scribe's own non-final words into its own paragraphs. Returns the list of one-word
    counts (one per pour) and the mean summary of all statistics."""
    words = [w for P in real for l in P[:-1] for w in l]
    slot = sum(words) / len(words) + SP
    ones, sums = [], []
    for r in range(reps):
        rng = random.Random(zlib.crc32(f"{name}|{r}".encode()))
        stream = Stream(words, rng)
        S = []
        for P in real:
            caps = [line_width(l) + rng.random() * slot for l in P[:-1]]
            caps.append(caps[-1])
            S.append(para_stats(pour_cond(caps, len(P), stream, 1.0, rng)))
        sm = summary(S)
        ones.append(round(sm["one"] * sm["n"]))
        sums.append(sm)
    keys = ("one", "two", "full", "over", "short", "fill_mean", "pen_log")
    mean = {k: st.mean(s[k] for s in sums) for k in keys}
    spread = {k: st.pstdev([s[k] for s in sums]) for k in keys}
    return ones, mean, spread


def pct(xs, q):
    xs = sorted(xs)
    i = q * (len(xs) - 1)
    lo, hi = int(i), min(int(i) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def judge(obs_count, n, ones):
    mean = st.mean(ones)
    share, exp_share = obs_count / n, mean / n
    p_low = sum(o <= obs_count for o in ones) / len(ones)
    lo, hi = pct(ones, 0.025), pct(ones, 0.975)
    ratio = share / exp_share if exp_share else None
    if share < 0.5 * exp_share and p_low < 0.01:
        v = "avoids strongly" if ratio is not None and ratio <= 0.30 else "avoids"
    elif lo <= obs_count <= hi and ratio is not None and ratio >= 0.6:
        v = "does not avoid"
    else:
        v = "unclear"
    return {"paragraphs": n, "one_word_observed": obs_count, "one_word_expected": round(mean, 2),
            "share_observed": round(share, 4), "share_expected": round(exp_share, 4),
            "ratio_observed_to_expected": round(ratio, 3) if ratio is not None else None,
            "pours_as_low_or_lower": p_low, "middle_95_of_pours": [lo, hi], "verdict": v}


def overall(unit_verdicts):
    vs = list(unit_verdicts.values())
    if len(vs) < 3:
        return "cannot tell"
    if sum(v == "does not avoid" for v in vs) > len(vs) / 2:
        return "lead"
    if sum(v == "avoids strongly" for v in vs) > len(vs) / 2:
        return "nothing"
    return "cannot tell"


def measure(by_scribe, units, reps=REPS):
    res = {"scribes": {}, "units": {}}
    pour_counts = {}
    for name, paras in by_scribe.items():
        real, src = to_widths(paras)
        if not real:
            res["scribes"][name] = {"paragraphs": 0}
            continue
        obs = summary([para_stats(P) for P in real])
        ones, mean, spread = pours(name, real, reps)
        pour_counts[name] = ones
        cnt = round(obs["one"] * obs["n"])
        unshared = [P for P, s in zip(real, src) if not s[-1].get("shared_row")]
        res["scribes"][name] = {
            **judge(cnt, obs["n"], ones),
            "observed": obs, "expected_free_pour": mean, "expected_spread": spread,
            "pixel_version": pixel_stats(src),
            "paragraphs_whose_last_row_holds_a_heading": len(real) - len(unshared),
            "observed_without_those": summary([para_stats(P) for P in unshared]) if unshared else {"n": 0},
        }
    for uname, members in units.items():
        members = [m for m in members if m in pour_counts]
        n = sum(res["scribes"][m]["paragraphs"] for m in members)
        if n < MIN_UNIT:
            res["units"][uname] = {"members": members, "paragraphs": n, "verdict": "too few paragraphs"}
            continue
        obs = sum(res["scribes"][m]["one_word_observed"] for m in members)
        ones = [sum(pour_counts[m][r] for m in members) for r in range(reps)]
        res["units"][uname] = {"members": members, **judge(obs, n, ones)}
    counted = {u: r["verdict"] for u, r in res["units"].items() if r["verdict"] != "too few paragraphs"}
    res["overall"] = overall(counted)
    return res


def main(argv):
    if "--fake" in argv:
        d = Path(argv[argv.index("--fake") + 1])
        data = R.read_fake(d)
        units = {n: [n] for n in data}
        res = measure(data, units, reps=int(argv[argv.index("--reps") + 1]) if "--reps" in argv else REPS)
        res["note"] = "MADE-UP DATA ONLY"
        (d / "result_fake.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
        print(json.dumps({u: {k: r.get(k) for k in ("paragraphs", "one_word_observed", "one_word_expected",
                                                     "pours_as_low_or_lower", "middle_95_of_pours", "verdict")}
                          for u, r in res["units"].items()}, indent=1))
        print("overall:", res["overall"])
        return
    if not PLAN.exists() or "Status: published" not in PLAN.read_text(encoding="utf-8"):
        sys.exit("refusing: SCRIBES-PLAN.md with 'Status: published' is needed before the real run")
    if FLAG.exists():
        sys.exit(f"refusing: already run once ({FLAG.name} exists)")
    OUT.mkdir(parents=True, exist_ok=True)
    FLAG.write_text("scribes_measure.py real run started\n", encoding="utf-8")
    data = {n: R.read_source(n) for n in list(R.SOURCES)}
    res = measure(data, R.UNITS)
    res["report_only"] = R.REPORT_ONLY
    (OUT / "result.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({u: r.get("verdict") for u, r in res["units"].items()}, indent=1))
    print("overall:", res["overall"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
