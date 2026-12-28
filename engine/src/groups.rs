//! The search for codes where one letter is written as a group of one to three signs. The way the text is cut into
//! groups and the key are learned together: each letter gets a chance for each group, and the chances are improved
//! step by step (expectation-maximisation over a hidden semi-Markov chain) from many random starts.
//!
//! Two ways to cut are known. Runs: any 1 to 3 signs in a row. Parts: every written word holds one letter (the whole
//! word) or two (a front and a back), and fronts, backs and whole words each have their own table, as in the Naibbe
//! cipher (https://doi.org/10.1080/01611194.2025.2566408).
use crate::anneal::{polish, Found, Problem};
use crate::lm::Model;
use crate::text::{Habit, Word};
use crate::util::Rng;
use std::collections::HashMap;

pub const MAXLEN: usize = 3;
const UP: f64 = 10.0; // each sign is scaled by this so that long lines do not run out of number range
const UPS: [f64; 16] = [1.0, 1e1, 1e2, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9, 1e10, 1e11, 1e12, 1e13, 1e14, 1e15];

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Cut {
    Runs,
    Parts,
}
/// A stretch of text that stands on its own, as words, with how often it occurs.
pub type Chunk = (Vec<Word>, f64);

/// Every way to take a group out of a word: (from, length, name). The name starts with the part it plays
/// (0 any, 1 front, 2 back, 3 whole word), so that the same signs can mean different letters in different parts.
fn cuts(w: &[u8], cut: Cut, mut f: impl FnMut(usize, usize, Vec<u8>)) {
    let n = w.len();
    let mut add = |role: u8, a: usize, b: usize| f(a, b - a, [&[role], &w[a..b]].concat());
    match cut {
        Cut::Runs => (0..n).for_each(|a| (a + 1..=(a + MAXLEN).min(n)).for_each(|b| add(0, a, b))),
        Cut::Parts if n < UPS.len() => {
            add(3, 0, n);
            for i in 1..n {
                add(1, 0, i);
                add(2, i, n);
            }
        }
        Cut::Parts => {}
    }
}

pub struct Dict {
    pub id: HashMap<Vec<u8>, u32>,
    pub groups: Vec<Vec<u8>>,
    pub count: Vec<f64>,
}
impl Dict {
    /// Every group seen at least `min` times (single signs always).
    pub fn learn(chunks: &[Chunk], min: f64, cut: Cut) -> Dict {
        let mut c: HashMap<Vec<u8>, f64> = HashMap::new();
        for (ws, n) in chunks {
            ws.iter().for_each(|w| cuts(w, cut, |_, _, g| *c.entry(g).or_default() += n));
        }
        let mut v: Vec<(Vec<u8>, f64)> = c.into_iter().filter(|x| x.0.len() == 2 || x.1 >= min).collect();
        v.sort_by(|a, b| b.1.partial_cmp(&a.1).unwrap().then(a.0.cmp(&b.0)));
        Dict {
            id: v.iter().enumerate().map(|(i, x)| (x.0.clone(), i as u32)).collect(),
            groups: v.iter().map(|x| x.0.clone()).collect(),
            count: v.iter().map(|x| x.1).collect(),
        }
    }
}

/// The text as a net: for each place, the groups that can start there (length, number).
pub type Net = Vec<Vec<(u8, u32)>>;
pub struct Data {
    pub nets: Vec<(Net, f64)>,
    /// chance of the chunk by habit alone
    pub back: Vec<f64>,
}
/// The net of one chunk. Words that no known groups can build are left out.
pub fn net(ws: &[Word], d: &Dict, cut: Cut) -> Net {
    let mut out: Net = vec![];
    for w in ws {
        let mut n: Net = vec![vec![]; w.len()];
        cuts(w, cut, |a, l, g| {
            if let Some(&i) = d.id.get(&g) {
                n[a].push((l as u8, i));
            }
        });
        let mut can = vec![false; w.len() + 1];
        can[0] = true;
        for a in 0..w.len() {
            if can[a] {
                n[a].iter().for_each(|x| can[a + x.0 as usize] = true);
            }
        }
        if can[w.len()] {
            out.extend(n);
        }
    }
    out
}
impl Data {
    pub fn new(chunks: &[Chunk], d: &Dict, habit: Option<&Habit>, cut: Cut) -> Data {
        let nets = chunks.iter().map(|(w, c)| (net(w, d, cut), *c)).collect();
        let by_habit = |ws: &Vec<Word>| ws.iter().map(|w| habit.map_or(0.0, |h| h.word(w) as f64) + UP.ln() * w.len() as f64).sum::<f64>().exp();
        Data { nets, back: chunks.iter().map(|(w, _)| by_habit(w)).collect() }
    }
}

