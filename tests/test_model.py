"""Self-checks of the first layer of the model, the door and the run record.

    python -I -m pytest tests/test_model.py

These read the whole book through the door (kind "build", logged) to compare totals and to prove that no word of the
book is in any table or card. They need the outside word-position map and the photographs, so they only run on the
machine that has them. Nothing they read is printed.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import book  # noqa: E402
import cards  # noqa: E402
import loader  # noqa: E402
import model_build as m  # noqa: E402
import runlog  # noqa: E402

MODEL = ROOT / "model"
WHY = "self-check of the model tables: totals and a search for words, nothing printed"
# Letter groups the tables use as fixed terms. Some are also typed words; every other typed word is refused.
FIXED = set("f q s w b r v image yes no na main outside present missing voynich nu same differs none auto placed checked owner traced answered "
            "ZL fRos scribe tags part Ros as published less sure centre of the quire is lost fold out panels one large multi panel sheet "
            "open from start held back then opened reserve page a side every not known which typed line marks lines in row "
            "herbal astronomical cosmological zodiac balneological pharmaceutical stars text only paragraph unmarked ring spoke label title note "
            "typist's no and foldout A B Front Inside front cover Back flyleaf recto verso inside Head Tail Fore edge Spine".split())
KIND_CODES = {"P", "Pb", "Pc", "Pr", "Pt", "L", "La", "Lc", "Lf", "Ln", "Lp", "Ls", "Lt", "Lx", "Lz", "Ca", "Cc", "Ri", "Ro"}


def door(**how):
    ask = dict(purpose="build", why=WHY, pages="all", copy="ZL3b", line_kinds="all", loose_text=True, spaces="split", give="words")
    return book.read(**{**ask, **how})


class Tables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = {name: m.table(MODEL / f"{name}.tsv") for name in m.TABLES}
        cls.pages = {r["page"]: r for r in cls.t["pages"]}
        cls.lines = {r["line"]: r for r in cls.t["lines"]}
        cls.leaves = {r["leaf"]: r for r in cls.t["leaves"]}
        cls.words = {w for spaces in ("split", "join") for p in door(spaces=spaces) for l in p.lines for w in l.words}

    def test_totals_equal_the_loaders_four_ways(self):
        held = loader.held_back_leaves()
        for which in ("open", "all"):
            for loose in (True, False):
                keep = {n for n, p in self.pages.items() if (loose or p["in_default_load"] == "yes")
                        and (which == "all" or not held & set(p["leaf"].split(";")))}
                mine = [l for l in self.t["lines"] if l["page"] in keep and (loose or l["in_default_load"] == "yes")]
                for spaces, column in (("split", "pieces"), ("join", "words_if_joined")):
                    got = door(pages=which, loose_text=loose, spaces=spaces)
                    self.assertEqual(
                        (len(keep), len(mine), sum(int(l[column]) for l in mine)),
                        (len(got), sum(len(p.lines) for p in got), sum(len(l.words) for p in got for l in p.lines)),
                        (which, loose, spaces))

    def test_every_table_is_as_written_down(self):
        for name, rows in self.t.items():
            text = (MODEL / f"{name}.tsv").read_text(encoding="utf-8")
            self.assertEqual(text.split("\n")[0].split("\t"), list(m.TABLES[name]), name)
            self.assertEqual(m.render(name, rows), text, name)         # columns, cell forms and unique names
        self.assertEqual({p.stem for p in MODEL.glob("*.tsv")}, set(m.TABLES))

    def test_a_new_column_or_a_word_in_a_cell_stops_the_build(self):
        row = dict(self.t["scribe_spans"][0])
        with self.assertRaises(ValueError):
            m.render("scribe_spans", [{**row, "word": "x"}])
        for name, rows in self.t.items():
            for column in m.TABLES[name]:
                with self.assertRaises(ValueError, msg=f"{name}.{column}"):
                    m.render(name, [{**rows[0], column: "zzword"}])

    def test_no_typed_word_is_in_any_cell(self):
        self.assertGreater(len(self.words), 5000)
        for name, rows in self.t.items():
            for column in m.TABLES[name]:
                for cell in {r[column] for r in rows}:
                    if column in ("fingerprint",) or (column == "second_code"):
                        continue                                       # whole cell already held to a fixed form
                    letters = set(re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", cell)) - FIXED - KIND_CODES
                    self.assertEqual(letters, set(), f"{name}.{column}: letters that are not a fixed term")
                    self.assertFalse(cell in self.words and cell not in FIXED, f"{name}.{column}: a typed word")

    def test_no_typed_word_is_on_a_card(self):
        # a few typed words look like English ones, so the plain words of cards.py and the tables' fixed terms may stay
        ours = set(re.findall(r"[^\W\d_]+", (ROOT / "src/cards.py").read_text(encoding="utf-8"))) | FIXED | KIND_CODES
        for path in (MODEL / "cards").glob("*.md"):
            found = set(re.findall(r"[^\W\d_]+", path.read_text(encoding="utf-8"))) & self.words - ours
            self.assertEqual(len(found), 0, path.name)

    def test_leaves_and_sheets(self):
        sheets = {r["sheet"]: r for r in self.t["sheets"]}
        for name, l in self.leaves.items():
            other = self.leaves[l["partner_leaf"]]
            self.assertEqual((other["partner_leaf"], other["sheet"]), (name, l["sheet"]))
            self.assertIn(name, sheets[l["sheet"]]["leaves"].split(";"))
        self.assertTrue(all(len(set(s["leaves"].split(";"))) == 2 for s in sheets.values()))
        self.assertEqual((len(sheets), len(self.leaves)), (58, 116))
        self.assertLessEqual(loader.held_back_leaves(), set(self.leaves))
        for p in self.pages.values():
            self.assertTrue(all(self.leaves[x]["present_or_missing"] == "present" for x in p["leaf"].split(";")))
        differ = {n for n, l in self.leaves.items() if l["loader_leaf"] and l["loader_leaf"] != n}
        self.assertEqual(differ, {"f85", "f86"})
        codes = [s["second_code"] for s in sheets.values() if s["second_code"]]
        self.assertEqual(len(codes), len(set(codes)))
        for s in sheets.values():                                      # a sheet has no second code only if it is lost
            lost = all(self.leaves[x]["present_or_missing"] == "missing" for x in s["leaves"].split(";"))
            self.assertEqual(lost, not s["second_code"], s["sheet"])

    def test_every_line_is_in_one_block(self):
        inside = {}
        for l in self.t["lines"]:
            inside.setdefault(l["block"], []).append(l)
        self.assertEqual(set(inside), {b["block"] for b in self.t["blocks"]})
        for b in self.t["blocks"]:
            mine = inside[b["block"]]
            self.assertEqual([int(l["order_in_block"]) for l in mine], list(range(1, int(b["lines"]) + 1)))
            self.assertEqual((mine[0]["line"], mine[-1]["line"], mine[-1]["kind"]),
                             (b["first_line"], b["last_line"], b["last_line_kind"]))
            self.assertEqual({l["page"] for l in mine}, {b["page"]})
            plain = [l["line"] for l in mine if l["kind"] == "P0"]
            self.assertEqual(b["last_ordinary_line"], plain[-1] if plain else "")
            self.assertEqual(b["kind"] == "ring", all(l["is_ring"] == "yes" for l in mine))
        marks = sum(l.starts_paragraph for p in door(give="places") for l in p.lines)
        self.assertEqual(sum(b["kind"] == "paragraph" for b in self.t["blocks"]), marks)

    def test_links_point_at_things_that_exist(self):
        for l in self.t["lines"]:
            if l["shares_row_with"]:
                self.assertEqual(self.lines[l["shares_row_with"]]["page"], l["page"])
        for p in self.t["photos"]:
            self.assertTrue(all(x in self.pages for x in p["pages_shown"].split(";") if x))
        photos = {p["photo"] for p in self.t["photos"]}
        for r in self.t["ink"]:
            self.assertTrue(not r["photo"] or r["photo"] in photos)
            self.assertIn(r["word"].rsplit(".", 1)[0], self.lines)
            last = int(re.split(r"\.w|-", r["word"])[-1])
            self.assertLessEqual(last, int(self.lines[r["word"].rsplit(".", 1)[0]]["pieces"]))

    def test_rows_left_out_of_the_default_load_are_there_and_marked(self):
        self.assertEqual([p for p, r in self.pages.items() if r["in_default_load"] == "no"], ["f116v"])
        out = {l["line"] for l in self.t["lines"] if l["in_default_load"] == "no"}
        self.assertEqual(out, {l["line"] for l in self.t["lines"] if l["kind"] == "Lx" or l["page"] == "f116v"})

    def test_ink_match_is_over_the_mark(self):
        seen = Counter((r["trust"], r["match"]) for r in self.t["ink"])
        told = json.loads((MODEL / "manifest.json").read_text(encoding="utf-8"))["ink_match_by_trust"]
        self.assertEqual({k: v for t in told for k, v in (((t, a), n) for a, n in told[t].items()) if v}, dict(seen))
        self.assertGreaterEqual(sum(v for (_, a), v in seen.items() if a == "same") / sum(seen.values()), m.INK_MARK)

    def test_building_twice_gives_the_same_bytes(self):
        with tempfile.TemporaryDirectory() as a:
            a = Path(a)
            m.build(a)
            cards.make(a, a / "cards")
            first = {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()}
            m.build(a)
            cards.make(a, a / "cards")
            self.assertEqual(first, {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()})
            for name in m.TABLES:
                self.assertEqual(first[Path(f"{name}.tsv")], (MODEL / f"{name}.tsv").read_bytes(), f"{name} is out of date")

    def test_a_lost_name_stops_the_build(self):
        with tempfile.TemporaryDirectory() as a:
            text = (MODEL / "sheets.tsv").read_text(encoding="utf-8")
            (Path(a) / "sheets.tsv").write_text(text + text.split("\n")[1].replace("q01s1", "q99s1") + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "are gone"):
                m.build(Path(a))

    def test_cards(self):
        files = {p.stem for p in (MODEL / "cards").glob("*.md")}
        self.assertEqual(files, set(self.pages) | {"INDEX"})
        for page in self.pages:
            text = (MODEL / "cards" / f"{page}.md").read_text(encoding="utf-8")
            self.assertLessEqual(len(text.splitlines()), 62)            # 60 and the two fence lines
            self.assertIn("no frozen list yet", text)


class Door(unittest.TestCase):
    ASK = dict(purpose="exploration", why="self-check of the door, nothing is reported", pages=["f1r"], copy="ZL3b",
               line_kinds=["P*"], loose_text=False, spaces="split", give="places")

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        patch = mock.patch.object(book, "LOG", Path(self.folder.name) / "reads.log")
        patch.start()
        self.addCleanup(patch.stop)

    def test_nothing_has_a_default(self):
        for left_out in self.ASK:
            with self.assertRaises(TypeError):
                book.read(**{k: v for k, v in self.ASK.items() if k != left_out})
        self.assertFalse(book.LOG.exists())

    def test_one_log_line_a_call_and_no_word_in_places(self):
        book.read(**self.ASK)
        book.read(**{**self.ASK, "line_kinds": ["Pt"]})
        rows = [l.split("\t") for l in book.LOG.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(rows[0], list(book.LOG_COLUMNS))
        self.assertEqual([len(r) for r in rows], [len(book.LOG_COLUMNS)] * 3)
        words = {w for p in loader.load() if p.name == "f1r" for l in p.lines for w in l.words if len(w) > 2}
        shape = repr(book.read(**self.ASK))
        self.assertFalse([1 for w in words if re.search(rf"['\"]{re.escape(w)}['\"]", shape)])

    def test_calls_that_are_refused(self):
        for wrong in ({"why": "short"}, {"purpose": "look"}, {"pages": "every"}, {"pages": []}, {"pages": ["f999r"]},
                      {"pages": ["f116v"]}, {"copy": "ZL"}, {"line_kinds": "P"}, {"line_kinds": ["Lx"]}, {"loose_text": 1},
                      {"spaces": "both"}, {"give": "all"}):
            with self.assertRaises(ValueError, msg=str(wrong)):
                book.read(**{**self.ASK, **wrong})
        with self.assertRaises(PermissionError):                       # a planned test needs its run opened first
            book.read(**{**self.ASK, "purpose": "test", "why": "PARAEND-PLAN.md"})
        with self.assertRaises(FileNotFoundError):
            book.read(**{**self.ASK, "purpose": "lookup", "why": "NO-SUCH-PLAN.md"})
        self.assertFalse(book.LOG.exists())


class RunLog(unittest.TestCase):
    PLAN = "PARAEND-PLAN.md"                  # any file will do; the run files of these checks go to a spare folder

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        patch = mock.patch.object(runlog, "RUNS", Path(self.folder.name))
        patch.start()
        self.addCleanup(patch.stop)

    def only(self):
        (_, record), = runlog.run_files()
        return record

    def test_the_file_is_there_before_any_work(self):
        with runlog.start(kind="test", plan=self.PLAN, seed=1, real=True) as run:
            self.assertEqual(self.only()["state"], "started")
            run.result("README.md")
            run.counted_tests, run.reported_figures, run.verdicts = 1, 2, {"claim": "nothing"}
        record = self.only()
        self.assertEqual((record["state"], record["counted_tests"], record["verdicts"]), ("finished", 1, {"claim": "nothing"}))
        self.assertEqual(record["result_files"][0]["fingerprint"], runlog.fingerprint(ROOT / "README.md"))
        self.assertIn("src/loader.py", record["modules"])

    def test_a_crash_is_kept_and_blocks_a_second_run(self):
        with self.assertRaises(ZeroDivisionError):
            with runlog.start(kind="test", plan=self.PLAN, seed=1, real=True):
                1 / 0
        self.assertEqual((self.only()["state"], self.only()["error"]), ("crashed", "ZeroDivisionError"))
        with self.assertRaises(runlog.AlreadyRun):
            runlog.start(kind="test", plan=self.PLAN, seed=1, real=True)
        with runlog.start(kind="test", plan=self.PLAN, seed=1, real=False):      # a proof on made-up books may go on
            pass

    def test_a_killed_program_stays_started_and_blocks(self):
        code = ("import os,sys;from pathlib import Path;sys.path.insert(0,sys.argv[1]);import runlog;"
                "runlog.RUNS=Path(sys.argv[2]);runlog.start(kind='test',plan=sys.argv[3],seed=1,real=True);os._exit(9)")
        done = subprocess.run([sys.executable, "-I", "-c", code, str(ROOT / "src"), self.folder.name, self.PLAN])
        self.assertEqual((done.returncode, self.only()["state"]), (9, "started"))
        with self.assertRaises(runlog.AlreadyRun):
            runlog.start(kind="test", plan=self.PLAN, seed=1, real=True)
        text = json.dumps(self.only())                                 # the command line held two machine paths
        self.assertIsNone(re.search(r"[A-Za-z]:[\\/]", text))
        self.assertNotIn(os.path.basename(os.path.expanduser("~")).lower(), text.lower())


class Files(unittest.TestCase):
    def test_no_machine_path_or_user_name_in_what_was_made(self):
        user = os.path.basename(os.path.expanduser("~")).lower()
        files = [*(ROOT / "runs").glob("*"), *(MODEL / "cards").glob("*"), *MODEL.glob("*.tsv"), MODEL / "manifest.json",
                 MODEL / "TABLES.md", ROOT / "logs/reads.log", ROOT / "tests/one_door_old.txt", Path(__file__),
                 *(ROOT / f"src/{n}.py" for n in ("book", "runlog", "model_build", "cards", "loader"))]
        for path in files:
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"\b[A-Za-z]:[\\/](?!/)\w", text), path.name)
            self.assertNotIn(user, text.lower(), path.name)

    def test_every_run_file_is_well_formed(self):
        for path, record in runlog.run_files():
            self.assertEqual(path.stem, record["run"])
            self.assertIn(record["state"], ("started", "finished", "crashed"))
            self.assertIn(record["kind"], runlog.KINDS)


if __name__ == "__main__":
    unittest.main()
