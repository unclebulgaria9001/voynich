"""Round 17 wheel search, step 0: STRUCTURE ONLY of the wheels and columns named in WHEEL-PLAN.md.

Records which label lines exist on which page, how many, their order as typed, how many words each has and its
length in signs (joined), and builds the decoy pool (label lines on other open pages). It never prints, saves or
uses which signs or words the target labels contain, and it computes no match score against any candidate list.
For the single-sign string on f57v it records only how many distinct items there are and how many are rare-sign
codes (composition, not order). Held-back leaves are never loaded (load() returns open pages only).

    python -I src/wheel_structure.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, load

# Target label sets: page, line kind, and which run of lines (by typed order) makes the set.
TARGETS = {
    "A_rim": {"page": "f67r2", "kind": "L0", "first_run": True},   # the first block of L0 lines as typed
    "A_moon": {"page": "f67r2", "kind": "Ls"},
    "C_29": {"page": "f68r1", "kind": "Ls"},
    "C_24": {"page": "f68r2", "kind": "Ls"},
}
# Wheels kept out of this round entirely (not targets, not decoys), so that a "lead" can be checked on a wheel not
# used here. They are open pages; this script does not look at their words either.
RESERVED = ["f67r1", "f67v1"]
TARGET_PAGES = sorted({t["page"] for t in TARGETS.values()})
COLUMNS = {"f57v": "Cc", "f66r": "L0", "f75v": "L0", "f76r": "L0"}


def target_lines(page, spec):
    lines = [l for l in page.lines if l.kind == spec["kind"] and l.words]
    if spec.get("first_run"):
        run = []
        for l in page.lines:
            if l.kind == spec["kind"] and l.words:
                run.append(l)
            elif run:
                break
        lines = run
    return lines


def main():
    pages = load()                                      # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    by_name = {p.name: p for p in pages}
    out = {"what": "round 17 wheel search: structure only (no words, no scores)",
           "held-back leaves (never loaded)": sorted(held),
           "reserved wheels (not used in this round at all)": RESERVED, "targets": {}}
    for key, spec in TARGETS.items():
        p = by_name[spec["page"]]
        ls = target_lines(p, spec)
        out["targets"][key] = {
            "page": p.name, "kind": spec["kind"], "hand": p.hand, "language": p.language,
            "labels": len(ls),
            "typed line numbers": [l.number for l in ls],
            "words per label line": [len(l.words) for l in ls],
            "joined length in signs": [sum(len(glyphs(w)) for w in l.words) for l in ls],
        }
    # Decoy pool: every label line (kind L*) with words on an open page that is not a target or reserved page.
    excl = set(TARGET_PAGES) | set(RESERVED)
    pool = Counter()
    pool_lines = 0
    for p in pages:
        if p.name in excl:
            continue
        for l in p.lines:
            if l.kind[:1] == "L" and l.words:
                pool[p.name] += 1
                pool_lines += 1
    out["decoy pool"] = {"label lines": pool_lines, "pages": len(pool), "lines by page": dict(pool)}
    # Family D: columns and strings of single signs (counts and composition only).
    cols = {}
    for name, kind in COLUMNS.items():
        p = by_name[name]
        if name == "f57v":
            ring = [l for l in p.lines if l.kind == kind]
            items_per_ring = [len(l.words) for l in ring]
            single = [sum(1 for w in l.words if len(glyphs(w)) == 1) for l in ring]
            longest = max(ring, key=lambda l: sum(1 for w in l.words if len(glyphs(w)) == 1))
            distinct = sorted(set(longest.words))
            rare = sum(1 for w in distinct if any(ord(c) >= 0xE000 for c in w))
            cols[name] = {"rings (typed circle lines)": len(ring), "items per ring": items_per_ring,
                          "single-sign items per ring": single,
                          "ring with most single signs: items": len(longest.words),
                          "distinct items in that ring": len(distinct),
                          "of which rare-sign codes": rare}
        else:
            singles = [l for l in p.lines if l.kind == kind and len(l.words) == 1 and len(glyphs(l.words[0])) == 1]
            cols[name] = {"single-sign label lines": len(singles)}
    out["family D columns"] = cols
    zod = {}
    for p in pages:
        if p.section == "zodiac":
            zod[p.name] = sum(1 for l in p.lines if l.kind[:1] == "L" and l.words)
    out["open zodiac pages: label lines (family B, not run)"] = zod
    path = ROOT / "results/wheel_structure.json"
    path.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
