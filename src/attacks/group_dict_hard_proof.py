"""Proof for group_dict.segment_words on HARDER made-up ciphers (group_dict_hard_maker.py). Never touches the
manuscript.

PASS MARKS (fixed before any reported run; do not change after seeing results):
  - share of true group ends inside words that the tool finds (recall)        >= 95%
  - share of the tool's group ends inside words that are true (precision)     >= 95%
  - dictionary size found (different groups in the found cut) within 25% of the number of groups actually used
  - a cipher passes only if all three hold; a SETTING passes if at least 5 of its 6 ciphers pass
    (12-cipher setting: at least 10 of 12).
  Word ends are given to the tool, so they are NOT counted in recall or precision (only ends inside words are).

SETTINGS (all with word gaps kept, uneven homophone odds 70/20/10, pool of 20 signs):
  stage "ends":  head-plus-tail yes/no x copying errors 0/1/2/4% x Latin/Italian, 3,000 letters, seeds 1-3
                 (6 ciphers per setting: 3 seeds x 2 languages);
                 then head-plus-tail, 2% errors, 6,000 letters, seeds 1-6 for each language (12 ciphers).
  stage "solver": head-plus-tail, 2% errors, 3,000 letters, seeds 1-3 x 2 languages: half-and-half score
                 (0 = random map, 1 = real text, pass mark 0.5) for the found grouping, the true grouping, the
                 word-shuffled-plaintext control (same key, plaintext words in random order, then cut by the tool),
                 and a sign-shuffled control (the found cut's signs shuffled, cut again).
Practice seeds 90-99 are used for tuning only and are never reported here.

Run: python -I -u group_dict_hard_proof.py ends|solver [method]
     method: "base" (the original tool, cut per word) or "final" (the improved settings; see FINAL below)
"""
import random, sys, time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import group_dict as G
import group_dict_hard_eval as E
import group_dict_hard_maker as HM

LANGS = ["latin_1484_travel", "italian_1350s_chronicle"]
START = 3000
METHODS = {"base": {}, "final": {}}           # FINAL settings are filled in after tuning on practice seeds
try:
    from group_dict_hard_final import FINAL
    METHODS["final"] = FINAL
except ImportError:
    pass


def run_one(args):
    name, n, ht, err, seed, method = args
    words, tw, key = E.case(name, START, n, ht, err, seed)
    info = {}
    found = G.segment_words(words, info=info, **METHODS[method])
    m = E.measure(found, tw)
    m.update(name=name[:7], n=n, ht=ht, err=err, seed=seed, lam=info.get("chosen_lam"),
             st_true=E.group_stats(tw), st_found=E.group_stats(found))
    return m


def stage_ends(method):
    jobs = []
    for ht in (True, False):
        for err in (0.0, 0.01, 0.02, 0.04):
            for name in LANGS:
                for seed in (1, 2, 3):
                    jobs.append((name, 3000, ht, err, seed, method))
    for name in LANGS:
        for seed in range(1, 7):
            jobs.append((name, 6000, True, 0.02, seed, method))
    with ProcessPoolExecutor(12) as ex:
        res = list(ex.map(run_one, jobs))
    print(f"{'setting':<34}{'lang':<8}{'seed':>4} | {'recall':>6} {'prec':>6} | dict found/used | lam | pass")
    groups = {}
    for r in res:
        sk = f"{'head+tail' if r['ht'] else 'random groups'}, err {r['err']:.0%}, {r['n']} letters"
        groups.setdefault(sk, []).append(r)
        print(f"{sk:<34}{r['name']:<8}{r['seed']:>4} | {r['recall']:6.3f} {r['prec']:6.3f} | "
              f"{r['dict_found']:>4} / {r['dict_used']:<4} | {r['lam']} | {'pass' if r['ok'] else 'FAIL'}")
    print("\nby setting (needs 5 of 6, or 10 of 12):")
    for sk, rs in groups.items():
        k = sum(r["ok"] for r in rs); need = -(-5 * len(rs) // 6)
        mean = lambda f: sum(r[f] for r in rs) / len(rs)
        print(f"  {sk:<34} recall {mean('recall'):.3f} (min {min(r['recall'] for r in rs):.3f})  "
              f"prec {mean('prec'):.3f} (min {min(r['prec'] for r in rs):.3f})  "
              f"dict {mean('dict_found'):.1f} vs {mean('dict_used'):.1f}  -> {k}/{len(rs)} "
              f"{'PASS' if k >= need else 'FAIL'}")
    return res


def number(units):
    m = {}
    return [m.setdefault(u, len(m)) for u in units]


def stage_solver(method):
    import verbose_lang as V
    print("scale: 0 = random map, 1 = real text; pass mark 0.5", flush=True)
    jobs = []
    with ThreadPoolExecutor(6) as ex:
        for name in LANGS:
            lang = V.Lang(name)
            for seed in (1, 2, 3):
                words, tw, key = E.case(name, START, 3000, True, 0.02, seed)
                found = G.segment_words(words, **METHODS[method])
                pw = HM.plain_words(name, START, 3000, lang)
                pw = pw[:]; random.Random(700 + seed).shuffle(pw)
                swords, stw, skey = HM.make_hard(pw, head_tail=True, error_rate=0.02, seed=seed)
                assert skey == key
                sfound = G.segment_words(swords, **METHODS[method])
                flat = [s for w in words for s in w]
                shuf = flat[:]; random.Random(500 + seed).shuffle(shuf)
                lens = [len(w) for w in words]; sw, k = [], 0
                for L in lens:
                    sw.append(shuf[k:k + L]); k += L
                xfound = G.segment_words(sw, **METHODS[method])
                ids = {"found": number([g for w in found for g in w]), "true": number([g for w in tw for g in w]),
                       "wordshuf": number([g for w in sfound for g in w]),
                       "signshuf": number([g for w in xfound for g in w])}
                tag = f"gdH_{name[:3]}_{seed}_{method}"
                futs = {k: ex.submit(V.half_and_half, lang, v, f"{tag}_{k}") for k, v in ids.items()}
                m = E.measure(found, tw)
                jobs.append((name[:7], seed, m, futs, E.group_stats(tw), E.group_stats(found)))
        print(f"{'lang':<8}{'seed':>4} | {'found':>6} {'true':>6} {'wordshuf':>8} {'signshuf':>8} | recall prec | "
              f"groups/word true found | pair fill true found")
        for name, seed, m, futs, st, sf in jobs:
            sc = {k: f.result()[0] for k, f in futs.items()}
            print(f"{name:<8}{seed:>4} | {sc['found']:6.2f} {sc['true']:6.2f} {sc['wordshuf']:8.2f} "
                  f"{sc['signshuf']:8.2f} | {m['recall']:.3f} {m['prec']:.3f} | {st['groups_per_word']:.2f} "
                  f"{sf['groups_per_word']:.2f} | {st['pair_fill']:.3f} ({st['groups_distinct']}) "
                  f"{sf['pair_fill']:.3f} ({sf['groups_distinct']})", flush=True)


if __name__ == "__main__":
    t0 = time.time()
    stage = sys.argv[1] if len(sys.argv) > 1 else "ends"
    method = sys.argv[2] if len(sys.argv) > 2 else "base"
    print(f"marks: recall >= {E.RECALL_MIN}, precision >= {E.PREC_MIN}, dictionary within {E.DICT_TOL:.0%} of "
          f"groups used; 5 of 6 ciphers per setting. method = {method} {METHODS[method]}", flush=True)
    if stage == "ends":
        stage_ends(method)
    else:
        stage_solver(method)
    print(f"total {time.time() - t0:.0f} s", flush=True)
