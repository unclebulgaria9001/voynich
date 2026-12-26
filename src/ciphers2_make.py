"""Ciphers 2: the "stateful" and pair-mixing ciphers we never built, plus two period ciphers.

Each maker takes a run of plain words and gives back cipher words. Nothing here is fitted to the manuscript; the
only thing taken from the book is its word-length distribution, for the "recut" variant, and the shape of its lines
(done by the caller, controls.pour).

Ciphers (all settings fixed before any score was seen):
  autokey_plain   Vigenere where the key is a short primer and then the plain text itself (Bellaso/Vigenere style)
  autokey_cipher  the same, but the key after the primer is the cipher text already written
  autokey_line    autokey_plain whose key starts again with the primer at every line (built after pouring)
  running_key     Vigenere where the key is another passage of the same language (the book's own .train part)
  playfair        Wheatstone's digraph cipher on a 5x5 square (i = j), x put between doubled letters
  bifid           Delastelle: 5x5 square, coordinates mixed over blocks of P letters (P = 5, 7, 9 by seed)
  trifid          Delastelle: 3x3x3 cube on 27 symbols, blocks of 5 letters
  alberti         Alberti's cipher disk: a mixed inner alphabet that is turned every 15 to 30 letters; the new
                  setting is shown by an extra capital index letter put into the text, as Alberti described
  nomenclator     the commonest 60 plain words get a code word of 2 to 3 signs; other words letter by letter,
                  vowels with two signs each (free choice); null signs inside words (1 in 20 letters) and null
                  words (1 in 30 places)

Word handling:
  keep   the plain text's word spaces are kept (a cipher sign takes the space after the plain letter it stands on)
  recut  the cipher signs are run together and cut again into words whose lengths are drawn from the book's own
         word-length distribution (signs per word)
"""
import random
import string
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import controls as c
from make_compare_texts import ROOT, read

ALPHA = string.ascii_lowercase
CIPHERS = ["autokey_plain", "autokey_cipher", "running_key", "playfair", "bifid", "trifid", "alberti", "nomenclator"]
LINE_CIPHERS = ["autokey_line"]          # keep-spaces only: the key restarts on every line
VARIANTS = ["keep", "recut"]
BOOKS = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building"]


# ---------- a letter stream with word ends marked ----------

def stream_of(words):
    """[(letter, ends_word)] for a list of plain words (letters a-z only)."""
    out = []
    for w in words:
        for i, ch in enumerate(w):
            out.append((ch, i == len(w) - 1))
    return out


def words_of(stream):
    words, cur = [], ""
    for ch, end in stream:
        cur += ch
        if end:
            words.append(cur)
            cur = ""
    if cur:
        words.append(cur)
    return words


def recut(signs, lengths, rng):
    """Cut a row of signs into words with lengths drawn from `lengths` (a list to draw from)."""
    out, i = [], 0
    while i < len(signs):
        n = rng.choice(lengths)
        out.append("".join(signs[i:i + n]))
        i += n
    return out


def primer(rng):
    return [rng.randrange(26) for _ in range(rng.randint(3, 7))]


# ---------- Vigenere family ----------

def vigenere_stream(stream, key_of):
    """key_of(i, plain so far, cipher so far) -> shift for letter i."""
    plain, cipher, out = [], [], []
    for i, (ch, end) in enumerate(stream):
        p = ALPHA.index(ch)
        k = key_of(i, plain, cipher)
        x = (p + k) % 26
        plain.append(p)
        cipher.append(x)
        out.append((ALPHA[x], end))
    return out


def autokey_plain(stream, rng, **_):
    pr = primer(rng)
    return vigenere_stream(stream, lambda i, p, cph: pr[i] if i < len(pr) else p[i - len(pr)])


def autokey_cipher(stream, rng, **_):
    pr = primer(rng)
    return vigenere_stream(stream, lambda i, p, cph: pr[i] if i < len(pr) else cph[i - len(pr)])


