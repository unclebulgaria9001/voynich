"""PARAEND: the one measurement on the manuscript. NOT RUN. It refuses to run without a published plan and a flag.

    python -I src/paraend_ms.py --run-once

It refuses unless:
  1. PARAEND-PLAN.md (the published plan, not the .draft) is in the project root and says "Status: published";
  2. the flag --run-once is given;
  3. results/paraend/ms_result.json does not exist yet (the measurement is made once only).
Every start is written to logs/paraend_access.log.

What it measures (exactly as PARAEND-PLAN.md says; the numbers here must match the plan before the run):
  A. Main typed copy (Zandbergen-Landini, all pages, paragraphs cut as the reviewer cut them, 3+ lines):
     one-word last-line share (S1), two-word share (S2), full last-line share (S3: last line at least 0.9 of the
     paragraph's middle non-final width, in signs), over-long share (S4: last line more than 1.1 of that width),
     penultimate excess (S5, reported only: mean log of second-last width over the middle width before it). For all paragraphs and for plant, star and bathing pages.
  B. The same on the second typed copy (Takahashi, IT2a-n.txt), reported beside A. It does NOT count as an
     independent test: its paragraph marks were added in the same file conversion (see the plan).
  C. Ink version, open pages, from the glyph map: last-line ink width over the middle ink width of the
     paragraph's non-final lines; share under 0.2 (S1-ink) and share at least 0.9 (S3-ink).
  Expectations come from 2,000 free pours of the manuscript's own words (non-final lines, shuffled) into the
  same paragraphs (paraend_sim.pour_cond), and the decision uses the marks in results/paraend/marks.json.
"""
import datetime
import json
import random
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import IT, ROOT, ZL, load  # noqa: E402
from paraend_core import (OUT, SP, Stream, group_of, line_width, para_stats, summary,  # noqa: E402
                          vwidth)
from paraend_sim import classify, pour_cond  # noqa: E402

PLAN = ROOT / "PARAEND-PLAN.md"
RESULT = OUT / "ms_result.json"
LOG = ROOT / "logs" / "paraend_access.log"
REASON = "PARAEND one-time measurement of paragraph ends, as published in PARAEND-PLAN.md"
SETS = {"all 667": None, "plant 243": "plant", "star 239": "star", "bathing 83": "bathing"}


def refuse_unless_allowed():
    if "--run-once" not in sys.argv:
        raise SystemExit("Refused: give --run-once. This measurement is made once, from the published plan.")
    if not PLAN.exists() or "Status: published" not in PLAN.read_text(encoding="utf-8"):
        raise SystemExit("Refused: PARAEND-PLAN.md is not published (only the draft exists).")
    if RESULT.exists():
        raise SystemExit("Refused: the measurement has already been made (results/paraend/ms_result.json).")
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\tparaend_ms run\n")


def paragraphs(path):
    pages = load(path=path, which="all", reason=REASON)
    out = []
    for p in pages:
        cur = []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 2:
                    out.append((group_of(p.section), p.name, [[vwidth(w) for w in x.words] for x in cur]))
                cur = []
    return out


def free_pours(paras, reps=2000, seed=20261228):
    words = [w for _, _, P in paras for l in P[:-1] for w in l]
    slot = sum(words) / len(words) + SP
    runs = []
    for r in range(reps):
        rng = random.Random(seed + r)
        stream = Stream(words, rng)
        S = {k: [] for k in SETS}
        for g, _, P in paras:
            if len(P) < 3:
                continue
            caps = [line_width(l) + rng.random() * slot for l in P[:-1]]
            caps.append(caps[-1])
            s = para_stats(pour_cond(caps, len(P), stream, 1.0, rng))
            for k, gg in SETS.items():
                if gg is None or gg == g:
                    S[k].append(s)
        runs.append({k: summary(v) for k, v in S.items()})
    return runs


def measure(paras):
    obs = {}
    for k, gg in SETS.items():
        obs[k] = summary([para_stats(P) for g, _, P in paras if len(P) >= 3 and (gg is None or gg == g)])
    return obs


def ink_measure():
    """Ink version on open pages (the map holds no held-back leaf). Lines whose first and last word are both in
    the map get an ink width; a paragraph counts if its last line and at least two non-final lines have one."""
    import csv
    box = {}
    with Path("C:/projects/voynich-gaps/open/words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["ink_x0"] and r["ink_x1"]:
                box[(r["locus"], int(r["word"]))] = (int(r["ink_x0"]), int(r["ink_x1"]))
    out = {k: [] for k in SETS}
    for p in load(commas="join"):
        cur = []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 3:
                    ws = []
                    for x in cur:
                        a, b = box.get((f"{x.page}.{x.number}", 1)), box.get((f"{x.page}.{x.number}", len(x.words)))
                        ws.append(b[1] - a[0] if a and b else None)
                    body = [w for w in ws[:-1] if w]
                    if ws[-1] and len(body) >= 2:
                        r = ws[-1] / st.median(body)
                        for k, gg in SETS.items():
                            if gg is None or gg == group_of(p.section):
                                out[k].append(r)
                cur = []
    return {k: {"n": len(v), "short_under_0.2": sum(x < 0.2 for x in v) / len(v) if v else None,
                "full_0.9_or_more": sum(x >= 0.9 for x in v) / len(v) if v else None} for k, v in out.items()}


def main():
    refuse_unless_allowed()
    marks = json.loads((OUT / "marks.json").read_text(encoding="utf-8"))
    res = {}
    for name, path in (("main typed copy (ZL)", ZL), ("second typed copy (IT2a)", IT)):
        paras = paragraphs(path)
        obs = measure(paras)
        runs = free_pours(paras)
        exp = {k: {key: st.mean(r[k][key] for r in runs) for key in ("one", "two", "full", "over", "pen_log", "short")}
               for k in SETS}
        low1 = {k: sum(r[k]["one"] <= obs[k]["one"] for r in runs) / len(runs) for k in SETS}
        calls = {k: classify(obs[k], exp[k], marks[k]["marks"]) for k in SETS}
        res[name] = {"observed": obs, "expected": exp, "share_of_free_pours_as_low_or_lower": low1, "calls": calls}
    res["ink (open pages)"] = ink_measure()
    m = res["main typed copy (ZL)"]
    p_all, call_all = m["share_of_free_pours_as_low_or_lower"]["all 667"], m["calls"]["all 667"]
    if p_all <= 0.001 and call_all == "avoid":
        verdict = "lead"
    elif p_all > 0.05:
        verdict = "nothing"
    else:
        verdict = "cannot tell"
    res["verdict"] = verdict
    OUT.mkdir(parents=True, exist_ok=True)
    RESULT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("verdict:", verdict)


if __name__ == "__main__":
    main()
