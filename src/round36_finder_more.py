"""Round 36, the message finder: more made-up books, to see if the finder has only learned one workshop.

    python -I src/round36_finder_more.py FOLDER [PROCESSES]

Uses the book maker's own open functions (src/round36_books.py, "training" side only) with
  other old texts    joined from shorter books that are in neither the training set nor the sealed set
  other settings     longer and shorter word lists, more and fewer tables, stronger and weaker writers
  other dressing     each habit from much weaker to much stronger than in the training set
and three writers with no message that the maker does not have:
  two words back     each word is fitted to the last word AND to the one before that
  place in line      each word has a favourite place in the line, from start to end
  fitter with topics a next-word fitter whose word stock changes from section to section
Reads no page of the manuscript, no sealed book and no sealed answer.
"""
import json
import random
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_books as B  # noqa: E402
import round36_dress as D  # noqa: E402

JOINED = {"joined Latin cookery and war": ["latin_0400_cookery", "latin_0050bc_war"],
          "joined Latin medicine, herbs, animals": ["latin_1521_medicine", "latin_1070_herbal_verse", "latin_1753_catalogue"],
          "joined Italian and Venetian": ["italian_1350_recipes_cucina14", "venetian_1453_chronicle_barbaro-constantinople",
                                          "venetian_1387_law_mariegole-chioggia", "italian_1585_plants_sassetti"],
          "joined French": ["french_1490_recipes_taillevent", "french_1771_plants_rousseau", "ligurian_1400_prose_genoese-studj-liguri"],
          "joined Spanish and Venetian": ["spanish_1423_prose_villena-arte-cisoria", "venetian_1530_prose_sanudo-testament-chinazzo",
                                          "italian_1585_plants_sassetti"]}
SETTINGS = {"list": (1000, 2500), "tables many": (2, 4), "tables few": (1, 3), "clerk": (.2, .85), "carrier": (1, 2, 4),
            "run": (.01, .03, .06, .08), "choices": (2, 9), "topics": (4, 24), "topic share": (.2, .8),
            "places": ("second", "third", "every 3", "every 4", "every 6", "every 7"),
            "orders": ("columns", "back and forth", "right to left", "bottom up"),
            "filler": (1.0, .5, .25, .10), "entry": (9, 24), "types": (6800, 9800), "reuse": (.0, .4)}
OWN = ("two words back", "place in line", "fitter with topics")
_plain = B.book_words


def words_of(name):
    if name in JOINED:
        return [w for n in JOINED[name] for w in _plain(n)]
    return _plain(name)


def set_places(pages, how):
    """The maker's places, plus the third word of each line."""
    if how != "third":
        return _set_places(pages, how)
    out, at = [], 0
    for p in pages:
        for x in p["lines"]:
            out += [at + 2] if x[1] > 2 else []
            at += x[1]
    return out


_set_places = B.set_places


def settle():
    B.TEXTS["training"], B.RANGES["training"], B.book_words, B.set_places = list(JOINED), SETTINGS, words_of, set_places


def own_writer(kind, rng, pages):
    n = sum(x[1] for p in pages for x in p["lines"])
    like, forms, prof = B.lexicon("training", rng)
    d, out = B.Draw(forms, prof, rng), []
    if kind == "two words back":
        k, t1, t2 = rng.randint(3, 6), {}, {}
        a = b = ()
        for _ in range(n):
            got = [d() for _ in range(k)]
            c = max(got, key=lambda x: t1.setdefault((b[-2:], x[:2]), rng.gauss(0, 1)) + t2.setdefault((a[-2:], x[:2]), rng.gauss(0, 1)))
            got.remove(c)
            d.put_back(got)
            out.append(c)
            a, b = b, c
    elif kind == "place in line":
        home, k = {}, rng.randint(2, 5)
        for p in pages:
            for x in p["lines"]:
                for j in range(x[1]):
                    got = [d() for _ in range(k)]
                    c = min(got, key=lambda w: abs(home.setdefault(w, rng.random()) - j / max(1, x[1] - 1)))
                    got.remove(c)
                    d.put_back(got)
                    out.append(c)
    else:
        k, like_t, lean, before, whole = rng.randint(2, 6), {}, {}, (), rng.random() < .5
        for p in pages:
            for _ in range(sum(x[1] for x in p["lines"])):
                got = [d() for _ in range(k)]
                c = max(got, key=lambda x: like_t.setdefault((before, x) if whole else (before[-2:], x[:2]), rng.gauss(0, 1))
                        + lean.setdefault((p["section"], x), rng.gauss(0, 1)))
                got.remove(c)
                d.put_back(got)
                out.append(c)
                before = c
    words = B.no_doubles(out, rng) if kind == "place in line" else D.double_words(    # a doubled word would push all later words along
        B.no_doubles(out, rng), n, rng, rng.uniform(.004, .012))
    return B.fold(words, pages), {}, {"kind": kind, "message": False, "level": None, "words like": like}


def one(job):
    settle()
    name, kind, level, seed, path = job
    rng, pages = random.Random(seed), D.layout_pages()
    if kind in OWN:
        lines, forced, info = own_writer(kind, rng, pages)
    else:
        lines, forced, info, _reader = B.make_bare(kind, "training", seed, level)
    s = {"types": rng.uniform(*SETTINGS["types"]), "once": rng.uniform(.6, .76), "mark": rng.uniform(.2, .7), "avoid": rng.uniform(.0, .45),
         "tie": rng.uniform(1, 3.5), "spread": rng.uniform(1, 3), "again 10": rng.uniform(.005, .035), "again 60": rng.uniform(.06, .16),
         "m": rng.uniform(.3, .95), "para": rng.uniform(.6, .97), "pol": rng.uniform(.02, .15), "first pf": rng.uniform(.2, .8)}
    written, _facts = D.dress(pages, lines, B.shapes(), s, seed=rng.randrange(2 ** 31), forced=forced)
    Path(path).write_text("\n".join(f"{p['name']}\t{x[0]}\t{' '.join(ws)}" for p, body in zip(pages, written)
                                    for x, ws in zip(p["lines"], body)) + "\n", encoding="utf-8", newline="\n")
    return {k: v for k, v in info.items() if k in ("kind", "message", "level", "text", "words like", "settings")} | {"book": name}


def plan():
    out = []
    for kind in B.MESSAGE:
        if kind == "message in filler":
            out += [(kind, s) for s in (.5, .25, .10) for _ in range(10)]
        elif kind == "set places or odd order":
            out += [(kind, x) for x in ("places", "order") for _ in range(16)]
        elif kind == "shortened or syllables":
            out += [(kind, x) for x in ("shortened", "syllables") for _ in range(6)]
        else:
            out += [(kind, None)] * 10
    for e, kind in enumerate(B.EMPTY):
        out += [(kind, (SETTINGS["run"][k % 4] if kind == "far-run copier" else k if kind in ("line maker", "skribe") else None, k + 5 * e))
                for k in range(12)]
    return out + [(kind, None) for kind in OWN for _ in range(12)]


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    jobs = [(f"more_{n:03d}", k, lv, random.Random(f"Round 36 finder, more books {n}").randrange(2 ** 53), str(folder / f"more_{n:03d}.tsv"))
            for n, (k, lv) in enumerate(plan(), 1)]
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 8) as pool:
        got = pool.map(one, jobs, chunksize=1)
    (folder / "answers.jsonl").write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in got), encoding="utf-8", newline="\n")
    print(len(got), "books")
