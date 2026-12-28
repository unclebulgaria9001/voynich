//! The honest bell. A key is found on one half of the lines, locked, and scored on the other half. The same is done,
//! with exactly the same number of tries, on scrambled copies of the book.
use crate::anneal::{self, Found, Problem};
use crate::groups::{self, Chunk, Cut};
use crate::lm::{Design, Form, Model};
use crate::text::{scramble, Book, Habit, Scramble, Word};
use crate::util::{par_map, Rng};
use std::collections::HashMap;
use std::path::PathBuf;

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Kind {
    OneToOne,
    Several,
    Groups,
    /// each written word is one letter, or a front and a back for two letters
    Parts,
}

#[derive(Clone, Debug)]
pub struct Family {
    pub name: String,
    pub kind: Kind,
    pub form: Form,
    pub spaced: bool,
    pub what: String,
}

pub fn families() -> Vec<Family> {
    let f = |name: &str, kind, form, spaced, what: &str| Family { name: name.into(), kind, form, spaced, what: what.into() };
    vec![
        f("one", Kind::OneToOne, Form::Letters, true, "one sign a letter, spaces real"),
        f("one-run", Kind::OneToOne, Form::Letters, false, "one sign a letter, spaces ignored"),
        f("several", Kind::Several, Form::Letters, true, "several signs a letter, spaces real"),
        f("several-run", Kind::Several, Form::Letters, false, "several signs a letter, spaces ignored"),
        f("groups", Kind::Groups, Form::Letters, true, "a group of 1 to 3 signs a letter, spaces real"),
        f("groups-run", Kind::Groups, Form::Letters, false, "a group of 1 to 3 signs a letter, spaces ignored"),
        f("parts", Kind::Parts, Form::Letters, false, "each written word is one letter, or a front and a back for two; its spaces mean nothing"),
        f("no-vowels", Kind::Several, Form::NoVowels, true, "vowels dropped, then signs for letters"),
        f("no-endings", Kind::Several, Form::NoEndings, true, "word endings dropped, then signs for letters"),
        f("syllables", Kind::Several, Form::Syllables, true, "a sign for a consonant and vowel together"),
        f("pairs", Kind::Several, Form::Pairs, true, "a sign for each two letters"),
    ]
}
pub fn family(n: &str) -> Option<Family> {
    families().into_iter().find(|f| f.name == n)
}
/// A family made from a key design table.
pub fn design_family(d: Design) -> Family {
    Family { name: format!("design-{}", d.name), kind: Kind::Several, spaced: d.spaces, what: format!("key design {}, spaces {}", d.name, if d.spaces { "real" } else { "ignored" }), form: Form::Design(d) }
}
impl Family {
    /// Longest letter run whose table fits comfortably in memory.
    pub fn order(&self, want: usize) -> usize {
        match self.form {
            Form::Syllables | Form::Pairs => want.min(3),
            Form::Design(_) => want.min(4),
            _ => want,
        }
    }
    pub fn models(&self, o: &Opts) -> Vec<Model> {
        par_map(o.langs.len(), o.threads.min(4), |i| Model::load(&o.books, &o.langs[i], &self.form, self.spaced, self.order(o.order)))
    }
}

#[derive(Clone)]
pub struct Opts {
    pub langs: Vec<String>,
    /// letter search: restarts per language, keys per restart
    pub restarts: usize,
    pub iters: u32,
    /// group search: starts per language, improvement steps per start
    pub em_restarts: usize,
    pub em_steps: usize,
    /// signs used in the many-restart stage (the whole first half is used in the last tidy-up)
    pub cap: usize,
    pub order: usize,
    pub scrambles: usize,
    pub threads: usize,
    pub seed: u64,
    pub block: usize,
    pub t0: f64,
    pub t1: f64,
    pub gpu: bool,
    pub books: PathBuf,
    pub pins: Vec<(String, String)>,
}
impl Default for Opts {
    fn default() -> Self {
        Opts {
            langs: vec!["latin".into(), "italian".into(), "german".into()],
            restarts: 40,
            iters: 60_000,
            em_restarts: 30,
            em_steps: 40,
            cap: 6000,
            order: 4,
            scrambles: 9,
            threads: 10,
            seed: 1,
            block: 12,
            t0: 0.02,
            t1: 0.0004,
            gpu: false,
            books: PathBuf::from("../data/compare"),
            pins: vec![],
        }
    }
}

