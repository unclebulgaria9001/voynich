"""PARAEND: the expected rate, the fakes with a known answer, and the decision marks. Nothing real about last lines.

    python -I src/paraend_sim.py expected     # task 1: pour books and no-message texts into the manuscript's paragraphs
    python -I src/paraend_sim.py fakes 0|1|2|3|latin   # task 3: fakes with a known answer, in parallel parts
    python -I src/paraend_sim.py marks        # task 4: marks fixed on seeds 0-99, error rates on seeds 100-199

The manuscript is touched only through paraend_core.real_layout(): open pages, paragraph line counts and the
widths of NON-FINAL lines. No real last line is read, so no real last-line figure can appear in any output.

Outputs in results/paraend/: expected_texts.csv, expected_summary.json, fakes_part_*.json, fakes_runs.json, marks.json.
"""
import csv
import json
import zlib
import random
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paraend_core import (OUT, ROOT, SP, Stream, book_words, capacities, eva_words, kde_sampler,  # noqa: E402
                          line_width, mean_slot_ms, para_stats, pour, real_layout, stream_scale, summary)

GROUPS = ("plant", "star", "bathing")
SIZES = {"plant": 243, "star": 239, "bathing": 83, "other": 102}   # reviewer's counts of 3+ line paragraphs
REPS = 20


def texts(paras):
    """(name, kind, widths) for every stream used."""
    out = []
    for f in sorted((ROOT / "data/compare").glob("*.txt")):
        if f.name.endswith(".train.txt"):
            continue
        out.append((f.stem, "real book", book_words(f)))
    for f in sorted((ROOT / "data/controls").glob("*.verbose.1.txt")):
        out.append((f.stem, "real book, verbose cipher (longer words)", book_words(f)))
    out.append(("timm_schinner_copy_and_change", "no message (published copy-and-change sample)",
                eva_words(ROOT / "data/timm_schinner/generated_text.txt")))
    for n in ("markov", "volvelle"):
        f = ROOT / f"data/outside/karolrybak_voynichese/corpus/voynich-like-{n}.txt"
        if f.exists():
            out.append((f"outside_{n}", "no message (outside generator)", eva_words(f)))
    ms = [v for p in paras for v in p["word_widths"]]
    out.append(("manuscript_own_words_shuffled", "manuscript's own word widths from NON-FINAL lines, shuffled",
                ms))
    return [t for t in out if len(t[2]) > 2000]


def pour_cond(caps, n, stream, scale, rng):
    """Keep the paragraph's real line count n: fill n-1 lines, then put on the last line text of a length
    drawn evenly between nothing and the last line's room (the 'runs out anywhere' assumption made directly).
    At least one word goes on the last line."""
    lines, cur, i = [], [], 0
    while i < n - 1:
        w = stream.next()
        room = caps[i] * scale
        if cur and line_width(cur) + SP + w > room:
            lines.append(cur)
            cur, i = [w], i + 1
        else:
            cur.append(w)
    # cur now holds the first word of the last line
    target = rng.random() * caps[n - 1] * scale
    while line_width(cur) < target:
        w = stream.next()
        if line_width(cur) + SP + w > caps[n - 1] * scale:
            break
        cur.append(w)
    lines.append(cur)
    return lines


