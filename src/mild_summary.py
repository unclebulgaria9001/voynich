"""The mild salt (MILD-PLAN.md): gathers the confirm stage and the limit runs into results/mild_planted.json, with the
fixed marks applied. Made-up books only.

    python -I src/mild_summary.py
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "results"
CHOSEN = "onoff"          # most often right at the reference setting in the choose stage


def main():
    out = {"chosen statistic": CHOSEN, "null": {}, "power": {}}
    for part in out:
        if part == "chosen statistic":
            continue
        for f in sorted(R.glob(f"mild_proof_confirm_{part}_*.json")):
            for k, v in json.loads(f.read_text(encoding="utf-8"))["results"].items():
                out[part][k] = {"books": v["books"], **{s: x for s, x in v["share with p at or under"].items()}}
    out["best possible test"] = {**json.loads((R / "mild_limit.json").read_text(encoding="utf-8"))["results"],
                                 **json.loads((R / "mild_limit_more.json").read_text(encoding="utf-8"))["results"]}
    fa = {k: v[CHOSEN]["0.05"] for k, v in out["null"].items()}
    pw = out["power"]["reference"][CHOSEN]["0.05"]
    out["marks"] = {"worst false lead share": max(fa.values()), "false leads at most 5% everywhere": max(fa.values()) <= 0.05,
                    "power at the reference": pw, "power at least 60%": pw >= 0.6}
    out["verdict"] = "ready to freeze" if all(x is not False for x in out["marks"].values()) else "cannot tell"
    (R / "mild_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for part in ("null", "power"):
        for k, v in out[part].items():
            b = out["best possible test"].get(k, {}).get("found")
            print(part, k, v["books"], {s: v[s] for s in v if s != "books"}, b)
    print(out["marks"], out["verdict"])


if __name__ == "__main__":
    main()
