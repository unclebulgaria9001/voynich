"""Round 19, the salt loop (SALT-PLAN.md): load and merge the two blind plant counters' files.

Input: every file S/count/counter_one_part_*.json and S/count/counter_two_part_*.json, where S is the session's
scratch folder (or a folder given with --dir). Each is a list of {"page", "counts", "confidence", "note"} written by a
counter who saw only photographs, never the typed text (S/count/RULES.md).

Merge rule, fixed in advance:
  * Only plain page names are used ("1v", "33r"). Part-pages and fold-out panels ("90v_part", "94v_and_95r (panel
    1 of 3 ...)") are dropped, because they cannot be matched to one page of the typed text.
  * Pages on held-back leaves are dropped (their names are read from data/holdout.json; nothing else about them).
  * Only the flower count is kept as a salt source. Leaves, root parts, root tips and branch points: the two counters agree on
    under half the pages (round 18). Petals, plants and stems: they agree, but nearly always on the same value (0 or
    1), so they cannot act as a changing setting. Text blocks: nearly the paragraph count, already a source.
  * A page gets a merged value only when BOTH counters gave a number, the two numbers are EQUAL (tolerance 0), and neither marked
    the count "rough". Then the merged value is that number. Otherwise the page has no value for that count.
    Why tolerance 0: the loop uses the count modulo a small number (2 to 12), so a count that is off by one gives a
    wrong setting; a looser rule would feed in wrong settings. The planted proof measures what one-off errors in a
    third of the units do.
  * A page where either counter saw no plant at all keeps no value.

Output: data/salt/drawn_counts.json (merged values per page, and how many pages each counter gave, matched and
agreed). The frozen loop (src/salt_real.py) reads this file and checks its fingerprint.

    python -I src/salt_counts.py [--dir PATH]
"""
import argparse
import glob
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, held_back_leaves

DEFAULT_DIR = ROOT / "results/blindcount"
OUT = ROOT / "data/salt/drawn_counts.json"
COUNTS = ["flowers"]                      # the one drawn count kept
REPORTED = ["plants", "stems", "flowers", "petals_typical", "text_blocks", "leaves", "root_parts"]
PLAIN = re.compile(r"^(\d+)([rv])$")


def read_counter(folder, who):
    """All part files of one counter -> page name ("f33r") -> entry. Later parts win if a page repeats."""
    out, dropped = {}, []
    held = held_back_leaves()
    for path in sorted(glob.glob(str(Path(folder) / f"counter_{who}_part_*.json"))):
        for e in json.loads(Path(path).read_text(encoding="utf-8")):
            m = PLAIN.match(str(e.get("page", "")).strip())
            if not m:
                dropped.append(str(e.get("page")))
                continue
            if "f" + m.group(1) in held:
                continue                                  # held-back leaf: never used, nothing recorded
            out["f" + m.group(1) + m.group(2)] = e
    return out, dropped


def merge(one, two):
    merged = {}
    for page in sorted(set(one) & set(two)):
        a, b = one[page], two[page]
        vals = {}
        for c in COUNTS:
            x, y = a["counts"].get(c), b["counts"].get(c)
            ca, cb = a.get("confidence", {}).get(c), b.get("confidence", {}).get(c)
            if x is None or y is None or ca == "rough" or cb == "rough":
                continue
            if int(x) == int(y):
                vals[c] = int(x)
        if 0 in (a["counts"].get("plants"), b["counts"].get("plants")):
            vals = {}
        if vals:
            merged[page] = vals
    return merged


def agreed_values(one, two):
    """Per count: how often each agreed value occurs (drawn counts only, no typed text)."""
    out = {}
    for c in REPORTED:
        v = [one[p]["counts"].get(c) for p in set(one) & set(two)
             if one[p]["counts"].get(c) is not None and one[p]["counts"].get(c) == two[p]["counts"].get(c)
             and "rough" not in (one[p]["confidence"].get(c), two[p]["confidence"].get(c))]
        out[c] = {"pages": len(v), "values": {str(k): n for k, n in sorted(Counter(v).items())}}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(DEFAULT_DIR))
    a = ap.parse_args()
    one, d1 = read_counter(a.dir, "one")
    two, d2 = read_counter(a.dir, "two")
    merged = merge(one, two)
    summary = {c: sum(1 for v in merged.values() if c in v) for c in COUNTS}
    doc = {"what": "merged blind plant counts (salt loop source: drawn_flowers)",
           "rule": "both counters give a number, numbers equal (tolerance 0), neither 'rough'; part-pages and panels "
                   "dropped; held-back leaves dropped",
           "pages given": {"counter one": len(one), "counter two": len(two), "both": len(set(one) & set(two))},
           "dropped names (not a plain page)": {"counter one": d1, "counter two": d2},
           "pages with an agreed value": summary,
           "agreed values, every count": agreed_values(one, two), "values": merged}
    OUT.write_text(json.dumps(doc, indent=1), encoding="utf-8")
    print("pages: one", len(one), "two", len(two), "both", len(set(one) & set(two)), "agreed:", summary)


if __name__ == "__main__":
    main()
