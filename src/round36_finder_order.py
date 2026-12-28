"""Round 36, the message finder: the scores. Most ask "does the text know which way it runs?" in some reading.

The idea. Take two words with a gap between them, a ... b. In a text that says something, some words tend to come before others
(small words before names, one part of a word before another), also with other words in between. We learn from three
quarters of the folded sheets which words come before which, then on the last quarter see whether pairs run the way we
learned. If words are merely reused, copied nearby, or grouped by page or topic, a before b is as likely as b before a, and
the score is about 0, give or take 1.

What is held still. For each real pair (a, b) the same guess is made for look-alike pairs with b (or a) taken from another
line of the same page with nearly the same number of words, at the same place in the line. Their average is taken off. So page
habits and line places give nothing.
Copied runs. A second form of each score leaves out every pair of words that was also seen in the learning part, at any
gap tried and either way round ("unseen"). A run copied from far back then gives nothing.

Scores are sums divided by the root of the sum of squares: about 0 +- 1 when there is nothing.
"""
import numpy as np

import round36_dress as D
import round36_finder_text as T

FOLDS, KEEP, KEEP_PIECES = 4, 1500, 300
STEPS = (-2, -1, 1, 2)
GAPS = (1, 2, 3, 4)
SPELLINGS = ("k or t", "ch or sh", "e or ee", "ain or aiin", "y or dy")


def cap(x, n):
    """The n commonest values get numbers 0, 1, ...; all others -1."""
    c = np.bincount(x)
    o = np.argsort(-c, kind="stable")[:n]
    r = np.full(len(c), -1)
    o = o[c[o] > 0]
    r[o] = np.arange(len(o))
    return r[x]


def lowrank(M, k, rng):
    """The k strongest patterns of a table (random start, a few rounds)."""
    k = min(k, *M.shape)
    Q = rng.standard_normal((M.shape[1], min(k + 6, M.shape[1])))
    for _ in range(4):
        Q = np.linalg.qr(M @ Q)[0]
        Q = np.linalg.qr(M.T @ Q)[0]
    U, s, Vt = np.linalg.svd(M @ Q, full_matrices=False)
    return U[:, :k] * s[:k], (Vt[:k] @ Q.T).T


def z(q):
    return float(q.sum() / np.sqrt((q ** 2).sum() + 1e-12))


class Stream:
    """One yes-or-no stream with its comparison streams (rows: stream x choice), cut into blocks of `width` x `step` choices."""

    def __init__(self, rows, rate, step, width):
        self.J, self.L, self.N = len(rows), step * width, 2 ** width
        self.n = n = (rows.shape[1] - self.L) // self.L
        t = np.arange(n * self.L)
        v = np.zeros((self.J, len(t)), dtype=np.int64)
        for k in range(width):
            v = v * 2 + rows[:, t + k * step]
        self.V = v.reshape(self.J, n, self.L)
        bits = (np.arange(self.N)[:, None] >> np.arange(width - 1, -1, -1)) & 1
        level, at = np.unique(np.round(rate[t], 3), return_inverse=True)
        self.chance = np.prod(np.where(bits[None] == 1, level[:, None, None], 1 - level[:, None, None]), 2)
        self.at, self.levels = at.reshape(n, self.L), len(level)

    def worth(self, path):
        """What each pattern is worth, for every row and start, from the places the path reads (row x start x block)."""
        J, L, N, n = self.J, self.L, self.N, self.n
        got = self.V[np.arange(J)[:, None, None], np.arange(n)[None, None], path]
        k = np.arange(J * L).reshape(J, L, 1)
        seen = np.bincount((got + N * k).ravel(), minlength=J * L * N).reshape(J, L, N)
        due = np.bincount((self.at[np.arange(n)[None, None], path] + self.levels * k).ravel(), minlength=J * L * self.levels)
        return np.log((seen + 5) / (due.reshape(J, L, -1) @ self.chance + 5))


