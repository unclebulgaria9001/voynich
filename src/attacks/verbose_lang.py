"""Round 22: shared tools for the verbose-cipher test in any language, and the language half of the gate.

The Rust solver knows only the letters a to z. So each language's text is re-lettered first: its letters, most
common first, become a, b, c ... (a one-to-one swap; if a language has more than 26 letters the rarest share z).
A swap like this changes nothing the solver or the scores can see.

The half-and-half score: fit the letter map on the first half of the signs, read the second half with it, and
score that with a 4-letter model of the language. It is reported on a scale where 0 = a random map and
1 = real text of that language. Pass mark (fixed in ROUND22-PLAN.md): at least 0.5.

Run as a program, it does the language half of the gate: a made-up verbose cipher in each language must pass
with the right grouping and fail with a wrong one.
"""
import collections, math, os, random, re, subprocess, sys, itertools, unicodedata
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
EXE = HERE / "solver.exe"
WORK = HERE / "_verbose_work"; WORK.mkdir(exist_ok=True)
LANGS = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "french_1370s_chronicle",
         "hebrew_1204_philosophy", "greek_1904_iliad-translation", "czech_1920s_novel", "arabic_classical_quran",
         "finnish_1849_verse"]
N = 4
FOLD = str.maketrans({"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ", "ς": "σ", "ß": "ss", "æ": "ae", "œ": "oe",
                      "أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي"})
GATE_LETTERS = int(os.environ.get("VERBOSE_GATE_LETTERS", "3000"))
EFFORT = int(os.environ.get("VERBOSE_EFFORT", "1"))          # multiplies the search effort


class Lang:
    def __init__(self, name):
        self.name = name
        raw = unicodedata.normalize("NFD", (ROOT / "data/compare" / f"{name}.txt").read_text(encoding="utf-8").lower())
        raw = raw.translate(FOLD)                              # accents and marks off; final forms onto their base letter
        full = [c for c in raw if c.isalpha()]
        ntrain = int(len(full) * 0.85)                # our own split: the last 15% is kept out of the model
        order = [c for c, _ in collections.Counter(full[:ntrain]).most_common()]
        swap = {c: "abcdefghijklmnopqrstuvwxyz"[min(i, 25)] for i, c in enumerate(order)}
        text = "".join(swap.get(c, "z") for c in full)
        self.train, self.held = text[:ntrain], text[ntrain:]          # the last 15% is never in the model
        self.nletters = len(order)
        self.corpus = WORK / f"model_{name}.txt"; self.corpus.write_text(self.train)
        self.cnt = collections.Counter(self.train[i:i + N] for i in range(len(self.train) - N))
        self.ctx = collections.Counter(self.train[i:i + N - 1] for i in range(len(self.train) - N))
        fr = collections.Counter(self.train); self.letters = list(fr); self.weights = [fr[c] for c in self.letters]
        self.real = self.per_letter(self.held[:3000])

    def per_letter(self, text):
        tot = 0.0; n = 0
        for i in range(N - 1, len(text)):
            g = text[i - N + 1:i + 1]
            tot += math.log10(1 / 26) if "?" in g else math.log10((self.cnt[g] + 0.1) / (self.ctx[g[:-1]] + 2.6)); n += 1
        return tot / max(n, 1)


def fit(lang, ids, tag, seed=1, iters=400000 * EFFORT, restarts=8 * EFFORT):
    c = WORK / f"c_{tag}.txt"; p = WORK / f"p_{tag}.txt"
    c.write_text(" ".join(map(str, ids))); p.write_text("a" * len(ids))
    out = subprocess.run([str(EXE), str(lang.corpus), str(c), str(p), str(iters), str(restarts), str(seed),
                          "1.0", "0.3", "40", "0.1"], capture_output=True, text=True).stdout
    dec = re.search(r"decoded:\s*(\S+)", out).group(1)
    return dict(zip(ids, dec))


def half_and_half(lang, ids, tag, seed=1):
    """Returns (scaled score, raw score, random-map score, share of second-half signs never seen in the first)."""
    h = len(ids) // 2
    key = fit(lang, ids[:h], tag, seed)
    second = "".join(key.get(s, "?") for s in ids[h:])
    raw = lang.per_letter(second)
    rs = []
    for k in range(5):
        rnd = random.Random(1000 + k); rkey = {s: rnd.choices(lang.letters, lang.weights)[0] for s in set(ids)}
        rs.append(lang.per_letter("".join(rkey[s] for s in ids[h:])))
    rand = sum(rs) / len(rs)
    return (raw - rand) / (lang.real - rand), raw, rand, second.count("?") / max(len(second), 1)


def make_verbose(plain, homophones=3, pool=16, seed=0):
    rng = random.Random(seed)
    groups = list(itertools.product(range(100, 100 + pool), repeat=2)); rng.shuffle(groups)
    key = {a: groups[i * homophones:(i + 1) * homophones] for i, a in enumerate(sorted(set(plain)))}
    seq = []
    for ch in plain: seq.extend(rng.choice(key[ch]))
    return seq


def collapse(seq, size=2, phase=0):
    m = {}
    return [m.setdefault(tuple(seq[i:i + size]), len(m)) for i in range(phase, len(seq) - size + 1, size)]


def gate_one(name):
    lang = Lang(name)
    seq = make_verbose(lang.held[3000:3000 + GATE_LETTERS], seed=7)  # letters the model never saw; same size as the manuscript run
    right = half_and_half(lang, collapse(seq, 2, 0), f"{name}_r")
    wrong = half_and_half(lang, collapse(seq, 2, 1), f"{name}_w")
    return (f"{name:<30} {lang.nletters:>2} letters | real text {lang.real:.2f} | RIGHT grouping {right[0]:.2f} "
            f"{'pass' if right[0] >= 0.5 else 'FAIL'} | WRONG grouping {wrong[0]:.2f} {'pass (bad)' if wrong[0] >= 0.5 else 'fails, as it should'}")


if __name__ == "__main__":
    print("scale: 0 = random map, 1 = real text; pass mark 0.5", flush=True)
    with ThreadPoolExecutor(6) as ex:
        for line in ex.map(gate_one, sys.argv[1:] or LANGS): print(line, flush=True)
