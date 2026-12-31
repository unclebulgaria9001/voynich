// Fast scoring and climbing for src/round63_keysearch3.py (Round 63, third key search). No crates, no clock, one thread.
// Built by the Python file with the rustc already on the machine. The score is that of round63_keysearch.make_score; here only the words
// whose part changes are counted again. A key is one number for each word part: 0..19 a letter, 20 silent. Part K (rare) is always silent.
const NL: usize = 20;
type V = [f64; NL];

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 { self.0 = self.0.wrapping_add(0x9E3779B97F4A7C15); let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9); z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB); z ^ (z >> 31) }
    fn below(&mut self, n: usize) -> usize { (((self.next() >> 32) * n as u64) >> 32) as usize }
}

// Letter triples laid out so that "the changing letter in these places" is one run of 20 numbers.
pub struct Lang { p: Vec<f64>, t: [Vec<V>; 8] }
impl Lang {
    fn new(p: &[f64]) -> Lang {
        let at = |a: usize, b: usize, c: usize| p[(a * NL + b) * NL + c];
        let mut t: [Vec<V>; 8] = Default::default();
        for mask in 1..8usize {                                   // bit 0: first place changes, bit 1: second, bit 2: third
            t[mask] = vec![[0.0; NL]; NL * NL * NL];
            for a in 0..NL { for b in 0..NL { for c in 0..NL { for l in 0..NL {
                t[mask][(a * NL + b) * NL + c][l] = at(if mask & 1 > 0 { l } else { a }, if mask & 2 > 0 { l } else { b }, if mask & 4 > 0 { l } else { c });
            }}}}
        }
        Lang { p: p.to_vec(), t }
    }
}

