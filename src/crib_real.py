"""Plant-crib test on the manuscript: the plan fixed in CRIB-PLAN.md, run ONCE. New file; nothing old is touched.

    python -I src/crib_real.py                 # the whole plan in one process (see CRIB-PLAN.md for the time)
    python -I src/crib_real.py --part cheap    # or in seven smaller runs, in any order:
    python -I src/crib_real.py --part table_main_latin       (and table_main_italian, table_main_german)
    python -I src/crib_real.py --part table_secondary_latin  (and table_secondary_italian, table_secondary_german)
                                               # the last part to finish writes results/crib_real.json
    python -I src/crib_real.py --count-units   # counts only (pages and units per set and language); no test

It refuses to run if results/crib_real.json already exists: there is no second try.

Units, sets, languages, tests, shuffles and pass marks all come from crib_core.py and are not changed here.
No word is given a meaning. A pass would only say that the pairing of name lists and pages beats chance.
"""
import csv
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crib_core as cc
from loader import ROOT, glyphs, load
from plants_merge import NEGATIVE

CANDS = ROOT / "data/plants/candidates.tsv"
NAMES = ROOT / "data/plants/names.tsv"
AGREE = ROOT / "results/plants_agreement.json"
OUT = ROOT / "results/crib_real.json"
PART_DIR = ROOT / "results"
PARTS = ["cheap"] + [f"table_{st}_{lang}" for st in ("main", "secondary") for lang in ("latin", "italian", "german")]
LANG_COL = {"latin": "latin_medieval_pharmacy", "italian": "italian", "german": "german"}


# ---------------------------------------------------------------- pages

def herbal_pages():
    """Open herbal pages: (page ids, page word lists as sign strings) and the whole open book for page-uniqueness.
    A page's words are its paragraph words in order, so the first is the first word of the first paragraph."""
    pages = load()
    book = []
    ids, words = [], []
    for p in pages:
        ws = [cc.eva_sign_string(w, glyphs) for line in p.lines if line.kind[:1] == "P" for w in line.words]
        book.append(ws)
        if p.section == "herbal":
            ids.append(p.name)
            words.append(ws)
    return ids, words, [b for b in book if b]


def page_of(folio, page_ids):
    """Candidate folio -> an open page id, or None. 'f94v (left)' -> 'f94v'. A folio that only exists as numbered
    panels in the transliteration (f95r -> f95r1, f95r2) is ambiguous and is dropped."""
    m = re.match(r"f\d+[rv]\d?", folio.strip())
    if not m:
        return None
    base = m.group()
    return base if base in page_ids else None


# ---------------------------------------------------------------- names

def names_rows():
    """names.tsv rows with what they cover: [(exact species set, genera covered whole, {language: [names]})]."""
    rows = []
    with NAMES.open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            parts = [x.strip() for x in r["covers_in_candidates"].split(",") if x.strip()]
            genus = re.sub(r"\(.*?\)", "", parts[0]).split()[0] if parts else ""
            exact, whole = set(), set()
            for x in parts:
                whole_genus = "all species" in x or "and species" in x
                x = re.sub(r"\(.*?\)", "", x).replace("and species", "").strip()
                if re.match(r"^[A-Z]\.\s", x):                       # 'H. niger' -> 'Helleborus niger'
                    x = genus + " " + x.split(None, 1)[1]
                if whole_genus or len(x.split()) == 1:               # a bare genus covers the whole genus
                    whole.add(x.split()[0])
                else:
                    exact.add(x)
            langs = {}
            for lang, col in LANG_COL.items():
                langs[lang] = [re.sub(r"\(.*?\)", "", n).strip() for n in (r[col] or "").split(";")
                               if re.sub(r"\(.*?\)", "", n).strip()]
            rows.append((exact, whole, langs))
    return rows


def period_names(sci, rows, lang):
    """Period names of a plant in one language: an exact species row first, else a whole-genus row."""
    exact = [r for r in rows if sci in r[0]]
    use = exact or [r for r in rows if sci.split()[0] in r[1]]
    out = []
    for r in use:
        out += r[2][lang]
    return out


