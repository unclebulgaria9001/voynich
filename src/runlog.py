"""Write one small record for every start of a program, BEFORE it reads anything, and keep the log of reads.

    import book, runlog
    reads = dict(pages="all", copy="ZL3b", line_kinds=["P0", "P1"], loose_text=False, spaces="split", give="words")
    with runlog.start(kind="test", plan="NEW-PLAN.md", seed=408, real=True, reads=reads) as run:
        pages = book.read(purpose="test", why="NEW-PLAN.md", **reads)
        run.result("results/x.json")
        run.counted_tests, run.reported_figures = 1, 11
        run.verdicts = {"claim 1": "nothing"}

The file is runs/<UTC start>-<script>-<4 letters of the script's fingerprint>.json. Its state is "started", then
"finished" or "crashed". A program that is killed outright stays "started".

Run-once guard: a planned test on the real book (kind="test", real=True) is refused when ANY real run is on record for
its plan: a run file (crashed and unfinished ones too), a line in logs/reads.log, or a run from before this recorder
(runs/old_runs.json, made by src/old_runs.py). Two plans are the same plan if they share a path, a fingerprint, a
fingerprint of the bare text (letters and digits only), or a plan id. A plan that is nearly the same text as an older
one starts with a warning, and the record names the older one.

A plan for a real test or a lookup must hold these two lines near its top:
    Status: published
    Plan id: some-short-name

One plan has one set of read settings. They are declared in `reads` at the start, and the door allows nothing else.

No user names, machine paths or typed words are written: paths are cut down to their last part, words become <word>.
logs/reads.log is only ever added to. Each line ends with a fingerprint of itself and the line before, so a line that
was changed or taken out shows (check_log). Each run record keeps the state of the log when the run ended.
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
import warnings
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"
OLD_RUNS = RUNS / "old_runs.json"
KINDS = ("test", "exploration", "lookup", "build", "card", "self-check")
LOG = ROOT / "logs/reads.log"
LOG_COLUMNS = ("time", "run", "script", "script_fingerprint", "plan_or_reason", "purpose", "pages_asked", "copy",
               "line_kinds", "loose_text", "spaces", "gives", "pages_returned", "chain")
CHAIN_STARTS = "# chain starts: from here each line ends with a fingerprint of itself and the line before"
NEAR = 0.5                         # share of five-word runs in common that makes a near copy
LIBRARIES = ("numpy", "scipy", "pillow", "matplotlib", "pandas", "scikit-learn")
MACHINE_PATH = re.compile(r"""(?:\b[A-Za-z]:[\\/]|\\\\|(?<![\w.])/(?:[a-z]/|home/|Users/|tmp/|mnt/))[^\s"',;]*""")

_current = None


class AlreadyRun(PermissionError):
    pass


def now():
    return datetime.datetime.now(datetime.timezone.utc)


