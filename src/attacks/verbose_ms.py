"""Round 22, the manuscript run. Marks and settings are fixed in ROUND22-PLAN.md before this is run.

For each way of grouping the manuscript's signs into "super-signs", and each candidate language: fit a letter map
on the first half of the super-signs, read the second half with it, and score that on the scale 0 = random map,
1 = real text of that language (verbose_lang.half_and_half). Pass mark 0.5. Open pages only: the project's loader
leaves the held-back leaves out. No word is given a meaning; only scores are printed, never a decoded text.
"""
import collections, random, re, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import verbose_lang as vl
from loader import load, GLYPH

NSUPER = 3000                      # super-signs per run: 1,500 to fit on, 1,500 to check on
GROUPINGS = ["pairs from word start", "pairs from word end", "pairs across words, start 0",
             "pairs across words, start 1", "threes from word start"]
CONTROL_LANGS = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building"]


def glyph_words(words):
    return [GLYPH.findall(w) for w in words if w]


def group(gw, how):
    """gw: list of words, each a list of signs. Returns a list of super-signs (tuples)."""
    out = []
    if how.startswith("pairs across"):
        flat = [g for w in gw for g in w]; ph = int(how[-1])
        return [tuple(flat[i:i + 2]) for i in range(ph, len(flat) - 1, 2)]
    size = 3 if how.startswith("threes") else 2
    for w in gw:
        if how.endswith("end"):
            r = len(w) % size
            if r: out.append(tuple(w[:r]))
            out.extend(tuple(w[i:i + size]) for i in range(r, len(w), size))
        else:
            out.extend(tuple(w[i:i + size]) for i in range(0, len(w), size))
    return out


def ids_of(supers):
    m = {}
    return [m.setdefault(s, len(m)) for s in supers[:NSUPER]]


def texts():
    pages = load()                                                    # open pages only
    t = {}
    for lab in ("A", "B"):
        t[f"manuscript, Currier {lab}"] = glyph_words([w for p in pages if p.language == lab for l in p.lines
                                                       if str(l.kind).startswith("P") for w in l.words])
    a = t["manuscript, Currier A"]
    # control 1: a text made by a published copy-and-change method (Timm and Schinner), no meaning
    ts = [w for line in (HERE.parent.parent / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8").splitlines()
          if line and not line.startswith("#") for w in line.split()]
    t["control: copy-and-change fake"] = glyph_words(ts)
    # control 2: a chain mimic - each sign drawn from the two before it, as in Currier A (word gaps included)
    flat = [g for w in a for g in w + [" "]]
    nxt = collections.defaultdict(list)
    for i in range(2, len(flat)): nxt[(flat[i - 2], flat[i - 1])].append(flat[i])
    rng = random.Random(22); cur = (flat[0], flat[1]); gen = list(cur)
    while len(gen) < 40000:
        c = rng.choice(nxt.get(cur) or flat); gen.append(c); cur = (cur[1], c)
    t["control: chain mimic"] = [w.split("\x00") for w in "\x00".join(gen).split("\x00 \x00") if w]
    # control 3: Currier A with its words in random order
    sh = a[:]; random.Random(22).shuffle(sh); t["control: Currier A, words shuffled"] = sh
    return t


def job(a):
    tname, gname, lang, ids, tag = a
    s, raw, rand, unseen = vl.half_and_half(lang, ids, tag)
    return f"{tname:<36} | {gname:<28} | {lang.name:<30} | {len(set(ids)):>4} signs | unseen {unseen:>4.0%} | score {s:+.2f} {'PASS' if s >= 0.5 else ''}"


if __name__ == "__main__":
    langs = {n: vl.Lang(n) for n in vl.LANGS}
    T = texts(); jobs = []; k = 0
    for tname, gw in T.items():
        for gname in GROUPINGS:
            ids = ids_of(group(gw, gname))
            if len(ids) < NSUPER: print(f"SKIPPED (too short: {len(ids)}): {tname} | {gname}", flush=True); continue
            for n in (vl.LANGS if tname.startswith("manuscript") else CONTROL_LANGS):
                k += 1; jobs.append((tname, gname, langs[n], ids, f"ms{k}"))
    print(f"{len(jobs)} runs; scale 0 = random map, 1 = real text; pass mark 0.5", flush=True)
    with ThreadPoolExecutor(8) as ex:
        for line in ex.map(job, jobs): print(line, flush=True)