def lists_for(plants_by_page, rows, lang):
    """{page: [candidate, ...]} in one language.
    latin   : the scientific name itself plus the names.tsv medieval/pharmacy Latin names of that plant
    italian : the names.tsv Italian names;  german: the names.tsv German names
    A plant with no name in that language is left out; a page with no names left drops out of that language."""
    out = {}
    for page, plants in plants_by_page.items():
        lst, seen = [], set()
        for sci in sorted(plants):
            names = ([sci] if lang == "latin" else []) + period_names(sci, rows, lang)
            for nm in names:
                c = cc.candidate(sci, nm, genus=sci.split()[0])
                if c and (sci, tuple(c["forms"])) not in seen:
                    seen.add((sci, tuple(c["forms"])))
                    lst.append(c)
        if lst:
            out[page] = lst
    return out


def plant_sets(page_ids):
    """main: pages where unrelated sources agree on the species, only the agreed species;
    secondary: every open herbal page, every candidate its source did not reject."""
    agree = json.loads(AGREE.read_text(encoding="utf-8"))["agreement"]
    main, dropped = {}, []
    for fol, a in agree.items():
        if a["species"]:
            pg = page_of(fol, page_ids)
            if pg:
                main.setdefault(pg, set()).update(a["species"])
            else:
                dropped.append(fol)
    second = {}
    with CANDS.open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if NEGATIVE.search(r["source_confidence"] or ""):
                continue
            pg = page_of(r["folio"], page_ids)
            if pg:
                second.setdefault(pg, set()).add(r["scientific_name"])
    return {"main": main, "secondary": second}, dropped


def build():
    ids, words, book = herbal_pages()
    sets, dropped = plant_sets(ids)
    rows = names_rows()
    by_id = dict(zip(ids, words))
    data = {}
    for st in cc.SETS:
        for lang in cc.LANGUAGES:
            lists = lists_for(sets[st], rows, lang)
            pids = [p for p in ids if p in lists and by_id[p]]
            data[(st, lang)] = ([by_id[p] for p in pids], [lists[p] for p in pids], pids)
    return data, book, dropped


# ---------------------------------------------------------------- the plan

def run_part(part, data, book):
    opener = cc.eva_openers_one_char()
    out = {}
    if part == "cheap":
        for (st, lang), (pages, lists, pids) in data.items():
            if len(pids) < cc.MIN_PAGES:
                out[f"{st}/{lang}"] = {"n_pages": len(pids), "why": f"fewer than {cc.MIN_PAGES} pages"}
                continue
            out[f"{st}/{lang}"] = cc.cheap_tests(pages, lists, book, opener, pids)
        return out
    _, st, lang = part.split("_")
    todo = [(st, lang, cc.N_SHUFFLE_TABLE_MAIN if st == "main" else cc.N_SHUFFLE_TABLE_SECOND)]
    for st, lang, n in todo:
        pages, lists, pids = data[(st, lang)]
        if len(pids) < cc.MIN_PAGES:
            out[f"{st}/{lang}"] = {"n_pages": len(pids), "why": f"fewer than {cc.MIN_PAGES} pages"}
            continue
        out[f"{st}/{lang}"] = cc.table_test(pages, lists, book, opener, pids, n_shuffle=n)
    return out


