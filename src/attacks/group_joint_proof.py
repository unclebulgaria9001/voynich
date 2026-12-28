"""Proof of approach C (group_joint.py) on made-up MIXED-length verbose ciphers.

For each language, each kind of code (prefix-free or not) and each seed, it prints:
  recovered - the half-and-half score with the grouping found by group_joint. The cut and the table are learned
              on the FIRST half of the signs only; the second half is cut with the table frozen. The Rust solver
              then fits a letter map on the first-half units and reads the second-half units with it.
  direct    - the same second half read with group_joint's own frozen table (no Rust solver).
  true      - the score with the TRUE grouping (upper bound).
  pairs     - the score with a deliberately wrong grouping (fixed pairs of signs).
  shuffled  - the whole recovered pipeline run on a copy of the cipher with its signs shuffled (false-alarm check).
  bounds    - share of true group boundaries found (recall) and share of found boundaries that are true
              (precision), on the first half (learned) and the second half (cut with the frozen table).
Scale: 0 = random map, 1 = real text; pass mark 0.5.

Run: python -I -u group_joint_proof.py [seeds]      (from src/attacks; never reads the manuscript)
"""
import sys, json, random, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
import verbose_lang as vl
import group_joint as gj
import group_joint_maker as mk

LANGS = ["latin_1484_travel", "italian_1350s_chronicle"]
KINDS = [("pf", True), ("free", False)]
SEEDS = [int(x) for x in (sys.argv[1].split(",") if len(sys.argv) > 1 else ["1", "2", "3"])]
STARTS = 8
OUT = vl.WORK / "group_joint_results.json"


def half_and_half_split(lang, ids, split, tag):
    """verbose_lang.half_and_half, but with the split point given (so it falls where our first half ends)."""
    key = vl.fit(lang, ids[:split], tag)
    second = "".join(key.get(s, "?") for s in ids[split:])
    raw = lang.per_letter(second)
    rs = []
    for k in range(5):
        rnd = random.Random(1000 + k); rkey = {s: rnd.choices(lang.letters, lang.weights)[0] for s in set(ids)}
        rs.append(lang.per_letter("".join(rkey[s] for s in ids[split:])))
    rand = sum(rs) / len(rs)
    return (raw - rand) / (lang.real - rand)


def scaled_direct(lang, units2, table, ids_all):
    """Score the second half read with our own frozen table, on the same 0..1 scale (same random-map baseline)."""
    t = table[0]
    second = "".join(chr(97 + t[u]) if u in t else "?" for u in units2)
    raw = lang.per_letter(second)
    ids2 = ids_all[len(ids_all) - len(units2):]
    rs = []
    for k in range(5):
        rnd = random.Random(1000 + k); rkey = {s: rnd.choices(lang.letters, lang.weights)[0] for s in set(ids_all)}
        rs.append(lang.per_letter("".join(rkey[s] for s in ids2)))
    rand = sum(rs) / len(rs)
    return (raw - rand) / (lang.real - rand)


def boundaries(units, offset=0):
    b = set(); p = offset
    for u in units:
        p += len(u); b.add(p)
    return b


def make(name, lang, kind_pf, seed):
    seq, units, key = mk.make_mixed(lang.held[3000:6000], pool=18, prefix_free=kind_pf, seed=seed)
    return seq, units, key


def seg_job(args):
    """Runs in a worker process: learn on the first half, cut the second half with the frozen table."""
    model, seq, seed = args
    h = len(seq) // 2
    t = time.time()
    u1, table, info = gj.segment_with_table(seq[:h], model=model, starts=STARTS, rounds=15, seed=seed)
    u2 = gj.cut_frozen(seq[h:], table, model)
    return u1, u2, table, info, time.time() - t


def ids_of(units):
    m = {}
    return [m.setdefault(u, len(m)) for u in units]