/// The key as chances: e[g*k+q] = chance of group g for letter q; msg = share of words that belong to the message.
#[derive(Clone)]
pub struct Emit {
    pub k: usize,
    pub e: Vec<f64>,
    pub msg: f64,
}

pub struct Chain {
    k: usize,
    t: Vec<f64>,  // t[a*k+b] = chance of b after a
    tt: Vec<f64>, // the same, turned
    first: Vec<f64>,
    last: Vec<f64>,
}
impl Chain {
    pub fn new(m: &Model) -> Chain {
        let (k, b) = (m.k, m.base);
        let mut t = vec![0.0; k * k];
        let mut tt = vec![0.0; k * k];
        for a in 0..k {
            for c in 0..k {
                t[a * k + c] = m.bi[a * b + c] as f64;
                tt[c * k + a] = t[a * k + c];
            }
        }
        let first = (0..k).map(|c| if m.spaced { m.bi[k * b + c] as f64 } else { m.freq[c] }).collect();
        let last = (0..k).map(|a| if m.spaced { m.bi[a * b + k] as f64 } else { 1.0 }).collect();
        Chain { k, t, tt, first, last }
    }
}

pub fn start(d: &Dict, k: usize, rng: &mut Rng) -> Emit {
    let g = d.groups.len();
    let mut e = vec![0.0; g * k];
    // three kinds of start: leaning to short groups, to long groups, or to neither
    let lean = [0.3, 1.0, 3.0][rng.below(3) as usize];
    for i in 0..g {
        let c = d.count[i] * f64::powi(lean, d.groups[i].len() as i32 - 2);
        for q in 0..k {
            e[i * k + q] = c * (0.05 + rng.unit().powi(4));
        }
    }
    let mut em = Emit { k, e, msg: 0.8 };
    normal(&mut em, 0.0);
    em
}

fn normal(em: &mut Emit, eps: f64) {
    let k = em.k;
    let mut t = vec![1e-300; k];
    for r in em.e.chunks_mut(k) {
        for q in 0..k {
            r[q] += eps;
            t[q] += r[q];
        }
    }
    for r in em.e.chunks_mut(k) {
        for q in 0..k {
            r[q] /= t[q];
        }
    }
}

