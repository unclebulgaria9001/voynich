//! The key search for one sign = one piece of plain text (a letter, a syllable, a letter pair): many restarts,
//! small changes, slow cooling. Whole-number sums only, so that the graphics card can walk the very same path.
use crate::lm::Model;
use crate::util::{par_map, Rng};
use std::collections::HashMap;

pub const LN: usize = 1024;
pub const STEPS: usize = 256;

/// The text in the form the search needs: each different run of signs once, with how often it stands there.
pub struct Problem {
    pub s: usize, // signs; number s is the space
    pub k: usize, // plain pieces; number k is the space
    pub base: usize,
    pub order: usize,
    pub one_to_one: bool,
    pub n: usize,           // signs in the text
    pub runs: Vec<[u8; 8]>, // the first `order` bytes are signs
    pub count: Vec<u32>,
    pub start: Vec<u32>, // run lists by sign: list[start[s]..start[s+1]]
    pub list: Vec<u32>,
    pub signs: Vec<u32>,  // how often each sign stands in the text
    pub nlogn: Vec<i32>,  // n ln n in thousandths
    pub propose: Vec<u8>, // 1024 plain pieces, common ones more often
    pub lntab: Vec<i32>,  // 1024 * ln(u)
    pub temps: Vec<i32>,
    pub movable: Vec<u8>,
    pub fixed: Vec<Option<u8>>,
}

impl Problem {
    /// `seqs`: runs of sign numbers (s = space). `fixed`: signs whose meaning is given beforehand (pins).
    /// The heat falls from t0 to t1, both as nats per sign of text.
    pub fn new(seqs: &[Vec<u8>], s: usize, m: &Model, one_to_one: bool, mut fixed: Vec<Option<u8>>, t0: f64, t1: f64) -> Problem {
        assert!(!one_to_one || s <= m.k, "more signs than letters");
        fixed.resize(s, None);
        let mut h: HashMap<[u8; 8], u32> = HashMap::new();
        let mut signs = vec![0u32; s + 1];
        for q in seqs {
            for &x in q {
                signs[x as usize] += 1;
            }
            for w in q.windows(m.order) {
                let mut a = [0u8; 8];
                a[..m.order].copy_from_slice(w);
                *h.entry(a).or_default() += 1;
            }
        }
        signs.truncate(s);
        let mut v: Vec<([u8; 8], u32)> = h.into_iter().collect();
        v.sort();
        let runs: Vec<[u8; 8]> = v.iter().map(|x| x.0).collect();
        let mut lists = vec![vec![]; s];
        for (i, r) in runs.iter().enumerate() {
            for (j, &x) in r[..m.order].iter().enumerate() {
                if (x as usize) < s && !r[..j].contains(&x) {
                    lists[x as usize].push(i as u32);
                }
            }
        }
        let mut start = vec![0u32];
        let mut list = vec![];
        for l in lists {
            list.extend(l);
            start.push(list.len() as u32);
        }
        let n: usize = signs.iter().map(|x| *x as usize).sum();
        let nlogn = (0..=n).map(|x| if x < 2 { 0 } else { (x as f64 * (x as f64).ln() * 1000.0).round() as i32 }).collect();
        let w: Vec<f64> = m.freq.iter().map(|f| f.powf(0.6)).collect();
        let t: f64 = w.iter().sum();
        let mut propose = vec![];
        let mut acc = 0.0;
        for (i, x) in w.iter().enumerate() {
            acc += x / t;
            while propose.len() < 1024 && (propose.len() as f64 + 0.5) / 1024.0 < acc {
                propose.push(i as u8);
            }
        }
        propose.resize(1024, 0);
        let sc = n as f64 * 1000.0;
        let temps = (0..STEPS).map(|i| (sc * t0 * (t1 / t0).powf(i as f64 / (STEPS - 1) as f64)).round().max(1.0) as i32).collect();
        Problem {
            s,
            k: m.k,
            base: m.base,
            order: m.order,
            one_to_one,
            n,
            runs,
            count: v.iter().map(|x| x.1).collect(),
            start,
            list,
            signs,
            nlogn,
            propose,
            lntab: (0..LN).map(|i| (((i as f64 + 0.5) / LN as f64).ln() * 1024.0).round() as i32).collect(),
            temps,
            movable: (0..s).filter(|&i| fixed[i].is_none()).map(|i| i as u8).collect(),
            fixed,
        }
    }

