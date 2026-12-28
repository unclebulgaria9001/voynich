"""Build model/runs.csv and model/run_files.csv: every recorded run, with links to its code and raw results.

    python -I src/model_runs.py [--repo <copy with the full history>] [--out <folder>]

--repo is only read. The defaults are this repository and its model/ folder.

Reads only the written record (TRIED.csv, the write-ups, the git history). Never reads the manuscript.
One run = the rows of TRIED.csv that share a step and a date, or a result page that has no row there.
The version given for a run is the save (commit) that added its write-up or its rows. That is the code as saved
with the result; it is not proof that exactly this code ran. `link_basis` says how each file was matched.
No typed word may stand in the tables (tests/test_model.py checks), so a try whose name holds one gets a plain one here.
"""
import argparse
import collections
import csv
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = "https://github.com/unclebulgaria9001/voynich/blob"
SHARED = {"src/loader.py", "src/model_runs.py"}
PLAIN_NAME = {"328": "does one bathing-page word come back every second line? (ALTLINES.md)"}   # by TRIED.csv number
FOLLOW = {"check": "RESULTS.md", "follow-ups": "RESULTS.md"}


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def tree(commit, cache={}):
    if commit not in cache:
        cache[commit] = {}
        for line in git("ls-tree", "-r", commit).splitlines():
            meta, path = line.split("\t", 1)
            cache[commit][path] = meta.split()[2]
    return cache[commit]


def first_commit(path, cache={}):
    if path not in cache:
        cache[path] = (git("log", "--diff-filter=A", "--format=%H", "--", path).split() or [""])[-1]
    return cache[path]


def role(path):
    name = path.rsplit("/", 1)[-1]
    if path.endswith((".py", ".java", ".js", ".sh")):
        return "code"
    if path.startswith("results/"):
        return "result"
    if path.startswith("data/"):
        return "input"
    if re.search(r"PLAN(?!TS)", name):              # PLANTS-AI.md is not a plan
        return "plan"
    return "write-up"


def named_in(page, now):
    """Files of this repository that a write-up names, by full path, by script name, or by results folder."""
    text = (ROOT / page).read_text(encoding="utf-8")
    scripts = collections.defaultdict(list)
    for p in now:
        if p.endswith(".py"):
            scripts[p.rsplit("/", 1)[-1]].append(p)
    out = set()
    for m in re.findall(r"[\w./-]+\.\w+", text):
        m = m.strip("./")
        if m in now and role(m) != "write-up":
            out.add(m)
        elif m.endswith(".py") and len(scripts.get(m.rsplit("/", 1)[-1], [])) == 1:
            out.add(scripts[m.rsplit("/", 1)[-1]][0])
    for d in re.findall(r"results/[\w/-]+/", text):
        out |= {p for p in now if p.startswith(d) and p.count("/") == d.count("/")}
    return out - SHARED - {page}


def written_by(script, now, cache={}):
    """Result files that a script names in its own text."""
    if script not in cache:
        text = (ROOT / script).read_text(encoding="utf-8", errors="replace")
        names = set(re.findall(r"[\w.-]+\.(?:json|csv|tsv|txt|md|jsonl)", text))
        base = collections.defaultdict(list)
        for p in now:
            if p.startswith("results/"):
                base[p.rsplit("/", 1)[-1]].append(p)
        cache[script] = {base[n][0] for n in names if len(base[n]) == 1}
    return cache[script]


def spans(numbers):
    """Row numbers as unbroken ranges: 165-180 189-196. Up to three rows are listed one by one."""
    if len(numbers) < 4:
        return " ".join(map(str, numbers))
    out = []
    for n in numbers:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return " ".join(str(a) if a == b else f"{a}-{b}" for a, b in out)


