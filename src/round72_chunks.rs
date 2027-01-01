// Round 72: the heavy counting for src/round72_chunks.py. Standard library only, one thread, no clock.
// Built by the Python file with the rustc already on the machine. Reads no file: everything comes in as numbers.
// Parts: units (a cut stream -> unit numbers), surprisal (next sign from the two before), lexicon cut (learned segmentation),
// drift (a two-signs-back table that may drift by page: twins and the no-message yardstick), lang_fit (does a unit stream fit a
// language better than made-up ones), runkey (a key where each letter is a run of 1 to 3 units, up to `cap` runs a letter).
use std::collections::HashMap;
use std::slice::{from_raw_parts as rd, from_raw_parts_mut as wr};

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E3779B97F4A7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
        z ^ (z >> 31)
    }
    fn below(&mut self, n: usize) -> usize { (((self.next() >> 32) * n as u64) >> 32) as usize }
    fn unif(&mut self) -> f64 { (self.next() >> 11) as f64 / (1u64 << 53) as f64 }
}

// ------------------------------------------------------------------ units
/// cut[i]: bit 0 = a unit starts at sign i; bit 1 = sign i is dropped. Units are numbered by first appearance.
#[no_mangle]
pub unsafe extern "C" fn units(n: usize, sign: *const i32, cut: *const u8, out_unit: *mut i32, out_start: *mut i32) -> usize {
    let (s, c) = (rd(sign, n), rd(cut, n));
    let (ou, os) = (wr(out_unit, n), wr(out_start, n));
    let mut map: HashMap<Vec<i32>, i32> = HashMap::new();
    let (mut cur, mut st, mut m): (Vec<i32>, usize, usize) = (vec![], 0, 0);
    for i in 0..=n {
        if i == n || c[i] & 1 != 0 {
            if !cur.is_empty() {
                let k = map.len() as i32;
                let id = *map.entry(cur.clone()).or_insert(k);
                ou[m] = id; os[m] = st as i32; m += 1; cur.clear();
            }
            if i == n { break; }
        }
        if c[i] & 2 == 0 { if cur.is_empty() { st = i; } cur.push(s[i]); }
    }
    m
}

// ------------------------------------------------------------------ a smoothed table of the next sign from the two before
struct Tri { k: usize, c0: Vec<f64>, c1: Vec<f64>, c2: HashMap<usize, Vec<f64>>, nt0: (f64, f64), nt1: Vec<(f64, f64)>, nt2: HashMap<usize, (f64, f64)> }
impl Tri {
    fn new(k: usize) -> Tri { Tri { k, c0: vec![0.0; k], c1: vec![0.0; (k + 1) * k], c2: HashMap::new(), nt0: (0.0, 0.0), nt1: vec![], nt2: HashMap::new() } }
    fn add(&mut self, a: usize, b: usize, y: usize) {
        let k = self.k;
        self.c0[y] += 1.0; self.c1[b * k + y] += 1.0;
        self.c2.entry(a * (k + 1) + b).or_insert_with(|| vec![0.0; k])[y] += 1.0;
    }
    fn finish(&mut self) {
        let k = self.k;
        let nt = |v: &[f64]| (v.iter().sum::<f64>(), v.iter().filter(|&&x| x > 0.0).count() as f64);
        self.nt0 = nt(&self.c0);
        self.nt1 = (0..=k).map(|b| nt(&self.c1[b * k..b * k + k])).collect();
        self.nt2 = self.c2.iter().map(|(&c, v)| (c, nt(v))).collect();
    }
    fn prob(&self, a: usize, b: usize, y: usize) -> f64 {
        let k = self.k;
        let mut p = 1.0 / k as f64;
        let (n, t) = self.nt0; if n > 0.0 { p = (self.c0[y] + t * p) / (n + t); }
        let (n, t) = self.nt1[b]; if n > 0.0 { p = (self.c1[b * k + y] + t * p) / (n + t); }
        let c = a * (k + 1) + b;
        if let Some(&(n, t)) = self.nt2.get(&c) { if n > 0.0 { p = (self.c2[&c][y] + t * p) / (n + t); } }
        p
    }
}

/// Bits of each sign from the two before (restarting where seg changes), the table counted on train positions only.
#[no_mangle]
pub unsafe extern "C" fn surprisal(n: usize, sign: *const i32, seg: *const i32, train: *const u8, k: usize, out: *mut f64) {
    let (s, g, tr, o) = (rd(sign, n), rd(seg, n), rd(train, n), wr(out, n));
    let ctx = |i: usize| {
        let b = if i >= 1 && g[i - 1] == g[i] { s[i - 1] as usize } else { k };
        let a = if i >= 2 && g[i - 2] == g[i] && b != k { s[i - 2] as usize } else { k };
        (a, b)
    };
    let mut t = Tri::new(k);
    for i in 0..n { if tr[i] != 0 { let (a, b) = ctx(i); t.add(a, b, s[i] as usize); } }
    t.finish();
    for i in 0..n { let (a, b) = ctx(i); o[i] = -t.prob(a, b, s[i] as usize).log2(); }
}

// ------------------------------------------------------------------ learned cut: units most predictable from each other
fn pack(s: &[i32]) -> u64 { s.iter().fold(0u64, |k, &x| k * 4096 + x as u64 + 1) }
fn plen(mut u: u64) -> usize { let mut l = 0; while u > 0 { u /= 4096; l += 1; } l }

fn ranges(seg: &[i32], keep: &dyn Fn(usize) -> bool) -> Vec<(usize, usize)> {
    let mut out = vec![];
    let n = seg.len();
    let mut i = 0;
    while i < n {
        let mut j = i + 1;
        while j < n && seg[j] == seg[i] { j += 1; }
        // inside one segment, only the positions kept, in runs
        let mut a = i;
        while a < j {
            if !keep(a) { a += 1; continue; }
            let mut b = a + 1;
            while b < j && keep(b) { b += 1; }
            out.push((a, b)); a = b;
        }
        i = j;
    }
    out
}

