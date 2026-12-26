"""Plant-crib test: the planted herbal, built from Culpeper's Complete Herbal. New file; nothing old is touched.

    from crib_plant import herbal, make_case

The plain text is Culpeper's Complete Herbal (Project Gutenberg #49513, public domain, already in
data/lists_raw/pg49513.txt; see vpub/SOURCES.md). Each chosen entry becomes one "page": the plant's name, then the
entry's text, cut to a realistic page length. The page is then put through one of five ciphers, an opening sign may
be added to its first word, and noisy name lists are made like the real ones. Null versions are made the same way.

Nothing here touches the manuscript.
"""
import csv
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crib_core import candidate, letters_only
from loader import ROOT

CULPEPER = ROOT / "data/lists_raw/pg49513.txt"
NAMES = ROOT / "data/plants/names.tsv"
CANDS = ROOT / "data/plants/candidates.tsv"

N_PAGES = 100            # planted pages
PAGE_WORDS = (120, 220)  # page length in words (the real herbal pages are of this order)
MIN_BODY = 150           # entries shorter than this are not used
MAIN_SIZE = 24           # the planted "main set": pages with one agreed name, like the 24 agreed real pages

SIGNS = [chr(0x0100 + k) for k in range(400)]     # made-up signs, one character each
OPENERS = [chr(0x0300 + k) for k in range(4)]     # made-up opening signs, used only on page-first words

CIPHERS = ["substitution", "homophonic", "verbose_spaced", "verbose_recut", "wordcode"]
NULLS = ["wrong_pages", "name_removed", "gibberish"]


# ---------------------------------------------------------------- reading Culpeper

def _clean_name(heading):
    h = heading.upper().replace("’", "'").rstrip(".")
    h = re.split(r",| OR | CALLED | AND ", h)[0]
    h = re.sub(r"^THE ", "", h.strip())
    h = h.replace("'", "").replace("-", "")
    return " ".join(letters_only(h).split())


def entries():
    """All (name, alternative names, body words) of the herbal part of the book, in book order."""
    lines = CULPEPER.read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.strip() == "AMARA DULCIS.")
    end = next(i for i, l in enumerate(lines) if l.startswith("DIRECTIONS FOR MAKING SYRUPS"))
    head = re.compile(r"^    [A-Z][A-Z’' ,.()-]+$")
    out, cur_head, body = [], None, []
    i = start
    while i < end:
        l = lines[i]
        if head.match(l) and not l.strip().startswith("_"):
            h = l.strip()
            while i + 1 < end and head.match(lines[i + 1]):          # headings that run onto a second line
                i += 1
                h += " " + lines[i].strip()
            if cur_head:
                out.append((cur_head, body))
            cur_head, body = h, []
        else:
            body.append(l)
        i += 1
    if cur_head:
        out.append((cur_head, body))
    result = []
    for h, b in out:
        text = " ".join(b)
        text = re.sub(r"_[A-Za-z .]+\._\]", " ", text)                  # _Descript._] and the like
        text = re.sub(r"\[[^\]]*\]", " ", text)
        text = text.replace("’", "").replace("'", "").replace("-", "")
        words = letters_only(text).split()
        name = _clean_name(h)
        alts = [" ".join(letters_only(x.replace("’", "").replace("'", "").replace("-", "")).split())
                for x in re.split(r",| OR | CALLED | AND ", h.upper().rstrip("."))[1:]]
        alts = [a for a in alts if a and a not in ("also", "the")]
        if name:
            result.append({"name": name, "alts": alts, "body": words})
    return result


def second_language_names():
    """English common name (as in candidates.tsv) -> period names from names.tsv, where they can be linked.
    Returns {english word: [name, ...]}. The link is: common_name_english -> scientific name -> names.tsv row."""
    sci_by_common = {}
    with CANDS.open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            for c in re.split(r"[;,/]", r["common_name_english"] or ""):
                c = " ".join(letters_only(c).split())
                if c:
                    sci_by_common.setdefault(c, r["scientific_name"])
    rows = {}
    with NAMES.open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            names = []
            for col in ("latin_medieval_pharmacy", "italian", "german"):
                for x in (r[col] or "").split(";"):
                    x = re.sub(r"\(.*?\)", "", x).strip()
                    if x:
                        names.append(x)
            rows[r["candidate"].split(",")[0].split("(")[0].strip()] = names
    out = {}
    for common, sci in sci_by_common.items():
        for key in (sci, sci.split()[0]):
            if key in rows and rows[key]:
                out[common] = rows[key]
                break
    return out


_cache = {}


