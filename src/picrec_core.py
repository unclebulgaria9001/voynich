"""Picture-count recipe tests (PICREC-PLAN.md): the shared machinery.

Used by the join and plan (src/picrec_plan.py), the planted proof on fake data (src/picrec_plant.py) and the one real
run (src/picrec_real.py). Nothing in this file loads a page or reads any word: it works on counts it is given.

THE PICTURE COUNTS: results/blindcount/counter_one.json and counter_two.json. Two AI counters, working apart, saw only
the photographs of the open recipe pages. For every panel they give rows top to bottom, drawings left to right, each
drawing's kind and whether a word sits beside it, and text blocks with line counts.

THE JOIN (fixed by hand from the counters' own position notes, written down here before any statistic):
  * Panel -> typed page. Photograph file and panel order give the page: 160 = f88r; 161 left/middle/right = f88v,
    f89r1, f89r2 (f89r2 is the fold-out with four jar rows, as the typed f89r2 has four label runs); 162 = f89v2
    (three rows, as the typed f89v2 has three label runs); 163 = f89v1 (two rows; counter one only); 176 = f100r;
    177 left/right = f100v, f101r; 178 = f101v.
  * A "group" is one typed label run (a stretch of label lines with no paragraph line between them, as in
    src/rowlab_core.py). Each group is matched to one or more counter rows, top to bottom, and is given typed
    paragraphs by the fixed table JOIN below (index = paragraph number on the page in typing order, from 0).
    The paragraph a group gets is the text block the counters place under that row or beside that row's jar.
  * Q1 uses the words in a group's paragraphs and the number of drawings in its counter rows.

THE ONE COUNTED TEST (Q1, does the amount of writing follow the number of drawings?):
  Units: groups with at least one paragraph, on panels both counters described, on pages with two or more such
  groups: f88r 3, f88v 3, f89r1 3, f89r2 3, f89v2 3, f100r 2 (17 units on 6 pages).
  Statistic: for each page, the within-page correlation (population form) between drawings d and log(words) w,
  times the number of units on the page; summed over pages. A page where one counter gives every group the same
  number of drawings adds nothing for that counter.
  Null: passage lengths moved among the groups of the same page, every arrangement counted once (6^5 x 2 = 15,552
  arrangements; the p value is exact, no random shuffles).
  Run on counter one's drawings and on counter two's: the p used is the larger of the two (both must pass).
  One-sided: more drawings, more words.
  Position guard (not a counted test; it can only turn a pass into "cannot tell"): on these pages the top rows tend to
  have more drawings, so a habit of writing a longer first passage could pass for a tie. The same statistic is worked
  out with page position (top passage first) in place of drawings; a pass is a "lead" only if its p is below the
  guard's p.

Q2 (which drawings get a label?) and Q3 (does the label word differ by kind of drawing?) have designs and usable-unit
counts here, but the plan declares both "not worth running" because too few units are usable (see PICREC-PLAN.md).
Their verdict is fixed at "cannot tell" and nothing is computed on any word for them.
"""
import itertools
import json
import math
import re
from pathlib import Path

import numpy as np

ALPHA = 0.05
POWER_GATE = 0.6
TESTS = ["Q1_words"]                      # the only counted test
COUNTERS = ["one", "two"]
PART_KINDS = {"root-only", "leaf-or-leaves-only", "flower-or-fruit-or-seed", "stem-or-branch"}

# (photograph file, panel number within the photograph, from 0) -> typed page name
PANEL_PAGE = {("160_88r.jpg", 0): "f88r",
              ("161_88v_and_89r.jpg", 0): "f88v",
              ("161_88v_and_89r.jpg", 1): "f89r1",
              ("161_88v_and_89r.jpg", 2): "f89r2",
              ("162_89v_part.jpg", 0): "f89v2",
              ("163_89v_part_and_90r.jpg", 0): "f89v1",
              ("176_100r.jpg", 0): "f100r",
              ("177_100v_and_101r.jpg", 0): "f100v",
              ("177_100v_and_101r.jpg", 1): "f101r",
              ("178_101v_part.jpg", 0): "f101v"}