struct Lex { uni: HashMap<u64, f64>, tot: f64, big: HashMap<(u64, u64), f64>, bigtot: HashMap<u64, f64>, alpha: f64 }
impl Lex {
    fn cost1(&self, u: u64) -> Option<f64> { self.uni.get(&u).map(|&c| -(c / self.tot).log2()) }
    fn cost2(&self, v: u64, u: u64) -> Option<f64> {
        let pu = *self.uni.get(&u)? / self.tot;
        let cv = *self.bigtot.get(&v).unwrap_or(&0.0);
        let cvu = *self.big.get(&(v, u)).unwrap_or(&0.0);
        Some(-((cvu + self.alpha * pu) / (cv + self.alpha)).log2())
    }
}

/// Best cut of s[a..b] into units of 1..maxlen signs. bigram: the unit before counts. Returns the unit lengths.
fn viterbi_lex(s: &[i32], a: usize, b: usize, lex: &Lex, maxlen: usize, cost: f64, bigram: bool, single: f64) -> Vec<usize> {
    let m = b - a;
    let w = maxlen + 1;
    let mut best = vec![f64::INFINITY; (m + 1) * w];
    let mut back = vec![0usize; (m + 1) * w];
    best[0] = 0.0;
    for j in 1..=m {
        for l in 1..=maxlen.min(j) {
            let u = pack(&s[a + j - l..a + j]);
            let c1 = match lex.cost1(u) { Some(c) => c, None => if l == 1 { single } else { continue } };
            if j == l || !bigram {
                let prev = if j == l { 0 } else { (1..=maxlen).filter(|&q| q <= j - l).map(|q| (best[(j - l) * w + q], q)).fold((f64::INFINITY, 0), |x, y| if y.0 < x.0 { y } else { x }).1 };
                let base = if j == l { 0.0 } else { best[(j - l) * w + prev] };
                let v = base + c1 + cost;
                if v < best[j * w + l] { best[j * w + l] = v; back[j * w + l] = prev; }
            } else {
                for q in 1..=maxlen.min(j - l) {
                    let b0 = best[(j - l) * w + q];
                    if !b0.is_finite() { continue; }
                    let v0 = pack(&s[a + j - l - q..a + j - l]);
                    let c2 = lex.cost2(v0, u).unwrap_or(c1);
                    let v = b0 + c2 + cost;
                    if v < best[j * w + l] { best[j * w + l] = v; back[j * w + l] = q; }
                }
            }
        }
    }
    let (mut j, mut l) = (m, (1..=maxlen.min(m)).fold(1, |x, q| if best[m * w + q] < best[m * w + x] { q } else { x }));
    let mut out = vec![];
    while j > 0 { out.push(l); let q = back[j * w + l]; j -= l; l = q; }
    out.reverse();
    out
}

fn learn_lex(s: &[i32], train: &[(usize, usize)], maxlen: usize, cost: f64, iters: usize, bigram_iters: usize, minc: f64) -> Lex {
    let mut uni: HashMap<u64, f64> = HashMap::new();
    for &(a, b) in train { for i in a..b { for l in 1..=maxlen { if i + l <= b { *uni.entry(pack(&s[i..i + l])).or_default() += 1.0; } } } }
    let mut lex = Lex { tot: uni.values().sum(), uni, big: HashMap::new(), bigtot: HashMap::new(), alpha: 20.0 };
    let single = |lex: &Lex| -(0.5 / lex.tot).log2();
    for it in 0..iters + bigram_iters {
        let bigram = it >= iters;
        let sc = single(&lex);
        let (mut uni, mut big, mut bigtot): (HashMap<u64, f64>, HashMap<(u64, u64), f64>, HashMap<u64, f64>) = (HashMap::new(), HashMap::new(), HashMap::new());
        for &(a, b) in train {
            let ls = viterbi_lex(s, a, b, &lex, maxlen, cost, bigram, sc);
            let mut i = a;
            let mut prev = 0u64;
            for l in ls {
                let u = pack(&s[i..i + l]);
                *uni.entry(u).or_default() += 1.0;
                *big.entry((prev, u)).or_default() += 1.0; *bigtot.entry(prev).or_default() += 1.0;
                prev = u; i += l;
            }
        }
        // a unit seen fewer than minc times goes (single signs always stay)
        let ones: Vec<u64> = lex.uni.keys().cloned().filter(|&u| plen(u) == 1).collect();
        uni.retain(|&u, c| *c >= minc || plen(u) == 1);
        for u in ones { uni.entry(u).or_insert(0.5); }
        lex = Lex { tot: uni.values().sum(), uni, big, bigtot, alpha: 20.0 };
    }
    lex
}

/// Learn a cut on train positions (units of 1..maxlen signs, cost added per unit), then cut every position. out_cut[i] = 1 where a unit starts.
#[no_mangle]
pub unsafe extern "C" fn lexcut(n: usize, sign: *const i32, seg: *const i32, train: *const u8, maxlen: usize, cost: f64, iters: usize, bigram_iters: usize,
                                minc: f64, out_cut: *mut u8) {
    let (s, g, tr, o) = (rd(sign, n), rd(seg, n), rd(train, n), wr(out_cut, n));
    let trr = ranges(g, &|i| tr[i] != 0);
    let lex = learn_lex(s, &trr, maxlen, cost, iters, bigram_iters, minc);
    let single = -(0.5 / lex.tot).log2();
    for x in o.iter_mut() { *x = 0; }
    for (a, b) in ranges(g, &|_| true) {
        let mut i = a;
        for l in viterbi_lex(s, a, b, &lex, maxlen, cost, bigram_iters > 0, single) { o[i] = 1; i += l; }
    }
}

