"""One door to the text: only src/loader.py and src/book.py may name a file that holds it.

    python -I -m pytest tests/test_one_door.py

Searches every script of the repository for the paths of the typed copies, the outside word-position map, data/words
and the outside whole-book copies. A script that names one must be on the list of old, retired scripts,
tests/one_door_old.txt. Do not add a new script to that list: move it to the door.

What it does not catch: a path put together from pieces, or a script that calls loader.load itself. Most scripts
older than the door do that. Such a read leaves no line in logs/reads.log.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD = Path(__file__).resolve().parent / "one_door_old.txt"
REASON = "old, already run; must move to the door before any new use"
NAMED_ONLY = "only names the path in a note; never opens the file"
DOOR = {"src/loader.py", "src/book.py", "tests/test_one_door.py"}
SCRIPTS = {".py", ".sh", ".ps1", ".bat", ".js", ".ts", ".rs", ".r", ".ipynb"}
SKIP = {".git", "__pycache__", ".pytest_cache", "outside", "raw", "node_modules", "media"}     # not our scripts

PATHS = {
    "typed copy": r"ZL3b-n|IT2a-n|data[/\\]+transliteration|[\"']transliteration[\"']|\b(?:ZL|IT)\s*\.\s*(?:read_|open)|open\(\s*(?:loader\.)?(?:ZL|IT)\b",
    "outside word-position map": r"voynich-gaps|\b(?:words|letters)\.tsv",
    "word lists": r"data[/\\]+words|[\"']data[\"']\s*/\s*[\"']words[\"']|word_index\.csv|word_by_page\.csv|page_profiles\.txt",
    "outside whole-book copy": r"karolrybak|voynichese[/\\\"']|(?:RF1b|GC2a|LSI|FSG)[-_\w]*\.txt",
}


def scripts(root):
    for path in sorted(root.rglob("*")):
        inside = path.relative_to(root)
        if path.suffix.lower() in SCRIPTS and not SKIP & set(inside.parts) and path.is_file():
            yield inside.as_posix(), path.read_text(encoding="utf-8", errors="replace")


def round_the_door(root):
    """{script: what it names} for every script that names a text file and is not the door."""
    found = {}
    for name, text in scripts(root):
        hits = [what for what, pattern in PATHS.items() if re.search(pattern, text)]
        if hits and name not in DOOR:
            found[name] = hits
    return found


def old_scripts():
    rows = [l.split("\t") for l in OLD.read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
    assert all(len(r) == 2 and r[1] in (REASON, NAMED_ONLY) for r in rows), "each line: script, tab, one of the two reasons"
    return {r[0] for r in rows}


class OneDoor(unittest.TestCase):
    def test_no_new_script_goes_round_the_door(self):
        new = {k: v for k, v in round_the_door(ROOT).items() if k not in old_scripts()}
        self.assertEqual(new, {}, "these scripts must read through src/book.py")

    def test_no_old_script_is_listed_without_need(self):
        self.assertEqual(old_scripts() - set(round_the_door(ROOT)), set(), "take these off tests/one_door_old.txt")

    def test_the_search_sees_a_script_that_goes_round(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            for n, line in enumerate(('p = "data/transliteration/ZL3b-n.txt"', "x = ZL.read_text()",
                                      'open("../voynich-gaps/open/x")', 'open("data/words/word_index.csv")',
                                      'open("data/outside/karolrybak_voynichese/a")')):
                Path(folder, f"bad{n}.py").write_text(line, encoding="utf-8")
            Path(folder, "good.py").write_text("import book", encoding="utf-8")
            self.assertEqual(set(round_the_door(Path(folder))), {f"bad{n}.py" for n in range(5)})


if __name__ == "__main__":
    unittest.main()