# page -> list of groups (one per typed label run, in typing order). Each group:
#   rows:  counter row numbers (1-based, top to bottom), the same for both counters
#   paras: typed paragraph numbers on the page (0-based, typing order) that belong to the group
#   blocks: per counter, the counter's text-block numbers that show those paragraphs (for the line check only);
#           a list of lists means side-by-side columns of the same lines
# unmatched: counter rows with no typed label run (none of them has an agreed label)
JOIN = {
    "f88r": {"groups": [{"rows": [1], "paras": [0], "blocks": {"one": [1], "two": [1]}},
                        {"rows": [2], "paras": [1], "blocks": {"one": [2], "two": [2]}},
                        {"rows": [3], "paras": [2], "blocks": {"one": [3], "two": [3]}}],
             "unmatched rows": [4]},
    "f88v": {"groups": [{"rows": [1], "paras": [0], "blocks": {"one": [1], "two": [1]}},
                        {"rows": [2], "paras": [1], "blocks": {"one": [2], "two": [2]}},
                        {"rows": [3], "paras": [2], "blocks": {"one": [3], "two": [3]}}],
             "unmatched rows": []},
    "f89r1": {"groups": [{"rows": [1], "paras": [0], "blocks": {"one": [1], "two": [1]}},
                         {"rows": [2], "paras": [1], "blocks": {"one": [2], "two": [2]}},
                         {"rows": [3], "paras": [2], "blocks": {"one": [3], "two": [3]}}],
              "unmatched rows": []},
    "f89r2": {"groups": [{"rows": [1], "paras": [0], "blocks": {"one": [1], "two": [1]}},
                         {"rows": [2], "paras": [1], "blocks": {"one": [2], "two": [[2, 3]]}},
                         {"rows": [3], "paras": [2], "blocks": {"one": [[3, 4]], "two": [[4, 5]]}},
                         {"rows": [4], "paras": [], "blocks": {"one": [], "two": []}}],
              "unmatched rows": []},
    # f89v2: typed paragraphs 1 and 2 (4 lines each) are the lower text in two columns; counter one splits the right
    # column into an upper block (3) and a block above row 3 (4). Checked together, as one 8-line stretch.
    "f89v2": {"groups": [{"rows": [1], "paras": [0], "blocks": {"one": [1], "two": [1]}},
                         {"rows": [2], "paras": [1], "blocks": {"one": "joint", "two": "joint"}},
                         {"rows": [3], "paras": [2], "blocks": {"one": "joint", "two": "joint"}}],
              "joint": {"paras": [1, 2], "blocks": {"one": [[2, 3, 4]], "two": [[2, 3]]}},
              "unmatched rows": []},
    "f89v1": {"groups": [{"rows": [1], "paras": [0], "blocks": {"one": [1]}},
                         {"rows": [2], "paras": [1], "blocks": {"one": [2]}}],
              "unmatched rows": [], "counted by": ["one"]},
    "f100r": {"groups": [{"rows": [1, 2], "paras": [0], "blocks": {"one": [1], "two": [1]}},
                         {"rows": [3], "paras": [1], "blocks": {"one": [2], "two": [2]}}],
              "unmatched rows": []},
    "f100v": {"groups": [{"rows": [1, 2, 3], "paras": [0], "blocks": {"one": [1], "two": [1]}}],
              "unmatched rows": []},
    "f101r": {"groups": [], "unmatched rows": [1, 2, 3],
              "text only": {"paras": [[0, 1], [2]], "blocks": {"one": [1, 2], "two": [1, 2]}}},
    "f101v": {"groups": [{"rows": [1, 2, 3], "paras": [0, 1, 2], "blocks": {"one": [1], "two": [1]}}],
              "unmatched rows": []},
}


# ----------------------------------------------------------------------------------------------- counter files
def ints_in(x):
    return [int(v) for v in re.findall(r"\d+", str(x))] if x is not None else []


