"""Zodiac crib test: the planted known-answer proof, on FAKE pages only.

Fake pages copy only the SHAPE of the six open zodiac pages (how many label lines, words per line, word lengths,
ring words and their lengths). Their words are real plain text (Latin, Italian or German) enciphered under the
family being tested, with the right sign's name put in on some pages, then spoiled with copying errors at the rate
the two typed copies of the manuscript disagree (results/zodiac_noise.json). No crib search is run on a real page.

    python -I src/zodiac_plant.py --part NAME --family a --unit labels --level 6 --reps 40 [--place label|ring]
                                  [--decoy cipher|voynich] [--lang latin] [--calib]
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zodiac_core import (MIN_SIGNS, OPEN_PAGES, PAGES, SEED, Run, p_sign, p_word, real_shape)
from zodiac_cribs import CRIBS, MERGE_CLASSES, norm, skeleton

ROOT = Path(__file__).resolve().parent.parent
POOLS = {"latin": ROOT / "data/shelf3/latin.txt", "italian": ROOT / "data/shelf3/italian.txt",
         "german": ROOT / "data/shelf3/german.txt"}
NOISE = json.loads((ROOT / "results/zodiac_noise.json").read_text(encoding="utf-8"))
SUB_RATE = NOISE["share of signs that differ, in words of equal length"]       # 0.013
INDEL_RATE = NOISE["share of words whose length in signs differs"]             # 0.039
PROOF_WORD_SHUFFLES = 1000      # main null: pass = no shuffle reaches the real score: p = 1/1001, below 0.05/48
PROOF_SIGN_SHUFFLES = 200       # check: pass = at most 9 reach it: p <= 10/201 = 0.0498
CALIB_SHUFFLES = 200            # null cases only: a full p from 200 shuffles, to check the p values are fair


def plain_pool(lang, family):
    words = POOLS[lang].read_text(encoding="utf-8").split()
    by_len = {}
    for w in words:
        s = skeleton(w) if family == "b" else norm(w)
        if s:
            by_len.setdefault(len(s), []).append(s)
    return by_len


def voynich_pool():
    """Decoy words from real label words on OPEN pages that are NOT zodiac pages (realistic sign habits)."""
    from loader import glyphs, load
    by_len = {}
    for p in load():
        if p.section == "zodiac":
            continue
        for l in p.lines:
            if l.kind[:1] == "L":
                for w in l.words:
                    g = tuple(glyphs(w))
                    by_len.setdefault(len(g), []).append(g)
    return by_len


def pick(by_len, n, rng):
    for d in (0, 1, -1, 2, -2, 3, -3):
        if by_len.get(n + d):
            return rng.choice(by_len[n + d])
    return rng.choice(by_len[min(by_len, key=lambda k: abs(k - n))])


def noisy(word, alphabet, rng):
    w = [s if rng.random() >= SUB_RATE else rng.choice([a for a in alphabet if a != s]) for s in word]
    if rng.random() < INDEL_RATE:
        if len(w) > 1 and rng.random() < 0.5:
            del w[rng.randrange(len(w))]
        else:
            w.insert(rng.randrange(len(w) + 1), rng.choice(alphabet))
    return tuple(w)


def fake_book(rng, shape, family, lang, level, place, decoy, pool):
    """Six fake pages. level: how many pages carry their sign's name (0 = none)."""
    merge = rng.choice(MERGE_CLASSES) if family == "c" else None
    if decoy == "voynich":
        common = {}
        for ws in pool.values():
            for w in ws:
                for s in w:
                    common[s] = common.get(s, 0) + 1
        alphabet = sorted(common, key=lambda s: -common[s])[:26]
    else:
        alphabet = list(range(26))
    letters = [chr(97 + i) for i in range(26)]
    key = dict(zip(letters, rng.sample(alphabet, 26)))
    if merge:
        for c in merge[1:]:
            key[c] = key[merge[0]]

    def enc(text):
        """text: already a skeleton for family b, already normalised for a and c."""
        return tuple(key[c] for c in text)

    named = set(rng.sample(PAGES, level))
    pages = {}
    for p in PAGES:
        sh = shape[p]
        if decoy == "voynich":
            labels = [[pick(pool, n, rng) for n in line] for line in sh["labels"]]
            ring = [pick(pool, n, rng) for n in sh["ring"]]
        else:
            labels = [[enc(pick(pool, n, rng)) for n in line] for line in sh["labels"]]
            ring = [enc(pick(pool, n, rng)) for n in sh["ring"]]
        if p in named:
            raw = rng.choice(CRIBS[lang]["sign"][OPEN_PAGES[p]])
            name = enc(skeleton(raw) if family == "b" else norm(raw))
            if place == "label":
                li = rng.randrange(len(labels))
                labels[li][rng.randrange(len(labels[li]))] = name
            else:
                ring[rng.randrange(len(ring))] = name
        pages[p] = {"labels": [[noisy(w, alphabet, rng) for w in line] for line in labels],
                    "ring": [noisy(w, alphabet, rng) for w in ring]}
    return pages, sorted(named), merge


