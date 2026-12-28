"""Write runs/old_runs.json: the plans that were already run before src/runlog.py existed, for the run-once guard.

    python -I src/old_runs.py --repo <a copy of the repository with its full history>

Reads model/runs.csv, model/run_files.csv and the saved versions of the plans. Never reads the manuscript. A plan is
listed if any old run is linked to it, even where the record does not say the run read the real book: when unsure, the
guard says no. Runs with no plan file in the record are named under "runs_without_a_plan"; the guard cannot know them.
"""
import argparse
import collections
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runlog  # noqa: E402
from runlog import ROOT  # noqa: E402

IS_PLAN = re.compile(r"PLAN(?!TS)")          # PLANTS-AI.md and PLANTS-SOURCES.md are not plans


def saved(repo, *args):
    done = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *args], capture_output=True)
    return done.stdout if done.returncode == 0 else None


def main():
    ask = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ask.add_argument("--repo", type=Path, default=ROOT, help="a copy of the repository with its full history")
    repo = ask.parse_args().repo
    runs = list(csv.DictReader((ROOT / "model/runs.csv").open(encoding="utf-8", newline="")))
    files = list(csv.DictReader((ROOT / "model/run_files.csv").open(encoding="utf-8", newline="")))
    plans = collections.defaultdict(lambda: (set(), {}))
    for f in files:
        if IS_PLAN.search(f["path"].rsplit("/", 1)[-1]) and f["path"].endswith(".md"):
            linked, versions = plans[f["path"]]
            linked.add(f["run_id"])
            versions[f["fingerprint"]] = f["version"]
    out, unread = [], []
    for path, (linked, versions) in sorted(plans.items()):
        found = {}
        for blob, version in sorted(versions.items()):
            data = saved(repo, "show", f"{version}:{path}")
            if data is None:
                unread.append(f"{path} at {version}")
            else:
                found.setdefault(runlog.fingerprint_of(data), {"version": version, **runlog.plan_marks(data)})
        if (ROOT / path).is_file():              # the page as it is now may have a note added since
            data = (ROOT / path).read_bytes()
            found.setdefault(runlog.fingerprint_of(data), {"version": "working copy", **runlog.plan_marks(data)})
        for v in found.values():
            v.pop("plan_id")
        out.append({"plan": path, "plan_id": re.sub(r"[.-]?PLAN$", "", Path(path).stem).lower() or "plan",
                    "runs": sorted(linked), "versions": list(found.values())})
    has = {r for p in out for r in p["runs"]}
    record = {"what": "Plans already run before the run recorder. The run-once guard refuses all of them.",
              "made_from": {n: runlog.fingerprint(ROOT / n) for n in ("model/runs.csv", "model/run_files.csv")},
              "plans": out,
              "runs_without_a_plan": [{"run": r["run_id"], "page": r["write_up"] or None}
                                      for r in runs if r["run_id"] not in has],
              "plan_versions_not_found": unread}
    runlog.OLD_RUNS.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(len(out), "plans,", sum(len(p["versions"]) for p in out), "versions;", len(has), "of", len(runs),
          "old runs have a plan;", len(record["runs_without_a_plan"]), "have none; versions not found:", len(unread))


if __name__ == "__main__":
    main()