def read_counter(path):
    """counter JSON -> page -> {"rows": {row number: row dict}, "blocks": {block number: lines}}."""
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    out = {}
    for ph in d["photographs"]:
        for k, pn in enumerate(ph["panels"]):
            page = PANEL_PAGE[(ph["file"], k)]
            rows = {}
            for r in pn["rows"]:
                alt = r.get("other_reasonable_count", r.get("alt_count"))
                rows[int(r["index"])] = {
                    "n": int(r["n_drawings"]),
                    "alt": ints_in(alt),
                    "kinds": [x["kind"] for x in r["drawings"]],
                    "label": [x["word_beside"] for x in r["drawings"]],
                }
                assert len(r["drawings"]) == int(r["n_drawings"]), (page, r["index"])
            blocks = {int(t["index"]): int(t.get("n_lines", t.get("lines"))) for t in pn["text_blocks"]}
            out[page] = {"rows": rows, "blocks": blocks, "folio guess": pn.get("folio_guess")}
    return out


def both_pages(counts):
    return [p for p in JOIN if all(p in counts[c] for c in COUNTERS)]


# ----------------------------------------------------------------------------------------------- typed structure
def typed_structure(lines):
    """lines: list of (kind, n words, starts paragraph, ends paragraph) in typing order ->
    {"runs": [{"plant": n Lf words, "jar": n Lc words}], "paras": [{"lines": n, "words": n}]}.
    A run is a stretch of label lines with no paragraph line between them. A paragraph runs from a line that starts
    a paragraph to one that ends it; a label line also closes an open paragraph."""
    runs, paras, in_run, para = [], [], False, None
    for kind, nw, sp, ep in lines:
        if kind[:1] == "L":
            if para is not None:
                paras.append(para)
                para = None
            if not in_run:
                runs.append({"plant": 0, "jar": 0})
                in_run = True
            if kind == "Lf":
                runs[-1]["plant"] += nw
            elif kind == "Lc":
                runs[-1]["jar"] += nw
        elif kind[:1] == "P":
            in_run = False
            if para is not None and sp:
                paras.append(para)
                para = None
            para = para or {"lines": 0, "words": 0}
            para["lines"] += 1
            para["words"] += nw
            if ep:
                paras.append(para)
                para = None
    if para is not None:
        paras.append(para)
    return {"runs": runs, "paras": paras}


def shape_only(ts):
    """The parts of the typed structure the plan may freeze and check: label counts and paragraph line counts
    (no word counts of paragraphs)."""
    return {"runs": ts["runs"], "paragraph lines": [p["lines"] for p in ts["paras"]]}


# ----------------------------------------------------------------------------------------------- the join
def block_lines(cnt, spec):
    """Counter lines for a block list: a plain number adds; an inner list is side-by-side columns (longest one)."""
    tot = 0
    for b in spec:
        tot += max(cnt["blocks"][x] for x in b) if isinstance(b, list) else cnt["blocks"][b]
    return tot


