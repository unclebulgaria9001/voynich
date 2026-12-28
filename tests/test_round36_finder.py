"""Tests for the Round 36 message finder, on tiny made-up streams only. No manuscript, no sealed book, no answers."""
import random
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import round36_dress as D  # noqa: E402
import round36_finder as F  # noqa: E402
import round36_finder_channels as C  # noqa: E402
import round36_finder_order as O  # noqa: E402
import round36_finder_text as T  # noqa: E402

PAGES = D.layout_pages()[:90]
N = sum(x[1] for p in PAGES for x in p["lines"])
WORDS = [a + b for a in ("k", "ch", "ok", "da", "sa", "lk", "yk", "ra") for b in ("ar", "ol", "or", "al", "eol", "air", "os", "as", "olr", "ary")]


def lay(words):
    it = iter(words)
    return [[[next(it) for _ in range(x[1])] for x in p["lines"]] for p in PAGES]


def grammar(n, rng):
    """Five word groups that follow each other in a fixed order most of the time: a toy language."""
    out, g = [], 0
    for _ in range(n):
        out.append(rng.choice(WORDS[g * 16:g * 16 + 16]))
        g = (g + 1) % 5 if rng.random() < .8 else rng.randrange(5)
    return out


def copier(n, rng):
    out = [rng.choice(WORDS) for _ in range(20)]
    while len(out) < n:
        out.append(rng.choice(out[-40:]) if rng.random() < .5 else rng.choice(WORDS))
    return out


def running(words):
    b = O.Book(PAGES, lay(words))
    return b.groups()[2][0], b.near()[0]


def test_order_is_seen_and_reuse_is_not():
    rng = random.Random(1)
    assert running(grammar(N, rng))[0] > 10
    assert max(map(abs, running(copier(N, rng)))) < 4.5


def test_message_in_every_fifth_word():
    rng = random.Random(2)
    w = copier(N, rng)
    w[::5] = grammar(len(w[::5]), rng)
    c = C.Channels(O.Book(PAGES, lay(w)))
    assert c.score("every 5 words, from word 1") > 5 > c.score("every 5 words, from word 3")


def test_letters_in_a_stream_of_choices():
    rng = np.random.default_rng(3)
    codes = np.array([[int(c) for c in f"{i:05b}"] for i in (0, 1, 2, 4, 8, 24)])
    b = codes[rng.choice(6, 1500, p=[.4, .2, .15, .1, .1, .05])].ravel()
    b = np.delete(b, [900, 3000, 5000])                                  # three choices lost
    rate = np.full(len(b), b.mean())
    rows = np.stack([b, rng.permutation(b)])
    real, chance = O.letters([(rows, rate)], 1)[0]
    assert real > chance + 100


def test_answers_and_limits():
    rng = np.random.default_rng(4)

    def fake(x):
        return {k: x + float(rng.normal()) for k in F.RUNNING} | {"channels": {k: float(rng.normal()) for k in C.BANK}}
    empty, message = [fake(0) for _ in range(200)], [fake(12) for _ in range(200)]
    L = F.learn(empty, message, [fake(0) for _ in range(100)])
    assert sum(F.answer(F.ways(s, L["bank"]), L) == "message" for s in empty) <= 10
    assert all(F.answer(F.ways(s, L["bank"]), L) == "message" for s in message)


def test_bank_is_the_one_written_down():
    import json
    assert json.loads((F.OUT / "channel_bank.json").read_text(encoding="utf-8"))["bank"] == C.BANK


def test_area():
    assert F.area([2, 3], [0, 1]) == 1 and F.area([1], [1]) == .5


def test_folding_reads_look_alikes_as_one():
    book = lay(["kchol"] * N)
    book[0][0][1] = "tshol"
    assert T.folded(PAGES, book)[0][0][1] == T.folded(PAGES, book)[0][0][2]


def test_sealed_answers_are_never_named_in_the_finder():
    for p in F.PROGRAMS[:5] + ("round36_finder_more.py", "round36_finder_plant.py", "round36_finder_outside.py"):
        assert "round36_" + "answers" not in (F.ROOT / "src" / p).read_text(encoding="utf-8")


def test_sealed_books_only_after_freezing(monkeypatch, tmp_path):
    monkeypatch.setattr(F, "OUT", tmp_path)
    (tmp_path / "sealed_answers.json").write_text("[]", encoding="utf-8")
    with pytest.raises(SystemExit):
        F.sealed()