    /// Full score: log chance of the reading plus the log chance of picking those signs for those letters.
    pub fn score(&self, table: &[i16], key: &[u8]) -> i32 {
        let mut t = 0i64;
        for (r, c) in self.runs.iter().zip(&self.count) {
            let h = r[..self.order].iter().fold(0usize, |a, &x| a * self.base + key[x as usize] as usize);
            t += table[h] as i64 * *c as i64;
        }
        let mut held = vec![0u32; self.k];
        for i in 0..self.s {
            held[key[i] as usize] += self.signs[i];
            t += self.nlogn[self.signs[i] as usize] as i64;
        }
        for l in held {
            t -= self.nlogn[l as usize] as i64;
        }
        t as i32
    }

    /// A starting key drawn at random (one to one: a random deal of letters).
    pub fn start_key(&self, rng: &mut Rng) -> Vec<u8> {
        let mut key = vec![0u8; self.s + 1];
        key[self.s] = self.k as u8;
        let used: Vec<u8> = self.fixed.iter().flatten().copied().collect();
        let mut free: Vec<u8> = (0..self.k as u8).filter(|x| !used.contains(x)).collect();
        if self.one_to_one {
            rng.shuffle(&mut free);
        }
        let mut f = free.into_iter();
        for i in 0..self.s {
            key[i] = match self.fixed[i] {
                Some(x) => x,
                None if self.one_to_one => f.next().unwrap(),
                None => self.propose[(rng.next() >> 22) as usize],
            };
        }
        key
    }
}

#[derive(Clone, PartialEq, Debug)]
pub struct Found {
    pub score: i32,
    pub key: Vec<u8>,
}

/// Something else a key may earn points for, besides reading as language (see names.rs), in thousandths of a nat.
pub trait Extra {
    fn reset(&mut self, key: &[u8]) -> i32;
    /// A sign gets a new letter; gives the change in points. Undone by changing back.
    fn change(&mut self, sign: usize, old: u8, new: u8) -> i32;
}
pub struct Nothing;
impl Extra for Nothing {
    #[inline(always)]
    fn reset(&mut self, _: &[u8]) -> i32 {
        0
    }
    #[inline(always)]
    fn change(&mut self, _: usize, _: u8, _: u8) -> i32 {
        0
    }
}

/// One restart. `iters` keys are tried; the best one seen is returned.
pub fn chain(p: &Problem, table: &[i16], seed: u64, iters: u32) -> Found {
    chain_with(p, table, seed, iters, &mut Nothing)
}
pub fn chain_with<X: Extra>(p: &Problem, table: &[i16], seed: u64, iters: u32, x: &mut X) -> Found {
    match p.order {
        2 => chain_n::<2, X>(p, table, seed, iters, x),
        3 => chain_n::<3, X>(p, table, seed, iters, x),
        4 => chain_n::<4, X>(p, table, seed, iters, x),
        5 => chain_n::<5, X>(p, table, seed, iters, x),
        _ => panic!("letter runs must be 2 to 5 long"),
    }
}

#[inline(always)]
fn index<const N: usize>(r: &[u8; 8], key: &[u8; 256], base: u32) -> usize {
    let mut h = 0u32;
    for i in 0..N {
        h = h * base + key[r[i] as usize] as u32;
    }
    h as usize
}

const NONE: usize = 255;