// ------------------------------------------------------------------ a table of the next token from the two before, that may drift by page
// Tokens 0..k-1; context symbol k = page start. Global part: smoothed as in Tri; local part: counts of the pages near p (same style), weight beta.
struct Drift { k: usize, glob: Tri, pages: Vec<HashMap<usize, Vec<(u16, f64)>>> }
fn ctx_of(t: &[i32], pg: &[i32], i: usize, k: usize) -> (usize, usize) {
    let b = if i >= 1 && pg[i - 1] == pg[i] { t[i - 1] as usize } else { k };
    let a = if i >= 2 && pg[i - 2] == pg[i] && b != k { t[i - 2] as usize } else { k };
    (a, b)
}
impl Drift {
    /// count on positions with use != 0; window: pages q with |q - p| <= w of the same style (also the page itself when it is counted)
    fn new(t: &[i32], pg: &[i32], style: &[i32], use_: &[u8], npages: usize, k: usize, w: usize) -> Drift {
        let mut glob = Tri::new(k);
        let mut per: Vec<HashMap<(usize, usize), f64>> = vec![HashMap::new(); npages];
        let mut sty = vec![-1i32; npages];
        for i in 0..t.len() {
            sty[pg[i] as usize] = style[i];
            if use_[i] == 0 { continue; }
            let (a, b) = ctx_of(t, pg, i, k);
            glob.add(a, b, t[i] as usize);
            *per[pg[i] as usize].entry((a * (k + 1) + b, t[i] as usize)).or_default() += 1.0;
        }
        glob.finish();
        let mut pages = vec![];
        for p in 0..npages {
            let mut m: HashMap<usize, HashMap<u16, f64>> = HashMap::new();
            if w > 0 || true {
                let lo = p.saturating_sub(w);
                let hi = (p + w).min(npages - 1);
                for q in lo..=hi {
                    if sty[q] != sty[p] { continue; }
                    for (&(c, y), &v) in &per[q] { *m.entry(c).or_default().entry(y as u16).or_default() += v; }
                }
            }
            pages.push(m.into_iter().map(|(c, v)| (c, v.into_iter().collect())).collect());
        }
        Drift { k, glob, pages }
    }
    fn prob(&self, p: usize, a: usize, b: usize, y: usize, beta: f64) -> f64 {
        let g = self.glob.prob(a, b, y);
        if beta.is_infinite() { return g; }
        match self.pages[p].get(&(a * (self.k + 1) + b)) {
            None => g,
            Some(v) => {
                let tot: f64 = v.iter().map(|x| x.1).sum();
                let c = v.iter().find(|x| x.0 as usize == y).map(|x| x.1).unwrap_or(0.0);
                (c + beta * g) / (tot + beta)
            }
        }
    }
}

/// A no-message twin: walk the book's own table, drifting by page and style (window w pages, weight beta), same tokens per line.
/// tok: tokens (signs and, if any, the space token); line: line number of each position (lines run in page order).
#[no_mangle]
pub unsafe extern "C" fn walk_twin(n: usize, tok: *const i32, page: *const i32, style: *const i32, line: *const i32, npages: usize, k: usize, w: usize,
                                   beta: f64, seed: u64, out: *mut i32) {
    let (t, pg, st, ln, o) = (rd(tok, n), rd(page, n), rd(style, n), rd(line, n), wr(out, n));
    let ones = vec![1u8; n];
    let d = Drift::new(t, pg, st, &ones, npages, k, w);
    let mut rng = Rng(seed);
    let _ = ln;
    let mut pd = vec![0.0; k];
    for i in 0..n {
        let (a, b) = ctx_of(o, pg, i, k);
        let p = pg[i] as usize;
        let mut tot = 0.0;
        for y in 0..k { pd[y] = d.prob(p, a, b, y, beta); tot += pd[y]; }
        let mut r = rng.unif() * tot;
        let mut y = 0;
        while y + 1 < k && r >= pd[y] { r -= pd[y]; y += 1; }
        o[i] = y as i32;
    }
}

/// Bits for the signs on test positions under the drifting table counted on train positions. sp: the space token (given, never
/// foretold; the other tokens are renormalised without it), or -1. Returns total bits; out_n: signs scored.
#[no_mangle]
pub unsafe extern "C" fn drift_bits(n: usize, tok: *const i32, page: *const i32, style: *const i32, train: *const u8, npages: usize, k: usize, w: usize,
                                    beta: f64, sp: i32, out_n: *mut f64) -> f64 {
    let (t, pg, st, tr) = (rd(tok, n), rd(page, n), rd(style, n), rd(train, n));
    let d = Drift::new(t, pg, st, tr, npages, k, w);
    let (mut bits, mut m) = (0.0, 0.0);
    for i in 0..n {
        if tr[i] != 0 || t[i] == sp { continue; }
        let (a, b) = ctx_of(t, pg, i, k);
        let p = pg[i] as usize;
        let mut q = d.prob(p, a, b, t[i] as usize, beta);
        if sp >= 0 { q /= 1.0 - d.prob(p, a, b, sp as usize, beta); }
        bits -= q.log2(); m += 1.0;
    }
    *out_n = m;
    bits
}

