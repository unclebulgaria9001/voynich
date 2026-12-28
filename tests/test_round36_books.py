"""Round 36: do the made-up books do what they say? Uses made-up books only; never opens the sealed answers.

    cd voynich
    python -I tests/test_round36_books.py
"""
import inspect
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
sys.dont_write_bytecode = True

import round36_books as B  # noqa: E402
import round36_dress as D  # noqa: E402

PAGES = D.layout_pages()
N = sum(x[1] for p in PAGES for x in p["lines"])


def test_bare_form_is_steady():
    """Every spelling of a bare word comes back to that bare word."""
    rng = random.Random(1)
    for w in rng.sample(sorted(B.shapes().stock), 3000):
        assert D.canon(w) == w
        for _ in range(4):
            rates = {k: rng.random() for k in D.SWITCH}
            assert D.canon(D.render(w, rates, rng)) == w
        assert D.signs("".join(w)) == w


def test_texts_are_apart():
    a, b = set(B.TEXTS["training"]), set(B.TEXTS["sealed"])
    assert not a & b
    for x in a:
        head = set(B.book_words(x)[200:1200])
        for y in b:
            words = B.book_words(y)
            assert x.split("_")[0] != y.split("_")[0] or words[200:240] != B.book_words(x)[200:240], (x, y)
            assert head != set(words[200:1200])


def test_reading_orders_use_every_place_once():
    for how in ("right to left", "bottom up", "every other line", "back and forth", "columns"):
        assert sorted(B.reading_order(PAGES, how)) == list(range(N)), how


def test_every_kind_reads_back():
    for kind, level in (("word code", None), ("message in filler", .1), ("many signs, copying clerk", None),
                        ("spelling choice", None), ("set places or odd order", "places"), ("set places or odd order", "order"),
                        ("sign groups, spaces real", None), ("sign groups, spaces ignored", None),
                        ("shortened or syllables", "shortened"), ("shortened or syllables", "syllables"), ("list over lines", None)):
        lines, forced, info, reader = B.make_bare(kind, "training", 77, level)
        written, facts = D.dress(PAGES, lines, B.shapes(), seed=5, forced=forced)
        got, shown = D.undress(PAGES, written, set(B.flat(lines)))
        share = reader(B.flat(got), B.flat(shown), facts["favourites"])
        assert info["message"] and share > .99, (kind, level, share)


def test_wrong_key_does_not_read():
    """The reading figure is not free: with the code words dealt out again it falls to nearly nothing."""
    lines, _f, _i, _r = B.make_bare("word code", "training", 78)
    words = B.flat(lines)
    names = sorted(set(words))
    other = names[:]
    random.Random(1).shuffle(other)
    assert sum(a == b for a, b in zip(words, map(dict(zip(names, other)).get, words))) / N < .05


def test_dressing_is_not_told():
    """The dressing takes no word about a message, and the same bare words give the same dressed book."""
    assert set(inspect.signature(D.dress).parameters) == {"pages", "lines", "shapes", "setting", "seed", "forced"}
    lines, forced, _i, _r = B.make_bare("word code", "training", 79)
    assert not forced
    one, two = (D.dress(PAGES, lines, B.shapes(), seed=3)[0] for _ in range(2))
    assert one == two
    assert all(not B.make_bare(k, "training", 80, lvl)[1] for k, lvl in (("copy and change", (None, 0)), ("topic writer", (None, 1))))


def test_sealed_folder_says_nothing():
    folder = B.OUT / "sealed"
    names = sorted(p.name for p in folder.iterdir())
    assert names == [f"book_{i:03d}.tsv" for i in range(1, len(B.plan("sealed")) + 1)]
    prints = json.loads((B.OUT / "fingerprints.json").read_text(encoding="utf-8"))
    import hashlib
    for n, want in prints["sealed books"].items():
        assert hashlib.sha256((folder / n).read_bytes()).hexdigest() == want
    assert hashlib.sha256((B.ANSWERS / "answers.jsonl").read_bytes()).hexdigest() == prints["sealed answer file"]
    first = [r.split("\t")[:2] for r in (folder / names[0]).read_text(encoding="utf-8").splitlines()]
    assert len(first) == sum(len(p["lines"]) for p in PAGES)


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok", name, flush=True)
