"""BLIND PASS of the mystery-text workflow on the Copiale cipher (cipher transcription only, explore half only).

    python -I -X utf8 src/copiale_blind.py data/copiale/copiale.txt

Reads: the converted cipher transcription (through any_loader, held-back quarter left out, explore half only), the
project's shelf (data/shelf2, data/compare) and code. Never reads data/copiale/raw/copiale-deciphered.txt.
Writes: results/copiale_predictions.json (dated), with every number and the workflow's verdicts.

What runs:
1. The frozen first look (any_first_look.first_look), shelf pointed at data/shelf2 as in the benchmark run.
2. The benchmark decision chain (any_bench_run.decide), unchanged: steps 1 to 5 as built for the 24 test texts.
3. Extra sign-level diagnostics, the "smallest honest version" of skill steps that exist only as instructions
   (cipher-tests steps 3-5, kind-of-text): sign counts, flatness of counts, unsureness about the next sign with no
   word spaces, period and column scans (from decide), share of very rare signs, the line-end tie, and planted
   controls of each cipher kind made from the German shelf text in the same length, with the nearest kind taken
   as the diagnosis. The controls and the decision rule are fixed below, before the Copiale numbers are seen.
"""
import datetime
import json
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any_bench_run as abr  # noqa: E402
import any_cipher_checks as cc  # noqa: E402
import any_first_look as afl  # noqa: E402
from any_loader import load  # noqa: E402
from loader import ROOT  # noqa: E402

SEED = 20261226
SIGNS = "sep:|"
OUT = ROOT / "results" / "copiale_predictions.json"

# ---- decision rule for the extra diagnostics, fixed before running ----
FEATURES = ["signs covering 99%", "ioc times flat", "h2 no gaps (bits)", "order share of shelf", "rare-sign share"]
CLEAR_RATIO = 0.5       # "medium" confidence if the nearest kind is at most half as far as the second nearest


# ---------------- sign-level numbers on a list of lines (each line a list of signs) ----------------

def entropy(counts):
    c = np.array([x for x in counts if x > 0], dtype=float)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def sign_numbers(lines, shelf_order=None, rng=None):
    stream = [s for line in lines for s in line]
    c = Counter(stream)
    total = len(stream)
    run, k99 = 0, 0
    for _, n in c.most_common():
        run += n
        k99 += 1
        if run >= 0.99 * total:
            break
    arr = np.array(list(c.values()), dtype=float)
    ioc = float((arr * (arr - 1)).sum() / (total * (total - 1)))
    pairs = [(a, b) for line in lines for a, b in zip(line, line[1:])]
    h1 = entropy(c.values())
    h2 = entropy(Counter(pairs).values()) - entropy(Counter(a for a, _ in pairs).values())
    out = {"signs (tokens)": total, "different signs": len(c), "signs covering 99%": k99, "ioc times flat": ioc * len(c),
           "h1 (bits)": h1, "h2 no gaps (bits)": h2,
           "rare-sign share": sum(1 for v in c.values() if v / total < 0.0005) / len(c),
           "mean line length (signs)": float(np.mean([len(l) for l in lines]))}
    if rng is not None:
        ids = {s: i + 1 for i, s in enumerate(c)}
        out["order information (bits)"] = afl.order_info([[ "".join(chr(0xE000 + ids[s]) for s in line)]
                                                         for line in lines], rng)[0]
        if shelf_order:
            out["order share of shelf"] = out["order information (bits)"] / shelf_order
    return out


def line_end_tie(lines_by_page):
    """MI(last sign of a line, first sign of the next line on the page) over MI of neighbours inside a line."""
    inside = [(a, b) for page in lines_by_page for line in page for a, b in zip(line, line[1:])]
    across = [(page[i][-1], page[i + 1][0]) for page in lines_by_page for i in range(len(page) - 1)
              if page[i] and page[i + 1]]
    return {"tie inside lines (bits)": cc.mutual_info(inside), "tie across line ends (bits)": cc.mutual_info(across),
            "pairs across": len(across)}


# ---------------- planted controls from the German shelf (smallest honest version) ----------------

def german_letters(n):
    words = (ROOT / "data" / "compare" / "german_1464_building.txt").read_text(encoding="utf-8").split()
    text = " ".join(words)
    return text[: int(n * 1.3)]