def letters(streams, step, width=5, slip=2.5, rounds=5):
    """Fits "every `width` choices, `step` apart, make a letter" to a list of (rows, rate), rows: 0 or 1, stream x choice.
    Some letters are commoner than others, so some patterns should come up more often than the page rates say. We do not know
    where letters start, and now and then a choice is lost or added by a misread word: the starting point may slip by one
    place at a cost. Every starting point is tried; the best fit counts. Returns the gain (natural logs) of each row, per stream."""
    X = [Stream(np.asarray(r), q, step, width) for r, q in streams]
    L, n, top = step * width, max(x.n for x in X), np.cumsum([0] + [x.J for x in X])
    J, I = top[-1], np.arange(L)
    before, after = (I - 1) % L, (I + 1) % L
    W = [2 * x.worth(np.broadcast_to(I[None, :, None], (x.J, L, x.n))) for x in X]
    for _ in range(rounds):
        S = np.zeros((n, J, L, L))                                       # a shorter stream has nothing more to say at its end
        for x, w, a in zip(X, W, top):
            S[:x.n, a:a + x.J] = np.take_along_axis(w, x.V.reshape(x.J, 1, -1).repeat(L, 1), 2).reshape(x.J, L, x.n, L).transpose(2, 0, 1, 3)
        best, back = np.zeros((J, L, L)), np.empty((n, J, L, L), dtype=np.int8)
        for i in range(n):
            up, down = best[:, :, before], best[:, :, after]
            m = np.maximum(up, down) - slip
            back[i] = (best < m) * (1 - 2 * (up >= down).astype(np.int8))
            best = np.maximum(best, m)
            best += S[i]
        c, gain = best.argmax(2), best.max(2)
        path = np.empty((J, L, n), dtype=np.int64)
        a, b = np.arange(J)[:, None], I[None]
        for i in range(n - 1, -1, -1):
            path[:, :, i] = c
            c = (c + back[i, a, b, c]) % L
        W = [x.worth(path[a:a + x.J, :, :x.n]) for x, a in zip(X, top)]
    gain = gain.max(1)
    return [gain[a:a + x.J] for x, a in zip(X, top)]


