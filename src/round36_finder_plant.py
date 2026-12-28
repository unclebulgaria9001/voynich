"""Round 36, the message finder: messages planted in hidden channels, as training only.

    python -I src/round36_finder_plant.py short FOLDER      how short a message each channel still shows -> channel_reach.json
    python -I src/round36_finder_plant.py books FOLDER      48 whole books with a message in one channel (12 channels x 4)

    python -I src/round36_finder_plant.py summary           after both, and after the finder is taught

FOLDER holds the extra books of src/round36_finder_more.py. The hosts are its books with no message. The clerk of a planted
message changes only the words the channel needs: he puts in another word of the same book that shows the right sign, the right
yes or no, or the right code word. So the words stay the book's own. The message starts at the channel's first place.
"""
import json
import random
import sys
import zlib
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_books as B  # noqa: E402
import round36_dress as D  # noqa: E402
import round36_finder as F  # noqa: E402
import round36_finder_channels as C  # noqa: E402
import round36_finder_order as O  # noqa: E402
import round36_finder_text as T  # noqa: E402

SIZES = (100, 200, 400, 800, 1600, 3200, 6400, 10 ** 9)
HOSTS = 6
TESTED = [k for k in C.BANK if not k.startswith("every ") or k.endswith("word 1")]
WHOLE = ("first sign of each line", "last sign of each line", "first sign of each word", "last sign of each word",
         "word length odd or even, every 1", "word with or without a tall sign, every 1", "ch or sh, every 1", "e or ee, every 1",
         "second word of each line", "every 7 words, from word 1", "down the columns", "words of 5 signs")
ORDER = {"down the columns": "columns", "lines read there and back": "back and forth", "bottom up, over the line ends": "bottom up"}


def places(name, ch, pages):
    """The places of a word channel in reading order."""
    if name in ORDER:
        return np.array(B.reading_order(pages, ORDER[name]))
    i, j = ch.pairs(name)
    return np.concatenate([i, j[-1:]])


def plant(pages, book, name, letters, rng):
    """Returns (the book with the message, plain letters planted)."""
    ch = C.Channels(O.Book(pages, book))
    flat = [w for p in book for x in p for w in x]
    text = rng.choice(B.TEXTS["training"])
    plain = B.book_words(text)
    at0 = rng.randrange(len(plain) - 34200)
    plain, kind, done = plain[at0:at0 + 34200], C.BANK[name], 0
    if kind == "words":
        at = places(name, ch, pages)
        fold = [g for p in ch.b.fold_words for x in p for g in x]
        by = {}
        for i in at.tolist() if name.startswith("words") else range(len(flat)):
            by.setdefault(fold[i], Counter())[flat[i]] += 1
        forms = [max(c, key=c.get) for _g, c in sorted(by.items(), key=lambda x: -sum(x[1].values()))][:900]
        alphabet = sorted({c for w in plain for c in w})
        listed = [w for w, _c in Counter(plain[:len(at)]).most_common(max(0, len(forms) - len(alphabet)))]
        code = dict(zip([("word", w) for w in listed] + [("letter", c) for c in alphabet], forms))
        it = iter(at.tolist())
        try:
            for w in plain:
                if done >= letters:
                    break
                for u in [("word", w)] if ("word", w) in code else [("letter", c) for c in w]:
                    flat[next(it)] = code[u]
                    done += len(u[1])
        except StopIteration:
            pass
    else:
        text = "".join(plain)
        count = Counter(text)
        if kind == "signs":
            x, at, _g = ch.sign_stream(name)
            use = [s for s, c in Counter(x.tolist()).most_common() if c >= 5]
            show = {c: use[min(k, len(use) - 1)] for k, (c, _n) in enumerate(count.most_common())}
            want = [show[c] for c in text[:min(letters, len(at))]]
            done = len(want)
            where = at[:done]
        else:
            stream, step = name.rsplit(", every ", 1) if ", every " in name else (name, 1)
            x, at = ch.bit_stream(stream)
            if x.mean() > .5:
                x = 1 - x                                          # the rarer choice is the "one"
            alpha = B.bits_of(count)
            where = at[::int(step)]
            want = [int(b) for c in text[:letters] for b in alpha[c]][:len(where)]
            where, done = where[:len(want)], len(want) // len(next(iter(alpha.values())))
            if stream.startswith("number of words"):
                return None, 0                                     # this would change the page shape; not planted
        by = {}
        for s, i in zip(x.tolist(), at.tolist()):
            by.setdefault(s, []).append(flat[i])
        now = dict(zip(at.tolist(), x.tolist()))
        for i, s in zip(where.tolist(), want):
            if now[i] != s:
                flat[i] = rng.choice(by[s])
    it = iter(flat)
    return [[[next(it) for _ in x] for x in p] for p in book], done