def run_expected():
    rng0 = random.Random(20261228)
    paras = real_layout()
    slot = mean_slot_ms(paras)
    usable = [p for p in paras if p["n"] >= 2]
    rows, by_text = [], {}
    for name, kind, widths in texts(paras):
        scale = stream_scale(widths, paras)
        res = {"kde": {g: [] for g in GROUPS + ("all",)}, "cond": {g: [] for g in GROUPS + ("all",)}}
        for r in range(REPS):
            rng = random.Random(zlib.crc32(f"{name}|{r}".encode()))
            stream = Stream(widths, rng)
            draws = {g: kde_sampler(paras, g if g in GROUPS else "all", slot, rng) for g in GROUPS + ("other",)}
            sk, sc = {g: [] for g in GROUPS + ("all",)}, {g: [] for g in GROUPS + ("all",)}
            for p in usable:
                caps = capacities(p, slot, rng)
                g = p["group"]
                total = draws[g if g in GROUPS else "other"]() * scale
                lines = pour(caps, total, stream, scale)
                if len(lines) >= 3:
                    s = para_stats(lines)
                    sk["all"].append(s)
                    if g in GROUPS:
                        sk[g].append(s)
                if p["n"] >= 3:
                    s = para_stats(pour_cond(caps, p["n"], stream, scale, rng))
                    sc["all"].append(s)
                    if g in GROUPS:
                        sc[g].append(s)
            for g in res["kde"]:
                res["kde"][g].append(summary(sk[g]))
                res["cond"][g].append(summary(sc[g]))
        mean_w = sum(widths) / len(widths)
        cv = st.pstdev(widths) / mean_w
        row = {"text": name, "kind": kind, "words": len(widths), "mean_word_width": round(mean_w, 2),
               "word_width_spread_cv": round(cv, 3), "scale": round(scale, 3)}
        for model in ("kde", "cond"):
            for g in GROUPS + ("all",):
                S = res[model][g]
                for key in ("one", "two", "full", "fill_mean", "pen_log", "pen_over"):
                    row[f"{model}_{g}_{key}"] = round(sum(s[key] for s in S) / len(S), 4)
                row[f"{model}_{g}_one_sd"] = round(st.pstdev([s["one"] for s in S]), 4)
                row[f"{model}_{g}_n"] = round(sum(s["n"] for s in S) / len(S), 1)
        row["kde_all_reviewer_expect_one"] = round(sum(s["reviewer_expect_one"] for s in res["kde"]["all"]) / REPS, 4)
        row["kde_all_fifths"] = [round(sum(s["fifths"][k] for s in res["kde"]["all"]) / REPS, 4) for k in range(6)]
        rows.append(row)
        by_text[name] = row
        print(f"{name:<50} one {row['kde_all_one']:.3f} (cond {row['cond_all_one']:.3f}) two {row['kde_all_two']:.3f} "
              f"word {mean_w:.2f} cv {cv:.2f}", flush=True)

    # line-width sweep on the manuscript's own words: rooms x0.5 .. x2 (fewer or more words per line)
    sweep = {}
    ms = [v for p in paras for v in p["word_widths"]]
    for f in (0.5, 0.75, 1.0, 1.5, 2.0):
        S = []
        for r in range(10):
            rng = random.Random(9000 + r)
            stream = Stream(ms, rng)
            st_ = []
            for p in usable:
                if p["n"] >= 3:
                    caps = capacities(p, slot, rng)
                    st_.append(para_stats(pour_cond(caps, p["n"], stream, f, rng)))
            S.append(summary(st_))
            Ls = [x["L"] for x in st_]
        sweep[str(f)] = {"words_per_line_median": st.median(Ls),
                         "one": round(sum(s["one"] for s in S) / len(S), 4),
                         "two": round(sum(s["two"] for s in S) / len(S), 4),
                         "reviewer_1_over_L": round(sum(s["reviewer_expect_one"] for s in S) / len(S), 4)}

    books = [r for r in rows if r["kind"] == "real book"]
    one = sorted(r["kde_all_one"] for r in books)
    lay = {"open_paragraphs_with_2plus_lines": len(usable),
           "open_paragraphs_with_3plus_lines": sum(p["n"] >= 3 for p in paras),
           "by_group_3plus": {g: sum(p["n"] >= 3 and p["group"] == g for p in paras) for g in GROUPS},
           "words_per_nonfinal_line_median": st.median(w for p in paras for w in p["nonfinal_words"]),
           "words_per_nonfinal_line_by_group": {g: st.median(w for p in paras if p["group"] == g
                                                              for w in p["nonfinal_words"]) for g in GROUPS},
           "mean_word_width_signs_nonfinal": round(slot - SP, 3)}
    summ = {"layout_from_nonfinal_lines_only": lay,
            "real_books": {"count": len(books), "one_word_share_min": one[0], "one_word_share_median": st.median(one),
                           "one_word_share_max": one[-1],
                           "two_word_share_median": st.median(r["kde_all_two"] for r in books),
                           "by_group_one_median": {g: st.median(r[f"kde_{g}_one"] for r in books) for g in GROUPS}},
            "line_width_sweep_manuscript_words": sweep,
            "texts": by_text}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "expected_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    with (OUT / "expected_texts.csv").open("w", newline="", encoding="utf-8") as f:
        keys = [k for k in rows[0] if k != "kde_all_fifths"]
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(json.dumps({k: v for k, v in summ.items() if k != "texts"}, indent=1))