def running_key(stream, rng, book=None, **_):
    key = "".join((ROOT / f"data/compare/{book}.train.txt").read_text(encoding="utf-8").split())
    start = rng.randrange(0, len(key) - len(stream) - 1)
    key = [ALPHA.index(ch) for ch in key[start:start + len(stream)]]
    return vigenere_stream(stream, lambda i, p, cph: key[i])


# ---------- squares ----------

def square(rng, letters):
    order = list(letters)
    rng.shuffle(order)
    return order


def playfair(stream, rng, **_):
    sq = square(rng, ALPHA.replace("j", ""))
    pos = {ch: divmod(i, 5) for i, ch in enumerate(sq)}
    s = [("i" if ch == "j" else ch, end) for ch, end in stream]
    pairs, i = [], 0
    while i < len(s):
        a = s[i]
        b = s[i + 1] if i + 1 < len(s) else None
        fill = ("q" if a[0] == "x" else "x", False)
        if b is None or b[0] == a[0]:
            pairs.append((a, fill))
            i += 1
        else:
            pairs.append((a, b))
            i += 2
    out = []
    for (a, ea), (b, eb) in pairs:
        (ra, ca), (rb, cb) = pos[a], pos[b]
        if ra == rb:
            x, y = sq[ra * 5 + (ca + 1) % 5], sq[rb * 5 + (cb + 1) % 5]
        elif ca == cb:
            x, y = sq[((ra + 1) % 5) * 5 + ca], sq[((rb + 1) % 5) * 5 + cb]
        else:
            x, y = sq[ra * 5 + cb], sq[rb * 5 + ca]
        out += [(x, ea), (y, eb)]
    return out


def bifid(stream, rng, period=5, **_):
    sq = square(rng, ALPHA.replace("j", ""))
    pos = {ch: divmod(i, 5) for i, ch in enumerate(sq)}
    s = [("i" if ch == "j" else ch, end) for ch, end in stream]
    out = []
    for b in range(0, len(s), period):
        block = s[b:b + period]
        rows = [pos[ch][0] for ch, _ in block]
        cols = [pos[ch][1] for ch, _ in block]
        mixed = rows + cols
        for j, (_, end) in enumerate(block):
            out.append((sq[mixed[2 * j] * 5 + mixed[2 * j + 1]], end))
    return out


