"""ENDSHAPE: the made-up books ("makers"). Nothing here reads a real last line.

The layout comes from src/paraend_core.real_layout() exactly as the earlier proof used it: open pages only, each
paragraph's line count and the widths of its NON-FINAL lines, and the manuscript's own word widths from
non-final lines. A made-up book is drawn page by page (pages drawn with replacement) until it holds at least
667 paragraphs of 3 or more lines, so the page structure (paragraphs sharing a page) is kept for measure M2.

Makers (the `kind` argument of make_book):
  free         the text simply runs out (paraend_sim.pour_cond);
  filler       a copyist who, when the last line would be short (one word or under half), stretches it to full
               (abbreviations written out, line fillers), with chance q_short; like the real scribes measured;
  steer        a copyist with a FIXED text who repacks the whole paragraph (every body line's room times f,
               f within 1-slack .. 1+slack, the f nearest 1 that works) when the ending would be bad;
  steer_late   the same, but only the last lines before the end are repacked (lines from n-3 on);
  steer_abbr   a copyist who repacks to avoid a too-short ending, and abbreviates the words of a full last line
               (at most a fifth of its signs) to make it less than full; word count kept;
  steer_tr     a copyist who repacks to avoid a too-short ending, plus the transcriber below;
  shape        a writer who stops mid-line: adds words to a too-short last line, or drops words from a full one;
               the lines above are untouched;
  shape_tr     a writer who only avoids too-short endings, plus a transcriber who misses the paragraph break after
               a full last line (with chance miss), so two paragraphs are typed as one;
  free_tr      free pour plus that transcriber.
A bad ending is a one-word last line, a last line under LO of the middle body width, or a full one (FULL).
Mixtures: mix = share of paragraphs made by the maker; the rest are free (or `other`).
"""
import random
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paraend_core import Stream, capacities, line_width, mean_slot_ms, real_layout  # noqa: E402
from paraend_sim import pour_cond  # noqa: E402
from endshape_core import FULL, ending  # noqa: E402

TARGET_PARAS = 667
LO = 0.3


def setup():
    """Open-page layouts grouped by page, the mean word slot, and the manuscript's own non-final word widths."""
    paras = real_layout()
    slot = mean_slot_ms(paras)
    pages = {}
    for p in paras:
        pages.setdefault(p["page"], []).append(p)
    pages = [v for v in pages.values() if any(p["n"] >= 3 for p in v)]
    words = [v for p in paras for v in p["word_widths"]]
    return pages, slot, words


def lay(words, caps, f_of_line):
    """Greedy layout of a fixed word list into lines of room caps[i] * f_of_line(i) (last room reused)."""
    lines, cur, i = [], [], 0
    for w in words:
        room = caps[min(i, len(caps) - 1)] * f_of_line(i)
        if cur and line_width(cur) + 1.0 + w > room:
            lines.append(cur)
            cur, i = [], i + 1
        cur.append(w)
    lines.append(cur)
    return lines


def bad_kind(lines):
    if len(lines) < 2:
        return None
    k, fill = ending(lines)
    if k == 1 or fill < LO:
        return "short"
    if fill >= FULL:
        return "full"
    return None


def steer(lines, caps, slack, late, avoid=("short", "full")):
    """Repack a fixed paragraph to avoid a bad ending (the kinds in `avoid`). Tries packing factors nearest 1
    first; if none within the slack works, the paragraph is left as it was."""
    words = [w for l in lines for w in l]
    n0 = len(lines)
    start = max(n0 - 3, 0) if late else 0
    steps = [1 + s * slack / 10 for k in range(1, 11) for s in (k, -k)]
    for f in steps:
        new = lay(words, caps, lambda i, f=f: f if i >= start else 1.0)
        if len(new) >= 2 and bad_kind(new) not in avoid:
            return new
    return lines


