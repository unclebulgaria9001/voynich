"""Proof for approach B (group_dict.py) on made-up mixed-length verbose ciphers. Never touches the manuscript.

For each language, code type (prefix-free or not) and seed it prints the half-and-half score (0 = random map,
1 = real text, pass mark 0.5) for:
  found   : the grouping group_dict.segment found from the signs alone
  true    : the true grouping (the best possible)
  pairs   : a deliberately wrong grouping (fixed pairs)
  shuffle : the same pipeline (segment, then score) on a sign-shuffled copy (false-alarm check)
plus how many true group ends the found grouping got (recall) and how many of its ends are true (precision), and
the dictionary size found against the true number of groups.

Run: python -I -u group_dict_proof.py [seeds]   (from src/attacks; default 3 seeds)
"""
import random, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as V
import group_dict as G
import group_dict_maker as M

LANGS = ["latin_1484_travel", "italian_1350s_chronicle"]
SEEDS = list(range(1, 1 + (int(sys.argv[1]) if len(sys.argv) > 1 else 3)))


def number(units):
    m = {}
    return [m.setdefault(u, len(m)) for u in units]


def main():
    t0 = time.time()
    print("scale: 0 = random map, 1 = real text; pass mark 0.5", flush=True)
    jobs = []
    with ThreadPoolExecutor(3) as ex:
        for name in LANGS:
            lang = V.Lang(name)
            plain = lang.held[3000:6000]
            for pf in (True, False):
                for seed in SEEDS:
                    seq, units, key = M.make_mixed(plain, prefix_free=pf, seed=seed)
                    info = {}
                    found = G.segment(seq, info=info)
                    shuf = seq[:]; random.Random(500 + seed).shuffle(shuf)
                    sinfo = {}
                    sfound = G.segment(shuf, info=sinfo)
                    tb, fb = G.boundaries(units), G.boundaries(found)
                    tag = f"gdB_{name[:3]}_{'pf' if pf else 'np'}_{seed}"
                    ids = {"found": number(found), "true": number(units), "pairs": V.collapse(seq, 2, 0),
                           "shuffle": number(sfound)}
                    futs = {k: ex.submit(V.half_and_half, lang, v, f"{tag}_{k}") for k, v in ids.items()}
                    meta = dict(name=name[:7], code="prefix-free" if pf else "not prefix-free", seed=seed,
                                signs=len(seq), recall=len(tb & fb) / len(tb), prec=len(tb & fb) / len(fb),
                                dict_found=info["dict_size"], dict_true=sum(len(v) for v in key.values()),
                                dict_used=len(set(units)), lam=info["chosen_lam"], shuf_dict=sinfo["dict_size"],
                                nids={k: len(set(v)) for k, v in ids.items()})
                    jobs.append((meta, futs))
        hdr = (f"{'lang':<8}{'code':<16}{'seed':>4} | {'found':>6} {'true':>6} {'pairs':>6} {'shuffle':>7} | "
               f"{'ends right':>10} {'ends prec':>9} | dict found/true(used) | shuffled dict | distinct ids f/t/p/s")
        print(hdr, flush=True)
        for meta, futs in jobs:
            sc = {k: f.result()[0] for k, f in futs.items()}
            n = meta["nids"]
            print(f"{meta['name']:<8}{meta['code']:<16}{meta['seed']:>4} | {sc['found']:6.2f} {sc['true']:6.2f} "
                  f"{sc['pairs']:6.2f} {sc['shuffle']:7.2f} | {meta['recall']:10.3f} {meta['prec']:9.3f} | "
                  f"{meta['dict_found']:>4} / {meta['dict_true']} ({meta['dict_used']}) lam {meta['lam']} | "
                  f"{meta['shuf_dict']:>5} | {n['found']}/{n['true']}/{n['pairs']}/{n['shuffle']}", flush=True)
    print(f"total {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
