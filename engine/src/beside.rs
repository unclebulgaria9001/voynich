//! "Key beside the text": passages that each have a short word written beside them. Does a passage read better when
//! its own side word is used as the key than when the side word of another passage is used?
//!
//! One table from signs to letters is shared by all passages and is searched. It is found on every other passage and
//! then locked; the passages in between are scored. The bell is the same search, with the same number of tries, on
//! side words dealt to other passages. The text itself stays the same, so only the link with the side word can win.
use crate::lm::Model;
use crate::util::{par_map, Rng};
use std::time::Instant;

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Way {
    /// the word is repeated under the text; each letter is moved on by the next letter of the word
    Repeat,
    /// the word's letters start the alphabet of its passage, the other letters follow in order
    Start,
    /// the word's first sign picks one of a few tables
    Pick,
}
pub const WAYS: [(&str, Way); 3] = [("repeating-word", Way::Repeat), ("alphabet-start", Way::Start), ("table-pick", Way::Pick)];
const TABLES: usize = 3;

#[derive(Clone)]
pub struct Passage {
    pub words: Vec<Vec<u8>>,
    pub side: Vec<u8>,
}

/// Lines of `text <tab> side word or words`. Returns the passages and what each sign number looks like.
pub fn parse(t: &str) -> (Vec<Passage>, Vec<char>) {
    let mut signs: Vec<char> = t.chars().filter(|c| !c.is_whitespace()).collect();
    signs.sort();
    signs.dedup();
    let code = |w: &str| -> Vec<u8> { w.chars().filter(|c| !c.is_whitespace()).map(|c| signs.binary_search(&c).unwrap() as u8).collect() };
    let rows = t.lines().filter_map(|l| l.split_once('\t'));
    (rows.map(|(a, b)| Passage { words: a.split_whitespace().map(code).collect(), side: code(b) }).filter(|p| !p.side.is_empty()).collect(), signs)
}

/// The searched key: `TABLES` tables in one list (only the first is used unless a table is picked), then the pick of
/// each sign. A table gives every sign its own letter as long as there are letters enough.
struct Shape {
    way: Way,
    signs: usize,
    slots: usize,
    letters: usize,
}
impl Shape {
    fn start(&self, r: &mut Rng) -> Vec<u8> {
        let n = if self.way == Way::Pick { TABLES } else { 1 };
        let mut key = vec![];
        for _ in 0..n {
            let mut t: Vec<u8> = (0..self.slots as u8).collect();
            r.shuffle(&mut t);
            key.extend(t);
        }
        if n > 1 {
            key.extend((0..self.signs).map(|_| r.below(TABLES as u32) as u8));
        }
        key
    }
    /// Letters of a passage, by their place in the alphabet, word by word.
    fn read(&self, key: &[u8], p: &Passage, mut put: impl FnMut(Option<u8>)) {
        let a = self.letters;
        let at = |table: usize, s: u8| key[table * self.slots + s as usize] as usize % a;
        let mut place = [0u8; 64];
        let mut table = 0;
        match self.way {
            Way::Start => {
                let (mut used, mut n) = (0u64, 0);
                for l in p.side.iter().map(|&s| at(0, s)).chain(0..a) {
                    if used >> l & 1 == 0 {
                        used |= 1 << l;
                        place[l] = n;
                        n += 1;
                    }
                }
            }
            Way::Pick => table = key[TABLES * self.slots + p.side[0] as usize] as usize,
            Way::Repeat => {}
        }
        let mut i = 0;
        put(None);
        for w in &p.words {
            for &s in w {
                let l = at(table, s);
                put(Some(match self.way {
                    Way::Repeat => ((l + a - at(0, p.side[i % p.side.len()])) % a) as u8,
                    Way::Start => place[l],
                    Way::Pick => l as u8,
                }));
                i += 1;
            }
            put(None);
        }
    }
    /// (sum of log chances in thousandths, number of symbols)
    fn score(&self, key: &[u8], ps: &[&Passage], m: &Model, piece: &[usize]) -> (i64, usize) {
        let keep = m.base.pow(m.order as u32 - 1);
        let (mut sum, mut n) = (0i64, 0);
        for p in ps {
            let (mut h, mut seen) = (0usize, 0);
            self.read(key, p, |l| {
                h = h % keep * m.base + l.map_or(m.k, |l| piece[l as usize]);
                seen += 1;
                if seen >= m.order {
                    sum += m.table[h] as i64;
                    n += 1;
                }
            });
        }
        (sum, n)
    }
    fn search(&self, ps: &[&Passage], m: &Model, piece: &[usize], seed: u64, iters: u32, heat: (f64, f64)) -> (i64, Vec<u8>) {
        let mut r = Rng::new(seed);
        let mut key = self.start(&mut r);
        let (mut cur, n) = self.score(&key, ps, m, piece);
        let mut best = (cur, key.clone());
        let tables = if self.way == Way::Pick { TABLES } else { 1 };
        for it in 0..iters {
            let t = 1000.0 * n as f64 * heat.0 * (heat.1 / heat.0).powf(it as f64 / iters as f64);
            let old;
            let (i, j);
            if tables > 1 && r.below(16) == 0 {
                i = tables * self.slots + r.below(self.signs as u32) as usize;
                j = i;
                old = key[i];
                key[i] = r.below(TABLES as u32) as u8;
            } else {
                let b = r.below(tables as u32) as usize * self.slots;
                i = b + r.below(self.slots as u32) as usize;
                j = b + r.below(self.slots as u32) as usize;
                old = key[i];
                key.swap(i, j);
            }
            let new = self.score(&key, ps, m, piece).0;
            if new >= cur || r.unit() < ((new - cur) as f64 / t).exp() {
                cur = new;
                if cur > best.0 {
                    best = (cur, key.clone());
                }
            } else if i == j {
                key[i] = old;
            } else {
                key.swap(i, j);
            }
        }
        best
    }
}