// ------------------------------------------------------------------ does a unit stream fit a language better than made-up ones (after contest73 opus_1)
struct Pairs { v: usize, d: [Vec<f32>; 2], e: [Vec<f32>; 2] }
fn pairs(x: &[i32], pg: &[i32], v: usize, lag: usize) -> Pairs {
    let mut nn = [vec![0f32; v * v], vec![0f32; v * v]];
    let mut ee = [vec![0f32; v * v], vec![0f32; v * v]];
    let mut s = 0;
    while s < x.len() {
        let mut t = s;
        while t < x.len() && pg[t] == pg[s] { t += 1; }
        let y = &x[s..t];
        let f = (pg[s] % 2) as usize;
        if y.len() > lag {
            let (mut a, mut b): (HashMap<usize, f32>, HashMap<usize, f32>) = (HashMap::new(), HashMap::new());
            for i in 0..y.len() - lag {
                let (p, q) = (y[i] as usize, y[i + lag] as usize);
                if p < v { *a.entry(p).or_default() += 1.0; }
                if q < v { *b.entry(q).or_default() += 1.0; }
                if p < v && q < v { nn[f][p * v + q] += 1.0; }
            }
            let m = (y.len() - lag) as f32;
            for (i, c) in &a { for (j, k) in &b { ee[f][i * v + j] += c * k / m; } }
        }
        s = t;
    }
    for f in 0..2 { for i in 0..v * v { nn[f][i] -= ee[f][i]; } }
    Pairs { v, d: nn, e: ee }
}
fn fake(p: &[f64], j: &[f64], l: usize, r: &mut Rng) -> Vec<f64> {
    let perm = |r: &mut Rng| { let mut v: Vec<usize> = (0..l).collect(); for i in (1..l).rev() { let k = r.below(i + 1); v.swap(i, k); } v };
    let (s, q) = (perm(r), perm(r));
    let mut o = vec![0.0; l * l];
    for a in 0..l { for b in 0..l { o[a * l + b] = j[s[a] * l + q[b]] / (p[s[a]] * p[q[b]]) * p[a] * p[b]; } }
    for _ in 0..200 {
        for a in 0..l { let t: f64 = o[a * l..a * l + l].iter().sum(); for b in 0..l { o[a * l + b] *= p[a] / t; } }
        for b in 0..l { let t: f64 = (0..l).map(|a| o[a * l + b]).sum(); for a in 0..l { o[a * l + b] *= p[b] / t; } }
    }
    o
}
fn mm(j: &[f64], p: &[f64], l: usize, s: f64) -> Vec<f32> {
    let k = l + 1;
    let mut m = vec![0f32; k * k];
    for a in 0..l { for b in 0..l { m[a * k + b] = (s * (j[a * l + b] / (p[a] * p[b]) - 1.0)).max(-0.8) as f32; } }
    m
}
/// fit on half f (anneal), test on the other half: returns how far the test pairs follow the language, in steps over chance
fn fit(q: &[&Pairs], f: usize, m: &[Vec<f32>], k: usize, rst: usize, sw: usize, r: &mut Rng) -> (f64, f64) {
    let v = q[0].v;
    let h = q.len();
    let lg: Vec<Vec<f32>> = m.iter().map(|m| m.iter().map(|x| (1.0 + x).ln()).collect()).collect();
    let mut best = (-1e18, 0.0);
    for _ in 0..rst {
        let mut c: Vec<usize> = (0..v).map(|_| r.below(k)).collect();
        for s in 0..sw {
            let t = 3.0 * (1.0 - s as f64 / sw as f64).powi(2) + 0.02;
            for _ in 0..v {
                let w = r.below(v);
                let mut z = vec![0f32; k];
                for g in 0..h {
                    let (d, e, l, mg) = (&q[g].d[f], &q[g].e[f], &lg[g], &m[g]);
                    let (mut n1, mut e1, mut n2, mut e2) = (vec![0f32; k], vec![0f32; k], vec![0f32; k], vec![0f32; k]);
                    for u in 0..v {
                        if u == w { continue; }
                        let y = c[u];
                        let (a, b) = (w * v + u, u * v + w);
                        n1[y] += d[a] + e[a]; e1[y] += e[a]; n2[y] += d[b] + e[b]; e2[y] += e[b];
                    }
                    let (dn, de) = (d[w * v + w] + e[w * v + w], e[w * v + w]);
                    for a in 0..k {
                        let mut x = 0f32;
                        for b in 0..k { x += n1[b] * l[a * k + b] - e1[b] * mg[a * k + b] + n2[b] * l[b * k + a] - e2[b] * mg[b * k + a]; }
                        z[a] += x + dn * l[a * k + a] - de * mg[a * k + a];
                    }
                }
                let mx = z.iter().cloned().fold(-1e18f32, f32::max);
                let sc: Vec<f64> = z.iter().map(|&x| ((x - mx) as f64 / t).exp()).collect();
                let tot: f64 = sc.iter().sum();
                let mut y = r.unif() * tot;
                let mut a = 0;
                while a < k - 1 && y > sc[a] { y -= sc[a]; a += 1; }
                c[w] = a;
            }
        }
        let g2 = 1 - f;
        let (mut tr, mut nu, mut de) = (0f64, 0f64, 1e-9f64);
        for hh in 0..h { for a in 0..v { for b in 0..v {
            let i = a * v + b;
            let (x, y) = (m[hh][c[a] * k + c[b]], lg[hh][c[a] * k + c[b]]);
            tr += ((q[hh].d[f][i] + q[hh].e[f][i]) * y - q[hh].e[f][i] * x) as f64;
            nu += (q[hh].d[g2][i] * x) as f64; de += (q[hh].e[g2][i] * x * x) as f64;
        } } }
        if tr > best.0 { best = (tr, nu / de.sqrt()); }
    }
    best
}
/// x: unit numbers, commonest first, v and above = rare. j: joint letter-pair shares (l x l), p: letter shares.
/// Fit on odd pages, test on even pages. out[0] = the language, out[1..] = made-up languages (rows and columns mixed apart).
#[no_mangle]
pub unsafe extern "C" fn lang_fit(n: usize, x: *const i32, page: *const i32, v: usize, l: usize, j: *const f64, p: *const f64, nfake: usize, sweeps: usize,
                                  restarts: usize, seed: u64, out: *mut f64) {
    let (x, pg, j, p, o) = (rd(x, n), rd(page, n), rd(j, l * l), rd(p, l), wr(out, 1 + nfake));
    let (q1, q2) = (pairs(x, pg, v, 1), pairs(x, pg, v, 2));
    let mut r = Rng(seed);
    let mut rf = Rng(seed ^ 0x5555);
    let run = |jj: &[f64], r: &mut Rng| {
        let mut j2 = vec![0.0; l * l];
        for a in 0..l { for b in 0..l {
            for c in 0..l { j2[a * l + b] += 0.5 * jj[a * l + c] * jj[c * l + b] / p[c]; }
            j2[a * l + b] += 0.5 * jj[a * l + b];
        } }
        let m = [mm(jj, p, l, 0.6), mm(&j2, p, l, 0.5)];
        fit(&[&q1, &q2], 1, &m, l + 1, restarts, sweeps, r).1
    };
    o[0] = run(j, &mut r);
    for i in 0..nfake { let fj = fake(p, j, l, &mut rf); o[1 + i] = run(&fj, &mut r); }
}