# ---------------------------------------------------------------- fakes with a known answer

CONDITIONS = [("free", 0.0)] + [(c, q) for c in ("avoid_stop", "avoid_add", "avoid_mixed", "squeeze")
                                for q in (0.25, 0.5, 0.75, 1.0)] + [("circular", 0.25), ("circular", 0.5)]
TRUE_CLASS = {"free": "free", "avoid_stop": "avoid", "avoid_add": "avoid", "avoid_mixed": "avoid",
              "squeeze": "squeeze", "circular": "circular"}


def make_fake(pool, slot, widths, scale, cond, q, seed):
    """One whole fake book on the manuscript's layout: SIZES paragraphs per group (drawn with replacement from the
    open pages' layouts with 3+ lines), poured with pour_cond, then changed by the condition. Returns
    {group: [stats]}. Paragraphs left with fewer than 3 lines drop out, as they would in the real count."""
    rng = random.Random(seed)
    stream = Stream(widths, rng)
    out = {g: [] for g in SIZES}
    for g, n in SIZES.items():
        made = []
        for _ in range(n):
            p = rng.choice(pool[g])
            caps = capacities(p, slot, rng)
            lines = pour_cond(caps, p["n"], stream, scale, rng)
            if len(lines[-1]) == 1 and cond != "free" and cond != "circular" and rng.random() < q:
                how = cond if cond != "avoid_mixed" else rng.choice(("avoid_stop", "avoid_add"))
                if how == "avoid_stop":          # writer ends the paragraph a word early (the lone word is left out)
                    lines = lines[:-1]
                elif how == "avoid_add":         # writer adds a word so the last line has two
                    lines[-1].append(stream.next())
                elif how == "squeeze":           # scribe squeezes the lone word onto the line above
                    lines[-2].append(lines[-1][0])
                    lines = lines[:-1]
            made.append(lines)
        if cond == "circular":                   # typist misses some breaks after near-full last lines
            merged, i = [], 0
            while i < len(made):
                cur = made[i]
                while i + 1 < len(made):
                    w = [line_width(l) for l in cur]
                    if w[-1] >= 0.8 * st.median(w[:-1]) and rng.random() < q:
                        i += 1
                        cur = cur + made[i]
                    else:
                        break
                merged.append(cur)
                i += 1
            made = merged
        out[g] = [para_stats(l) for l in made if len(l) >= 3]
    return out


SETS = {"all 667": ("plant", "star", "bathing", "other"), "plant 243": ("plant",), "star 239": ("star",),
        "bathing 83": ("bathing",)}


def set_summary(out, groups):
    return summary([s for g in groups for s in out[g]])


def classify(s, e, t):
    """The decision rule. s: the summary of the text being judged; e: the free-pour expectation for the same
    set; t: the marks."""
    if s["over"] - e["over"] > t["squeeze_over"]:      # a squeezed lone word makes the LAST line over-long
        return "squeeze"
    if s["one"] / e["one"] < t["avoid_one"]:
        return "avoid"
    if s["full"] / e["full"] < t["circular_full"]:
        return "circular"
    return "free"


KEYS = ("one", "two", "full", "over", "short", "pen_log", "pen_over", "n")


def fake_setup():
    paras = real_layout()
    slot = mean_slot_ms(paras)
    pool = {g: [p for p in paras if p["n"] >= 3 and (p["group"] == g or (g == "other" and p["group"] not in GROUPS))]
            for g in SIZES}
    streams = {"manuscript_own_words": [v for p in paras for v in p["word_widths"]],
               "latin_herbal_check": book_words(ROOT / "data/compare/latin_0077_plants_pliny.txt")}
    return paras, slot, pool, streams