fn chain_n<const N: usize, X: Extra>(p: &Problem, table: &[i16], seed: u64, iters: u32, extra: &mut X) -> Found {
    let mut rng = Rng::new(seed);
    let k0 = p.start_key(&mut rng);
    let mut key = [0u8; 256];
    key[..=p.s].copy_from_slice(&k0);
    let mut owner = [NONE as u8; 256];
    let mut held = [0u32; 256];
    for i in 0..p.s {
        owner[key[i] as usize] = i as u8;
        held[key[i] as usize] += p.signs[i];
    }
    let base = p.base as u32;
    let mut val: Vec<i16> = p.runs.iter().map(|r| table[index::<N>(r, &key, base)]).collect();
    let mut cur = p.score(table, &k0) + extra.reset(&k0);
    let mut best = Found { score: cur, key: k0 };
    let nm = p.movable.len() as u32;
    if nm == 0 {
        return best;
    }
    for it in 0..iters {
        let a = p.movable[rng.below(nm) as usize] as usize;
        let r = rng.next();
        let u = rng.next() >> 22;
        let ka = key[a];
        let (kb, b);
        if p.one_to_one {
            kb = ((r as u64 * p.k as u64) >> 32) as u8;
            b = owner[kb as usize] as usize;
            if kb == ka || (b == NONE && p.fixed.iter().any(|f| *f == Some(kb))) || (b != NONE && p.fixed[b].is_some()) {
                continue;
            }
        } else if r & 7 < 2 {
            b = p.movable[(((r >> 3) as u64 * nm as u64) >> 29) as usize] as usize;
            kb = key[b];
            if kb == ka {
                continue;
            }
        } else {
            b = NONE;
            kb = p.propose[(r >> 22) as usize];
            if kb == ka {
                continue;
            }
        }
        key[a] = kb;
        if b != NONE {
            key[b] = ka;
        }
        let mut d = 0i32;
        let la = &p.list[p.start[a] as usize..p.start[a + 1] as usize];
        let lb: &[u32] = if b != NONE { &p.list[p.start[b] as usize..p.start[b + 1] as usize] } else { &[] };
        for &w in la {
            let w = w as usize;
            d += (table[index::<N>(&p.runs[w], &key, base)] as i32 - val[w] as i32) * p.count[w] as i32;
        }
        for &w in lb {
            let w = w as usize;
            if !p.runs[w][..N].contains(&(a as u8)) {
                d += (table[index::<N>(&p.runs[w], &key, base)] as i32 - val[w] as i32) * p.count[w] as i32;
            }
        }
        let ca = p.signs[a];
        let cb = if b != NONE { p.signs[b] } else { 0 };
        let (ha, hb) = (held[ka as usize], held[kb as usize]);
        let (na, nb) = (ha + cb - ca, hb + ca - cb);
        if !p.one_to_one {
            d += p.nlogn[ha as usize] + p.nlogn[hb as usize] - p.nlogn[na as usize] - p.nlogn[nb as usize];
        }
        d += extra.change(a, ka, kb);
        if b != NONE {
            d += extra.change(b, kb, ka);
        }
        let t = p.temps[(it as u64 * STEPS as u64 / iters as u64) as usize];
        if d >= 0 || d as i64 >= (t as i64 * p.lntab[u as usize] as i64) >> 10 {
            cur += d;
            held[ka as usize] = na;
            held[kb as usize] = nb;
            if p.one_to_one {
                owner[kb as usize] = a as u8;
                owner[ka as usize] = b as u8;
            }
            for &w in la.iter().chain(lb) {
                let w = w as usize;
                val[w] = table[index::<N>(&p.runs[w], &key, base)];
            }
            if cur > best.score {
                best.score = cur;
                best.key.copy_from_slice(&key[..=p.s]);
            }
        } else {
            key[a] = ka;
            extra.change(a, kb, ka);
            if b != NONE {
                key[b] = kb;
                extra.change(b, ka, kb);
            }
        }
    }
    best
}

/// Try every single change (one to one: every swap) until none helps. Only the runs a change touches are recounted.
pub fn polish(p: &Problem, table: &[i16], f: &mut Found) {
    let mut held = vec![0u32; p.k];
    for i in 0..p.s {
        held[f.key[i] as usize] += p.signs[i];
    }
    let part = |key: &[u8], a: usize, skip: usize| -> i64 {
        let l = &p.list[p.start[a] as usize..p.start[a + 1] as usize];
        l.iter()
            .map(|&w| {
                let r = &p.runs[w as usize][..p.order];
                if skip < p.s && r.contains(&(skip as u8)) {
                    return 0;
                }
                let h = r.iter().fold(0usize, |h, &x| h * p.base + key[x as usize] as usize);
                table[h] as i64 * p.count[w as usize] as i64
            })
            .sum()
    };
    let nl = |n: u32| p.nlogn[n as usize] as i64;
    loop {
        let before = f.score;
        for &a in &p.movable {
            let a = a as usize;
            for l in 0..p.k as u8 {
                let old = f.key[a];
                if l == old {
                    continue;
                }
                let b = if p.one_to_one { f.key[..p.s].iter().position(|&x| x == l) } else { None };
                if b.is_some_and(|b| p.fixed[b].is_some()) || (b.is_none() && p.one_to_one && p.fixed.contains(&Some(l))) {
                    continue;
                }
                let both = |key: &[u8]| part(key, a, NONE) + b.map_or(0, |b| part(key, b, a));
                let was = both(&f.key);
                f.key[a] = l;
                if let Some(b) = b {
                    f.key[b] = old;
                }
                let mut d = both(&f.key) - was;
                let c = p.signs[a];
                if !p.one_to_one {
                    let (x, y) = (held[old as usize], held[l as usize]);
                    d += nl(x) + nl(y) - nl(x - c) - nl(y + c);
                }
                if d > 0 {
                    f.score += d as i32;
                    if !p.one_to_one {
                        held[old as usize] -= c;
                        held[l as usize] += c;
                    }
                } else {
                    f.key[a] = old;
                    if let Some(b) = b {
                        f.key[b] = l;
                    }
                }
            }
        }
        if f.score == before {
            break;
        }
    }
}

/// All restarts on the processor. The answers come back in restart order.
pub fn run_cpu(p: &Problem, table: &[i16], seed: u64, restarts: usize, iters: u32, threads: usize) -> Vec<Found> {
    par_map(restarts, threads, |r| chain(p, table, seed.wrapping_add(r as u64), iters))
}
