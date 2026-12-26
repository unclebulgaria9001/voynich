"""Music test (MUSIC-PLAN.md, part A): turn GregoBase chant (gabc) into sign streams in six encodings.

    python -I src/music_make.py <path to data/music/gregobase/raw>     # writes results/music_texts.json

Every choice follows MUSIC-PLAN.md and results/music_plan.json, frozen before this was written. The downloaded files are
untrusted data: they are only read as text and parsed here. No manuscript page is read by this script.

Output: for each chant kept, a list of syllables; each syllable is a list of neumes; each neume a list of notes
(scale degree, long or not). Bars are kept as phrase breaks. Encodings are made from this in music_run.py.
"""
import csv
import hashlib
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEED = 20261226
PITCH = "abcdefghijklm"
CLEF = re.compile(r"^(c|f)b?([1-4])$")
BARS = {",", ";", ":", "::", ";1", ";2", ";3", ";4", ";5", ";6", ",0", ",1", ",2", ",3", ",4", ",5", ",6", ":?", "`"}


def parse_bracket(code, clef):
    """One (...) group. Returns (neumes, bar, clef). neumes: list of lists of (degree, long)."""
    code = code.strip()
    if not code:
        return [], False, clef
    tokens = code.split()
    # clef change, alone or before notes
    neumes, cur, bar = [], [], False
    for tok in tokens:
        m = CLEF.match(tok)
        if m:
            clef = (m.group(1), int(m.group(2)))
            continue
        if tok.rstrip("0123456789?'") in (",", ";", ":", "::") or tok in BARS:
            bar = True
            continue
        if cur:
            neumes.append(cur)
            cur = []
        # inside one token: '/', '//' and '!' break neumes; a bar sign (, ; :) glued to notes is a bar and a break
        tok = re.sub(r"\[[^\]]*\]", "", tok)          # bracketed extras like [alt:...]
        if re.search(r"[,;:]", tok):
            bar = True
        for part in re.split(r"//|/|!|[,;:]+[0-9]?", tok):
            if cur:
                neumes.append(cur)
                cur = []
            i = 0
            while i < len(part):
                low = part[i].lower()
                if low in PITCH and clef is not None:
                    if i + 1 < len(part) and part[i + 1] in "xy#":
                        i += 2                           # an accidental (flat, natural, sharp), not a note
                        continue
                    pos = PITCH.index(low)
                    line = 2 * clef[1] + 1               # staff line n sits at letter index 2n+1 (d = line 1)
                    degree = pos - line + (0 if clef[0] == "c" else 3)
                    long_ = False
                    j = i + 1
                    while j < len(part) and part[j].lower() not in PITCH:
                        if part[j] in "._":
                            long_ = True
                        j += 1
                    cur.append((degree, long_))
                    i = j
                    continue
                i += 1
    if cur:
        neumes.append(cur)
    return neumes, bar, clef


def parse_gabc(text):
    """Returns (syllables, header). syllables: list of {"neumes": [...], "bar_after": bool}."""
    if "%%" in text:
        head, body = text.split("%%", 1)
    else:
        head, body = "", text
    body = re.sub(r"%[^\n]*", "", body)               # comments
    clef = None
    sylls = []
    for m in re.finditer(r"([^()]*)\(([^)]*)\)", body):
        neumes, bar, clef = parse_bracket(m.group(2), clef)
        if neumes:
            sylls.append({"neumes": [[list(n) for n in neu] for neu in neumes], "bar_after": False})
        if bar and sylls:
            sylls[-1]["bar_after"] = True
    return sylls, head


def main(raw):
    raw = Path(raw)
    csv.field_size_limit(10 ** 8)
    rows = list(csv.DictReader(open(raw / "csv" / "chants.csv", encoding="utf-8")))
    fields = list(rows[0].keys())
    copy_fields = [f for f in fields if "copyright" in f.lower()]
    seen_body, seen_inc, kept, dropped = set(), set(), [], {"copyright": 0, "duplicate": 0, "incipit": 0,
                                                             "no file": 0, "no notes": 0}
    for r in rows:
        if any(str(r.get(f, "")).strip() not in ("", "0", "False", "false", "None") for f in copy_fields):
            dropped["copyright"] += 1
            continue
        cid = r.get("id") or r.get("chant_id")
        path = raw / "gabc" / f"{int(cid):05d}.gabc"
        if not path.exists():
            dropped["no file"] += 1
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        body = text.split("%%", 1)[-1]
        h = hashlib.sha256(body.encode("utf-8")).hexdigest()
        if h in seen_body:
            dropped["duplicate"] += 1
            continue
        seen_body.add(h)
        inc = (str(r.get("incipit", "")).strip().lower(), str(r.get("office_part", "")).strip().lower())
        if inc[0] and inc in seen_inc:
            dropped["incipit"] += 1
            continue
        seen_inc.add(inc)
        sylls, _ = parse_gabc(text)
        if sum(len(n) for s in sylls for n in s["neumes"]) < 2:
            dropped["no notes"] += 1
            continue
        kept.append({"id": int(cid), "syllables": sylls})
    random.Random(SEED).shuffle(kept)
    out = {"fields": fields, "copyright fields": copy_fields, "chants": len(rows), "kept": len(kept),
           "dropped": dropped, "order seed": SEED, "data": kept}
    (ROOT / "results" / "music_texts.json").write_text(json.dumps(out), encoding="utf-8", newline="\n")
    print({k: v for k, v in out.items() if k != "data"})


if __name__ == "__main__":
    main(sys.argv[1])
