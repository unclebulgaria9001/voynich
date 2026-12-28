//! Names of drawn things as soft hints: look for a key under which many pages hold a name of their own drawing.
//!
//! A page earns a bonus for its best-matching name only. Right letters add, wrong letters cost, and a page with many
//! places to try pays for them. A page with no good match earns nothing and loses nothing, so no name is ever forced.
use crate::anneal::{self, Extra, Found, Problem};
use crate::bell::{self, Family, Key, Kind, Locked, Opts};
use crate::groups;
use crate::lm::{clean, Form, Model};
use crate::text::{Book, Word};
use crate::util::{par_map, Rng};
use std::collections::HashMap;

/// A list of names (plain letters), each with how much it is trusted (0 to 1).
pub type Hint = Vec<(String, f64)>;
/// For each page of the book, its list of possible names.
pub type Bank = Vec<Hint>;

/// Kinds of thing that can be tied to one page. Plant parts, elements, vessels and the like can be on any page.
const KINDS: [&str; 4] = ["plant", "star sign", "planet", "month"];
/// Names written from memory only count for less.
const RECALLED: f64 = 0.7;

/// The pages of a book, in order, from a table of page, line, text. Gives the plain text and each line's page.
pub fn read_pages(t: &str) -> (String, Vec<usize>, Vec<String>) {
    let (mut text, mut page_of, mut pages) = (String::new(), vec![], Vec::<String>::new());
    for l in t.lines() {
        let c: Vec<&str> = l.split('\t').collect();
        if c.len() < 3 || c[2].trim().is_empty() {
            continue;
        }
        if pages.last().map_or(true, |p| p != c[0]) {
            pages.push(c[0].to_string());
        }
        page_of.push(pages.len() - 1);
        text.push_str(c[2]);
        text.push('\n');
    }
    (text, page_of, pages)
}

/// A table with a heading row that names its columns.
fn table(t: &str) -> Vec<HashMap<String, String>> {
    let mut it = t.lines();
    let head: Vec<&str> = it.next().unwrap_or("").split('\t').collect();
    it.map(|l| head.iter().zip(l.split('\t')).map(|(h, v)| (h.trim().to_string(), v.trim().to_string())).collect()).collect()
}

/// Names of each thing: (row, name, trust). Names of several words give one hint for each word of `least` letters or
/// more; shorter names would hit by luck on every page.
pub fn read_names(t: &str, least: usize) -> Vec<(HashMap<String, String>, String, f64)> {
    let mut out = vec![];
    for r in table(t) {
        if r.get("kind").is_some_and(|k| !KINDS.contains(&k.as_str())) {
            continue;
        }
        let trust = if r.get("trust").is_some_and(|t| t.contains("recalled")) { RECALLED } else { 1.0 };
        for w in clean(r.get("name").map_or("", |x| x)).concat() {
            if w.chars().count() >= least {
                out.push((r.clone(), w, trust));
            }
        }
    }
    out
}

/// `names`: columns thing, language, name and perhaps page. `things`: columns page, thing (when names has no page).
pub fn read_bank(names: &str, things: Option<&str>, pages: &[String], least: usize) -> Bank {
    let rows = read_names(names, least);
    let mut bank: Bank = vec![vec![]; pages.len()];
    let at: HashMap<&str, usize> = pages.iter().enumerate().map(|(i, p)| (p.as_str(), i)).collect();
    let mut add = |p: &str, w: &String, trust: f64| {
        if let Some(&i) = at.get(p) {
            match bank[i].iter_mut().find(|x| x.0 == *w) {
                Some(x) => x.1 = x.1.max(trust),
                None => bank[i].push((w.clone(), trust)),
            }
        }
    };
    if let Some(t) = things {
        for r in table(t) {
            // one person's guess counts half, two three quarters, three or more in full
            let n: f64 = r.get("independent_sources").and_then(|x| x.parse().ok()).unwrap_or(3.0);
            let sure = (0.25 + 0.25 * n).min(1.0);
            for (n, w, trust) in &rows {
                if n.get("thing") == r.get("thing") {
                    add(&r["page"], w, trust * sure);
                }
            }
        }
    } else {
        for (n, w, trust) in &rows {
            add(n.get("page").expect("the bank needs a page column"), w, *trust);
        }
    }
    bank
}