def run_fakes_part(part):
    """part 0..3: a quarter of the conditions on the manuscript's own words (part 3 also the free expectation);
    part "latin": a check on a Latin herbal's words, four conditions. Seeds 0-99 train, 100-199 test."""
    paras, slot, pool, streams = fake_setup()
    if part == "latin":
        sname, conds, nseed = "latin_herbal_check", [("free", 0.0), ("avoid_mixed", 0.5), ("squeeze", 0.5),
                                                     ("circular", 0.5)], 200
        jobs = [("expect", 0.0)] + conds
    else:
        sname, nseed = "manuscript_own_words", 200
        jobs = [c for i, c in enumerate(CONDITIONS) if i % 4 == int(part)]
        if part == "3":
            jobs = [("expect", 0.0)] + jobs
    widths = streams[sname]
    scale = stream_scale(widths, paras)
    out = {}
    for cond, q in jobs:
        lab = f"{cond}_{q}"
        rows = []
        for s in range(100 if cond == "expect" else nseed):
            seed = 10_000 + s if cond == "expect" else zlib.crc32(f"{sname}|{lab}|{s}".encode())
            o = make_fake(pool, slot, widths, scale, "free" if cond == "expect" else cond, q, seed)
            rows.append({k: {key: set_summary(o, gs)[key] for key in KEYS} for k, gs in SETS.items()})
        out[lab] = rows
        print(sname, lab, {key: round(st.mean(r["all 667"][key] for r in rows), 4) for key in KEYS}, flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"fakes_part_{part}.json").write_text(json.dumps({"stream": sname, "runs": out}), encoding="utf-8")


def run_marks():
    runs = {}
    for f in sorted(OUT.glob("fakes_part_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        runs.setdefault(d["stream"], {}).update(d["runs"])
    train, test = range(100), range(100, 200)
    grid_sq = [x / 400 for x in range(1, 81)]
    grid_av = [x / 100 for x in range(30, 100, 2)]
    grid_ci = [x / 100 for x in range(50, 100, 2)]
    marks, report, means = {}, {}, {}
    for sname, R in runs.items():
        E = {k: {key: st.mean(r[k][key] for r in R["expect_0.0"]) for key in KEYS} for k in SETS}
        Esd = {k: {key: st.pstdev([r[k][key] for r in R["expect_0.0"]]) for key in KEYS} for k in SETS}
        means[sname] = {"expected_free": E, "expected_free_spread": Esd,
                        "means": {lab: {k: {key: round(st.mean(r[k][key] for r in rr), 4) for key in KEYS}
                                        for k in SETS} for lab, rr in R.items() if lab != "expect_0.0"}}
        runs[sname]["_E"] = E
    main = runs["manuscript_own_words"]
    labs = [l for l in main if not l.startswith(("expect", "_"))]
    for k in SETS:
        E = main["_E"][k]

        def score(t, seeds=train):
            by = {}
            for lab in labs:
                truth = TRUE_CLASS[lab.rsplit("_", 1)[0]]
                by.setdefault(truth, []).append(st.mean(classify(main[lab][s][k], E, t) == truth for s in seeds))
            return st.mean(st.mean(v) for v in by.values())     # each true class counts the same
        t = {"squeeze_over": 99.0, "avoid_one": 0.0, "circular_full": 0.0}
        for _ in range(2):                                       # one mark at a time, twice round
            for key, grid in (("squeeze_over", grid_sq), ("avoid_one", grid_av), ("circular_full", grid_ci)):
                t[key] = max((score({**t, key: g}), g) for g in grid)[1]
        marks[k] = t
        rep = {}
        for sname, R in runs.items():
            Ek = R["_E"][k]
            rep[sname] = {}
            for lab in R:
                if lab.startswith(("expect", "_")):
                    continue
                truth = TRUE_CLASS[lab.rsplit("_", 1)[0]]
                calls = [classify(R[lab][s][k], Ek, t) for s in test]
                rep[sname][lab] = {"right": round(st.mean(c == truth for c in calls), 3),
                                   "called": {c: calls.count(c) for c in sorted(set(calls))}}
        # how low does the one-word share go under free pouring? (for the verdict rule)
        free = sorted(r[k]["one"] for r in main["expect_0.0"] + main["free_0.0"])
        report[k] = {"train_balanced_accuracy": round(score(t), 3), "test_balanced_accuracy": round(score(t, test), 3),
                     "marks": t, "free_one_share_lowest_of_300": free[0], "free_one_share_1st_percentile": free[2],
                     "test": rep}
        print(k, t, report[k]["train_balanced_accuracy"], report[k]["test_balanced_accuracy"], flush=True)
    (OUT / "fakes_runs.json").write_text(json.dumps(means, indent=1), encoding="utf-8")
    (OUT / "marks.json").write_text(json.dumps(report, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "fakes":
        run_fakes_part(sys.argv[2])
    else:
        {"expected": run_expected, "marks": run_marks}[sys.argv[1]]()