struct Book<'a> { n: usize, k: usize, ids: Vec<usize>, at: Vec<Vec<usize>>, lang: &'a Lang, xlogx: Vec<f64>, base: f64 }
impl<'a> Book<'a> {
    fn new(ids: Vec<usize>, k: usize, lang: &'a Lang) -> Book<'a> {
        let n = ids.len();
        let mut at = vec![vec![]; k + 1];
        for (i, &c) in ids.iter().enumerate() { at[c].push(i); }
        let xlogx: Vec<f64> = (0..=n).map(|x| if x > 0 { x as f64 * (x as f64).ln() } else { 0.0 }).collect();
        let base = at.iter().map(|v| xlogx[v.len()]).sum::<f64>() - xlogx[n];
        Book { n, k, ids, at, lang, xlogx, base }
    }
    fn score(&self, key: &[usize]) -> f64 {
        let (mut a, mut b, mut lat, mut ns) = (NL, NL, 0.0, 0usize);
        let mut tot = [0usize; NL];
        for &c in &self.ids { let l = key[c]; if l < NL {
            if ns >= 2 { lat += self.lang.p[(a * NL + b) * NL + l]; }
            a = b; b = l; ns += 1; tot[l] += 1; } }
        lat + self.base + self.xlogx[ns] - tot.iter().map(|&x| self.xlogx[x]).sum::<f64>()
    }
}

// DENSE: every word speaks (the first solve), so the neighbours are simply the next words; same sums in the same order, only quicker.
struct State<'a, 'b, const DENSE: bool> { b: &'b Book<'a>, key: Vec<usize>, bits: Vec<u64>, tot: [usize; NL], ns: usize }
impl<'a, 'b, const DENSE: bool> State<'a, 'b, DENSE> {
    fn new(b: &'b Book<'a>, key: Vec<usize>) -> Self {
        let mut s = State { b, key, bits: vec![0; b.n / 64 + 1], tot: [0; NL], ns: 0 };
        for i in 0..b.n { let l = s.key[b.ids[i]]; if l < NL { s.bits[i >> 6] |= 1 << (i & 63); s.tot[l] += 1; s.ns += 1; } }
        s
    }
    #[inline(always)] fn before(&self, i: usize, c: usize) -> Option<usize> {      // last speaking word before i that is not of part c
        if DENSE { let mut j = i; while j > 0 { j -= 1; if self.b.ids[j] != c { return Some(j); } } return None; }
        let mut w = i >> 6; let mut x = self.bits[w] & ((1u64 << (i & 63)) - 1);
        loop { if x != 0 { return Some((w << 6) + 63 - x.leading_zeros() as usize); } if w == 0 { return None; } w -= 1; x = self.bits[w]; }
    }
    #[inline(always)] fn after(&self, i: usize, c: usize) -> Option<usize> {
        if DENSE { let mut j = i + 1; while j < self.b.n { if self.b.ids[j] != c { return Some(j); } j += 1; } return None; }
        let mut w = i >> 6; let mut x = self.bits[w] & !((1u64 << (i & 63)) | ((1u64 << (i & 63)) - 1));
        loop { if x != 0 { return Some((w << 6) + x.trailing_zeros() as usize); } w += 1; if w == self.bits.len() { return None; } x = self.bits[w]; }
    }
    // Take part c out of the text; then the score of every choice for c, less a number that is the same for all of them.
    fn lift(&mut self, c: usize) { let l = self.key[c]; if l < NL { if !DENSE { for &i in &self.b.at[c] { self.bits[i >> 6] &= !(1 << (i & 63)); } }
        self.tot[l] -= self.b.at[c].len(); self.ns -= self.b.at[c].len(); } self.key[c] = NL; }
    fn put(&mut self, c: usize, l: usize) { self.key[c] = l; if l < NL { if !DENSE { for &i in &self.b.at[c] { self.bits[i >> 6] |= 1 << (i & 63); } }
        self.tot[l] += self.b.at[c].len(); self.ns += self.b.at[c].len(); } }
    fn choices(&self, c: usize) -> [f64; NL + 1] {
        let (mut v, mut silent) = ([0.0; NL], 0.0);
        let pos = &self.b.at[c]; let lang = self.b.lang;
        let let_at = |i: usize| self.key[self.b.ids[i]];
        // a group: places of c with fewer than two other speaking words between them, with two others on each side
        let mut j = 0;
        let (mut o3, mut o2) = (NL, NL);                          // the others, c left out
        let (mut m3, mut m2) = (NL, NL);                          // with c in; NL + 1 = c itself, NL = nothing yet
        macro_rules! step_all { ($x:expr) => {{ let x = $x; if m3 != NL && m2 != NL {
            let mask = (m3 > NL) as usize | ((m2 > NL) as usize) << 1 | ((x > NL) as usize) << 2;
            let z = |q: usize| if q > NL { 0 } else { q };
            let r = &lang.t[mask][(z(m3) * NL + z(m2)) * NL + z(x)];
            for l in 0..NL { v[l] += r[l]; } } m3 = m2; m2 = x; }} }
        macro_rules! step_other { ($x:expr) => {{ let x = $x; if o3 != NL && o2 != NL { silent += lang.p[(o3 * NL + o2) * NL + x]; } o3 = o2; o2 = x; }} }
        while j < pos.len() {
            o3 = NL; o2 = NL; m3 = NL; m2 = NL;
            if let Some(p1) = self.before(pos[j], c) { if let Some(p2) = self.before(p1, c) { let x = let_at(p2); o2 = x; m2 = x; }
                let x = let_at(p1); o3 = o2; o2 = x; m3 = m2; m2 = x; }
            loop {
                step_all!(NL + 1);
                let q = if j + 1 < pos.len() { pos[j + 1] } else { usize::MAX };
                let a = self.after(pos[j], c);
                j += 1;
                let Some(a) = a else { if q == usize::MAX { break } else { continue } };
                if a > q { continue; }
                let x = let_at(a); step_other!(x); step_all!(x);
                let b = self.after(a, c);
                if let Some(b) = b { if b < q { let x = let_at(b); step_other!(x); step_all!(x); break; } }
                if q == usize::MAX { break; }
            }
        }
        let n = self.b.at[c].len(); let xl = &self.b.xlogx;
        let mut out = [0.0; NL + 1];
        for l in 0..NL { out[l] = v[l] + xl[self.ns + n] - xl[self.ns] - xl[self.tot[l] + n] + xl[self.tot[l]]; }
        out[NL] = silent;
        out
    }
    // Part by part, the best choice for each, until nothing helps or 'passes' rounds are done. Returns the rounds used.
    fn climb(&mut self, silent_too: bool, passes: usize, rng: &mut Rng) -> usize {
        let mut order: Vec<usize> = (0..self.b.k).collect();
        for r in 0..passes {
            for i in (1..order.len()).rev() { let j = rng.below(i + 1); order.swap(i, j); }
            let mut moved = false;
            for &c in &order {
                let old = self.key[c];
                self.lift(c);
                let g = self.choices(c);
                let mut best = old;
                for l in 0..(if silent_too { NL + 1 } else { NL }) { if g[l] > g[best] + 1e-9 { best = l; } }
                self.put(c, best);
                moved |= best != old;
            }
            if !moved { return r + 1; }
        }
        passes + 1
    }
}