/// One improvement step. Returns the total log chance before the step.
pub fn step(d: &Data, c: &Chain, em: &mut Emit, filler: bool, eps: f64) -> f64 {
    let k = c.k;
    let mut acc = vec![0.0; em.e.len()];
    let (mut at, mut al, mut be) = (vec![], vec![], vec![]);
    let mut inn = vec![0.0; k];
    let mut ll = 0.0;
    let (mut msg, mut all) = (1.0, 1.25);
    for (x, (net, cnt)) in d.nets.iter().enumerate() {
        let n = net.len();
        if n == 0 {
            continue;
        }
        for v in [&mut at, &mut al, &mut be] {
            v.clear();
            v.resize((n + 1) * k, 0.0);
        }
        at[..k].copy_from_slice(&c.first);
        for i in 0..n {
            if i > 0 {
                let (a, o) = (&al[i * k..(i + 1) * k], &mut at[i * k..(i + 1) * k]);
                spread(a, &c.t, o);
            }
            for &(l, id) in &net[i] {
                let l = l as usize;
                let e = &em.e[id as usize * k..][..k];
                let (a, o) = (&at[i * k..(i + 1) * k], &mut al[(i + l) * k..(i + l + 1) * k]);
                for q in 0..k {
                    o[q] += a[q] * e[q] * UPS[l];
                }
            }
        }
        let z: f64 = (0..k).map(|q| al[n * k + q] * c.last[q]).sum();
        let mut share = 1.0;
        if filler {
            let m = em.msg * z;
            let b = (1.0 - em.msg) * d.back[x];
            share = m / (m + b).max(1e-300);
            ll += cnt * (m + b).max(1e-300).ln();
            msg += cnt * share;
            all += cnt;
        } else {
            ll += cnt * z.max(1e-300).ln();
        }
        ll -= cnt * n as f64 * UP.ln();
        if z <= 1e-290 {
            continue;
        }
        let f = cnt * share / z;
        be[n * k..].copy_from_slice(&c.last);
        for i in (0..n).rev() {
            inn.fill(0.0);
            for &(l, id) in &net[i] {
                let (l, r) = (l as usize, id as usize * k);
                let e = &em.e[r..r + k];
                let b = &be[(i + l) * k..(i + l + 1) * k];
                let a = &at[i * k..(i + 1) * k];
                let o = &mut acc[r..r + k];
                for q in 0..k {
                    let v = e[q] * b[q] * UPS[l];
                    inn[q] += v;
                    o[q] += a[q] * v * f;
                }
            }
            if i > 0 {
                spread(&inn, &c.tt, &mut be[i * k..(i + 1) * k]);
            }
        }
    }
    em.e = acc;
    em.msg = f64::clamp(msg / all, 0.05, 0.99);
    normal(em, eps);
    ll
}

#[inline(always)]
fn spread(a: &[f64], t: &[f64], o: &mut [f64]) {
    let k = a.len();
    for q in 0..k {
        let v = a[q];
        if v > 0.0 {
            let t = &t[q * k..(q + 1) * k];
            for r in 0..k {
                o[r] += v * t[r];
            }
        }
    }
}

/// Best cut and letters of one chunk: (place, group, letter).
pub fn best_path(net: &Net, c: &Chain, em: &Emit) -> Option<Vec<(usize, u32, u8)>> {
    let (k, n) = (c.k, net.len());
    let mut v = vec![0.0f64; (n + 1) * k];
    let mut from = vec![(0u8, 0u8, 0u32); (n + 1) * k];
    for i in 0..n {
        for q in 0..k {
            let (mut b, mut a) = (0.0, 0u8);
            if i == 0 {
                b = c.first[q];
            } else {
                for r in 0..k {
                    let x = v[i * k + r] * c.t[r * k + q];
                    if x > b {
                        b = x;
                        a = r as u8;
                    }
                }
            }
            if b == 0.0 {
                continue;
            }
            for &(l, id) in &net[i] {
                let x = b * em.e[id as usize * k + q] * UPS[l as usize];
                let o = (i + l as usize) * k + q;
                if x > v[o] {
                    v[o] = x;
                    from[o] = (l, a, id);
                }
            }
        }
    }
    let end = |a: usize| v[n * k + a] * c.last[a];
    let mut q = (0..k).max_by(|&a, &b| end(a).partial_cmp(&end(b)).unwrap())?;
    if v[n * k + q] <= 0.0 {
        return None;
    }
    let (mut i, mut out) = (n, vec![]);
    while i > 0 {
        let (l, a, id) = from[i * k + q];
        i -= l as usize;
        out.push((i, id, q as u8));
        q = a as usize;
    }
    out.reverse();
    Some(out)
}

