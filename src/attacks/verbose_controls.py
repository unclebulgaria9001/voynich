"""Round 22 fake-proof, the controls. Same made-up verbose ciphers as verbose_proof.py, but:
  - HELD-OUT: the plaintext is cut out of the text the language model is built from (a fair test);
  - SHUFFLED: the super-signs are put in random order (the solver should score far lower and read nothing);
  - WRONG PHASE: the pairs are cut one sign off (what happens if we guess the grouping wrong).
Usage: python verbose_controls.py <large plain English text>
"""
import random, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:2]; sys.path.insert(0, str(HERE))
import verbose_proof as vp

WORK = vp.WORK
letters = vp.letters
plain = letters[700000:700500]
held = WORK / "corpus_heldout.txt"
held.write_text(letters[:690000] + " " + letters[710000:], encoding="utf-8")           # the model never sees the plaintext


def solve(ids, truth, seed, iters=600000, restarts=10):
    (WORK / "c.txt").write_text(" ".join(map(str, ids))); (WORK / "p.txt").write_text(truth)
    out = subprocess.run([str(vp.EXE), str(held), str(WORK / "c.txt"), str(WORK / "p.txt"), str(iters), str(restarts),
                          str(seed + 1), "1.0", "0.3", "40", "0.1"], capture_output=True, text=True).stdout
    rec = re.search(r"= (\d+)%", out); obj = re.search(r"found obj (-?\d+)", out)
    return int(rec.group(1)), int(obj.group(1))


for hom in (1, 3):
    print(f"--- {hom} group(s) per letter ---", flush=True)
    for seed in (11, 22, 33):
        seq, gl = vp.make_verbose(plain, homophones=hom, seed=seed)
        ids, n = vp.collapse(seq, gl, 0)
        r, o = solve(ids, plain[:len(ids)], seed)
        sh = ids[:]; random.Random(seed).shuffle(sh)
        rs, os_ = solve(sh, plain[:len(sh)], seed)
        ids1, n1 = vp.collapse(seq, gl, 1)
        r1, o1 = solve(ids1, plain[:len(ids1)], seed)
        print(f"seed {seed}: held-out {r}% (score {o}) | shuffled {rs}% (score {os_}, gap {o - os_}) | "
              f"wrong phase {r1}% ({n1} super-signs, score {o1})", flush=True)
