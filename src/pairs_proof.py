"""PAIRS test: the proof. Scores real books and no-message texts on the manuscript's layout. Never the manuscript.

    python -I src/pairs_proof.py [group ...] [--extra]

The manuscript is used only for its layout and word counts (results/returns/*.json, made through loader.load());
the line maker and the tie2 "picked" maker learn their settings from open pages through loader.load(), as in their
own proofs. Writes one row per text to results/pairs/proof_<group>.jsonl.

Groups (the manuscript samples the real run would test): all (27,455 words, 159 pages), Currier A (8,227),
Currier B (18,714), herbal = plant pages (8,376).
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import pairs_core as C  # noqa: E402
import pairs_texts as P  # noqa: E402
import returns_texts as RT  # noqa: E402
from loader import ROOT  # noqa: E402
from pairs_calibrate import GROUPS, group_meta  # noqa: E402

OUT = ROOT / "results" / "pairs"
SKIP_BOOKS = {"latin_1753_catalogue.txt"}          # a real list: scored with the lists
THIN_BOOKS = ["latin_0077_plants_pliny.txt", "greek_0065_plants_dioscorides.txt",
              "german_1350_plants_megenberg-bavarian.txt", "german_1550_plants_roesslin.txt",
              "italian_1568_plants_mattioli.txt", "french_1557_plants_dodoens.txt", "latin_0030_medicine_celsus.txt",
              "latin_1521_medicine.txt", "spanish_1545_medicine_sevillana-medicina.txt",
              "french_1393_recipes_menagier.txt", "czech_1877_recipes_trivaldova.txt", "german_1611_plants_mattioli.txt"]
THIN_SHARES = (0.5, 0.75, 0.85, 0.9)
RUN_RATES = (0.05, 0.1, 0.2, 0.4)
RUN_FROM = ("near", "far", "both")


def books_for(n):
    out = []
    for f in sorted((ROOT / "data/compare").glob("*.txt")):
        if f.name.endswith(".train.txt") or f.name in SKIP_BOOKS:
            continue
        if len(RT.book_words(f.name)) >= n:
            out.append(f.name)
    return out


def jobs_for(group):
    meta_all, _ = RT.layout()
    gm = group_meta(meta_all, group)
    n = sum(RT.sizes(gm))
    jobs = []
    books = books_for(n)
    for i, b in enumerate(books):
        half = "fix" if i % 2 == 0 else "check"
        jobs.append(dict(group=group, kind="real", maker="book", name=b, half=half))
        jobs.append(dict(group=group, kind="real habits", maker="habits", name=b, half=half, seed=1))
        if i < 6:
            jobs.append(dict(group=group, kind="real letter swap", maker="swap", name=b, half=half, seed=1))
        if b in THIN_BOOKS:
            for s in THIN_SHARES:
                jobs.append(dict(group=group, kind=f"thinned {s}", maker="thin", name=b, half=half, share=s, seed=1))
    sh = lambda s: "fix" if s % 2 == 1 else "check"
    for s in range(1, 7):
        jobs.append(dict(group=group, kind="none", maker="copier", seed=s, half=sh(s)))
        jobs.append(dict(group=group, kind="none", maker="ts_like", seed=s, half=sh(s)))
    for s in range(1, 5):
        jobs.append(dict(group=group, kind="none", maker="linemaker", seed=s, half=sh(s)))
        jobs.append(dict(group=group, kind="none", maker="freqmatch", seed=s, half=sh(s)))
        jobs.append(dict(group=group, kind="none", maker="picked", seed=s, half=sh(s)))
        jobs.append(dict(group=group, kind="none", maker="markov", seed=s, half=sh(s)))
        jobs.append(dict(group=group, kind="none", maker="volvelle", seed=s, half=sh(s)))
    if n <= 10800:
        jobs.append(dict(group=group, kind="none", maker="published", seed=0, half="both"))
    for s in (1, 2):
        jobs.append(dict(group=group, kind="old project maker", maker="selfcopy", seed=s, half=sh(s)))
    for r in RUN_RATES:
        for f in RUN_FROM:
            for s in range(1, 5):
                jobs.append(dict(group=group, kind="run copier", maker="runcopier", run=r, frm=f, seed=s,
                                 half=sh(s)))
    for name in ("catalogue", "glossary_oe", "headword_list"):
        jobs.append(dict(group=group, kind="real list", maker="list", name=name, half="both"))
    return jobs


def jobs_extra(group):
    """Second batch, added after the first Currier A rows showed far run copying passes at 5%: lower rates,
    a middle distance, gentler copying, and a lighter thinning level."""
    meta_all, _ = RT.layout()
    n = sum(RT.sizes(group_meta(meta_all, group)))
    sh = lambda s: "fix" if s % 2 == 1 else "check"
    jobs = []
    for r, f, keep in ((0.01, "far", 0.75), (0.02, "far", 0.75), (0.01, "both", 0.75), (0.02, "both", 0.75),
                       (0.05, "mid", 0.75), (0.1, "mid", 0.75), (0.2, "mid", 0.75), (0.4, "mid", 0.75),
                       (0.05, "far", 0.5), (0.1, "far", 0.5), (0.05, "far", 0.25)):
        for s in range(1, 5):
            jobs.append(dict(group=group, kind="run copier", maker="runcopier", run=r, frm=f, keep=keep, seed=s,
                             half=sh(s)))
    for i, b in enumerate(books_for(n)):
        if b in THIN_BOOKS:
            jobs.append(dict(group=group, kind="thinned 0.25", maker="thin", name=b,
                             half="fix" if i % 2 == 0 else "check", share=0.25, seed=1))
    return jobs


def make(job, gm):
    sizes = RT.sizes(gm)
    sheets = [m["bifolio"] for m in gm]
    key = GROUPS[job["group"]]
    setting = json.loads((OUT / "copier_match.json").read_text(encoding="utf-8"))[job["group"]]["setting"]
    m, s = job["maker"], job.get("seed", 0)
    if m == "book":
        return RT.book(job["name"], sizes)
    if m == "habits":
        return RT.plant_generic(RT.book(job["name"], sizes), sheets, 1.0, s)[0]
    if m == "swap":
        return RT.substitute(RT.book(job["name"], sizes), s)
    if m == "thin":
        return P.thin(RT.book(job["name"], sizes), job["share"], s)
    if m == "copier":
        return P.copier(gm, s, key=key, **setting)
    if m == "runcopier":
        return P.copier(gm, s, key=key, run=job["run"], frm=job["frm"], keep_in_run=job.get("keep", 0.75),
                        **setting)
    if m == "ts_like":
        return P.ts_like(gm, s, key=key)
    if m == "linemaker":
        return RT.linemaker(gm, s)
    if m == "freqmatch":
        return RT.freqmatch(sizes, s)
    if m == "picked":
        return P.picked(gm, s)
    if m in ("markov", "volvelle"):
        return RT.outside(m, sizes, s - 1)
    if m == "published":
        return RT.timm(sizes)
    if m == "selfcopy":
        return RT.selfcopy(gm, s)
    if m == "list":
        return P.list_text(job["name"], sizes)
    raise ValueError(m)


def work(job):
    meta_all, _ = RT.layout()
    gm = group_meta(meta_all, job["group"])
    sheets = [m["bifolio"] for m in gm]
    t0 = time.time()
    try:
        pages = make(job, gm)
    except Exception as e:  # a text too short for the sample, etc.
        return {**job, "skipped": repr(e)[:200]}
    row = {**job, **C.score(pages, sheets)}
    if job["maker"] in ("runcopier", "copier", "book", "ts_like", "published") and job["group"] == "all" \
            or job["maker"] == "runcopier":
        import recipes_tests as RTS
        ents = [[p] for p in pages]
        for k in (2, 3):
            row[f"runs of {k} come back (less shuffled)"] = round(RTS.runs_back(ents, k, shuffles=5)[2], 4)
    row["seconds"] = round(time.time() - t0, 1)
    return row


def main(groups, extra=False):
    OUT.mkdir(parents=True, exist_ok=True)
    for g in groups:
        jobs = jobs_extra(g) if extra else jobs_for(g)
        print(g, len(jobs), "texts", flush=True)
        path = OUT / f"proof{'2' if extra else ''}_{g.replace(' ', '_')}.jsonl"
        with Pool(15) as pool, path.open("w", encoding="utf-8") as f:
            for i, row in enumerate(pool.imap_unordered(work, jobs)):
                f.write(json.dumps(row) + "\n")
                f.flush()
                if i % 25 == 0:
                    print(g, i, row.get("kind"), row.get("maker"), row.get("rare score"), flush=True)


if __name__ == "__main__":
    extra = "--extra" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--extra"]
    main(args or ["Currier A", "herbal", "Currier B", "all"], extra)