/// Second stage: take the cut as settled, treat the groups as signs, improve the key with longer letter runs, and
/// give the result back to the first stage as a new start.
pub fn refine(d: &Data, c: &Chain, em: &mut Emit, m: &Model) -> Option<i32> {
    let k = c.k;
    let mut n: HashMap<u32, Vec<f64>> = HashMap::new();
    let mut paths = vec![];
    for (net, cnt) in &d.nets {
        let p = best_path(net, c, em).unwrap_or_default();
        for &(_, id, q) in &p {
            n.entry(id).or_insert_with(|| vec![0.0; k])[q as usize] += cnt;
        }
        paths.push(p);
    }
    let mut order: Vec<(u32, f64)> = n.iter().map(|(g, v)| (*g, v.iter().sum())).collect();
    order.sort_by(|a, b| b.1.partial_cmp(&a.1).unwrap().then(a.0.cmp(&b.0)));
    order.truncate(200);
    let id: HashMap<u32, u8> = order.iter().enumerate().map(|(i, x)| (x.0, i as u8)).collect();
    let s = order.len();
    let mut seqs = vec![];
    for (x, p) in paths.iter().enumerate() {
        let Some(mut q) = p.iter().map(|y| id.get(&y.1).copied()).collect::<Option<Vec<u8>>>() else { continue };
        if m.spaced {
            q.insert(0, s as u8);
            q.push(s as u8);
        }
        for _ in 0..d.nets[x].1.round() as usize {
            seqs.push(q.clone());
        }
    }
    let p = Problem::new(&seqs, s, m, false, vec![], 0.01, 0.001);
    let top = |v: &Vec<f64>| (0..k).max_by(|&a, &b| v[a].partial_cmp(&v[b]).unwrap()).unwrap() as u8;
    let mut key: Vec<u8> = order.iter().map(|x| top(&n[&x.0])).collect();
    key.push(k as u8);
    let mut f = Found { score: p.score(&m.table, &key), key };
    polish(&p, &m.table, &mut f);
    for v in em.e.iter_mut() {
        *v *= 0.02;
    }
    for (i, x) in order.iter().enumerate() {
        em.e[x.0 as usize * k + f.key[i] as usize] += x.1;
    }
    normal(em, 1e-6);
    Some(f.score)
}

/// The tables a book's words are built from: fronts, backs, whole words, and leads. A lead is one or two signs put
/// before a word that carry no letter (a known habit of the manuscript: the same word with and without a first sign).
/// The name of an entry starts with its part: 1 front, 2 back, 3 whole word, 4 lead. No lead is an entry too.
pub struct Tables {
    chance: HashMap<Vec<u8>, f64>,
    two: f64, // share of words with two parts
}
const NOTHING: usize = usize::MAX;
/// Every way to take a word apart: lead length, and front length (0 for a whole word).
fn ways(w: &[u8]) -> impl Iterator<Item = (usize, usize)> + '_ {
    (0..3.min(w.len())).flat_map(|l| (0..w.len() - l).map(move |f| (l, f)))
}
fn entry(role: u8, x: &[u8]) -> Vec<u8> {
    [&[role], x].concat()
}

