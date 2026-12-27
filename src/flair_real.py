"""FLAIR-PLAN.md step 4: the frozen one-time program for the tests that may run after the proof (FLAIR-PROOF.md).

    cd C:/projects/voynich
    python -I src/flair_real.py --set fake --seed 1 --mode null     # CHECK ONLY: made-up column and made-up lines
    python -I src/flair_real.py --set fake --seed 1 --mode power    # CHECK ONLY: the same with every effect put in
    python -I src/flair_real.py --set real                          # THE run. Once. Only after the owner's yes.

Guards on --set real (all must hold, or it stops before the typed text is opened):
  - results/flair_go.txt exists (made by the person who runs it, only after the owner's yes; no program makes it),
  - results/flair_run_started.txt and results/flair_real.json do not exist (no second run, even after a crash),
  - this file's SHA-256 is written in FLAIR-PROOF.md,
  - every input has the SHA-256 frozen below.
Family 1 (the drawn first letters) is NOT here: with the real marks its power is under the plan's 0.6, so its verdict
is "cannot tell" and the plan says no text is scored. The plan's rule about pairs on different pages belongs to that
test; every pair here is on one page (folio 66 recto), so the share from different pages is 0, and the output says so.
Only open pages are loaded. No word is saved or printed.
"""
import argparse
import datetime
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
GO, STARTED, REAL_OUT = RES / "flair_go.txt", RES / "flair_run_started.txt", RES / "flair_real.json"
PROOF_MD = ROOT / "FLAIR-PROOF.md"
SHUFFLES, SEED, ALPHA = 9999, 27122026, 0.01
TESTS = ["R1", "R2", "R3", "R4"]
FROZEN = {
    "src/flair_core.py": "a0f0d3c30bc700ad73393e52f604b6ac1056268d73790947d4aaa26c413fe11f",
    "src/flair_power.py": "ff92e0817a635df8ad467343542b278a9f6ec378c826ca14098ba81420b4bff5",
    "src/sheet_plant.py": "1bf491cc438cfd9ab21543106f59aa038a45235092e2062217337b8ae6b85057",
    "src/sheet_core.py": "205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef",
    "src/loader.py": "a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea",
    "src/flair_merge.py": "b97846a3acaced97ce37be2e74cc205ebb0ab48c81577b059855935b70b13d49",
    "src/flair_proof.py": "cdf46856f2e7552eefd2e46f3e6e1cea6c2a7c3e8bbc5d796d7721669d24c201",
    "results/flair_merged.json": "de0482f219f92a8c1c95e4667c185c8f9e40be3cfad3479f00160ff386f3bb6e",
    "results/flair_plan_structure.json": "4fe9b2ba4b91435508e542b0cbf4a6fecdda7e68880adb76c41f53f84ebb8123",
    "results/flair_proof.json": "d74a6bc21b8dadd4f96cc65e623eb33c3808c90573ebbb714b5f641f99601dd6",
    "results/flair_power2.json": "b4b4045ddd691578ca1684f1ccca68c7a420cd8bdfb6f23088d5b890939fc119",
    "results/flair/RULES.md": "a1c03266a9918c3e886db117e50f0e6fcedbacfe7b8bd858f6c953d5827eaafd",
    "results/flair/s1.json": "611fcdf4da922347951056387bcfd1094c88689c522c2eaddaaea47fc391c57e",
    "results/flair/s2.json": "27bb7acec01947aa7fabbc0e178439e459e187dae42d314e1f5624d4032f3e11",
    "results/flair/f1.json": "f465870a889e731ad7f2949aa1372c18118cce4309bd02dc1251d7c264eff6f9",
    "results/flair/f2.json": "5ac81ed4bec31f4cef4ea5e5cf4d6605628932b3581f9e9a1adfc0fe070b2f05",
    "results/flair/f3.json": "da58c60e5ffdf11ad00a4ffe8d15f3189c7b966b2b30462ff705f9a95eae4072",
    "results/flair/f4.json": "2830c56ea3d7444a5abaa78c5db49304a77abd0c826775f6a1a55c175c38fcdc",
    "data/salt/salt_structure.json": "a91cf51ce1d23cd17cfa9226f1c1fffd1f68ff0c5af7760948046188863f4fa4",
    "data/holdout.json": "315d8c4ec523a766a13b81f798f19c9cbaa346c71fe81301f3911f014ddbf40e",
    "data/transliteration/ZL3b-n.txt": "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc",
    "FLAIR-PLAN.md": "f9acc30b71a7d246c20aa870695d96a532857ec1033d8a0d8ab1e909acccb6eb",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def problems():
    if not GO.exists():
        return ["results/flair_go.txt does not exist; the owner has not said yes"]
    out = []
    if STARTED.exists() or REAL_OUT.exists():
        out.append("the run was already started (flair_run_started.txt or flair_real.json exists); it runs once only")
    if not PROOF_MD.exists() or sha(__file__) not in PROOF_MD.read_text(encoding="utf-8"):
        out.append("this file's SHA-256 is not written in FLAIR-PROOF.md")
    for rel, want in FROZEN.items():
        if not (ROOT / rel).exists() or sha(ROOT / rel) != want:
            out.append(f"{rel} is missing or differs from its frozen SHA-256")
    if not FROZEN:
        out.append("no fingerprints are frozen")
    return out


def run(places, used, rate, X, firsts, a, b, shuffles):
    """The one computation, the same for the fake check and the real run. Each test has its own random stream."""
    import numpy as np
    import flair_core as fc

    def rng(i):
        return np.random.default_rng([SEED, i])
    res = {"R1": fc.r1(places, used, rate), "R2": fc.r2(places, shuffles, rng(2)),
           "R3": fc.pairs_test(fc.line_likeness(X), a, b, shuffles, rng(3)),
           "R4": fc.pairs_test(fc.first_same(firsts), a, b, shuffles, rng(4))}
    for t in ("R3", "R4"):
        res[t]["share of the number from pairs on different pages"] = 0.0
    for t in TESTS:
        res[t]["verdict"] = "lead" if res[t]["p"] <= ALPHA else "nothing"
    leads = [t for t in TESTS if res[t]["verdict"] == "lead"]
    return {"shuffles": shuffles, "seed": SEED, "tests": res, "leads": leads,
            "write it up as": f"{len(leads)} of {len(TESTS)} sign tests passed at p at most {ALPHA}",
            "family 1 (drawn first letters)": "cannot tell: power under 0.6 with the real marks; not run"}


def setup():
    sys.path.insert(0, str(ROOT / "src"))
    import flair_core as fc
    from loader import glyphs, held_back_leaves, load
    pages = load()                                              # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    column = fc.marks()[2]
    rare = fc.rare_places(pages, glyphs)
    assert rare["places"] == fc.RARE_PLACES
    page = next(p for p in pages if p.name == "f66r")
    lines = [l for l in page.lines if l.kind[:1] == "P" and l.words]
    assert len(lines) == 32
    rows = fc.line_rows(column)
    top = json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8"))["orders"][page.language]["freq"]
    return fc, column, rows, lines, rare["rate in the book"], top, glyphs


def real():
    bad = problems()
    if bad:
        print("REFUSED: " + "; ".join(bad))
        sys.exit(1)
    with STARTED.open("x", encoding="utf-8") as f:
        f.write(f"{now()} flair_real.py sha256 {sha(__file__)}\n")
    import numpy as np
    fc, column, rows, lines, rate, top, glyphs = setup()
    X = np.array([fc.count_signs([glyphs(w) for w in lines[r["line"] - 1].words[1:]], top) for r in rows])
    firsts = [glyphs(lines[r["line"] - 1].words[0])[0] for r in rows]
    out = run([r["ring places"] for r in column], [r["used"] for r in column], rate, X, firsts,
              [r["s1"] for r in rows], [r["s2"] for r in rows], SHUFFLES)
    out = {"what": "FLAIR-PLAN.md, the one real run of the sign tests on folio 66 recto", "finished": now(),
           "program sha256": sha(__file__), **out}
    REAL_OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({t: [out["tests"][t]["p"], out["tests"][t]["verdict"]] for t in TESTS}), out["write it up as"])


