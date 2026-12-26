"""Pick the four reserve leaves that stay sealed after the one-time held-back run (HELDBACK-PLAN.md, decision 4).

    cd C:/projects/voynich && python -I src/heldback_select.py

Reads NAMES ONLY: the leaf names and group counts in data/holdout.json. It never calls the loader on held-back
pages and never opens the transliteration file.

The plan asks for 3 reserve leaves from herbal Currier A and 1 from herbal Currier B. data/holdout.json gives the
group COUNTS (12 herbal A, 4 herbal B) but not which held-back leaf is in which group, and that label sits in the
transliteration file beside the text, so it is not read here. Instead the herbal Currier B leaves are taken from
Currier's published A/B classification of the herbal folios (Currier 1976, https://www.voynich.nu/extra/curr_main.html):
f26, f31, f33, f34, f39, f40, f41, f43, f46, f48, f50, f55, f57, f94, f95. The list is checked two ways before use:
  - its open leaves must be exactly the open herbal-B group the loader gives for OPEN pages (11 leaves), and
  - its held-back leaves must number exactly the 4 that data/holdout.json gives for herbal B.
The held-back herbal leaves are the held-back leaves numbered f1 to f57 (the herbal quires); there must be 16 of them,
12 + 4 as data/holdout.json says. Every other held-back group is named from the same quire ranges, and each count is
checked against data/holdout.json.

Writes results/heldback_reserve.json (names, the seed and the method; no text, no counts of text).
"""
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import HOLDOUT, ROOT, load

SEED = 20261227                      # published with the plan; fixed before any held-back run
RESERVE = {("herbal", "A"): 3, ("herbal", "B"): 1}
OUT = ROOT / "results" / "heldback_reserve.json"

# Currier (1976) herbal folios in language B (whole leaves). See the module text for how this list is checked.
CURRIER_HERBAL_B = ["f26", "f31", "f33", "f34", "f39", "f40", "f41", "f43", "f46", "f48", "f50", "f55", "f57",
                    "f94", "f95"]
SKY = {"astronomical": "sky", "cosmological": "sky", "zodiac": "sky"}


def number(leaf):
    return int(re.match(r"f(\d+)", leaf).group(1))


def held_groups():
    """Held-back leaf -> (section group, language), from names only, every count checked against holdout.json."""
    hold = json.loads(HOLDOUT.read_text(encoding="utf-8"))
    leaves = hold["leaves"]
    out = {}
    for leaf in leaves:
        n = number(leaf)
        if n <= 57:
            out[leaf] = ("herbal", "B" if leaf in CURRIER_HERBAL_B else "A")
        elif 67 <= n <= 73:
            out[leaf] = ("sky", "none")
        elif 75 <= n <= 84:
            out[leaf] = ("balneological", "B")
        elif 99 <= n <= 102:
            out[leaf] = ("pharmaceutical", "A")
        elif 103 <= n <= 116:
            out[leaf] = ("stars", "B")
        else:
            raise SystemExit(f"held-back leaf {leaf} is outside the known quire ranges; stop")
    want = {(g["section"], g["language"]): g["held_back"] for g in hold["groups"] if g["held_back"]}
    got = Counter(out.values())
    if dict(got) != want:
        raise SystemExit(f"group counts from names {dict(got)} do not match data/holdout.json {want}; stop")
    return out


def check_herbal_b_on_open_pages():
    """The open part of the Currier list must equal the loader's open herbal-B group (open pages only)."""
    by_leaf = defaultdict(list)
    for p in load():                                     # open pages only
        by_leaf[p.leaf].append((SKY.get(p.section, p.section), p.language or "none"))
    open_b = sorted((leaf for leaf, labels in by_leaf.items()
                     if Counter(labels).most_common(1)[0][0] == ("herbal", "B")), key=number)
    held = set(json.loads(HOLDOUT.read_text(encoding="utf-8"))["leaves"])
    listed_open = sorted((leaf for leaf in CURRIER_HERBAL_B if leaf not in held), key=number)
    if open_b != listed_open:
        raise SystemExit(f"Currier list {listed_open} does not match the open herbal-B group {open_b}; stop")
    return open_b


def main():
    groups = held_groups()
    open_b = check_herbal_b_on_open_pages()
    rng = random.Random(SEED)
    reserve = []
    for key in sorted(RESERVE):
        pool = sorted((leaf for leaf, g in groups.items() if g == key), key=number)
        reserve += rng.sample(pool, RESERVE[key])
    reserve = sorted(reserve, key=number)
    opened = sorted((leaf for leaf in groups if leaf not in reserve), key=number)
    out = {"what": "Reserve leaves kept sealed after the one-time held-back run (HELDBACK-PLAN.md). Names only.",
           "seed": SEED,
           "method": "random.Random(seed).sample over each group's held-back leaves sorted by folio number, "
                     "groups taken in sorted order: (herbal, A) 3 leaves, then (herbal, B) 1 leaf",
           "herbal B membership": "Currier 1976 classification, checked against the open herbal-B group "
                                  f"({len(open_b)} open leaves) and the held-back group count in data/holdout.json",
           "reserve leaves": reserve,
           "reserve groups": {leaf: list(groups[leaf]) for leaf in reserve},
           "opened leaves": opened,
           "opened leaf groups": {leaf: list(groups[leaf]) for leaf in opened}}
    if OUT.exists():
        old = json.loads(OUT.read_text(encoding="utf-8"))
        if old.get("reserve leaves") != reserve:
            raise SystemExit("results/heldback_reserve.json exists with a different reserve; it must not change")
        print("results/heldback_reserve.json already exists and agrees:", reserve)
        return
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("reserve leaves:", reserve)
    print("opened leaves:", opened)


if __name__ == "__main__":
    main()
