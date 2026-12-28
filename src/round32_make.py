"""Round 32, step 1: make cipher books with two makers' own programs, and prove by program how well each reads back.

    cd C:/projects/voynich
    python -I src/round32_make.py lexxx      # Lexxx-Pro's cipher, with and without its line reset
    python -I src/round32_make.py coforfe    # Carlos Ortega's cipher and its variants, and the ordinary Naibbe cipher
    python -I src/round32_make.py list       # fingerprints -> data/outside/fakebooks32/list.json

This program measures no habit and prints no book. The words of the manuscript go into neither program. The one thing taken
from the manuscript is the empty page shape of Round 29 (data/outside/fakebooks/layout.json: how many words stand on each line).

Lines and paragraphs. Each cipher breaks its own lines. The ciphers know no paragraphs or pages, so their finished lines are
dealt out whole, in order, over the paragraph lines of the Currier A and B pages. No line is cut or refilled.

coforfe's program loads a copy of the manuscript when it starts, for tests of its own that we do not run. It gets a stand-in
file instead: made-up words in the real number per line. The only thing its cipher takes from that file is the list of line lengths.

Reading back. A reader who has the key (the tables, and for coforfe which sign points to which table) but not the plain
text takes the likeliest letters for each word. No knowledge of Latin or Italian is used. The score is 1 less the number of
letters to add, drop or change, divided by the letters of the plain text.

Makers: Lexxx-Pro, https://github.com/Lexxx-Pro/voynich-boundary-analysis (MIT); Carlos Ortega,
https://github.com/coforfe/voynich-decipherment-tests (code MIT); the tables: Michael A. Greshko,
https://github.com/greshko/naibbe-cipher (MIT).
"""
import csv
import hashlib
import importlib
import inspect
import json
import math
import random
import shutil
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import fakebooks_read as fr  # noqa: E402
from loader import ROOT  # noqa: E402

OUT = ROOT / "data/outside/fakebooks32"
TABLE = ROOT / "data/outside/naibbe/naibbe_tables.csv"
LEXXX = ROOT / "data/outside/lexxxpro/x/scripts"
COFORFE = ROOT / "data/outside/coforfe/x"
TEXTS = ["latin_1484_travel", "latin_0077_plants_pliny", "latin_0030_medicine_celsus", "italian_1350s_chronicle",
         "italian_1568_plants_mattioli"]                    # book 1 to 5 of every kind
SEED = 320000
READABLE = 0.95                                             # fixed before any book was read back


# ------------------------------------------------------------------------------------------------ shared
def plain_words(name):
    return (ROOT / f"data/compare/{name}.txt").read_text(encoding="utf-8").split()


def places():
    return [(p["name"], l["number"]) for p in fr.layout() if p["language"] in ("A", "B") for l in fr.paragraph_lines(p)]


