"""Round 24 manuscript run: ignore the spaces, cut each line of signs with the dictionary tool, and measure how
hard a group is to guess from the group before it. Run ONCE, after ROUND24-PLAN.md is published.
No solver, no language, no reading. Open pages only."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from loader import load, GLYPH
import sums_range as SR

FLOOR = 2.72          # bits; fixed in ROUND24-PLAN.md before this run
NSIGNS = 4000


def lines_of(lab, keep_space):
    out = []
    for p in load():                                                  # open pages only
        if p.language != lab: continue
        for l in p.lines:
            if not str(l.kind).startswith("P"): continue
            line = []
            for w in l.words:
                g = GLYPH.findall(w)
                if not g: continue
                if keep_space and line: line.append(" ")
                line.extend(g)
            if line: out.append(line)
    return out


def sample(lines, skip):
    out, n = [], 0
    for l in lines:
        if skip > 0: skip -= len(l); continue
        if n + len(l) > NSIGNS: break
        out.append(l); n += len(l)
    return out


if __name__ == "__main__":
    res = []
    for keep_space, vname in ((False, "spaces dropped"), (True, "space kept as a sign")):
        for lab in ("A", "B"):
            lines = lines_of(lab, keep_space)
            for k, skip in enumerate((0, NSIGNS)):
                s = sample(lines, skip); ids = {}
                w = [[ids.setdefault(g, 100 + len(ids)) for g in l] for l in s]
                f = SR.cut_and_measure(w); f["label"] = f"Currier {lab}, sample {k + 1}, {vname}"; res.append(f)
                b = f["next_bits"]
                print(f"{f['label']:<46} | {sum(map(len, s))} signs in {len(s)} lines | next bits {b:.2f} {'AT OR ABOVE' if b >= FLOOR else 'BELOW'} the floor | signs/group {f['signs_per_group']:.2f} | distinct groups {f['groups_distinct']} | pair fill {f['pair_fill']:.3f}", flush=True)
    json.dump(res, open(HERE.parent.parent / "results" / "round24_run.json", "w"), indent=1)