def fake(seed, mode):
    """Made-up column, made-up line words and made-up first signs, through the same run(). Nothing real is scored:
    from the real pages come only the lines' lengths, the pooled word list, and which marks sit beside which line."""
    import numpy as np
    fc, column, rows, lines, rate, top, _ = setup()
    import flair_proof as fp
    from flair_power import SIGMA
    rng = np.random.default_rng([99, seed])
    power = mode == "power"
    used = [r["used"] for r in column]
    pool = [p for p in range(1, 18) if p not in fc.RARE_PLACES and p not in (4, 12)]
    pool = [[p] for p in pool] + [[4, 12]] + ([[p] for p in fc.RARE_PLACES] if power else [[]])
    places = fp.fake_column(pool, used, 0.5 if power else 0.0, rng)
    book = fp.Book()
    fm, (words, f), M = book.makers["B"], book.lists["B"], book.feats["B"]
    a, b = [r["s1"] for r in rows], [r["s2"] for r in rows]
    kinds = sorted(set(a))
    pf, X, firsts = rng.standard_normal(fm.dims()), [], []
    for r in rows:
        lp = np.log(f) + SIGMA * fm.to_words(np.sqrt(0.4) * pf + np.sqrt(0.6) * rng.standard_normal(fm.dims()))
        p = np.exp(lp - lp.max())
        x = rng.multinomial(len(lines[r["line"] - 1].words) - 1, p / p.sum()) @ M
        k = kinds.index(r["s1"])
        if power:
            for off in (0, 21, 42):
                x[off:off + 20] = np.roll(x[off:off + 20], k + 1)
        X.append(x)
        firsts.append(f"t{k % 6}" if power else words[rng.choice(len(words), p=f)][0])
    out = {"what": f"CHECK ONLY, made-up column and lines ({mode}, seed {seed}); not a result", **run(
        places, used, rate, np.array(X), firsts, a, b, SHUFFLES)}
    (RES / f"flair_fake_{mode}_{seed}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(mode, seed, json.dumps({t: [out["tests"][t]["p"], out["tests"][t]["verdict"]] for t in TESTS}), out["write it up as"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=["fake", "real"], required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--mode", choices=["null", "power"], default="null")
    a = ap.parse_args()
    real() if a.set == "real" else fake(a.seed, a.mode)