/// The same lists dealt to wrong pages, inside the same part of the book (runs of `part` pages that have names).
pub fn deal_wrong(bank: &Bank, part: usize, rng: &mut Rng) -> Bank {
    let named: Vec<usize> = (0..bank.len()).filter(|&i| !bank[i].is_empty()).collect();
    let mut out = bank.clone();
    let mut parts: Vec<Vec<usize>> = named.chunks(part).map(|c| c.to_vec()).collect();
    // a last part of one page joins the part before it, as it has nowhere else to go
    if parts.len() > 1 && parts[parts.len() - 1].len() == 1 {
        let x = parts.pop().unwrap();
        parts.last_mut().unwrap().extend(x);
    }
    for p in parts {
        // one ring through all pages of the part: nobody keeps their own list
        let mut to = p.clone();
        for i in (1..to.len()).rev() {
            let j = rng.below(i as u32) as usize;
            to.swap(i, j);
        }
        for (a, b) in p.iter().zip(&to) {
            out[*b] = bank[*a].clone();
        }
    }
    out
}

/// Every place where a name could stand, and how well each fits the key of the moment.
#[derive(Clone)]
pub struct Hints {
    k: usize,
    at: Vec<Vec<u32>>, // by sign * k + letter: the places that ask for this sign to be this letter
    page: Vec<u32>,
    len: Vec<u8>,
    trust: Vec<f32>,
    good: Vec<u8>,
    tries: Vec<f64>,
    bucket: Vec<[u32; BUCKETS]>,
    top: Vec<u8>,
}
const BUCKETS: usize = 32;
const GRAIN: f64 = 1.0; // nats per bucket

/// Bonus (nats) for a name of `l` letters with `m` right, on a page with `tries` places to put a name.
fn bonus(l: usize, m: usize, tries: f64) -> f64 {
    (2.0 * m as f64 - 4.0 * (l - m) as f64 - tries.max(1.0).ln()).max(0.0)
}

impl Hints {
    /// `use_page`: which pages count. Signs beyond `usable` have no letter and end a match.
    pub fn new(b: &Book, page_of: &[usize], bank: &Bank, m: &Model, usable: usize, spaced: bool, use_page: &[bool]) -> Hints {
        let k = m.k;
        let mut h = Hints { k, at: vec![vec![]; usable.max(1) * k], page: vec![], len: vec![], trust: vec![], good: vec![], tries: vec![0.0; bank.len()], bucket: vec![[0; BUCKETS]; bank.len()], top: vec![0; bank.len()] };
        let id: HashMap<&str, usize> = m.units.iter().enumerate().map(|(i, u)| (u.as_str(), i)).collect();
        let mut lines: Vec<Vec<&Vec<Word>>> = vec![vec![]; bank.len()];
        for (l, &p) in b.lines.iter().zip(page_of) {
            lines[p].push(l);
        }
        for p in (0..bank.len()).filter(|&p| use_page[p]) {
            for (name, trust) in &bank[p] {
                let Some(want) = m.cut(name).iter().map(|x| id.get(x.as_str()).copied()).collect::<Option<Vec<_>>>() else { continue };
                let n = want.len();
                if !(3..=13).contains(&n) {
                    continue;
                }
                let mut put = |w: &[u8]| {
                    if w.iter().any(|&x| x as usize >= usable) {
                        return;
                    }
                    h.tries[p] += 1.0;
                    let i = h.page.len() as u32;
                    h.page.push(p as u32);
                    h.len.push(n as u8);
                    h.trust.push(*trust as f32);
                    h.good.push(0);
                    for (s, l) in w.iter().zip(&want) {
                        h.at[*s as usize * k + l].push(i);
                    }
                };
                for l in &lines[p] {
                    if spaced {
                        l.iter().filter(|w| w.len() == n).for_each(|w| put(w));
                    } else {
                        l.concat().windows(n).for_each(&mut put);
                    }
                }
            }
        }
        h
    }