def homophonic_key(text, total, rng):
    alphabet = sorted(set(text))
    share = {ch: 1 for ch in alphabet}
    cnt = Counter(text)
    for _ in range(total - len(alphabet)):
        share[max(alphabet, key=lambda ch: cnt[ch] / share[ch])] += 1
    pool = list(range(total))
    rng.shuffle(pool)
    return {ch: [f"s{pool.pop()}" for _ in range(share[ch])] for ch in alphabet}


def to_lines(signs, width):
    return [signs[i:i + width] for i in range(0, len(signs), width)]


def controls(n_signs, width, n_cipher_signs, rng):
    """Planted texts of the same length and line width. Kinds as in controls.py and the cipher-tests skill."""
    text = german_letters(n_signs)
    nospace = text.replace(" ", "")[:n_signs]
    withspace = text[:n_signs]
    out = {}
    # plain language, spaces lost
    out["plain German, spaces removed"] = to_lines(list(nospace), width)
    # simple substitution: same numbers as plain (relabelling), kept as one row for clarity
    alph = sorted(set(nospace))
    perm = alph[:]
    rng.shuffle(perm)
    out["simple substitution, spaces removed"] = to_lines([f"c{perm.index(ch)}" for ch in nospace], width)
    # homophonic, spaces removed / spaces enciphered like a letter
    k = homophonic_key(nospace, n_cipher_signs, rng)
    out["homophonic, spaces removed"] = to_lines([rng.choice(k[ch]) for ch in nospace], width)
    k2 = homophonic_key(withspace, n_cipher_signs, rng)
    out["homophonic, spaces enciphered as a letter"] = to_lines([rng.choice(k2[ch]) for ch in withspace], width)
    # verbose: each letter a group of 1-3 signs from a small pool (controls.verbose idea), spaces removed
    pool = [f"v{i}" for i in range(15)]
    groups, seen = {}, set()
    for ch in alph:
        while True:
            g = tuple(rng.choice(pool) for _ in range(rng.choice([1, 2, 2, 3])))
            if g not in seen:
                seen.add(g)
                groups[ch] = g
                break
    vs = [s for ch in nospace for s in groups[ch]][:n_signs]
    out["verbose (1-3 signs a letter), spaces removed"] = to_lines(vs, width)
    # meaningless: signs drawn independently with a homophonic-like flat count (random)
    out["random signs"] = to_lines([f"r{rng.randrange(n_cipher_signs)}" for _ in range(n_signs)], width)
    return out


# ---------------- run ----------------

