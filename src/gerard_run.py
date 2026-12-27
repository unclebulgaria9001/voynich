"""Gerard proving ground: run every test at one degradation step on the whole book (GERARD-PROOF.md).

Run:  cd C:/projects/voynich && python -I src/gerard_run.py <step>      (step: i ii iii iv v4 v3 vi vii)
Writes results/gerard_step_<step>.json. Reads only data/herbal/gerard1633_parsed.json; never the manuscript.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import gerard_core as gc          # noqa: E402
import recipe_core as rc          # noqa: E402
import rowlab_core as rl          # noqa: E402

# keep memory light: the project's shuffle helpers take their chunk size as a default argument
rc._perm_sum.__defaults__ = (100,)
rc._stratified.__defaults__ = (100,)

N_SHUF = 2000
N_Q1 = 10000


def main(step):
    t0 = time.time()
    book = gc.Herbal()
    deg = gc.Degrader(book, step)
    out = {"step": step, "step_name": gc.STEP_NAMES[step], "seed": gc.SEED, "shuffles": N_SHUF, "rules": {}}
    chapter_text = None
    for rule in gc.RULES:
        chapter_text, page_text, labels = deg.build(rule)
        rng = np.random.default_rng([gc.SEED, gc.STEPS.index(step), gc.RULES.index(rule)])
        chap, rows, pages, bbook = gc.recipe_books(book, chapter_text, page_text, labels, rng)
        # A_chap and A_page: recipe_core.test_A_page for one label a caption; the same test through a word-type
        # table for rule L3 (many labels), to stay light (checked equal on rule L1 by src/gerard_check.py)
        test_page = rc.test_A_page if rule != "L3" else gc.test_A_typed
        res = {"A_chap": test_page(chap, N_SHUF, rng), "A_row": rc.test_A_row(rows, N_SHUF, rng),
               "A_page": test_page(pages, N_SHUF, rng)}
        res.update(rc.test_B(bbook, N_SHUF, rng))
        passed = gc.holm_fixed({k: v["p"] for k, v in res.items()}, m=7)
        # claim B, descriptive: share of labels never seen anywhere in the book's running text (all chapters)
        allrun = set(w for t in chapter_text for w in t)
        never = sum(1 for _i, _j, _p, w in labels if w not in allrun)
        rl_blocks = gc.rowlab_sample(book, rule)
        ls = rl.LabelSet(gc.rowlab_pages(book, labels, rl_blocks))
        rres = rl.run_all(ls, N_SHUF, gc.SEED, chunk=100)
        rver = rl.verdicts(rres)
        out["rules"][rule] = {
            "labels": len(labels),
            "recipe": res, "recipe_passes_holm_m7": passed,
            "labels never in any running text": [never, len(labels), round(never / max(len(labels), 1), 4)],
            "rowlab_shape": {k: v for k, v in ls.shape().items() if "by page" not in k},
            "rowlab": rres, "rowlab_verdicts": rver["verdicts"], "rowlab_passes_holm": rver["passes_holm"],
        }
        print(rule, "done", round(time.time() - t0), "s", flush=True)
    # tests d, e, f do not depend on the label rule (they use the text, the woodcut counts and the head words)
    rng = np.random.default_rng([gc.SEED, gc.STEPS.index(step), 9])
    out["d"] = gc.test_d(book, chapter_text, N_Q1, rng)
    print("d done", round(time.time() - t0), "s", flush=True)
    out["e"] = gc.test_e(book, chapter_text)
    print("e done", round(time.time() - t0), "s", flush=True)
    out["f"] = gc.test_f(book, chapter_text)
    print("f done", round(time.time() - t0), "s", flush=True)
    out["seconds"] = round(time.time() - t0)
    (ROOT / "results" / f"gerard_step_{step}.json").write_text(json.dumps(out, indent=1, ensure_ascii=True),
                                                               encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