def verdict(cheap, table):
    """The fixed reading of the results (CRIB-PLAN.md, last section)."""
    runs, passes, control_spoiled, missing = [], [], [], []
    for key, res in cheap.items():
        if "why" in res:
            missing.append(key)
            continue
        for t in cc.CHEAP_TESTS:
            ctrl = (res.get(cc.CONTROL, {}).get(t) or {}).get("p")
            for u in cc.UNITS:
                p = (res.get(u, {}).get(t) or {}).get("p")
                run = {"run": f"{key}/{u}/{t}", "family": t, "p": p, "control_p": ctrl,
                       "pass_mark": cc.PASS_CHEAP}
                runs.append(run)
                if p is not None and p <= cc.PASS_CHEAP:
                    if ctrl is not None and ctrl <= cc.CONTROL_CLEAN:
                        control_spoiled.append(run["run"])
                    else:
                        passes.append(run["run"])
    for key, res in table.items():
        if "why" in res or res.get("p") is None:
            missing.append(key + "/table")
            continue
        run = {"run": f"{key}/{cc.TABLE_UNIT}/table", "family": "table", "p": res["p"], "pass_mark": cc.PASS_TABLE}
        runs.append(run)
        if res["p"] <= cc.PASS_TABLE:
            passes.append(run["run"])
    main_done = any(k.startswith("main/") for k in cheap if "why" not in cheap[k])
    if passes:
        word = "a lead"
    elif control_spoiled or not main_done:
        word = "cannot tell"
    else:
        word = "nothing"
    return {"verdict": word, "passing_runs": passes, "passed_but_control_also_fired": control_spoiled,
            "runs_not_possible": missing, "n_counted_runs": len(runs), "runs": runs,
            "note": "No meaning is claimed for any word, whatever the result. A pass would only say that the "
                    "pairing of name lists and pages beats chance."}


def counts():
    data, book, dropped = build()
    print("agreed folios dropped (held back, ambiguous or not herbal):", len(dropped))
    for (st, lang), (pages, lists, pids) in data.items():
        print(f"{st:9s} {lang:8s} pages with names: {len(pids):3d}   candidates: {sum(len(l) for l in lists):4d}"
              f"   units per page: {len(cc.UNITS)} (+1 control)")


def main():
    args = sys.argv[1:]
    if args == ["--count-units"]:
        counts()
        return
    if OUT.exists():
        sys.exit("results/crib_real.json already exists. The plan is run once only; there is no second try.")
    parts = PARTS if not args else [args[1]] if len(args) == 2 and args[0] == "--part" and args[1] in PARTS else None
    if parts is None:
        sys.exit(__doc__)
    t0 = time.time()
    data, book, dropped = build()
    for part in parts:
        res = run_part(part, data, book)
        (PART_DIR / f"crib_real_part_{part}.json").write_text(json.dumps(res, indent=1, default=float),
                                                              encoding="utf-8")
        print(part, "done", round(time.time() - t0), "s", flush=True)
    have = {p: PART_DIR / f"crib_real_part_{p}.json" for p in PARTS}
    if all(f.exists() for f in have.values()):
        got = {p: json.loads(f.read_text(encoding="utf-8")) for p, f in have.items()}
        table = {}
        for p in PARTS[1:]:
            table.update(got[p])
        result = {
            "plan": "CRIB-PLAN.md, section 'What will be run on the manuscript, fixed in advance'",
            "fixed": {"units": cc.UNITS, "control": cc.CONTROL, "languages": cc.LANGUAGES, "sets": cc.SETS,
                      "cheap_tests": cc.CHEAP_TESTS, "n_shuffle_cheap": cc.N_SHUFFLE_CHEAP,
                      "n_shuffle_table_main": cc.N_SHUFFLE_TABLE_MAIN,
                      "n_shuffle_table_secondary": cc.N_SHUFFLE_TABLE_SECOND,
                      "pass_cheap": cc.PASS_CHEAP, "pass_table": cc.PASS_TABLE, "seed": cc.SEED},
            "pages_per_run": {f"{st}/{lang}": len(v[2]) for (st, lang), v in data.items()},
            "agreed_folios_dropped": dropped,
            "cheap": got["cheap"], "table": table,
            "reading": verdict(got["cheap"], table),
        }
        OUT.write_text(json.dumps(result, indent=1, default=float), encoding="utf-8")
        print("wrote", OUT.name, "verdict:", result["reading"]["verdict"])


if __name__ == "__main__":
    main()
