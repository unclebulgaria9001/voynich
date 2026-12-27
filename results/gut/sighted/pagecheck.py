"""Round 16, sighted half: plain counts used to check the models' close readings of single pages.

Open pages only (loader.load()). Plain counts, no tests. Run:
    cd C:/projects/voynich && python -I <this file>
Writes pagecheck.json beside this file.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load, glyphs  # noqa: E402

pages = {p.name: p for p in load()}
R = {}


def paras(name):
    """Paragraphs on a page as lists of lines (P lines only)."""
    out = []
    for l in pages[name].lines:
        if l.kind[:1] != "P" or not l.words:
            continue
        if l.starts_paragraph or not out:
            out.append([])
        out[-1].append(l)
    return out


for n in ["f1r", "f1v", "f2r", "f3r", "f66r", "f75r", "f78r", "f88r", "f89r1", "f103r", "f104r", "f85r2", "f67r1"]:
    ps = paras(n)
    R[n] = {"paragraphs": len(ps), "lines_per_paragraph": [len(p) for p in ps],
            "first_words": [p[0].words[0] for p in ps],
            "last_words": [p[-1].words[-1] for p in ps],
            "label_lines": [(l.kind, " ".join(l.words)) for l in pages[n].lines if l.kind[:1] == "L"][:12]}

# f103r details
w103 = [w for l in pages["f103r"].lines for w in l.words]
c103 = Counter(w103)
R["f103r word counts"] = {w: c103[w] for w in ["qokeey", "shedy", "chedy", "okeey", "qokain", "qokaiin"]}
R["f103r words"] = len(w103)
R["f103r lines ending in a word ending m"] = sum(1 for l in pages["f103r"].lines if l.words and l.words[-1].endswith("m"))
R["f103r lines"] = sum(1 for l in pages["f103r"].lines if l.words)
starts = Counter(" ".join(l.words[:2]) for p in pages.values() if p.section == "stars" for l in p.lines if len(l.words) >= 2)
R["starred pages: lines opening 'daiin shey' / 'saiin shey' / 'dain shey'"] = {k: starts[k] for k in ["daiin shey", "saiin shey", "dain shey"]}
R["starred pages: lines"] = sum(1 for p in pages.values() if p.section == "stars" for l in p.lines if l.words)
R["f103r lines opening 'daiin shey' / 'saiin shey' / 'dain shey'"] = sum(
    1 for l in pages["f103r"].lines if " ".join(l.words[:2]) in ("daiin shey", "saiin shey", "dain shey"))

# starred pages: first words of paragraphs by first sign
sf = [p0[0].words[0] for n, pg in pages.items() if pg.section == "stars" for p0 in paras(n)]
R["starred pages: paragraph first words by first sign"] = Counter(w[0] for w in sf).most_common()
R["starred pages: paragraph last words ending m"] = f"{sum(1 for n, pg in pages.items() if pg.section == 'stars' for p0 in paras(n) if p0[-1].words[-1].endswith('m'))}/{len(sf)}"

# f78r: lines with qokedy or qokain
l78 = [l for l in pages["f78r"].lines if l.kind[:1] == "P"]
R["f78r paragraph lines containing qokedy or qokain"] = f"{sum(1 for l in l78 if 'qokedy' in l.words or 'qokain' in l.words)}/{len(l78)}"

# f75r: is 'qolshedy' or 'palshedy' on the page; runs of qok..edy words
w75 = [w for l in pages["f75r"].lines for w in l.words]
R["f75r has qolshedy / palshedy / pcheykeeor count"] = ["qolshedy" in w75, "palshedy" in w75, w75.count("pcheykeeor")]
best = 0
for l in pages["f75r"].lines:
    run = 0
    for w in l.words:
        run = run + 1 if (w.startswith("qok") and w.endswith("edy")) else 0
        best = max(best, run)
R["f75r longest run of qok...edy words in one line"] = best

# f57v ring of single signs
for l in pages["f57v"].lines:
    if l.number == "3":
        signs = [s for w in l.words for s in glyphs(w)]
        R["f57v ring 2: signs"] = len(signs)
        R["f57v ring 2: as typed"] = " ".join(l.words)
        R["f57v ring 2: rare-sign characters"] = sum(1 for s in signs if ord(s[0]) >= 0xE000)

# f70v2 labels
lab = [l.words for l in pages["f70v2"].lines if l.kind[:1] == "L"]
R["f70v2 label lines"] = len(lab)
R["f70v2 label lines whose first word starts ot or ok"] = sum(1 for w in lab if w and w[0].startswith(("ot", "ok")))
lab71 = [l for l in pages["f71r"].lines if l.kind[:1] == "L"]
R["f71r label groups (between ring lines)"] = []
grp = 0
for l in pages["f71r"].lines:
    if l.kind[:1] == "C":
        if grp:
            R["f71r label groups (between ring lines)"].append(grp)
        grp = 0
    else:
        grp += 1
if grp:
    R["f71r label groups (between ring lines)"].append(grp)
R["f68r1 star labels (Ls)"] = sum(1 for l in pages["f68r1"].lines if l.kind == "Ls")
R["f68r1 star labels starting o"] = sum(1 for l in pages["f68r1"].lines if l.kind == "Ls" and l.words[0].startswith("o"))
R["f67r1 radius labels (R)"] = sum(1 for l in pages["f67r1"].lines if l.kind[:1] == "R")
R["f1v chol by paragraph"] = [sum(l.words.count("chol") for l in p) for p in paras("f1v")]
R["fRos label words starting op or of"] = sum(1 for l in pages["fRos"].lines if l.kind[:1] == "L" for w in l.words if w.startswith(("op", "of")))

Path(__file__).with_name("pagecheck.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")
for k, v in R.items():
    print(k, "=>", v)