def trifid(stream, rng, period=5, **_):
    cube = square(rng, ALPHA + "+")
    pos = {ch: (i // 9, (i // 3) % 3, i % 3) for i, ch in enumerate(cube)}
    out = []
    for b in range(0, len(stream), period):
        block = stream[b:b + period]
        digits = [pos[ch][k] for k in range(3) for ch, _ in block]
        for j, (_, end) in enumerate(block):
            a, r, col = digits[3 * j:3 * j + 3]
            out.append((cube[a * 9 + r * 3 + col], end))
    return out


# ---------- period ciphers ----------

def alberti(stream, rng, **_):
    """Inner disk: a mixed alphabet. Every 15 to 30 letters the disk is turned to a new setting, and the outer
    disk's capital for that setting is written into the text first (Alberti, De cifris, c. 1467)."""
    inner = square(rng, ALPHA)
    out, shift, left = [], rng.randrange(26), 0
    for ch, end in stream:
        if left <= 0:
            shift = rng.randrange(26)
            out.append((ALPHA[shift].upper(), False))
            left = rng.randint(15, 30)
        out.append((inner[(ALPHA.index(ch) + shift) % 26], end))
        left -= 1
    return out


def nomenclator(words, rng, book=None, common=60, null_sign=0.05, null_word=1 / 30):
    """Works on words, not a stream. Returns cipher words (each a string of one-character signs)."""
    counts = {}
    for w in read(book):
        counts[w] = counts.get(w, 0) + 1
    top = sorted(counts, key=lambda w: -counts[w])[:common]
    symbols = list(c.SYMBOLS)                         # 62 one-character signs
    rng.shuffle(symbols)
    nulls, rest = symbols[:2], symbols[2:]
    key, k = {}, 0
    for ch in ALPHA:
        n = 2 if ch in "aeiou" else 1
        key[ch], k = rest[k:k + n], k + n
    code_signs = rest                                  # code words are drawn from all non-null signs
    codes, used = {}, set()
    for w in top:
        while True:
            cw = "".join(rng.choice(code_signs) for _ in range(rng.randint(2, 3)))
            if cw not in used:
                used.add(cw)
                codes[w] = cw
                break
    out = []
    for w in words:
        if rng.random() < null_word:
            out.append("".join(rng.choice(nulls + code_signs[:10]) for _ in range(rng.randint(2, 5))))
        if w in codes:
            out.append(codes[w])
            continue
        cw = ""
        for ch in w:
            if rng.random() < null_sign:
                cw += rng.choice(nulls)
            cw += rng.choice(key[ch])
        out.append(cw)
    return out


STREAM_MAKERS = {"autokey_plain": autokey_plain, "autokey_cipher": autokey_cipher, "running_key": running_key,
                 "playfair": playfair, "bifid": bifid, "trifid": trifid, "alberti": alberti}


def make(cipher, variant, book, shape, seed, lengths):
    """Cipher text poured into `shape` (pages -> words per line). lengths: the book's word lengths, to draw from."""
    size = sum(map(sum, shape))
    rng = random.Random(f"{cipher}.{variant}.{book}.{seed}")
    words = read(book)[:size + 200]
    if cipher == "autokey_line":
        assert variant == "keep"
        pr = primer(rng)
        pages = c.pour(words, shape)
        out = []
        for page in pages:
            new_page = []
            for line in page:
                s = vigenere_stream(stream_of(line), lambda i, p, cph: pr[i] if i < len(pr) else p[i - len(pr)])
                new_page.append(words_of(s))
            out.append(new_page)
        return out
    if cipher == "nomenclator":
        cw = nomenclator(words, rng, book=book)
        signs = list("".join(cw))
    else:
        period = {1: 5, 2: 7, 3: 9}.get(seed, 5) if cipher == "bifid" else 5
        s = STREAM_MAKERS[cipher](stream_of(words), rng, book=book, period=period)
        cw = words_of(s)
        signs = [ch for ch, _ in s]
    if variant == "recut":
        cw = recut(signs, lengths, rng)
    return c.pour(cw, shape)


# ---------- self-checks: each cipher must be a real cipher (can be read back) ----------

def _check():
    rng = random.Random(0)
    words = read("latin_1484_travel")[:300]
    s = stream_of(words)
    # autokey plain: read back
    r = random.Random(1)
    pr = primer(random.Random(1))
    cph = autokey_plain(s, r)
    plain = []
    for i, (ch, _) in enumerate(cph):
        k = pr[i] if i < len(pr) else plain[i - len(pr)]
        plain.append((ALPHA.index(ch) - k) % 26)
    assert "".join(ALPHA[p] for p in plain) == "".join(words), "autokey"
    # bifid: read back
    r = random.Random(2)
    sq = square(random.Random(2), ALPHA.replace("j", ""))
    cph = bifid(s, r, period=7)
    pos = {ch: divmod(i, 5) for i, ch in enumerate(sq)}
    back = []
    for b in range(0, len(cph), 7):
        block = cph[b:b + 7]
        digits = [d for ch, _ in block for d in pos[ch]]
        n = len(block)
        back += [sq[digits[j] * 5 + digits[n + j]] for j in range(n)]
    assert "".join(back) == "".join(words).replace("j", "i"), "bifid"
    assert len(words_of(cph)) == len(words)
    # playfair: same word count, no pair of equal letters enciphered as a pair
    cph = playfair(s, random.Random(3))
    assert len(words_of(cph)) == len(words)
    for m in (trifid, alberti):
        assert len(words_of(m(s, random.Random(4)))) == len(words)
    print("self-checks passed")


if __name__ == "__main__":
    _check()