def herbal():
    """The planted herbal's plain pages, fixed: N_PAGES entries spread through the book, each cut to a page."""
    if "h" in _cache:
        return _cache["h"]
    ents = entries()
    seen, usable = set(), []
    for e in ents:
        if len(e["body"]) >= MIN_BODY and e["name"] not in seen:
            usable.append(e)
            seen.add(e["name"])
    step = len(usable) / N_PAGES
    chosen = [usable[int(k * step)] for k in range(N_PAGES)]
    rng = random.Random(4951301)
    pages = []
    for e in chosen:
        n = rng.randint(*PAGE_WORDS)
        name_words = e["name"].split()
        pages.append({"name": e["name"], "alts": e["alts"], "name_words": name_words,
                      "plain": name_words + e["body"][: n - len(name_words)]})
    all_names = [e["name"] for e in ents]
    _cache["h"] = (pages, all_names, second_language_names())
    return _cache["h"]


# ---------------------------------------------------------------- ciphers

def _letter_freq(pages):
    from collections import Counter
    return Counter(c for p in pages for w in p for c in w)


def encipher(plain_pages, cipher, rng):
    """plain_pages: list of word lists (a-z). Returns cipher pages: list of lists of sign strings."""
    letters = "abcdefghijklmnopqrstuvwxyz"
    if cipher == "substitution":
        signs = rng.sample(SIGNS[:60], 26)
        key = dict(zip(letters, signs))
        return [["".join(key[c] for c in w) for w in p] for p in plain_pages]
    if cipher == "homophonic":
        freq = _letter_freq(plain_pages)
        total = sum(freq.values())
        pool = rng.sample(SIGNS[:120], 90)
        key, at = {}, 0
        for c in letters:
            k = max(1, round(60 * freq.get(c, 0) / total))
            key[c] = pool[at:at + k]
            at += k
        return [["".join(rng.choice(key[c]) for c in w) for w in p] for p in plain_pages]
    if cipher in ("verbose_spaced", "verbose_recut"):
        # each letter: 3 groups of 1 to 3 signs from 20 signs, groups all different (the project's verbose_make
        # idea, simplified: cards rule, one table)
        alphabet = rng.sample(SIGNS[:60], 20)
        used, key = set(), {}
        for c in letters:
            key[c] = []
            while len(key[c]) < 3:
                g = "".join(rng.choice(alphabet) for _ in range(rng.choice((1, 2, 2, 3))))
                if g not in used:
                    used.add(g)
                    key[c].append(g)
        if cipher == "verbose_spaced":
            return [["".join(rng.choice(key[c]) for c in w) for w in p] for p in plain_pages]
        out = []
        for p in plain_pages:                      # spaces re-cut: each written word holds 1 or 2 plain letters
            stream = "".join(p)
            words, at = [], 0
            while at < len(stream):
                n = 1 if rng.random() < 0.5 else 2
                words.append("".join(rng.choice(key[c]) for c in stream[at:at + n]))
                at += n
            out.append(words)
        return out
    if cipher == "wordcode":
        alphabet = rng.sample(SIGNS[:60], 22)
        code, used = {}, set()
        out = []
        for p in plain_pages:
            q = []
            for w in p:
                if w not in code:
                    while True:
                        g = "".join(rng.choice(alphabet) for _ in range(rng.randint(3, 8)))
                        if g not in used:
                            break
                    used.add(g)
                    code[w] = g
                q.append(code[w])
            out.append(q)
        return out
    raise ValueError(cipher)


def gibberish(lengths, rng):
    """Procedural gibberish: a made-up vocabulary drawn with Zipf weights, and copy-and-change of recent words
    (a little like the copy-and-change generator). No plain text inside at all."""
    alphabet = rng.sample(SIGNS[:60], 22)
    vocab = ["".join(rng.choice(alphabet) for _ in range(rng.randint(2, 8))) for _ in range(1500)]
    weights = [1.0 / (k + 1) for k in range(len(vocab))]
    pages = []
    for n in lengths:
        p = []
        for _ in range(n):
            if p and rng.random() < 0.35:
                w = list(rng.choice(p[-10:]))
                w[rng.randrange(len(w))] = rng.choice(alphabet)
                p.append("".join(w))
            else:
                p.append(rng.choices(vocab, weights)[0])
        pages.append(p)
    return pages


def add_openers(pages, rng):
    return [[rng.choice(OPENERS) + p[0]] + p[1:] if p else p for p in pages]


# ---------------------------------------------------------------- noisy name lists

