"""Round 72 on the book, as exploration through the door: every cut of the grid, the onion, and keys, beside no-message twins.

The typed text goes from the door straight into the twin maker and the engine through pipes. Nothing of it is written to
disk: signs are arbitrary small numbers, and the engine prints figures only.

    python -X utf8 src/round72_real.py TWINS THREADS SEED OUT_NAME
"""
import glob
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import book
import runlog

WHY = "Round 72 exploration: cut the sign stream in every way of the grid, peel layers, try keys, beside no-message twins; figures only"
TALL = "tkpf"
KINDS = {}


def stream(pages):
    ids, out, sheets, sections = {}, ["B book"], {}, {}
    for n, p in enumerate(pages):
        sheet = sheets.setdefault((p.quire, p.bifolio), len(sheets))
        sect = sections.setdefault(p.section or "-", len(sections))
        style = {"A": 0, "B": 1}.get(p.language or "", 2)
        out.append(f"P {n} {style} {sheet} {sect} 0")
        for l in p.lines:
            words = [".".join(str(ids.setdefault(c, len(ids))) for c in w) for w in l.words if w]
            if words:
                out.append(f"L {KINDS.setdefault(l.kind[0], len(KINDS))} " + " ".join(words))
    out.append("E")
    return "\n".join(out) + "\n", ids, len(sheets)


def main():
    twins, threads, seed, name = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    out = ROOT / "work/par/r72/real"
    out.mkdir(parents=True, exist_ok=True)
    engine = sorted(glob.glob(str(ROOT / "work/par/r72/build/engine_*.exe")), key=lambda f: Path(f).stat().st_mtime)[-1]
    with runlog.start(kind="exploration", reason=WHY, seed=None):
        pages = book.read(purpose="exploration", why=WHY, pages="all", copy="ZL3b", line_kinds="all", loose_text=False,
                          spaces="split", give="words")
        text, ids, sheets = stream(pages)
    tall = ", ".join(str(ids[c]) for c in TALL if c in ids)
    spec = out / f"{name}.spec"
    spec.write_text(f"threads = {threads}\norders = page,reversed,pairs,period3,period4\nmarkers = auto8\nclass = {tall}\n", encoding="utf-8")
    print("pages", len(pages), "signs kinds", len(ids), "sheets", sheets, "line kinds", len(KINDS), "engine", Path(engine).name, flush=True)
    low = 0x00004000                                                   # below-normal priority
    tw = subprocess.Popen([sys.executable, "-X", "utf8", "-I", str(ROOT / "src/round72_chunks.py"), "engine-twins", str(twins), str(seed)],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=open(out / f"{name}.twins.err", "w"), creationflags=low, cwd=ROOT)
    with open(out / f"{name}.jsonl", "w", encoding="utf-8") as f, open(out / f"{name}.err", "w", encoding="utf-8") as e:
        en = subprocess.Popen([engine, "--spec", str(spec), "--tables", str(ROOT / "work/par/r72/tables"), "--threads", str(threads)],
                              stdin=tw.stdout, stdout=f, stderr=e, creationflags=low, cwd=ROOT)
        tw.stdout.close()
        tw.stdin.write(text.encode("utf-8"))
        tw.stdin.close()
        del text
        code = en.wait()
    (out / f"{name}.exit").write_text(f"engine {code} twins {tw.wait()}\n", encoding="utf-8")
    print("done", code, flush=True)


if __name__ == "__main__":
    main()
