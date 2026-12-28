"""Round 22 fake-proof: a pass mark that does not depend on how many distinct signs a grouping makes.

Fit the letter map on the FIRST half of a cipher only, then read the SECOND half with that map and score it
with a separate 4-letter model. A true map carries over to text it was not fitted on; a map that only looks
good because it had many signs to play with does not. Each score is per letter (higher is better), next to
the same score for the true plaintext and for a random map.
Usage: python verbose_crosscheck.py <large plain English text>
"""
import collections, math, random, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:2]; sys.path.insert(0, str(HERE))
import verbose_proof as vp

WORK = vp.WORK
az = "".join(c for c in vp.letters if "a" <= c <= "z")
plain = az[700000:701000]                                   # 1,000 letters: 500 to fit on, 500 to check on
model_text = az[:690000] + az[710000:]
held = WORK / "corpus_heldout_az.txt"; held.write_text(model_text)
N = 4
cnt = collections.Counter(model_text[i:i + N] for i in range(0, len(model_text) - N))
ctx = collections.Counter(model_text[i:i + N - 1] for i in range(0, len(model_text) - N))


def per_letter(text):
    """Mean log10 chance of each letter given the 3 before it ('?' = a sign the map never saw)."""
    tot = 0.0; n = 0
    for i in range(N - 1, len(text)):
        g = text[i - N + 1:i + 1]
        tot += math.log10(1 / 26) if "?" in g else math.log10((cnt[g] + 0.1) / (ctx[g[:-1]] + 2.6)); n += 1
    return tot / n


def fit(ids, truth, seed, iters=600000, restarts=10):
    (WORK / "c2.txt").write_text(" ".join(map(str, ids))); (WORK / "p2.txt").write_text(truth)
    out = subprocess.run([str(vp.EXE), str(held), str(WORK / "c2.txt"), str(WORK / "p2.txt"), str(iters), str(restarts),
                          str(seed + 1), "1.0", "0.3", "40", "0.1"], capture_output=True, text=True).stdout
    dec = re.search(r"decoded:\s*(\S+)", out).group(1)
    return dict(zip(ids, dec))                                # a sign always decodes to one letter


def trial(hom, seed, phase):
    seq, gl = vp.make_verbose(plain, homophones=hom, seed=seed)
    ids, n = vp.collapse(seq, gl, phase)
    h = len(ids) // 2
    key = fit(ids[:h], plain[:h], seed)
    second = "".join(key.get(s, "?") for s in ids[h:])
    rnd = random.Random(seed); rkey = {s: rnd.choice("etaoinshrdlu") for s in set(ids)}
    return n, per_letter(second), second.count("?") / len(second), per_letter("".join(rkey[s] for s in ids[h:]))


print(f"true plaintext, second half: {per_letter(plain[500:]):.3f} per letter", flush=True)
for hom in (1, 3):
    for seed in (11, 22, 33):
        n0, s0, u0, r0 = trial(hom, seed, 0); n1, s1, u1, r1 = trial(hom, seed, 1)
        print(f"{hom} group(s)/letter seed {seed}: RIGHT grouping {s0:.3f} ({n0} signs, {u0:.0%} unseen) | "
              f"WRONG grouping {s1:.3f} ({n1} signs, {u1:.0%} unseen) | random map {r0:.3f}", flush=True)
