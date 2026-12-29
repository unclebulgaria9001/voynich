"""Round 47, made-up line starts in the page shape of the manuscript. No word of the manuscript is read here.

How often each sign starts a line, and which sign follows which, are the counts published in LINESTARTS.md on 24 December 2026
(results/linestarts_describe.json). Old texts: data/compare (SOURCES.md).
"""
import json
import re
import unicodedata
from pathlib import Path

import numpy as np

from round47_core import K, SIGNS, Stream

ROOT = Path(__file__).resolve().parent.parent
SEALED = ("f8", "f48", "f49", "f51")
TEXTS = {"try": ("latin_0077_plants_pliny", "latin_0400_confessions", "italian_1350s_chronicle", "german_1464_building"),
         "check": ("latin_0050bc_war", "latin_0400_cookery", "italian_1350_recipes_cucina14", "french_1393_recipes_menagier")}
NO = {s: i for i, s in enumerate(SIGNS)}
TALL = [NO[s] for s in ("p", "t", "k", "f")]


def shape():
    d = json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]
    page, start, style = [], [], []
    for k, p in enumerate(d):
        for i, l in enumerate(l for l in p["lines"] if l["kind"][0] == "P" and l["count"]):
            if p["leaf"] not in SEALED:
                page.append(k), start.append(l["starts"] or i == 0), style.append("B" if p["language"] == "B" else "A")
    return np.array(page), np.array(start), np.array(style)


def published():
    """{style: (rate of each sign, how much each sign above pulls each sign: seen / expected)}"""
    d, out = json.loads((ROOT / "results/linestarts_describe.json").read_text(encoding="utf-8")), {}
    for style in "AB":
        s, rate, pull = d[style]["signs"], np.full(K, .4), np.ones((K, K))
        for r in s["each sign under itself"]:
            if r["sign"] in NO:
                rate[NO[r["sign"]]] = max(r["lines starting with it"], .4)
                pull[NO[r["sign"]], NO[r["sign"]]] = (r["seen"] + 1) / (r["expected"] + 1)
        for r in s["pairs of signs"]:
            a, b = r["line above starts"], r["line starts"]
            if a in NO and b in NO and a != b:
                pull[NO[a], NO[b]] = (r["seen"] + 1) / (r["expected"] + 1)
        out[style] = rate / rate.sum(), pull
    return out


PAGE, START, STYLE = shape()
RATES = published()


def page_rates(rng, even):
    """Every page has its own rates. even: how alike the pages are (small = very different pages)."""
    out = {}
    for p in np.unique(PAGE):
        r = RATES[STYLE[PAGE == p][0]][0]
        g = rng.gamma(np.maximum(r * even, .02)) + 1e-9
        out[p] = g / g.sum()
    return out


def tall(rng, n):
    return rng.choice(TALL, n, p=(.5, .28, .18, .04))


def writer(rng, pull=1.0, even=30, two_up=1.0, copies=0.0, place=0.0, fade=0.0):
    """A writer with no message. pull: strength of the published habit (0 none, 1 as published, 2 twice as strong).
    two_up: how much the sign two lines up is avoided (1 = not). copies: share of starts taken from 2 to 5 lines up.
    place: the rates lean one way at the top of a paragraph and the other way at its end. fade: rates wander inside the page."""
    rates, x, deep = page_rates(rng, even), [], 0
    lean, drift = rng.normal(0, 1, K), np.zeros(K)
    for i in range(len(PAGE)):
        deep = 0 if START[i] else deep + 1
        if START[i]:
            x.append(int(tall(rng, 1)[0]))
            continue
        w = rates[PAGE[i]] * np.exp(place * lean * (1 - min(deep, 8) / 4))
        if fade:
            drift = drift * .9 + rng.normal(0, fade, K) if PAGE[i] == PAGE[i - 1] else rng.normal(0, fade, K)
            w = w * np.exp(drift)
        w = w * RATES[STYLE[i]][1][x[-1]] ** pull
        if deep > 2:
            w = w.copy()
            w[x[-2]] *= two_up
        if deep > 2 and rng.random() < copies:
            x.append(x[-int(rng.integers(2, min(deep, 5) + 1))])
        else:
            x.append(int(rng.choice(K, p=w / w.sum())))
    return Stream(x, PAGE, START, STYLE)


def letters(name, n, rng, vowels=True):
    t = (ROOT / f"data/compare/{name}.txt").read_text(encoding="utf-8").lower()
    t = unicodedata.normalize("NFD", t).replace("v", "u").replace("j", "i").replace("w", "u")
    t = re.sub("[^a-z]", "", t)
    if not vowels:
        t = re.sub("[aeiou]", "", t)
    at = int(rng.integers(0, len(t) - n))
    return t[at:at + n]


