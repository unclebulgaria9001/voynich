"""One door to the text: only src/loader.py and src/book.py may reach a file that holds it.

    python -I -m pytest tests/test_one_door.py

Searches every script of the repository, in every folder, for five things:
1. the path of a typed copy, the outside word-position map, a word list or an outside whole-book copy
2. a use of the old loader itself (its load, parse or parse_text, or its ready-made paths ZL and IT), also when it is
   taken from another of our scripts that has it
3. a use of the inside of the door (names of book.py that start with an underscore)
4. a change to where the records are kept (runlog.RUNS, runlog.LOG and the like)
5. a use of the loader by its name in a string, which would hide it from point 2

A script that does one of these must be on the list of old, retired scripts, tests/one_door_old.txt. Do not add a new
script to that list: move it to the door. Downloaded code is listed by its folder inside data/outside.

What it cannot see: a path or a name put together from pieces, a script kept outside this repository, a change made to
a script that is already on the list, a new script that calls a function of an old one that loads the book for it,
and a person opening a file.
"""
import ast
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD = Path(__file__).resolve().parent / "one_door_old.txt"
REASON = "old, already run; must move to the door before any new use"
NAMED_ONLY = "only names the path in a note; never opens the file"
OUTSIDE = "outside code kept as downloaded; we do not run it"
DOOR = {"src/loader.py", "src/book.py", "src/runlog.py", "tests/test_one_door.py", "tests/test_model.py"}
SCRIPTS = {".py", ".pyw", ".pyx", ".ipynb", ".sh", ".bash", ".ps1", ".psm1", ".bat", ".cmd", ".js", ".mjs", ".cjs", ".jsx",
           ".ts", ".tsx", ".java", ".kt", ".rs", ".go", ".c", ".cc", ".cpp", ".h", ".cs", ".r", ".jl", ".pl", ".rb", ".lua",
           ".php", ".sql", ".awk", ".swift", ".scala", ".m", ".mk"}
SKIP = {".git", "__pycache__", ".pytest_cache"}          # holds no scripts of anybody
LOCKS = {".cargo-lock", ".cargo-build-lock", ".cargo-artifact-lock"}          # empty files the Rust builder holds shut while it works

PATHS = {
    "typed copy": r"ZL3b-n|IT2a-n|data[/\\]+transliteration|[\"']transliteration[\"']|\b(?:ZL|IT)\s*\.\s*(?:read_|open)|open\(\s*(?:loader\.)?(?:ZL|IT)\b",
    "outside word-position map": r"voynich-gaps|\b(?:words|letters)\.tsv",
    "word list": r"data[/\\]+words|[\"']data[\"']\s*/\s*[\"']words[\"']|word_index\.csv|word_by_page\.csv|page_profiles\.txt",
    "outside whole-book copy": r"karolrybak|voynichese[/\\\"']|(?:RF1b|GC2a|LSI|FSG)[-_\w]*\.txt",
    "inside of the door": r"\bbook\s*\.\s*_\w|from\s+book\s+import[^\n]*\b_\w|getattr\(\s*book\b",
    "moves the records": r"\brunlog\s*\.\s*(?:RUNS|LOG|OLD_RUNS|_current)\s*=[^=]|setattr\(\s*runlog\b",
    "old loader by name": r"(?:import_module|__import__|run_path|spec_from_file_location)\([^\n]*loader|exec\([^\n]*loader\.py",
}
OLD_LOADER = {"load", "parse", "parse_text", "parse_extra", "ZL", "IT"}


def scripts(root):
    """(name, text) of every script: by its ending, or by a first line that starts with #!."""
    for path in sorted(root.rglob("*")):
        inside = path.relative_to(root)
        if SKIP & set(inside.parts) or path.name in LOCKS or not path.is_file():
            continue
        if path.suffix.lower() not in SCRIPTS:
            if path.suffix:
                continue
            with path.open("rb") as f:
                if f.read(2) != b"#!":
                    continue
        yield inside.as_posix(), path.read_text(encoding="utf-8", errors="replace")


