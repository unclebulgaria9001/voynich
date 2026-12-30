"""Round 63, the fit: many books, each with its dials moved a little by chance; a linear regression then says what each dial does.
Made-up books only; compares with published figures (src/round46_habits3.py). Safe to stop and start again: finished books are kept.

    python -X utf8 -I src/round63_fit.py books K OF FIRST LAST out_K.jsonl [centre.json]
    python -X utf8 -I src/round63_fit.py effects out_0.jsonl out_1.jsonl ...
"""
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import naibbe_check as nc  # noqa: E402
import round46_habits3 as h3  # noqa: E402
import round63_make as mk  # noqa: E402

# dial: how far it is moved, up or down (style A and B move together where there are two numbers)
DIALS = {"speak": .10, "phrase": .008, "shy": .5, "echo end": .25, "tie": .4, "split": .15, "look back": .08, "use heart": .06, "change": .08,
         "use slip": .08, "new on slip": .06, "from sheet": .10, "bare": .2, "steep": .15, "lone": .005, "page taste": .12}
FLOOR = {"shy": -3.0}


def centre(path=None):
    c = {k: v for k, v in mk.SETTINGS.items() if k in DIALS}
    c["speak"] = .5
    if path:
        c.update(json.loads(Path(path).read_text(encoding="utf-8")))
    return c


def moved(c, z):
    """The settings, each dial moved z times its step."""
    out = {}
    for k, v in c.items():
        lo = FLOOR.get(k, 0.0)
        out[k] = {s: max(lo, x + z[k] * DIALS[k]) for s, x in v.items()} if isinstance(v, dict) else max(lo, v + z[k] * DIALS[k])
    return out


def books(k, of, a, b, path, c):
    path = Path(path)
    done = {json.loads(r)["seed"] for r in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
    for seed in range(a, b + 1):
        if seed % of != k or seed in done:
            continue
        t = time.time()
        # books come in pairs with opposite moves, so that bends in a line do not look like slopes
        rng = random.Random(f"round 63 fit {seed // 2}")
        z = {d: rng.choice((-1, 1)) * (1 if seed % 2 else -1) for d in DIALS}
        S = moved(c, z)
        speak = S.pop("speak")
        book, key, sent, tell = mk.message_book(seed, speak, nc.NAMES[seed // 2 % 3], S)
        row = {"seed": seed, "z": z, "speak": speak, "letters": len(sent), "right": mk.read(book, key) == sent, "gave_up": tell["gave_up"], "habits": h3.habits(book)}
        row["seconds"] = round(time.time() - t)
        with path.open("a", encoding="utf-8", newline="") as f:
            f.write(json.dumps(row) + "\n")


def effects(paths):
    """-> habits, dials, slopes in allowed gaps, their error, the middle, the scatter of single books."""
    R = [json.loads(x) for p in paths for x in Path(p).read_text(encoding="utf-8").splitlines()]
    names = [n for n, t in h3.TARGETS.items() if t[3] != "page shape" and all(r["habits"].get(n) is not None for r in R)]
    X = np.array([[1] + [r["z"][d] for d in DIALS] for r in R], float)
    Y = np.array([[(r["habits"][n] - h3.TARGETS[n][0]) / h3.TARGETS[n][2] for n in names] for r in R])
    B, *_ = np.linalg.lstsq(X, Y, rcond=None)
    left = Y - X @ B
    s = np.sqrt((left ** 2).sum(0) / max(1, len(R) - X.shape[1]))
    err = np.sqrt(np.diag(np.linalg.pinv(X.T @ X)))[1:, None] * s[None]
    return R, names, B[0], B[1:], err, s


if __name__ == "__main__":
    if sys.argv[1] == "books":
        k, of, a, b = map(int, sys.argv[2:6])
        books(k, of, a, b, sys.argv[6], centre(sys.argv[7] if len(sys.argv) > 7 else None))
    else:
        R, names, mid, B, err, s = effects(sys.argv[2:])
        print(len(R), "books; all read back right:", all(r["right"] for r in R))
        for j in np.argsort(-abs(mid)):
            big = sorted(((B[i, j], d) for i, d in enumerate(DIALS) if abs(B[i, j]) > 2.5 * err[i, j]), key=lambda x: -abs(x[0]))[:4]
            print(f"{names[j][:56]:56} off by {mid[j]:+.2f} gaps, scatter {s[j]:.2f} |", ", ".join(f"{d} {v:+.2f}" for v, d in big))
