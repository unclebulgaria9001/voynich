"""UNSEAL: score the blind pass and the attempt against the solvers' German plaintext.

    python -I -X utf8 src/copiale_unseal.py data/copiale/copiale.txt data/copiale/raw/copiale-transcription.txt \
        data/copiale/raw/copiale-deciphered.txt results/copiale_attempt_real_seed1.json [more attempt files]

Run only after results/copiale_predictions.json, results/copiale_attempt_*.json and copiale_attempt_verdict.json
were written. Output: results/copiale_unseal.json.

1. The true key. The deciphered file is line by line beside the transcription (same pages, same lines), but not
   sign by sign: some signs stand for a space, some for a whole word, and spaces are tidied. So each cipher line is
   lined up with its German line by a monotone alignment (dynamic programming), learnt by hard EM from a flat start
   (nothing from the attempt is used): a sign may give one German symbol, or nothing (a null); a German space may
   come from no sign. The true letter of a sign is its most common aligned symbol.
2. Signs right: the attempt's letter for each sign against the true letter (umlauts folded: a-umlaut -> a etc.,
   because the attempt's alphabet had no umlauts; a sign whose true value is a null or a German space counts as
   "space"). Counted over different signs, and weighted by how often each sign occurs.
3. Characters right on the held-back quarter: the held-back cipher pages (loaded now, for the first time, with a
   logged reason) decoded sign by sign with the attempt's key and with the true key; share of positions that agree.
   A second, alignment-free check: the attempt's decoded held-back text against the real German of those pages,
   spaces removed, with difflib's matching ratio.
4. Chance: the same scores for the attempt's key with its letters dealt to the signs at random (1000 times), and
   for the null run (signs shuffled before the climb).
"""
import datetime
import difflib
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import copiale_load as cl  # noqa: E402
from any_loader import load  # noqa: E402
from loader import ROOT  # noqa: E402

FOLD = {"ä": "a", "ö": "o", "ü": "u", "N": "n", "ß": "s"}
NULL = "<null>"


def read_plain(path):
    """Deciphered file -> list of (page name, list of lines, each a list of German symbols)."""
    pages, cur = [], None
    rows = Path(path).read_text(encoding="utf-8-sig").splitlines()
    for raw in rows:
        t = raw.strip()
        if t.startswith("##"):
            body = t.lstrip("#").strip()
            if body.upper().startswith("PAGE"):
                num = body.split()[1]
                cur = (f"p{int(num):03d}" if num.isdigit() else f"p{num}", [])
                pages.append(cur)
            continue
        if not t or cur is None:
            continue
        if t.startswith("#"):
            continue
        syms, i = [], 0
        t = " ".join(t.split())
        while i < len(t):
            if t[i] == "*":
                j = t.find("*", i + 1)
                if j > i:
                    syms.append(t[i:j + 1])
                    i = j + 1
                    continue
            syms.append(t[i])
            i += 1
        cur[1].append(syms)
    return [p for p in pages if p[1]]