fn solve(b: &Book, members: &[usize], starts: usize, passes: usize, rng: &mut Rng, capped: &mut usize) -> Vec<usize> {
    let m = members.len();
    let mut back = vec![usize::MAX; b.k + 1];
    for (i, &c) in members.iter().enumerate() { back[c] = i; }
    let sub = Book::new(b.ids.iter().map(|&c| back[c]).filter(|&x| x < usize::MAX).collect(), m, b.lang);
    let (mut top, mut tkey) = (f64::NEG_INFINITY, vec![]);
    for _ in 0..starts {
        let mut k0: Vec<usize> = (0..m).map(|_| rng.below(NL)).collect(); k0.push(NL);
        let mut s = State::<true>::new(&sub, k0);
        if s.climb(false, passes, rng) > passes { *capped += 1; }
        let x = sub.score(&s.key);
        if x > top { top = x; tkey = s.key; }
    }
    let mut key = vec![NL; b.k + 1];
    for (i, &c) in members.iter().enumerate() { key[c] = tkey[i]; }
    key
}

unsafe fn ids_of(ids: *const i64, n: usize) -> Vec<usize> { std::slice::from_raw_parts(ids, n).iter().map(|&x| x as usize).collect() }

#[no_mangle] pub unsafe extern "C" fn lang_new(p: *const f64) -> *mut Lang { Box::into_raw(Box::new(Lang::new(std::slice::from_raw_parts(p, NL * NL * NL)))) }

#[no_mangle] pub unsafe extern "C" fn full_score(ids: *const i64, n: usize, k: usize, lang: *const Lang, key: *const i64) -> f64 {
    Book::new(ids_of(ids, n), k, &*lang).score(&ids_of(key, k + 1)) }

// For the proof of the fast count: the 21 choices for part c, each less the choice now in the key.
#[no_mangle] pub unsafe extern "C" fn part_choices(ids: *const i64, n: usize, k: usize, lang: *const Lang, key: *const i64, c: usize, out: *mut f64) {
    let b = Book::new(ids_of(ids, n), k, &*lang); let mut s = State::<false>::new(&b, ids_of(key, k + 1));
    let old = s.key[c]; s.lift(c); let g = s.choices(c); for l in 0..=NL { *out.add(l) = g[l] - g[old]; } }

// One try: solve the first guess alone (best of 'starts'), climb with every part under the full score, then solve the speaking parts
// again (at most twice, only when not further than 'rescue' below all silent). out: key; note: climbs that hit the limit of rounds.
#[no_mangle] pub unsafe extern "C" fn one_try(ids: *const i64, n: usize, k: usize, lang: *const Lang, members: *const i64, m: usize, seed: u64,
        starts: usize, passes: usize, rescue: f64, out: *mut i64, note: *mut i64) -> f64 {
    let b = Book::new(ids_of(ids, n), k, &*lang);
    let mut rng = Rng(seed); let mut capped = 0;
    let floor = b.score(&vec![NL; k + 1]);
    let mut full = |members: &[usize], rng: &mut Rng| { let key = solve(&b, members, starts, passes, rng, &mut capped);
        let mut s = State::<false>::new(&b, key); if s.climb(true, passes, rng) > passes { capped += 1; } let x = b.score(&s.key); (x, s.key) };
    let (mut cur, mut key) = full(&ids_of(members, m), &mut rng);
    for _ in 0..2 {
        let sp: Vec<usize> = (0..k).filter(|&c| key[c] < NL).collect();
        if sp.len() < 5 || cur < floor - rescue { break; }
        let (x, k2) = full(&sp, &mut rng);
        if x > cur + 1e-6 { cur = x; key = k2; } else { break; }
    }
    for i in 0..=k { *out.add(i) = key[i] as i64; }
    *note = capped as i64;
    cur - floor
}

// Climb from a given key (diagnosis: does the true key stay put?).
#[no_mangle] pub unsafe extern "C" fn climb_from(ids: *const i64, n: usize, k: usize, lang: *const Lang, key: *mut i64, passes: usize, seed: u64) -> f64 {
    let b = Book::new(ids_of(ids, n), k, &*lang); let mut s = State::<false>::new(&b, ids_of(key, k + 1));
    s.climb(true, passes, &mut Rng(seed)); for i in 0..=k { *key.add(i) = s.key[i] as i64; } b.score(&s.key) - b.score(&vec![NL; k + 1]) }
