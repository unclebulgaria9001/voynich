"""Self-checks of Round 65 on made-up books. Reads nothing of the manuscript.

    python -X utf8 -I -m pytest tests/test_round65.py
"""
import ast
import json
import math
import re
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round63_keysearch as ks  # noqa: E402
import round63_keysearch3 as k3  # noqa: E402
import round65_run as r65  # noqa: E402

TINY = {**{k: v for k, v in k3.SET.items()}, "sizes": (30,), "tries": 1, "parts sizes": (100,), "parts tries": 1, "starts": 1, "passes": 4}


def book_of(name="no message"):
    bare, text, margin, line116 = r65.madeup_pieces(r65.standin(r65.STANDINS[name]))
    return r65.to_book(text)[0], bare, text, margin, line116


def plain_words():
    """The typed words that are also plain English, as src/book.py lists them (read from its text; book.py is not imported)."""
    t = (ROOT / "src/book.py").read_text(encoding="utf-8")
    m = re.search(r'PLAIN = frozenset\(("[^)]*)\.split\(\)\)', t, re.S)
    return set(" ".join(re.findall(r'"([^"]*)"', m.group(1))).split())


class Pages(unittest.TestCase):
    def test_a_third_of_each_style_by_the_seed_alone(self):
        names, mark = r65.aside_list()
        self.assertEqual(r65.aside_list(), (names, mark))
        for s in "AB":
            every = [p for p in ks.LAYOUT if (p["language"] or "A") == s and any(l["count"] and l["kind"][0] == "P" for l in p["lines"])]
            self.assertEqual(sum(t == s for _n, t in names), len(every) // 3)
        self.assertNotEqual(r65.aside(), k3.aside_pages())                 # not the development draw


class Copies(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book, cls.bare, cls.text, cls.margin, cls.line116 = book_of()

    def test_the_book_gives_the_search_the_same_words_as_the_made_up_book(self):
        self.assertEqual(k3.style_rows(self.book), k3.style_rows(self.bare))

    def test_shuffled_keeps_the_words_of_each_line_and_the_dropped_first_word(self):
        sh = r65.shuffled(self.book, "test")
        first = r65.opening()
        moved = 0
        for (p, n, a), (_p, _n, b) in zip(self.book["lines"], sh["lines"]):
            self.assertEqual(Counter(a), Counter(b))
            if first[p, n] and a:
                self.assertEqual(a[0], b[0])
            moved += a != b
        self.assertGreater(moved, 1000)
        self.assertEqual(r65.shuffled(self.book, "test"), sh)

    def test_planted_latin_uses_the_text_words_and_speaks_at_its_size(self):
        words = {w for _p, _n, ws in self.book["lines"] for w in ws}
        for size, rule in (("half", "scribe"), ("quarter", "whole word")):
            d = r65.planted(self.book, size, rule, 0)
            self.assertNotIn("failed", d)
            self.assertLessEqual({w for _p, _n, ws in d["lines"] for w in ws}, words)
            rows = k3.style_rows(d)
            for s in "AB":
                say = k3.true_reading(d, s)
                ws = [w for _p, x in rows[s] for w in x]
                share = sum(say(w) != "" for w in ws) / len(ws)
                self.assertLess(abs(share - r65.SPEAK[size]), .08, (size, rule, s, share))

    def test_empty_copy_keeps_neighbours_and_page_shape(self):
        d = r65.chained(self.book, 0)
        self.assertEqual([(p, n, len(ws)) for p, n, ws in d["lines"]], [(p, n, len(ws)) for p, n, ws in self.book["lines"]])

    def test_jobs(self):
        j = r65.jobs(r65.COUNTS)
        self.assertEqual(len(j), 1 + 20 + 20 + 12 + 12)
        self.assertEqual(len({r65.file_of(x) for x in j}), len(j))


class Search(unittest.TestCase):
    def test_search_is_the_frozen_search_and_the_table_comes_back_whole(self):
        book, *_ = book_of("latin half")
        tools = k3.Tools()
        mine, kept = r65.search(book, tools, TINY, keep=True)
        frozen = k3.search_book3(book, tools, TINY, aside=r65.aside())
        strip = lambda r: json.loads(re.sub(r'"seconds": [0-9.]+', '"seconds": 0', json.dumps(r)))  # noqa: E731
        self.assertEqual(strip(mine), strip(frozen))
        for s, found in kept.items():
            if found is None:
                continue
            table, _read = r65.table_of(found)
            x = mine["styles"][s]
            self.assertEqual(r65.fingerprint(table)[:12], x["key"])
            dealt, own = r65.dealt_again(book, s, x["answer"], table, TINY, tools, 5)
            self.assertAlmostEqual(round(own, 3), x["held"])
            self.assertEqual(len(dealt), 5)


def result(held, answer="core ltr forward", true=None, tried=(), thrown=.2):
    x = {"answer": answer, "held": held, "thrown out": {"core": thrown, "word": .5}, "tried": {f"r{i}": {"held of its best key": v} for i, v in enumerate(tried)}}
    if true:
        x["true answer"] = true
    return {"styles": {"A": x}}


class Verdicts(unittest.TestCase):
    def got(self, main, empty=-.2, plant=.4, planted_right=True):
        g = {("main", 0): main}
        for k in ("shuffled", "chain"):
            g.update({(k, i): result(None, "no key", tried=[empty]) for i in range(20)})
        for k in ("half scribe", "half whole word", "quarter scribe", "quarter whole word"):
            g.update({(k, i): result(plant, true="core ltr forward" if planted_right else "word ltr forward") for i in range(6)})
        return g

    def test_lead(self):
        v = r65.verdict("A", self.got(result(.35)), result(.3), [.1] * 200, r65.COUNTS)
        self.assertEqual(v["verdict"], "lead")

    def test_each_lead_test_can_fail(self):
        self.assertEqual(r65.verdict("A", self.got(result(.19)), result(.3), [.1] * 200, r65.COUNTS)["verdict"], "nothing")
        self.assertEqual(r65.verdict("A", self.got(result(.35), empty=.36), result(.3), [.1] * 200, r65.COUNTS)["verdict"], "cannot tell")
        self.assertEqual(r65.verdict("A", self.got(result(.35)), result(.3), [.1] * 199 + [.35], r65.COUNTS)["verdict"], "cannot tell")
        self.assertEqual(r65.verdict("A", self.got(result(.35)), result(.3, "word ltr forward"), [.1] * 200, r65.COUNTS)["verdict"], "cannot tell")
        self.assertEqual(r65.verdict("A", self.got(result(.35)), result(.24), [.1] * 200, r65.COUNTS)["verdict"], "cannot tell")

    def test_too_much_thrown_out_is_cannot_tell(self):
        self.assertEqual(r65.verdict("A", self.got(result(.35, thrown=.41)), result(.3), [.1] * 200, r65.COUNTS)["verdict"], "cannot tell")

    def test_nothing_needs_the_plants_found_at_both_sizes(self):
        nokey = result(None, "no key")
        nokey["styles"]["A"]["thrown out"] = {"core": .2, "word": .3}
        self.assertEqual(r65.verdict("A", self.got(nokey), result(None, "no key"), [], r65.COUNTS)["verdict"], "nothing")
        self.assertEqual(r65.verdict("A", self.got(nokey, planted_right=False), result(None, "no key"), [], r65.COUNTS)["verdict"], "cannot tell")
        self.assertEqual(r65.verdict("A", self.got(nokey, empty=.26), result(None, "no key"), [], r65.COUNTS)["verdict"], "cannot tell")
        self.assertEqual(r65.verdict("A", self.got(nokey, plant=.24), result(None, "no key"), [], r65.COUNTS)["verdict"], "cannot tell")

    def test_no_key_with_a_reading_that_throws_out_too_much(self):
        nokey = result(None, "no key")                                     # the whole-word cut throws out 50 in 100
        v = r65.verdict("A", self.got(nokey), result(None, "no key"), [], r65.COUNTS)
        self.assertEqual(v["verdict"], "cannot tell")
        self.assertEqual(v["verdict if a no-key answer were judged only by the readings it can judge"], "nothing")

    def test_harsh_score(self):
        self.assertEqual(r65.harsh({"held": None, "tried": {"a": {"held of its best key": -.1}, "b": {"held of its best key": .05}}}), .05)
        self.assertEqual(r65.harsh({"held": None, "tried": {}}), -math.inf)


class TheDoor(unittest.TestCase):
    def test_the_manuscript_is_read_only_in_real_stage(self):
        tree = ast.parse((ROOT / "src/round65_run.py").read_text(encoding="utf-8"))
        for f in ast.walk(tree):
            if isinstance(f, ast.FunctionDef):
                for node in ast.walk(f):
                    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in ("book", "loader"):
                        self.assertEqual((f.name, node.value.id, node.attr), ("real_stage", "book", "read"))
                    if isinstance(node, (ast.Import, ast.ImportFrom)):
                        names = [a.name for a in node.names] + ([node.module] if isinstance(node, ast.ImportFrom) else [])
                        self.assertNotIn("loader", names)
                        if "book" in names:
                            self.assertEqual(f.name, "real_stage")

    def test_refused_without_published_plans(self):
        self.assertGreaterEqual(len(r65.problems()), 1)
        with mock.patch.object(r65, "problems", lambda: ["no plan"]), self.assertRaises(SystemExit):
            r65.real()


def vocabulary(words):
    """The words and every word part the search could name, less single signs, plain English and our own fixed labels."""
    allowed = plain_words() | {w for k in k3.SET for w in k.split()} | set(k3.VIEWS) | set(k3.ORDERS) | set(k3.WAYS)
    out = set(words) | {k3.cut_of(w, view).strip("-|") for w in words for view in k3.VIEWS[:-1]}
    return {w for w in out if len(w) > 1 and w not in allowed}


def leaks(text, vocab):
    return sorted(x for x in set(re.findall(r"[A-Za-z0-9_]+", text)) if x.isalpha() and x in vocab)


class DryRun(unittest.TestCase):
    """real() itself, start to finish, behind a stand-in door, with three workers (tests/round65_dryrun.py)."""

    def go(self, mode):
        import subprocess
        import tempfile
        records = lambda: [(p.as_posix(), p.stat().st_size, p.stat().st_mtime_ns) for p in  # noqa: E731
                           [ROOT / "logs/reads.log", *sorted((ROOT / "runs").glob("*")), *sorted((ROOT / "results/round65").rglob("*"))] if p.exists()]
        before = records()
        with tempfile.TemporaryDirectory(dir=ROOT / "work") as folder:
            top = Path(folder) / "dry"
            r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / "tests/round65_dryrun.py"), str(top), "3", mode],
                               capture_output=True, text=True, encoding="utf-8", timeout=900)
            self.assertEqual(r.returncode, 0, r.stderr[-1500:])
            results = {p.relative_to(top / "results/round65").as_posix(): p.read_text(encoding="utf-8") for p in (top / "results").rglob("*") if p.is_file()}
            note = json.loads((top / "dryrun.json").read_text(encoding="utf-8"))
        self.assertEqual(records(), before)                                # the real log, run records and results are untouched
        self.assertEqual(note["refused"][0], note["refused"][1])            # every spoilt plan line and fingerprint was refused
        self.assertEqual(note["reads"], ["ZL3b", "IT2a"])
        self.assertEqual([x["state"] for x in note["runs"]], ["finished", "finished"])
        self.assertEqual(sum(x["tests"] for x in note["runs"]), 2)
        for name in ("zl3b-summary.json", "zl3b/main_00.json", "it2a/repeat.json", "verdicts.json"):
            self.assertIn(name, results)
        import round65_dryrun as dry
        vocab = vocabulary(dry.words_shown())
        self.assertTrue(leaks(f'"{dry.LOOSE[0]}"', vocab))                  # the scan does see a word when there is one
        for name, text in {**results, "printed": r.stdout + r.stderr}.items():
            self.assertEqual(leaks(text, vocab), [], name)
        return note, {k: json.loads(v) for k, v in results.items()}

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "tests"))

    def test_the_door_stand_in_has_the_real_fields(self):
        import round65_dryrun as dry
        tree = ast.parse((ROOT / "src/loader.py").read_text(encoding="utf-8"))
        real = {c.name: [x.target.id for x in c.body if isinstance(x, ast.AnnAssign)] for c in tree.body if isinstance(c, ast.ClassDef)}
        self.assertEqual(list(dry.Line.__dataclass_fields__), real["Line"])
        self.assertEqual(list(dry.Page.__dataclass_fields__), real["Page"])

    def test_the_whole_real_path(self):
        _note, results = self.go("plain")
        for v in results["verdicts.json"]["verdicts"].values():
            self.assertEqual((v["verdict"], v["answer"], v["failed copies"]), ("lead", "core ltr forward", []))
            self.assertTrue(v["outside checks (never raise a verdict)"]["margin check"]["checked"])
            self.assertEqual(v["outside checks (never raise a verdict)"][r65.KEY_116V]["words"], 4)

    def test_workers_killed_on_purpose(self):
        note, results = self.go("kill")
        self.assertEqual(sorted(note["killed"]), ["chain_00.json", "main_00.json", "repeat.json", "shuffled_00.json", "shuffled_00.json"])
        self.assertEqual(results["zl3b/shuffled_00.json"]["failed"], "worker died")
        for v in results["verdicts.json"]["verdicts"].values():
            self.assertEqual((v["verdict"], v["answer"], v["failed copies"]), ("cannot tell", "core ltr forward", ["shuffled_00.json"]))
            self.assertEqual(v["second typed copy"]["answer"], "core ltr forward")