def main():
    langs = {n: vl.Lang(n) for n in LANGS}          # built once here, so the model files are written once
    models = {n: gj.Model(langs[n]) for n in LANGS}
    results = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    def save():
        OUT.write_text(json.dumps(results, indent=1), encoding="utf-8")

    fits = ThreadPoolExecutor(3)                     # at most 3 solver runs at a time
    segs = ProcessPoolExecutor(5)
    fut_fit = {}; fut_seg = {}
    jobs = []
    for n in LANGS:
        for kname, pf in KINDS:
            for s in SEEDS:
                k = f"{n}|{kname}|{s}"
                seq, units, key = make(n, langs[n], pf, s)
                sh = seq[:]; random.Random(s + 1000).shuffle(sh)
                jobs.append((k, n, seq, units, sh))
                r = results.setdefault(k, {})
                r["prefix_free_check"] = mk.is_prefix_free(key)
                r["signs"] = len(seq); r["groups_in_code"] = sum(len(v) for v in key.values())
                if "true" not in r:
                    fut_fit[(k, "true")] = fits.submit(vl.half_and_half, langs[n], ids_of(units), f"gj_{k}_true".replace("|", "_"))
                if "pairs" not in r:
                    fut_fit[(k, "pairs")] = fits.submit(vl.half_and_half, langs[n], vl.collapse(seq, 2, 0), f"gj_{k}_pairs".replace("|", "_"))
                if "recovered" not in r:
                    fut_seg[(k, "recovered")] = segs.submit(seg_job, (models[n], seq, s))
                if "shuffled" not in r:
                    fut_seg[(k, "shuffled")] = segs.submit(seg_job, (models[n], sh, s))
    save()
    jobmap = {j[0]: j for j in jobs}
    # as each cut finishes, score it directly and queue its solver fit
    back = {f: kw for kw, f in fut_seg.items()}
    for f in as_completed(back):
        k, what = back[f]
        u1, u2, table, info, secs = f.result()
        _, n, seq, units, sh = jobmap[k]
        lang = langs[n]
        allu = u1 + u2; ids = ids_of(allu)
        r = results[k]
        r[what + "_direct"] = scaled_direct(lang, u2, table, ids)
        r[what + "_seconds"] = round(secs)
        r[what + "_start_scores"] = [round(x, 4) for x in info]
        r[what + "_units"] = [len(u1), len(u2)]
        if what == "recovered":
            h = len(seq) // 2
            tb = boundaries(units); tb1 = {b for b in tb if b <= h}; tb2 = {b for b in tb if b > h}
            rb1 = boundaries(u1); rb2 = boundaries(u2, h)
            r["bounds_first"] = [len(rb1 & tb1) / len(tb1), len(rb1 & tb1) / len(rb1)]
            r["bounds_second"] = [len(rb2 & tb2) / len(tb2), len(rb2 & tb2) / len(rb2)]
        save()
        print(f"cut done {k} {what}: direct {r[what + '_direct']:.2f}, {secs:.0f}s", flush=True)
        fut_fit[(k, what)] = fits.submit(half_and_half_split, lang, ids, len(u1), f"gj_{k}_{what}".replace("|", "_"))
    for (k, what), f in fut_fit.items():
        v = f.result()
        results[k][what] = v[0] if isinstance(v, tuple) else v
        save()
        print(f"fit done {k} {what}: {results[k][what]:.2f}", flush=True)
    fits.shutdown(); segs.shutdown()

    print()
    print("scale: 0 = random map, 1 = real text; pass mark 0.5")
    print(f"{'language':<24}{'code':<6}{'seed':>4} | {'recovered':>9} {'direct':>6} | {'true':>5} {'pairs':>5} | "
          f"{'shuffled':>8} {'sh.direct':>9} | {'bounds 1st half':>15} | {'bounds 2nd half':>15}")
    for k, r in results.items():
        n, kname, s = k.split("|")
        if n not in LANGS or int(s) not in SEEDS: continue
        f = lambda x: f"{r[x]:.2f}" if x in r else "-"
        b1 = r.get("bounds_first", [0, 0]); b2 = r.get("bounds_second", [0, 0])
        print(f"{n:<24}{kname:<6}{s:>4} | {f('recovered'):>9} {f('recovered_direct'):>6} | {f('true'):>5} {f('pairs'):>5} | "
              f"{f('shuffled'):>8} {f('shuffled_direct'):>9} | {b1[0]:6.3f} / {b1[1]:6.3f} | {b2[0]:6.3f} / {b2[1]:6.3f}")
    print("bounds = share of true boundaries found / share of found boundaries that are true")


if __name__ == "__main__":
    main()