def align(cipher, plain, logp, null_cost, skip_space_cost, skip_other_cost):
    """Monotone alignment. Moves: sign->symbol (cost -logp), sign->null (null_cost), symbol with no sign
    (skip cost). Returns list of (sign, symbol or NULL)."""
    n, m = len(cipher), len(plain)
    INF = 1e18
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    B = [[0] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0
    skip = [skip_space_cost if c == " " else skip_other_cost for c in plain]
    for i in range(n + 1):
        for j in range(m + 1):
            if i == 0 and j == 0:
                continue
            best, b = INF, 0
            if i > 0 and j > 0:
                v = D[i - 1][j - 1] + logp(cipher[i - 1], plain[j - 1])
                if v < best:
                    best, b = v, 1
            if i > 0:
                v = D[i - 1][j] + null_cost
                if v < best:
                    best, b = v, 2
            if j > 0:
                v = D[i][j - 1] + skip[j - 1]
                if v < best:
                    best, b = v, 3
            D[i][j] = best
            B[i][j] = b
    out, i, j = [], n, m
    while i > 0 or j > 0:
        b = B[i][j]
        if b == 1:
            out.append((cipher[i - 1], plain[j - 1]))
            i, j = i - 1, j - 1
        elif b == 2:
            out.append((cipher[i - 1], NULL))
            i -= 1
        else:
            j -= 1
    return out[::-1]


def learn_key(pairs_lines, iters=4):
    counts = None
    for it in range(iters):
        if counts is None:
            def cost(s, c):
                return 1.0                       # flat start: alignment follows the diagonal
        else:
            tot = {s: sum(v.values()) for s, v in counts.items()}
            nsym = 60

            table = {}
            for s_, v_ in counts.items():
                table[s_] = {c_: -math.log((n_ + 0.01) / (tot[s_] + 0.01 * nsym)) for c_, n_ in v_.items()}
            floor = {s_: -math.log(0.01 / (tot[s_] + 0.01 * nsym)) for s_ in counts}

            def cost(s, c, table=table, floor=floor):
                t = table.get(s)
                if t is None:
                    return 5.0
                return t.get(c, floor[s])
        new = defaultdict(Counter)
        for ciph, plain in pairs_lines:
            for s, c in align(ciph, plain, cost, null_cost=3.0 if counts is None else 6.0,
                              skip_space_cost=0.5 if counts is None else 1.0,
                              skip_other_cost=3.0 if counts is None else 9.0):
                new[s][c] += 1
        counts = new
    key = {s: v.most_common(1)[0][0] for s, v in counts.items()}
    purity = {s: v.most_common(1)[0][1] / sum(v.values()) for s, v in counts.items()}
    return key, purity, counts


def norm(sym):
    if sym == NULL or sym == " ":
        return " "
    if sym.startswith("*"):
        return sym
    return FOLD.get(sym, sym.lower())


def main():
    conv, raw_t, raw_p = sys.argv[1], sys.argv[2], sys.argv[3]
    attempts = sys.argv[4:]
    ct = cl.read_raw(raw_t)
    pt = read_plain(raw_p)
    cpages, ppages = dict(ct), dict(pt)
    mismatch = [n for n in cpages if n not in ppages or len(cpages[n]) != len(ppages[n])]
    pairs = [(c, p) for n in cpages if n in ppages and len(cpages[n]) == len(ppages[n])
             for c, p in zip(cpages[n], ppages[n])]
    import time
    t0 = time.time()
    key, purity, counts = learn_key(pairs)
    print("alignment learnt in", round(time.time() - t0), "s", flush=True)
    tok = Counter(s for _, lines in ct for l in lines for s in l)
    true = {s: norm(v) for s, v in key.items()}
    rec = {"made": datetime.datetime.now().isoformat(timespec="seconds"),
           "pages whose line counts differ (left out of the alignment)": mismatch,
           "aligned lines": len(pairs),
           "true key (folded)": true, "alignment purity (share of a sign's alignments that agree)":
               {s: round(v, 3) for s, v in purity.items()},
           "true space signs": sorted(s for s, v in true.items() if v == " "),
           "true word signs (logograms)": sorted(s for s, v in true.items() if v.startswith("*"))}
    # weighted purity overall
    rec["mean alignment purity, weighted"] = sum(purity[s] * tok[s] for s in purity) / sum(tok[s] for s in purity)

    # held-back pages, opened now for the first time
    held = load(conv, "heldback", signs="sep:|",
                reason="unseal: scoring the attempt key on the held-back quarter after predictions were written")
    back = {v: k for k, v in held.signs.items()}
    held_names = [p.name for p in held]
    held_signs = [back[ch] for p in held for l in p.lines if l.kind[:1] == "P" for w in l.words for ch in w]
    held_by_page = []
    for p in held:
        sg = [back[ch] for l in p.lines if l.kind[:1] == "P" for w in l.words for ch in w]
        pl = "".join(norm(c) if not c.startswith("*") else "#" for line in ppages.get(p.name, []) for c in line)
        held_by_page.append((sg, pl.replace(" ", "")))
    rec["held-back pages"] = len(held_names)
    rec["held-back signs"] = len(held_signs)
    truth_seq = [true.get(s, "?") for s in held_signs]
    rng = np.random.default_rng(5)

    sym_ids = {}
    def sid(x):
        return sym_ids.setdefault(x, len(sym_ids))
    uniq = sorted(set(held_signs))
    pos_of = {s: i for i, s in enumerate(uniq)}
    held_idx = np.array([pos_of[s] for s in held_signs])
    truth_ids = np.array([sid(t) for t in truth_seq])

    def char_acc(k):
        kv = np.array([sid(k.get(s, "?")) for s in uniq])
        return float((kv[held_idx] == truth_ids).mean())

    def sign_scores(k):
        letters = [s for s in true if not true[s].startswith("*") and true[s] in set(" abcdefghijklmnopqrstuvwxyz")]
        right = [s for s in letters if k.get(s) == true[s]]
        w = sum(tok[s] for s in letters)
        return {"signs judged": len(letters), "signs right": len(right), "share of different signs right":
                len(right) / len(letters), "share weighted by use": sum(tok[s] for s in right) / w}

    def ratio(k):
        """Page by page (difflib is slow on long strings), weighted by page length."""
        num = den = 0.0
        for dec_signs, plain in held_by_page:
            dec = "".join(k.get(s, "?") for s in dec_signs).replace(" ", "")
            r = difflib.SequenceMatcher(None, dec, plain, autojunk=False).ratio()
            num += r * (len(dec) + len(plain))
            den += len(dec) + len(plain)
        return num / den

    rec["attempts"] = {}
    for a in attempts:
        r = json.loads(Path(a).read_text(encoding="utf-8"))
        k = r["key"]
        row = {"run": r["run"], "seed": r["seed"], "score per sign": r["score per sign"],
               **sign_scores(k), "held-back characters right (sign by sign)": char_acc(k),
               "held-back difflib ratio (spaces removed)": ratio(k)}
        vals = list(k.values())
        sims, rats = [], []
        for t in range(1000):
            perm = rng.permutation(len(vals))
            kk = {s: vals[perm[i]] for i, s in enumerate(k)}
            sims.append(char_acc(kk))
            if t < 5:
                rats.append(ratio(kk))
        row["chance: key letters dealt at random, characters right (mean, max of 1000)"] = [float(np.mean(sims)),
                                                                                              float(np.max(sims))]
        row["chance: difflib ratio, 5 random deals (mean)"] = float(np.mean(rats))
        row["attempt space signs"] = sorted(s for s, v in k.items() if v == " ")
        row["wrong signs, most used first"] = [(s, k.get(s), true[s], tok[s]) for s in
                                               sorted(true, key=lambda x: -tok[x])
                                               if k.get(s) != true[s] and not true[s].startswith("*")][:25]
        rec["attempts"][Path(a).stem] = row
    # baseline: every sign read as the commonest German symbol
    common = Counter(truth_seq).most_common(1)[0]
    rec["chance: every sign read as the commonest true symbol"] = {"symbol": common[0],
                                                                   "share": common[1] / len(truth_seq)}
    out = ROOT / "results" / "copiale_unseal.json"
    out.write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=float), encoding="utf-8", newline="\n")
    show = {k: v for k, v in rec.items() if k not in ("true key (folded)",
                                                      "alignment purity (share of a sign's alignments that agree)")}
    print(json.dumps(show, indent=1, ensure_ascii=False, default=float)[:7000])


if __name__ == "__main__":
    main()
