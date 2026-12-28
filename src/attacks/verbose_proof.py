"""Round 22 fake-proof, rung 1-2: can collapse-then-break recover a VERBOSE cipher of known text?

A verbose cipher writes each plaintext letter as a group of several signs (here, fixed length 2), which
lengthens words and lowers per-sign entropy - the manuscript's signature. We make such a cipher of known
English, collapse every fixed block of signs into one 'super-sign', and run the proven homophonic breaker
(solve_homophonic.rs) on the super-signs. We grade against the known answer.

Proof only: the plaintext is a slice of the same corpus the model is built from, so recovery is optimistic;
this tests the COLLAPSE mechanism, not generalisation. The manuscript run (separate) uses held-out models
per candidate language.
"""
import subprocess, sys, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "big_en.txt"   # a large plain English text
EXE = HERE / "solver.exe"
WORK = HERE / "_verbose_work"
WORK.mkdir(exist_ok=True)

letters = "".join(c for c in CORPUS.read_text(encoding="utf-8", errors="ignore").lower() if c.isalpha())


def make_verbose(plain, pool=16, group_len=2, homophones=1, seed=0):
    rng = random.Random(seed)
    alph = sorted(set(plain))
    pool_signs = list(range(100, 100 + pool))
    import itertools
    allg = list(itertools.product(pool_signs, repeat=group_len))
    rng.shuffle(allg)
    key, used = {}, 0
    for a in alph:
        key[a] = [allg[used + i] for i in range(homophones)]
        used += homophones
    seq = []
    for ch in plain:
        g = rng.choice(key[ch])
        seq.extend(g)
    return seq, group_len


def collapse(seq, group_len, phase=0):
    sup = []
    i = phase
    while i + group_len <= len(seq):
        sup.append(tuple(seq[i:i + group_len]))
        i += group_len
    m = {}
    ids = [m.setdefault(s, len(m)) for s in sup]
    return ids, len(m)


def run(plain, homophones, seed, iters=4000000, restarts=40):
    seq, gl = make_verbose(plain, homophones=homophones, seed=seed)
    ids, nsup = collapse(seq, gl, phase=0)
    truth = plain[:len(ids)]
    (WORK / "c.txt").write_text(" ".join(map(str, ids)))
    (WORK / "p.txt").write_text(truth)
    out = subprocess.run([str(EXE), str(CORPUS), str(WORK / "c.txt"), str(WORK / "p.txt"),
                          str(iters), str(restarts), str(seed + 1), "1.0", "0.3", "40", "0.1"],
                         capture_output=True, text=True)
    first = out.stdout.splitlines()[0] if out.stdout else out.stderr[:200]
    return nsup, first


if __name__ == "__main__":
    plain = letters[700000:700000 + 500]
    print(f"plaintext: 500 letters; verbose cipher = each letter -> 2 signs (pool 16), then collapse pairs")
    print("RUNG 1 (fixed-length, one group per letter -> a substitution on super-signs):")
    # Effort is sized to the job: rung 1 is a plain substitution on super-signs and needs far less search
    # than Zodiac 408 did. (A first try at 4,000,000 x 40 took about an hour per break and was stopped.)
    for seed in (11, 22, 33):
        nsup, res = run(plain, homophones=1, seed=seed, iters=400000, restarts=12)
        print(f"  seed {seed}: {nsup} super-signs -> {res}", flush=True)
    print("RUNG 2 (homophonic verbose, 3 groups per letter -> homophonic on super-signs):", flush=True)
    for seed in (11, 22, 33):
        nsup, res = run(plain, homophones=3, seed=seed, iters=1500000, restarts=20)
        print(f"  seed {seed}: {nsup} super-signs -> {res}", flush=True)
