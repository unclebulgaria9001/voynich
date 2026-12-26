"""Follow-up: could the text be a list? The list texts. New file; nothing old is changed.

    from lists_make import list_entries, LIST_TEXTS
    e = list_entries("glossary_oe")     # a list of entries; each entry is a list of words (one entry = one line)

Four list texts:

- "glossary_oe": a real word list with a gloss on each line. J. R. Clark Hall, A Concise Anglo-Saxon Dictionary
  (2nd edition, 1916), Project Gutenberg ebook 31543 (data/lists_raw/pg31543.txt). Each entry is the headword
  followed by its first gloss (the first stretch in italics, at most 6 words). A cross-reference entry
  ("x = y") is the headword and the word it points to. Source marks, grammar marks and references are cut.
  Every 6th entry is kept, so the list runs through the whole alphabet and stays in alphabetical order.
- "headword_list": a real bare word list: the headwords alone of every 2nd entry of the same dictionary,
  one word an entry, in alphabetical order.
- "names_index": a real names-only catalogue. The general index of Culpeper's Complete Herbal (1850 printing),
  Project Gutenberg ebook 49513 (data/lists_raw/pg49513.txt). Each index line is one entry: the plant (or other)
  name and its other names, or a complaint, or a remedy listed under a complaint; page numbers are cut; a line that starts "——" repeats the first name of the last
  full heading, as the printed index means. It is small (about 2,800 words), so the book is cut to its size.
- "inventory_synthetic": a MADE-UP inventory without amounts. Each line is the word "item" and then a run of
  2 to 6 words taken from a random place in the Latin travel book of 1484 (data/compare). It has the shape of
  an inventory, not its words.
"""
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # so that python -I finds the sibling modules

import numpy as np

from loader import ROOT
from make_compare_texts import read

RAW = ROOT / "data/lists_raw"
LIST_TEXTS = ["glossary_oe", "headword_list", "names_index", "inventory_synthetic"]
GLOSS_MAX, EVERY = 6, 6


def clean(text):
    text = text.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").replace("Æ", "ae").replace("Œ", "oe")
    text = text.replace("ǣ", "ae").replace("Ǣ", "ae")
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return "".join(ch if ch.isalpha() else " " for ch in text).split()


def blocks(lines):
    out, current = [], []
    for l in list(lines) + [""]:
        if l.strip():
            current.append(l.strip())
        elif current:
            out.append(" ".join(current))
            current = []
    return out


def glossary_all():
    lines = (RAW / "pg31543.txt").read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("a prep. [= on]"))
    end = next(i for i, l in enumerate(lines) if l.startswith("ȳwan, ȳwian = īewan")) + 1
    out = []
    for para in blocks(lines[start:end]):
        if para.startswith("=") or para.startswith("["):
            continue
        para = re.sub(r"\[\[.*?\]\]", " ", para)
        head_tok = para.split()[0]
        head = clean(re.sub(r"\^\d+", "", head_tok))
        if not head:
            continue
        head = head[:1]
        rest = para[len(head_tok):]
        gloss = []
        m = re.match(r"\s*=\s*([^\s,;.]+)", rest)
        if m:
            gloss = clean(re.sub(r"\^\d+", "", m.group(1)))[:1]
        else:
            for span in re.findall(r"_([^_]+)_", rest):
                if re.search(r"[A-ZÆ]", span):          # source marks and language names are capitalised
                    continue
                gloss = clean(span)[:GLOSS_MAX]
                if gloss:
                    break
        if gloss:
            out.append(head + gloss)
    return out


def glossary():
    return glossary_all()[::EVERY]


def headwords():
    return [e[:1] for e in glossary_all()[::2]]


def names_index():
    lines = (RAW / "pg49513.txt").read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, l in enumerate(lines) if l.strip() == "GENERAL INDEX")
    end = next(i for i, l in enumerate(lines) if "END OF THE PROJECT GUTENBERG" in l)
    out, last_head = [], []
    for l in lines[start:end]:
        if not l.startswith("  ") or not l.strip() or l.strip().isupper():
            continue
        text = l.strip()
        text = re.sub(r",?\s*\b(ib|ibid)\b\.?", " ", text)
        text = re.sub(r"[\d]+", " ", text)
        repeat = text.startswith("—")
        text = text.lstrip("— ")
        words = clean(text.replace("’", "").replace("'", ""))
        if not words:
            continue
        if repeat:
            words = last_head + words
        else:
            first = clean(text.split(",")[0].replace("’", "").replace("'", ""))
            last_head = first[:1] if first else []
        out.append(words)
    return out


def inventory(seed=11, n_words=40000):
    rng = np.random.default_rng(seed)
    source = read("latin_1484_travel")
    out, total = [], 0
    while total < n_words:
        k = int(rng.integers(2, 7))
        s = int(rng.integers(0, len(source) - k))
        out.append(["item"] + source[s:s + k])
        total += k + 1
    return out


def list_entries(name):
    if name == "glossary_oe":
        return glossary()
    if name == "headword_list":
        return headwords()
    if name == "names_index":
        return names_index()
    if name == "inventory_synthetic":
        return inventory()
    raise ValueError(name)


if __name__ == "__main__":
    import statistics
    for name in LIST_TEXTS:
        e = list_entries(name)
        sizes = [len(x) for x in e]
        print(f"{name:22} {len(e):6} entries, {sum(sizes):7} words, middle entry {statistics.median(sizes)} words")
        for x in e[:4] + e[len(e) // 2:len(e) // 2 + 4]:
            print("   ", " ".join(x))
