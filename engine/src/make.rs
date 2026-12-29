//! Made-up coded books with known answers, built from old texts the language models never saw.
use crate::bell::{Family, Kind};
use crate::lm::{is_vowel, Form, Model, EMPTY, WORD};
use crate::names::Hint;
use crate::text::Book;
use crate::util::{cumulative, Rng};
use std::collections::HashMap;

pub struct Made {
    pub book: Book,
    /// for each line: (place in the line, plain piece) of each message piece
    pub truth: Vec<Vec<(usize, String)>>,
    /// for each plain piece (by its number in the model), the ways to write it
    pub key: Vec<Vec<Vec<String>>>,
    /// each letter of a name is a word of its own (fronts and backs only)
    pub split: bool,
}

fn sign(i: usize) -> String {
    const SIGNS: &str = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    SIGNS.chars().nth(i).or_else(|| char::from_u32(0x4E00 + i as u32)).unwrap().to_string()
}

/// How many signs each plain piece gets when several signs may stand for one piece.
fn signs_for(m: &Model, u: usize) -> usize {
    match &m.form {
        Form::Letters => ((m.freq[u] * 40.0).round() as usize).clamp(1, 4),
        Form::Design(d) => {
            let p = &m.units[u];
            if p == EMPTY {
                d.empty
            } else if p == WORD {
                m.codewords.len()
            } else if p.chars().count() > 1 {
                1
            } else if is_vowel(p.chars().next().unwrap()) {
                d.vowel
            } else if m.freq[u] > 0.03 {
                d.consonant.0
            } else {
                d.consonant.1
            }
        }
        _ => 1,
    }
}

/// Give a share `change` of the message words one or two writing habits, like a real scribe: a repeated stroke added
/// at the start, inside or end of a word (an added sign), or one sign written as a fixed look-alike (a contextual
/// swap). Only some occurrences are changed, so a swap cannot simply be folded into the key. Filler words (those with
/// no message marks) are left alone. Message marks are moved to follow any inserted sign, so the answer stays right.
fn dress(out: &mut [(Vec<String>, Vec<(usize, String)>)], change: f64, rng: &mut Rng) {
    let mut seen: Vec<String> = out.iter().flat_map(|x| x.0.iter().cloned()).collect();
    seen.sort();
    seen.dedup();
    let partner: HashMap<String, String> = seen.chunks(2).filter(|c| c.len() == 2).flat_map(|c| [(c[0].clone(), c[1].clone()), (c[1].clone(), c[0].clone())]).collect();
    for (w, marks) in out.iter_mut() {
        if marks.is_empty() || w.is_empty() || rng.unit() >= change {
            continue;
        }
        for _ in 0..1 + rng.below(2) {
            match rng.below(4) {
                0 => {
                    let s = w[0].clone();
                    w.insert(0, s);
                    marks.iter_mut().for_each(|m| m.0 += 1);
                }
                1 => {
                    let i = rng.below(w.len() as u32) as usize;
                    let s = w[i].clone();
                    w.insert(i + 1, s);
                    marks.iter_mut().for_each(|m| if m.0 > i { m.0 += 1 });
                }
                2 => w.push(w[w.len() - 1].clone()),
                _ => {
                    let i = rng.below(w.len() as u32) as usize;
                    if let Some(p) = partner.get(&w[i]) {
                        w[i] = p.clone();
                    }
                }
            }
        }
    }
}

pub fn make(lines: &[Vec<String>], fam: &Family, m: &Model, signs: usize, filler: f64, seed: u64) -> Made {
    make_dressed(lines, fam, m, signs, filler, 0.0, seed)
}

