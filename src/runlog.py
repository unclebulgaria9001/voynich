"""Write one small record for every start of a program, BEFORE it reads anything.

    import runlog
    with runlog.start(kind="test", plan="PARAEND-PLAN.md", seed=408, real=True) as run:
        ...                                  # read through book.read, work, write results
        run.result("results/x.json")
        run.counted_tests, run.reported_figures = 1, 11
        run.verdicts = {"claim 1": "nothing"}

The file is runs/<UTC start>-<script>-<4 letters of the script's fingerprint>.json. Its state is "started", then
"finished" or "crashed". A program that is killed outright stays "started".

Run-once guard: a planned test on the real book (kind="test", real=True) is refused when ANY real run file exists for
its plan, crashed and unfinished ones too. A plan is known by its path and by its fingerprint.

No user names or machine paths are written. A path outside the repository is cut down to its last part.
"""
import datetime
import getpass
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import time
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"
KINDS = ("test", "exploration", "lookup", "build", "card")
LIBRARIES = ("numpy", "scipy", "pillow", "matplotlib", "pandas", "scikit-learn")
MACHINE_PATH = re.compile(r"""(?:\b[A-Za-z]:[\\/]|\\\\|(?<![\w.])/(?:[a-z]/|home/|Users/|tmp/|mnt/))[^\s"',;]*""")

_current = None


class AlreadyRun(PermissionError):
    pass


def now():
    return datetime.datetime.now(datetime.timezone.utc)


def fingerprint(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def relative(path):
    """Path from the top of the repository; None if the file is not in it."""
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return None


def clean(text):
    """One line, with machine paths cut down to their last part and the user name taken out."""
    text = " ".join(str(text).split())
    text = MACHINE_PATH.sub(lambda m: "<outside>/" + re.split(r"[\\/]", m.group().rstrip("\\/"))[-1], text)
    user = getpass.getuser()
    return re.sub(re.escape(user), "<user>", text, flags=re.I) if len(user) > 2 else text


def script():
    """(name, fingerprint) of the program that was started."""
    file = getattr(sys.modules.get("__main__"), "__file__", None)
    if not file or not Path(file).is_file():
        return "interactive", ""
    return relative(file) or "<outside>/" + clean(Path(file).name), fingerprint(file)


def modules():
    """Every project file loaded so far, with its fingerprint."""
    found = {}
    for module in list(sys.modules.values()):
        file = getattr(module, "__file__", None)
        if file and Path(file).is_file():
            name = relative(file)
            if name:
                found[name] = fingerprint(file)
    return dict(sorted(found.items()))


def git(*args):
    try:
        out = subprocess.run(["git", "--no-optional-locks", *args], cwd=ROOT, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return out.stdout if out.returncode == 0 else None


def libraries():
    found = {}
    for name in LIBRARIES:
        try:
            found[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            pass
    return found


def run_files():
    """All run records, as (path, contents). A broken one stops everything: it may be hiding a run."""
    return [(p, json.loads(p.read_text(encoding="utf-8"))) for p in sorted(RUNS.glob("*.json"))]


def real_runs(plan):
    """Names of the real runs on record for this plan, whatever became of them."""
    path = _plan_path(plan)
    same = {relative(path).lower(), fingerprint(path)}
    return [d["run"] for _, d in run_files()
            if d["real"] and same & {(d["plan"] or "").lower(), d["plan_fingerprint"]}]


def _plan_path(plan):
    path = ROOT / plan
    if not path.is_file() or not relative(path):
        raise FileNotFoundError(f"the plan must be a file in this repository: {clean(plan)}")
    return path


def current():
    return _current


class Run:
    def __init__(self, path, record):
        self.path, self.record = path, record
        self.name = record["run"]
        self.counted_tests = self.reported_figures = None
        self.verdicts = {}
        self._results = []

    def result(self, path):
        """Name a result file. Its fingerprint is taken when the run ends."""
        path = Path(path) if Path(path).is_absolute() else ROOT / path
        if not relative(path):
            raise ValueError("a result file must be inside the repository")
        self._results.append(path)
        return path

    def _save(self):
        spare = self.path.with_suffix(".part")
        spare.write_text(json.dumps(self.record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        os.replace(spare, self.path)

    def _end(self, state, error=None):
        self.record.update(
            state=state, ended=now().isoformat(timespec="seconds"), error=error, modules=modules(),
            result_files=[{"path": relative(p), "fingerprint": fingerprint(p) if p.is_file() else None}
                          for p in self._results],
            counted_tests=self.counted_tests, reported_figures=self.reported_figures, verdicts=self.verdicts)
        self._save()

    def __enter__(self):
        return self

    def __exit__(self, kind, error, trace):
        global _current
        try:
            stopped_well = kind is None or (kind is SystemExit and error.code in (None, 0))
            # only the kind of error is kept: its message could hold a path or a word of the book
            self._end("finished" if stopped_well else "crashed", None if stopped_well else kind.__name__)
        finally:
            _current = None
        return False


def start(*, kind, seed, plan=None, reason=None, real=False):
    """Write the run file and return the Run. Call it before the first read.

    kind: one of KINDS. seed: the seed, or None if nothing is random. plan: path from the top of the repository.
    real: True when this run measures the real book for a plan. A proof on made-up books is real=False.
    """
    global _current
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}")
    if _current:
        raise RuntimeError("a run is already open in this program")
    if kind == "test" and not plan:
        raise ValueError("a planned test needs its plan file")
    if not plan and len(reason or "") < 15:
        raise ValueError("give the plan, or a written reason of 15 letters or more")
    path = _plan_path(plan) if plan else None
    guarded = kind == "test" and real
    if guarded and real_runs(plan):
        raise AlreadyRun(f"a real run is already on record for {relative(path)}: {real_runs(plan)}")
    name, print_ = script()
    changes = git("status", "--porcelain")
    record = {
        "run": None, "state": "started", "started": None, "ended": None, "error": None,
        "kind": kind, "real": bool(real), "reason": clean(reason) if reason else None,
        "script": name, "script_fingerprint": print_, "modules": modules(),
        "repository_version": (git("rev-parse", "HEAD") or "").strip() or None,
        "unsaved_changes": None if changes is None else bool(changes.strip()),
        "command_line": [clean(a) for a in [name, *sys.argv[1:]]], "seed": seed,
        "plan": relative(path) if path else None, "plan_fingerprint": fingerprint(path) if path else None,
        "python": platform.python_version(), "libraries": libraries(),
        "result_files": [], "counted_tests": None, "reported_figures": None, "verdicts": {}}
    RUNS.mkdir(exist_ok=True)
    while True:
        moment = now()
        record["started"] = moment.isoformat(timespec="seconds")
        record["run"] = f"{moment:%Y%m%dT%H%M%SZ}-{re.sub(r'[^A-Za-z0-9_-]', '_', Path(name).stem)}-{print_[:4] or 'none'}"
        file = RUNS / (record["run"] + ".json")
        try:
            with file.open("x", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(record, indent=1, ensure_ascii=False) + "\n")
            break
        except FileExistsError:           # the same program was started in the same second
            time.sleep(0.3)
    run = Run(file, record)
    if guarded and real_runs(plan) != [run.name]:      # two programs passed the guard at the same moment
        run._end("crashed", "AlreadyRun")
        raise AlreadyRun(f"another real run of {relative(path)} started at the same moment")
    _current = run
    return run