def build_join(counts, typed):
    """counts: counter -> page -> counter data; typed: page -> typed structure (shape_only is enough).
    Returns the join table (no paragraph word counts) and checks."""
    table, line_checks = [], []
    for page, spec in JOIN.items():
        ts = typed[page]
        plines = ts["paragraph lines"] if "paragraph lines" in ts else [p["lines"] for p in ts["paras"]]
        assert len(ts["runs"]) == len(spec["groups"]), page
        assigned = sorted(x for g in spec["groups"] for x in g["paras"])
        extra = [x for v in spec.get("text only", {}).get("paras", []) for x in (v if isinstance(v, list) else [v])]
        assert sorted(assigned + extra) == list(range(len(plines))), page
        who = spec.get("counted by", COUNTERS)
        for gi, g in enumerate(spec["groups"]):
            row = {"page": page, "group": gi + 1, "counter rows": g["rows"],
                   "typed plant labels": ts["runs"][gi]["plant"], "typed jar labels": ts["runs"][gi]["jar"],
                   "typed paragraphs": [x + 1 for x in g["paras"]],
                   "typed paragraph lines": sum(plines[x] for x in g["paras"]),
                   "counted by": who}
            for c in COUNTERS:
                if c not in who:
                    continue
                cr = [counts[c][page]["rows"][r] for r in g["rows"]]
                row[f"drawings ({c})"] = sum(r["n"] for r in cr)
                row[f"drawings with a word beside, yes ({c})"] = sum(l == "yes" for r in cr for l in r["label"])
                row[f"drawings with a word beside, unsure ({c})"] = sum(l == "unsure" for r in cr for l in r["label"])
                b = g["blocks"].get(c)
                if isinstance(b, list) and b:
                    row[f"counter block lines ({c})"] = block_lines(counts[c][page], b)
                    line_checks.append({"page": page, "what": f"group {gi + 1}", "counter": c,
                                        "typed lines": row["typed paragraph lines"],
                                        "counter lines": row[f"counter block lines ({c})"],
                                        "columns": any(isinstance(x, list) for x in b)})
            row["used in Q1"] = False
            table.append(row)
        if "joint" in spec:
            tl = sum(plines[x] for x in spec["joint"]["paras"])
            for c in who:
                line_checks.append({"page": page, "what": "groups 2 and 3 together", "counter": c, "typed lines": tl,
                                    "counter lines": block_lines(counts[c][page], spec["joint"]["blocks"][c]),
                                    "columns": True})
        if "text only" in spec:
            for k, ps in enumerate(spec["text only"]["paras"]):
                tl = sum(plines[x] for x in (ps if isinstance(ps, list) else [ps]))
                for c in who:
                    line_checks.append({"page": page, "what": f"text block {k + 1} (no labels on the page)",
                                        "counter": c, "typed lines": tl,
                                        "counter lines": counts[c][page]["blocks"][spec["text only"]["blocks"][c][k]],
                                        "columns": False})
    # Q1 units
    for page in q1_pages(counts):
        for row in table:
            if row["page"] == page and row["typed paragraphs"]:
                row["used in Q1"] = True
    return table, line_checks


def q1_pages(counts):
    """Pages both counters described with 2+ groups that have a paragraph."""
    out = []
    for page in both_pages(counts):
        n = sum(1 for g in JOIN[page]["groups"] if g["paras"])
        if n >= 2:
            out.append(page)
    return out


def q1_units(counts):
    """[(page, group index, {counter: drawings}, paragraph numbers)] in a fixed order."""
    units = []
    for page in q1_pages(counts):
        for gi, g in enumerate(JOIN[page]["groups"]):
            if g["paras"]:
                d = {c: sum(counts[c][page]["rows"][r]["n"] for r in g["rows"]) for c in COUNTERS}
                units.append((page, gi, d, g["paras"]))
    return units


def readings(counts, page, rows):
    """All integer readings of a group's drawing count given by either counter (their count and their other
    reasonable counts), for the 'uncertain count' fake cells."""
    opts = set()
    for c in COUNTERS:
        per_row = []
        for r in rows:
            rr = counts[c][page]["rows"][r]
            per_row.append(sorted({rr["n"], *[a for a in rr["alt"] if 1 <= a <= 3 * rr["n"] + 3]}))
        for combo in itertools.product(*per_row):
            opts.add(sum(combo))
    return sorted(opts)


# ----------------------------------------------------------------------------------------------- Q1 statistic
class Q1:
    """Exact within-page arrangement test. pages: list of page ids, one per unit (units of a page together)."""

    def __init__(self, page_of):
        self.page_of = list(page_of)
        self.n = len(page_of)
        groups = {}
        for i, p in enumerate(page_of):
            groups.setdefault(p, []).append(i)
        self.groups = list(groups.values())
        per = [list(itertools.permutations(idx)) for idx in self.groups]
        perms = []
        for combo in itertools.product(*per):
            arr = np.arange(self.n)
            for idx, pm in zip(self.groups, combo):
                arr[list(idx)] = pm
            perms.append(arr)
        self.perms = np.array(perms)          # (arrangements, units); row 0 is the real arrangement

    def zscore(self, x):
        x = np.asarray(x, float)
        z = np.zeros(self.n)
        for idx in self.groups:
            v = x[idx]
            sd = v.std()
            if sd > 0:
                z[idx] = (v - v.mean()) / sd
        return z

    def null(self, d, words):
        """All arrangement values of the statistic, and the observed one."""
        zd = self.zscore(d)
        zw = self.zscore(np.log(np.asarray(words, float)))
        vals = zw[self.perms] @ zd
        return float(zw @ zd), vals

    def p(self, d, words):
        obs, vals = self.null(d, words)
        return obs, float(np.mean(vals >= obs - 1e-9))

    def n_informative_pages(self, d):
        return sum(1 for idx in self.groups if np.asarray(d, float)[idx].std() > 0)