def main():
    global ROOT
    ask = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ask.add_argument("--repo", type=Path, default=ROOT)
    ask.add_argument("--out", type=Path, default=ROOT / "model")
    ask = ask.parse_args()
    ROOT = ask.repo.resolve()
    now = set(tree("HEAD"))
    rows = list(csv.DictReader((ROOT / "TRIED.csv").open(encoding="utf-8")))
    blame = [l.split()[0].lstrip("^") for l in git("blame", "-s", "TRIED.csv").splitlines()][1:]
    full = {h: git("rev-parse", h).strip() for h in set(blame)}
    assert len(blame) == len(rows), "TRIED.csv has a row that spans lines"
    groups = collections.OrderedDict()
    for r, h in zip(rows, blame):
        groups.setdefault((r["step"].strip(), r["date"]), []).append((r, full[h]))
    runs, files = [], []

    def add(rid, name, date, page, commit, tried, results, basis_rows):
        names = {}
        if page:
            for p in sorted(named_in(page, now)):
                names[p] = "named in the write-up"
            text = (ROOT / page).read_text(encoding="utf-8")
            for plan in sorted(set(re.findall(r"[\w-]*PLAN[\w-]*\.md", text)) & now - {page}):
                stem = page.rsplit(".", 1)[0].replace("-RESULT", "").replace("-SCORE", "")
                if plan.startswith(stem) or stem in ("ROUND" + x for x in re.findall(r"\d+", plan)):
                    names.setdefault(plan, "the plan with the same name")
                    for p in sorted(named_in(plan, now)):
                        names.setdefault(p, "named in the plan")
            for sc in [p for p in names if p.endswith(".py")]:
                for p in sorted(written_by(sc, now)):
                    names.setdefault(p, f"named inside {sc}")
            names[page] = "is the write-up"
        else:
            for p in git("diff-tree", "--root", "--no-commit-id", "--name-only", "-r", commit).split("\n"):
                if p and role(p) in ("code", "result") and p not in SHARED:
                    names[p] = "saved together with the rows; may belong to another run in the same save"
        kinds = collections.Counter()
        for p in sorted(names):
            c, note = commit, ""
            if p not in tree(c):
                c, note = first_commit(p), "added to the repository after the result"
            if not c or p not in tree(c):
                continue
            kinds[role(p)] += 1
            files.append([rid, role(p), p, c[:10], tree(c)[p][:12], names[p], note, f"{WEB}/{c}/{p}"])
        sure = ("code and result linked" if page and kinds["code"] and kinds["result"] else
                "code or result not named" if page else "matched by save only")
        runs.append([rid, date, name, page, tried, len(basis_rows), results, commit[:10],
                     kinds["plan"], kinds["code"], kinds["result"], sure])

    seen = set()
    for i, ((step, date), v) in enumerate(groups.items(), 1):
        page = step if step in now else ""
        seen.add(page)
        nums = sorted(int(r["number"]) for r, _ in v)
        tried = spans(nums)
        commits = collections.Counter(c for _, c in v)
        commit = commits.most_common(1)[0][0]
        passed = collections.Counter(r["passed (yes/no)"].strip() or "blank" for r, _ in v)
        name = PLAIN_NAME.get(v[0][0]["number"], v[0][0]["what was tried"]) if len(v) == 1 else (page or f"step {step}")
        if page:                               # the save that brought the write-up itself, when it is later
            commit = commit if page in tree(commit) else first_commit(page)
        add(f"run-{i:03d}", name, date, page, commit, tried,
            "; ".join(f"{k}: {n}" for k, n in sorted(passed.items())), v)
    extra = sorted(p for p in now if "/" not in p and re.search(r"RESULT|^ROUND\d+", p) and p.endswith(".md")
                   and "PLAN" not in p and p not in seen and p != "RESULTS.md")
    skip = re.compile(r"PLAN|REVIEW|README|STATUS|SUMMARY|SOURCES|CORRECTIONS|LEDGER|HANDOFF|GAPS-ASK|EYECHECK")
    other = sorted(p for p in now if "/" not in p and p.endswith(".md") and p not in seen and p not in extra
                   and p != "PROOFS-NOT-RUN.md" and not skip.search(p)
                   and {"code", "result"} <= {role(x) for x in named_in(p, now)})
    for j, p in enumerate(extra + ["PROOFS-NOT-RUN.md"] + other, len(groups) + 1):
        c = first_commit(p)
        add(f"run-{j:03d}", p, git("show", "-s", "--format=%ad", "--date=short", c).strip(), p, c, "",
            "no row matched; may repeat an early step above" if p in other else "no row in TRIED.csv", [])
    out = ask.out
    out.mkdir(exist_ok=True)
    for name, head, data in (
            ("runs.csv", ["run_id", "date", "what", "write_up", "tried_rows", "number_of_tries", "passed",
                          "version", "plans", "code_files", "result_files", "how_complete"], runs),
            ("run_files.csv", ["run_id", "role", "path", "version", "fingerprint", "link_basis", "note", "link"],
             files)):
        with (out / name).open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(data)
    ids = {r[0] for r in runs}
    assert all(f[0] in ids for f in files) and sum(r[5] for r in runs) == len(rows)
    print(len(runs), "runs;", len(files), "file links;", collections.Counter(r[-1] for r in runs))
    print("tries covered:", sum(r[5] for r in runs), "of", len(rows), "; pages with no TRIED row:", len(extra), "; other write-ups with code and results:", len(other))
    print("not complete:", [(r[0], r[3] or r[2][:30], r[9], r[10]) for r in runs if r[-1] != "code and result linked"])
    used = {f[2] for f in files}
    print("scripts linked to no run:", sum(p.startswith("src/") and p.endswith(".py") and p not in used for p in now))
    print("result files linked to no run:", sum(p.startswith("results/") and p not in used for p in now))


if __name__ == "__main__":
    main()