// ------------------------------------------------------------------ run key: each letter written as a run of 1..3 units, up to `cap` runs a letter
struct Lm { l: usize, lp2: Vec<f64>, lp1: Vec<f64>, lq: Vec<f64>, qlen: [f64; 4], maxrun: usize }   // letters 0..l-1, l = noise; lq: ln share of each unit
impl Lm {
    fn noise(&self, s: &[i32]) -> f64 { self.qlen[s.len()] + s.iter().map(|&x| self.lq[x as usize]).sum::<f64>() }
}

struct Fit { types: HashMap<u64, usize>, runs: Vec<u64>, n: Vec<f64>, key: Vec<usize>, start: Vec<f64>, pred: Vec<Vec<(usize, f64)>>, succ: Vec<Vec<(usize, f64)>>, selfp: Vec<f64>, noise: Vec<f64> }

fn unpack_into(u: u64, buf: &mut Vec<i32>) { buf.clear(); let mut x = u; while x > 0 { buf.push((x % 4096) as i32 - 1); x /= 4096; } buf.reverse(); }

fn count_fit(s: &[i32], toks: &[Vec<(usize, usize)>], lm: &Lm, old: &HashMap<u64, usize>) -> Fit {
    let mut types: HashMap<u64, usize> = HashMap::new();
    let (mut runs, mut n, mut start, mut noise) = (vec![], vec![], vec![], vec![]);
    let mut adj: HashMap<(usize, usize), f64> = HashMap::new();
    for seg in toks {
        let mut prev = usize::MAX;
        for &(a, l) in seg {
            let u = pack(&s[a..a + l]);
            let id = *types.entry(u).or_insert_with(|| { runs.push(u); n.push(0.0); start.push(0.0); noise.push(lm.noise(&s[a..a + l])); runs.len() - 1 });
            n[id] += 1.0;
            if prev == usize::MAX { start[id] += 1.0; } else { *adj.entry((prev, id)).or_default() += 1.0; }
            prev = id;
        }
    }
    let k = runs.len();
    let (mut pred, mut succ, mut selfp) = (vec![vec![]; k], vec![vec![]; k], vec![0.0; k]);
    for (&(a, b), &c) in &adj { if a == b { selfp[a] += c; } else { succ[a].push((b, c)); pred[b].push((a, c)); } }
    let key = runs.iter().map(|u| *old.get(u).unwrap_or(&lm.l)).collect();
    Fit { types, runs, n, key, start, pred, succ, selfp, noise }
}

fn xlx(x: f64) -> f64 { if x > 0.0 { x * x.ln() } else { 0.0 } }

fn objective(f: &Fit, lm: &Lm) -> f64 {
    let l1 = lm.l + 1;
    let mut tot = 0.0;
    let mut nc = vec![0.0; l1];
    for t in 0..f.runs.len() {
        let c = f.key[t];
        tot += f.start[t] * lm.lp1[c] + f.selfp[t] * lm.lp2[c * l1 + c];
        for &(s, x) in &f.succ[t] { tot += x * lm.lp2[c * l1 + f.key[s]]; }
        if c < lm.l { tot += xlx(f.n[t]); nc[c] += f.n[t]; } else { tot += f.n[t] * f.noise[t]; }
    }
    for c in 0..lm.l { tot -= xlx(nc[c]); }
    tot
}

fn climb(f: &mut Fit, lm: &Lm, cap: usize, minc: f64, sweeps: usize, r: &mut Rng) {
    let (l, l1) = (lm.l, lm.l + 1);
    let k = f.runs.len();
    let mut nc = vec![0.0; l1];
    let mut used = vec![0usize; l1];
    for t in 0..k { nc[f.key[t]] += f.n[t]; used[f.key[t]] += 1; }
    let mut order: Vec<usize> = (0..k).collect();
    let mut g = vec![0.0; l1];
    for _ in 0..sweeps {
        for i in (1..k).rev() { let j = r.below(i + 1); order.swap(i, j); }
        let mut moved = false;
        for &t in &order {
            let old = f.key[t];
            nc[old] -= f.n[t]; used[old] -= 1;
            for c in 0..l1 { g[c] = f.start[t] * lm.lp1[c] + f.selfp[t] * lm.lp2[c * l1 + c]; }
            for &(s, x) in &f.pred[t] { let a = f.key[s] * l1; for c in 0..l1 { g[c] += x * lm.lp2[a + c]; } }
            for &(s, x) in &f.succ[t] { let b = f.key[s]; for c in 0..l1 { g[c] += x * lm.lp2[c * l1 + b]; } }
            let mut best = l;
            g[l] += f.n[t] * f.noise[t];
            for c in 0..l {
                g[c] += xlx(f.n[t]) + xlx(nc[c]) - xlx(nc[c] + f.n[t]);
                if f.n[t] >= minc && used[c] < cap && g[c] > g[best] + 1e-9 { best = c; }
            }
            if old < l && f.n[t] >= minc && used[old] < cap && g[old] >= g[best] - 1e-9 { best = old; }
            f.key[t] = best; nc[best] += f.n[t]; used[best] += 1;
            moved |= best != old;
        }
        if !moved { break; }
    }
}