def fingerprint_of(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(path):
    return fingerprint_of(Path(path).read_bytes())


def relative(path):
    """Path from the top of the repository; None if the file is not in it."""
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except (ValueError, OSError):
        return None


def clean(text):
    """One line, with machine paths cut down to their last part and the user name taken out."""
    text = " ".join(str(text).split())
    text = MACHINE_PATH.sub(lambda m: "<outside>/" + re.split(r"[\\/]", m.group().rstrip("\\/"))[-1], text)
    user = getpass.getuser()
    return re.sub(re.escape(user), "<user>", text, flags=re.I) if len(user) > 2 else text


def mask(value):
    """The same value with every typed word turned into <word>. The words themselves stay inside the door."""
    import book
    if isinstance(value, dict):
        return {book.mask(clean(k)): mask(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [mask(v) for v in value]
    return book.mask(clean(value)) if isinstance(value, str) else value


def script():
    """(name, fingerprint) of the program that was started; under a test runner, of the test file."""
    file = getattr(sys.modules.get("__main__"), "__file__", None)
    if not file or not Path(file).is_file():
        return "interactive", ""
    if Path(file).parent.name in ("pytest", "unittest"):
        frame = sys._getframe()
        while frame:                           # the outermost project file on the way here
            name = relative(frame.f_code.co_filename)
            if name and name not in ("src/runlog.py", "src/book.py") and (ROOT / name).is_file():
                file = ROOT / name
            frame = frame.f_back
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


# ------------------------------------------------------------------ the read log

def _chain(before, line):
    return hashlib.sha256((before + "\n" + line).encode("utf-8")).hexdigest()[:32]


def _all_before(lines):
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:32]


def _log_lines():
    return LOG.read_text(encoding="utf-8").splitlines() if LOG.exists() else []


def add_to_log(row):
    """Add one line to logs/reads.log, chained to the line before it. The only function that writes there."""
    line = "\t".join(" ".join(str(cell).split()) for cell in row)
    LOG.parent.mkdir(exist_ok=True)
    lock, waited = LOG.with_suffix(".lock"), 0
    while True:                                # one writer at a time, or two lines would claim the same place
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
            break
        except (FileExistsError, PermissionError):
            waited += 1
            if waited > 300:
                raise RuntimeError("logs/reads.lock has been there for 30 seconds: a program died while writing")
            time.sleep(0.1)
    try:
        lines, new = _log_lines(), []
        if not any(l.startswith(CHAIN_STARTS) for l in lines):
            before, names = _all_before(lines), "# " + "\t".join(LOG_COLUMNS)
            new += [f"{CHAIN_STARTS}\t{before}", names + "\t" + _chain(before, names)]
        before = (new or lines)[-1].rsplit("\t", 1)[1]
        new.append(line + "\t" + _chain(before, line))
        with LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write("".join(l + "\n" for l in new))
    finally:
        lock.unlink()


def chain_faults(lines):
    """Places where the lines of a read log do not follow each other."""
    starts = [n for n, l in enumerate(lines) if l.startswith(CHAIN_STARTS)]
    if len(starts) != 1:
        return ["the log has no single place where the chain starts"]
    at, before, bad = starts[0], lines[starts[0]].rsplit("\t", 1)[1], []
    if before != _all_before(lines[:at]):
        bad.append("a line from before the chain was changed or taken out")
    for n, l in enumerate(lines[at + 1:], at + 2):
        text, _, link = l.rpartition("\t")
        if link != _chain(before, text):
            bad.append(f"line {n} does not follow the line before it")
        before = link
    return bad


def check_log():
    """Problems in logs/reads.log, and between it and the run records, as sentences. Empty means none."""
    lines = _log_lines()
    bad = chain_faults(lines)
    names = {r["run"] for _, r in run_files()} | {"no run", "spare run"}
    for n, l in enumerate(lines[1:], 2):
        if not l.startswith("#") and l.split("\t")[1] not in names:
            bad.append(f"line {n} names a run with no record: {l.split(chr(9))[1]}")
    for _, r in run_files():
        end = r.get("log_at_end")
        if end and (len(lines) < end["lines"] or not lines[end["lines"] - 1].endswith(end["chain"])):
            bad.append(f"the log no longer holds what it held at the end of {r['run']}")
    return bad


def _log_state():
    lines = _log_lines()
    return {"lines": len(lines), "chain": lines[-1].rsplit("\t", 1)[1]} if lines else None


# ------------------------------------------------------------------ plans

def plan_marks(data):
    """Everything a plan is known by, from its bytes."""
    text = data.decode("utf-8", errors="replace")
    words = re.findall(r"[^\W_]+", text.lower())
    fives = {hashlib.sha256(" ".join(words[i:i + 5]).encode("utf-8")).hexdigest()[:12] for i in range(len(words) - 4)}
    named = re.search(r"^\W*plan id\W+([\w.-]+)", text, re.I | re.M)
    return {"fingerprint": fingerprint_of(data),
            "text_fingerprint": fingerprint_of("".join(words).encode("utf-8")),
            "plan_id": named.group(1).lower().strip("._-") if named else None,
            "sketch": sorted(fives)[:64]}          # a sample of its five-word runs, to find near copies


def same_plan(a, b):
    return any(a.get(k) and a.get(k) == b.get(k) for k in ("fingerprint", "text_fingerprint", "plan_id"))


def likeness(a, b):
    """Share of five-word runs two plans have in common, worked out from their samples. 0 to 1."""
    a, b = set(a.get("sketch") or ()), set(b.get("sketch") or ())
    sample = sorted(a | b)[:64]
    return len(set(sample) & a & b) / len(sample) if sample else 0.0


def is_published(text):
    return bool(re.search(r"status\W+published\b", "\n".join(text.splitlines()[:40]), re.I))


def run_files(folder=None):
    """All run records, as (path, contents). A broken one stops everything: it may be hiding a run."""
    return [(p, json.loads(p.read_text(encoding="utf-8"))) for p in sorted((folder or RUNS).glob("*.json"))
            if p.name != OLD_RUNS.name]


def _known(folder=None):
    """(name of the run, is it real, plan path, plan marks, read settings) for every run with a plan."""
    for _, r in run_files(folder):
        if r["plan"]:
            yield r["run"], r["real"], r["plan"], r.get("plan_marks") or {"fingerprint": r["plan_fingerprint"]}, r.get("reads")
    if not OLD_RUNS.is_file():
        raise FileNotFoundError("runs/old_runs.json is missing, so the guard would not know the old runs: run src/old_runs.py")
    for p in json.loads(OLD_RUNS.read_text(encoding="utf-8"))["plans"]:
        for v in p["versions"] or [{}]:
            yield "old " + ", ".join(p["runs"]), True, p["plan"], {**v, "plan_id": p["plan_id"]}, None


def _plan_path(plan):
    path = ROOT / plan
    if not path.is_file() or not relative(path):
        raise FileNotFoundError(f"the plan must be a file in this repository: {clean(plan)}")
    return path


def real_runs(plan, folder=None):
    """Names of the real runs on record for this plan, whatever became of them."""
    path = _plan_path(plan)
    name, marks = relative(path).lower(), plan_marks(path.read_bytes())
    found = {run for run, real, at, m, _ in _known(folder) if real and (at.lower() == name or same_plan(marks, m))}
    if folder is None:                         # a run whose record was deleted still shows in the log
        for l in _log_lines():
            cells = l.split("\t")
            if len(cells) > 5 and cells[5] == "test" and cells[4].lower() == name:
                found.add(cells[1])
    return sorted(found)


def near_copies(plan, folder=None):
    """Other plans on record that this one is nearly a copy of: [(path, likeness)]."""
    path = _plan_path(plan)
    marks, best = plan_marks(path.read_bytes()), {}
    for _, _, at, m, _ in _known(folder):
        share = round(likeness(marks, m), 2)
        if at.lower() != relative(path).lower() and share >= NEAR:
            best[at] = max(best.get(at, 0), share)
    return sorted(best.items())


# ------------------------------------------------------------------ the run record

def current():
    return _current


class Run:
    def __init__(self, path, record):
        self.path, self.record = path, record
        self.name = record["run"]
        self.spare = path.parent != RUNS        # a self-check's run in a spare folder: the door gives it nothing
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
            result_files=[{"path": mask(relative(p)), "fingerprint": fingerprint(p) if p.is_file() else None}
                          for p in self._results],
            counted_tests=self.counted_tests, reported_figures=self.reported_figures, verdicts=mask(self.verdicts))
        self.record["log_at_end"] = None if self.spare else _log_state()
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


def start(*, kind, seed, plan=None, reason=None, real=False, reads=None, _folder=None):
    """Write the run file and return the Run. Call it before the first read.

    kind: one of KINDS. seed: the seed, or None if nothing is random. plan: path from the top of the repository.
    real: True when this run measures the real book for a plan. A proof on made-up books is real=False, and the door
          gives it nothing.
    reads: the one set of settings the door will accept, for a real test or a lookup: every argument of book.read or
          book.ink except purpose and why (for book.ink, add give="ink").
    _folder: for the self-checks only. A run kept there can read nothing.
    """
    global _current
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}")
    if _current:
        raise RuntimeError("a run is already open in this program")
    if kind in ("test", "lookup") and not plan:
        raise ValueError(f"a {kind} needs its plan file")
    if real and kind != "test":
        raise ValueError("only a planned test can be real=True")
    if not plan and len(reason or "") < 15:
        raise ValueError("give the plan, or a written reason of 15 letters or more")
    _folder = Path(_folder) if _folder else None
    path = _plan_path(plan) if plan else None
    guarded = kind == "test" and real
    marks, near = (plan_marks(path.read_bytes()), near_copies(plan, _folder)) if path else (None, [])
    if guarded and real_runs(plan, _folder):
        raise AlreadyRun(f"a real run is already on record for {relative(path)}: {real_runs(plan, _folder)}")
    if guarded or kind == "lookup":
        if not is_published(path.read_text(encoding="utf-8")) or not marks["plan_id"]:
            raise PermissionError("the plan needs the lines 'Status: published' and 'Plan id: ...' near its top")
        if not reads:
            raise ValueError("declare the read settings of this plan in reads=")
    if reads:
        reads = json.loads(json.dumps(reads))
        if path:
            for run, _, at, m, earlier in _known(_folder):
                if earlier and earlier != reads and (at == relative(path) or same_plan(marks, m)):
                    raise PermissionError(f"this plan is tied to the read settings of {run}")
    for other, share in near:
        warnings.warn(f"{relative(path)} is nearly the same text as {other} (likeness {share})", stacklevel=2)
    name, print_ = script()
    changes = git("status", "--porcelain")
    record = {
        "run": None, "state": "started", "started": None, "ended": None, "error": None,
        "kind": kind, "real": bool(real), "reason": None,
        "script": name, "script_fingerprint": print_, "modules": modules(),
        "repository_version": (git("rev-parse", "HEAD") or "").strip() or None,
        "unsaved_changes": None if changes is None else bool(changes.strip()),
        "command_line": [name], "seed": seed,
        "plan": relative(path) if path else None, "plan_fingerprint": fingerprint(path) if path else None,
        "plan_marks": marks, "near_copies": [list(n) for n in near], "reads": reads,
        "python": platform.python_version(), "libraries": libraries(),
        "result_files": [], "counted_tests": None, "reported_figures": None, "verdicts": {}}
    folder = _folder or RUNS
    folder.mkdir(exist_ok=True)
    while True:
        moment = now()
        record["started"] = moment.isoformat(timespec="seconds")
        record["run"] = f"{moment:%Y%m%dT%H%M%SZ}-{re.sub(r'[^A-Za-z0-9_-]', '_', Path(name).stem)}-{print_[:4] or 'none'}"
        file = folder / (record["run"] + ".json")
        try:
            with file.open("x", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(record, indent=1, ensure_ascii=False) + "\n")
            break
        except FileExistsError:           # the same program was started in the same second
            time.sleep(0.3)
    run = Run(file, record)
    if guarded and real_runs(plan, _folder) != [run.name]:      # two programs passed the guard at the same moment
        run._end("crashed", "AlreadyRun")
        raise AlreadyRun(f"another real run of {relative(path)} started at the same moment")
    _current = run
    # Free text is written only now: comparing it with the typed words is a read, and the record comes before any read.
    record["reason"] = mask(reason) if reason else None
    record["command_line"] = [name, *mask(sys.argv[1:])]
    run._save()
    return run
