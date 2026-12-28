"""ENDSHAPE: the one measurement on the manuscript. NOT RUN. It refuses to run without a published plan.

    python -I src/endshape_ms.py --run-once

It refuses unless:
  1. ENDSHAPE-PLAN.md (the published plan, not the .draft) is in the project root and holds the line
     "Status: published";
  2. the flag --run-once is given;
  3. the run-once flag file results/endshape/RUN-ONCE.flag does not exist. It is written BEFORE anything is read,
     so a crash still counts as the one run.
The manuscript is read only through src/loader.py load(which="all", reason=...), as src/paraend_ms.py does.
Nothing is printed but the verdict; no words are kept, only widths in signs.

What it measures (exactly as ENDSHAPE-PLAN.md says; the plan is the authority):
  Main typed copy (Zandbergen-Landini), every page, paragraphs cut as in PARAEND (paragraph lines with words,
  split after each line with the paragraph-end mark; 2+ lines help make the page norm, 3+ lines are measured).
  The deciding number is P (src/endshape_core.py): the rank correlation between how tightly a paragraph's lines
  are packed (against the page's other paragraphs) and how full its last line is, minus the same correlation in
  1,000 free pours of the manuscript's own non-final words into the same paragraphs.
  Reported only: G, G1, G3, L, the shares, and the same on the second typed copy (Takahashi).
The rule uses the marks in results/endshape/proof.json, fixed on made-up books before the run.
"""
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import IT, ROOT, ZL, load  # noqa: E402
from paraend_core import vwidth  # noqa: E402
from endshape_core import measures  # noqa: E402

PLAN = ROOT / "ENDSHAPE-PLAN.md"
OUT = ROOT / "results" / "endshape"
FLAG = OUT / "RUN-ONCE.flag"
RESULT = OUT / "ms_result.json"
REASON = "ENDSHAPE plan run"
REPS = 1000
SEED = 20261228


def refuse_unless_allowed():
    if "--run-once" not in sys.argv:
        raise SystemExit("Refused: give --run-once. This measurement is made once, from the published plan.")
    if not PLAN.exists() or "Status: published" not in PLAN.read_text(encoding="utf-8"):
        raise SystemExit("Refused: ENDSHAPE-PLAN.md is not published (only the draft exists).")
    if FLAG.exists() or RESULT.exists():
        raise SystemExit("Refused: the measurement has already been made (results/endshape/RUN-ONCE.flag).")
    if not (OUT / "proof.json").exists():
        raise SystemExit("Refused: results/endshape/proof.json (the marks) is missing.")
    OUT.mkdir(parents=True, exist_ok=True)
    FLAG.write_text(f"started {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}\n",
                    encoding="utf-8")


def book_of(path):
    """Pages -> paragraphs -> lines -> word widths in signs. Only widths are kept."""
    pages = load(path=path, which="all", reason=REASON)
    book = []
    for p in pages:
        paras, cur = [], []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            cur.append([vwidth(w) for w in l.words])
            if l.ends_paragraph:
                if len(cur) >= 2:
                    paras.append(cur)
                cur = []
        if paras:
            book.append(paras)
    return book


def verdict(m, marks):
    """The rule of ENDSHAPE-PLAN.md, in order."""
    if not m["share_one"] < 0.5 * m["exp_share_one"]:
        return "nothing"          # the habit to be explained is not there in this cut
    if m["P"] > marks["P_lead"]:
        return "lead"             # a sign of repacking: points to a fixed text (counts against "shaped")
    if m["P"] < marks["P_nothing"]:
        return "nothing"          # no sign of repacking (does not by itself show the text was shaped)
    return "cannot tell"


def main():
    refuse_unless_allowed()
    marks = json.loads((OUT / "proof.json").read_text(encoding="utf-8"))["marks"]
    res = {"marks": marks, "free_pours": REPS}
    for name, path in (("main typed copy (ZL)", ZL), ("second typed copy (IT2a), reported only", IT)):
        res[name] = measures(book_of(path), reps=REPS, seed=SEED)
    m = res["main typed copy (ZL)"]
    v = verdict(m, marks)
    res["verdict"] = v
    res["direction"] = "fixed text, ending moved by repacking lines" if v == "lead" else None
    RESULT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    with FLAG.open("a", encoding="utf-8") as f:
        f.write(f"finished {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}\n")
    print(v)


if __name__ == "__main__":
    main()