class Book:
    def __init__(self, pages, book, seed=36):
        self.pages, self.book = pages, book
        self.fold_words = T.folded(pages, book)
        self.R = R = T.Rows(pages, self.fold_words)
        self.rng = np.random.default_rng(seed)
        self.fold = (self.rng.permutation(R.sheet.max() + 1) % FOLDS)[R.sheet]
        self.W = cap(R.word, KEEP)
        self.F, self.B = cap(R.pieces(T.front), KEEP_PIECES), cap(R.pieces(T.back), KEEP_PIECES)
        # lines of a page, sorted by how many words they have: look-alikes come from lines of nearly the same length
        page = R.page[R.start]
        self.by_length = np.lexsort((self.rng.random(len(page)), R.length, page))
        self.rank = np.empty(len(page), dtype=np.int64)
        self.rank[self.by_length] = np.arange(len(page))
        self.top, self.end = np.searchsorted(page, page, "left"), np.searchsorted(page, page, "right")
        self.inner = (R.at > 0) & ~R.last

    def alike(self, i, step):
        """For each place, the same place in the line that comes `step` later (or earlier) when the lines of the page are sorted by
        length. A last word gives a last word. The place itself if there is no such line."""
        R, line = self.R, self.R.line[i]
        other = self.rank[line] + step
        ok = (other >= self.top[line]) & (other < self.end[line])
        other = self.by_length[np.where(ok, other, self.rank[line])]
        ok = (R.length[other] > R.at[i] + 1) | R.last[i]
        other = np.where(ok, other, line)
        return R.start[other] + np.where(R.last[i], R.length[other] - 1, np.minimum(R.at[i], R.length[other] - 1))

    def pairs(self, g):
        """Places g apart on one page, first and last words of lines left out (line habits sit there), never the same word."""
        i = np.arange(len(self.W) - g)
        j = i + g
        w = self.R.word
        ok = (self.R.page[i] == self.R.page[j]) & self.inner[i] & self.inner[j] & (w[i] != w[j])
        return i[ok], j[ok]

    def new(self, i, j, learn, test):
        """Which test pairs of words were never seen together in the learning part."""
        w, V = self.R.word, len(self.R.names)
        lo, hi = np.minimum(w[i], w[j]), np.maximum(w[i], w[j])
        seen = np.unique(lo[learn] * V + hi[learn])
        q = lo[test] * V + hi[test]
        p = np.searchsorted(seen, q)
        p[p == len(seen)] = 0
        return seen[p] != q

    def nulls(self, i, j):
        return [(i, self.alike(j, s)) for s in STEPS] + [(self.alike(i, s), j) for s in STEPS]

    # ---- which word comes before which, straight from the table
    def before(self, x, y, i, j, rank=12, soft=5.0):
        """(score, score on unseen pairs) for pieces x of the first word and y of the second."""
        nx, ny = x.max() + 1, y.max() + 1
        fold, nulls = self.fold, self.nulls(i, j)
        ok = fold[i] == fold[j]
        d_all, new_all = [], []

        def table(rows, cols, weights):
            """One table from several lists of pairs, each list with its own weight."""
            p, q = np.concatenate(rows), np.concatenate(cols)
            h = np.repeat(weights, [len(r) for r in rows])
            k = (p >= 0) & (q >= 0)
            return np.bincount(p[k] * ny + q[k], h[k], nx * ny).reshape(nx, ny)
        both = [(i, j, 1.0)] + [(a, b, -1 / len(nulls)) for a, b in nulls]
        for f in range(FOLDS):
            learn, test = ok & (fold[i] != f), ok & (fold[i] == f)
            r, c = (sum(np.bincount(t[k][t[k] >= 0], minlength=n) for t, k in ((v[i], learn), (v[j], learn))) for v, n in ((x, nx), (y, ny)))
            u, v = 1 / np.sqrt(r + soft)[:, None], 1 / np.sqrt(c + soft)[None]
            C = table([t[learn] for a, b, _w in both for t in (x[a], x[b])], [t[learn] for a, b, _w in both for t in (y[b], y[a])],
                      [h * w for _a, _b, w in both for h in (1, -1)])
            A, B = lowrank(C * u * v, rank, self.rng)
            A, B = A * u, B * v.T

            def says(a, b):
                p, q = x[a], y[b]
                r = np.einsum("ij,ij->i", A[p], B[q])
                r[(p < 0) | (q < 0)] = 0
                return r
            d = says(i[test], j[test]) - says(j[test], i[test])
            for a, b in nulls:
                d = d - (says(a[test], b[test]) - says(b[test], a[test])) / len(nulls)
            d_all.append(d / (np.sqrt((d ** 2).mean()) + 1e-12))
            new_all.append(self.new(i, j, learn, test))
        d, new = np.concatenate(d_all), np.concatenate(new_all)
        return z(d), z(d[new])

    # ---- word groups: words are first placed by the company they keep, then the groups are asked which comes first
    def places(self, i, j, learn, ks=(10, 8, 8), soft=5.0):
        """A few numbers for each word, from which words (and pieces) stand next to it in the learning part."""
        views, cols = (self.W, self.B, self.F), []
        for a, (x, k) in enumerate(zip(views, ks)):
            for b, (y, m) in enumerate(zip(views, ks)):
                if (a == 0) != (b == 0):
                    continue
                nx, ny = x.max() + 1, y.max() + 1
                p, q = x[i[learn]], y[j[learn]]
                ok = (p >= 0) & (q >= 0)
                C = np.bincount(p[ok] * ny + q[ok], minlength=nx * ny).reshape(nx, ny).astype(float)
                r, c, t = C.sum(1), C.sum(0), C.sum()
                u, v = 1 / np.sqrt(r + soft)[:, None], 1 / np.sqrt(c + soft)[None]
                A, B = lowrank((C - np.outer(r, c) / t) * u * v, min(k, m), self.rng)
                for E, col in ((A * u, x), (B * v.T, y)):
                    e = E[col]
                    e[col < 0] = 0
                    cols.append(e)
        Z = np.concatenate(cols, 1)
        Z = np.clip(Z / (Z.std(0) + 1e-12), -4, 4)
        Z -= Z.mean(0)
        w, U = np.linalg.eigh(Z.T @ Z / len(Z) + .05 * np.eye(Z.shape[1]))
        return Z @ U / np.sqrt(w)

    def groups(self, gaps=GAPS, rank=6):
        """{gap: (score, score on unseen pairs)}: the word groups' order at each gap."""
        a, b = self.pairs(1)
        out = {g: ([], []) for g in gaps}
        todo = {g: (p := self.pairs(g), self.nulls(*p)) for g in gaps}
        for f in range(FOLDS):
            Z = self.places(a, b, self.fold[a] != f)
            for g, ((i, j), nulls) in todo.items():
                learn = self.fold[i] != f
                test = ~learn
                M = Z[i[learn]].T @ Z[j[learn]]
                for p, q in nulls:
                    M = M - Z[p[learn]].T @ Z[q[learn]] / len(nulls)
                U, s, Vt = np.linalg.svd(M - M.T)
                M = (U[:, :rank] * s[:rank]) @ Vt[:rank]
                ZM = Z @ M
                d = np.einsum("ij,ij->i", ZM[i[test]], Z[j[test]])
                for p, q in nulls:
                    d = d - np.einsum("ij,ij->i", ZM[p[test]], Z[q[test]]) / len(nulls)
                out[g][0].append(d / (np.sqrt((d ** 2).mean()) + 1e-12))
                out[g][1].append(self.new(i, j, learn, test))
        res = {}
        for g, (d, new) in out.items():
            d, new = np.concatenate(d), np.concatenate(new)
            res[g] = z(d), z(d[new])
        return res

    def near(self):
        """Order at 2, 3 or 4 words apart taken together. Good for a message mixed with filler. The next word is left out, so a
        writer who only fits each word to the last one gives nothing. The middle of two sizes of table."""
        got = [self.pairs(g) for g in (2, 3, 4)]
        i, j = np.concatenate([a for a, _b in got]), np.concatenate([b for _a, b in got])
        both = [self.before(self.W, self.W, i, j, rank=r, soft=30.0) for r in (5, 12)]
        return tuple(float(np.mean(x)) for x in zip(*both))

    # ---- two-way spelling choices read as a stream of yes and no
    def streams(self, places=False):
        """{choice: (0 or 1 for each word that shows the choice, its page, or the number of the word)}"""
        out, at = {k: ([], []) for k in SPELLINGS}, -1
        for pi, (body, fol) in enumerate(zip(self.book, self.fold_words)):
            for x, y in zip(body, fol):
                for w, c in zip(x, y):
                    g, at = T.spell(w), at + 1

                    def put(k, bit):
                        out[k][0].append(int(bit))
                        out[k][1].append(at if places else pi)
                    want = sum(s in ("k", "ckh") for s in c)
                    tall = [D.TALL[s] for s in g if s in D.TALL]
                    if want and tall:
                        put("k or t", tall[max(0, len(tall) - want)])
                    bench = [s for s in g if s in ("ch", "sh")]
                    if bench:
                        put("ch or sh", bench[0] == "sh")
                    if len(g) > 1 and g[-1] == "y":
                        h = g[:-1]
                        dy = h[-1] == "d" and len(h) > 1 and h[-2] in ("e", "ch", "sh")
                        h = h[:-1] if dy else h
                        if h[-1] in ("e", "ch", "sh"):
                            put("y or dy", dy)
                        if h[-1] == "e":
                            put("e or ee", len(h) > 1 and h[-2] == "e")
                    if g[-2:] == ("i", "n"):
                        put("ain or aiin", len(g) > 2 and g[-3] == "i")
        return {k: (np.array(a, dtype=np.int64), np.array(b, dtype=np.int64)) for k, (a, b) in out.items()}

    # ---- topics: do the same words share pages again elsewhere?
    def topic(self, apart=40):
        """Pairs of words on one page, far apart in it, that also share pages in the learning part, beyond their own numbers.
        Words of the same page only; look-alike words left out. Page spelling is folded away."""
        W, P = self.W, len(self.pages)
        V = W.max() + 1
        ok = W >= 0
        X = np.bincount(self.R.page[ok] * V + W[ok], minlength=P * V).reshape(P, V).astype(float)
        X = np.minimum(X, 2)
        size, uses = X.sum(1, keepdims=True), X.sum(0, keepdims=True)
        E = size * uses / X.sum()
        Y = (X - E) / np.sqrt(E + .3)
        Y -= Y.mean(1, keepdims=True)
        sheets = {}
        fold = (np.array([sheets.setdefault(p["sheet"], len(sheets)) for p in self.pages]) * 7 % FOLDS)
        d = []
        for f in range(FOLDS):
            _A, B = lowrank(Y[fold != f], 8, self.rng)
            half = np.arange(V) % 2 == 0                                  # one half of the words guesses the other half
            u, v = Y[fold == f][:, half] @ B[half], Y[fold == f][:, ~half] @ B[~half]
            d.append((u * v).sum(1))
        return z(np.concatenate(d))

    def scores(self):
        out = {}
        for g in GAPS:
            i, j = self.pairs(g)
            out[f"words {g}"], out[f"words {g} unseen"] = self.before(self.W, self.W, i, j)
            out[f"pieces {g}"], out[f"pieces {g} unseen"] = self.before(self.B, self.F, i, j)
        for g, (a, b) in self.groups().items():
            out[f"groups {g}"], out[f"groups {g} unseen"] = a, b
        out["near"], out["near unseen"] = self.near()
        out["topic"] = self.topic()
        return out