/// Side words dealt to other passages: one ring, so no passage keeps its own, nor (where that can be helped) an equal one.
fn deal(ps: &[Passage], r: &mut Rng) -> Vec<Passage> {
    let mut best: (usize, Vec<Passage>) = (usize::MAX, vec![]);
    for _ in 0..200 {
        let mut to: Vec<usize> = (0..ps.len()).collect();
        for i in (1..to.len()).rev() {
            to.swap(i, r.below(i as u32) as usize);
        }
        let v: Vec<Passage> = ps.iter().zip(&to).map(|(p, &j)| Passage { words: p.words.clone(), side: ps[j].side.clone() }).collect();
        let same = v.iter().zip(ps).filter(|(a, b)| a.side == b.side).count();
        if same < best.0 {
            best = (same, v);
        }
    }
    best.1
}

pub struct Beside {
    pub way: Way,
    pub passages: usize,
    pub lang: String,
    /// kept-back score with the right side words, and with each wrong dealing (nats a symbol)
    pub own: f64,
    pub wrong: Vec<f64>,
    /// keys tried on the right side words, and on each wrong dealing
    pub keys: u64,
    pub secs: f64,
    /// the kept-back passages, read
    pub text: Vec<(usize, String)>,
}
impl Beside {
    pub fn lead(&self) -> f64 {
        // with nothing to compare against there is no lead, and so no link
        self.own - self.wrong.iter().copied().reduce(f64::max).unwrap_or(f64::NAN)
    }
}

pub struct Effort {
    pub restarts: usize,
    pub iters: u32,
    pub deals: usize,
    pub threads: usize,
    pub seed: u64,
    pub heat: (f64, f64),
}

/// The alphabet in its own order, as piece numbers of the model.
fn alphabet(m: &Model) -> Vec<usize> {
    let mut v: Vec<usize> = (0..m.k).collect();
    v.sort_by(|a, b| m.units[*a].cmp(&m.units[*b]));
    v
}

