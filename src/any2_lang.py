"""Language models from the leak-free shelf data/shelf3 (built by any2_shelf.py), and text loading for the any2_*
checks. The solvers of any_cipher_checks.py take a language object as an argument, so they are reused unchanged
with the objects made here.

A text is `lines`: pages -> lines -> words, each word a string with one character per sign (private-use
characters, as any_loader gives them). Nothing here names a Voynich sign.
"""
import hashlib
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any_cipher_checks as cc  # noqa: E402  (unchanged; solvers reused)
from any_loader import build, parse_file  # noqa: E402
from loader import ROOT  # noqa: E402

SHELF3 = ROOT / "data" / "shelf3"
LANGS = ["latin", "italian", "german", "hebrew", "finnish"]
BENCH_SIGNS = ROOT / "data" / "any" / "bench_signs.txt"
SPLIT_DIR = ROOT / "results" / "any2_splits"


class Lang:
    """Letter and word statistics of one language, from data/shelf3/<name>.txt only. Same attributes as
    any_cipher_checks.Lang, so its solvers accept it."""

    def __init__(self, name):
        self.name = name
        words = (SHELF3 / f"{name}.txt").read_text(encoding="utf-8").split()
        self.words = words
        self.wc = Counter(words)
        lc = Counter("".join(words))
        self.present = [c for c, _ in lc.most_common()]
        if name.startswith("hebrew"):
            self.alpha = sorted(lc)
        else:
            self.alpha = sorted(set(lc) | set("abcdefghijklmnopqrstuvwxyz"))
        self.letters = self.present + [c for c in self.alpha if c not in lc]
        self.m = len(self.present)
        self.idx = {c: i + 1 for i, c in enumerate(self.letters)}
        k = len(self.letters) + 1
        tri = np.zeros((k, k, k))
        ng = np.zeros((k, k, k))
        for w in words:
            s = [0, 0] + [self.idx[c] for c in w] + [0]
            for a, b, c in zip(s, s[1:], s[2:]):
                tri[a, b, c] += 1
        stream = [self.idx[c] for c in "".join(words)]
        np.add.at(ng, (np.array(stream[:-2]), np.array(stream[1:-1]), np.array(stream[2:])), 1)
        self.logp = np.log((tri + 0.1) / (tri.sum(axis=2, keepdims=True) + 0.1 * k))
        self.logp_ng = np.log((ng + 0.1) / (ng.sum(axis=2, keepdims=True) + 0.1 * k))
        uni = np.array([lc.get(c, 0) for c in self.letters], dtype=float) + 0.5
        self.logu = np.log(uni / uni.sum())
        self.vocab = {w for w in self.wc if len(w) >= cc.MIN_LEN}
        total = sum(self.wc.values())
        self.wlogp = {w: -math.log(n / total) for w, n in self.wc.items() if len(w) <= 16}
        self.anag = Counter()
        self.anag_best = {}
        for w, n in self.wc.most_common():
            key = "".join(sorted(w))
            self.anag[key] += n
            self.anag_best.setdefault(key, w)
        self.wlen = cc.length_hist(words)
        self.profile = cc.profile(words)
        self.top = [w for w, _ in self.wc.most_common(30)]
        self.top60 = set(w for w, _ in self.wc.most_common(60))
        self.pairs = set(zip(words, words[1:]))
        self.n_letters = len(lc)


_CACHE = {}


def lang(name):
    if name not in _CACHE:
        _CACHE[name] = Lang(name)
    return _CACHE[name]


# ---------------- loading ----------------

def signs_mode(signs=None):
    if signs:
        return signs
    if not BENCH_SIGNS.exists():
        BENCH_SIGNS.parent.mkdir(parents=True, exist_ok=True)
        BENCH_SIGNS.write_text("\n".join([p + c for p in "qx" for c in "abcdefghijklmnopqrstuvwxyz"]) + "\n",
                               encoding="utf-8", newline="\n")
    return f"list:{BENCH_SIGNS}"


def load_text(path, signs=None):
    """All pages of the file (in file order), as (pages_obj, lines). lines: pages -> lines -> words (coded)."""
    pages = build(parse_file(path), signs_mode(signs), path)
    lines = [[l.words for l in p.lines if l.kind[:1] == "P" and l.words] for p in pages]
    return pages, lines


def split_pages(path, n_pages, share=0.2, seed=11):
    """Held-back / explore / check page indices, chosen from page numbers only, before any word is looked at.
    Written once to results/any2_splits/<name>-<hash of full path>.json (no clash between files of the same name)."""
    p = Path(path).resolve()
    tag = hashlib.sha1(str(p).encode("utf-8")).hexdigest()[:10]
    target = SPLIT_DIR / f"{p.stem}-{tag}.json"
    if target.exists():
        plan = json.loads(target.read_text(encoding="utf-8"))
        if plan["pages"] == n_pages:
            return plan
    rng = random.Random(seed)
    idx = list(range(n_pages))
    held = sorted(rng.sample(idx, max(1, round(n_pages * share))))
    rest = [i for i in idx if i not in held]
    explore = sorted(rng.sample(rest, len(rest) // 2))
    check = [i for i in rest if i not in explore]
    plan = {"source": str(p), "pages": n_pages, "seed": seed, "share": share, "heldback": held,
            "explore": explore, "check": check}
    SPLIT_DIR.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(plan), encoding="utf-8", newline="\n")
    return plan


def flat(lines):
    return [w for page in lines for line in page for w in line]


def by_line(lines):
    return [line for page in lines for line in page if line]
