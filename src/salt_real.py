"""Round 19, the salt loop: THE ONE REAL RUN on the open pages. Do not run without the owner's yes.

It refuses to start unless results/salt_go.txt exists, refuses if results/salt_real.json already exists, refuses if
the planted proof summary (results/salt_planted.json) or the frozen plan (results/salt_plan.json) is missing, and
refuses if any fingerprinted file differs from the plan. Only then does it load pages, and only open pages (load()
leaves the held-back leaves out). It then refuses if the units, pages, paragraph lines or paragraph lengths differ
from the frozen structure.

The loop is the FROZEN loop in results/salt_plan.json: its transformation types, salt sources and moduli, SHUF
shuffles of the salts with whole sheets kept together inside each stratum, and the p mark, fall floor and power from
the proof. One counted test.

It writes statistics, p, the verdict and, for description only, the best combination and each cell's largest z. No
word is saved or printed.

    python -I src/salt_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "salt_go.txt"
OUT = RESULTS / "salt_real.json"
PLAN = RESULTS / "salt_plan.json"
PLANTED = RESULTS / "salt_planted.json"
SHUF = 999
SEED = 19191919


def analyse(book, skel, frozen, drawn, sk, np):
    """The frozen loop on one book. Also used by src/salt_plan.py for a dry run on made-up books."""
    types, sources = frozen["types"], frozen["sources"]
    salt = sk.salts(book, skel, drawn)
    res = sk.run_loop(sk.Tables(book, skel, types), skel, salt, skel.perm_anchors(SHUF, np.random.default_rng(SEED)),
                      sources, types)
    v = sk.verdict(res["p"], res["named"]["fall"], res["far_p"], frozen["p mark"], frozen["power for the verdict"])
    return {"max z": res["max_z"], "p": res["p"], "verdict": v, "far-pairs p": res["far_p"],
            "best combination (description only)": res["named"]}


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def real_book(pages, skel, glyphs, paragraphs_of):
    """Open pages -> leaf name -> pages (as in the structure) -> paragraphs -> words as sign tuples."""
    by = {p.name: p for p in pages}
    book = {}
    for l in skel.leaves:
        pgs = []
        for pg in l["pages"]:
            paras = paragraphs_of(by[pg["page"]])
            pgs.append([[tuple(glyphs(w)) for w in para] for para in paras])
        book[l["leaf"]] = pgs
    return book


def main():
    if not GO.exists():
        refuse(f"{GO.name} does not exist; the owner has not said yes")
    if OUT.exists():
        refuse(f"{OUT.name} already exists; the test runs once only")
    if not PLANTED.exists() or not PLAN.exists():
        refuse("the planted proof or the frozen plan is missing")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    for rel, want in plan["sha256"].items():
        if sha(ROOT / rel) != want:
            refuse(f"{rel} differs from the frozen plan")

    sys.path.insert(0, str(ROOT / "src"))
    import numpy as np
    import salt_core as sk
    from loader import glyphs, held_back_leaves, load
    from salt_structure import paragraphs_of

    struct = json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8"))
    skel = sk.Skeleton(struct)
    if json.loads(json.dumps(skel.summary())) != plan["shape"]:
        refuse("the units or pairs differ from the plan")
    pages = load()                                           # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    book = real_book(pages, skel, glyphs, paragraphs_of)
    for l in skel.leaves:
        got = [[len(x) for x in pg] for pg in book[l["leaf"]]]
        want = [pg["paragraph_words"] for pg in l["pages"]]
        if got != want:
            refuse(f"paragraph lengths of {l['leaf']} differ from the frozen structure")

    frozen = plan["frozen loop"]
    values = json.loads((ROOT / "data/salt/drawn_counts.json").read_text(encoding="utf-8"))["values"]
    drawn = {"drawn_flowers": {p: x["flowers"] for p, x in values.items()}}
    res = analyse(book, skel, frozen, drawn, sk, np)
    out = {"what": "salt loop, one real run on the open pages (plan: SALT-PLAN.md)", "frozen loop": frozen,
           "fall floor": sk.FALL_FLOOR, "shuffles": SHUF, "seed": SEED, "test count": 1, **res}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
