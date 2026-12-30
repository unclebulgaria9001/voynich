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


def test_held_back_plan_1_follows_holm_over_the_seven_claims(monkeypatch):
    import heldback_run as h1
    theirs = {t["claim"]: t["verdict"] for t in battery.record("results/heldback_results.json")["holm"]}
    bar = h1.ALPHA / len(h1.PRIMARY)                          # equal p everywhere: Holm gives 7 x p to all
    monkeypatch.setattr(h1, "LabelData", lambda pages: None)
    for p, floor, want in ((bar * 0.99, True, True), (bar * 1.01, True, False), (bar * 0.99, False, None)):
        monkeypatch.setattr(h1, "run_primary", lambda c, pg, cache=None, p=p, f=floor: {"p": p, "floor met": f, "direction right": True, "weak side": False})
        for r in battery.heldback({}, []):
            c = r["test"].split(",")[1].split(":")[0].strip()
            assert r["the same"] is (None if theirs[c] == "cannot tell" else want), (c, p, floor)


def test_held_back_plan_2_follows_its_holm_and_half_size_rule(monkeypatch):
    import heldback2_core as h2
    s = battery.record("results/heldback2_results.json")["settings"]
    bar = s["alpha"] / len(s["kept"])
    for p, half, floor, want in ((bar * 0.99, 2, True, True), (bar * 1.01, 0.4, True, False), (bar * 1.01, 0.6, True, False), (bar * 0.99, 2, False, None)):
        monkeypatch.setattr(h2, "run_all", lambda *a, p=p, h=half, f=floor, **k: {t: {"p": p, "effect": h * s["open size"][t], "floor met": f} for t in s["kept"]})
        rows = battery.heldback2({}, [])
        for r in rows:
            t = r["test"].rsplit(" ", 1)[1]
            assert r["the same"] is (want if t in s["kept"] else None)
            if t in s["kept"] and floor:
                assert r["this book"] == ("confirmed" if p < bar else "not confirmed" if half <= 0.5 else "cannot tell")


def test_round47_is_the_same_only_under_the_marks(monkeypatch):
    import round47_core as core
    import round47_run as r47
    marks = battery.record("results/round47/marks.json")
    theirs = battery.record("results/round47/result.json")["verdict"]
    monkeypatch.setattr(r47, "stream", lambda pages: None)
    for over, want in ((False, "nothing"), (True, "lead")):
        monkeypatch.setattr(core, "look", lambda s, rng, o=over: {k: marks["lead"].get(k, 0) + (0.01 if o else -0.01) for k in ("OVER", "ALL", "PAIR", "PAIR+", "TWO", "THREE")})
        r = battery.round47({}, [])[0]
        assert r["this book"] == want and r["the same"] is (want == theirs)


def test_round47_still_runs_after_round60_has_blocked_the_reading_modules(monkeypatch):
    import round47_core as core
    import round47_run as r47
    import round60_two_apart  # noqa: F401  (blocks later imports of the reading modules)
    monkeypatch.setattr(r47, "stream", lambda pages: None)
    monkeypatch.setattr(core, "look", lambda s, rng: {k: 0.0 for k in ("OVER", "ALL", "PAIR", "PAIR+", "TWO", "THREE")})
    assert battery.round47({}, [])[0]["this book"] == "nothing"


def test_the_new_families_refuse_changed_code(monkeypatch):
    monkeypatch.setattr(battery, "fingerprint", lambda rel: "not it")
    for f in (battery.heldback, battery.heldback2):
        try:
            f({}, [])
        except RuntimeError as e:
            assert "not the code" in str(e)
        else:
            raise AssertionError("ran on changed code")


def test_a_family_that_fails_is_said_not_hidden(monkeypatch, tmp_path):
    book = tmp_path / "b.json"
    book.write_text('{"lines": []}', encoding="utf-8")
    monkeypatch.setitem(battery.FAMILIES, "habits", lambda b, p: 1 / 0)
    rep = battery.run(book, only={"habits"})
    assert "habits" in rep["could not run"] and rep["counted"] == 0


def test_the_battery_never_opens_the_door():
    text = (Path(battery.__file__)).read_text(encoding="utf-8")
    assert "import book" not in text and "loader" not in text
