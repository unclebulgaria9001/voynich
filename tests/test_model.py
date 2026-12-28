"""Self-checks of the first layer of the model, the door and the run record.

    python -I -m pytest tests/test_model.py

These read the whole book through the door (kind "self-check", in a recorded run, logged) to compare totals and to prove that no word of the
book is in any table or card. They need the outside word-position map and the photographs, so they only run on the
machine that has them. Nothing they read is printed.
"""
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import warnings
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


_run = None


def setUpModule():
    """Every read of these checks happens in one recorded run of kind "self-check"."""
    global _run
    _run = runlog.start(kind="self-check", reason=WHY, seed=None)


def tearDownModule():
    _run.__exit__(None, None, None)


def door(**how):
    ask = dict(purpose="self-check", why=WHY, pages="all", copy="ZL3b", line_kinds="all", loose_text=True, spaces="split", give="words")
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
                for spaces in ("split", "join"):
                    got = door(pages=which, loose_text=loose, spaces=spaces)
                    places = door(pages=which, loose_text=loose, spaces=spaces, give="places")
                    self.assertEqual((sorted(keep), [l["line"] for l in mine]),
                                     (sorted(p.name for p in got), [f"{l.page}.{l.number}" for p in got for l in p.lines]))
                    self.assertEqual([l.count for p in places for l in p.lines], [len(l.words) for p in got for l in p.lines],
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

    def test_no_table_of_layout_counts(self):
        self.assertFalse({"pieces", "words_if_joined", "words", "width"} & set(m.TABLES["lines"]) | {"words"} & set(m.TABLES["blocks"]))

    def test_no_typed_word_is_in_the_written_tables(self):
        found = {}
        for path in sorted(MODEL.glob("*.csv")):
            with path.open(encoding="utf-8", newline="") as f:
                for row in csv.reader(f):
                    if any("<word>" in book.mask(cell) for cell in row):
                        found.setdefault(path.name, []).append(row[0])
        self.assertEqual(found, {}, "rows (by their first column) that hold a typed word or sign")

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
        pieces = {l.name: l.count for p in door(give="places") for l in p.lines}
        for r in self.t["ink"]:
            self.assertTrue(not r["photo"] or r["photo"] in photos)
            self.assertIn(r["word"].rsplit(".", 1)[0], self.lines)
            last = int(re.split(r"\.w|-", r["word"])[-1])
            self.assertLessEqual(last, pieces[r["word"].rsplit(".", 1)[0]])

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
            m.build(a, "self-check")
            cards.make(a, a / "cards")
            first = {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()}
            m.build(a, "self-check")
            cards.make(a, a / "cards")
            self.assertEqual(first, {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()})
            for name in m.TABLES:
                self.assertEqual(first[Path(f"{name}.tsv")], (MODEL / f"{name}.tsv").read_bytes(), f"{name} is out of date")

    def test_a_lost_name_stops_the_build(self):
        with tempfile.TemporaryDirectory() as a:
            text = (MODEL / "sheets.tsv").read_text(encoding="utf-8")
            (Path(a) / "sheets.tsv").write_text(text + text.split("\n")[1].replace("q01s1", "q99s1") + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "are gone"):
                m.build(Path(a), "self-check")

    def test_cards(self):
        files = {p.stem for p in (MODEL / "cards").glob("*.md")}
        self.assertEqual(files, set(self.pages) | {"INDEX"})
        for page in self.pages:
            text = (MODEL / "cards" / f"{page}.md").read_text(encoding="utf-8")
            self.assertLessEqual(len(text.splitlines()), 62)            # 60 and the two fence lines
            self.assertIn("no frozen list yet", text)


class Door(unittest.TestCase):
    ASK = dict(purpose="self-check", why="self-check of the door, nothing is reported", pages=["f1r"], copy="ZL3b",
               line_kinds=["P*"], loose_text=False, spaces="split", give="places")

    def in_run(self, **record):
        """Pretend the open run is of another kind, to see what the door refuses. Nothing here is ever allowed to read."""
        run = mock.Mock(spare=False, record={"kind": "test", "plan": None, "real": False, "reads": None, **record})
        run.name = "never used"
        return mock.patch.object(runlog, "_current", run)

    def test_nothing_has_a_default(self):
        before = len(runlog._log_lines())
        for left_out in self.ASK:
            with self.assertRaises(TypeError):
                book.read(**{k: v for k, v in self.ASK.items() if k != left_out})
        self.assertEqual(len(runlog._log_lines()), before)

    def test_every_read_is_in_the_real_log_under_this_file_and_run(self):
        before = len(runlog._log_lines())
        words = {w for p in book.read(**{**self.ASK, "give": "words"}) for l in p.lines for w in l.words if len(w) > 2}
        shape = repr(book.read(**self.ASK))
        self.assertFalse([1 for w in words if re.search(rf"['\"]{re.escape(w)}['\"]", shape)])
        rows = [l.split("\t") for l in runlog._log_lines()[before:]]
        self.assertEqual([(r[1], r[2], r[5]) for r in rows], [(_run.name, "tests/test_model.py", "self-check")] * 2)
        self.assertTrue(all(r[0].endswith("+00:00") and len(r) == len(runlog.LOG_COLUMNS) for r in rows))

    def test_the_loaders_own_log_is_in_world_time(self):
        door(give="places")
        last = loader.ACCESS_LOG.read_text(encoding="utf-8").splitlines()[-1]
        self.assertRegex(last, r"^\S+\+00:00\t")

    def test_wrong_calls_are_refused(self):
        for wrong in ({"why": "short"}, {"purpose": "look"}, {"pages": "every"}, {"pages": []}, {"copy": "ZL"},
                      {"line_kinds": "P"}, {"line_kinds": ["Lx"]}, {"loose_text": 1}, {"spaces": "both"}, {"give": "all"}):
            with self.assertRaises(ValueError, msg=str(wrong)):
                book.read(**{**self.ASK, **wrong})

    def test_a_read_needs_an_open_run_of_its_own_kind(self):
        for purpose in ("exploration", "build", "card"):
            with self.assertRaisesRegex(PermissionError, "open a run"):
                book.read(**{**self.ASK, "purpose": purpose})
        with mock.patch.object(runlog, "_current", None), self.assertRaisesRegex(PermissionError, "open a run"):
            book.read(**self.ASK)

    def test_a_proof_on_made_up_books_gets_nothing(self):
        plan = "PARAEND-PLAN.md"
        settings = {k: v for k, v in self.ASK.items() if k not in ("purpose", "why")}
        with self.in_run(plan=plan, real=False, reads=settings), self.assertRaisesRegex(PermissionError, "real=False"):
            book.read(**{**self.ASK, "purpose": "test", "why": plan})
        with self.in_run(plan=plan, real=False), self.assertRaisesRegex(PermissionError, "open a run"):
            book.read(**{**self.ASK, "purpose": "exploration"})          # nor by calling it something else

    def test_a_plan_has_one_set_of_settings(self):
        plan = "PARAEND-PLAN.md"
        settings = {k: v for k, v in self.ASK.items() if k not in ("purpose", "why")}
        with self.in_run(plan=plan, real=True, reads=settings):
            for other in ({"spaces": "join"}, {"copy": "IT2a"}, {"line_kinds": "all"}, {"give": "words"}, {"pages": "all"}):
                with self.assertRaisesRegex(PermissionError, "read settings"):
                    book.read(**{**self.ASK, "purpose": "test", "why": plan, **other})
            with self.assertRaisesRegex(PermissionError, "another plan"):
                book.read(**{**self.ASK, "purpose": "test", "why": "HELDBACK-PLAN.md"})

    def test_words_go_only_to_the_scripts_that_may_have_them(self):
        for purpose in ("build", "card"):
            with self.in_run(kind=purpose), self.assertRaisesRegex(PermissionError, "only to"):
                book.read(**{**self.ASK, "purpose": purpose, "give": "words"})

    def test_a_lookup_gives_only_lines_the_plan_lists(self):
        plan = "Lines to fetch: `f1r.12`, f2v.3 and f3r.4-6."
        self.assertEqual(book.check_rows(["f1r.12", "f2v.3"], plan), {"f1r.12", "f2v.3"})
        for not_there in ("f1r.1", "f2v.33", "f3r.4", "f3r.5"):
            with self.assertRaisesRegex(PermissionError, "does not list"):
                book.check_rows([not_there], plan)
        for not_a_line in ("all", [], ["f1r"]):
            with self.assertRaises(ValueError):
                book.check_rows(not_a_line, plan)

    def test_a_script_outside_the_repository_gets_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            script = Path(folder, "sneak.py")
            script.write_text("import sys; sys.path.insert(0, sys.argv[1]); import book, runlog; from pathlib import Path\n"
                              "runlog._current = runlog.Run(runlog.RUNS / 'x.json', {'run': 'x', 'kind': 'exploration'})\n"
                              "book.read(purpose='exploration', why='a script from somewhere else', pages=['f1r'], copy='ZL3b',"
                              " line_kinds='all', loose_text=False, spaces='split', give='places')", encoding="utf-8")
            done = subprocess.run([sys.executable, "-I", str(script), str(ROOT / "src")], capture_output=True, text=True)
        self.assertIn("only a script that is a file in this repository", done.stderr)


class Masks(unittest.TestCase):
    def test_a_typed_word_never_reaches_a_record(self):
        word = max((w for p in door(pages=["f1r"]) for l in p.lines for w in l.words if w.isalpha()), key=len)
        for text in (word, word.capitalize(), word.upper(), f"--word={word}", f"{word}_count", f"a {word}."):
            self.assertNotIn(word, book.mask(text).lower())
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(runlog, "_current", None), \
                mock.patch.object(sys, "argv", ["x", "--find", word]):
            with runlog.start(kind="exploration", reason=f"counting the word {word} here", seed=None, _folder=folder) as run:
                run.verdicts = {f"is {word} common": f"{word}: yes"}
                started = run.path.read_text(encoding="utf-8")
            both = started + run.path.read_text(encoding="utf-8")
        self.assertTrue(word not in both.lower(), "a typed word is in the run record")
        self.assertIn("<word>", both)

    def test_plain_text_is_left_alone(self):
        text = "the last line of each paragraph, page f85r2, sheet q13s2, codes LM and NM.CC: lead"
        self.assertEqual(book.mask(text), text)


class RunLog(unittest.TestCase):
    """The run files of these checks go to a spare folder, where a run can read nothing. The plan is a made-up one."""
    TEXT = ("# A made-up plan\n\nStatus: published\nPlan id: made-up-only\n\n" +
            " ".join(f"step {n} of the plan says that number {n * 7} is counted and then compared" for n in range(60)))

    def setUp(self):
        for thing in (tempfile.TemporaryDirectory(), tempfile.TemporaryDirectory(dir=ROOT / "tests")):
            self.addCleanup(thing.cleanup)
            self.folder, self.plans = getattr(self, "plans", None), Path(thing.name)
        patch = mock.patch.object(runlog, "_current", None)
        patch.start()
        self.addCleanup(patch.stop)
        self.plan = self.make("MADE-UP-PLAN.md", self.TEXT)

    def make(self, name, text):
        (self.plans / name).write_text(text, encoding="utf-8")
        return runlog.relative(self.plans / name)

    def begin(self, plan=None, **how):
        ask = dict(kind="test", plan=plan or self.plan, seed=1, real=True, reads={"pages": "all"}, _folder=self.folder)
        return runlog.start(**{**ask, **how})

    def only(self):
        (_, record), = runlog.run_files(self.folder)
        return record

    def test_the_file_is_there_before_any_work(self):
        with self.begin() as run:
            self.assertEqual(self.only()["state"], "started")
            run.result("tests/test_model.py")
            run.counted_tests, run.reported_figures, run.verdicts = 1, 2, {"claim": "nothing"}
        record = self.only()
        self.assertEqual((record["state"], record["counted_tests"], record["verdicts"]), ("finished", 1, {"claim": "nothing"}))
        self.assertEqual(record["result_files"][0]["fingerprint"], runlog.fingerprint(ROOT / "tests/test_model.py"))
        self.assertEqual(record["script"], "tests/test_model.py")
        self.assertIn("src/loader.py", record["modules"])

    def test_a_crash_is_kept_and_blocks_a_second_run(self):
        with self.assertRaises(ZeroDivisionError):
            with self.begin():
                1 / 0
        self.assertEqual((self.only()["state"], self.only()["error"]), ("crashed", "ZeroDivisionError"))
        with self.assertRaises(runlog.AlreadyRun):
            self.begin()
        with self.begin(real=False):                                    # a proof on made-up books may go on
            pass

    def test_a_killed_program_stays_started_and_blocks(self):
        code = ("import os,sys;sys.path.insert(0,sys.argv[1]);import runlog;"
                "runlog.start(kind='test',plan=sys.argv[3],seed=1,real=True,reads={'pages':'all'},_folder=sys.argv[2]);os._exit(9)")
        done = subprocess.run([sys.executable, "-I", "-c", code, str(ROOT / "src"), str(self.folder), self.plan])
        self.assertEqual((done.returncode, self.only()["state"]), (9, "started"))
        with self.assertRaises(runlog.AlreadyRun):
            self.begin()
        text = json.dumps(self.only())                                 # the command line held two machine paths
        self.assertIsNone(re.search(r"[A-Za-z]:[\\/]", text))
        self.assertNotIn(os.path.basename(os.path.expanduser("~")).lower(), text.lower())

    def test_a_new_name_does_not_make_a_new_plan(self):
        with self.begin():
            pass
        other_id = self.TEXT.replace("made-up-only", "another-name")
        for name, text in (("COPY-PLAN.md", self.TEXT), ("SPACED-PLAN.md", self.TEXT.replace(" ", "  ").replace("step", "**Step**")),
                           ("SAME-ID-PLAN.md", self.TEXT[:80] + " all new words here")):
            with self.assertRaises(runlog.AlreadyRun, msg=name), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                self.begin(self.make(name, text))
        with self.assertWarnsRegex(UserWarning, "nearly the same text"):
            with self.begin(self.make("NEAR-PLAN.md", other_id)) as run:
                pass
        self.assertEqual(run.record["near_copies"][0][0], self.plan)

    def test_old_plans_are_blocked(self):
        old = json.loads(runlog.OLD_RUNS.read_text(encoding="utf-8"))
        here = [p["plan"] for p in old["plans"] if (ROOT / p["plan"]).is_file()]
        self.assertGreater(len(here), 20)
        for plan in here:
            with self.assertRaises(runlog.AlreadyRun, msg=plan), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                self.begin(plan)

    def test_a_plan_must_be_published_named_and_tied_to_its_settings(self):
        for text in (self.TEXT.replace("Status: published", "Status: draft"), self.TEXT.replace("Plan id: made-up-only", "")):
            with self.assertRaises(PermissionError):
                self.begin(self.make("POOR-PLAN.md", text))
        with self.assertRaises(ValueError):
            self.begin(reads=None)
        with self.begin(kind="lookup", real=False):
            pass
        with self.assertRaisesRegex(PermissionError, "tied to the read settings"):
            self.begin(kind="lookup", real=False, reads={"pages": "open"})

    def test_a_spare_run_can_read_nothing(self):
        with self.begin(kind="exploration", real=False, reads=None):
            with self.assertRaisesRegex(PermissionError, "open a run"):
                book.read(**{**Door.ASK, "purpose": "exploration"})

    def test_the_chain_shows_a_changed_or_missing_line(self):
        lines = runlog._log_lines()
        self.assertEqual(runlog.check_log(), [])
        at = next(n for n, l in enumerate(lines) if l.startswith(runlog.CHAIN_STARTS))
        for n in (3, at + 3, len(lines) - 2):
            self.assertTrue(runlog.chain_faults(lines[:n] + lines[n + 1:]), n)
            self.assertTrue(runlog.chain_faults(lines[:n] + [lines[n].replace("2026", "2025", 1)] + lines[n + 1:]), n)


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

    def test_no_typed_word_in_what_will_be_published(self):
        texts = [*(ROOT / "runs").glob("*.json"), runlog.LOG, MODEL / "manifest.json", MODEL / "TABLES.md"]
        for path in texts:
            text = path.read_text(encoding="utf-8")
            self.assertEqual(book.mask(text).count("<word>"), text.count("<word>"), path.name)

    def test_every_run_file_is_well_formed(self):
        for path, record in runlog.run_files():
            self.assertEqual(path.stem, record["run"])
            self.assertIn(record["state"], ("started", "finished", "crashed"))
            self.assertIn(record["kind"], runlog.KINDS)


if __name__ == "__main__":
    unittest.main()