def one_case(rng, shape, a, pool):
    t0 = time.time()
    pages, named, merge = fake_book(rng, shape, a.family, a.lang, a.level, a.place, a.decoy, pool)
    run = Run(pages, a.lang, a.family, a.unit)
    d = run.describe(run.true)
    rec = {"named pages": named, "merge class": "".join(merge) if merge else None,
           "pairs in graph": sum(len(g.nodes) for g in run.graphs), **d}
    shape_ok = d["signs matched"] >= MIN_SIGNS
    rec["shape ok"] = shape_ok
    srng = random.Random(rng.random())
    if a.calib:
        rec["calibration p, words moved (200)"] = p_word(run, d["score"], CALIB_SHUFFLES, srng)[0]
        rec["calibration p, wrong signs (200)"] = p_sign(run, d["score"], CALIB_SHUFFLES, srng)[0]
    main_ok = check_ok = None
    if shape_ok and d["score"]:
        p, c, n = p_word(run, d["score"], PROOF_WORD_SHUFFLES, srng, stop_after=0)
        main_ok = c == 0
        rec["word shuffles reaching the real score"] = c
        rec["word shuffles done"] = n
        if main_ok:
            p, c, n = p_sign(run, d["score"], PROOF_SIGN_SHUFFLES, srng, stop_after=9)
            check_ok = c <= 9
            rec["wrong-sign shuffles reaching the real score"] = c
            rec["wrong-sign shuffles done"] = n
    rec["main test passed (words moved)"] = main_ok
    rec["check passed (wrong signs)"] = check_ok
    rec["lead"] = bool(shape_ok and main_ok and check_ok)
    rec["seconds"] = round(time.time() - t0, 2)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True)
    ap.add_argument("--family", choices="abc", required=True)
    ap.add_argument("--unit", choices=("labels", "all"), required=True)
    ap.add_argument("--level", type=int, required=True)
    ap.add_argument("--reps", type=int, default=40)
    ap.add_argument("--place", choices=("label", "ring"), default="label")
    ap.add_argument("--decoy", choices=("cipher", "voynich"), default="cipher")
    ap.add_argument("--lang", choices=tuple(POOLS), default="latin")
    ap.add_argument("--calib", action="store_true")
    a = ap.parse_args()
    if a.decoy == "voynich" and a.family != "a":
        sys.exit("voynich decoys are only for family a")
    shape = real_shape()
    pool = voynich_pool() if a.decoy == "voynich" else plain_pool(a.lang, a.family)
    seed = SEED + sum((i + 1) * ord(c) for i, c in enumerate(a.part)) * 7919
    rng = random.Random(seed)
    cases = []
    t0 = time.time()
    for i in range(a.reps):
        cases.append(one_case(rng, shape, a, pool))
        print(a.part, i, cases[-1]["signs matched"], cases[-1]["lead"], cases[-1]["seconds"], flush=True)
    leads = sum(c["lead"] for c in cases)
    out = {"part": a.part, "settings": vars(a), "seed": seed, "noise": {"sign change": SUB_RATE,
           "sign added or lost": INDEL_RATE}, "cases": len(cases), "leads": leads,
           "share called a lead": round(leads / len(cases), 3), "seconds": round(time.time() - t0, 1),
           "every case": cases}
    if a.calib:
        out["calibration"] = {}
        for key in ("calibration p, words moved (200)", "calibration p, wrong signs (200)"):
            ps = [c[key] for c in cases]
            out["calibration"][key] = {"share p <= 0.05": round(sum(p <= 0.05 for p in ps) / len(ps), 3),
                                       "share p <= 0.01": round(sum(p <= 0.01 for p in ps) / len(ps), 3)}
    (ROOT / f"results/zodiac_planted_{a.part}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "every case"}))


if __name__ == "__main__":
    main()
