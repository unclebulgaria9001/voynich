"""Tuning runs for group_dict on PRACTICE seeds 90-99 only (never the reported seeds). Never touches the manuscript.

Run: python -I -u group_dict_hard_practice.py '<python dict of segment_words options>' [label]
"""
import ast, sys, time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import group_dict as G
import group_dict_hard_eval as E

LANGS = ["latin_1484_travel", "italian_1350s_chronicle"]
SEEDS = range(90, 100)
SETTINGS = [(True, 0.0), (True, 0.02), (True, 0.04), (False, 0.02)]


def one(a):
    name, ht, err, seed, opts = a
    words, tw, key = E.case(name, 3000, 3000, ht, err, seed)
    f = G.segment_words(words, **opts)
    return (ht, err), E.measure(f, tw)


if __name__ == "__main__":
    opts = ast.literal_eval(sys.argv[1]) if len(sys.argv) > 1 else {}
    t0 = time.time()
    jobs = [(n, ht, e, s, opts) for ht, e in SETTINGS for n in LANGS for s in SEEDS]
    with ProcessPoolExecutor(14) as ex:
        res = list(ex.map(one, jobs))
    line = []
    for st in SETTINGS:
        rs = [m for k, m in res if k == st]
        mean = lambda f: sum(r[f] for r in rs) / len(rs)
        line.append(f"{'HT' if st[0] else 'RG'} {st[1]:.0%}: rec {mean('recall'):.3f} prec {mean('prec'):.3f} "
                    f"dict {mean('dict_found'):.1f}/{mean('dict_used'):.1f} pass {sum(r['ok'] for r in rs)}/{len(rs)}")
    print((sys.argv[2] if len(sys.argv) > 2 else str(opts)), f"({time.time()-t0:.0f}s)")
    for l in line: print("   ", l)