/// Everything a reading needs, fixed after the first half.
pub enum Key {
    Signs { key: Vec<u8>, chance: Vec<f32>, usable: usize },
    Groups { em: groups::Emit, dict: groups::Dict, tables: Option<groups::Tables> },
}
pub struct Locked {
    pub model: usize,
    pub key: Key,
    pub train: f64,
    pub tried: u64,
    pub per_lang: Vec<f64>,
}

pub struct Held {
    /// log chance of the kept-back half under the locked key, per sign (nats)
    pub plain: f64,
    /// the same, but each word may instead be put down to habit alone; given as gain over habit, per sign
    pub gain: f64,
}

fn select<'a>(b: &'a Book, half: &[bool], want: bool) -> Vec<&'a Vec<Word>> {
    b.lines.iter().zip(half).filter(|x| *x.1 == want).map(|x| x.0).collect()
}

/// Running text for the letter search. Words with a sign too rare to have a letter of its own are left out.
fn sequences(lines: &[&Vec<Word>], s: usize, spaced: bool, cap: usize) -> Vec<Vec<u8>> {
    let empty = if spaced { vec![s as u8] } else { vec![] };
    let mut out = vec![];
    let mut q = empty.clone();
    let mut n = 0;
    for l in lines {
        for w in l.iter() {
            if w.iter().any(|&x| x as usize >= s) {
                if q.len() > 1 {
                    out.push(std::mem::replace(&mut q, empty.clone()));
                }
                continue;
            }
            q.extend(w);
            n += w.len();
            if spaced {
                q.push(s as u8);
            }
        }
        if n >= cap {
            break;
        }
    }
    out.push(q);
    out
}

/// Meanings given beforehand (word in the book = plain word) become fixed letters for its signs.
fn pins(b: &Book, m: &Model, p: &[(String, String)]) -> Vec<Option<u8>> {
    let mut f = vec![None; b.signs.len()];
    for (w, meaning) in p {
        let u = crate::lm::pieces(&crate::lm::clean(meaning).concat().concat(), &m.form);
        let c: Vec<String> = w.chars().map(|c| c.to_string()).collect();
        if c.len() != u.len() {
            continue;
        }
        for (a, x) in c.iter().zip(&u) {
            if let (Some(i), Some(j)) = (b.signs.iter().position(|s| s == a), m.units.iter().position(|s| s == x)) {
                f[i] = Some(j as u8);
            }
        }
    }
    f
}

/// How a family cuts words into groups.
pub fn cut(fam: &Family) -> Cut {
    if fam.kind == Kind::Parts { Cut::Parts } else { Cut::Runs }
}
/// The stretches of one line that stand on their own: words when spaces are real, else the whole line.
pub fn stretches(line: &[Word], fam: &Family) -> Vec<Vec<Word>> {
    if fam.spaced {
        line.iter().map(|w| vec![w.clone()]).collect()
    } else if fam.kind == Kind::Parts {
        vec![line.to_vec()]
    } else {
        vec![vec![line.concat()]]
    }
}
fn chunks(lines: &[&Vec<Word>], fam: &Family, cap: usize) -> Vec<Chunk> {
    let mut n = 0;
    let mut out: Vec<Chunk> = vec![];
    let mut at: HashMap<Vec<Word>, usize> = HashMap::new();
    for l in lines {
        if n >= cap {
            break;
        }
        for w in stretches(l, fam) {
            n += w.iter().map(|x| x.len()).sum::<usize>();
            let i = *at.entry(w.clone()).or_insert_with(|| {
                out.push((w, 0.0));
                out.len() - 1
            });
            out[i].1 += 1.0;
        }
    }
    out
}

fn argmax(v: &[f64]) -> usize {
    (0..v.len()).max_by(|&a, &b| v[a].partial_cmp(&v[b]).unwrap()).unwrap()
}