/// the part of the score that touches the runs in `set` (pairs counted once), with the letter totals part for the letters in `lets`
fn local(f: &Fit, lm: &Lm, set: &[usize], nc: &[f64], lets: &[usize]) -> f64 {
    let l1 = lm.l + 1;
    let mut tot = 0.0;
    for &t in set {
        let c = f.key[t];
        tot += f.start[t] * lm.lp1[c] + f.selfp[t] * lm.lp2[c * l1 + c];
        for &(s, x) in &f.succ[t] { tot += x * lm.lp2[c * l1 + f.key[s]]; }
        for &(s, x) in &f.pred[t] { if !set.contains(&s) { tot += x * lm.lp2[f.key[s] * l1 + c]; } }
        tot += if c < lm.l { xlx(f.n[t]) } else { f.n[t] * f.noise[t] };
    }
    for &c in lets { if c < lm.l { tot -= xlx(nc[c]); } }
    tot
}

/// simulated annealing over the key: move a run to another letter (or to noise), or swap the letters of two runs when the letter is full
fn anneal(f: &mut Fit, lm: &Lm, cap: usize, minc: f64, moves: usize, t0: f64, t1: f64, r: &mut Rng) {
    let (l, l1) = (lm.l, lm.l + 1);
    let k = f.runs.len();
    let elig: Vec<usize> = (0..k).filter(|&t| f.n[t] >= minc).collect();
    if elig.is_empty() { return; }
    let mut nc = vec![0.0; l1];
    let mut members: Vec<Vec<usize>> = vec![vec![]; l1];
    for t in 0..k { nc[f.key[t]] += f.n[t]; members[f.key[t]].push(t); }
    for i in 0..moves {
        let temp = t0 * (t1 / t0).powf(i as f64 / moves as f64);
        let t = elig[r.below(elig.len())];
        let a = f.key[t];
        let c = r.below(l1);
        if c == a { continue; }
        let swap = c < l && members[c].len() >= cap;
        let u = if swap { let m = &members[c]; let u = m[r.below(m.len())]; if f.n[u] < minc { continue; } Some(u) } else { None };
        let set: Vec<usize> = match u { Some(u) => vec![t, u], None => vec![t] };
        let lets = [a, c];
        let before = local(f, lm, &set, &nc, &lets);
        // apply
        f.key[t] = c; nc[a] -= f.n[t]; nc[c] += f.n[t];
        if let Some(u) = u { f.key[u] = a; nc[c] -= f.n[u]; nc[a] += f.n[u]; }
        let after = local(f, lm, &set, &nc, &lets);
        let d = after - before;
        if d >= 0.0 || r.unif() < (d / temp).exp() {
            members[a].retain(|&x| x != t); members[c].push(t);
            if let Some(u) = u { members[c].retain(|&x| x != u); members[a].push(u); }
        } else {
            f.key[t] = a; nc[c] -= f.n[t]; nc[a] += f.n[t];
            if let Some(u) = u { f.key[u] = c; nc[a] -= f.n[u]; nc[c] += f.n[u]; }
        }
    }
}

/// a first key: the commonest runs go to the letters most short of their share; with jitter for restarts after the first
fn greedy(f: &mut Fit, lm: &Lm, cap: usize, minc: f64, jitter: bool, r: &mut Rng) {
    let l = lm.l;
    let p: Vec<f64> = (0..l).map(|c| lm.lp1[c].exp()).collect();
    let ps: f64 = p.iter().sum();
    let tot: f64 = f.n.iter().sum();
    let mut order: Vec<usize> = (0..f.runs.len()).collect();
    order.sort_by(|&a, &b| f.n[b].partial_cmp(&f.n[a]).unwrap());
    let (mut mass, mut used) = (vec![0.0; l], vec![0usize; l]);
    for t in order {
        f.key[t] = l;
        if f.n[t] < minc { continue; }
        let mut cand: Vec<(f64, usize)> = (0..l).filter(|&c| used[c] < cap).map(|c| (p[c] / ps * tot * 0.85 - mass[c], c)).collect();
        if cand.is_empty() { continue; }
        cand.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap());
        if cand[0].0 < -0.25 * f.n[t] && !jitter { continue; }
        let c = if jitter { cand[r.below(cand.len().min(3))].1 } else { cand[0].1 };
        f.key[t] = c; mass[c] += f.n[t]; used[c] += 1;
    }
}

/// best cut of s[a..b] into runs under the key (letters with their run shares, noise for anything)
fn viterbi_key(s: &[i32], a: usize, b: usize, f: &Fit, nc: &[f64], lm: &Lm) -> Vec<(usize, usize)> {
    let (l1, m) = (lm.l + 1, b - a);
    let mut best = vec![f64::NEG_INFINITY; (m + 1) * l1];
    let mut back = vec![(0u8, 0u16); (m + 1) * l1];
    for j in 1..=m {
        for len in 1..=lm.maxrun.min(j) {
            let r = &s[a + j - len..a + j];
            let u = pack(r);
            let mut opts: [(usize, f64); 2] = [(lm.l, lm.noise(r)), (usize::MAX, 0.0)];
            if let Some(&t) = f.types.get(&u) { let c = f.key[t]; if c < lm.l { opts[1] = (c, (f.n[t] / nc[c]).ln()); } }
            for &(c, e) in &opts {
                if c == usize::MAX { continue; }
                let (mut v, mut from) = (f64::NEG_INFINITY, 0usize);
                if j == len { v = lm.lp1[c]; } else {
                    let row = &best[(j - len) * l1..(j - len + 1) * l1];
                    for q in 0..l1 { let x = row[q] + lm.lp2[q * l1 + c]; if x > v { v = x; from = q; } }
                }
                let v = v + e;
                if v > best[j * l1 + c] { best[j * l1 + c] = v; back[j * l1 + c] = (len as u8, from as u16); }
            }
        }
    }
    let mut c = (0..l1).fold(0, |x, q| if best[m * l1 + q] > best[m * l1 + x] { q } else { x });
    let mut j = m;
    let mut out = vec![];
    while j > 0 { let (len, from) = back[j * l1 + c]; out.push((a + j - len as usize, len as usize)); j -= len as usize; c = from as usize; }
    out.reverse();
    out
}