impl Tables {
    /// Learn the tables without any language: the smallest ones that still build the book. Every entry must pay for
    /// itself: it stays only if the text would cost more to write down without it.
    pub fn learn(words: &HashMap<Word, f64>) -> Tables {
        // counted as if the text had at most 4,000 words: in a long text the pull between neighbouring letters would
        // otherwise pay for thousands of needless whole words
        let all: f64 = words.values().sum();
        let total = all.min(4000.0);
        let mut ws: Vec<(&Word, f64)> = words.iter().map(|(w, c)| (w, *c * total / all)).filter(|x| x.0.len() < UPS.len()).collect();
        ws.sort_by(|a, b| a.0.cmp(b.0));
        let mut id: HashMap<Vec<u8>, usize> = HashMap::new();
        let mut get = |g: Vec<u8>| {
            let n = id.len();
            *id.entry(g).or_insert(n)
        };
        let none = get(entry(4, &[]));
        let mut one_word = |w: &Word| -> Vec<[usize; 3]> {
            ways(w)
                .map(|(l, f)| {
                    let (lead, r) = w.split_at(l);
                    let (a, b) = if f == 0 { (get(entry(3, r)), NOTHING) } else { (get(entry(1, &r[..f])), get(entry(2, &r[f..]))) };
                    [get(entry(4, lead)), a, b]
                })
                .collect()
        };
        let net: Vec<Vec<[usize; 3]>> = ws.iter().map(|x| one_word(x.0)).collect();
        let n = id.len();
        let (mut price, mut roles) = (vec![0.0; n], vec![0u8; n]);
        for (g, &i) in &id {
            price[i] = total.ln() + 2.5 * (g.len() - 1) as f64;
            roles[i] = g[0];
        }
        price[none] = 0.0;
        let norm = |p: &mut Vec<f64>| {
            let mut t = [1e-9; 5];
            p.iter().zip(&roles).for_each(|(x, r)| t[*r as usize] += x);
            p.iter_mut().zip(&roles).for_each(|(x, r)| *x /= t[*r as usize]);
        };
        // start: every way of taking a word apart is as good as another, but a lead is less likely than none
        let mut p = vec![0.0f64; n];
        for (net, (_, c)) in net.iter().zip(&ws) {
            for x in net {
                let share = c / net.len() as f64;
                p[x[1]] += share;
                if x[2] != NOTHING {
                    p[x[2]] += share;
                }
                p[x[0]] += if x[0] == none { 5.0 * share } else { share };
            }
        }
        norm(&mut p);
        let mut two = 0.6;
        let chance = |p: &[f64], two: f64, x: &[usize; 3]| p[x[0]] * p[x[1]] * if x[2] == NOTHING { 1.0 - two } else { two * p[x[2]] };
        // a word that no entries build is still possible, at a high price
        let odd = |w: &Word| (-(12.0 + 3.0 * w.len() as f64)).exp();
        // whole words are weeded first, while every front and back is still there to stand in for them
        const WHOLE_FIRST: usize = 20;
        for round in 0..80 {
            for _ in 0..3 {
                let mut c1 = vec![0.0; n];
                let (mut t2, mut t1) = (1.0, 1.0);
                for (net, (w, c)) in net.iter().zip(&ws) {
                    let z: f64 = net.iter().map(|x| chance(&p, two, x)).sum::<f64>() + odd(w);
                    for x in net {
                        let v = c * chance(&p, two, x) / z;
                        x.iter().filter(|e| **e != NOTHING).for_each(|&e| c1[e] += v);
                        *(if x[2] == NOTHING { &mut t1 } else { &mut t2 }) += v;
                    }
                }
                c1[none] += 1.0;
                p = c1;
                norm(&mut p);
                two = t2 / (t1 + t2);
            }
            // what would be lost without each entry
            let mut loss = vec![0.0; n];
            for (net, (w, c)) in net.iter().zip(&ws) {
                let z: f64 = net.iter().map(|x| chance(&p, two, x)).sum::<f64>() + odd(w);
                for x in net {
                    let v = chance(&p, two, x);
                    if v > 0.0 {
                        let l = c * (z.ln() - (z - v).max(odd(w)).ln());
                        x.iter().filter(|e| **e != NOTHING).for_each(|&e| loss[e] += l);
                    }
                }
            }
            let mut poor: Vec<(f64, usize)> = (0..n)
                .filter(|&i| p[i] > 0.0 && loss[i] < price[i] && (round >= WHOLE_FIRST || roles[i] == 3))
                .map(|i| (loss[i] - price[i], i))
                .collect();
            if poor.is_empty() {
                if round >= WHOLE_FIRST {
                    break;
                }
                continue;
            }
            poor.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap());
            // a few at a time, because entries stand in for one another
            let kill = if round > 70 { poor.len() } else { (poor.len() / 4).max(1) };
            poor[..kill].iter().for_each(|x| p[x.1] = 0.0);
            norm(&mut p);
        }
        // Weeding one entry at a time gets stuck: a lead's stand-ins (each front once more, with the lead on it) are
        // cheap one by one and dear together. So try whole swaps: bring one entry in, drop all it makes needless, and
        // keep the swap if the book and its tables together cost less.
        let learn = |p: &mut Vec<f64>, two: &mut f64, rounds: usize| {
            for _ in 0..rounds {
                let mut c1 = vec![0.0; n];
                let (mut t2, mut t1) = (1.0, 1.0);
                for (net, (w, c)) in net.iter().zip(&ws) {
                    let z: f64 = net.iter().map(|x| chance(p, *two, x)).sum::<f64>() + odd(w);
                    for x in net {
                        let v = c * chance(p, *two, x) / z;
                        x.iter().filter(|e| **e != NOTHING).for_each(|&e| c1[e] += v);
                        *(if x[2] == NOTHING { &mut t1 } else { &mut t2 }) += v;
                    }
                }
                c1[none] += 1.0;
                *p = c1;
                norm(p);
                *two = t2 / (t1 + t2);
            }
        };
        let cost = |p: &[f64], two: f64| -> f64 {
            let text: f64 = net.iter().zip(&ws).map(|(net, (w, c))| -c * (net.iter().map(|x| chance(p, two, x)).sum::<f64>() + odd(w)).ln()).sum();
            text + (0..n).filter(|&i| p[i] > 0.0).map(|i| price[i]).sum::<f64>()
        };
        let mut names: Vec<(&Vec<u8>, usize)> = id.iter().map(|(g, &i)| (g, i)).collect();
        names.sort();
        let mut best = cost(&p, two);
        for _ in 0..200 {
            // (saving hoped for, what comes in, what goes out)
            let mut tries: Vec<(f64, Vec<usize>, Vec<usize>)> = vec![];
            for &(g, i) in &names {
                let (role, x) = (g[0], &g[1..]);
                if p[i] > 0.0 || role == 3 {
                    continue;
                }
                let (mut add, mut out) = (vec![i], vec![]);
                for &(h, j) in names.iter().filter(|x| p[x.1] > 0.0) {
                    let y = &h[1..];
                    match role {
                        1 if h[0] == 3 && y.len() > x.len() && y.starts_with(x) => {
                            if id.get(&entry(2, &y[x.len()..])).is_some_and(|&b| p[b] > 0.0) {
                                out.push(j);
                            }
                        }
                        2 if h[0] == 3 && y.len() > x.len() && y.ends_with(x) => {
                            if id.get(&entry(1, &y[..y.len() - x.len()])).is_some_and(|&b| p[b] > 0.0) {
                                out.push(j);
                            }
                        }
                        4 if (h[0] == 1 || h[0] == 3) && y.len() > x.len() && y.starts_with(x) => {
                            if let Some(&b) = id.get(&entry(h[0], &y[x.len()..])) {
                                out.push(j);
                                if p[b] == 0.0 {
                                    add.push(b);
                                }
                            }
                        }
                        _ => {}
                    }
                }
                let hope = out.iter().map(|&j| price[j]).sum::<f64>() - add.iter().map(|&j| price[j]).sum::<f64>();
                if hope > 0.0 {
                    tries.push((hope, add, out));
                }
            }
            tries.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap().then(a.1.cmp(&b.1)));
            let better = tries.into_iter().take(40).find_map(|(_, add, out)| {
                let (mut q, mut t) = (p.clone(), two);
                out.iter().for_each(|&j| q[j] = 0.0);
                add.iter().for_each(|&j| q[j] = 0.05);
                norm(&mut q);
                learn(&mut q, &mut t, 6);
                let c = cost(&q, t);
                (c < best - 1.0).then_some((c, q, t))
            });
            let Some((c, q, t)) = better else { break };
            (best, p, two) = (c, q, t);
        }
        Tables { chance: id.into_iter().filter(|x| p[x.1] > 0.0).map(|(g, i)| (g, p[i])).collect(), two }
    }

    /// The likeliest way to take a word apart: (lead length, front length or 0, chance of the lead).
    pub fn cut(&self, w: &[u8]) -> Option<(usize, usize, f64)> {
        let at = |role: u8, x: &[u8]| self.chance.get(&entry(role, x)).copied().unwrap_or(0.0);
        let mut best = (0.0, None);
        for (l, f) in ways(w) {
            let (lead, r) = w.split_at(l);
            let t = at(4, lead);
            let v = t * if f == 0 { (1.0 - self.two) * at(3, r) } else { self.two * at(1, &r[..f]) * at(2, &r[f..]) };
            if v > best.0 {
                best = (v, Some((l, f, t)));
            }
        }
        best.1
    }
}

/// A key as chances, from one letter for each group.
pub fn from_key(d: &Dict, k: usize, key: &HashMap<Vec<u8>, u8>, count: &HashMap<Vec<u8>, f64>) -> Emit {
    let mut em = Emit { k, e: vec![1e-3; d.groups.len() * k], msg: 0.9 };
    for (g, &q) in key {
        if let Some(&i) = d.id.get(g) {
            em.e[i as usize * k + q as usize] += count[g];
        }
    }
    normal(&mut em, 0.0);
    em
}
