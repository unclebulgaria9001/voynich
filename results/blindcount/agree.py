"""How often do the two blind plant-page counters agree?

Reads the four plant-page count files in this folder (counter_one_part_1/2.json, counter_two_part_1/2.json) and,
for each of the 15 counts in RULES.md, works out on the pages both counted:
  - exact: the share of pages where the two numbers are the same;
  - within one: the share where they differ by at most 1.

Pages are matched by name. The fold-out photograph (94v with 95r) was split into three panels by both counters,
but they named the panels differently, so those three are matched by panel order (left, middle, right).

It also totals the third counter's recipe-page count (counter_three_recipe.json) and sets it beside the two earlier
recipe counters (counter_one.json, counter_two.json) on the four pages named in RELAY-NOTES.md lead 42.

Run:  python -I results/blindcount/agree.py      (writes results/blindcount/agree.json)
No randomness; reads photographs' counts only, never the typed text.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

COUNTS = ["plants", "leaves", "leaflets_typical", "lobes_typical", "flowers", "petals_typical", "fruits", "stems",
          "branch_points", "root_parts", "root_tips", "colours", "text_blocks", "text_lines", "other_things"]


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def key(rec, panel_no):
    page = rec["page"]
    if page.startswith("94v_and_95r"):
        return "94v_and_95r panel %d" % panel_no
    return page


def keyed(records):
    out, panel = {}, 0
    for r in records:
        if r["page"].startswith("94v_and_95r"):
            panel += 1
        k = key(r, panel)
        if k in out:
            raise SystemExit("page named twice: " + k)
        out[k] = r
    return out


def plant_agreement():
    one = keyed(load("counter_one_part_1.json") + load("counter_one_part_2.json"))
    two = keyed(load("counter_two_part_1.json") + load("counter_two_part_2.json"))
    both = [k for k in one if k in two]
    only = sorted(set(one) ^ set(two))
    rows = []
    for c in COUNTS:
        pairs = [(one[k]["counts"].get(c), two[k]["counts"].get(c)) for k in both]
        pairs = [(a, b) for a, b in pairs if a is not None and b is not None]
        n = len(pairs)
        exact = sum(1 for a, b in pairs if a == b)
        near = sum(1 for a, b in pairs if abs(a - b) <= 1)
        rows.append({"count": c, "pages": n, "exact": exact, "within_one": near,
                     "exact_share": round(exact / n, 3), "within_one_share": round(near / n, 3)})
    return {"pages_counter_one": len(one), "pages_counter_two": len(two), "pages_both": len(both),
            "pages_only_one_side": only, "table": rows}


def recipe_three():
    d = load("counter_three_recipe.json")
    tot = {"page_parts": len(d), "rows": 0, "drawings": 0, "short_writings": 0, "drawings_with_clear_own_writing": 0,
           "rows_one_to_one": 0, "jars": 0}
    per = []
    for p in d:
        dr = [r["drawings"] for r in p["rows"]]
        wr = [r["short_writings"] for r in p["rows"]]
        clear = sum(1 for r in p["rows"] for x in r["drawing_detail"] if str(x.get("clarity", "")).startswith("clear"))
        o2o = sum(1 for r in p["rows"] if str(r.get("one_to_one", "")).lower().startswith("yes"))
        jars = sum(r["jar"]["count"] for r in p["rows"] if isinstance(r.get("jar"), dict))
        tot["rows"] += len(dr)
        tot["drawings"] += sum(dr)
        tot["short_writings"] += sum(wr)
        tot["drawings_with_clear_own_writing"] += clear
        tot["rows_one_to_one"] += o2o
        tot["jars"] += jars
        per.append({"page": p["page"], "drawings_by_row": dr, "writings_by_row": wr, "clear": clear,
                    "rows_one_to_one": o2o})
    return tot, per


def earlier(name):
    d = load(name)
    out = []
    for ph in d["photographs"]:
        for pa in ph["panels"]:
            rows = pa.get("rows", [])
            out.append({"file": ph["file"], "panel": pa.get("folio_guess"),
                        "drawings_by_row": [r.get("n_drawings") for r in rows],
                        "with_word_by_row": [sum(1 for x in r.get("drawings", [])
                                                 if str(x.get("word_beside", "")).startswith("yes")) for r in rows]})
    return out


def main():
    plants = plant_agreement()
    tot, per = recipe_three()
    res = {"plant_pages": plants, "recipe_counter_three_totals": tot, "recipe_counter_three_pages": per,
           "recipe_counter_one_panels": earlier("counter_one.json"),
           "recipe_counter_two_panels": earlier("counter_two.json")}
    (HERE / "agree.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    print("pages both counted:", plants["pages_both"])
    print("%-18s %6s %8s %11s" % ("count", "pages", "exact", "within one"))
    for r in plants["table"]:
        print("%-18s %6d %8.2f %11.2f" % (r["count"], r["pages"], r["exact_share"], r["within_one_share"]))
    print("counter three recipe totals:", tot)


if __name__ == "__main__":
    main()