    fn value(&self, i: usize, good: u8) -> usize {
        (bonus(self.len[i] as usize, good as usize, self.tries[self.page[i] as usize]) * self.trust[i] as f64 / GRAIN).min(BUCKETS as f64 - 1.0) as usize
    }
    fn shift(&mut self, i: usize, by: i8) -> i32 {
        let g = self.good[i];
        let n = (g as i8 + by) as u8;
        self.good[i] = n;
        let (a, b) = (self.value(i, g), self.value(i, n));
        if a == b {
            return 0;
        }
        let p = self.page[i] as usize;
        let was = self.top[p];
        self.bucket[p][a] = self.bucket[p][a].saturating_sub((a > 0) as u32);
        self.bucket[p][b] += (b > 0) as u32;
        let mut t = was.max(b as u8);
        while t > 0 && self.bucket[p][t as usize] == 0 {
            t -= 1;
        }
        self.top[p] = t;
        ((t as i32 - was as i32) as f64 * GRAIN * 1000.0) as i32
    }
    /// Bonus of each page under a key, in nats.
    pub fn by_page(&mut self, key: &[u8]) -> Vec<f64> {
        self.reset(key);
        self.top.iter().map(|&t| t as f64 * GRAIN).collect()
    }
}

impl Extra for Hints {
    fn reset(&mut self, key: &[u8]) -> i32 {
        self.good.fill(0);
        self.bucket.fill([0; BUCKETS]);
        self.top.fill(0);
        let mut t = 0;
        for s in 0..self.at.len() / self.k {
            t += self.put(s, key[s]);
        }
        t
    }
    fn change(&mut self, sign: usize, old: u8, new: u8) -> i32 {
        let (k, mut t) = (self.k, 0);
        let l = std::mem::take(&mut self.at[sign * k + old as usize]);
        for &i in &l {
            t += self.shift(i as usize, -1);
        }
        self.at[sign * k + old as usize] = l;
        t + self.put(sign, new)
    }
}
impl Hints {
    fn put(&mut self, sign: usize, letter: u8) -> i32 {
        let at = sign * self.k + letter as usize;
        let l = std::mem::take(&mut self.at[at]);
        let t = l.iter().map(|&i| self.shift(i as usize, 1)).sum();
        self.at[at] = l;
        t
    }
}

pub struct Named {
    pub lang: String,
    /// name bonus on the pages left out of the search, under the locked key (nats)
    pub kept_back: f64,
    /// the same for each search on wrongly dealt names
    pub wrong: Vec<f64>,
    /// pages left out of the search that hold one of their names, and pages that could
    pub pages_hit: usize,
    pub pages_named: usize,
    /// language score over habit on the left-out pages
    pub gain: f64,
    pub keys: u64,
    pub secs: f64,
    pub reading: bell::Reading,
}
impl Named {
    pub fn lead(&self) -> f64 {
        self.kept_back - self.wrong.iter().copied().fold(0.0, f64::max)
    }
}

/// For group codes: cut the book with the best group key and write each group as one sign.
fn as_groups(b: &Book, half: &[bool], fam: &Family, models: &[Model], o: &Opts) -> (Book, Vec<Vec<usize>>) {
    let l = bell::find(b, half, fam, models, o, o.seed);
    let Key::Groups { em, dict, tables } = &l.key else { unreachable!() };
    let c = groups::Chain::new(&models[l.model]);
    let mut n: HashMap<String, usize> = HashMap::new();
    let mut raw: Vec<Vec<Vec<String>>> = vec![];
    let mut places = vec![];
    for line in &b.lines {
        let (mut out, mut place, mut at) = (vec![], vec![], 0);
        // with fronts and backs every word is cut on its own, so that the breaks stay known
        let parts = if fam.kind == Kind::Parts { line.iter().map(|w| vec![w.clone()]).collect() } else { bell::stretches(line, fam) };
        for w in parts {
            let (lead, w) = bell::bare(&w.concat(), tables);
            at += lead;
            let net = groups::net(std::slice::from_ref(&w), dict, bell::cut(fam));
            let mut g = vec![];
            match groups::best_path(&net, &c, em).filter(|p| !p.is_empty()) {
                Some(p) => {
                    for (a, id, _) in p {
                        place.push(at + a);
                        let gr = &dict.groups[id as usize];
                        g.push(gr[0].to_string() + &gr[1..].iter().map(|&x| b.signs[x as usize].as_str()).collect::<Vec<_>>().join("+"));
                    }
                }
                None => {
                    place.push(at);
                    g.push("?".into());
                }
            }
            at += w.len();
            for x in &g {
                *n.entry(x.clone()).or_default() += 1;
            }
            out.push(g);
        }
        raw.push(out);
        places.push(place);
    }
    // at most 200 different groups; the rest are one sign for "something rare"
    let mut v: Vec<(&String, &usize)> = n.iter().collect();
    v.sort_by(|a, b| b.1.cmp(a.1).then(a.0.cmp(b.0)));
    let keep: std::collections::HashSet<String> = v.into_iter().take(200).map(|x| x.0.clone()).collect();
    for x in raw.iter_mut().flatten().flatten() {
        if !keep.contains(x) {
            *x = "?".into();
        }
    }
    (Book::from_strings(&raw).expect("groups"), places)
}