/// The first half of a book as a search problem, with `u` signs that can have a letter.
pub fn problem(b: &Book, half: &[bool], fam: &Family, m: &Model, o: &Opts, u: usize, cap: usize) -> Problem {
    let mut fx = pins(b, m, &o.pins);
    fx.truncate(u);
    Problem::new(&sequences(&select(b, half, true), u, fam.spaced, cap), u, m, fam.kind == Kind::OneToOne, fx, o.t0, o.t1)
}

/// Fix a key, with how often each sign was picked for its letter in the text it was found on.
pub fn lock(p: &Problem, k: usize, f: &Found) -> Key {
    let (mut nl, mut ns) = (vec![0f64; k], vec![0f64; k]);
    for a in 0..p.s {
        nl[f.key[a] as usize] += p.signs[a] as f64;
        ns[f.key[a] as usize] += 1.0;
    }
    let share = |a: usize| {
        let l = f.key[a] as usize;
        ((p.signs[a] as f64 + 0.5) / (nl[l] + 0.5 * ns[l])).ln() as f32
    };
    Key::Signs { key: f.key.clone(), chance: (0..p.s).map(share).collect(), usable: p.s }
}

/// Find the best key on the lines marked true.
pub fn find(b: &Book, half: &[bool], fam: &Family, models: &[Model], o: &Opts, seed: u64) -> Locked {
    let lines = select(b, half, true);
    if matches!(fam.kind, Kind::Groups | Kind::Parts) {
        return find_groups(b, &lines, fam, models, o, seed);
    }
    let one = fam.kind == Kind::OneToOne;
    let problems: Vec<Problem> = models
        .iter()
        .map(|m| {
            problem(b, half, fam, m, o, if one { b.signs.len().min(m.k) } else { b.signs.len() }, o.cap)
        })
        .collect();
    let lang_seed = |i: usize| seed + 1_000_003 * i as u64;
    let founds: Vec<Vec<Found>> = if o.gpu {
        (0..models.len()).map(|i| search(&problems[i], &models[i].table, lang_seed(i), o)).collect()
    } else {
        let all = par_map(models.len() * o.restarts, o.threads, |j| {
            let (i, r) = (j / o.restarts, j % o.restarts);
            anneal::chain(&problems[i], &models[i].table, lang_seed(i).wrapping_add(r as u64), o.iters)
        });
        all.chunks(o.restarts).map(|c| c.to_vec()).collect()
    };
    // tidy up the best keys of each language on the whole first half
    let mut best = par_map(models.len(), o.threads, |i| {
        let m = &models[i];
        let u = problems[i].s;
        let mut f = founds[i].clone();
        f.sort_by(|a, b| b.score.cmp(&a.score));
        f.dedup_by(|a, b| a.key == b.key);
        f.truncate(if m.k > 60 { 1 } else { 3 });
        let p = Problem::new(&sequences(&lines, u, fam.spaced, usize::MAX), u, m, one, problems[i].fixed.clone(), o.t0, o.t1);
        for x in f.iter_mut() {
            x.score = p.score(&m.table, &x.key);
            anneal::polish(&p, &m.table, x);
        }
        let x = f.into_iter().max_by_key(|x| x.score).unwrap();
        (x.score as f64 / 1000.0 / p.n.max(1) as f64, lock(&p, m.k, &x))
    });
    let per_lang: Vec<f64> = best.iter().map(|x| x.0).collect();
    let i = argmax(&per_lang);
    let (train, key) = best.swap_remove(i);
    Locked { model: i, key, train, tried: (models.len() * o.restarts) as u64 * o.iters as u64, per_lang }
}

