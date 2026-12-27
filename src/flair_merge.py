"""FLAIR-PLAN.md step 2: merge the lookers' answers and apply every agreement mark. READS NO TEXT.

Inputs: the lookers' files (results/flair/f1..f4.json, s1.json, s2.json, *_files.txt), the plan's structure file
(results/flair_plan_structure.json: counts, line counts, typed opening sign) and one number from results/flair_power2.json
(how many typed paragraph lines folio 66 recto has). The project's loader is not imported, so no word can be read.

It prints agreement counts only. It never prints or scores the order or make-up of the column.

    python -I src/flair_merge.py
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
FL = RES / "flair"
OUT = RES / "flair_merged.json"
PAIRS = [("f1", "f2"), ("f3", "f4")]
SHAPES = ["plain", "stretched", "doubled", "ornate", "not tall"]
MIN_BODY, KAPPA, TALL, RING_AGREE, COL_MIN, COL_DIFF = 15, 0.60, 0.90, 15, 27, 2


def read(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    A, B = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(A[k] * B[k] for k in A) / n / n
    return {"n": n, "same": round(po, 4), "beyond luck": round((po - pe) / (1 - pe), 4) if pe < 1 else None}


def two(s):
    return s if s in ("plain", "not tall", "cannot see") else "fancy"


def letters():
    st = read(RES / "flair_plan_structure.json")
    typed = {}
    for q in st["paragraphs"]:
        typed.setdefault(q["page"], []).append(q)
    dropped_pages, paras, pairs_out = [], [], []
    for a, b in PAIRS:
        A, B = read(FL / f"{a}.json"), read(FL / f"{b}.json")
        listed = [r.split("/")[-1] for r in (FL / f"{a}_files.txt").read_text(encoding="utf-8").split()]
        assert listed == [r.split("/")[-1] for r in (FL / f"{b}_files.txt").read_text(encoding="utf-8").split()]
        kept = []
        for photo in listed:
            m = re.match(r"\d+_([^/]+)\.jpg$", photo)
            page = "f" + m.group(1)
            pa, pb, t = A[photo]["paragraphs"], B[photo]["paragraphs"], typed.get(page)
            if t is None:
                why = "fold-out, more than one page, or no typed paragraph"
            elif not (len(pa) == len(pb) == len(t)):
                why = f"paragraph counts differ: looker {a} {len(pa)}, looker {b} {len(pb)}, typed {len(t)}"
            elif not all(min(abs(x["lines"] - q["lines"]), abs(y["lines"] - q["lines"])) <= 1
                         for x, y, q in zip(pa, pb, t)):
                why = "a paragraph's line count is off by more than one for both lookers"
            else:
                kept.extend((q, x, y) for q, x, y in zip(t, pa, pb))
                continue
            dropped_pages.append({"pair": a + b, "page": page, "typed paragraphs": len(t or []), "why": why})
        tall = {k: sum((r[i]["tall"] == "yes") == (r[0]["letter"] != "other") for r in kept) / len(kept)
                for i, k in ((1, a), (2, b))}
        sh = [(x["shape"].strip().lower(), y["shape"].strip().lower()) for _, x, y in kept]
        k5, k3 = kappa(sh), kappa([(two(u), two(v)) for u, v in sh])
        classes = ("five shapes" if k5["beyond luck"] >= KAPPA else
                   "plain / fancy / not tall" if k3["beyond luck"] >= KAPPA else None)
        pairs_out.append({"pair": a + b, "photographs": len(listed), "matched and kept pages": len({r[0]["page"] for r in kept}),
                          "matched paragraphs": len(kept), "tall check (share right)": tall,
                          "tall check passes": min(tall.values()) >= TALL,
                          "agreement, five shapes": k5, "agreement, three classes": k3, "classes used": classes,
                          "differences": {f"{u} / {v}": c for (u, v), c in Counter(sh).most_common() if u != v}})
        for (q, x, y), (u, v) in zip(kept, sh):
            why = None
            if classes is None:
                why = "this pair of lookers did not agree well enough"
            elif q["style"] not in ("A", "B"):
                why = "no writing style given"
            elif q["body_words"] < MIN_BODY:
                why = "body under 15 words"
            elif "rough" in (x["conf"], y["conf"]):
                why = "a looker called it rough"
            else:
                if classes != "five shapes":
                    u, v = two(u), two(v)
                if u != v:
                    why = "the two lookers gave different shapes"
                elif u == "cannot see":
                    why = "cannot see"
            paras.append({"page": q["page"], "n": q["n"], "pair": a + b, "used": why is None,
                          "shape": u if why is None else None, "why dropped": why})
    trusted = all(p["tall check passes"] for p in pairs_out)
    info = {(q["page"], q["n"]): q for t in typed.values() for q in t}
    used = [p for p in paras if p["used"]]
    per_page = Counter(p["page"] for p in used)
    shapes_on = {}
    for p in used:
        shapes_on.setdefault(p["page"], []).append(p["shape"])
    lett = Counter((info[p["page"], p["n"]]["letter"], p["shape"]) for p in used)
    cells = {}
    for p in used:
        cells.setdefault((p["page"], info[p["page"], p["n"]]["letter"]), []).append(p["shape"])
    one_class = [p["classes used"] for p in pairs_out if p["classes used"]]
    summary = {"used paragraphs": len(used), "on pages": len(per_page),
               "on a page with another used paragraph": sum(c for c in per_page.values() if c > 1),
               "on a page with two or more different shapes": sum(len(s) for s in shapes_on.values() if len(set(s)) > 1),
               "can move in the same-letter shuffle (cell holds two or more shapes)":
                   sum(len(s) for s in cells.values() if len(set(s)) > 1),
               "shapes": dict(Counter(p["shape"] for p in used).most_common()),
               "typed opening sign by shape": {f"{a} / {b}": c for (a, b), c in sorted(lett.items())},
               "by group": dict(Counter(info[p["page"], p["n"]]["stratum"] for p in used).most_common()),
               "why dropped (paragraphs on matched pages)":
                   dict(Counter(p["why dropped"] for p in paras if not p["used"]).most_common()),
               "pages dropped": dict(Counter(d["why"].split(":")[0] for d in dropped_pages).most_common()),
               "matching trusted": trusted, "one class set for all used pairs": len(set(one_class)) == 1,
               "agreement marks pass": bool(trusted and one_class and len(set(one_class)) == 1)}
    return {"pairs": pairs_out, "summary": summary, "pages dropped": dropped_pages, "paragraphs": paras}


def ring_copies(looker):
    """Four copies of the ring, each as 17 labels from the start mark."""
    d = read(FL / f"{looker}.json")
    if looker == "s1":
        p = next(p for p in d["places"] if p["id"] == "ring2")
        got = {}
        for o in p["order"]:
            got.setdefault(o["copy"], {})[o["position_in_copy"]] = o["label"]
        return [[got[c][k] for k in sorted(got[c])] for c in sorted(got)]
    p = next(p for p in d["places"] if p["page"] == "folio 57 verso" and p["kind"].startswith("ring 2"))
    run = [o["label"] for o in sorted(p["order"], key=lambda o: o["n_from_start_mark"])]
    return [run[i:i + 17] for i in range(0, len(run), 17)]


def column(looker):
    d = read(FL / f"{looker}.json")
    if looker == "s1":
        p = next(p for p in d["places"] if p["id"] == "column66r")
        return [o["label"] for o in p["order"]], p["beside_line"], p["main_text_lines"]
    p = next(p for p in d["places"] if p["page"] == "folio 66 recto")
    at = {r["n"]: r["line"] for r in p["beside_line"]}
    return [o["label"] for o in p["order"]], [at.get(i + 1) for i in range(len(p["order"]))], p["lines_on_page"]


def signs():
    c1, c2 = ring_copies("s1"), ring_copies("s2")
    size = [[len(c) for c in x] for x in (c1, c2)]
    same_size = size[0] == size[1] and len(set(size[0])) == 1
    n = size[0][0]
    turns = []
    for t in range(n):
        turns.append(sum(all(a[i] == b[(i + t) % n] for a, b in zip(c1, c2)) for i in range(n)))
    best = max(range(n), key=lambda t: turns[t])
    turned = [[b[(i + best) % n] for i in range(n)] for b in c2]
    # the same check without using the names of the labels: number each looker's shapes by first appearance
    def plain(cs):
        seen = {}
        return [[seen.setdefault(x, len(seen)) for x in c] for c in cs]
    by_pattern = sum(all(a[i] == b[i] for a, b in zip(plain(c1), plain(turned))) for i in range(n))
    def places(cs):
        out = {}
        for c in cs:
            for i, x in enumerate(c):
                out.setdefault(x, set()).add(i + 1)
        return {k: sorted(v) for k, v in out.items()}
    P1, P2 = places(c1), places(turned)
    ring_ok = same_size and turns[best] >= RING_AGREE
    L1, B1, N1 = column("s1")
    L2, B2, N2 = column("s2")
    typed_lines = read(RES / "flair_power2.json")["f66r paragraph lines"]
    rows = []
    for i, (a, b, x, y) in enumerate(zip(L1, L2, B1, B2)):
        pa, pb = P1.get(a), P2.get(b)
        line = x if isinstance(x, int) and x == y else None
        rows.append({"n": i + 1, "s1": a, "s2": b, "used": pa == pb, "ring places": pa if pa == pb and pa else [],
                     "line": line})
    used = [r for r in rows if r["used"]]
    lined = [r for r in rows if r["line"] is not None]
    both = [r for r in used if r["line"] is not None]
    # how well the lists fit if one is slid against the other (counts only): the 1st should go with the 1st
    slide = {s: sum(P1.get(a) == P2.get(b) for i, a in enumerate(L1) for j, b in enumerate(L2) if j == i + s) for s in (-1, 0, 1)}
    same = diff = mixed = 0
    for i, r in enumerate(both):
        for q in both[:i]:
            u, v = r["s1"] == q["s1"], r["s2"] == q["s2"]
            same += u and v
            diff += (not u) and (not v)
            mixed += u != v
    column_ok = ring_ok and abs(len(L1) - len(L2)) <= COL_DIFF and len(used) >= COL_MIN
    lines_ok = column_ok and N1 == N2 == typed_lines and len(both) >= COL_MIN
    summary = {"ring: places per copy": size, "ring: places agreed after the best turn": turns[best], "ring: best turn": best,
               "ring: places agreed by pattern only (label names ignored)": by_pattern, "ring passes": ring_ok,
               "column: list lengths": [len(L1), len(L2)], "column: signs used": len(used),
               "column: used signs both call not a ring shape": sum(not r["ring places"] for r in used),
               "column: signs agreed if the lists are slid by one, none, one": slide, "column passes": column_ok,
               "lines: main text lines (s1, s2, typed)": [N1, N2, typed_lines],
               "lines: signs both put beside the same line": len(lined),
               "lines: used signs with an agreed line": len(both),
               "lines: any line with two such signs": len({r["line"] for r in both}) < len(both),
               "lines pass": lines_ok,
               "pairs of used signs with a line: same for both, different for both, not agreed": [same, diff, mixed]}
    return {"summary": summary, "ring": {"s1 copies": c1, "s2 copies, turned": turned}, "column": rows}


def main():
    out = {"what": "FLAIR-PLAN.md step 2: agreed marks only; no text was read",
           "marks": {"agreement beyond luck": KAPPA, "tall check": TALL, "ring places": RING_AGREE, "column signs": COL_MIN},
           "letters": letters(), "signs": signs()}
    src = [FL / f"{x}.json" for x in ("f1", "f2", "f3", "f4", "s1", "s2")] + [FL / f"f{i}_files.txt" for i in (1, 2, 3, 4)]
    src += [RES / "flair_plan_structure.json", RES / "flair_power2.json"]
    out["sha256 of inputs"] = {str(p.relative_to(ROOT)).replace("\\", "/"): sha(p) for p in src}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out["letters"]["pairs"], indent=1))
    print(json.dumps(out["letters"]["summary"], indent=1))
    print(json.dumps([(d["page"], d["why"]) for d in out["letters"]["pages dropped"] if "fold" not in d["why"]]))
    print(json.dumps(out["signs"]["summary"], indent=1))


if __name__ == "__main__":
    main()
