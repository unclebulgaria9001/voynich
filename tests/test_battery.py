"""The battery's rules, checked without reading any book: python -m pytest -q tests/test_battery.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import battery  # noqa: E402


def test_a_habit_is_the_same_only_inside_its_gap(monkeypatch):
    name, (want, _where, gap, _kind) = next((k, v) for k, v in battery.h4.TARGETS.items() if v[3] != "page shape")
    for value, same in ((want, True), (want + gap, True), (want + gap * 1.01 + 1e-9, False), (None, None)):
        monkeypatch.setattr(battery.h4, "habits", lambda book, v=value: {name: v})
        row = next(r for r in battery.habits({}, []) if r["test"] == name)
        assert row["the same"] is same


def test_a_habit_that_was_not_measured_is_not_counted(monkeypatch):
    monkeypatch.setattr(battery.h4, "habits", lambda book: {})
    assert all(r["the same"] is None for r in battery.habits({}, []))


def test_a_verdict_is_the_same_only_on_the_manuscripts_side_of_the_mark(monkeypatch):
    import round50_paths as paths
    marks, theirs = battery.record("results/round50/marks.json"), battery.record("results/round50/result.json")["paths"]
    for over in (True, False):
        monkeypatch.setattr(paths, "measures", lambda pages, o=over: {m: x["mark"] + (1 if o else -1) for m, x in marks.items()})
        for r in battery.round50({}, []):
            m = r["test"].split(", ", 1)[1]
            assert r["the same"] is ((theirs[m] == "lead") == over)


def test_a_family_that_fails_is_said_not_hidden(monkeypatch, tmp_path):
    book = tmp_path / "b.json"
    book.write_text('{"lines": []}', encoding="utf-8")
    monkeypatch.setitem(battery.FAMILIES, "habits", lambda b, p: 1 / 0)
    rep = battery.run(book, only={"habits"})
    assert "habits" in rep["could not run"] and rep["counted"] == 0


def test_the_battery_never_opens_the_door():
    text = (Path(battery.__file__)).read_text(encoding="utf-8")
    assert "import book" not in text and "loader" not in text