pub fn ring(ps: &[Passage], signs: usize, way: Way, models: &[Model], e: &Effort) -> Beside {
    let t = Instant::now();
    let mut r = Rng::new(e.seed + 77);
    let books: Vec<Vec<Passage>> = std::iter::once(ps.to_vec()).chain((0..e.deals).map(|_| deal(ps, &mut r))).collect();
    let run = |b: &Vec<Passage>| -> (f64, usize, Vec<u8>) {
        let found: Vec<&Passage> = b.iter().step_by(2).collect();
        let kept: Vec<&Passage> = b.iter().skip(1).step_by(2).collect();
        let all = par_map(models.len() * e.restarts, e.threads, |i| {
            let m = &models[i / e.restarts];
            let shape = Shape { way, signs, slots: signs.max(m.k), letters: m.k };
            let (s, k) = shape.search(&found, m, &alphabet(m), e.seed * 7919 + i as u64, e.iters, e.heat);
            (s, i / e.restarts, k)
        });
        let (_, l, k) = all.into_iter().max_by_key(|x| x.0).unwrap();
        let m = &models[l];
        let (s, n) = Shape { way, signs, slots: signs.max(m.k), letters: m.k }.score(&k, &kept, m, &alphabet(m));
        (s as f64 / 1000.0 / n as f64, l, k)
    };
    let res: Vec<_> = books.iter().map(run).collect();
    let (own, l, key) = &res[0];
    let m = &models[*l];
    let (abc, shape) = (alphabet(m), Shape { way, signs, slots: signs.max(m.k), letters: m.k });
    let text = (1..ps.len()).step_by(2).map(|i| {
        let mut s = String::new();
        shape.read(key, &ps[i], |c| s.push_str(&c.map_or(" ".into(), |c| m.units[abc[c as usize]].clone())));
        (i, s.trim().to_string())
    });
    Beside {
        way,
        passages: ps.len(),
        lang: m.lang.clone(),
        own: *own,
        wrong: res[1..].iter().map(|x| x.0).collect(),
        keys: (models.len() * e.restarts) as u64 * e.iters as u64,
        secs: t.elapsed().as_secs_f64(),
        text: text.collect(),
    }
}

/// A made-up book: `n` passages of 30 to 80 words from old texts, each written with its side word as the key.
/// `linked` false: the key words used are not the ones written beside the text, so there is nothing to find.
/// `filler`: share of words that are copies of earlier written words and mean nothing.
pub fn make(lines: &[Vec<String>], m: &Model, way: Way, n: usize, linked: bool, filler: f64, seed: u64) -> (Vec<Passage>, usize, Vec<String>) {
    let mut r = Rng::new(seed);
    let abc = alphabet(m);
    let num = |w: &str| -> Vec<u8> { w.chars().filter_map(|c| abc.iter().position(|&u| m.units[u] == c.to_string())).map(|x| x as u8).collect() };
    let words: Vec<Vec<u8>> = lines.iter().flatten().map(|w| num(w)).filter(|w| !w.is_empty()).collect();
    let a = m.k;
    let shape = Shape { way, signs: a, slots: a, letters: a };
    let key = shape.start(&mut r); // letters of signs
    let sign = |table: usize, l: usize| key[table * a..(table + 1) * a].iter().position(|&x| x as usize == l).unwrap() as u8;
    let any_side = |r: &mut Rng| loop {
        let w = &words[r.below(words.len() as u32) as usize];
        if (4..9).contains(&w.len()) {
            return w.iter().map(|&l| sign(0, l as usize)).collect::<Vec<u8>>();
        }
    };
    let (mut out, mut truth, mut old) = (vec![], vec![], Vec::<Vec<u8>>::new());
    for _ in 0..n {
        let len = 30 + r.below(51) as usize;
        let from = r.below((words.len() - len) as u32) as usize;
        let side = any_side(&mut r);
        let used = if linked { side.clone() } else { any_side(&mut r) };
        // what each sign means at each place, turned round
        let (mut code, mut plain, mut i) = (vec![], String::new(), 0usize);
        for w in &words[from..from + len] {
            if !old.is_empty() && r.unit() < filler {
                let c = old[r.below(old.len() as u32) as usize].clone();
                plain += &"?".repeat(c.len());
                i += c.len();
                code.push(c);
            } else {
                let mut c = vec![];
                for &l in w {
                    let hit = (0..a as u8).find(|&s| {
                        let mut got = 0;
                        let probe = Passage { words: vec![vec![s; i % used.len() + 1]], side: used.clone() };
                        shape.read(&key, &probe, |x| got = x.unwrap_or(got));
                        got == l
                    });
                    c.push(hit.unwrap());
                    plain += &m.units[abc[l as usize]];
                    i += 1;
                }
                old.push(c.clone());
                code.push(c);
            }
            plain.push(' ');
        }
        out.push(Passage { words: code, side });
        truth.push(plain.trim().to_string());
    }
    (out, a, truth)
}

/// Share of the kept-back message letters that were read right.
pub fn right(b: &Beside, truth: &[String]) -> f64 {
    let (mut ok, mut n) = (0, 0);
    for (i, t) in &b.text {
        for (x, y) in t.chars().zip(truth[*i].chars()).filter(|(_, y)| *y != ' ' && *y != '?') {
            n += 1;
            ok += (x == y) as usize;
        }
    }
    ok as f64 / (n as f64).max(1.0)
}