def main():
    path = sys.argv[1]
    rng = np.random.default_rng(SEED)
    pages = load(path, "explore", signs=SIGNS)
    lines = abr.as_lines(pages)                                     # pages -> lines -> [one coded "word"]
    names = [p.name for p in pages if any(l.kind[:1] == "P" and l.words for l in p.lines)]
    sign_lines = [list(line[0]) for page in lines for line in page]  # each line a list of coded signs
    by_page = [[list(line[0]) for line in page] for page in lines]
    rec = {"made": datetime.date.today().isoformat(), "text": "Copiale cipher, cipher transcription only",
           "half used": "explore (about 37% of pages); 25% of pages held back, seed 2011",
           "explore pages": len(lines), "explore signs": sum(len(l) for l in sign_lines),
           "intake choices": "one transcription line = one unit; word breaks unknown (none in the transcription); "
                             "signs as transcribed, capitals distinct; catch-word lines dropped"}

    # 1. the frozen first look
    afl.COMPARE = cc.SHELF2
    afl.SHELF = list(cc.LANGS)
    fl = afl.first_look(pages, "copiale_explore", do_measures=False, decode=pages.decode)
    for row in fl["checks"]:
        row.pop("best key", None)
        for v in row.get("languages", {}).values():
            v.pop("first words solved", None)
    rec["first look"] = {k: fl.get(k) for k in ("verdict", "stop", "why", "checks", "pointers")}

    # 2. the benchmark decision chain, unchanged
    pre = {"random mark": fl["checks"][0]["mark"]}
    try:
        dec = abr.decide(lines, rng, pre, names)
        dec.pop("plain_words", None)
        if "substitution" in dec:
            pass
        rec["decision chain"] = dec
    except Exception as e:                                          # report, do not hide
        rec["decision chain"] = {"error": repr(e)}

    # 3. extra sign-level diagnostics and planted controls
    shelf_order = {}
    for name in cc.LANGS:
        w = cc.lang(name).words
        letters = list("".join(w))[: rec["explore signs"]]
        shelf_order[name] = afl.order_info([["".join(letters[i:i + 40])] for i in range(0, len(letters), 40)], rng)[0]
    least = min(shelf_order.values())
    cop = sign_numbers(sign_lines, least, rng)
    cop["line ends"] = line_end_tie(by_page)
    rec["sign numbers"] = cop
    rec["shelf order information, spaces removed (bits)"] = shelf_order
    shelf_nums = {}
    for name in cc.LANGS:
        w = cc.lang(name).words
        for label, txt in (("spaces removed", "".join(w)), ("space as a sign", " ".join(w))):
            ls = to_lines(list(txt[: rec["explore signs"]]), 40)
            s = sign_numbers(ls)
            shelf_nums[f"{name}, {label}"] = {k: s[k] for k in ("different signs", "signs covering 99%",
                                                                 "ioc times flat", "h1 (bits)", "h2 no gaps (bits)")}
    rec["shelf sign numbers"] = shelf_nums

    prng = random.Random(SEED)
    width = round(cop["mean line length (signs)"])
    ctl = controls(rec["explore signs"], width, cop["signs covering 99%"], prng)
    ctl_nums = {}
    for kind, ls in ctl.items():
        ctl_nums[kind] = sign_numbers(ls, least, rng)
    rec["planted controls"] = ctl_nums
    # nearest kind, each feature scaled by its spread over the controls
    spread = {f: float(np.std([v[f] for v in ctl_nums.values()])) or 1.0 for f in FEATURES}
    dist = {kind: float(np.sqrt(sum(((v[f] - cop[f]) / spread[f]) ** 2 for f in FEATURES)))
            for kind, v in ctl_nums.items()}
    ranked = sorted(dist, key=dist.get)
    rec["nearest planted kind"] = {"distances": dist, "nearest": ranked[0], "second": ranked[1],
                                   "ratio": dist[ranked[0]] / dist[ranked[1]], "features": FEATURES}

    # 4. the predictions, in the words the task asks for
    d = rec["decision chain"]
    chain_verdict = d.get("verdict")
    nearest = ranked[0]
    conf = "medium" if dist[ranked[0]] <= CLEAR_RATIO * dist[ranked[1]] else "low"
    if chain_verdict and chain_verdict != "cannot-tell":
        best, best_conf, source = chain_verdict, d.get("confidence"), "benchmark decision chain"
    else:
        best = f"{nearest} (nearest planted control)"
        best_conf, source = conf, "extra diagnostics (chain said: " + str(chain_verdict) + ")"
    fl_checks = {r["check"]: r for r in fl["checks"]}
    rec["predictions"] = {
        "random?": {"answer": "no" if not fl_checks["1 random"]["passes as random"] else "yes",
                    "order information (bits)": fl_checks["1 random"]["order information (bits)"],
                    "mark": fl_checks["1 random"]["mark"]},
        "plain language?": {"answer": "no (words cannot be tested: no word spaces)" if fl["verdict"] == "no early exit"
                            else fl["verdict"]},
        "simple substitution solvable?": {
            "answer": "no: first-look solver skipped or failed" if not fl["stop"] else fl["verdict"],
            "first look detail": fl_checks.get("3 simple substitution", {}).get("skipped", "ran")},
        "distinct signs": {"all": cop["different signs"], "covering 99%": cop["signs covering 99%"],
                           "looks like (sign count rule)": fl["pointers"]["sign count"]["looks like"]},
        "sign entropy h1 (bits)": cop["h1 (bits)"], "next-sign unsureness h2, no gaps (bits)": cop["h2 no gaps (bits)"],
        "word length and spacing": "no word spaces in the transcription; word length cannot be measured; "
                                   f"mean line {cop['mean line length (signs)']:.1f} signs",
        "kind by planted controls": {k: round(v, 2) for k, v in sorted(dist.items(), key=lambda x: x[1])},
        "best single verdict": best, "confidence": best_conf, "verdict from": source}
    OUT.write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=float), encoding="utf-8", newline="\n")
    print(json.dumps(rec["predictions"], indent=1, ensure_ascii=False, default=float))
    print("chain:", chain_verdict, d.get("stopped at"), json.dumps(d.get("drivers"), default=float))
    print("written", OUT)


if __name__ == "__main__":
    main()
