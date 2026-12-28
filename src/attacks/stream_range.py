"""Round 24, step 1 (made-up ciphers only): the same measurement as sums_range.py, but for a cipher that IGNORES
word breaks. The plaintext is run together with no gaps and written out in lines; each line is cut by the
dictionary tool (a group may not cross a line end). About 4,000 signs per cipher.
Figures kept: signs_per_group, groups_distinct, pair_fill, next_bits (see sums_range.py)."""
import json, random, sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_lang as V
import group_dict_hard_maker as HM
import sums_range as SR

NSIGNS = 4000


def lines_of(seq_words, nsigns=NSIGNS):
    out, n = [], 0
    for w in seq_words:
        if n + len(w) > nsigns: break
        out.append(w); n += len(w)
    return out


def _one(job):
    name, style, err, seed = job
    letters = "".join(HM.plain_words(name, 0, 9000)); rng = random.Random(1000 + seed); chunks = []; i = 0
    while i < len(letters):
        k = rng.randint(14, 22); chunks.append(letters[i:i + k]); i += k
    opts = dict(SR.STYLES[style]); lw = opts.pop("lw", None)
    if lw:
        r2 = random.Random(seed); alph = sorted(set(letters))
        nhom, groups, parts = HM._key_random(alph, r2, 20, 3, lw)
        key, k = {}, 0
        for a in alph: key[a] = groups[k:k + nhom[a]]; k += nhom[a]
        true = [[r2.choices(key[ch], weights=HM.SKEW[len(key[ch])])[0] for ch in w] for w in chunks]
        erng = random.Random(10000 + seed); allsigns = list(range(100, 120))
        words = [[(erng.choice([x for x in allsigns if x != s]) if err and erng.random() < err else s) for g in gw for s in g] for gw in true]
    else:
        words, true, key = HM.make_hard(chunks, error_rate=err, seed=seed, **opts)
    words = lines_of(words); true = true[:len(words)]
    return dict(lang=name, style=style, err=err, seed=seed, true=SR.figures(true), found=SR.cut_and_measure(words))


def one(job):
    try: return _one(job)
    except RuntimeError as e: return dict(skipped=list(job), why=str(e))


if __name__ == "__main__":
    jobs = [(l, s, e, sd) for l in SR.LANGS for s in SR.STYLES for e in (0.0, 0.02) for sd in (1, 2)]
    out = []
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(one, jobs):
            if "skipped" in r: print("SKIPPED", r, flush=True); continue
            out.append(r); f, t = r["found"], r["true"]
            print(f"{r['lang'][:14]:<14} {r['style']:<18} err {r['err']:.2f} s{r['seed']} | signs/group {f['signs_per_group']:.2f} ({t['signs_per_group']:.2f}) | distinct {f['groups_distinct']} ({t['groups_distinct']}) | pair fill {f['pair_fill']:.3f} ({t['pair_fill']:.3f}) | next bits {f['next_bits']:.2f} ({t['next_bits']:.2f})", flush=True)
    json.dump(out, open(V.WORK / "stream_range.json", "w"), indent=1)
    for k in ("signs_per_group", "groups_distinct", "pair_fill", "next_bits"):
        v = sorted(r["found"][k] for r in out); t = sorted(r["true"][k] for r in out)
        print(f"RANGE {k}: found {v[0]:.3f} to {v[-1]:.3f} | true {t[0]:.3f} to {t[-1]:.3f}")