/// Fronts and backs: find the cut without any language, then the key with every part as one sign. Gives the best
/// three keys of each language, for the group search to improve with cut and key together.
fn parts_first(lines: &[Vec<Word>], tables: &groups::Tables, dict: &groups::Dict, models: &[Model], o: &Opts, seed: u64) -> Vec<(f64, groups::Emit)> {
    let mut count: HashMap<Vec<u8>, f64> = HashMap::new();
    let mut text: Vec<Vec<Vec<u8>>> = vec![];
    for l in lines {
        let mut t = vec![];
        for w in l {
            // the leads are gone already, so none is looked for again
            match tables.cut(w) {
                Some((0, 0, _)) => t.push([&[3], &w[..]].concat()),
                Some((0, f, _)) => t.extend([[&[1], &w[..f]].concat(), [&[2], &w[f..]].concat()]),
                _ => {}
            }
        }
        t.iter().for_each(|g| *count.entry(g.clone()).or_default() += 1.0);
        text.push(t);
    }
    let mut v: Vec<(&Vec<u8>, &f64)> = count.iter().collect();
    v.sort_by(|a, b| b.1.partial_cmp(a.1).unwrap().then(a.0.cmp(b.0)));
    v.truncate(250);
    let id: HashMap<&Vec<u8>, u8> = v.iter().enumerate().map(|(i, x)| (x.0, i as u8)).collect();
    // a rare part breaks the running text
    let mut seqs: Vec<Vec<u8>> = vec![vec![]];
    for g in text.iter().flatten() {
        match id.get(g) {
            Some(&i) => seqs.last_mut().unwrap().push(i),
            None => seqs.push(vec![]),
        }
    }
    let problems: Vec<Problem> = models.iter().map(|m| Problem::new(&seqs, id.len(), m, false, vec![], o.t0, o.t1)).collect();
    let mut out = vec![];
    for (i, m) in models.iter().enumerate() {
        let mut f = search(&problems[i], &m.table, seed + 1_000_003 * i as u64, o);
        f.sort_by(|a, b| b.score.cmp(&a.score));
        for r in 0..3 {
            let x = &f[r.min(f.len() - 1)];
            let key = v.iter().enumerate().map(|(j, g)| (g.0.clone(), x.key[j])).collect();
            out.push((x.score as f64, groups::from_key(dict, m.k, &key, &count)));
        }
    }
    out
}

/// All restarts, on the card if wanted and there, else on the processor.
fn search(p: &Problem, table: &[i16], seed: u64, o: &Opts) -> Vec<Found> {
    if o.gpu {
        match crate::gpu::run(p, table, seed, o.restarts, o.iters) {
            Ok(f) => return f,
            Err(e) => eprintln!("graphics card not used: {e}"),
        }
    }
    anneal::run_cpu(p, table, seed, o.restarts, o.iters, o.threads)
}

/// Take the leads off a word, as the tables say: (signs taken off, the rest).
pub fn bare(w: &Word, t: &Option<groups::Tables>) -> (usize, Word) {
    let n = t.as_ref().and_then(|t| t.cut(w)).map_or(0, |x| x.0);
    (n, w[n..].to_vec())
}