/// As `make`, but `change` is the share of message words given one or two writing habits (see `dress`). `m` gives the
/// pieces and how common they are. `filler`: share of all words that carry no message; half of them are copies of a
/// word written up to 40 words earlier (one in three with one sign changed), half are made from the book's own sign
/// pairs.
pub fn make_dressed(lines: &[Vec<String>], fam: &Family, m: &Model, signs: usize, filler: f64, change: f64, seed: u64) -> Made {
    let mut rng = Rng::new(seed);
    let words: Vec<&String> = lines.iter().flatten().collect();
    // start somewhere in the book, so that seeds give different texts
    let from = rng.below((words.len() / 3).max(1) as u32) as usize;
    let nu = m.k;
    let uid: HashMap<&str, usize> = m.units.iter().enumerate().map(|(i, u)| (u.as_str(), i)).collect();
    // the key: for each plain piece, the ways to write it
    let mut key: Vec<Vec<Vec<String>>> = vec![vec![]; nu];
    if fam.kind == Kind::Parts {
        // its key has three tables: see make_parts
    } else if fam.kind == Kind::Groups {
        // 14 signs; groups of 1 to 3, no group the start of another, common letters have two groups
        let s = 14;
        let mut used: Vec<Vec<usize>> = vec![];
        let mut need: Vec<usize> = (0..nu).flat_map(|u| vec![u; if m.freq[u] > 0.08 { 2 } else { 1 }]).collect();
        rng.shuffle(&mut need);
        for u in need {
            loop {
                let len = [1, 2, 2, 2, 3, 3][rng.below(6) as usize];
                let g: Vec<usize> = (0..len).map(|_| rng.below(s) as usize).collect();
                if len == 1 && used.iter().filter(|x| x.len() == 1).count() >= 3 {
                    continue;
                }
                if used.iter().any(|x| x.starts_with(&g) || g.starts_with(x)) {
                    continue;
                }
                key[u].push(g.iter().map(|&x| sign(x)).collect());
                used.push(g);
                break;
            }
        }
    } else {
        let c: Vec<usize> = (0..nu).map(|u| if fam.kind == Kind::OneToOne { 1 } else { signs_for(m, u) }).collect();
        let mut p: Vec<usize> = (0..c.iter().sum()).collect();
        rng.shuffle(&mut p);
        let mut p = p.into_iter();
        for u in 0..nu {
            key[u] = (0..c[u]).map(|_| vec![sign(p.next().unwrap())]).collect();
        }
    }
    if fam.kind == Kind::Parts {
        return make_parts(&words, from, m, signs, filler, change, &mut rng);
    }
    let empty = uid.get(EMPTY).copied();
    // the message: words of (signs, piece)
    let mut msg: Vec<Vec<(Vec<String>, String)>> = vec![];
    let mut n = 0;
    let want = (signs as f64 * (1.0 - filler)) as usize;
    for w in words.iter().cycle().skip(from).take(words.len()) {
        if n >= want {
            break;
        }
        let mut o = vec![];
        for p in m.cut(w) {
            let Some(&u) = uid.get(p.as_str()) else { continue };
            // a word with its own sign always gets the same sign
            let i = match m.codewords.iter().position(|c| c == *w) {
                Some(i) => i,
                None => rng.below(key[u].len() as u32) as usize,
            };
            o.push((key[u][i].clone(), p));
            if let Some(e) = empty {
                if rng.below(20) == 0 {
                    o.push((key[e][rng.below(key[e].len() as u32) as usize].clone(), EMPTY.to_string()));
                }
            }
        }
        n += o.iter().map(|x| x.0.len()).sum::<usize>();
        if !o.is_empty() {
            msg.push(o);
        }
    }
    // sign pairs of the message, for the made-up filler words
    let flat: Vec<Vec<Vec<String>>> = msg.iter().map(|w| vec![w.iter().flat_map(|p| p.0.clone()).collect()]).collect();
    let b = Book::from_strings(&flat).unwrap();
    let s = b.signs.len();
    let mut pair = vec![vec![0.01; s + 1]; s + 1];
    for w in b.lines.iter().flatten() {
        let mut a = s;
        for &x in w.iter().chain(&[s as u8]) {
            pair[a][x as usize] += 1.0;
            a = x as usize;
        }
    }
    let cum: Vec<Vec<f64>> = pair.iter().map(|r| cumulative(r.iter().copied())).collect();
    let mut out: Vec<(Vec<String>, Vec<(usize, String)>)> = vec![];
    for w in &msg {
        while rng.unit() < filler {
            let mut v = vec![];
            if rng.unit() < 0.5 && !out.is_empty() {
                v = out[out.len() - 1 - rng.below(out.len().min(40) as u32) as usize].0.clone();
                if rng.below(3) == 0 {
                    let i = rng.below(v.len() as u32) as usize;
                    v[i] = b.signs[rng.below(s as u32) as usize].clone();
                }
            } else {
                let mut a = s;
                while v.len() < 12 {
                    let x = rng.draw(&cum[a]);
                    if x == s {
                        if v.is_empty() {
                            continue;
                        }
                        break;
                    }
                    v.push(b.signs[x].clone());
                    a = x;
                }
            }
            out.push((v, vec![]));
        }
        let (mut t, mut c) = (vec![], vec![]);
        for (g, p) in w {
            t.push((c.len(), p.clone()));
            c.extend(g.clone());
        }
        out.push((c, t));
    }
    dress(&mut out, change, &mut rng);
    // lines of ten words; when spaces mean nothing they are put in afresh, every 2 to 7 signs
    let (mut raw, mut truth) = (vec![], vec![]);
    for l in out.chunks(10) {
        let (mut t, mut at) = (vec![], 0);
        for (w, x) in l {
            t.extend(x.iter().map(|(p, u)| (at + p, u.clone())));
            at += w.len();
        }
        truth.push(t);
        let mut ws: Vec<Vec<String>> = l.iter().map(|x| x.0.clone()).collect();
        if !fam.spaced {
            let all = ws.concat();
            let mut i = 0;
            ws = vec![];
            while i < all.len() {
                let n = (2 + rng.below(6) as usize).min(all.len() - i);
                ws.push(all[i..i + n].to_vec());
                i += n;
            }
        }
        raw.push(ws);
    }
    Made { book: Book::from_strings(&raw).unwrap(), truth, key, split: false }
}