/// Search with names. The wrong-page runs get the same names, the same number of tries and the same check.
pub fn ring(b: &Book, page_of: &[usize], bank: &Bank, fam: &Family, models: &[Model], o: &Opts, part: usize) -> Named {
    let t = std::time::Instant::now();
    let search: Vec<bool> = (0..bank.len()).map(|p| p % 2 == 0).collect();
    let left: Vec<bool> = search.iter().map(|x| !x).collect();
    let half: Vec<bool> = page_of.iter().map(|&p| search[p]).collect();
    let mut places = None;
    let (mut fam2, mut book) = (fam.clone(), b.clone());
    if matches!(fam.kind, Kind::Groups | Kind::Parts) {
        let (g, p) = as_groups(b, &half, fam, models, o);
        book = g;
        places = Some(p);
        fam2.kind = Kind::Several;
        fam2.form = Form::Letters;
    }
    let b = &book;
    let one = fam2.kind == Kind::OneToOne;
    let run = |bank: &Bank, seed: u64| {
        let problems: Vec<(Problem, Hints)> = models
            .iter()
            .map(|m| {
                let u = if one { b.signs.len().min(m.k) } else { b.signs.len() };
                let p = bell::problem(b, &half, &fam2, m, o, u, o.cap);
                (p, Hints::new(b, page_of, bank, m, u, fam2.spaced, &search))
            })
            .collect();
        let all: Vec<Found> = par_map(models.len() * o.restarts, o.threads, |j| {
            let (i, r) = (j / o.restarts, j % o.restarts);
            let mut h = problems[i].1.clone();
            anneal::chain_with(&problems[i].0, &models[i].table, seed + 1_000_003 * i as u64 + r as u64, o.iters, &mut h)
        });
        // score per sign, so that one-to-one keys that leave rare signs out stay comparable
        let j = (0..all.len()).max_by_key(|&j| (all[j].score as i64 * 1000) / problems[j / o.restarts].0.n.max(1) as i64).unwrap();
        let (i, f) = (j / o.restarts, &all[j]);
        let u = problems[i].0.s;
        let l = Locked { model: i, key: bell::lock(&problems[i].0, models[i].k, f), train: 0.0, tried: 0, per_lang: vec![] };
        let (held, reading) = bell::score(b, &half, false, &fam2, &models[i], &l);
        let mut h = Hints::new(b, page_of, bank, &models[i], u, fam2.spaced, &left);
        (i, h.by_page(&f.key), held.gain, reading)
    };
    let (i, pages, gain, mut reading) = run(bank, o.seed);
    if let Some(p) = places {
        // back from group numbers to places in the line
        for (r, p) in reading.iter_mut().zip(p) {
            for x in r.iter_mut() {
                x.0 = p[x.0];
            }
        }
    }
    let wrong = (0..o.scrambles as u64).map(|w| run(&deal_wrong(bank, part, &mut Rng::new(o.seed + 31_337 * (w + 1))), o.seed + 97_001 * (w + 1)).1.iter().sum()).collect();
    Named {
        lang: models[i].lang.clone(),
        kept_back: pages.iter().sum(),
        wrong,
        pages_hit: pages.iter().filter(|x| **x > 0.0).count(),
        pages_named: (0..bank.len()).filter(|&p| left[p] && !bank[p].is_empty()).count(),
        gain,
        keys: (models.len() * o.restarts) as u64 * o.iters as u64,
        secs: t.elapsed().as_secs_f64(),
        reading,
    }
}
