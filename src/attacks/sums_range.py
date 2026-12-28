"""Round 23, step 1 (made-up ciphers only): what do verbose ciphers of real languages look like after the
dictionary tool has cut them?  This fixes the range that the manuscript will later be compared with.

For each language, code style, error rate and seed: encipher 1,000 words, cut with the final dictionary tool
(no language used), and record
  signs_per_word, groups_per_word, signs_per_group, groups_distinct,
  pair_fill   share of possible ordered pairs of groups that occur next to each other inside words,
  next_bits   how unpredictable a group is given the group before it inside a word (bits).
The same figures are recorded for the TRUE cut, to show how far the tool's cut moves them.
"""
import collections, json, math, sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as V
import group_dict as GD
import group_dict_hard_maker as HM
from group_dict_hard_eval import group_stats
from group_dict_hard_final import FINAL

LANGS = V.LANGS[:7]
NWORDS = 1000
STYLES = {"head+tail": dict(head_tail=True), "random": dict(head_tail=False),
          "more 1-sign groups": dict(head_tail=False, lw={1: 0.25, 2: 0.55, 3: 0.2}), "mostly 3 signs": dict(head_tail=False, lw={1: 0.1, 2: 0.3, 3: 0.6})}


def figures(gw):
    s = group_stats(gw); uni = collections.Counter(); big = collections.Counter()
    for w in gw:
        for a, b in zip(w, w[1:]): big[(a, b)] += 1; uni[a] += 1
    n = sum(big.values()); h = -sum(c / n * math.log2(c / uni[a]) for (a, b), c in big.items()) if n else 0.0
    signs = sum(len(g) for w in gw for g in w); groups = sum(len(w) for w in gw)
    return dict(signs_per_word=signs / len(gw), groups_per_word=groups / len(gw), signs_per_group=signs / groups,
                groups_distinct=s["groups_distinct"], pair_fill=s["pair_fill"], next_bits=h)


def cut_and_measure(words):
    """words: list of words, each a list of signs. Returns figures for the dictionary tool's cut."""
    return figures(GD.segment_words(words, **FINAL))


def one(job):
    try:
        return _one(job)
    except RuntimeError as e:          # the code maker could not build this code; skip it and say so
        return dict(skipped=list(job), why=str(e))


def _one(job):
    name, style, err, seed = job
    opts = dict(STYLES[style]); lw = opts.pop("lw", None)
    plain = HM.plain_words(name, 0, 9000)[:NWORDS]
    if lw:
        import random
        rng = random.Random(seed); letters = sorted(set("".join(plain)))
        nhom, groups, parts = HM._key_random(letters, rng, 20, 3, lw)
        key, k = {}, 0
        for a in letters: key[a] = groups[k:k + nhom[a]]; k += nhom[a]
        true = [[rng.choices(key[ch], weights=HM.SKEW[len(key[ch])])[0] for ch in w] for w in plain]
        erng = random.Random(10000 + seed); allsigns = list(range(100, 120))
        words = [[(erng.choice([x for x in allsigns if x != s]) if err and erng.random() < err else s) for g in gw for s in g] for gw in true]
    else:
        words, true, key = HM.make_hard(plain, error_rate=err, seed=seed, **opts)
    return dict(lang=name, style=style, err=err, seed=seed, letters_per_word=sum(map(len, plain)) / len(plain),
                true=figures(true), found=cut_and_measure(words))


if __name__ == "__main__":
    jobs = [(l, s, e, sd) for l in LANGS for s in STYLES for e in (0.0, 0.02) for sd in (1, 2)]
    out = []
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(one, jobs):
            if 'skipped' in r:
                print('SKIPPED', r, flush=True); continue
            out.append(r); f = r["found"]; t = r["true"]
            print(f"{r['lang'][:14]:<14} {r['style']:<14} err {r['err']:.2f} s{r['seed']} | letters/word {r['letters_per_word']:.2f} | signs/word {f['signs_per_word']:.2f} | groups/word found {f['groups_per_word']:.2f} true {t['groups_per_word']:.2f} | distinct {f['groups_distinct']} ({t['groups_distinct']}) | pair fill {f['pair_fill']:.3f} ({t['pair_fill']:.3f}) | next bits {f['next_bits']:.2f} ({t['next_bits']:.2f})", flush=True)
    json.dump(out, open(V.WORK / "sums_range.json", "w"), indent=1)
    for k in ("signs_per_word", "groups_per_word", "signs_per_group", "groups_distinct", "pair_fill", "next_bits"):
        v = sorted(r["found"][k] for r in out); print(f"RANGE {k}: {v[0]:.3f} to {v[-1]:.3f}")