unsafe fn lm_from(l: usize, lp2: *const f64, lp1: *const f64, nu: usize, lq: *const f64, qlen: *const f64, maxrun: usize) -> Lm {
    let q = rd(qlen, 3);
    let qlen = if maxrun == 1 { [0.0, 0.0, f64::NEG_INFINITY, f64::NEG_INFINITY] } else { [0.0, q[0], q[1], q[2]] };
    Lm { l, lp2: rd(lp2, (l + 1) * (l + 1)).to_vec(), lp1: rd(lp1, l + 1).to_vec(), lq: rd(lq, nu).to_vec(), qlen, maxrun }
}

/// Fit a run key on positions with use != 0 (runs never cross a change of seg). Returns the number of runs given a letter; writes them
/// (packed run, letter, count) into out_* (room for `room`). out_obj: the fit's score.
#[no_mangle]
pub unsafe extern "C" fn runkey_fit(n: usize, unit: *const i32, seg: *const i32, use_: *const u8, l: usize, lp2: *const f64, lp1: *const f64, nu: usize,
                                    lq: *const f64, qlen: *const f64, maxrun: usize, cap: usize, minc: f64, restarts: usize, iters: usize, moves: usize, seed: u64, room: usize,
                                    out_run: *mut u64, out_letter: *mut i32, out_count: *mut f64, out_obj: *mut f64) -> usize {
    let (s, g, us) = (rd(unit, n), rd(seg, n), rd(use_, n));
    let lm = lm_from(l, lp2, lp1, nu, lq, qlen, maxrun);
    let segs = ranges(g, &|i| us[i] != 0);
    let mut r = Rng(seed);
    // first cut: the learned cut (units of 1 to maxrun, cost -2 a unit, the unit before counts), as in lexcut
    let lex = learn_lex(s, &segs, maxrun, -2.0, if maxrun > 1 { 6 } else { 1 }, if maxrun > 1 { 2 } else { 0 }, 5.0);
    let single = -(0.5 / lex.tot).log2();
    let mut toks: Vec<Vec<(usize, usize)>> = segs.iter().map(|&(a, b)| {
        let mut i = a;
        viterbi_lex(s, a, b, &lex, maxrun, -2.0, maxrun > 1, single).into_iter().map(|len| { let x = (i, len); i += len; x }).collect()
    }).collect();
    let mut carry: HashMap<u64, usize> = HashMap::new();
    let mut f = count_fit(s, &toks, &lm, &carry);
    for it in 0..=iters {
        if it == 0 {
            let mut best: Option<(f64, Vec<usize>)> = None;
            for rs in 0..restarts.max(1) {
                greedy(&mut f, &lm, cap, minc, rs > 0, &mut r);
                let tot: f64 = f.n.iter().sum();
                anneal(&mut f, &lm, cap, minc, moves, 0.02 * tot / l as f64, 0.2, &mut r);
                climb(&mut f, &lm, cap, minc, 40, &mut r);
                let o = objective(&f, &lm);
                if best.as_ref().map_or(true, |b| o > b.0) { best = Some((o, f.key.clone())); }
            }
            f.key = best.unwrap().1;
        } else {
            let tot: f64 = f.n.iter().sum();
            anneal(&mut f, &lm, cap, minc, moves / 2, 0.002 * tot / l as f64, 0.2, &mut r);
            climb(&mut f, &lm, cap, minc, 40, &mut r);
        }
        if it == iters { break; }
        let mut nc = vec![0.0; l + 1];
        for t in 0..f.runs.len() { nc[f.key[t]] += f.n[t]; }
        toks = segs.iter().map(|&(a, b)| viterbi_key(s, a, b, &f, &nc, &lm)).collect();
        carry = f.runs.iter().zip(&f.key).map(|(&u, &c)| (u, c)).collect();
        f = count_fit(s, &toks, &lm, &carry);
    }
    *out_obj = objective(&f, &lm);
    let (or, ol, oc) = (wr(out_run, room), wr(out_letter, room), wr(out_count, room));
    let mut m = 0;
    for t in 0..f.runs.len() { if f.key[t] < l && m < room { or[m] = f.runs[t]; ol[m] = f.key[t] as i32; oc[m] = f.n[t]; m += 1; } }
    m
}