class SameText(unittest.TestCase):
    def test_label_and_loose_lines_do_not_change_the_searched_book(self):
        _b, _bare, text, _m, _l = book_of()
        bare = {"pages": text["pages"], "rows": [r for r in text["rows"] if r[2][:1] == "P"]}             # as the repeat is read: paragraph lines
        extra = [("f116v", "1", "P0", True, ["qokeedy", "daiin"]), ("f116v", "3", "P0", False, ["otol", "dar"]), ("f1r", "99", "Lx", False, ["oky"]),
                 ("f2r", "L1", "L0", False, ["okal"])]
        full = {"pages": {**text["pages"], "f116v": "A"}, "rows": text["rows"] + extra}                      # as the main copy is read: everything
        self.assertGreater(len(full["rows"]), len(bare["rows"]) + 3)
        self.assertEqual(r65.to_book(full)[0], r65.to_book(bare)[0])


class Hardened(unittest.TestCase):
    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT / "work")
        self.folder = Path(self.tmp.name)
        self.book, self.bare, self.text, self.margin, self.line116 = book_of("latin half")
        self.counts = {"shuffled": 1, "chain": 1, "half": 2, "quarter": 0, "dealt": 3}

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_plant_that_cannot_be_made_is_not_made(self):
        with mock.patch.object(k3, "by_class", side_effect=IndexError("x")):
            self.assertEqual(r65.planted(self.book, "half", "scribe", 0), {"failed": "IndexError"})

    def test_a_failing_control_is_recorded_and_the_run_goes_on(self):
        with mock.patch.object(r65, "chained", side_effect=RuntimeError("a word")):
            s = r65.stage_main(self.text, self.margin, self.line116, TINY, self.folder, self.counts, 0)
        self.assertNotIn("main copy failed", s)
        self.assertEqual(s["failed copies"], ["chain_00.json"])
        saved = json.loads((self.folder / "chain_00.json").read_text(encoding="utf-8"))
        self.assertEqual(saved["failed"], "RuntimeError")
        self.assertNotIn("a word", json.dumps(saved))
        rep = r65.stage_repeat(self.text, TINY, self.folder, 0)
        for v in r65.verdicts(s, self.folder, rep).values():
            self.assertEqual(v["verdict"], "cannot tell")
            self.assertTrue(any("empty copies failed" in w for w in v["why cannot tell"]))

    def test_a_copy_over_the_time_limit_is_tried_twice_then_failed(self):
        with mock.patch.object(r65, "LIMIT", .5):
            r65.run_jobs([("shuffled", 0)], self.book, k3.SET, self.folder, 1)     # minutes long: the clock is looked at every 5 seconds
        self.assertEqual(r65.read_copy(self.folder, ("shuffled", 0))["failed"], "time limit")

    def test_the_main_copy_failing_ends_with_cannot_tell(self):
        with mock.patch.object(r65, "search", side_effect=MemoryError()):
            s = r65.stage_main(self.text, self.margin, self.line116, TINY, self.folder, self.counts, 0)
        self.assertEqual(s["main copy failed"], "MemoryError")
        self.assertFalse((self.folder / "shuffled_00.json").exists())                                # nothing after the main copy
        self.assertEqual({v["verdict"] for v in r65.verdicts(s, self.folder, None).values()}, {"cannot tell"})

    def test_the_repeat_failing_gives_cannot_tell(self):
        with mock.patch.object(r65, "search", side_effect=OSError()):
            rep = r65.stage_repeat(self.text, TINY, self.folder, 0)
        self.assertEqual(rep["failed"], "OSError")
        got = Verdicts().got(result(.35))
        v = r65.verdict("A", got, rep, [.1] * 200, r65.COUNTS, reasons=["the second typed copy failed"])
        self.assertEqual(v["verdict"], "cannot tell")

    def test_a_table_with_no_set_aside_score(self):
        tools = k3.Tools()
        out, dealt = r65.outside(self.book, "A", {}, {"answer": "core ltr forward", "held": None}, TINY, tools, self.counts, self.margin, self.line116)
        self.assertIn("no score", out)
        self.assertEqual(dealt, [])
        with mock.patch.object(k3, "held3", return_value=None):
            out, dealt = r65.outside(self.book, "A", {}, {"answer": "core ltr forward", "held": .3}, TINY, tools, self.counts, self.margin, self.line116)
        self.assertIn("table check failed", out)
        main = result(None)
        main["styles"]["A"]["held"] = None
        self.assertEqual(r65.verdict("A", Verdicts().got(main), result(.3), [], r65.COUNTS)["verdict"], "cannot tell")


class Outputs(unittest.TestCase):
    def test_no_word_of_any_stand_in_in_any_output(self):
        report = r65.OUT / "rehearsal.json"
        if not report.exists():
            self.skipTest("rehearsal not run")
        vocab = vocabulary({w for x in json.loads(report.read_text(encoding="utf-8"))["stand-ins"].values()
                            for _p, _l, ws in r65.standin(x["file"])["lines"] for w in ws})
        files = [p for p in r65.OUT.rglob("*") if p.is_file()]
        self.assertGreater(len(files), 10)
        for p in files:
            self.assertEqual(leaks(p.read_text(encoding="utf-8"), vocab), [], p.name)


if __name__ == "__main__":
    unittest.main()