def hosts(folder):
    ans = [json.loads(x) for x in (Path(folder) / "answers.jsonl").read_text(encoding="utf-8").splitlines()]
    return [a["book"] for a in ans if not a["message"] and a["kind"] in B.EMPTY]


def shorter(job):
    folder, name, host = job
    pages, book = T.load(Path(folder) / f"{host}.tsv")
    out = []
    for size in SIZES:
        new, done = plant(pages, book, name, size, random.Random(f"{name} {host}"))
        if new is None:
            return name, host, []
        if out and done <= out[-1][0]:
            break
        got = C.Channels(O.Book(pages, new))
        out.append((done, round(got.score(name), 2)))
    return name, host, out


def whole(job):
    folder, name, host, k = job
    pages, book = T.load(Path(folder) / f"{host}.tsv")
    new, done = plant(pages, book, name, 10 ** 9, random.Random(f"whole {name} {host}"))
    to = Path(folder).parent / "planted" / f"planted_{k:03d}.tsv"
    to.parent.mkdir(exist_ok=True)
    to.write_text("\n".join(f"{p['name']}\t{x[0]}\t{' '.join(ws)}" for p, body in zip(pages, new) for x, ws in zip(p["lines"], body)) + "\n",
                  encoding="utf-8", newline="\n")
    return {"book": to.stem, "channel": name, "host": host, "letters": done}


def summary():
    """How short a message each channel still shows (5 of 6 books above the finder's own limit, at that size and all larger ones),
    and what the finder says of the whole planted books."""
    L = json.loads((F.OUT / "limits.json").read_text(encoding="utf-8"))
    raw, (m, d) = json.loads((F.OUT / "channel_reach_raw.json").read_text(encoding="utf-8")), L["usual"]["hidden channels"]
    out = {}
    for n, by in raw.items():
        a, b = L["bank"][n]
        rows = []
        for k in range(max((len(x) for x in by.values()), default=0)):
            got = [x[min(k, len(x) - 1)] for x in by.values() if x]              # a book with no more room gives its fullest
            seen = sum(((v - a) / b - m) / d > L["message above"] for _s, v in got)
            rows.append([round(float(np.median([q for q, _v in got]))), seen, len(got)])
        ok = None
        for size, seen, of in reversed(rows):
            if seen < of - 1:
                break
            ok = size
        out[n] = {"shortest message seen in 5 of 6 books, letters": ok, "most letters that fit": rows[-1][0] if rows else None,
                  "seen at the fullest": f"{rows[-1][1]} of {rows[-1][2]}" if rows else "not planted", "sizes [letters, seen, books]": rows}
    F.save("channel_reach.json", out)
    where = {x["book"]: x for x in F.read_lines(F.ROOT / "work/round36f/planted/answers.jsonl")}
    F.save("planted_books.json", [where[s["book"]] | F.result(s, L) for s in F.read_lines(F.OUT / "planted_scores.jsonl")])


if __name__ == "__main__":
    what, folder = sys.argv[1], (sys.argv[2:] or [""])[0]
    if what == "summary":
        summary()
        raise SystemExit
    H = hosts(folder)
    with Pool(8) as pool:
        if what == "short":
            jobs = [(folder, n, h) for n in TESTED for h in random.Random(zlib.crc32(n.encode())).sample(H, HOSTS)]
            raw = {}
            for n, h, got in pool.imap_unordered(shorter, jobs, chunksize=1):
                raw.setdefault(n, {})[h] = got
            F.save("channel_reach_raw.json", {n: raw[n] for n in TESTED})
        else:
            pick = random.Random(36).sample(H, len(WHOLE) * 4)
            got = pool.map(whole, [(folder, n, pick[4 * i + k], 4 * i + k + 1) for i, n in enumerate(WHOLE) for k in range(4)], chunksize=1)
            (Path(folder).parent / "planted/answers.jsonl").write_text("".join(json.dumps(x) + "\n" for x in got), encoding="utf-8", newline="\n")