def message(name, rng, kind="one", avoid=0.0, filler=0.0, vowels=True, wrong=0.0, signs_each=1, through=False):
    """A message down the free line starts.
    kind    one     each letter has its own sign
            shared  letters share signs, so that signs are about as common as published
            many    a letter has several signs, picked at random; signs about as common as published
            pairs   two lines make one letter, from the 9 commonest signs; signs_each = how many pairs a letter has
    avoid   how often the clerk writes something else if the sign above would come again (the reader then loses that letter)
    filler  share of the free lines that carry nothing; they start as a writer with only the habit would start them
    through the message also runs through the paragraphs' first lines, but there a tall sign was put in front and hides it
    wrong   share of letters written or typed wrong"""
    free = np.arange(len(START)) if through else np.flatnonzero(~START)
    real = free[rng.random(len(free)) >= filler]
    t = letters(name, len(real), rng, vowels)
    freq = {c: t.count(c) / len(t) for c in sorted(set(t), key=lambda c: -t.count(c))}
    rate = sum(RATES[s][0] for s in "AB") / 2
    room, key = rate.copy(), {}
    if kind == "pairs":
        pass
    elif kind == "one":
        signs = [int(i) for i in np.argsort(-rate)]
        rare = rng.permutation(signs[8:]).tolist()
        for c, i in zip(freq, signs[:8] + rare + rare):                # more letters than signs: the rarest share
            key[c] = [i], [1.0]
    else:
        for c, f in freq.items():
            if kind == "shared":
                i = int(np.argmax(room + rng.normal(0, .01, K)))
                room[i] -= f
                key[c] = [i], [1.0]
            else:                                                      # fill the signs' room, biggest first
                need, si, ws = f, [], []
                while need > 1e-6:
                    i = int(np.argmax(room + rng.normal(0, .01, K)))
                    take = need if len(si) == 3 else min(need, max(room[i], .004), max(f / 2, .01))
                    si.append(i), ws.append(take)
                    room[i] -= take
                    need -= take
                key[c] = si, [w / sum(ws) for w in ws]
    x = writer(rng).x.copy()
    if kind == "pairs":
        top = np.argsort(-rate)[:9]
        w = np.outer(rate[top], rate[top]).ravel()
        codes = rng.choice(81, 81, replace=False, p=w / w.sum()).tolist()           # commoner pairs come first
        have = {c: [] for c in freq}
        for k in codes[:signs_each * len(freq)]:
            c = max(freq, key=lambda c: freq[c] / (len(have[c]) + 1) if len(have[c]) < signs_each else -1)
            have[c].append(k)
        for n, i in enumerate(real[:len(real) // 2 * 2]):
            if n % 2 == 0:
                k = int(rng.choice(have[t[n // 2]] or codes[:1]))
            x[i] = top[(k // 9, k % 9)[n % 2]]
        x[START] = tall(rng, START.sum())
        return Stream(x, PAGE, START, STYLE)
    for c, i in zip(t, real):
        s = key[c]
        x[i] = rng.choice(s[0], p=s[1])
        if i and x[i] == x[i - 1] and rng.random() < avoid:
            other = [k for k in s[0] if k != x[i]]
            x[i] = rng.choice(other) if other else rng.choice([NO[k] for k in ("d", "s", "y", "o", "q") if NO[k] != x[i - 1]])
        if rng.random() < wrong:
            x[i] = rng.choice(K, p=rate)
    x[START] = tall(rng, START.sum())
    return Stream(x, PAGE, START, STYLE)


NONE = {"no habit": dict(pull=0), "the habit as published": {}, "the habit twice as strong": dict(pull=2), "pages very different": dict(even=8),
        "pages alike": dict(even=200), "rates lean with the place in the paragraph": dict(place=.4), "rates wander inside the page": dict(fade=.35)}
FOOLS = {"also avoids the sign two lines up, a little": dict(two_up=.6), "also avoids the sign two lines up, strongly": dict(two_up=.25),
         "copies 1 start in 10 from 2 to 5 lines up": dict(copies=.1), "copies 1 start in 4 from 2 to 5 lines up": dict(copies=.25)}
SOME = {"one sign a letter": {}, "letters share signs": dict(kind="shared"), "several signs a letter": dict(kind="many"),
        "one sign a letter, clerk avoids the sign above": dict(avoid=.8), "several signs a letter, clerk avoids the sign above": dict(kind="many", avoid=.8),
        "letters share signs, clerk avoids the sign above": dict(kind="shared", avoid=.8),
        "two lines a letter": dict(kind="pairs"), "two lines a letter, 3 ways each": dict(kind="pairs", signs_each=3),
        "one sign a letter, through paragraph starts": dict(through=True), "letters share signs, through paragraph starts": dict(kind="shared", through=True),
        "two lines a letter, through paragraph starts": dict(kind="pairs", through=True),
        "two lines a letter, 3 ways each, through paragraph starts": dict(kind="pairs", signs_each=3, through=True),
        "no vowels, letters share signs": dict(kind="shared", vowels=False), "no vowels, several signs a letter": dict(kind="many", vowels=False),
        "letters share signs, 1 in 5 wrong": dict(kind="shared", wrong=.2), "several signs a letter, 1 in 5 wrong": dict(kind="many", wrong=.2),
        "letters share signs, 1 line in 4 is filler": dict(kind="shared", filler=.25), "letters share signs, half the lines are filler": dict(kind="shared", filler=.5),
        "several signs a letter, 1 line in 4 is filler": dict(kind="many", filler=.25), "several signs a letter, half the lines are filler": dict(kind="many", filler=.5)}