def top_first(q):
    """The page-position stand-in: 0 for the first group on a page, -1 for the next, and so on (top passage first)."""
    order = np.zeros(q.n)
    for idx in q.groups:
        order[idx] = -np.arange(len(idx))
    return order


def q1_result(q, d_by_counter, words):
    out = {}
    for c in COUNTERS:
        obs, p = q.p(d_by_counter[c], words)
        out[c] = {"statistic": round(obs, 4), "p": p, "pages that vary in drawings": q.n_informative_pages(d_by_counter[c])}
    out["p (larger of the two, both must pass)"] = max(out[c]["p"] for c in COUNTERS)
    # position guard (not a counted test): the same statistic with page position (top passage first) in place of
    # drawings. A drawings pass only counts as a lead if it is stronger than what position alone gives.
    obs, p = q.p(top_first(q), words)
    out["position guard"] = {"statistic": round(obs, 4), "p": p}
    return out


def q1_verdict(q1):
    """'lead' if both counters' p <= 0.05 and below the position guard's p; 'cannot tell' if both pass but position
    alone does as well or better; 'nothing' otherwise."""
    pm = q1["p (larger of the two, both must pass)"]
    if pm > ALPHA:
        return "nothing"
    return "lead" if pm < q1["position guard"]["p"] else "cannot tell"


# ----------------------------------------------------------------------------------------------- Q2 and Q3 usable units
def aligned_rows(counts):
    """Rows both counters described with the same number of drawings (so drawing k is the same drawing for both,
    if both went left to right), on pages both described."""
    out = []
    for page in both_pages(counts):
        for r in sorted(counts["one"][page]["rows"]):
            a, b = counts["one"][page]["rows"].get(r), counts["two"][page]["rows"].get(r)
            if a and b and a["n"] == b["n"]:
                out.append((page, r, a, b))
    return out


def page_has_label(counts, page):
    return any(l == "yes" for c in COUNTERS for r in counts[c][page]["rows"].values() for l in r["label"])


def q2_units(counts, unsure_as_no=False):
    """Drawings for Q2: aligned rows, pages with at least one label (a page with no label at all says nothing about
    which drawings get one), label status agreed by both counters (yes/yes or no/no; 'unsure' is left out unless
    unsure_as_no). Returns list of rows, each a list of (label 0/1, position class, agreed kind or None)."""
    rows = []
    for page, r, a, b in aligned_rows(counts):
        if not page_has_label(counts, page):
            continue
        items = []
        n = a["n"]
        for k in range(n):
            la, lb = a["label"][k], b["label"][k]
            if unsure_as_no:
                la, lb = ("no" if la == "unsure" else la), ("no" if lb == "unsure" else lb)
            if la != lb or la not in ("yes", "no"):
                continue
            pos = "end" if n >= 3 and k in (0, n - 1) else ("middle" if n >= 3 else "short row")
            kind = a["kinds"][k] if a["kinds"][k] == b["kinds"][k] else None
            items.append((1 if la == "yes" else 0, pos, kind))
        rows.append({"page": page, "row": r, "items": items})
    return rows


