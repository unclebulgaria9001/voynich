"""Self-checks of Round 47, with made-up line starts in place of the manuscript.

    python -I -m pytest tests/test_round47.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402

import round47_books as b  # noqa: E402
import round47_core as core  # noqa: E402
import round47_run as r47  # noqa: E402
import runlog  # noqa: E402
from loader import Line, Page  # noqa: E402


def as_pages(s, layout_page=b.PAGE):
    """A stream as pages from the door, one word a line."""
    d = json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]
    out = {}
    for x, p, begins in zip(s.x, layout_page, b.START):
        q = out.setdefault(p, Page(d[p]["name"], d[p]["leaf"], "", "", "", d[p]["language"], "", []))
        q.lines.append(Line(q.name, str(len(q.lines)), "P0", [core.SIGNS[x] + "aiin"], [], "", q.language, "", bool(begins), False))
    return list(out.values())


class Core(unittest.TestCase):
    def test_link_by_hand(self):
        a = np.array([[0, 0, 1, 1] * 50])
        self.assertAlmostEqual(core.link(a, a)[0], 1)
        self.assertAlmostEqual(core.link(a, np.array([[0, 1, 0, 1] * 50]))[0], 0)
        self.assertAlmostEqual(core.link(a, a, given=a)[0], 0)          # nothing left once the middle sign says it all

    def test_writers_keep_paragraph_starts(self):
        s = b.writer(np.random.default_rng(1))
        w = core.writers(s, np.random.default_rng(2), n=3)
        self.assertTrue((w[:, s.start] == s.x[s.start]).all())
        self.assertFalse((w[:, s.free] == s.x[s.free]).all())

    def test_verdict(self):
        m = {"lead": {"OVER": 4, "ALL": 5, "PAIR": 4, "PAIR+": 4}, "low": {"OVER": 2, "ALL": 3, "PAIR": 4, "PAIR+": 4}}
        g = lambda o, a, p: core.verdict({"OVER": o, "ALL": a, "PAIR": 0, "PAIR+": p}, m)
        self.assertEqual([g(9, 9, 0), g(9, 4, 0), g(0, 9, 0), g(0, 0, 9), g(1, 2, 3), g(3, 2, 0)], ["lead", "cannot tell", "cannot tell", "lead", "nothing", "cannot tell"])


class Run(unittest.TestCase):
    def test_the_stream_is_read_as_made(self):
        s = b.message(b.TEXTS["try"][0], np.random.default_rng(3), kind="shared")
        t = r47.stream(as_pages(s))
        self.assertTrue((t.x == s.x).all() and (t.start == s.start).all() and ((np.diff(t.page) != 0) == (np.diff(s.page) != 0)).all() and (t.style == s.style).all())

    def test_refuses_then_runs_once(self):
        class StandIn:
            def __init__(self, **told): pass
            def __enter__(self): return self
            def __exit__(self, *_): return False
            def result(self, path): return ROOT / path
        asked = []

        def read(**k):
            asked.append(k["copy"])
            return as_pages(b.message(b.TEXTS["try"][0], np.random.default_rng(4)))
        with tempfile.TemporaryDirectory(dir=ROOT / "results/round47") as d:
            plan, result = (f"{Path(d).relative_to(ROOT).as_posix()}/{n}" for n in ("plan.md", "result.json"))
            prints = [runlog.fingerprint(ROOT / f) for f in r47.FROZEN]
            head = ["Plan id: ROUND47", f"Seed: {r47.SEED}", r47.book.source("ZL3b")["fingerprint"]]
            for text in (None, ["Status: draft", *head, *prints], ["Status: published", *head, *prints[1:]]):
                if text:
                    (ROOT / plan).write_text("\n".join(text), encoding="utf-8")
                with self.assertRaises(SystemExit):
                    r47.run_once(read, StandIn, plan, result)
            self.assertEqual(asked, [])
            (ROOT / plan).write_text("\n".join(["Status: published", *head, *prints]), encoding="utf-8")
            self.assertEqual(r47.run_once(read, StandIn, plan, result)["verdict"], "lead")
            with self.assertRaises(SystemExit):
                r47.run_once(read, StandIn, plan, result)
            self.assertEqual(asked, ["ZL3b"])


if __name__ == "__main__":
    unittest.main()