def save(kind, n, lines):
    at = places()
    rows = [f"{pg}\t{num}\t{' '.join(ws)}" for (pg, num), ws in zip(at, lines)]
    (OUT / kind).mkdir(parents=True, exist_ok=True)
    (OUT / kind / f"text_{n}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    return len(rows), sum(len(l) for l in lines[:len(rows)])


def load(kind, n):
    words = {}
    for row in (OUT / kind / f"text_{n}.tsv").read_text(encoding="utf-8").splitlines():
        page, number, text = row.split("\t")
        words[(page, number)] = text.split(" ")
    return fr.as_pages(words)


def edits(a, b):
    """Fewest letters to add, drop or change to turn a into b (Myers' bit-by-bit method)."""
    if not a or not b:
        return len(a) + len(b)
    m, full, at = len(a), (1 << len(a)) - 1, defaultdict(int)
    for i, c in enumerate(a):
        at[c] |= 1 << i
    pv, mv, score, top = full, 0, m, 1 << (m - 1)
    for c in b:
        eq = at.get(c, 0)
        xv = eq | mv
        xh = (((eq & pv) + pv) ^ pv) | eq
        ph, mh = mv | (~(xh | pv) & full), pv & xh
        score += bool(ph & top) - bool(mh & top)
        ph, mh = ((ph << 1) | 1) & full, (mh << 1) & full
        pv, mv = mh | (~(xv | ph) & full), ph & xv
    return score


def right(plain, got):
    return round(1 - edits(plain, got) / len(plain), 4)


def note(rows, name):
    path = OUT / "readback.json"
    d = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    d[name] = rows
    path.write_text(json.dumps(dict(sorted(d.items())), indent=1), encoding="utf-8", newline="\n")


# ------------------------------------------------------------------------------------------------ Lexxx-Pro
def their_lexxx():
    sys.path.insert(0, str(LEXXX))
    m = importlib.import_module("stage14_line_reset_and_2layer")
    src = inspect.getsource(m.line_reset_2layer_encrypt)
    old = "        cur_line = []\n        state = 'INIT'\n"
    assert src.count(old) == 1
    changed = src.replace(old, "        cur_line = []\n        state = lines_out[-1][-1][-1] if lines_out else 'INIT'\n")
    space = dict(m.__dict__)
    exec(compile(changed, "their function with the line reset switched off", "exec"), space)
    return m, m.line_reset_2layer_encrypt, space["line_reset_2layer_encrypt"]


class LexxxReader:
    UNI = {"INIT": ["beta2", "beta3", "alpha", "gamma1"], "y": ["alpha", "alpha", "gamma1"], "n": ["beta1", "beta3", "beta3"],
           "r": ["beta1", "beta2", "beta3"], "l": ["gamma2", "beta2", "alpha"]}
    PRE = {"INIT": ["gamma1", "beta1", "beta2"], "y": ["gamma1", "alpha"], "n": ["beta3", "beta2", "beta1"],
           "r": ["gamma2", "beta3", "beta2"], "l": ["alpha", "beta2", "beta1"]}
    SUF = {"alpha": 28, "beta1": 14, "beta2": 11, "beta3": 11, "gamma1": 7, "gamma2": 7}
    CUT = ("aiin", "ain", "chedy", "shedy", "chey", "shey", "kedy", "keedy", "daiin", "al", "ar")

    def __init__(self, m):
        self.g, _, self.single, self.cat = m.load_naibbe_tables(str(TABLE))
        self.one, self.pre, self.suf = defaultdict(list), defaultdict(list), defaultdict(list)
        for code, v in self.g.items():
            kind, table, letter = code.split("_")
            {"unigram": self.one, "prefix": self.pre, "suffix": self.suf}[kind][v].append((table, letter))
        self.kept = {}

    def letters(self, v, state):
        """Readings of a whole code word: {letters: chance}."""
        if (v, state) in self.kept:
            return self.kept[v, state]
        uni, pre = self.UNI.get(state, ["alpha", "beta1"]), self.PRE.get(state, ["alpha", "beta1"])
        out = defaultdict(float)
        for t, a in self.one.get(v, ()):
            out[a] += 0.55 * uni.count(t) / len(uni) + 1e-4
        if v not in self.single and self.cat.get(v) == 1:
            for i in range(1, len(v)):
                for t, a in self.pre.get(v[:i], ()):
                    for t2, b in self.suf.get(v[i:], ()):
                        if t in pre:
                            out[a + b] += 0.45 * pre.count(t) / len(pre) * self.SUF[t2] / 78
        self.kept[v, state] = out
        return out

    def undo(self, w, state):
        """The joint habit q-ok / ok / k undone: (code word, chance that it was written as w)."""
        out = []
        if state == "INIT":
            return [(w, 1.0)]
        change = 1.0
        if w.startswith("ok") and len(w) >= 4:
            change = 0.22 if state == "y" else 0.5 if state == "l" else 1.0
        elif w.startswith("qok") and len(w) >= 5:
            change = 0.22 if state in "nr" else 0.5 if state == "l" else 1.0
        out.append((w, change))
        if state == "y" and w.startswith("qok") and len(w) >= 5:
            out.append((w[1:], 0.78))
        if state == "l" and w.startswith("k"):
            out += [("o" + w, 0.5)] * (len(w) >= 3) + [("qo" + w, 0.5)] * (len(w) >= 3)
        if state in "nr" and w.startswith("ok") and len(w) >= 4:
            out.append(("q" + w, 0.78))
        return out

    def best(self, w, state, share=1.0):
        found = [(p * q * share, s) for v, q in self.undo(w, state) for s, p in self.letters(v, state).items()]
        return max(found, default=(0.0, ""))

    def line(self, ws, state):
        """Best reading of one line: words one by one, or two neighbours joined again."""
        n = len(ws)
        best = [(-1e18, "")] * (n + 1)
        best[0] = (0.0, "")
        for i in range(n):
            if best[i][0] < -1e17:
                continue
            here = state if i == 0 else ws[i - 1][-1]
            here = here if here in self.UNI else here if here == "INIT" else "-"
            p, s = self.best(ws[i], here)
            score = best[i][0] + math.log(p or 1e-9)
            if score > best[i + 1][0]:
                best[i + 1] = (score, best[i][1] + s)
            if i + 1 < n and here != "INIT":
                a, b = ws[i], ws[i + 1]
                share = 0.45 if a in ("ol", "or", "ar", "qol", "chol", "shol", "s") and b.startswith(self.CUT) else \
                    0.14 if a[-1] in "rsd" and len(a + b) >= 6 and b in ("aiin", "ain", "al", "ar") else 0
                if share:
                    p, s = self.best(a + b, here, share)
                    if p:
                        score = best[i][0] + math.log(p)
                        if score > best[i + 2][0]:
                            best[i + 2] = (score, best[i][1] + s)
        return best[n][1]

    def read(self, lines, reset):
        return "".join(self.line(ws, "INIT" if reset or not i else lines[i - 1][-1][-1]) for i, ws in enumerate(lines))


def make_lexxx():
    fr.no_network()
    m, with_reset, without = their_lexxx()
    reader, bench = LexxxReader(m), importlib.import_module("parisel_benchmark")
    for kind, program, reset in (("lexxx_reset", with_reset, True), ("lexxx_noreset", without, False)):
        rows = []
        for n, name in enumerate(TEXTS, 1):
            words = bench.clean_latin(" ".join(plain_words(name)[:15000])).split()
            lines = program([words], str(TABLE), random.Random(SEED + n))
            got = reader.read(lines, reset)
            plain = "".join(words)
            # the program stops at 23,500 words: compare with as much of the plain text as it had used
            used = min((edits(plain[:k], got), k) for k in range(len(got) - 400, len(got) + 401, 40))[1]
            rows.append({"book": n, "text": name, "letters": used, "letters right": right(plain[:used], got),
                         "lines and words": save(kind, n, lines)})
            print(kind, rows[-1], flush=True)
        note(rows, kind)


# ------------------------------------------------------------------------------------------------ coforfe
def their_coforfe():
    """Load the program in a project folder of our own, with a stand-in for its copy of the manuscript."""
    project = OUT / "coforfe_project"
    argv, sys.argv = sys.argv, ["x", str(project)]
    sys.path.insert(0, str(COFORFE / "analisis"))
    try:
        h3 = importlib.import_module("hipotesis_sin_significado")
        h3.RAW.parent.mkdir(parents=True, exist_ok=True)
        made = [r.split(",")[1] for r in TABLE.read_text(encoding="utf-8-sig").splitlines()[1:] if r.startswith("unigram")]
        rs, rows = random.Random(1), []
        for p in fr.layout():
            rows.append(f"<{p['name']}>      <! $L={p['language'] or 'X'} $H={p['hand'] or 'X'} $I=H>")
            rows += [f"<{p['name']}.{i},+P0>      {'.'.join(rs.choice(made) for _ in range(l['count']))}"
                     for i, l in enumerate(fr.paragraph_lines(p), 1)]
        h3.RAW.write_text("\n".join(rows) + "\n", encoding="ascii", newline="\n")
        there = project / "datos/raw/naibbe/repo/references"
        there.mkdir(parents=True, exist_ok=True)
        (there / TABLE.name).write_bytes(TABLE.read_bytes())
        ec = importlib.import_module("escriba_cifrador")
        alt = importlib.import_module("prueba_alternancia_iniciales")
    finally:
        sys.argv = argv
    lengths = [l["count"] for p in fr.layout() if p["language"] == "B" for l in fr.paragraph_lines(p) if l["count"] >= 3]
    assert sorted(ec.h3.LARGOS_B) == sorted(lengths)
    shutil.rmtree(project)                                  # nobody should take the stand-in for a copy of the manuscript
    return ec, alt


def settings():
    """The maker's best-placed settings (candidate 1 of its test 36)."""
    with (COFORFE / "resultados/prueba_busqueda_comprobacion.csv").open(encoding="utf-8") as f:
        r = next(csv.DictReader(f))
    assert r["candidato"] == "1" and r["modo"] == "libre"
    return {k: int(r[k]) if k in ("ventana", "encaje") else float(r[k])
            for k in ("p_copia", "ventana", "p_local", "p_ini", "p_retoque", "encaje", "p_abrev", "p_unigrama")}


def writer(alt, pn, pcp):
    class Writer(alt.EscribaAlterna):
        """The maker's own class; it also writes down which words are filler, and can carry the key over the line break."""
        def __init__(self, rs, reset=True, **kw):
            self.filler, self._null, self.reset = [], False, reset
            super().__init__(rs, **kw)

        def nula(self):
            w = super().nula()
            self._null = True
            return w

        def poner(self, w):
            before, null, self._null = len(self.todas), self._null, False
            super().poner(w)
            self.filler += [True] * (len(self.todas) - before - 1) + [null]

        def tabla(self):
            if self.reset or self.L or not self.lineas:
                return super().tabla()
            g = self.lineas[-1][-1][-1]
            if g not in self.m_pre:
                self.m_pre[g] = self.rs.choices(pcp.NOMBRES_T, [pn.PESOS[t] for t in pcp.NOMBRES_T])[0]
            return self.m_pre[g]
    return Writer


class CoforfeReader:
    def __init__(self, pn, p_one):
        self.by = defaultdict(dict)
        T = pn.TABLAS
        for (kind, t, a), v in T.items():
            if kind == "unigram":
                self.put(t, v, p_one, a)
            elif kind == "prefix":
                for (k2, t2, b), v2 in T.items():
                    if k2 == "suffix" and v + v2 not in pn.UNIGRAMAS:    # the writer draws again when a pair looks like a single
                        self.put(t, v + v2, (1 - p_one) * pn.PESOS[t2] / 52, a + b)
        self.ends = sorted({v[-1] for v in T.values()})
        self.any = {}                                       # ordinary Naibbe: any table
        for t, words in self.by.items():
            for v, (p, s) in words.items():
                p *= pn.PESOS[t] / 52
                if p > self.any.get(v, (0, ""))[0]:
                    self.any[v] = (p, s)

    def put(self, t, v, p, s):
        if p > self.by[t].get(v, (0, ""))[0]:
            self.by[t][v] = (p, s)

    def word(self, w, t, last, mark, p_short):
        found = [self.by[t].get(w, (0.0, None))]
        if last and p_short and len(w) > 2 and w[-1] == mark:
            found = [(found[0][0] * (1 - p_short), found[0][1])] + [
                (p * p_short, s) for p, s in (self.by[t].get(w[:-1] + c, (0.0, None)) for c in self.ends)]
        return max(found, key=lambda x: x[0])

    def read(self, lines, key, mark, p_short, reset, rule, filler=None):
        """filler: told which words are filler (a list), or None when the reader has only the text and the key."""
        out, k, before = [], 0, None
        for ws in lines:
            start = "alpha" if reset or before is None else key[before[-1][-1]]
            skip = set()
            if filler is None and rule and before and len(ws) > 1 and ws[1][0] == before[0][0] and ws[0][0] != ws[1][0]:
                # the rule puts a filler word in front of a word that would repeat the sign above
                a, b = self.word(ws[0], start, False, mark, p_short), self.word(ws[1], key[ws[0][-1]], len(ws) == 2, mark, p_short)
                c = self.word(ws[1], start, len(ws) == 2, mark, p_short)
                if c[0] * 0.02 > a[0] * b[0]:
                    skip.add(0)
            for i, w in enumerate(ws):
                told = filler is not None and filler[k + i]
                if told or i in skip:
                    continue
                front = i == 1 and rule and (0 in skip or filler is not None and filler[k])
                p, s = self.word(w, start if i == 0 or front else key[ws[i - 1][-1]], i == len(ws) - 1, mark, p_short)
                out.append(s or "")
            k += len(ws)
            before = ws
        return "".join(out)


KINDS = {  # name: (settings changed, line reset, letters to write)
    "coforfe_reset": ({}, True, 30000), "coforfe_noreset": ({}, False, 30000),
    "coforfe_nofill_reset": ({"p_copia": 0.0, "p_abrev": 0.0}, True, 56000),
    "coforfe_nofill_noreset": ({"p_copia": 0.0, "p_abrev": 0.0}, False, 56000),
    "coforfe_rule": ({"p_copia": 0.0, "p_abrev": 0.0, "p_ini": 0.0, "p_alt": 0.5}, True, 56000)}


def make_coforfe():
    fr.no_network()
    ec, alt = their_coforfe()
    pn, pcp, h3, base = ec.pn, ec.pcp, ec.h3, settings()
    Writer, reader = writer(alt, pn, pcp), CoforfeReader(pn, base["p_unigrama"])
    for kind, (change, reset, size) in KINDS.items():
        rows = []
        for n, name in enumerate(TEXTS, 1):
            plain = "".join(pn.limpiar(w) for w in plain_words(name)[:20000])[:size]
            h3.rs = random.Random(SEED + 100 + n)
            w = Writer(random.Random(SEED + 200 + n), reset=reset, **{**base, **change})
            lines = w.cifrar([[plain]], "libre")
            assert len(w.filler) == sum(map(len, lines))
            p_short, rule = {**base, **change}["p_abrev"], "p_alt" in change
            args = (lines, w.m_pre, w.marca, p_short, reset, rule)
            for x in {l[i][-1] for l in lines for i in range(len(l))}:
                w.m_pre.setdefault(x, "alpha")              # signs that never had to point to a table
            rows.append({"book": n, "text": name, "letters": len(plain), "letters right": right(plain, reader.read(*args)),
                         "letters right if told which words are filler": right(plain, reader.read(*args, filler=w.filler)),
                         "share of words that are filler": round(sum(w.filler) / len(w.filler), 4),
                         "lines and words": save(kind, n, lines)})
            print(kind, rows[-1], flush=True)
        note(rows, kind)
    rows = []
    plain_reader = CoforfeReader(pn, pn.P_UNIGRAMA)
    for n, name in enumerate(TEXTS, 1):
        plain = "".join(pn.limpiar(w) for w in plain_words(name)[:20000])[:56000]
        h3.rs = random.Random(SEED + 100 + n)
        lines = pcp.cifrar_naibbe(plain, random.Random(SEED + 300 + n), "N0")
        got = "".join(plain_reader.any.get(w, (0, ""))[1] for l in lines for w in l)
        rows.append({"book": n, "text": name, "letters": len(plain), "letters right": right(plain, got),
                     "lines and words": save("naibbe_ordinary", n, lines)})
        print("naibbe_ordinary", rows[-1], flush=True)
    note(rows, "naibbe_ordinary")


def make_list():
    books = {f"{p.parent.name}/{p.name}": fr.sha(p) for p in sorted(OUT.glob("*/text_*.tsv"))}
    out = {"what": "SHA-256 fingerprints of the cipher books of Round 32", "books": books,
           "readback.json": fr.sha(OUT / "readback.json"), "layout.json": fr.sha(fr.LAYOUT)}
    (OUT / "list.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
    print(len(books), "books", hashlib.sha256((OUT / "list.json").read_bytes()).hexdigest())


if __name__ == "__main__":
    {"lexxx": make_lexxx, "coforfe": make_coforfe, "list": make_list}[sys.argv[1]]()