/// Words of one or two letters: whole-word spellings, or a front and a back. Two or three spellings for each letter in
/// each part. Fronts end and backs start in signs the other never has, so that the cut can be found.
fn make_parts(words: &[&String], from: usize, m: &Model, signs: usize, filler: f64, change: f64, rng: &mut Rng) -> Made {
    let mut spell = |first: &[usize], rest: &[usize]| -> Vec<Vec<Vec<String>>> {
        let mut used: Vec<Vec<usize>> = vec![];
        (0..m.k)
            .map(|u| {
                (0..if m.freq[u] > 0.05 { 3 } else { 2 })
                    .map(|_| loop {
                        let mut g = vec![first[rng.below(first.len() as u32) as usize]];
                        (0..rng.below(3)).for_each(|_| g.push(rest[rng.below(rest.len() as u32) as usize]));
                        if !used.contains(&g) {
                            used.push(g.clone());
                            break g.into_iter().map(sign).collect();
                        }
                    })
                    .collect()
            })
            .collect()
    };
    let (a, b): (Vec<usize>, Vec<usize>) = ((0..8).collect(), (7..15).collect());
    let (front, back, whole) = (spell(&a, &a), spell(&b, &b), spell(&b, &a));
    let mut text = vec![];
    for w in words.iter().cycle().skip(from).take(words.len()) {
        text.extend(m.cut(w).iter().filter_map(|p| m.units.iter().position(|u| u == p)));
    }
    let mut out: Vec<(Vec<String>, Vec<(usize, String)>)> = vec![];
    let (mut i, mut n) = (0, 0);
    while n < signs && i + 1 < text.len() {
        if rng.unit() < filler && !out.is_empty() {
            // filler here is a clerk copying a word written up to 40 words earlier
            let w = out[out.len() - 1 - rng.below(out.len().min(40) as u32) as usize].0.clone();
            n += w.len();
            out.push((w, vec![]));
            continue;
        }
        // two words in three hold two letters
        let two = rng.below(3) < 2;
        let mut pick = |t: &[Vec<Vec<String>>], u: usize| t[u][rng.below(t[u].len() as u32) as usize].clone();
        let (u, v) = (text[i], text[i + 1]);
        let (w, t);
        if two {
            let f = pick(&front, u);
            t = vec![(0, m.units[u].clone()), (f.len(), m.units[v].clone())];
            w = [f, pick(&back, v)].concat();
            i += 2;
        } else {
            t = vec![(0, m.units[u].clone())];
            w = pick(&whole, u);
            i += 1;
        }
        n += w.len();
        out.push((w, t));
    }
    dress(&mut out, change, rng);
    let (mut raw, mut truth) = (vec![], vec![]);
    for l in out.chunks(10) {
        let (mut t, mut at) = (vec![], 0);
        for (w, x) in l {
            t.extend(x.iter().map(|(p, u)| (at + p, u.clone())));
            at += w.len();
        }
        truth.push(t);
        raw.push(l.iter().map(|x| x.0.clone()).collect::<Vec<_>>());
    }
    // a name written into a herbal is spelled with whole words only
    Made { book: Book::from_strings(&raw).unwrap(), truth, key: whole, split: true }
}