def python_facts(text):
    """What a Python file imports and which names it takes from other modules: (imports, taken, used)."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return None
    imports, taken, used = {}, [], set()       # {name here: module}, [(module, name there, name here)], {(name, attribute)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                imports[a.asname or a.name.split(".")[0]] = a.name.split(".")[-1]
        elif isinstance(node, ast.ImportFrom) and node.module:
            for a in node.names:
                taken.append((node.module.split(".")[-1], a.name, a.asname or a.name))
                imports.setdefault(a.asname or a.name, a.name)       # from src import loader
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            used.add((node.value.id, node.attr))
    return imports, taken, used


def users_of_the_loader(texts):
    """Scripts that use the old loader themselves, or get it from another script that has it."""
    facts = {name: python_facts(text) for name, text in texts.items() if name.endswith((".py", ".pyw"))}
    has = {"loader": set(OLD_LOADER)}            # module: the names in it that are the old loader
    found = set()
    while True:
        before = (len(found), sum(map(len, has.values())))
        for name, f in facts.items():
            if f is None:                        # not readable as Python 3: judge by the text
                if re.search(r"\bloader\b", texts[name]) and re.search(r"\bload\(|\bparse\(|\bZL\b|\bIT\b", texts[name]):
                    found.add(name)
                continue
            imports, taken, used = f
            mine = has.setdefault(Path(name).stem, set()) if name != "src/book.py" else set()
            for module, there, here in taken:
                if there == "*" and has.get(module):
                    found.add(name)
                    mine |= has[module]
                elif there in has.get(module, ()):
                    found.add(name)
                    mine.add(here)
            if any(attribute in has.get(imports.get(owner), ()) for owner, attribute in used):
                found.add(name)
        if before == (len(found), sum(map(len, has.values()))):
            return found


def round_the_door(root):
    """{script: what it does} for every script that goes round the door."""
    texts = dict(scripts(root))
    found = {}
    for name, text in texts.items():
        hits = [what for what, pattern in PATHS.items() if re.search(pattern, text)]
        if hits:
            found[name] = hits
    for name in users_of_the_loader(texts):
        found.setdefault(name, []).append("old loader")
    return {name: found[name] for name in sorted(found) if name not in DOOR}


def old_scripts():
    rows = [l.split("\t") for l in OLD.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
    assert all(len(r) == 2 and r[1] in (REASON, NAMED_ONLY, OUTSIDE) for r in rows), "each line: script, tab, a known reason"
    assert all((r[1] == OUTSIDE) == bool(re.fullmatch(r"data/outside/[^/]+/", r[0])) for r in rows)
    return {r[0] for r in rows}


def listed(name, old):
    return name in old or "/".join(name.split("/")[:3]) + "/" in old


class OneDoor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.found = round_the_door(ROOT)

    def test_no_new_script_goes_round_the_door(self):
        new = {k: v for k, v in self.found.items() if not listed(k, old_scripts())}
        self.assertEqual(new, {}, "these scripts must read through src/book.py")

    def test_no_script_is_listed_without_need(self):
        there = {s for s in old_scripts() if (ROOT / s).exists()}      # a copy without the outside folder is fine
        used = {s for s in there if s in self.found or s.endswith("/") and any(f.startswith(s) for f in self.found)}
        self.assertEqual(there - used, set(), "take these off tests/one_door_old.txt")

    def test_the_search_sees_every_way_round(self):
        bad = {"a.py": 'p = "data/transliteration/ZL3b-n.txt"', "b.py": "x = ZL.read_text()",
               "c.py": 'open("../voynich-gaps/open/x")', "d.py": 'open("data/words/word_index.csv")',
               "media/e.py": 'open("data/outside/karolrybak_voynichese/a")', "f.py": "from loader import (ROOT,\n  load)\nload()",
               "g.py": "import loader as l\nl.load()", "raw/h.py": "from g2 import again\nagain()",
               "g2.py": "from loader import load as again", "i.py": "from loader import *", "j.py": "import book\nbook._fetch()",
               "k.py": "import runlog\nrunlog.RUNS = 1", "l.py": "import importlib\nimportlib.import_module('loader').load()",
               "m.py": "import g2\ng2.again()", "run": "#!/bin/sh\ncat data/words/x", "n.kt": 'File("words.tsv")'}
        good = {"ok1.py": "import book\nbook.read()", "ok2.py": "from loader import ROOT, glyphs\nimport json\njson.load(1)",
                "ok3.py": "from any_loader import load\nload()", "any_loader.py": "def load(): pass"}
        with tempfile.TemporaryDirectory() as folder:
            for name, text in {**bad, **good}.items():
                path = Path(folder, name)
                path.parent.mkdir(exist_ok=True)
                path.write_text(text, encoding="utf-8")
            self.assertEqual(set(round_the_door(Path(folder))), set(bad))


if __name__ == "__main__":
    unittest.main()