fn find_groups(b: &Book, lines: &[&Vec<Word>], fam: &Family, models: &[Model], o: &Opts, seed: u64) -> Locked {
    let tables = (fam.kind == Kind::Parts).then(|| {
        let mut words: HashMap<Word, f64> = HashMap::new();
        lines.iter().flat_map(|l| l.iter()).for_each(|w| *words.entry(w.clone()).or_default() += 1.0);
        groups::Tables::learn(&words)
    });
    let bared: Vec<Vec<Word>> = lines.iter().map(|l| l.iter().map(|w| bare(w, &tables).1).collect()).collect();
    let lines: &[&Vec<Word>] = &bared.iter().collect::<Vec<_>>();
    let habit = Habit::learn(b.signs.len(), lines.iter().flat_map(|l| l.iter()));
    let filler = fam.spaced;
    let full = chunks(lines, fam, 20_000);
    let how = cut(fam);
    let n: f64 = full.iter().map(|x| x.0.concat().len() as f64 * x.1).sum();
    let dict = groups::Dict::learn(&full, (n / 2500.0).max(3.0), how);
    let ds = groups::Data::new(&chunks(lines, fam, o.cap), &dict, Some(&habit), how);
    let df = groups::Data::new(&full, &dict, Some(&habit), how);
    let chains: Vec<groups::Chain> = models.iter().map(groups::Chain::new).collect();
    const EPS: f64 = 1e-4;
    let runs = if let Some(t) = &tables { parts_first(&bared, t, &dict, models, o, seed) } else { par_map(models.len() * o.em_restarts, o.threads, |j| {
        let (i, r) = (j / o.em_restarts, j % o.em_restarts);
        let mut rng = Rng::new(seed + 1_000_003 * i as u64 + r as u64);
        let mut em = groups::start(&dict, models[i].k, &mut rng);
        let mut ll = 0.0;
        for _ in 0..o.em_steps {
            ll = groups::step(&ds, &chains[i], &mut em, filler, EPS);
        }
        (ll, em)
    }) };
    const KEEP: usize = 3;
    let fine = par_map(models.len() * KEEP, o.threads, |j| {
        let (i, rank) = (j / KEEP, j % KEEP);
        let per = runs.len() / models.len();
        let mut v: Vec<&(f64, groups::Emit)> = runs[i * per..(i + 1) * per].iter().collect();
        v.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap());
        let mut em = v[rank.min(v.len() - 1)].1.clone();
        for _ in 0..3 {
            for _ in 0..6 {
                groups::step(&df, &chains[i], &mut em, filler, EPS);
            }
            groups::refine(&df, &chains[i], &mut em, &models[i]);
        }
        let mut ll = 0.0;
        for _ in 0..3 {
            ll = groups::step(&df, &chains[i], &mut em, filler, EPS);
        }
        (ll / n, em)
    });
    let all: Vec<f64> = fine.iter().map(|x| x.0).collect();
    let per_lang = all.chunks(KEEP).map(|c| c.iter().copied().fold(f64::MIN, f64::max)).collect();
    let j = argmax(&all);
    let (train, em) = fine.into_iter().nth(j).unwrap();
    Locked { model: j / KEEP, key: Key::Groups { em, dict, tables }, train, tried: if how == Cut::Parts { (models.len() * o.restarts) as u64 * o.iters as u64 } else { (models.len() * o.em_restarts * o.em_steps) as u64 }, per_lang }
}

/// The reading of each line under a locked key: (place in the line, plain piece).
pub type Reading = Vec<Vec<(usize, String)>>;

/// Score lines with a locked key; the key is not touched. Also gives the reading, for made-up books.
pub fn score(b: &Book, half: &[bool], want: bool, fam: &Family, m: &Model, l: &Locked) -> (Held, Reading) {
    let tables = if let Key::Groups { tables, .. } = &l.key { tables } else { &None };
    let learnt: Vec<Word> = select(b, half, true).into_iter().flatten().map(|w| bare(w, tables).1).collect();
    let habit = Habit::learn(b.signs.len(), learnt.iter());
    let mut reading: Reading = vec![vec![]; b.lines.len()];
    let (mut tot, mut gain, mut n) = (0f64, 0f64, 0usize);
    let mut before: Vec<usize> = if fam.spaced { vec![m.k] } else { vec![] };
    // log chance of the next piece after the ones before it
    let next = |before: &mut Vec<usize>, x: usize| -> f64 {
        before.push(x);
        if before.len() < m.order {
            return -2.8;
        }
        if before.len() > m.order {
            before.remove(0);
        }
        m.table[before.iter().fold(0, |a, &y| a * m.base + y)] as f64 / 1000.0
    };
    let mut add = |ll: f64, ws: &[Word]| {
        let h: f64 = ws.iter().map(|w| habit.word(w) as f64).sum();
        tot += ll;
        // half and half between "a word of the message" and "a word made by habit"
        let top = ll.max(h);
        gain += top + (0.5 * (ll - top).exp() + 0.5 * (h - top).exp()).ln() - h;
        n += ws.iter().map(|w| w.len()).sum::<usize>();
    };
    for (i, line) in b.lines.iter().enumerate() {
        if half[i] != want {
            continue;
        }
        let mut at = 0;
        match &l.key {
            Key::Signs { key, chance, usable } => {
                for w in line {
                    if w.iter().any(|&x| x as usize >= *usable) {
                        at += w.len();
                        continue;
                    }
                    let mut ll = 0.0;
                    for &x in w {
                        let k = key[x as usize] as usize;
                        ll += next(&mut before, k) + chance[x as usize] as f64;
                        reading[i].push((at, m.units[k].clone()));
                        at += 1;
                    }
                    if fam.spaced {
                        ll += next(&mut before, m.k);
                    }
                    add(ll, std::slice::from_ref(w));
                }
            }
            Key::Groups { em, dict, tables } => {
                let c = groups::Chain::new(m);
                for ws in stretches(line, fam) {
                    let (leads, ws): (Vec<usize>, Vec<Word>) = ws.iter().map(|w| bare(w, tables)).unzip();
                    // words that no known group can build are left out, for the book and its scrambles alike
                    let ok: Vec<bool> = ws.iter().map(|w| !groups::net(std::slice::from_ref(w), dict, cut(fam)).is_empty()).collect();
                    let known: Vec<Word> = ws.iter().zip(&ok).filter(|x| *x.1).map(|x| x.0.clone()).collect();
                    // where each kept sign stands in the line
                    let mut place = vec![];
                    for ((w, ok), lead) in ws.iter().zip(&ok).zip(&leads) {
                        at += lead;
                        if *ok {
                            place.extend(at..at + w.len());
                        }
                        at += w.len();
                    }
                    if known.is_empty() {
                        continue;
                    }
                    let mut ll = 0.0;
                    if let Some(p) = groups::best_path(&groups::net(&known, dict, cut(fam)), &c, em) {
                        for (a, g, q) in p {
                            ll += next(&mut before, q as usize) + em.e[g as usize * m.k + q as usize].max(1e-9).ln();
                            reading[i].push((place[a], m.units[q as usize].clone()));
                        }
                    } else {
                        ll = -7.0 * place.len() as f64; // no way to read it: charged as very unlikely
                    }
                    if fam.spaced {
                        ll += next(&mut before, m.k);
                    }
                    add(ll, &known);
                }
            }
        }
    }
    (Held { plain: tot / n.max(1) as f64, gain: gain / n.max(1) as f64 }, reading)
}