def abbreviate(lines, most=0.2):
    """Copyist shortens a full last line by abbreviating its words (signs dropped, word count kept), by at most
    `most` of its sign width. Used by steer_abbr."""
    k, fill = ending(lines)
    med = st.median([line_width(l) for l in lines[:-1]])
    last = lines[-1]
    target = 0.88 * med
    spaces = len(last) - 1
    signs = line_width(last) - spaces
    need = line_width(last) - target
    if need > 0 and need <= most * signs:
        f = (signs - need) / signs
        return lines[:-1] + [[w * f for w in last]]
    return lines


def shape(lines, caps, stream, fix_short, fix_full):
    """Writer adds words to a too-short last line or drops words from a full one. Lines above untouched."""
    lines = [list(l) for l in lines]
    room = caps[min(len(lines) - 1, len(caps) - 1)]
    kind = bad_kind(lines)
    if kind == "short" and fix_short:
        for _ in range(30):
            w = stream.next()
            if line_width(lines[-1]) + 1.0 + w > room:
                break
            lines[-1].append(w)
            if bad_kind(lines) is None:
                break
    elif kind == "full" and fix_full:
        while bad_kind(lines) == "full" and len(lines[-1]) > 2:
            lines[-1].pop()
    return lines


def fill_up(lines, cut=0.5):
    """Filler copyist: a short last line is stretched to full (sign widths scaled; word count kept)."""
    k, fill = ending(lines)
    if k == 1 or fill < cut:
        med = st.median([line_width(l) for l in lines[:-1]])
        target = 0.95 * med
        last = lines[-1]
        extra = target - line_width(last)
        if extra > 0:
            add = extra / len(last)
            lines = lines[:-1] + [[w + add for w in last]]
    return lines


def make_book(kind, seed, q_short=1.0, q_full=1.0, slack=0.06, miss=0.0, mix=1.0, other="free", setup_=None,
              miss_cut=FULL, lastroom="own"):
    """One made-up book. Returns a list of pages; each page a list of paragraphs (lists of lines of widths).
    lastroom="page": a layout check - the last line's room is the page's typical room instead of the room of the
    paragraph's own line above (as when a paragraph squeezed beside a drawing ends below it)."""
    pages, slot, words = setup_ or setup()
    rng = random.Random(seed)
    stream = Stream(words, rng)
    book, count = [], 0
    while count < TARGET_PARAS:
        page = rng.choice(pages)
        made = []
        page_room = st.median([w for p in page for w in p["nonfinal"]] or [1.0]) + slot / 2
        for p in page:
            caps = capacities(p, slot, rng)
            if lastroom == "page":
                caps[-1] = page_room
            if p["n"] < 2:
                made.append([[stream.next()]])
                continue
            lines = pour_cond(caps, p["n"], stream, 1.0, rng)
            k = kind if rng.random() < mix else other
            bk = bad_kind(lines)
            if k == "filler":
                if rng.random() < q_short:
                    lines = fill_up(lines)
            elif k in ("steer", "steer_late") and bk:
                if rng.random() < (q_short if bk == "short" else q_full):
                    lines = steer(lines, caps, slack, k == "steer_late")
            elif k in ("steer_abbr", "steer_tr") and bk:
                if bk == "short" and rng.random() < q_short:
                    lines = steer(lines, caps, slack, False, avoid=("short",))
                if k == "steer_abbr" and bad_kind(lines) == "full" and rng.random() < q_full:
                    lines = abbreviate(lines)
            elif k == "shape" and bk:
                if rng.random() < (q_short if bk == "short" else q_full):
                    lines = shape(lines, caps, stream, True, True)
            elif k == "shape_tr" and bk == "short":
                if rng.random() < q_short:
                    lines = shape(lines, caps, stream, True, False)
            made.append(lines)
        if miss > 0:                                    # transcriber misses breaks after full last lines
            merged, i = [], 0
            while i < len(made):
                cur = made[i]
                while i + 1 < len(made) and len(cur) >= 2 and ending(cur)[1] >= miss_cut and rng.random() < miss:
                    i += 1
                    cur = cur + made[i]
                merged.append(cur)
                i += 1
            made = merged
        book.append(made)
        count += sum(len(P) >= 3 for P in made)
    return book
