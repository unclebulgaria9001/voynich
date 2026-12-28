"""RETURNS test: fix the decision marks on the "fix" half of the proof, then read error rates on the "check" half.

Reads results/returns/proof_*.jsonl (made by returns_proof.py). Writes results/returns/decision.json and prints the
tables used in RETURNS-PLAN.draft.md. No manuscript text is used.

Figure: "excess" (returning share minus the share expected from each word's own one-home model), merge ON, as the
real run would use it. No-message texts: every maker, every planted habit strength. Message texts: real books plain
and with planted spelling habits merged. The homophonic cipher is reported apart (the test cannot see words that
are spelled a new way each time, and says so).

Marks, from the fix half only:
  top_none  = highest no-message figure;  low_none = lowest no-message figure
  low_msg   = lowest real-book figure;    top_msg  = highest real-book figure
Verdict for a text with figure x:
  "lead"        x > top_none and low_msg <= x <= top_msg
  "nothing"     low_none <= x <= top_none   (allowed only if planted returns are found 8 in 10 at a stated strength)
  "cannot tell" anything else
Overlap: if low_msg <= top_none the two kinds overlap and the recommendation is DO NOT RUN for that sample.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

from loader import ROOT  # noqa: E402

PROOF = ROOT / "results" / "returns" / "proof.jsonl"
OUT = ROOT / "results" / "returns" / "decision.json"
FIG = "excess"


def rows():
    out = []
    for path in sorted(PROOF.parent.glob("proof_*.jsonl")):
        out += [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    return out


def is_msg(r):
    return r["group"] == "message" and (r["variant"] == "plain" or (r["variant"] == "habits" and r["merge"]))


def is_none(r):
    return r["group"] == "none" and r["merge"]


def verdict(x, m):
    if x is None:
        return "cannot tell"
    if x > m["top_none"] and m["low_msg"] <= x <= m["top_msg"]:
        return "lead"
    if m["low_none"] <= x <= m["top_none"]:
        return "nothing"
    return "cannot tell"


def decide(R, sample, fig=FIG):
    S = [r for r in R if r["sample"] == sample and r.get(fig) is not None]
    fixm = [r[fig] for r in S if is_msg(r) and r["half"] == "fix"]
    fixn = [r[fig] for r in S if is_none(r) and r["half"] == "fix"]
    if not fixm or not fixn:
        return None
    m = {"top_none": max(fixn), "low_none": min(fixn), "low_msg": min(fixm), "top_msg": max(fixm)}
    out = {"marks (fix half)": m, "overlap": m["low_msg"] <= m["top_none"],
           "uncommon words, median": float(np.median([r["uncommon words"] for r in S])),
           "words": S[0]["words"], "pages": S[0]["pages"]}
    for label, pick in (("message", is_msg), ("no message", is_none)):
        chk = [r for r in S if pick(r) and r["half"] == "check"]
        v = defaultdict(int)
        for r in chk:
            v[verdict(r[fig], m)] += 1
        out[f"check half, {label}"] = {"texts": len(chk), **{k: v[k] for k in ("lead", "nothing", "cannot tell")}}
    homo = [r[fig] for r in S if r["group"] == "message" and r["variant"] == "homophonic"]
    if homo:
        out["homophonic cipher (not in marks)"] = {"min": min(homo), "max": max(homo)}
    nomerge = [r[fig] for r in S if r["group"] == "none" and not r["merge"] and r["habit"] > 0]
    if nomerge:
        out["no-message with habits, merge OFF (not in marks)"] = {"max": max(nomerge)}
    det = {}
    for share in sorted({r["share"] for r in S if r["group"] == "planted"}):
        for base in ("freqmatch", "linemaker"):
            P = [r[fig] for r in S if r["group"] == "planted" and r["share"] == share and r["kind"] == base]
            if P:
                det[f"{base} {share:.2f}"] = sum(x > m["top_none"] for x in P) / len(P)
    out["planted returns found (above top no-message mark)"] = det
    found = sorted(float(k.split()[1]) for k, v in det.items() if v >= 0.8)
    out["smallest planted share found 8 in 10"] = found[0] if found else None
    by = defaultdict(list)
    for r in S:
        if r["group"] == "none" and r["merge"]:
            by[r["kind"]].append(r[fig])
        if is_msg(r):
            by["real books"].append(r[fig])
    out["range by kind (both halves)"] = {k: [round(min(v), 3), round(max(v), 3), len(v)] for k, v in by.items()}
    out["recommendation"] = ("DO NOT RUN" if out["overlap"] or out["smallest planted share found 8 in 10"] is None
                             else "run")
    return out


def main():
    R = rows()
    res = {}
    for sample in sorted({r["sample"] for r in R}, key=lambda s: (s != "all", s)):
        res[sample] = {f: decide(R, sample, f) for f in (FIG, "returning share", "clumpiness")}
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    for sample, d in res.items():
        print("=" * 30, sample)
        main_ = d[FIG]
        if main_ is None:
            print("not enough texts")
            continue
        print(json.dumps(main_, indent=1))
        for f in ("returning share", "clumpiness"):
            if d[f]:
                print(f, "overlap:", d[f]["overlap"], d[f]["marks (fix half)"])


if __name__ == "__main__":
    main()