pub struct Verdict {
    pub family: Family,
    /// signs in the book
    pub signs: usize,
    pub lang: String,
    pub train: f64,
    pub held: Held,
    /// kind of scramble, best language, held-out score, held-out gain
    pub scr: Vec<(Scramble, String, f64, f64)>,
    pub per_lang: Vec<(String, f64)>,
    /// keys tried on the book, and on each scramble
    pub tried: u64,
    pub secs: f64,
    pub reading: Reading,
}
impl Verdict {
    /// How far the kept-back half beats the best scramble (nats a sign).
    pub fn lead(&self) -> f64 {
        self.held.plain - self.scr.iter().map(|x| x.2).reduce(f64::max).unwrap_or(f64::NAN)
    }
    pub fn lead_gain(&self) -> f64 {
        self.held.gain - self.scr.iter().map(|x| x.3).reduce(f64::max).unwrap_or(f64::NAN)
    }
}

/// The book and its scrambles, each given the same search.
pub fn ring(b: &Book, fam: &Family, models: &[Model], o: &Opts) -> Verdict {
    let t = std::time::Instant::now();
    let half = b.halves(o.block);
    let l = find(b, &half, fam, models, o, o.seed);
    let (held, reading) = score(b, &half, false, fam, &models[l.model], &l);
    let mut scr = vec![];
    for i in 0..o.scrambles as u64 {
        let how = if i == 0 { Scramble::Backward } else { Scramble::Pairs };
        let sb = scramble(b, how, &mut Rng::new(o.seed + 7_777_777 * (i + 1)));
        let sl = find(&sb, &half, fam, models, o, o.seed + 97_001 * (i + 1));
        assert_eq!(sl.tried, l.tried, "a scramble must get exactly as many tries as the book");
        let h = score(&sb, &half, false, fam, &models[sl.model], &sl).0;
        scr.push((how, models[sl.model].lang.clone(), h.plain, h.gain));
    }
    Verdict {
        signs: b.n_signs(),
        family: fam.clone(),
        lang: models[l.model].lang.clone(),
        train: l.train,
        held,
        scr,
        per_lang: models.iter().zip(&l.per_lang).map(|(m, x)| (m.lang.clone(), *x)).collect(),
        tried: l.tried,
        secs: t.elapsed().as_secs_f64(),
        reading,
    }
}
