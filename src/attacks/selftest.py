"""Attack bank self-test: prove the homophonic solver on known-answer fakes. No page is loaded.

Run:  python -I src/attacks/selftest.py
It makes fakes whose answer we know, solves them, and prints the share of letters recovered. A trusted
tool recovers plain and homophonic fakes well, and does NOT pretend to read a random control. The
transposed fake is expected to fail here, because undoing the read-order is a separate tool (transpose).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from attacks.score import NgramScore
from attacks import fakes
from attacks.solve_homophonic import solve

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = ROOT / "data" / "compare" / "latin_1484_travel.train.txt"
_text = "".join(c.lower() if c.isalpha() else " " for c in CORPUS.read_text(encoding="utf-8", errors="ignore"))
_text = " ".join(_text.split())
# hold out a slice as the secret plaintext; train the scorer on the rest
PLAIN = _text[20000:20500]
REF = _text[:18000] + _text[22000:]            # the rest of the corpus, held-out slice removed
_SCORER = NgramScore(REF, n=4)


def run(kind, **kw):
    fk = fakes.make_cipher(PLAIN, kind=kind, seed=1, **kw)
    scorer = _SCORER
    res = solve(fk["signs"], scorer, restarts=25, sweeps=12, seed=2)
    rec = fakes.recovered(res["letters"], fk["truth"])
    print(f"  {kind:11s} signs={len(set(fk['signs'])):3d}  recovered={rec:5.0%}  model-score={res['score']:9.1f}")
    return rec


def main():
    print("homophonic solver, proved on known-answer fakes:")
    r_plain = run("plain")
    r_homo = run("homophonic", homophones=3)
    r_null = run("nulls", homophones=3, null_rate=0.12)
    r_tran = run("transposed", homophones=3, cols=7)
    print("\nreading:")
    print(f"  plain recovered {r_plain:.0%} and homophonic {r_homo:.0%} -> the engine works" if min(r_plain, r_homo) > 0.8
          else f"  WEAK: plain {r_plain:.0%}, homophonic {r_homo:.0%} -> needs more steps or a bigger reference")
    print(f"  nulls recovered {r_null:.0%} (some loss is expected; a null tool will lift this)")
    print(f"  transposed recovered {r_tran:.0%} (expected low: needs the transpose tool first)")


if __name__ == "__main__":
    main()
