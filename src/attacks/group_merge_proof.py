"""Proof of approach A ("merge the commonest neighbours") on made-up mixed-length verbose ciphers.

For each language, code type (prefix-free or not) and seed it prints the half-and-half score (0 = random map,
1 = real text, pass mark 0.5) for:
  TRUE   the true grouping (the best we could hope for)
  PAIRS  a deliberately wrong grouping: fixed pairs of signs
  MERGE  the merge tool at several stopping sizes; the size is chosen two ways without the answer:
           best-of-k = the size with the highest half-and-half score (this choice inflates the score)
           mdl       = the size with the smallest description length (chosen without any fit, so no inflation)
  SHUF   the same merge pipeline on a sign-shuffled copy of the cipher, chosen the same two ways (false-alarm check)
and how many true group boundaries the merge grouping found.

Nothing here reads the manuscript. Run: python -I -u group_merge_proof.py [language ...]
"""
import random, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as vl
import group_merge as gm

LANGS = sys.argv[1:] or ["latin_1484_travel", "italian_1350s_chronicle"]
SEEDS = [1, 2, 3]
SIZES = [40, 65, 100]                                          # stopping sizes tried (distinct units)
POOL = 16
ex = ThreadPoolExecutor(3)                                     # the machine is shared: at most 3 fits at once


def run_setting(lang, prefix_free, seed):
    plain = lang.held[3000:6000]
    code = gm.make_mixed_code(sorted(set(plain)), pool=POOL, prefix_free=prefix_free, seed=seed)
    seq, true = gm.encipher(plain, code, seed)
    shuf = seq[:]; random.Random(seed + 99).shuffle(shuf)
    snaps = gm.segment_many(seq, SIZES); ssnaps = gm.segment_many(shuf, SIZES)
    t = f"gm_{lang.name[:5]}_{'pf' if prefix_free else 'np'}_{seed}"
    jobs = {"true": ex.submit(vl.half_and_half, lang, gm.number_units(true), t + "_true"),
            "pairs": ex.submit(vl.half_and_half, lang, vl.collapse(seq, 2, 0), t + "_pairs")}
    for s in SIZES:
        jobs[("m", s)] = ex.submit(vl.half_and_half, lang, gm.number_units(snaps[s]), f"{t}_m{s}")
        jobs[("s", s)] = ex.submit(vl.half_and_half, lang, gm.number_units(ssnaps[s]), f"{t}_s{s}")
    return dict(code=code, seq=seq, true=true, snaps=snaps, ssnaps=ssnaps, jobs=jobs,
                label=f"{lang.name[:7]:<7} {'prefix-free' if prefix_free else 'ambiguous  '} seed {seed}")


def report(r):
    J = {k: v.result()[0] for k, v in r["jobs"].items()}
    m = {s: J[("m", s)] for s in SIZES}; sh = {s: J[("s", s)] for s in SIZES}
    mdl_m = min(SIZES, key=lambda s: gm.mdl_bits(r["snaps"][s], POOL))
    mdl_s = min(SIZES, key=lambda s: gm.mdl_bits(r["ssnaps"][s], POOL))
    best_m = max(SIZES, key=m.get); best_s = max(SIZES, key=sh.get)
    rec, prec = gm.boundary_match(r["snaps"][best_m], r["true"])
    rec2, prec2 = gm.boundary_match(r["snaps"][mdl_m], r["true"])
    ngroups = sum(len(v) for v in r["code"].values())
    print(f"{r['label']} | groups {ngroups:>2}, signs {len(r['seq'])} | TRUE {J['true']:.2f} | PAIRS {J['pairs']:.2f} | "
          f"MERGE " + " ".join(f"{s}:{m[s]:.2f}" for s in SIZES) +
          f" -> best {m[best_m]:.2f} (size {best_m}), mdl {m[mdl_m]:.2f} (size {mdl_m}) | "
          f"SHUF " + " ".join(f"{s}:{sh[s]:.2f}" for s in SIZES) +
          f" -> best {sh[best_s]:.2f}, mdl {sh[mdl_s]:.2f} | boundaries at best: found {rec:.0%} of true, "
          f"{prec:.0%} of found are true; at mdl: {rec2:.0%} / {prec2:.0%}", flush=True)
    return dict(true=J["true"], pairs=J["pairs"], best=m[best_m], mdl=m[mdl_m], mean=sum(m.values()) / len(m),
                sbest=sh[best_s], smdl=sh[mdl_s], smean=sum(sh.values()) / len(sh), rec=rec, prec=prec)


if __name__ == "__main__":
    t0 = time.time()
    print("scale: 0 = random map, 1 = real text; pass mark 0.5. Sizes tried:", SIZES, flush=True)
    langs = [vl.Lang(n) for n in LANGS]
    pending = [run_setting(lang, pf, sd) for lang in langs for pf in (True, False) for sd in SEEDS]
    rows = [report(r) for r in pending]                        # jobs queue in this order, so lines come out in order
    n = len(rows); avg = lambda k: sum(x[k] for x in rows) / n
    print(f"\nAVERAGE over {n}: TRUE {avg('true'):.2f} | PAIRS {avg('pairs'):.2f} | MERGE best-of-{len(SIZES)} "
          f"{avg('best'):.2f}, mdl pick {avg('mdl'):.2f}, mean of sizes {avg('mean'):.2f} | SHUF best-of-{len(SIZES)} "
          f"{avg('sbest'):.2f}, mdl pick {avg('smdl'):.2f}, mean {avg('smean'):.2f}")
    print(f"picking the best of {len(SIZES)} sizes adds on average {avg('best') - avg('mean'):.2f} on the real "
          f"ciphers and {avg('sbest') - avg('smean'):.2f} on the shuffled ones")
    print(f"passes (merge >= 0.5): best-of-k {sum(x['best'] >= 0.5 for x in rows)}/{n}, mdl {sum(x['mdl'] >= 0.5 for x in rows)}/{n}; "
          f"false alarms (shuffled >= 0.5): best-of-k {sum(x['sbest'] >= 0.5 for x in rows)}/{n}, "
          f"mdl {sum(x['smdl'] >= 0.5 for x in rows)}/{n}")
    print(f"time {time.time() - t0:.0f} s")