/// Bits for the units on positions with use != 0 under a run key (summed over every cut and letter: forward sums).
#[no_mangle]
pub unsafe extern "C" fn runkey_bits(n: usize, unit: *const i32, seg: *const i32, use_: *const u8, l: usize, lp2: *const f64, lp1: *const f64, nu: usize,
                                     lq: *const f64, qlen: *const f64, maxrun: usize, nk: usize, run: *const u64, letter: *const i32, count: *const f64, out_n: *mut f64) -> f64 {
    let (s, g, us) = (rd(unit, n), rd(seg, n), rd(use_, n));
    let lm = lm_from(l, lp2, lp1, nu, lq, qlen, maxrun);
    let (rn, le, co) = (rd(run, nk), rd(letter, nk), rd(count, nk));
    let l1 = l + 1;
    let mut nc = vec![0.0; l1];
    let mut key: HashMap<u64, (usize, f64)> = HashMap::new();
    for i in 0..nk { nc[le[i] as usize] += co[i]; }
    for i in 0..nk { key.insert(rn[i], (le[i] as usize, (co[i] / nc[le[i] as usize]).ln())); }
    let p2: Vec<f64> = lm.lp2.iter().map(|x| x.exp()).collect();
    let (mut tot, mut m) = (0.0, 0.0);
    let mut buf = vec![];
    for (a, b) in ranges(g, &|i| us[i] != 0) {
        let len = b - a;
        let mut al = vec![f64::NEG_INFINITY; (len + 1) * l1];
        let mut mx = vec![0.0; len + 1];
        let mut ex = vec![0.0; (len + 1) * l1];
        for j in 1..=len {
            for ln in 1..=lm.maxrun.min(j) {
                let r = &s[a + j - ln..a + j];
                let u = pack(r);
                let mut opts: [(usize, f64); 2] = [(l, lm.noise(r)), (usize::MAX, 0.0)];
                if let Some(&(c, e)) = key.get(&u) { opts[1] = (c, e); }
                for &(c, e) in &opts {
                    if c == usize::MAX { continue; }
                    let v = if j == ln { lm.lp1[c] } else {
                        let p = j - ln;
                        let mut z = 0.0;
                        for q in 0..l1 { z += ex[p * l1 + q] * p2[q * l1 + c]; }
                        z.ln() + mx[p]
                    } + e;
                    let x = &mut al[j * l1 + c];
                    *x = if x.is_finite() { let hi = x.max(v); hi + ((*x - hi).exp() + (v - hi).exp()).ln() } else { v };
                }
            }
            let row = &al[j * l1..(j + 1) * l1];
            let h = row.iter().cloned().fold(f64::NEG_INFINITY, f64::max);
            mx[j] = h;
            for q in 0..l1 { ex[j * l1 + q] = (row[q] - h).exp(); }
        }
        let z: f64 = ex[len * l1..(len + 1) * l1].iter().sum();
        tot -= (z.ln() + mx[len]) / std::f64::consts::LN_2;
        m += len as f64;
    }
    let _ = &mut buf; unpack_into(0, &mut buf);
    *out_n = m;
    tot
}

// ------------------------------------------------------------------ grid stage 1: cut, number the units, pair bits, and a fingerprint of the unit stream
/// cut as in `units`. lsp: log2 share of each sign (odd pages). Units foretold from the unit before (counted on odd pages, leaning on the
/// unit's share, which leans on its spelling: sign shares, a stop after each sign with chance one half). out: [bits per sign on even pages,
/// units, kinds]; out_hash: a fingerprint of the stream of units (same stream, same fingerprint).
#[no_mangle]
pub unsafe extern "C" fn chunk_pairs(n: usize, sign: *const i32, cut: *const u8, page: *const i32, k: usize, lsp: *const f64, beta: f64, gamma: f64,
                                     out: *mut f64, out_hash: *mut u64) {
    let (s, c, pg, lsp) = (rd(sign, n), rd(cut, n), rd(page, n), rd(lsp, k));
    let mut map: HashMap<Vec<i32>, usize> = HashMap::new();
    let (mut ids, mut upage, mut spell): (Vec<usize>, Vec<i32>, Vec<f64>) = (vec![], vec![], vec![]);
    let mut cur: Vec<i32> = vec![];
    let mut cur_page = 0;
    let mut h: u64 = 0xcbf29ce484222325;
    let mut even_signs: f64 = 0.0;
    for i in 0..=n {
        if i < n && pg[i] % 2 == 0 && c[i] & 2 == 0 { even_signs += 1.0; }
        if i == n || c[i] & 1 != 0 {
            if !cur.is_empty() {
                let kk = map.len();
                let id = *map.entry(cur.clone()).or_insert_with(|| { spell.push(cur.iter().map(|&x| lsp[x as usize] - 1.0).sum()); kk });
                if upage.last().map_or(true, |&p| p != cur_page) { h = (h ^ 0xffff_ffff).wrapping_mul(0x100000001b3); }
                h = (h ^ id as u64).wrapping_mul(0x100000001b3);
                ids.push(id); upage.push(cur_page); cur.clear();
            }
            if i == n { break; }
        }
        if c[i] & 2 == 0 { if cur.is_empty() { cur_page = pg[i]; } cur.push(s[i]); }
    }
    let kinds = map.len();
    let m = ids.len();
    let mut c1 = vec![0.0; kinds];
    let mut cv = vec![0.0; kinds + 1];
    let mut pair: HashMap<(usize, usize), f64> = HashMap::new();
    let prev = |j: usize| if j == 0 || upage[j - 1] != upage[j] { kinds } else { ids[j - 1] };
    for j in 0..m { if upage[j] % 2 == 1 { c1[ids[j]] += 1.0; cv[prev(j)] += 1.0; *pair.entry((prev(j), ids[j])).or_default() += 1.0; } }
    let tot: f64 = c1.iter().sum();
    let mut bits = 0.0;
    for j in 0..m {
        if upage[j] % 2 == 1 { continue; }
        let u = ids[j];
        let p1 = (c1[u] + gamma * spell[u].exp2()) / (tot + gamma);
        let v = prev(j);
        let cvu = *pair.get(&(v, u)).unwrap_or(&0.0);
        bits -= ((cvu + beta * p1) / (cv[v] + beta)).log2();
    }
    let o = wr(out, 3);
    o[0] = bits / even_signs.max(1.0); o[1] = m as f64; o[2] = kinds as f64;
    *out_hash = h;
}