def _variant(name, rng):
    """A spelling variant of a name, the way old and modern spellings differ."""
    w = list(name)
    ops = ["double", "drop_e", "iy", "ck", "add_e", "vowel"]
    op = rng.choice(ops)
    s = "".join(w)
    if op == "double":
        k = rng.randrange(len(s))
        if s[k] not in "aeiou ":
            s = s[:k] + s[k] + s[k:]
    elif op == "drop_e" and s.endswith("e"):
        s = s[:-1]
    elif op == "iy":
        s = s.replace("y", "i", 1) if "y" in s else s.replace("i", "y", 1)
    elif op == "ck":
        s = s.replace("c", "k", 1) if "c" in s else s.replace("k", "c", 1)
    elif op == "add_e" and not s.endswith("e"):
        s = s + "e"
    elif op == "vowel":
        idx = [k for k, c in enumerate(s) if c in "aeiou"]
        if idx:
            k = rng.choice(idx)
            s = s[:k] + rng.choice([v for v in "aeiou" if v != s[k]]) + s[k + 1:]
    return s


def make_lists(pages, all_names, second, share, rng, sizes=(1, 8), variant_p=0.3, second_p=0.5):
    """Per page 1 to 8 candidates; the true name present with chance `share`; the rest are wrong plants from the
    same herbal (half of them plants the entry itself mentions, half any plant of the book); spelling variants on
    some names; a second language's name mixed in where names.tsv gives one. Returns (lists, truth flags)."""
    name_first = {}
    for nm in all_names:
        name_first.setdefault(nm.split()[0], []).append(nm)
    lists, truth = [], []
    for p in pages:
        size = rng.randint(*sizes)
        has_true = rng.random() < share
        body = set(p["plain"][len(p["name_words"]):])
        mentioned = sorted({nm for w in body if w in name_first for nm in name_first[w]} - {p["name"]})
        names = [p["name"]] if has_true else []
        while len(names) < size:
            pool = mentioned if (mentioned and rng.random() < 0.5) else all_names
            nm = rng.choice(pool)
            if nm != p["name"] and nm not in names:
                names.append(nm)
        rng.shuffle(names)
        lst = []
        for nm in names:
            spelled = " ".join(_variant(x, rng) if rng.random() < variant_p else x for x in nm.split())
            c = candidate(nm, spelled)
            if c:
                lst.append(c)
            # a second language's name for the same plant, where one can be linked
            key = nm if nm in second else nm.split()[-1]
            if key in second and rng.random() < second_p:
                c2 = candidate(nm, rng.choice(second[key]))
                if c2:
                    lst.append(c2)
        lists.append(lst[: max(sizes[1], 1) + 2])
        truth.append(has_true)
    return lists, truth


def make_main_lists(pages, all_names, q, rng):
    """The planted main set: MAIN_SIZE pages, ONE name each (the agreed plant), right with chance q."""
    idx = sorted(rng.sample(range(len(pages)), MAIN_SIZE))
    lists = []
    for i in idx:
        if rng.random() < q:
            nm = pages[i]["name"]
        else:
            nm = rng.choice([x for x in all_names if x != pages[i]["name"]])
        lists.append([candidate(nm, nm)])
    return idx, lists


# ---------------------------------------------------------------- one planted case

def make_case(cipher, opener, share, seed, null=None, main_q=None):
    """Build one planted case.

    cipher : one of CIPHERS (ignored for null "gibberish", which has no plain text)
    opener : add a made-up opening sign to each page's first word
    share  : chance a secondary-set page's list holds the true name
    null   : None, "wrong_pages" (lists dealt to the wrong pages once, then tested as if right),
             "name_removed" (the plant's name taken out of its own entry), "gibberish"
    main_q : chance the main set's single name is right (default: share + 0.2, at most 0.8)
    Returns dict with sets "main" and "secondary": (pages, lists, page_ids), plus book and opener signs.
    """
    rng = random.Random(f"crib-{cipher}-{opener}-{share}-{seed}-{null}-{main_q}")
    pages, all_names, second = herbal()
    plain = [p["plain"] for p in pages]
    if null == "name_removed":
        plain = []
        for p in pages:
            nw = set(p["name_words"])
            plain.append([w for w in p["plain"][len(p["name_words"]):] if w not in nw])
    if null == "gibberish":
        text = gibberish([len(p) for p in plain], rng)
    else:
        text = encipher(plain, cipher, rng)
    if opener:
        text = add_openers(text, rng)
    lists, truth = make_lists(pages, all_names, second, share, rng)
    q = main_q if main_q is not None else min(0.8, share + 0.2)
    midx, mlists = make_main_lists(pages, all_names, q, rng)
    if null == "wrong_pages":
        perm = list(range(len(lists)))
        rng.shuffle(perm)
        lists = [lists[j] for j in perm]
        mperm = list(range(len(mlists)))
        rng.shuffle(mperm)
        mlists = [mlists[j] for j in mperm]
    ids = [f"p{k}" for k in range(len(text))]
    return {
        "book": text,
        "opener": set(OPENERS),
        "main": ([text[i] for i in midx], mlists, [ids[i] for i in midx]),
        "secondary": (text, lists, ids),
        "truth_share": sum(truth) / len(truth),
    }