def q2_counts(counts):
    out = {}
    for flag in (False, True):
        rows = q2_units(counts, unsure_as_no=flag)
        mixed = [x for x in rows if len({i[0] for i in x["items"]}) == 2]
        kinds = [i[2] for x in rows for i in x["items"]]
        key = "unsure counted as no label" if flag else "frozen rule (unsure left out)"
        out[key] = {
            "aligned rows on labelled pages": len(rows),
            "drawings with an agreed label status": sum(len(x["items"]) for x in rows),
            "of which with no label": sum(1 for x in rows for i in x["items"] if i[0] == 0),
            "rows with both a labelled and an unlabelled drawing (the only rows a within-row test can use)":
                len(mixed),
            "those rows": [f"{x['page']} row {x['row']}" for x in mixed],
            "drawings in those rows": sum(len(x["items"]) for x in mixed),
            "drawings with an agreed kind other than whole-plant": sum(1 for k in kinds if k and k != "whole-plant"),
            "unlabelled drawings by row": {f"{x['page']} row {x['row']}": sum(1 for i in x["items"] if i[0] == 0)
                                           for x in rows if any(i[0] == 0 for i in x["items"])},
        }
    return out


def q2_stat(rows, which):
    """which = 'end': unlabelled drawings at a row end (rows of 3+); 'kind': unlabelled drawings of an agreed
    part-only kind. rows: list of lists of (label, pos, kind)."""
    if which == "end":
        return sum(1 for r in rows for (l, pos, k) in r if l == 0 and pos == "end")
    return sum(1 for r in rows for (l, pos, k) in r if l == 0 and k in PART_KINDS)


def q2_p(rows, which, n, rng):
    """Two-sided p from shuffling label status within each row (keeps each row's number of unlabelled drawings)."""
    obs = q2_stat(rows, which)
    null = np.zeros(n)
    for r in rows:
        if not r:
            continue
        lab = np.array([i[0] for i in r])
        if lab.min() == lab.max():
            null += q2_stat([r], which)            # nothing to move in this row
            continue
        hit = np.array([(i[1] == "end") if which == "end" else (i[2] in PART_KINDS) for i in r])
        order = np.argsort(rng.random((n, len(r))), axis=1)
        null += ((lab[order] == 0) & hit[None, :]).sum(axis=1)
    e0 = null.mean()
    return float((1 + np.sum(np.abs(null - e0) >= abs(obs - e0) - 1e-9)) / (1 + n))


def q3_counts(counts, typed):
    """Q3 needs each typed label matched to one drawing. Possible only where a group's typed plant-label count equals
    the number of labelled drawings for both counters, both counters give the same number of drawings, and then only
    if typing order is left to right (not known)."""
    rows = []
    for page in both_pages(counts):
        for gi, g in enumerate(JOIN[page]["groups"]):
            nl = typed[page]["runs"][gi]["plant"]
            ns, yes = [], []
            for c in COUNTERS:
                cr = [counts[c][page]["rows"][r] for r in g["rows"]]
                ns.append(sum(r["n"] for r in cr))
                yes.append(sum(l == "yes" for r in cr for l in r["label"]))
            if ns[0] == ns[1] and yes[0] == yes[1] == nl:
                kinds_a = [k for r in g["rows"] for k in counts["one"][page]["rows"][r]["kinds"]]
                kinds_b = [k for r in g["rows"] for k in counts["two"][page]["rows"][r]["kinds"]]
                agreed = [ka for ka, kb in zip(kinds_a, kinds_b) if ka == kb]
                rows.append({"page": page, "group": gi + 1, "labels": nl,
                             "agreed kinds": {k: agreed.count(k) for k in sorted(set(agreed))}})
    groups_total = sum(len(JOIN[p]["groups"]) for p in both_pages(counts))
    part = sum(v for r in rows for k, v in r["agreed kinds"].items() if k in PART_KINDS)
    return {"groups on pages both counters described": groups_total,
            "groups where labels and labelled drawings match one to one for both counters": len(rows),
            "those groups": rows,
            "labels in them": sum(r["labels"] for r in rows),
            "of which on a drawing whose kind both counters call something other than whole-plant": part}


# ----------------------------------------------------------------------------------------------- verdicts
def verdicts(q1, power):
    """Fixed reading rules. q1: q1_result dict (or None before the run). power: planted power of Q1 at the strong
    tie. Q2 and Q3 are 'cannot tell' by the plan (too few usable units)."""
    v1 = "cannot tell" if power < POWER_GATE else q1_verdict(q1)
    return {"Q1": v1, "Q2": "cannot tell", "Q3": "cannot tell"}