/// A made-up herbal: pages of four lines, each with a drawing. On a share `right` of the pages the drawing's true name
/// stands twice in the text and in the page's name list; on the other pages the text has no name and the list is
/// wrong. Every list also holds the names of one more, wrong, thing. `things`: for each thing, its names, the one
/// used by the book's own language first.
pub fn herbal(m: &Made, model: &Model, things: &[Hint], right: f64, rng: &mut Rng) -> (Made, Vec<usize>, Vec<Hint>) {
    let mut raw: Vec<Vec<Vec<String>>> = m.book.lines.iter().map(|l| l.iter().map(|w| w.iter().map(|&x| m.book.signs[x as usize].clone()).collect()).collect()).collect();
    let mut truth = m.truth.clone();
    let page_of: Vec<usize> = (0..raw.len()).map(|i| i / 4).collect();
    let pages = page_of.last().unwrap() + 1;
    let mut order: Vec<usize> = (0..pages).map(|i| i % things.len()).collect();
    rng.shuffle(&mut order);
    // exactly the wanted share, spread evenly over searched and left-out pages
    let mut bank = vec![];
    for p in 0..pages {
        let q = p / 2;
        let is_right = ((q + 1) as f64 * right).floor() > (q as f64 * right).floor();
        let real = order[p];
        let other = |rng: &mut Rng| (real + 1 + rng.below(things.len() as u32 - 1) as usize) % things.len();
        let mut list = things[if is_right { real } else { other(rng) }].clone();
        list.extend(things[other(rng)].clone());
        bank.push(list);
        if !is_right {
            continue;
        }
        let lines: Vec<usize> = (0..raw.len()).filter(|&i| page_of[i] == p).collect();
        for i in [lines[0], lines[lines.len() - 1]] {
            let mut at: usize = raw[i].iter().map(|w| w.len()).sum();
            let mut word = vec![];
            for piece in model.cut(&things[real][0].0) {
                let Some(u) = model.units.iter().position(|x| *x == piece) else { continue };
                let g = m.key[u][rng.below(m.key[u].len() as u32) as usize].clone();
                truth[i].push((at, piece));
                at += g.len();
                if m.split {
                    raw[i].push(g);
                } else {
                    word.extend(g);
                }
            }
            if !word.is_empty() {
                raw[i].push(word);
            }
        }
    }
    (Made { book: Book::from_strings(&raw).unwrap(), truth, key: m.key.clone(), split: m.split }, page_of, bank)
}

/// Share of the message's pieces, on the kept-back lines, read right and in the right place.
pub fn right(truth: &[Vec<(usize, String)>], r: &[Vec<(usize, String)>], half: &[bool]) -> f64 {
    let (mut ok, mut n) = (0, 0);
    for i in (0..truth.len()).filter(|&i| !half[i]) {
        let got: HashMap<usize, &str> = r[i].iter().map(|x| (x.0, x.1.as_str())).collect();
        n += truth[i].len();
        ok += truth[i].iter().filter(|(p, u)| got.get(p) == Some(&u.as_str())).count();
    }
    ok as f64 / n.max(1) as f64
}
