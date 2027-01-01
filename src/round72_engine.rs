// Round 72 engine: every combination of cutting choices (the grid) on one or more books read from STDIN, the onion of bits left per
// original sign for each chunking, and fast keys on the best chunkings. Standard library only. Threads by --threads.
// Reads the book ONLY from STDIN (never from a file) and writes only figures: one JSON line per (book, chunking), never units or text.
// Files it reads: the spec file (--spec) and the language tables (--tables DIR), which hold no book text.
// Built by src/round72_chunks.py (python -X utf8 -I src/round72_chunks.py engine-build). Format and figures: work/ROUND72-ENGINE.md.
#[path = "round72_chunks.rs"]
#[allow(dead_code, unused_variables, unused_mut)]
mod ch;

use std::collections::{HashMap, HashSet};
use std::hash::{BuildHasherDefault, Hasher};
use std::io::{self, BufRead, Write};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};

// ------------------------------------------------------------------ small tools
#[derive(Default)]
struct IdH(u64);
impl Hasher for IdH {
    fn finish(&self) -> u64 { self.0 }
    fn write(&mut self, b: &[u8]) { for &x in b { self.0 = (self.0 ^ x as u64).wrapping_mul(0x100000001b3); } }
    fn write_u64(&mut self, x: u64) { self.0 = (x ^ (x >> 31)).wrapping_mul(0x9E3779B97F4A7C15); }
    fn write_u32(&mut self, x: u32) { self.write_u64(x as u64) }
    fn write_usize(&mut self, x: usize) { self.write_u64(x as u64) }
}
type FMap<K, V> = HashMap<K, V, BuildHasherDefault<IdH>>;
fn fmap<K, V>() -> FMap<K, V> { HashMap::with_hasher(BuildHasherDefault::<IdH>::default()) }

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
fn hstr(s: &str) -> u64 { let mut h = IdH(0xcbf29ce484222325); h.write(s.as_bytes()); h.0 }
fn jstr(s: &str) -> String { s.replace('\\', "\\\\").replace('"', "\\\"") }
fn r4(x: f64) -> String { if x.is_finite() { format!("{:.4}", x) } else { "null".into() } }

// ------------------------------------------------------------------ the book as read from STDIN
#[derive(Clone)]
struct Line { kind: i32, words: Vec<Vec<i32>>, gaps: Vec<(f32, bool)>, hard: Vec<f32>, xy: Vec<(f32, f32)> }
#[derive(Clone)]
struct Page { id: i32, style: i32, sheet: i32, section: i32, mark: i32, lines: Vec<Line> }
#[derive(Clone)]
struct Book { name: String, pages: Vec<Page>, truth: Option<Vec<bool>>, tkey: Vec<(Vec<i32>, char)>, has_hard: bool, has_gaps: bool, has_unsure: bool }

fn read_books() -> Vec<Book> {
    let stdin = io::stdin();
    let mut books = vec![];
    let mut cur: Option<Book> = None;
    let word = |w: &str| -> Vec<i32> { w.split('.').filter(|x| !x.is_empty()).map(|x| x.parse::<i32>().expect("sign must be a small integer")).collect() };
    for line in stdin.lock().lines() {
        let line = line.expect("stdin");
        let t = line.trim();
        if t.is_empty() || t.starts_with('#') { continue; }
        let mut it = t.split_whitespace();
        let tag = it.next().unwrap();
        match tag {
            "B" => { cur = Some(Book { name: it.collect::<Vec<_>>().join(" "), pages: vec![], truth: None, tkey: vec![], has_hard: false, has_gaps: false, has_unsure: false }); }
            "P" => {
                let v: Vec<i32> = it.map(|x| x.parse().unwrap_or(0)).collect();
                let b = cur.as_mut().expect("P before B");
                b.pages.push(Page { id: v[0], style: *v.get(1).unwrap_or(&0), sheet: *v.get(2).unwrap_or(&0), section: *v.get(3).unwrap_or(&0), mark: *v.get(4).unwrap_or(&0), lines: vec![] });
            }
            "L" => {
                let kind: i32 = it.next().unwrap_or("0").parse().unwrap_or(0);
                let words: Vec<Vec<i32>> = it.map(word).filter(|w| !w.is_empty()).collect();
                let b = cur.as_mut().expect("L before B");
                let n = words.len();
                b.pages.last_mut().expect("L before P").lines.push(Line { kind, words, gaps: vec![(1.0, false); n.saturating_sub(1)], hard: vec![], xy: vec![] });
            }
            "G" => {
                let b = cur.as_mut().unwrap();
                let ln = b.pages.last_mut().unwrap().lines.last_mut().unwrap();
                let g: Vec<(f32, bool)> = it.map(|x| { let mut p = x.split(':'); (p.next().unwrap().parse().unwrap_or(1.0), p.next().map_or(false, |u| u == "1")) }).collect();
                assert!(g.len() == ln.gaps.len(), "G needs one width per space");
                if g.iter().any(|x| x.1) { b.has_unsure = true; }
                ln.gaps = g;
                b.has_gaps = true;
            }
            "H" => {
                let b = cur.as_mut().unwrap();
                let ln = b.pages.last_mut().unwrap().lines.last_mut().unwrap();
                ln.hard = it.map(|x| x.parse().unwrap_or(0.0)).collect();
                assert!(ln.hard.len() == ln.words.len(), "H needs one figure per word");
                b.has_hard = true;
            }
            "X" => {
                let b = cur.as_mut().unwrap();
                let ln = b.pages.last_mut().unwrap().lines.last_mut().unwrap();
                ln.xy = it.map(|x| { let mut p = x.split(':'); (p.next().unwrap().parse().unwrap_or(0.5), p.next().map_or(0.5, |y| y.parse().unwrap_or(0.5))) }).collect();
                assert!(ln.xy.len() == ln.words.len(), "X needs one place per word");
            }
            "T" => { let b = cur.as_mut().unwrap(); b.truth = Some(it.next().unwrap_or("").bytes().map(|c| c == b'1').collect()); }
            "K" => {
                let b = cur.as_mut().unwrap();
                let l = it.next().unwrap().chars().next().unwrap();
                b.tkey.push((word(it.next().unwrap()), l));
            }
            "E" => { if let Some(b) = cur.take() { books.push(b); } }
            _ => panic!("unknown line tag {}", tag),
        }
    }
    if let Some(b) = cur.take() { books.push(b); }
    books
}

// ------------------------------------------------------------------ the spec
struct Spec {
    threads: usize, subsets: Vec<String>, orders: Vec<String>, order_only_with_all: bool, firsts: Vec<String>, styles: Vec<String>,
    spaces: Vec<String>, sources: Vec<String>, lines: Vec<bool>, markers: Vec<i32>, markers_auto: usize, pairs_top: usize, class: Vec<i32>,
    fuse: Vec<(i32, i32)>, fuse_axis: bool, surprise: Vec<f64>, learned: Vec<f64>, unforced: Vec<f64>, gapkeep: Vec<f64>,
    st2_near: f64, st2_top: usize, st2_random: f64, st2_rmax: usize, langs: Vec<String>, keys: bool, fast_moves: usize, shuffles: usize,
    beam_k: usize, beam_random: usize, beam_rounds: usize, beam_gain: f64, round0: Vec<String>, round0_lines: bool, final_keys: usize, round_keys: usize, order_neighbours: usize, count_restarts: usize, run_keys: bool, templates: Vec<String>, tpl_margin: f64, tpl_keys: usize, mix: bool, mix_tmax: usize, mix_restarts: usize, mix_cost: f64,
}
fn list(s: &str) -> Vec<String> { s.split(',').map(|x| x.trim().to_string()).filter(|x| !x.is_empty()).collect() }
fn nums<T: std::str::FromStr>(s: &str) -> Vec<T> { list(s).iter().filter_map(|x| x.parse().ok()).collect() }
fn read_spec(path: Option<&str>) -> Spec {
    let mut s = Spec {
        threads: 4, subsets: list("all,hard1/2,hard1/3,hard1/4,easy1/2,hardruns"), orders: list("page,reversed,pairs,period3,period4,period5"),
        order_only_with_all: true, firsts: list("kept,linefirst,firstline,both"), styles: list("both,each"),
        spaces: list("removed,kept,unforced,gaps,sure"), sources: list("none,single,fixed,markers,pairs,class,surprise,learned"), lines: vec![true, false],
        markers: vec![], markers_auto: 8, pairs_top: 5, class: vec![], fuse: vec![], fuse_axis: true, surprise: vec![0.2, 0.35, 0.5],
        learned: vec![-2.0, 0.0, 2.0], unforced: vec![0.9, 0.99], gapkeep: vec![0.25, 0.5, 0.75], st2_near: 0.25, st2_top: 120, st2_random: 0.1,
        st2_rmax: 40, langs: list("latin,short,italian,german"), keys: true, fast_moves: 20000, shuffles: 3,
        beam_k: 48, beam_random: 8, beam_rounds: 12, beam_gain: 0.01, round0: vec![], round0_lines: true, final_keys: 10, round_keys: 3, order_neighbours: 6, count_restarts: 64, run_keys: true, templates: list("count,lines,grid,learned"), tpl_margin: 0.02, tpl_keys: 5, mix: true, mix_tmax: 8, mix_restarts: 3, mix_cost: 0.01,
    };
    if let Some(p) = path {
        let text = std::fs::read_to_string(p).expect("spec file");
        for raw in text.lines() {
            let l = raw.split('#').next().unwrap().trim();
            if l.is_empty() { continue; }
            let (k, v) = l.split_once('=').expect("spec lines are key = value");
            let (k, v) = (k.trim(), v.trim());
            match k {
                "threads" => s.threads = v.parse().unwrap(),
                "subsets" => s.subsets = list(v),
                "orders" => s.orders = list(v),
                "order_only_with_all" => s.order_only_with_all = v == "1",
                "firsts" => s.firsts = list(v),
                "styles" => s.styles = list(v),
                "spaces" => s.spaces = list(v),
                "sources" => s.sources = list(v),
                "lines" => s.lines = list(v).iter().map(|x| x == "break").collect(),
                "markers" => { if let Some(n) = v.strip_prefix("auto") { s.markers_auto = n.trim().parse().unwrap(); s.markers.clear(); } else { s.markers = nums(v); s.markers_auto = 0; } }
                "pairs_top" => s.pairs_top = v.parse().unwrap(),
                "class" => s.class = nums(v),
                "fuse" => s.fuse = list(v).iter().map(|x| { let (a, b) = x.split_once(':').unwrap(); (a.parse().unwrap(), b.parse().unwrap()) }).collect(),
                "fuse_axis" => s.fuse_axis = v == "1",
                "surprise" => s.surprise = nums(v),
                "learned" => s.learned = nums(v),
                "unforced" => s.unforced = nums(v),
                "gapkeep" => s.gapkeep = nums(v),
                "stage2_near" => s.st2_near = v.parse().unwrap(),
                "stage2_top" => s.st2_top = v.parse().unwrap(),
                "stage2_random" => s.st2_random = v.parse().unwrap(),
                "stage2_random_max" => s.st2_rmax = v.parse().unwrap(),
                "langs" => s.langs = list(v),
                "keys" => s.keys = v == "1",
                "fast_moves" => s.fast_moves = v.parse().unwrap(),
                "shuffles" => s.shuffles = v.parse().unwrap(),
                "beam_k" => s.beam_k = v.parse().unwrap(),
                "beam_random" => s.beam_random = v.parse().unwrap(),
                "beam_rounds" => s.beam_rounds = v.parse().unwrap(),
                "beam_gain" => s.beam_gain = v.parse().unwrap(),
                "round0_layers" => s.round0 = list(v),
                "round0_lines" => s.round0_lines = v == "1",
                "final_keys" => s.final_keys = v.parse().unwrap(),
                "round_keys" => s.round_keys = v.parse().unwrap(),
                "order_neighbours" => s.order_neighbours = v.parse().unwrap(),
                "count_restarts" => s.count_restarts = v.parse().unwrap(),
                "run_keys" => s.run_keys = v == "1",
                "templates" => s.templates = list(v),
                "template_margin" => s.tpl_margin = v.parse().unwrap(),
                "template_keys" => s.tpl_keys = v.parse().unwrap(),
                "mixtures" => s.mix = v == "1",
                "mixture_max" => s.mix_tmax = v.parse().unwrap(),
                "mixture_restarts" => s.mix_restarts = v.parse().unwrap(),
                "mixture_cost" => s.mix_cost = v.parse().unwrap(),
                _ => panic!("unknown spec key {}", k),
            }
        }
    }
    s
}

// ------------------------------------------------------------------ a stream of signs (after the stream axes)
struct St {
    sign: Vec<i32>, page: Vec<i32>, style: Vec<i32>, sheet: Vec<i32>, line: Vec<i32>, spb: Vec<bool>, gap: Vec<f32>, unsure: Vec<bool>, ls: Vec<bool>, ps: Vec<bool>,
    odd: Vec<bool>, place: Vec<usize>, k: usize, npages: usize, n: usize,
}
impl St {
    fn ok(&self) -> bool { self.n >= 2000 && self.odd.iter().any(|&x| x) && self.odd.iter().any(|&x| !x) }
}

#[derive(Clone)]
struct SDef { fuse: bool, style: String, subset: String, order: String, first: String, tpl: Option<usize>, tname: String }
impl SDef { fn name(&self) -> String { format!("{} | {} | {} | {} | {}{}", if self.fuse { "fused" } else { "unfused" }, self.style, self.subset, self.order, self.first, if self.tpl.is_some() { format!(" | template {}", self.tname) } else { String::new() }) } }

fn perms(p: usize) -> Vec<Vec<usize>> {
    let mut out = vec![];
    let mut a: Vec<usize> = (0..p).collect();
    fn rec(k: usize, a: &mut Vec<usize>, out: &mut Vec<Vec<usize>>) {
        if k == a.len() { out.push(a.clone()); return; }
        for i in k..a.len() { a.swap(k, i); rec(k + 1, a, out); a.swap(k, i); }
    }
    rec(0, &mut a, &mut out);
    out.sort();
    out.retain(|x| x.iter().enumerate().any(|(i, &v)| i != v));
    out
}
fn order_names(spec: &Spec) -> Vec<String> {
    let mut out = vec![];
    for o in &spec.orders {
        match o.as_str() {
            "page" | "reversed" | "pairs" => out.push(o.clone()),
            x if x.starts_with("period") => { let p: usize = x[6..].parse().unwrap(); for q in perms(p) { out.push(format!("period{}:{}", p, q.iter().map(|d| d.to_string()).collect::<String>())); } }
            _ => panic!("unknown order {}", o),
        }
    }
    out
}
fn apply_order(o: &str, n: usize) -> Vec<usize> {
    let block = |perm: &[usize]| -> Vec<usize> {
        let p = perm.len();
        let mut out = Vec::with_capacity(n);
        let mut s = 0;
        while s < n { if s + p <= n { for &i in perm { out.push(s + i); } } else { for i in s..n { out.push(i); } } s += p; }
        out
    };
    match o {
        "page" => (0..n).collect(),
        "reversed" => (0..n).rev().collect(),
        "pairs" => block(&[1, 0]),
        x => { let perm: Vec<usize> = x.split(':').nth(1).unwrap().bytes().map(|b| (b - b'0') as usize).collect(); block(&perm) }
    }
}

fn stream_defs(book: &Book, spec: &Spec, tpls: &[Tpl]) -> Vec<SDef> {
    let mut styles: Vec<i32> = book.pages.iter().map(|p| p.style).collect();
    styles.sort(); styles.dedup();
    let mut sty = vec![];
    for s in &spec.styles { if s == "both" { sty.push("both".to_string()); } else if s == "each" && styles.len() > 1 { for x in &styles { sty.push(format!("style{}", x)); } } }
    let fuses: Vec<bool> = if spec.fuse.is_empty() { vec![false] } else if spec.fuse_axis { vec![false, true] } else { vec![true] };
    let mut subsets = spec.subsets.clone();
    if !book.has_hard && false { subsets.truncate(1); }
    let mut out = vec![];
    for &f in &fuses {
        for s in &sty {
            for o in order_names(spec) {
                for sub in &subsets {
                    for fi in &spec.firsts {
                        if spec.order_only_with_all && o != "page" && (sub != "all" || fi != "kept") { continue; }
                        out.push(SDef { fuse: f, style: s.clone(), subset: sub.clone(), order: o.clone(), first: fi.clone(), tpl: None, tname: String::new() });
                    }
                }
            }
        }
    }
    // position templates: only with the plain stream (unfused, all pages, all words, page order, first signs kept)
    for (i, t) in tpls.iter().enumerate() { out.push(SDef { fuse: false, style: "both".into(), subset: "all".into(), order: "page".into(), first: "kept".into(), tpl: Some(i), tname: t.name.clone() }); }
    out
}

fn fuse_word(w: &[i32], fuse: &[(i32, i32)], base: i32) -> Vec<i32> {
    let mut out = Vec::with_capacity(w.len());
    let mut i = 0;
    while i < w.len() {
        if i + 1 < w.len() { if let Some(j) = fuse.iter().position(|&(a, b)| a == w[i] && b == w[i + 1]) { out.push(base + j as i32); i += 2; continue; } }
        out.push(w[i]); i += 1;
    }
    out
}

/// word hardness for the subset axis: the main session's H figures, else mean bits per sign under the two-signs-back table of the odd pages
fn hardness(book: &Book) -> Vec<Vec<Vec<f32>>> {
    if book.has_hard { return book.pages.iter().map(|p| p.lines.iter().map(|l| l.hard.clone()).collect()).collect(); }
    let (mut sign, mut pg, mut tr) = (vec![], vec![], vec![]);
    for (pi, p) in book.pages.iter().enumerate() { for l in &p.lines { for w in &l.words { for &s in w { sign.push(s); pg.push(pi as i32); tr.push((pi % 2 == 1) as u8); } } } }
    let k = sign.iter().map(|&x| x as usize + 1).max().unwrap_or(1);
    let mut out_s = vec![0.0f64; sign.len()];
    unsafe { ch::surprisal(sign.len(), sign.as_ptr(), pg.as_ptr(), tr.as_ptr(), k, out_s.as_mut_ptr()); }
    let mut i = 0;
    book.pages.iter().map(|p| p.lines.iter().map(|l| l.words.iter().map(|w| { let m = w.len(); let x = out_s[i..i + m].iter().sum::<f64>() / m.max(1) as f64; i += m; x as f32 }).collect()).collect()).collect()
}

/// the signs of the book, in order, with their place in the untouched book (for truth flags)
fn make_stream(book: &Book, d: &SDef, spec: &Spec, hard: &[Vec<Vec<f32>>], thr: &HashMap<String, f32>, base_k: i32, tpls: &[Tpl]) -> (St, Vec<usize>) {
    let mut gw_next = 0usize;
    let mut s = St { sign: vec![], page: vec![], style: vec![], sheet: vec![], line: vec![], spb: vec![], gap: vec![], unsure: vec![], ls: vec![], ps: vec![], odd: vec![], place: vec![], k: 0, npages: book.pages.len(), n: 0 };
    let mut places = vec![];
    let mut origin = 0usize;
    let mut lid = 0i32;
    for (pi, p) in book.pages.iter().enumerate() {
        let keep_page = d.style == "both" || d.style == format!("style{}", p.style);
        let mut first_sign_of_page = true;
        for (li, l) in p.lines.iter().enumerate() {
            let starts: Vec<usize> = l.words.iter().scan(origin, |o, w| { let x = *o; *o += w.len(); Some(x) }).collect();
            origin += l.words.iter().map(|w| w.len()).sum::<usize>();
            let gw0 = gw_next; gw_next += l.words.len();
            if !keep_page { continue; }
            if (d.first == "firstline" || d.first == "both") && li == 0 { continue; }
            let mut idx: Vec<usize> = (0..l.words.len()).collect();
            if let Some(t) = d.tpl { let keep = &tpls[t].keep; idx.retain(|&w| keep[gw0 + w]); }
            if d.subset != "all" {
                let h = &hard[pi][li];
                let t = thr[&d.subset];
                idx = match d.subset.as_str() {
                    "easy1/2" => idx.into_iter().filter(|&w| h[w] < t).collect(),
                    "hardruns" => { let hot: Vec<bool> = h.iter().map(|&x| x >= t).collect(); idx.into_iter().filter(|&w| hot[w] && ((w > 0 && hot[w - 1]) || (w + 1 < hot.len() && hot[w + 1]))).collect() }
                    _ => idx.into_iter().filter(|&w| h[w] >= t).collect(),
                };
            }
            let o = apply_order(&d.order, idx.len());
            let idx: Vec<usize> = o.iter().map(|&j| idx[j]).collect();
            let mut first_in_line = true;
            for (wj, &w) in idx.iter().enumerate() {
                let word = if d.fuse { fuse_word(&l.words[w], &spec.fuse, base_k) } else { l.words[w].clone() };
                let orig_places: Vec<usize> = if d.fuse { let mut v = vec![]; let mut q = starts[w]; let raw = &l.words[w]; let mut i = 0; while i < raw.len() { v.push(q); if i + 1 < raw.len() && spec.fuse.iter().any(|&(a, b)| a == raw[i] && b == raw[i + 1]) { i += 2; q += 2; } else { i += 1; q += 1; } } v } else { (starts[w]..starts[w] + word.len()).collect() };
                for (ci, &x) in word.iter().enumerate() {
                    if (d.first == "linefirst" || d.first == "both") && wj == 0 && ci == 0 { continue; }
                    let space_before = ci == 0 && !first_in_line;
                    // the width of the space before this word: only meaningful when the words stand in page order and none was left out
                    let (gw, un) = if space_before && w > 0 { l.gaps[w - 1] } else { (f32::NAN, false) };
                    s.sign.push(x); s.page.push(pi as i32); s.style.push(p.style); s.sheet.push(p.sheet); s.line.push(lid);
                    s.spb.push(space_before); s.gap.push(if space_before { gw } else { f32::NAN }); s.unsure.push(un);
                    s.ls.push(first_in_line); s.ps.push(first_sign_of_page); s.odd.push(pi % 2 == 1);
                    places.push(orig_places[ci]);
                    first_in_line = false; first_sign_of_page = false;
                }
            }
            lid += 1;
        }
    }
    s.n = s.sign.len();
    s.k = s.sign.iter().map(|&x| x as usize + 1).max().unwrap_or(1);
    // place of each sign's unit-start candidates is not needed; keep line-place of signs for nothing
    (s, places)
}

// ------------------------------------------------------------------ position templates (a grille: only the words under the holes are content)
struct Tpl { name: String, keep: Vec<bool>, kind: u8, base: usize }   // kind 0 the template, 1 the same number of words at random, 2 the words not kept

struct WordAt { page: usize, li: usize, wi: usize, n: usize, para: usize, x: f32, y: f32, verso: bool, turn: usize, id: u64, first: i32, last: i32, mid: i32 }

fn word_places(book: &Book) -> Vec<WordAt> {
    let mut out = vec![];
    // a page's place on its sheet: its rank among the pages with the same sheet number, in book order
    let mut seen: HashMap<i32, usize> = HashMap::new();
    for (pi, p) in book.pages.iter().enumerate() {
        let turn = { let c = seen.entry(p.sheet).or_insert(0); let t = *c % 4; *c += 1; t };
        let maxc = p.lines.iter().map(|l| l.words.iter().map(|w| w.len() + 1).sum::<usize>()).max().unwrap_or(1).max(1) as f32;
        let nl = p.lines.len().max(1) as f32;
        let mut para = 0;
        for (li, l) in p.lines.iter().enumerate() {
            let mut pos = 0usize;
            for (wi, w) in l.words.iter().enumerate() {
                let (x, y) = if !l.xy.is_empty() { l.xy[wi] } else { ((pos as f32 + w.len() as f32 / 2.0) / maxc, (li as f32 + 0.5) / nl) };
                pos += w.len() + 1;
                let mut h = IdH(0xcbf29ce484222325); for &s in w { h.write_u64(s as u64 ^ h.0); }
                out.push(WordAt { page: pi, li, wi, n: l.words.len(), para, x, y, verso: pi % 2 == 1, turn, id: h.0 ^ w.len() as u64,
                                  first: w[0], last: *w.last().unwrap(), mid: if w.len() >= 3 { w[w.len() / 2] } else { -1 } });
                para += 1;
            }
        }
    }
    out
}

fn cell(w: &WordAt, cols: usize, rows: usize, var: usize) -> (usize, usize) {
    let (mut x, mut y) = (w.x.clamp(0.0, 0.9999), w.y.clamp(0.0, 0.9999));
    if var == 1 && w.verso { x = 0.9999 - x; }
    if var == 2 { let (a, b) = match w.turn { 1 => (y, 0.9999 - x), 2 => (0.9999 - x, 0.9999 - y), 3 => (0.9999 - y, x), _ => (x, y) }; x = a; y = b; }
    ((x * cols as f32) as usize, (y * rows as f32) as usize)
}

/// learned card: cells = place in line (1..8, 9 and on) x line number mod 2; the set of cells whose kept words foretell each other best,
/// learned on odd pages (counted on pages 1, 5, 9, ..., judged on pages 3, 7, 11, ...), adding or removing one cell at a time
fn learned_card(ws: &[WordAt]) -> Vec<bool> {
    let cellof = |w: &WordAt| w.wi.min(8) * 2 + (w.li % 2);
    let nc = 18;
    let score = |on: &[bool]| -> f64 {
        let (mut c1, mut c2, mut cv): (FMap<u64, f64>, FMap<(u64, u64), f64>, FMap<u64, f64>) = (fmap(), fmap(), fmap());
        let mut tot = 0.0;
        let mut prev: Option<(usize, u64)> = None;
        for w in ws { if w.page % 4 != 1 || !on[cellof(w)] { continue; }
            *c1.entry(w.id).or_default() += 1.0; tot += 1.0;
            if let Some((pg, pid)) = prev { if pg == w.page { *c2.entry((pid, w.id)).or_default() += 1.0; *cv.entry(pid).or_default() += 1.0; } }
            prev = Some((w.page, w.id)); }
        let (mut gain, mut n) = (0.0, 0.0);
        prev = None;
        for w in ws { if w.page % 4 != 3 || !on[cellof(w)] { continue; }
            if let Some((pg, pid)) = prev { if pg == w.page {
                let p1 = (c1.get(&w.id).unwrap_or(&0.0) + 0.5) / (tot + 0.5 * 1000.0);
                let p2 = (c2.get(&(pid, w.id)).unwrap_or(&0.0) + 5.0 * p1) / (cv.get(&pid).unwrap_or(&0.0) + 5.0);
                gain += (p2 / p1).log2(); n += 1.0; } }
            prev = Some((w.page, w.id)); }
        if n < 200.0 { f64::NEG_INFINITY } else { gain / n }
    };
    let mut on = vec![true; nc];
    let mut best = score(&on);
    for _ in 0..30 {
        let mut step: Option<(usize, f64)> = None;
        for c in 0..nc { on[c] = !on[c]; let v = score(&on); on[c] = !on[c]; if v > best + 1e-4 && step.map_or(true, |s| v > s.1) { step = Some((c, v)); } }
        match step { Some((c, v)) => { on[c] = !on[c]; best = v; } None => break }
    }
    ws.iter().map(|w| on[cellof(w)]).collect()
}

fn templates(book: &Book, spec: &Spec) -> Vec<Tpl> {
    let ws = word_places(book);
    let nw = ws.len();
    let mut cand: Vec<(String, Vec<bool>)> = vec![];
    let on = |x: &str| spec.templates.iter().any(|t| t == x);
    if on("count") {
        for m in 1u32..255 { cand.push((format!("line start mask {:08b}", m), ws.iter().map(|w| w.wi < 8 && (m >> w.wi) & 1 == 1).collect())); }
        for m in 1u32..255 { cand.push((format!("line end mask {:08b}", m), ws.iter().map(|w| { let r = w.n - 1 - w.wi; r < 8 && (m >> r) & 1 == 1 }).collect())); }
        for p in 2..=8usize { for o in 0..p {
            cand.push((format!("every {} from {} in line", p, o + 1), ws.iter().map(|w| w.wi % p == o).collect()));
            cand.push((format!("every {} from {} in paragraph", p, o + 1), ws.iter().map(|w| w.para % p == o).collect()));
        } }
    }
    if on("lines") {
        for p in 2..=8usize { for r in 0..p {
            cand.push((format!("line {} of every {}", r + 1, p), ws.iter().map(|w| w.li % p == r).collect()));
            for q in 2..=3usize { for o in 0..q {
                cand.push((format!("line {} of every {}, word {} of every {}", r + 1, p, o + 1, q), ws.iter().map(|w| w.li % p == r && w.wi % q == o).collect()));
            } }
        } }
    }
    if on("grid") {
        for &c in &[3usize, 4, 6, 8, 12] { for &r in &[2usize, 3, 4, 6, 8, 12] { for var in 0..3usize {
            let vn = ["same on every page", "mirrored on verso", "turned by place on sheet"][var];
            for i in 0..c { cand.push((format!("grid {}x{} column {} ({})", c, r, i + 1, vn), ws.iter().map(|w| cell(w, c, r, var).0 == i).collect())); }
            for j in 0..r { cand.push((format!("grid {}x{} row {} ({})", c, r, j + 1, vn), ws.iter().map(|w| cell(w, c, r, var).1 == j).collect())); }
            for par in 0..2usize { cand.push((format!("grid {}x{} checks {} ({})", c, r, par + 1, vn), ws.iter().map(|w| { let (a, b) = cell(w, c, r, var); (a + b) % 2 == par }).collect())); }
        } } }
    }
    if on("learned") { cand.push(("learned card".into(), learned_card(&ws))); }
    // prune: the same set of words, or too few or too many kept
    let mut seen: HashSet<u64> = HashSet::new();
    let mut out = vec![];
    let mut rng = Rng(hstr(&book.name) ^ 0x6e11);
    for (name, keep) in cand {
        let k = keep.iter().filter(|&&x| x).count();
        if k * 10 < nw || k * 10 > nw * 9 { continue; }
        let mut h = IdH(0x84222325); for (i, &x) in keep.iter().enumerate() { if x { h.write_u64(i as u64 ^ h.0); } }
        if !seen.insert(h.0) { continue; }
        let base = out.len();
        let mut rnd = vec![false; nw]; let mut ix: Vec<usize> = (0..nw).collect();
        for i in 0..k { let r = i + rng.below(nw - i); ix.swap(i, r); rnd[ix[i]] = true; }
        let comp: Vec<bool> = keep.iter().map(|&x| !x).collect();
        out.push(Tpl { name: name.clone(), keep, kind: 0, base });
        out.push(Tpl { name: format!("{} [same number at random]", name), keep: rnd, kind: 1, base });
        out.push(Tpl { name: format!("{} [the words not kept]", name), keep: comp, kind: 2, base });
    }
    out
}

/// the reverse question (a grille as the way the text was made): does a word's first, middle or last sign depend on its place in a
/// repeating pattern of word places in the line? For each period 2..8: bits the place tells about each part, minus its mean over
/// shuffles of the words within each line.
fn grille_making(book: &Book, shuffles: usize) -> Vec<(usize, f64, f64, f64)> {
    let ws = word_places(book);
    let k = ws.iter().map(|w| w.first.max(w.last).max(w.mid) as usize + 2).max().unwrap_or(2);
    let mut rng = Rng(hstr(&book.name) ^ 0x9111);
    let part = |w: &WordAt, t: usize| -> u32 { (match t { 0 => w.first, 1 => w.mid, _ => w.last } + 1) as u32 };
    let mut out = vec![];
    for p in 2..=8usize {
        let mut figs = [0f64; 3];
        for t in 0..3 {
            let a: Vec<u32> = ws.iter().map(|w| (w.wi % p) as u32).collect();
            let b: Vec<u32> = ws.iter().map(|w| part(w, t)).collect();
            let real = mi_pairs(&a, &b, p, k);
            let mut ch = 0.0;
            for _ in 0..shuffles {
                let mut b2 = b.clone();
                let mut i = 0;
                while i < ws.len() { let mut e = i; while e < ws.len() && ws[e].page == ws[i].page && ws[e].li == ws[i].li { e += 1; } for q in (i + 1..e).rev() { let r = i + rng.below(q - i + 1); b2.swap(q, r); } i = e; }
                ch += mi_pairs(&a, &b2, p, k);
            }
            figs[t] = real - ch / shuffles.max(1) as f64;
        }
        out.push((p, figs[0], figs[1], figs[2]));
    }
    out
}

// ------------------------------------------------------------------ a finite set of templates, one per page (or line): a mixture, its chooser
/// a block is a page (or a line); it holds its words in order and the things the input carries for it
struct Block { words: Vec<usize>, train: bool, feats: Vec<u64> }
const FEATS_PAGE: [&str; 10] = ["first word", "first word class", "last word", "sheet", "place on sheet", "recto or verso", "section", "writing style", "number of lines", "page mark"];
const FEATS_LINE: [&str; 4] = ["first word", "first word class", "number in paragraph", "paragraph's first word"];

fn cell_of(family: usize, w: &WordAt) -> usize { match family { 0 => w.wi.min(8), 1 => w.li % 8, _ => { let (a, b) = cell(w, 4, 3, 0); b * 4 + a } } }
fn ncells(family: usize) -> usize { [9, 8, 12][family] }
const FAMILIES: [&str; 3] = ["count in line", "line number", "grid 4x3"];

struct Model { c1: FMap<u64, f64>, c2: FMap<(u64, u64), f64>, cv: FMap<u64, f64>, tot: f64 }
fn model_of(ws: &[WordAt], blocks: &[Block], fam: usize, masks: &[Vec<bool>], assign: &[usize]) -> Model {
    let mut m = Model { c1: fmap(), c2: fmap(), cv: fmap(), tot: 0.0 };
    for (bi, b) in blocks.iter().enumerate() { if !b.train { continue; }
        let mk = &masks[assign[bi]];
        let mut prev: Option<u64> = None;
        for &i in &b.words { let w = &ws[i]; if !mk[cell_of(fam, w)] { continue; }
            *m.c1.entry(w.id).or_default() += 1.0; m.tot += 1.0;
            if let Some(p) = prev { *m.c2.entry((p, w.id)).or_default() += 1.0; *m.cv.entry(p).or_default() += 1.0; }
            prev = Some(w.id); }
    }
    m
}
/// gain of a block under a mask: bits per kept pair that the word before tells about the next (the model's counts), and the pairs
fn block_gain(ws: &[WordAt], b: &Block, fam: usize, mk: &[bool], m: &Model) -> (f64, f64) {
    let (mut g, mut n) = (0.0, 0.0);
    let mut prev: Option<u64> = None;
    for &i in &b.words { let w = &ws[i]; if !mk[cell_of(fam, w)] { continue; }
        if let Some(p) = prev {
            let p1 = (m.c1.get(&w.id).unwrap_or(&0.0) + 0.5) / (m.tot + 500.0);
            let p2 = (m.c2.get(&(p, w.id)).unwrap_or(&0.0) + 5.0 * p1) / (m.cv.get(&p).unwrap_or(&0.0) + 5.0);
            g += (p2 / p1).log2(); n += 1.0;
        }
        prev = Some(w.id); }
    (g, n)
}
fn mean_gain(x: (f64, f64)) -> f64 { if x.1 >= 3.0 { x.0 / x.1 } else { f64::NEG_INFINITY } }

/// alternating fit of T masks on the training blocks; returns masks, the assignment of every block (test blocks: their best mask)
/// and the held-out gain (mean bits per kept pair over test blocks, each under its best mask)
fn mix_fit(ws: &[WordAt], blocks: &[Block], fam: usize, t: usize, restarts: usize, seed: u64, fixed: Option<&[Vec<bool>]>) -> (Vec<Vec<bool>>, Vec<usize>, f64) {
    let nc = ncells(fam);
    let mut best: (f64, Vec<Vec<bool>>, Vec<usize>) = (f64::NEG_INFINITY, vec![], vec![]);
    for r in 0..restarts.max(1) {
        let mut rng = Rng(seed ^ (r as u64 * 7919));
        let mut masks: Vec<Vec<bool>> = match fixed { Some(f) => f.to_vec(), None => (0..t).map(|_| (0..nc).map(|_| rng.below(3) > 0).collect()).collect() };
        let mut assign: Vec<usize> = (0..blocks.len()).map(|_| rng.below(t)).collect();
        for _it in 0..6 {
            let m = model_of(ws, blocks, fam, &masks, &assign);
            // assign every training block to the mask under which its kept words flow best
            for (bi, b) in blocks.iter().enumerate() { if !b.train { continue; }
                let mut bb = (f64::NEG_INFINITY, assign[bi]);
                for k in 0..t { let v = mean_gain(block_gain(ws, b, fam, &masks[k], &m)); if v > bb.0 { bb = (v, k); } }
                assign[bi] = bb.1; }
            if fixed.is_some() { continue; }
            // re-learn each mask from its blocks: one cell at a time, while the summed gain grows
            for k in 0..t {
                let mine: Vec<usize> = (0..blocks.len()).filter(|&bi| blocks[bi].train && assign[bi] == k).collect();
                if mine.is_empty() { continue; }
                let tot = |mk: &[bool]| -> f64 { mine.iter().map(|&bi| block_gain(ws, &blocks[bi], fam, mk, &m).0).sum() };
                let mut cur = tot(&masks[k]);
                loop {
                    let mut step: Option<(usize, f64)> = None;
                    for c in 0..nc { masks[k][c] = !masks[k][c]; if masks[k].iter().any(|&x| x) { let v = tot(&masks[k]); if v > cur + 1e-6 && step.map_or(true, |s| v > s.1) { step = Some((c, v)); } } masks[k][c] = !masks[k][c]; }
                    match step { Some((c, v)) => { masks[k][c] = !masks[k][c]; cur = v; } None => break }
                }
            }
        }
        let m = model_of(ws, blocks, fam, &masks, &assign);
        let train_obj: f64 = blocks.iter().enumerate().filter(|(_, b)| b.train).map(|(bi, b)| block_gain(ws, b, fam, &masks[assign[bi]], &m).0).sum();
        if train_obj > best.0 { best = (train_obj, masks, assign); }
    }
    let (_o, masks, mut assign) = best;
    let m = model_of(ws, blocks, fam, &masks, &assign);
    let (mut g, mut n) = (0.0, 0.0);
    for (bi, b) in blocks.iter().enumerate() { if b.train { continue; }
        let mut bb = (f64::NEG_INFINITY, 0, (0.0, 0.0));
        for k in 0..t { let x = block_gain(ws, b, fam, &masks[k], &m); let v = mean_gain(x); if v > bb.0 { bb = (v, k, x); } }
        assign[bi] = bb.1; if bb.0.is_finite() { g += (bb.2).0; n += (bb.2).1; } }
    (masks, assign, if n > 0.0 { g / n } else { f64::NAN })
}

/// how well each feature (learned on training blocks) foretells the test blocks' template, against the commonest template's share
fn chooser(blocks: &[Block], assign: &[usize], names: &[&str]) -> (Vec<(String, f64)>, f64, (String, f64)) {
    let nf = names.len();
    let mut cnt: HashMap<usize, f64> = HashMap::new();
    for (bi, b) in blocks.iter().enumerate() { if b.train { *cnt.entry(assign[bi]).or_default() += 1.0; } }
    let maj = cnt.iter().max_by(|a, b| a.1.partial_cmp(b.1).unwrap()).map(|x| *x.0).unwrap_or(0);
    let test: Vec<usize> = (0..blocks.len()).filter(|&bi| !blocks[bi].train).collect();
    let nt = test.len().max(1) as f64;
    let chance = test.iter().filter(|&&bi| assign[bi] == maj).count() as f64 / nt;
    let score = |key: &dyn Fn(&Block) -> u64| -> f64 {
        let mut tab: HashMap<u64, HashMap<usize, f64>> = HashMap::new();
        for (bi, b) in blocks.iter().enumerate() { if b.train { *tab.entry(key(b)).or_default().entry(assign[bi]).or_default() += 1.0; } }
        test.iter().filter(|&&bi| { let p = tab.get(&key(&blocks[bi])).and_then(|h| h.iter().max_by(|a, b| a.1.partial_cmp(b.1).unwrap()).map(|x| *x.0)).unwrap_or(maj); p == assign[bi] }).count() as f64 / nt
    };
    let mut per = vec![];
    for f in 0..nf { per.push((names[f].to_string(), score(&|b: &Block| b.feats[f]))); }
    let mut bp = (String::new(), 0.0);
    for f in 0..nf { for g in f + 1..nf { let v = score(&|b: &Block| b.feats[f].wrapping_mul(1_000_003) ^ b.feats[g]); if v > bp.1 { bp = (format!("{} + {}", names[f], names[g]), v); } } }
    (per, chance, bp)
}

/// the sequence of templates in book order: a cycle of 2..12 (share equal to the one q before, against the chance sum of squared shares),
/// and the bits the template before tells about the next (minus its mean over shuffles)
fn sequence(assign: &[usize], t: usize, seed: u64) -> (usize, f64, f64, f64) {
    let n = assign.len();
    let mut sh = vec![0f64; t]; for &a in assign { sh[a] += 1.0 / n as f64; }
    let chance: f64 = sh.iter().map(|x| x * x).sum();
    let mut best = (0usize, 0.0);
    for q in 2..=12usize { if q >= n { break; } let v = (q..n).filter(|&i| assign[i] == assign[i - q]).count() as f64 / (n - q) as f64; if v > best.1 { best = (q, v); } }
    let a: Vec<u32> = assign[..n - 1].iter().map(|&x| x as u32).collect(); let b: Vec<u32> = assign[1..].iter().map(|&x| x as u32).collect();
    let real = mi_pairs(&a, &b, t, t);
    let mut rng = Rng(seed); let mut ch = 0.0;
    for _ in 0..5 { let mut c = b.clone(); for q in (1..c.len()).rev() { let r = rng.below(q + 1); c.swap(q, r); } ch += mi_pairs(&a, &c, t, t); }
    (best.0, best.1, chance, real - ch / 5.0)
}

fn blocks_of(book: &Book, ws: &[WordAt], level: usize) -> (Vec<Block>, &'static [&'static str]) {
    let mut out: Vec<Block> = vec![];
    let cls = |i: usize| ws[i].last as u64;
    if level == 0 {
        let mut by: Vec<Vec<usize>> = vec![vec![]; book.pages.len()];
        for (i, w) in ws.iter().enumerate() { by[w.page].push(i); }
        for (pi, v) in by.into_iter().enumerate() { if v.is_empty() { continue; }
            let p = &book.pages[pi];
            let f = vec![ws[v[0]].id, cls(v[0]), ws[*v.last().unwrap()].id, p.sheet as u64, ws[v[0]].turn as u64, (pi % 2) as u64, p.section as u64, p.style as u64,
                         (p.lines.len() as u64).min(40) / 4, p.mark as u64];
            out.push(Block { words: v, train: pi % 2 == 1, feats: f }); }
        (out, &FEATS_PAGE)
    } else {
        let mut cur: Vec<usize> = vec![]; let mut key = (usize::MAX, usize::MAX);
        let mut page_first: HashMap<usize, u64> = HashMap::new();
        for (i, w) in ws.iter().enumerate() { page_first.entry(w.page).or_insert(w.id); }
        let mut flush = |cur: &mut Vec<usize>, out: &mut Vec<Block>| { if cur.is_empty() { return; } let w = &ws[cur[0]];
            out.push(Block { words: cur.clone(), train: w.page % 2 == 1, feats: vec![w.id, cls(cur[0]), w.li.min(30) as u64, page_first[&w.page]] }); cur.clear(); };
        for (i, w) in ws.iter().enumerate() { if (w.page, w.li) != key { flush(&mut cur, &mut out); key = (w.page, w.li); } cur.push(i); }
        flush(&mut cur, &mut out);
        (out, &FEATS_LINE)
    }
}

/// (B), (C), (D): for each family and T = 1..8 (pages) or 1..4 (lines): held-out gain, T random masks with the same kept-cell counts, the
/// chooser and the sequence; figures only
fn mixtures(book: &Book, spec: &Spec, emit: &dyn Fn(String)) {
    let ws = word_places(book);
    for level in 0..2usize {
        let (blocks, fnames) = blocks_of(book, &ws, level);
        let tmax = if level == 0 { spec.mix_tmax } else { spec.mix_tmax.min(4) };
        for fam in 0..3usize {
            let mut single = f64::NAN;
            for t in 1..=tmax {
                let seed = hstr(&book.name) ^ (fam as u64) << 8 ^ (t as u64) << 16 ^ level as u64;
                let (masks, assign, gain) = mix_fit(&ws, &blocks, fam, t, spec.mix_restarts, seed, None);
                if t == 1 { single = gain; }
                // T random masks with the same numbers of kept cells, pages assigned the same way
                let mut rng = Rng(seed ^ 0xface);
                let rmasks: Vec<Vec<bool>> = masks.iter().map(|m| { let k = m.iter().filter(|&&x| x).count(); let mut v = vec![false; m.len()]; let mut ix: Vec<usize> = (0..m.len()).collect(); for i in 0..k { let r = i + rng.below(m.len() - i); ix.swap(i, r); v[ix[i]] = true; } v }).collect();
                let (_m2, _a2, rgain) = mix_fit(&ws, &blocks, fam, t, 1, seed ^ 1, Some(&rmasks));
                let mut line = format!("{{\"type\":\"mixture\",\"book\":\"{}\",\"level\":\"{}\",\"family\":\"{}\",\"templates\":{},\"held-out gain\":{},\"over the single best template\":{},\"random masks gain\":{},\"gain less cost\":{},\"kept cells\":[{}]",
                    jstr(&book.name), if level == 0 { "page" } else { "line" }, FAMILIES[fam], t, r4(gain), r4(gain - single), r4(rgain), r4(gain - spec.mix_cost * t as f64),
                    masks.iter().map(|m| m.iter().filter(|&&x| x).count().to_string()).collect::<Vec<_>>().join(","));
                if t > 1 {
                    let (per, chance, bp) = chooser(&blocks, &assign, fnames);
                    line += &format!(",\"chooser\":{{{}}},\"chooser chance\":{},\"best pair\":\"{}\",\"best pair share\":{}", per.iter().map(|(n, v)| format!("\"{}\":{}", n, r4(*v))).collect::<Vec<_>>().join(","), r4(chance), jstr(&bp.0), r4(bp.1));
                    if level == 0 { let (q, qs, ch, prev) = sequence(&assign, t, seed); line += &format!(",\"best cycle\":{},\"cycle share\":{},\"cycle chance\":{},\"template before tells\":{}", q, r4(qs), r4(ch), r4(prev)); }
                }
                line += "}";
                emit(line);
            }
        }
    }
}

// ------------------------------------------------------------------ boundary sources and space choices on one stream
struct Src { name: String, flags: Vec<u8> }     // bit 0 start, bit 1 drop

fn surprisal_of(st: &St) -> Vec<f64> {
    let tr: Vec<u8> = st.odd.iter().map(|&x| x as u8).collect();
    let mut out = vec![0.0; st.n];
    unsafe { ch::surprisal(st.n, st.sign.as_ptr(), st.page.as_ptr(), tr.as_ptr(), st.k, out.as_mut_ptr()); }
    out
}
fn quantile(mut v: Vec<f64>, q: f64) -> f64 {
    if v.is_empty() { return f64::INFINITY; }
    v.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let i = ((v.len() - 1) as f64 * q).round() as usize;
    v[i.min(v.len() - 1)]
}

fn sources(st: &St, spec: &Spec) -> Vec<Src> {
    let n = st.n;
    let mut out = vec![];
    let on = |x: &str| spec.sources.iter().any(|s| s == x);
    if on("none") { out.push(Src { name: "none".into(), flags: vec![0; n] }); }
    if on("single") { out.push(Src { name: "single signs".into(), flags: vec![1; n] }); }
    if on("fixed") {
        for len in 1..=3usize { for o in 0..len { if len == 1 && o > 0 { continue; }
            let mut f = vec![0u8; n]; let mut first = 0;
            for i in 0..n { if st.ps[i] { first = i; } if (i - first + len - o) % len == 0 { f[i] = 1; } }
            out.push(Src { name: format!("fixed {} at {}", len, o), flags: f });
        } }
    }
    let mut cnt = vec![0usize; st.k];
    for i in 0..n { if st.odd[i] { cnt[st.sign[i] as usize] += 1; } }
    let top: Vec<i32> = if !spec.markers.is_empty() { spec.markers.clone() } else {
        let mut ix: Vec<usize> = (0..st.k).collect(); ix.sort_by(|&a, &b| cnt[b].cmp(&cnt[a]).then(a.cmp(&b))); ix.into_iter().take(spec.markers_auto).map(|x| x as i32).collect()
    };
    let mut groups: Vec<(String, Vec<i32>)> = vec![];
    if on("markers") { for (r, &s) in top.iter().enumerate() { groups.push((format!("sign {}", if spec.markers.is_empty() { format!("rank {}", r + 1) } else { s.to_string() }), vec![s])); } }
    if on("pairs") {
        let t5: Vec<(usize, i32)> = top.iter().cloned().enumerate().take(spec.pairs_top).collect();
        for i in 0..t5.len() { for j in i + 1..t5.len() {
            let nm = if spec.markers.is_empty() { format!("ranks {}+{}", t5[i].0 + 1, t5[j].0 + 1) } else { format!("{}+{}", t5[i].1, t5[j].1) };
            groups.push((format!("signs {}", nm), vec![t5[i].1, t5[j].1]));
        } }
    }
    for (nm, g) in &groups {
        let mut a = vec![0u8; n]; let mut b = vec![0u8; n]; let mut c = vec![0u8; n];
        for i in 0..n {
            let here = g.contains(&st.sign[i]);
            let after = i > 0 && !st.ps[i] && g.contains(&st.sign[i - 1]);
            if after { a[i] = 1; b[i] = 1; }
            if here { b[i] |= 2; c[i] = 1; }
        }
        out.push(Src { name: format!("end {} kept", nm), flags: a });
        out.push(Src { name: format!("end {} dropped", nm), flags: b });
        out.push(Src { name: format!("start {}", nm), flags: c });
    }
    if on("class") && !spec.class.is_empty() {
        let mut a = vec![0u8; n]; let mut b = vec![0u8; n];
        for i in 0..n { if spec.class.contains(&st.sign[i]) { a[i] = 1; if i + 1 < n { b[i + 1] = 1; } } }
        out.push(Src { name: "class starts".into(), flags: a });
        out.push(Src { name: "class ends".into(), flags: b });
    }
    if on("surprise") {
        let x = surprisal_of(st);
        let tr: Vec<f64> = (0..n).filter(|&i| st.odd[i]).map(|i| x[i]).collect();
        for &q in &spec.surprise {
            let t = quantile(tr.clone(), 1.0 - q);
            out.push(Src { name: format!("surprise {}", q), flags: x.iter().map(|&v| (v >= t) as u8).collect() });
        }
    }
    if on("learned") {
        let tr: Vec<u8> = st.odd.iter().map(|&x| x as u8).collect();
        for &c in &spec.learned {
            let mut f = vec![0u8; n];
            unsafe { ch::lexcut(n, st.sign.as_ptr(), st.page.as_ptr(), tr.as_ptr(), 4, c, 6, 2, 5.0, f.as_mut_ptr()); }
            out.push(Src { name: format!("learned {:+}", c), flags: f.iter().map(|&v| (v != 0) as u8).collect() });
        }
    }
    out
}

fn space_choices(st: &St, spec: &Spec, book: &Book) -> Vec<Src> {
    let n = st.n;
    let mut out = vec![];
    for s in &spec.spaces {
        match s.as_str() {
            "removed" => out.push(Src { name: "spaces removed".into(), flags: vec![0; n] }),
            "kept" => out.push(Src { name: "spaces kept".into(), flags: st.spb.iter().map(|&x| x as u8).collect() }),
            "sure" => if book.has_unsure { out.push(Src { name: "sure spaces only".into(), flags: (0..n).map(|i| (st.spb[i] && !st.unsure[i]) as u8).collect() }); },
            "unforced" => {
                let k = st.k;
                let mut tot = vec![0f64; k * k]; let mut hit = vec![0f64; k * k];
                for i in 1..n { if st.ls[i] || st.ps[i] || !st.odd[i] { continue; } let c = st.sign[i - 1] as usize * k + st.sign[i] as usize; tot[c] += 1.0; if st.spb[i] { hit[c] += 1.0; } }
                for &t in &spec.unforced {
                    let f: Vec<u8> = (0..n).map(|i| { if !st.spb[i] { return 0; } let c = st.sign[i - 1] as usize * k + st.sign[i] as usize; let sh = if tot[c] > 0.0 { hit[c] / tot[c] } else { 0.5 }; (sh < t) as u8 }).collect();
                    out.push(Src { name: format!("unforced spaces {}", t), flags: f });
                }
            }
            "gaps" => if book.has_gaps {
                let g: Vec<f64> = (0..n).filter(|&i| st.odd[i] && st.spb[i] && st.gap[i].is_finite()).map(|i| st.gap[i] as f64).collect();
                if g.len() > 10 { for &q in &spec.gapkeep {
                    let t = quantile(g.clone(), 1.0 - q);
                    out.push(Src { name: format!("gaps widest {}", q), flags: (0..n).map(|i| (st.spb[i] && st.gap[i].is_finite() && st.gap[i] as f64 >= t) as u8).collect() });
                } }
            },
            _ => panic!("unknown spaces choice {}", s),
        }
    }
    out
}

// ------------------------------------------------------------------ units of one chunking
#[derive(Default)]
struct Units { id: Vec<u32>, page: Vec<i32>, style: Vec<i32>, place: Vec<u8>, last: Vec<i32>, first: Vec<i32>, drop_after: Vec<u8>, spell: Vec<f64>,
               kinds: usize, fp: u64, kept_len: Vec<u32>, spelling: Vec<Vec<i32>> }

fn build_units(st: &St, sp: &[u8], src: &[u8], lines: bool, lsp: &[f64], want_spelling: bool) -> Units {
    let n = st.n;
    let mut u = Units::default();
    let mut map: FMap<u64, u32> = fmap();
    let mut line_of: Vec<i32> = vec![];
    let mut h: u64 = 0xcbf29ce484222325; let mut len = 0u32; let mut sp_bits = 0.0; let mut first = -1; let mut last = -1; let mut cur_page = 0; let mut cur_style = 0; let mut cur_line = 0;
    let mut drops = 0u8; let mut buf: Vec<i32> = vec![];
    let mut fp: u64 = 0x84222325cbf29ce4;
    let close = |u: &mut Units, map: &mut FMap<u64, u32>, h: u64, len: u32, sp_bits: f64, first: i32, last: i32, pg: i32, sty: i32, ln: i32, drops: u8, buf: &Vec<i32>, line_of: &mut Vec<i32>, fp: &mut u64| {
        if len == 0 { if let Some(d) = u.drop_after.last_mut() { *d = d.saturating_add(drops); } return; }
        let key = h ^ ((len as u64) << 56);
        let nk = map.len() as u32;
        let id = *map.entry(key).or_insert_with(|| { u.spell.push(sp_bits - len as f64); u.kept_len.push(len); if want_spelling { u.spelling.push(buf.clone()); } nk });
        if u.page.last().map_or(true, |&p| p != pg) { *fp = (*fp ^ 0xffff_ffff).wrapping_mul(0x100000001b3); }
        *fp = (*fp ^ id as u64).wrapping_mul(0x100000001b3);
        u.id.push(id); u.page.push(pg); u.style.push(sty); u.first.push(first); u.last.push(last); u.drop_after.push(drops); line_of.push(ln);
    };
    for i in 0..n {
        let start = i == 0 || st.ps[i] || (lines && st.ls[i]) || (sp[i] & 1) != 0 || (src[i] & 1) != 0;
        if start && i > 0 {
            close(&mut u, &mut map, h, len, sp_bits, first, last, cur_page, cur_style, cur_line, drops, &buf, &mut line_of, &mut fp);
            h = 0xcbf29ce484222325; len = 0; sp_bits = 0.0; first = -1; drops = 0; buf.clear();
        }
        if start { cur_page = st.page[i]; cur_style = st.style[i]; cur_line = st.line[i]; }
        if src[i] & 2 != 0 { drops = drops.saturating_add(1); continue; }
        let s = st.sign[i];
        h = (h ^ (s as u64 + 1)).wrapping_mul(0x100000001b3);
        len += 1; sp_bits += lsp[s as usize]; if first < 0 { first = s; } last = s;
        if want_spelling { buf.push(s); }
    }
    close(&mut u, &mut map, h, len, sp_bits, first, last, cur_page, cur_style, cur_line, drops, &buf, &mut line_of, &mut fp);
    let m = u.id.len();
    u.place = vec![3; m];
    for j in 0..m {
        let new_line = j == 0 || line_of[j] != line_of[j - 1];
        let end_line = j + 1 == m || line_of[j + 1] != line_of[j];
        let prev_first = j >= 1 && (j == 1 || line_of[j - 1] != line_of[j - 2]) && line_of[j - 1] == line_of[j];
        u.place[j] = if new_line { 0 } else if prev_first { 1 } else if end_line { 2 } else { 3 };
    }
    u.kinds = map.len();
    u.fp = fp ^ (m as u64);
    u
}

// ------------------------------------------------------------------ the onion: per-chunking tables (cached), layers peeled in any order
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug, PartialOrd, Ord)]
enum Layer { Before1, Before2, Classes, DriftPage, DriftSheet, LinePlace, Copy }
const LAYERS: [Layer; 7] = [Layer::Before1, Layer::Before2, Layer::Classes, Layer::DriftPage, Layer::DriftSheet, Layer::LinePlace, Layer::Copy];
fn lname(l: Layer) -> &'static str {
    match l { Layer::Before1 => "unit given 1 before", Layer::Before2 => "unit given 2 before", Layer::Classes => "unit classes", Layer::DriftPage => "drift by page and style",
              Layer::DriftSheet => "drift by sheet", Layer::LinePlace => "line place", Layer::Copy => "copy of a nearby unit" }
}
fn parse_layer(x: &str) -> Layer { *LAYERS.iter().find(|&&l| lname(l) == x || format!("{:?}", l).to_lowercase() == x.to_lowercase()).unwrap_or_else(|| panic!("unknown layer {}", x)) }

fn la2(a: f64, b: f64) -> f64 { let (h, l) = if a > b { (a, b) } else { (b, a) }; if l == f64::NEG_INFINITY { h } else { h + (1.0 + (l - h).exp2()).log2() } }
/// log2 of (l * 2^a + (1 - l) * 2^b)
fn mix(l: f64, a: f64, b: f64) -> f64 { if l >= 1.0 { a } else { la2(l.log2() + a, (1.0 - l).log2() + b) } }

fn mi_pairs(a: &[u32], b: &[u32], ka: usize, kb: usize) -> f64 {
    let n = a.len() as f64;
    if n < 2.0 { return 0.0; }
    let mut ca = vec![0f64; ka]; let mut cb = vec![0f64; kb]; let mut j: FMap<u64, f64> = fmap();
    for i in 0..a.len() { ca[a[i] as usize] += 1.0; cb[b[i] as usize] += 1.0; *j.entry(a[i] as u64 * kb as u64 + b[i] as u64).or_default() += 1.0; }
    let mut s = 0.0;
    for (&key, &c) in j.iter() { let x = (key / kb as u64) as usize; let y = (key % kb as u64) as usize; s += c * (c * n / (ca[x] * cb[y])).log2(); }
    s / n
}

const BETA: f64 = 5.0;
const GAMMA: f64 = 2.0;

/// everything the layers need, for the units on even pages, counted on odd pages (f32 to keep the cache small)
struct Tab {
    lp1: Vec<f32>, c2: Vec<f32>, c2t: Vec<f32>, c3: Vec<f32>, c3t: Vec<f32>, comp: [Vec<f32>; 5],   // comp: classes, drift page, drift sheet, line place, copy (log2)
    page: Vec<i32>, linefirst: Vec<bool>, cost: f64, even_signs: f64, units: usize, kinds: usize, evenness: f64, spell_only: f64, yard: f64, agreement: Option<f64>,
}
fn comp_ix(l: Layer) -> usize { match l { Layer::Classes => 0, Layer::DriftPage => 1, Layer::DriftSheet => 2, Layer::LinePlace => 3, Layer::Copy => 4, _ => 99 } }

fn tables(st: &St, u: &Units, yard: f64, agreement: Option<f64>) -> Tab {
    let m = u.id.len(); let k = u.kinds; let bos = k as u64;
    let odd: Vec<bool> = u.page.iter().map(|&p| p % 2 == 1).collect();
    let even_signs = (0..st.n).filter(|&i| !st.odd[i]).count().max(1) as f64;
    let mut c1 = vec![0f64; k]; let mut tot = 0.0;
    let mut c2: FMap<u64, f32> = fmap(); let mut c2a = vec![0f64; k + 1];
    let mut c3: FMap<u64, f32> = fmap(); let mut c3a: FMap<u64, f32> = fmap();
    let mut cp = vec![fmap::<u32, f32>(), fmap(), fmap(), fmap()]; let mut cpt = [0f64; 4];
    let ncls = st.k + 1;
    let mut cc = vec![0f64; ncls * ncls]; let mut cca = vec![0f64; ncls]; let mut ucls = vec![0f64; ncls];
    let prev = |j: usize| -> u64 { if j == 0 || u.page[j - 1] != u.page[j] { bos } else { u.id[j - 1] as u64 } };
    let prev2 = |j: usize| -> u64 { if j < 2 || u.page[j - 2] != u.page[j] { bos } else { u.id[j - 2] as u64 } };
    let mut last_of = vec![0usize; k];
    for j in 0..m { last_of[u.id[j] as usize] = u.last[j] as usize; }
    let clsf = |x: u64| -> usize { if x == bos { st.k } else { last_of[x as usize] } };
    let mut page_style: HashMap<i32, (i32, i32)> = HashMap::new();
    for i in 0..st.n { page_style.entry(st.page[i]).or_insert((st.style[i], st.sheet[i])); }
    for j in 0..m { if !odd[j] { continue; }
        let x = u.id[j] as u64; let a = prev(j); let b = prev2(j);
        c1[x as usize] += 1.0; tot += 1.0;
        *c2.entry(a * (bos + 1) + x).or_default() += 1.0; c2a[a as usize] += 1.0;
        let ba = b * (bos + 1) + a;
        *c3.entry(ba.wrapping_mul(bos + 1).wrapping_add(x)).or_default() += 1.0; *c3a.entry(ba).or_default() += 1.0;
        let pl = u.place[j] as usize; *cp[pl].entry(x as u32).or_default() += 1.0; cpt[pl] += 1.0;
        let (ca, cx) = (clsf(a), clsf(x)); cc[ca * ncls + cx] += 1.0; cca[ca] += 1.0; ucls[cx] += 1.0;
    }
    let mut by_page: HashMap<i32, Vec<u32>> = HashMap::new();
    let mut by_sheet: HashMap<(i32, i32), Vec<u32>> = HashMap::new();
    for j in 0..m { if odd[j] { by_page.entry(u.page[j]).or_default().push(u.id[j]); let (sty, sh) = page_style[&u.page[j]]; by_sheet.entry((sty, sh)).or_default().push(u.id[j]); } }
    let ev: Vec<usize> = (0..m).filter(|&j| !odd[j]).collect();
    let ne = ev.len();
    let mut t = Tab { lp1: vec![0.0; ne], c2: vec![0.0; ne], c2t: vec![0.0; ne], c3: vec![0.0; ne], c3t: vec![0.0; ne],
                      comp: [vec![0.0; ne], vec![0.0; ne], vec![0.0; ne], vec![0.0; ne], vec![0.0; ne]], page: vec![0; ne], linefirst: vec![false; ne],
                      cost: 0.0, even_signs, units: m, kinds: k, evenness: 0.0, spell_only: 0.0, yard, agreement };
    let lg = |c: f64| if c > 0.0 { c.log2() } else { f64::NEG_INFINITY };
    let (lb, lgm) = (BETA.log2(), GAMMA.log2());
    let mut near: FMap<u32, f32> = fmap(); let mut near_tot = 0.0; let mut sheet: FMap<u32, f32> = fmap(); let mut sheet_tot = 0.0; let mut near_page = i32::MIN;
    let mut recent: FMap<u32, u16> = fmap();
    let mut win_lo = 0usize;
    for (e, &j) in ev.iter().enumerate() {
        let x = u.id[j] as u64; let a = prev(j); let b = prev2(j);
        let lsp_x = u.spell[x as usize];
        t.spell_only -= lsp_x;
        let lp1 = la2(lg(c1[x as usize]), lgm + lsp_x) - (tot + GAMMA).log2();
        t.lp1[e] = lp1 as f32;
        t.c2[e] = *c2.get(&(a * (bos + 1) + x)).unwrap_or(&0.0); t.c2t[e] = c2a[a as usize] as f32;
        let ba = b * (bos + 1) + a;
        t.c3[e] = *c3.get(&ba.wrapping_mul(bos + 1).wrapping_add(x)).unwrap_or(&0.0); t.c3t[e] = *c3a.get(&ba).unwrap_or(&0.0);
        let (ca, cx) = (clsf(a), clsf(x));
        t.comp[0][e] = (((cc[ca * ncls + cx] + 1.0) / (cca[ca] + ncls as f64)).log2() + la2(lg(c1[x as usize]), lgm + lsp_x) - (ucls[cx] + GAMMA).log2()) as f32;
        if u.page[j] != near_page {
            near_page = u.page[j]; near.clear(); near_tot = 0.0; sheet.clear(); sheet_tot = 0.0;
            let (sty, sh) = page_style[&near_page];
            for d in [-3, -1, 1, 3] { let q = near_page + d; if page_style.get(&q).map_or(false, |v| v.0 == sty) { if let Some(v) = by_page.get(&q) { for &y in v { *near.entry(y).or_default() += 1.0; near_tot += 1.0; } } } }
            if let Some(v) = by_sheet.get(&(sty, sh)) { for &y in v { *sheet.entry(y).or_default() += 1.0; sheet_tot += 1.0; } }
        }
        t.comp[1][e] = (la2(lg(*near.get(&(x as u32)).unwrap_or(&0.0) as f64), lb + lp1) - (near_tot + BETA).log2()) as f32;
        t.comp[2][e] = (la2(lg(*sheet.get(&(x as u32)).unwrap_or(&0.0) as f64), lb + lp1) - (sheet_tot + BETA).log2()) as f32;
        let pl = u.place[j] as usize;
        t.comp[3][e] = (la2(lg(*cp[pl].get(&(x as u32)).unwrap_or(&0.0) as f64), lb + lp1) - (cpt[pl] + BETA).log2()) as f32;
        // copy of a nearby unit: the share of this unit among the 64 units before it in the stream (a sliding count, no rescans)
        let lo = j.saturating_sub(64);
        if e == 0 { recent.clear(); for q in lo..j { *recent.entry(u.id[q]).or_default() += 1; } win_lo = lo; }
        else {
            let prev_j = ev[e - 1];
            for q in prev_j..j { *recent.entry(u.id[q]).or_default() += 1; }
            while win_lo < lo { if let Some(c) = recent.get_mut(&u.id[win_lo]) { *c -= 1; } win_lo += 1; }
        }
        let hits = *recent.get(&(x as u32)).unwrap_or(&0) as f64;
        t.comp[4][e] = (la2(lg(hits), 0.5f64.log2() + lp1) - ((j - lo) as f64 + 0.5).log2()) as f32;
        t.page[e] = u.page[j]; t.linefirst[e] = u.place[j] == 0;
    }
    // the cost of the chunking itself: where dropped signs stood (a dropped marker is told by the cut, but whether one was there is not)
    if u.drop_after.iter().any(|&d| d > 0) {
        let (mut yes, mut all): (f64, f64) = (0.5, 1.0);
        for j in 0..m { if odd[j] { all += 1.0; if u.drop_after[j] > 0 { yes += 1.0; } } }
        let q = yes / all;
        for &j in &ev { t.cost += if u.drop_after[j] > 0 { -q.log2() * u.drop_after[j] as f64 } else { -(1.0 - q).log2() }; }
    }
    let mut cnt = vec![0usize; k]; for &x in &u.id { cnt[x as usize] += 1; }
    let h: f64 = cnt.iter().filter(|&&c| c > 0).map(|&c| { let p = c as f64 / m as f64; -p * p.log2() }).sum();
    t.evenness = if k > 1 { h / (k as f64).log2() } else { 0.0 };
    t.spell_only /= even_signs;
    t
}

/// the layers peeled in this order: log2 chance of each even unit, bits left per original sign (chunking cost included), mix weights
fn apply(t: &Tab, layers: &[Layer]) -> (Vec<f64>, f64, Vec<f64>) {
    let ne = t.lp1.len();
    let mut cur: Vec<f64> = t.lp1.iter().map(|&x| x as f64).collect();
    let lb = BETA.log2();
    let lg = |c: f32| if c > 0.0 { (c as f64).log2() } else { f64::NEG_INFINITY };
    let mut lams = vec![];
    for &l in layers {
        match l {
            Layer::Before1 => for e in 0..ne { cur[e] = la2(lg(t.c2[e]), lb + cur[e]) - (t.c2t[e] as f64 + BETA).log2(); },
            Layer::Before2 => for e in 0..ne { cur[e] = la2(lg(t.c3[e]), lb + cur[e]) - (t.c3t[e] as f64 + BETA).log2(); },
            _ => {
                let c = &t.comp[comp_ix(l)];
                let mut best = (f64::INFINITY, 1.0);
                for &w in &[1.0, 0.95, 0.9, 0.8, 0.6] { let b: f64 = (0..ne).map(|e| -mix(w, cur[e], c[e] as f64)).sum(); if b < best.0 { best = (b, w); } }
                for e in 0..ne { cur[e] = mix(best.1, cur[e], c[e] as f64); }
                lams.push(best.1);
            }
        }
    }
    let bits = (-cur.iter().sum::<f64>() + t.cost) / t.even_signs;
    (cur, bits, lams)
}

/// tests on the remainder (each even unit's surprise after the layers so far): does it still ripple, clump by page, or sit at line starts?
fn remainder(t: &Tab, cur: &[f64], shuffles: usize, seed: u64) -> ([f64; 4], f64, f64) {
    let ne = cur.len();
    let s: Vec<f64> = cur.iter().map(|&x| -x).collect();
    let corr = |v: &[f64], lag: usize| -> f64 {
        let (mut a, mut b) = (vec![], vec![]);
        for e in lag..ne { if t.page[e] == t.page[e - lag] { a.push(v[e - lag]); b.push(v[e]); } }
        let n = a.len() as f64; if n < 10.0 { return 0.0; }
        let (ma, mb) = (a.iter().sum::<f64>() / n, b.iter().sum::<f64>() / n);
        let (mut sab, mut saa, mut sbb) = (0.0, 0.0, 0.0);
        for i in 0..a.len() { sab += (a[i] - ma) * (b[i] - mb); saa += (a[i] - ma).powi(2); sbb += (b[i] - mb).powi(2); }
        sab / (saa * sbb).sqrt().max(1e-12)
    };
    let clump = |v: &[f64]| -> f64 {
        let mut pm: HashMap<i32, (f64, f64)> = HashMap::new();
        for e in 0..ne { let x = pm.entry(t.page[e]).or_default(); x.0 += v[e]; x.1 += 1.0; }
        let means: Vec<f64> = pm.values().map(|&(a, n)| a / n).collect();
        let m = means.iter().sum::<f64>() / means.len().max(1) as f64;
        means.iter().map(|x| (x - m).powi(2)).sum::<f64>() / means.len().max(1) as f64
    };
    let mut rng = Rng(seed ^ 0xabc);
    let mut rip = [0f64; 4];
    let real_c = clump(&s);
    let mut ch_c = 0.0;
    let mut ch_r = [0f64; 4];
    for _ in 0..shuffles {
        let mut v = s.clone();
        // shuffle within each page (keeps page means: for the ripple chance) and across the book (for the clumping chance)
        let mut e = 0;
        while e < ne { let mut f = e; while f < ne && t.page[f] == t.page[e] { f += 1; } for q in (e + 1..f).rev() { let r = e + rng.below(q - e + 1); v.swap(q, r); } e = f; }
        for lag in 1..=4 { ch_r[lag - 1] += corr(&v, lag); }
        let mut w = s.clone();
        for q in (1..ne).rev() { let r = rng.below(q + 1); w.swap(q, r); }
        ch_c += clump(&w);
    }
    for lag in 1..=4 { rip[lag - 1] = corr(&s, lag) - ch_r[lag - 1] / shuffles.max(1) as f64; }
    let (mut a, mut na, mut b, mut nb): (f64, f64, f64, f64) = (0.0, 0.0, 0.0, 0.0);
    for e in 0..ne { if t.linefirst[e] { a += s[e]; na += 1.0; } else { b += s[e]; nb += 1.0; } }
    (rip, real_c / (ch_c / shuffles.max(1) as f64).max(1e-12), a / na.max(1.0) - b / nb.max(1.0))
}

/// ripple of the units themselves (1 to 4 on, over page shuffles) and flow across joins (last sign, next first sign), for the final few
fn unit_figs(st: &St, u: &Units, shuffles: usize, seed: u64) -> ([f64; 4], f64) {
    let m = u.id.len(); let k = u.kinds;
    let mut cnt = vec![0usize; k]; for &x in &u.id { cnt[x as usize] += 1; }
    let mut ix: Vec<usize> = (0..k).collect(); ix.sort_by(|&a, &b| cnt[b].cmp(&cnt[a]));
    let mut rk = vec![400u32; k]; for (r, &x) in ix.iter().enumerate().take(400) { rk[x] = r as u32; }
    let pid: Vec<u32> = u.id.iter().map(|&x| rk[x as usize]).collect();
    let mut rng = Rng(seed ^ 0x5151);
    let pair_mi = |ids: &[u32], lag: usize| -> f64 {
        let (mut a, mut b) = (vec![], vec![]);
        for j in lag..m { if u.page[j] == u.page[j - lag] { a.push(ids[j - lag]); b.push(ids[j]); } }
        mi_pairs(&a, &b, 401, 401)
    };
    let shuffle_pages = |rng: &mut Rng| -> Vec<usize> {
        let mut o: Vec<usize> = (0..m).collect(); let mut j = 0;
        while j < m { let mut e = j; while e < m && u.page[e] == u.page[j] { e += 1; } for q in (j + 1..e).rev() { let r = j + rng.below(q - j + 1); o.swap(q, r); } j = e; }
        o
    };
    let orders: Vec<Vec<usize>> = (0..shuffles).map(|_| shuffle_pages(&mut rng)).collect();
    let mut ripple = [0f64; 4];
    for lag in 1..=4 {
        let real = pair_mi(&pid, lag);
        let ch: f64 = orders.iter().map(|o| { let v: Vec<u32> = o.iter().map(|&q| pid[q]).collect(); pair_mi(&v, lag) }).sum::<f64>() / shuffles.max(1) as f64;
        ripple[lag - 1] = real - ch;
    }
    let flow_of = |order: &[usize]| -> f64 {
        let (mut a, mut b) = (vec![], vec![]);
        for q in 1..order.len() { let (x, y) = (order[q - 1], order[q]); if u.page[x] == u.page[y] { a.push(u.last[x] as u32); b.push(u.first[y] as u32); } }
        mi_pairs(&a, &b, st.k, st.k)
    };
    let base: Vec<usize> = (0..m).collect();
    let chf: f64 = orders.iter().map(|o| flow_of(o)).sum::<f64>() / shuffles.max(1) as f64;
    (ripple, flow_of(&base) - chf)
}

/// one setting only (pages within 2, weight 10): for the many template streams
fn yardstick_light(st: &St) -> f64 {
    let tr: Vec<u8> = st.odd.iter().map(|&x| x as u8).collect();
    let mut nn = 0.0;
    let x = unsafe { ch::drift_bits(st.n, st.sign.as_ptr(), st.page.as_ptr(), st.style.as_ptr(), tr.as_ptr(), st.npages, st.k, 2, 10.0, -1, &mut nn) };
    x / nn.max(1.0)
}
fn yardstick(st: &St) -> f64 {
    let tr: Vec<u8> = st.odd.iter().map(|&x| x as u8).collect();
    let mut best = f64::INFINITY;
    let grid: [(usize, f64); 10] = [(2, 3.0), (2, 10.0), (2, 30.0), (4, 3.0), (4, 10.0), (4, 30.0), (8, 3.0), (8, 10.0), (8, 30.0), (0, f64::INFINITY)];
    for &(w, b) in &grid {
        let mut nn = 0.0;
        let x = unsafe { ch::drift_bits(st.n, st.sign.as_ptr(), st.page.as_ptr(), st.style.as_ptr(), tr.as_ptr(), st.npages, st.k, w, b, -1, &mut nn) };
        best = best.min(x / nn.max(1.0));
    }
    best
}

// ------------------------------------------------------------------ language tables and the keys (stage 2)
struct Lang { name: String, letters: Vec<char>, lp2: Vec<f64>, lp1: Vec<f64> }
fn load_lang(dir: &str, name: &str) -> Lang {
    let text = std::fs::read_to_string(format!("{}/{}.txt", dir, name)).unwrap_or_else(|_| panic!("language table {}/{}.txt", dir, name));
    let mut it = text.lines();
    let letters: Vec<char> = it.next().unwrap().trim().chars().collect();
    let l = letters.len();
    let p: Vec<f64> = it.next().unwrap().split_whitespace().map(|x| x.parse().unwrap()).collect();
    let mut j = vec![0f64; l * l];
    for r in 0..l { let row: Vec<f64> = it.next().unwrap().split_whitespace().map(|x| x.parse().unwrap()).collect(); for c in 0..l { j[r * l + c] = row[c]; } }
    let eps = 0.02f64;
    let mut lp2 = vec![0f64; (l + 1) * (l + 1)];
    let ps: f64 = p.iter().sum();
    for r in 0..l { let rs: f64 = (0..l).map(|c| j[r * l + c]).sum(); for c in 0..l { lp2[r * (l + 1) + c] = ((1.0 - eps) * j[r * l + c] / rs).ln(); } lp2[r * (l + 1) + l] = eps.ln(); }
    for c in 0..l { lp2[l * (l + 1) + c] = ((1.0 - eps) * p[c] / ps).ln(); }
    lp2[l * (l + 1) + l] = eps.ln();
    let mut lp1: Vec<f64> = p.iter().map(|&x| ((1.0 - eps) * x / ps).ln()).collect();
    lp1.push(eps.ln());
    Lang { name: name.to_string(), letters, lp2, lp1 }
}

struct KeyOut { run: Vec<u64>, letter: Vec<i32>, count: Vec<f64> }
struct Pool { sym: Vec<i32>, seg: Vec<i32>, odd: Vec<u8>, even: Vec<u8>, top: usize, extra: f64, even_signs: f64, spelling: Vec<Vec<i32>>, rank_of: Vec<i32> }

fn pool(st: &St, u: &Units, lsp: &[f64]) -> Pool {
    let m = u.id.len(); let k = u.kinds;
    let odd: Vec<u8> = u.page.iter().map(|&p| (p % 2 == 1) as u8).collect();
    let mut oc = vec![0f64; k]; for j in 0..m { if odd[j] == 1 { oc[u.id[j] as usize] += 1.0; } }
    let mut ix: Vec<usize> = (0..k).collect(); ix.sort_by(|&a, &b| oc[b].partial_cmp(&oc[a]).unwrap().then(a.cmp(&b)));
    let top = ix.iter().take(300).filter(|&&x| oc[x] >= 5.0).count().max(1);
    let mut rank_of = vec![top as i32; k]; for (r, &x) in ix.iter().enumerate().take(top) { rank_of[x] = r as i32; }
    let sym: Vec<i32> = u.id.iter().map(|&x| rank_of[x as usize]).collect();
    // bits for which rare unit stood where the pooled one stands (its share among the odd pages' rare units, leaning on its spelling)
    let mut tr = vec![0f64; k]; let mut ctot = 0.0;
    for j in 0..m { if odd[j] == 1 && sym[j] as usize == top { tr[u.id[j] as usize] += 1.0; ctot += 1.0; } }
    let mut extra = 0.0;
    for j in 0..m { if odd[j] == 0 && sym[j] as usize == top {
        let x = u.id[j] as usize;
        let q = 2f64.powf(1.0 + u.spell[x]);
        extra -= ((tr[x] + q) / (ctot + 2.0)).log2();
    } }
    let _ = lsp;
    let mut spelling = vec![vec![]; top];
    if !u.spelling.is_empty() { for x in 0..k { if (rank_of[x] as usize) < top { spelling[rank_of[x] as usize] = u.spelling[x].clone(); } } }
    Pool { sym, seg: u.page.clone(), even: odd.iter().map(|&o| 1 - o).collect(), odd, top, extra, even_signs: (0..st.n).filter(|&i| !st.odd[i]).count().max(1) as f64, spelling, rank_of }
}

fn fit(pl: &Pool, lg: &Lang, useodd: bool, maxrun: usize, seed: u64, moves: usize, full: bool) -> KeyOut {
    let us = if useodd { &pl.odd } else { &pl.even };
    let nu = pl.top + 1;
    let mut cnt = vec![0.5f64; nu]; for j in 0..pl.sym.len() { if us[j] == 1 { cnt[pl.sym[j] as usize] += 1.0; } }
    let t: f64 = cnt.iter().sum(); let lq: Vec<f64> = cnt.iter().map(|&c| (c / t).ln()).collect();
    let ql = [0.6f64.ln(), 0.3f64.ln(), 0.1f64.ln()];
    let room = 4000;
    let (mut run, mut let_, mut co, mut obj) = (vec![0u64; room], vec![0i32; room], vec![0f64; room], 0f64);
    let (restarts, iters) = if maxrun > 1 { if full { (4, 3) } else { (1, 1) } } else { (2, 0) };
    let mv = if full { 300000.min(3000 * nu.min(400)) } else { moves.min(3000 * nu.min(400)) };
    let m = unsafe { ch::runkey_fit(pl.sym.len(), pl.sym.as_ptr(), pl.seg.as_ptr(), us.as_ptr(), lg.letters.len(), lg.lp2.as_ptr(), lg.lp1.as_ptr(), nu, lq.as_ptr(), ql.as_ptr(),
                                    maxrun, 4, 5.0, restarts, iters, mv, seed, room, run.as_mut_ptr(), let_.as_mut_ptr(), co.as_mut_ptr(), &mut obj) };
    run.truncate(m); let_.truncate(m); co.truncate(m);
    KeyOut { run, letter: let_, count: co }
}
fn key_bits(pl: &Pool, lg: &Lang, key: &KeyOut, maxrun: usize) -> f64 {
    let nu = pl.top + 1;
    let mut cnt = vec![0.5f64; nu]; for j in 0..pl.sym.len() { if pl.odd[j] == 1 { cnt[pl.sym[j] as usize] += 1.0; } }
    let t: f64 = cnt.iter().sum(); let lq: Vec<f64> = cnt.iter().map(|&c| (c / t).ln()).collect();
    let ql = [0.6f64.ln(), 0.3f64.ln(), 0.1f64.ln()];
    let mut nn = 0.0;
    let b = unsafe { ch::runkey_bits(pl.sym.len(), pl.sym.as_ptr(), pl.seg.as_ptr(), pl.even.as_ptr(), lg.letters.len(), lg.lp2.as_ptr(), lg.lp1.as_ptr(), nu, lq.as_ptr(), ql.as_ptr(),
                                     maxrun, key.run.len(), key.run.as_ptr(), key.letter.as_ptr(), key.count.as_ptr(), &mut nn) };
    (b + pl.extra) / pl.even_signs
}
fn agree(a: &KeyOut, b: &KeyOut) -> f64 {
    let other: HashMap<u64, i32> = b.run.iter().cloned().zip(b.letter.iter().cloned()).collect();
    let (mut s, mut w) = (0.0, 0.0);
    for i in 0..a.run.len() { w += a.count[i]; if other.get(&a.run[i]) == Some(&a.letter[i]) { s += a.count[i]; } }
    if w > 0.0 { s / w } else { 0.0 }
}
fn unpack(mut x: u64) -> Vec<usize> { let mut v = vec![]; while x > 0 { v.push((x % 4096) as usize - 1); x /= 4096; } v.reverse(); v }
fn truth_found(pl: &Pool, lg: &Lang, key: &KeyOut, tkey: &HashMap<Vec<i32>, char>) -> Option<f64> {
    if tkey.is_empty() { return None; }
    let norm = |c: char| match c { 'j' => 'i', 'v' => 'u', x => x };
    let (mut s, mut w) = (0.0, 0.0);
    for i in 0..key.run.len() {
        let parts = unpack(key.run[i]);
        if parts.iter().any(|&p| p >= pl.top) { continue; }
        let sp: Vec<i32> = parts.iter().flat_map(|&p| pl.spelling[p].iter().cloned()).collect();
        if let Some(&c) = tkey.get(&sp) {
            let l = key.letter[i];
            w += key.count[i];
            if l >= 0 && (l as usize) < lg.letters.len() && norm(lg.letters[l as usize]) == norm(c) { s += key.count[i]; }
        }
    }
    if w > 0.0 { Some(s / w) } else { None }
}


// ------------------------------------------------------------------ keys from count tables (one unit a letter): never re-reads the text
/// Unit-pair counts for one set of pages (dense, U x U with U <= 301), unit counts, and the sign count those pages hold.
struct Counts { u: usize, c: Vec<f64>, n: Vec<f64> }
fn counts_of(pl: &Pool, even: bool) -> Counts {
    let u = pl.top + 1;
    let mut c = vec![0f64; u * u]; let mut n = vec![0f64; u];
    let us = if even { &pl.even } else { &pl.odd };
    for j in 0..pl.sym.len() {
        if us[j] == 0 { continue; }
        n[pl.sym[j] as usize] += 1.0;
        if j > 0 && pl.seg[j - 1] == pl.seg[j] { c[pl.sym[j - 1] as usize * u + pl.sym[j] as usize] += 1.0; }
    }
    Counts { u, c, n }
}
fn xlogx(x: f64) -> f64 { if x > 0.0 { x * x.ln() } else { 0.0 } }
/// nats of a key on a count table: letter pairs by the language's pair table (noise = the last letter), each unit from its letter by the
/// units' own shares (emit = None: the shares of this table, the fitting score; Some: fixed shares from the fitting pages, the test score)
fn key_score(ct: &Counts, lp2: &[f64], l: usize, key: &[usize], emit: Option<&[f64]>) -> f64 {
    let (u, w) = (ct.u, l + 1);
    let mut s = 0.0;
    for a in 0..u { let ka = key[a]; for b in 0..u { let c = ct.c[a * u + b]; if c > 0.0 { s += c * lp2[ka * w + key[b]]; } } }
    match emit {
        None => { let mut nl = vec![0f64; w]; for a in 0..u { nl[key[a]] += ct.n[a]; s += xlogx(ct.n[a]); } for x in nl { s -= xlogx(x); } }
        Some(e) => { for a in 0..u { s += ct.n[a] * e[a]; } }
    }
    s
}
fn emit_of(ct: &Counts, key: &[usize], l: usize) -> Vec<f64> {
    let w = l + 1;
    let mut nl = vec![0f64; w]; let mut kn = vec![0f64; w];
    for a in 0..ct.u { nl[key[a]] += ct.n[a]; kn[key[a]] += 1.0; }
    (0..ct.u).map(|a| ((ct.n[a] + 0.5) / (nl[key[a]] + 0.5 * kn[key[a]])).ln()).collect()
}
/// hill-climb with restarts on threads: each step moves one unit to its best letter (cap 4 units a letter, noise unlimited), computed
/// from the count rows and columns only. Returns (best key, its fitting score, moves looked at).
fn count_key_fit(ct: &Counts, lp2: &[f64], l: usize, restarts: usize, threads: usize, seed: u64) -> (Vec<usize>, f64, u64) {
    let (u, w) = (ct.u, l + 1);
    let cap = 4usize;
    let best: Mutex<(Vec<usize>, f64)> = Mutex::new((vec![l; u], f64::NEG_INFINITY));
    let looked = AtomicUsize::new(0);
    let next = AtomicUsize::new(0);
    // letter order by the language's letter shares (row sums of exp(lp2) from the start row)
    let mut lorder: Vec<usize> = (0..l).collect();
    lorder.sort_by(|&a, &b| lp2[l * w + b].partial_cmp(&lp2[l * w + a]).unwrap());
    let mut uorder: Vec<usize> = (0..u).collect();
    uorder.sort_by(|&a, &b| ct.n[b].partial_cmp(&ct.n[a]).unwrap());
    std::thread::scope(|sc| { for _ in 0..threads.max(1) { sc.spawn(|| {
        let mut row = vec![0f64; w]; let mut col = vec![0f64; w];
        loop {
            let r = next.fetch_add(1, Ordering::SeqCst);
            if r >= restarts { break; }
            let mut rng = Rng(seed ^ (r as u64).wrapping_mul(0x9E37));
            // start: commonest units to the commonest letters in turn (restart 0), else at random within the cap
            let mut key = vec![l; u]; let mut fill = vec![0usize; w];
            for (i, &a) in uorder.iter().enumerate() {
                let x = if r == 0 { lorder[i % l] } else { rng.below(w) };
                if x < l && fill[x] >= cap { continue; }
                key[a] = x; fill[x] += 1;
            }
            let mut nl = vec![0f64; w]; for a in 0..u { nl[key[a]] += ct.n[a]; }
            let mut improved = true; let mut sweeps = 0;
            while improved && sweeps < 60 {
                improved = false; sweeps += 1;
                for a in 0..u {
                    let k0 = key[a];
                    for x in row.iter_mut() { *x = 0.0; } for x in col.iter_mut() { *x = 0.0; }
                    // row[m] = sum_b C[a][b] lp2[m][key b] (b != a); col[m] = sum_b C[b][a] lp2[key b][m] (b != a)
                    for b in 0..u { if b == a { continue; }
                        let (cab, cba, kb) = (ct.c[a * u + b], ct.c[b * u + a], key[b]);
                        if cab > 0.0 { for m in 0..w { row[m] += cab * lp2[m * w + kb]; } }
                        if cba > 0.0 { for m in 0..w { col[m] += cba * lp2[kb * w + m]; } }
                    }
                    let caa = ct.c[a * u + a];
                    let na = ct.n[a];
                    let base = |m: usize, nl: &Vec<f64>| -> f64 {
                        let e = if m == k0 { 0.0 } else { -(xlogx(nl[k0] - na) - xlogx(nl[k0])) - (xlogx(nl[m] + na) - xlogx(nl[m])) };
                        row[m] + col[m] + caa * lp2[m * w + m] + e
                    };
                    let cur = base(k0, &nl);
                    let mut bm = (k0, cur);
                    for m in 0..w { if m == k0 || (m < l && fill[m] >= cap) { continue; } let v = base(m, &nl); if v > bm.1 + 1e-9 { bm = (m, v); } }
                    looked.fetch_add(w, Ordering::Relaxed);
                    if bm.0 != k0 { nl[k0] -= na; nl[bm.0] += na; fill[k0] -= 1; fill[bm.0] += 1; key[a] = bm.0; improved = true; }
                }
            }
            // small tables: also try swapping the letters of two units, until no swap helps (full scores; U <= 64 only)
            if u <= 64 {
                let mut cur = key_score(ct, lp2, l, &key, None);
                let mut again = true; let mut rounds = 0;
                while again && rounds < 20 { again = false; rounds += 1;
                    for a in 0..u { for b in a + 1..u { if key[a] == key[b] { continue; }
                        key.swap(a, b); let v = key_score(ct, lp2, l, &key, None); looked.fetch_add(1, Ordering::Relaxed);
                        if v > cur + 1e-9 { cur = v; again = true; } else { key.swap(a, b); } } }
                }
            }
            let sc_ = key_score(ct, lp2, l, &key, None);
            let mut g = best.lock().unwrap();
            if sc_ > g.1 { *g = (key, sc_); }
        }
    }); } });
    let (k, s) = best.into_inner().unwrap();
    (k, s, looked.into_inner() as u64)
}
/// the count-table key for one language: fitted on odd pages, bits per original even sign (the rare units' identity added), and the key
fn count_key(pl: &Pool, lg: &Lang, restarts: usize, threads: usize, seed: u64) -> (f64, Vec<usize>, u64) {
    let (odd, even) = (counts_of(pl, false), counts_of(pl, true));
    let l = lg.letters.len();
    let (key, _s, looked) = count_key_fit(&odd, &lg.lp2, l, restarts, threads, seed);
    let e = emit_of(&odd, &key, l);
    let nats = key_score(&even, &lg.lp2, l, &key, Some(&e));
    ((-nats / std::f64::consts::LN_2 + pl.extra) / pl.even_signs, key, looked)
}
fn count_key_even(pl: &Pool, lg: &Lang, restarts: usize, threads: usize, seed: u64) -> Vec<usize> {
    let even = counts_of(pl, true);
    count_key_fit(&even, &lg.lp2, lg.letters.len(), restarts, threads, seed).0
}
fn count_agree(pl: &Pool, a: &[usize], b: &[usize]) -> f64 {
    let odd = counts_of(pl, false);
    let l = *a.iter().max().unwrap_or(&0);
    let (mut s, mut w) = (0.0, 0.0);
    for x in 0..odd.u { if a[x] == l && b[x] == l { continue; } w += odd.n[x]; if a[x] == b[x] { s += odd.n[x]; } }
    if w > 0.0 { s / w } else { 0.0 }
}
/// the count tables of one chunking, for the card path (src/round72_gpu_keys.py): unit numbers only, no text
fn counts_json(book: &str, chunking: &str, pl: &Pool) -> String {
    let (odd, even) = (counts_of(pl, false), counts_of(pl, true));
    let sparse = |c: &Counts| -> String { let mut v = vec![]; for a in 0..c.u { for b in 0..c.u { let x = c.c[a * c.u + b]; if x > 0.0 { v.push(format!("[{},{},{}]", a, b, x)); } } } v.join(",") };
    let dense = |v: &[f64]| v.iter().map(|x| format!("{}", x)).collect::<Vec<_>>().join(",");
    format!("{{\"book\":\"{}\",\"chunking\":\"{}\",\"units\":{},\"even signs\":{},\"rare bits\":{},\"odd pairs\":[{}],\"even pairs\":[{}],\"odd units\":[{}],\"even units\":[{}]}}",
            jstr(book), jstr(chunking), odd.u, pl.even_signs, r4(pl.extra), sparse(&odd), sparse(&even), dense(&odd.n), dense(&even.n))
}

// ------------------------------------------------------------------ one book: round 0 over the whole grid, then the beam
#[derive(Clone, PartialEq, Eq, Hash)]
struct CK { s: usize, sp: String, src: String, lines: bool }

struct SData { st: St, srcs: Vec<Src>, sps: Vec<Src>, yard: f64, lsp: Vec<f64>, ts: Option<Vec<bool>> }

struct Ctx<'a> {
    book: &'a Book, spec: &'a Spec, defs: Vec<SDef>, tpls: Vec<Tpl>, book_even: f64, hard: Vec<Vec<Vec<f32>>>, thr: HashMap<String, f32>, base_k: i32,
    tabs: Mutex<(HashMap<CK, Arc<Tab>>, Vec<CK>)>,
    streams: Mutex<(HashMap<usize, Arc<SData>>, Vec<usize>)>,
}
const STREAM_CAP: usize = 6;
const TAB_CAP: usize = 300;

impl<'a> Ctx<'a> {
    fn ckname(&self, c: &CK) -> String { format!("{} | {} | {} | {}", self.defs[c.s].name(), c.sp, c.src, if c.lines { "lines break" } else { "lines run on" }) }
    fn stream(&self, si: usize) -> Option<Arc<SData>> {
        if let Some(x) = self.streams.lock().unwrap().0.get(&si) { return Some(x.clone()); }
        let sd = Arc::new(self.stream_build(si)?);
        let mut g = self.streams.lock().unwrap();
        if g.0.insert(si, sd.clone()).is_none() { g.1.push(si); }
        while g.1.len() > STREAM_CAP { let old = g.1.remove(0); g.0.remove(&old); }
        Some(sd)
    }
    fn stream_build(&self, si: usize) -> Option<SData> {
        let (st, places) = make_stream(self.book, &self.defs[si], self.spec, &self.hard, &self.thr, self.base_k, &self.tpls);
        if !st.ok() { return None; }
        let light = self.defs[si].tpl.is_some();
        let yard = if light { yardstick_light(&st) } else { yardstick(&st) };
        let mut cntl = vec![0.5f64; st.k]; for i in 0..st.n { if st.odd[i] { cntl[st.sign[i] as usize] += 1.0; } }
        let tl: f64 = cntl.iter().sum(); let lsp: Vec<f64> = cntl.iter().map(|&c| (c / tl).log2()).collect();
        let (srcs, sps) = if light {
            (vec![Src { name: "none".into(), flags: vec![0; st.n] }, Src { name: "single signs".into(), flags: vec![1; st.n] }, {
                // the learned cut (unit cost -2): without it a template's content in runs of signs cannot show
                let tr: Vec<u8> = st.odd.iter().map(|&x| x as u8).collect();
                let mut f = vec![0u8; st.n];
                unsafe { ch::lexcut(st.n, st.sign.as_ptr(), st.page.as_ptr(), tr.as_ptr(), 4, -2.0, 6, 2, 5.0, f.as_mut_ptr()); }
                Src { name: "learned -2".into(), flags: f.iter().map(|&v| (v != 0) as u8).collect() } }],
             vec![Src { name: "spaces removed".into(), flags: vec![0; st.n] }, Src { name: "spaces kept".into(), flags: st.spb.iter().map(|&x| x as u8).collect() }])
        } else { (sources(&st, self.spec), space_choices(&st, self.spec, self.book)) };
        let ts = self.book.truth.as_ref().map(|t| places.iter().map(|&p| *t.get(p).unwrap_or(&false)).collect());
        Some(SData { st, srcs, sps, yard, lsp, ts })
    }
    fn units_of(&self, sd: &SData, c: &CK, spelling: bool) -> Option<(Units, Option<f64>)> {
        let sp = sd.sps.iter().find(|x| x.name == c.sp)?; let src = sd.srcs.iter().find(|x| x.name == c.src)?;
        if src.name == "single signs" && sp.name != "spaces removed" { return None; }
        let u = build_units(&sd.st, &sp.flags, &src.flags, c.lines, &sd.lsp, spelling);
        if u.id.len() < 50 { return None; }
        let ag = sd.ts.as_ref().map(|t| {
            let st = &sd.st;
            let (mut a, mut tt, mut both) = (0f64, 0f64, 0f64);
            for i in 0..st.n { if st.ps[i] { continue; }
                let cut = (c.lines && st.ls[i]) || sp.flags[i] & 1 != 0 || src.flags[i] & 1 != 0;
                if cut { a += 1.0; } if t[i] { tt += 1.0; } if cut && t[i] { both += 1.0; } }
            (both / a.max(1.0)).min(both / tt.max(1.0))
        });
        Some((u, ag))
    }
    fn put(&self, c: &CK, t: Arc<Tab>) {
        let mut g = self.tabs.lock().unwrap();
        if g.0.insert(c.clone(), t).is_none() { g.1.push(c.clone()); }
        while g.1.len() > TAB_CAP { let old = g.1.remove(0); g.0.remove(&old); }
    }
    fn get(&self, c: &CK) -> Option<Arc<Tab>> { self.tabs.lock().unwrap().0.get(c).cloned() }
    /// tables for many chunkings, in parallel, one stream built per group
    fn ensure(&self, cks: &[CK]) {
        let mut need: Vec<CK> = cks.iter().filter(|c| self.get(c).is_none()).cloned().collect();
        need.sort_by_key(|c| c.s); need.dedup();
        let mut groups: Vec<Vec<CK>> = vec![];
        for c in need { if groups.last().map_or(true, |g: &Vec<CK>| g[0].s != c.s) { groups.push(vec![]); } groups.last_mut().unwrap().push(c); }
        let next = AtomicUsize::new(0);
        std::thread::scope(|sc| { for _ in 0..self.spec.threads.max(1) { sc.spawn(|| loop {
            let gi = next.fetch_add(1, Ordering::SeqCst);
            if gi >= groups.len() { break; }
            let sd = match self.stream(groups[gi][0].s) { Some(x) => x, None => continue };
            for c in &groups[gi] { if let Some((u, ag)) = self.units_of(&sd, c, false) { self.put(c, Arc::new(tables(&sd.st, &u, sd.yard, ag))); } }
        }); } });
    }
    /// score many (chunking, layers) moves: tables built per stream group and dropped after use (the beam's own chunkings stay cached)
    fn eval_moves(&self, moves: &mut Vec<Cand>) {
        let mut ix: Vec<usize> = (0..moves.len()).collect();
        ix.sort_by(|&a, &b| (moves[a].ck.s, &moves[a].ck.sp, &moves[a].ck.src, moves[a].ck.lines).cmp(&(moves[b].ck.s, &moves[b].ck.sp, &moves[b].ck.src, moves[b].ck.lines)));
        let mut groups: Vec<Vec<usize>> = vec![];
        for i in ix { if groups.last().map_or(true, |g: &Vec<usize>| moves[g[0]].ck.s != moves[i].ck.s) { groups.push(vec![]); } groups.last_mut().unwrap().push(i); }
        let next = AtomicUsize::new(0);
        let res: Mutex<Vec<(usize, f64, f64)>> = Mutex::new(vec![]);
        let mv = &*moves;
        std::thread::scope(|sc| { for _ in 0..self.spec.threads.max(1) { sc.spawn(|| loop {
            let gi = next.fetch_add(1, Ordering::SeqCst);
            if gi >= groups.len() { break; }
            let g = &groups[gi];
            let mut sd: Option<Arc<SData>> = None;
            let mut cur: Option<(CK, Option<Arc<Tab>>)> = None;
            let mut local = vec![];
            for &i in g {
                let ck = &mv[i].ck;
                if cur.as_ref().map_or(true, |c| c.0 != *ck) {
                    let t = match self.get(ck) { Some(t) => Some(t), None => {
                        if sd.is_none() { sd = self.stream(ck.s); }
                        match &sd { Some(d) => self.units_of(d, ck, false).map(|(u, ag)| Arc::new(tables(&d.st, &u, d.yard, ag))), None => None }
                    } };
                    cur = Some((ck.clone(), t));
                }
                if let Some(t) = &cur.as_ref().unwrap().1 { let (_c, bits, _l) = apply(t, &mv[i].layers); local.push((i, bits, (t.yard - bits) * t.even_signs / self.book_even)); }
            }
            res.lock().unwrap().extend(local);
        }); } });
        for (i, bits, score) in res.into_inner().unwrap() { let m = &mut moves[i]; let parent = m.score; m.bits = bits; m.score = score; m.gain = score - parent; m.path.push(String::new()); }
        moves.retain(|m| m.path.last().map_or(false, |p| p.is_empty()));
        for m in moves.iter_mut() { m.path.pop(); }
    }
    /// chunkings one axis away
    fn neighbours(&self, c: &CK, names: &HashMap<usize, (Vec<String>, Vec<String>)>, good_orders: &[String]) -> Vec<(CK, String)> {
        let mut out = vec![];
        if let Some((sps, srcs)) = names.get(&c.s) {
            for x in sps { if *x != c.sp { out.push((CK { sp: x.clone(), ..c.clone() }, format!("re-chunk: spaces -> {}", x))); } }
            for x in srcs { if *x != c.src { out.push((CK { src: x.clone(), ..c.clone() }, format!("re-chunk: source -> {}", x))); } }
        }
        out.push((CK { lines: !c.lines, ..c.clone() }, format!("re-chunk: lines -> {}", if c.lines { "run on" } else { "break" })));
        let d = &self.defs[c.s];
        for (j, e) in self.defs.iter().enumerate() {
            if j == c.s || e.tpl != d.tpl { continue; }
            let diff = [d.fuse != e.fuse, d.style != e.style, d.subset != e.subset, d.order != e.order, d.first != e.first];
            if diff.iter().filter(|&&x| x).count() != 1 { continue; }
            if diff[3] && !good_orders.contains(&e.order) { continue; }
            let what = if diff[0] { format!("fuse -> {}", e.fuse) } else if diff[1] { format!("style -> {}", e.style) } else if diff[2] { format!("word subset -> {}", e.subset) }
                       else if diff[3] { format!("word order -> {}", e.order) } else { format!("first signs -> {}", e.first) };
            out.push((CK { s: j, ..c.clone() }, format!("re-chunk: {}", what)));
        }
        out
    }
}

#[derive(Clone)]
struct Cand { ck: CK, layers: Vec<Layer>, path: Vec<String>, score: f64, bits: f64, gain: f64 }
fn lkey(c: &Cand) -> (CK, Vec<Layer>) { let mut l = c.layers.clone(); l.sort(); (c.ck.clone(), l) }

fn run_book(bi: usize, book: &Book, spec: &Arc<Spec>, langs: &Arc<Vec<(Lang, Lang)>>, out: &Arc<Mutex<io::Stdout>>, counts_out: &Option<Mutex<std::fs::File>>) {
    let t0 = std::time::Instant::now();
    let hard = hardness(book);
    let mut allh: Vec<f64> = hard.iter().flat_map(|p| p.iter().flat_map(|l| l.iter().map(|&x| x as f64))).collect();
    allh.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let mut thr: HashMap<String, f32> = HashMap::new();
    if !allh.is_empty() { for (k, f) in [("hard1/2", 0.5), ("hard1/3", 2.0 / 3.0), ("hard1/4", 0.75), ("easy1/2", 0.5), ("hardruns", 0.5)] { thr.insert(k.to_string(), allh[((allh.len() - 1) as f64 * f) as usize] as f32); } }
    let base_k = book.pages.iter().flat_map(|p| p.lines.iter().flat_map(|l| l.words.iter().flat_map(|w| w.iter().cloned()))).max().unwrap_or(0) + 1;
    let tpls = templates(book, spec);
    // the score is bits saved over the whole book, per original sign on the book's even pages: a stream of fewer signs (a word subset,
    // a template, one style) can only save on the signs it keeps
    let book_even = book.pages.iter().enumerate().filter(|(pi, _)| pi % 2 == 0).map(|(_, p)| p.lines.iter().map(|l| l.words.iter().map(|w| w.len()).sum::<usize>()).sum::<usize>()).sum::<usize>().max(1) as f64;
    let ctx = Ctx { book, spec, defs: stream_defs(book, spec, &tpls), tpls, book_even, hard, thr, base_k, tabs: Mutex::new((HashMap::new(), vec![])), streams: Mutex::new((HashMap::new(), vec![])) };
    let r0layers: Vec<Layer> = spec.round0.iter().map(|x| parse_layer(x)).collect();
    let emit = |s: String| { let mut o = out.lock().unwrap(); writeln!(o, "{}", s).unwrap(); };
    // ---- round 0: every chunking of the grid
    struct R0 { ck: CK, score: f64, bits: f64, fp: u64 }
    let next = AtomicUsize::new(0);
    let rows: Mutex<Vec<R0>> = Mutex::new(vec![]);
    let names: Mutex<HashMap<usize, (Vec<String>, Vec<String>)>> = Mutex::new(HashMap::new());
    let lines0: Mutex<Vec<(CK, String)>> = Mutex::new(vec![]);
    let total = AtomicUsize::new(0);
    std::thread::scope(|sc| { for _ in 0..spec.threads.max(1) { sc.spawn(|| loop {
        let si = next.fetch_add(1, Ordering::SeqCst);
        if si >= ctx.defs.len() { break; }
        let sd = match ctx.stream_build(si) { Some(x) => x, None => continue };
        names.lock().unwrap().insert(si, (sd.sps.iter().map(|x| x.name.clone()).collect(), sd.srcs.iter().map(|x| x.name.clone()).collect()));
        let mut seen: HashSet<u64> = HashSet::new();
        let (mut local, mut ll) = (vec![], vec![]);
        for sp in &sd.sps { for src in &sd.srcs { for &lines in &spec.lines {
            let ck = CK { s: si, sp: sp.name.clone(), src: src.name.clone(), lines };
            let (u, ag) = match ctx.units_of(&sd, &ck, false) { Some(x) => x, None => continue };
            total.fetch_add(1, Ordering::Relaxed);
            if !seen.insert(u.fp) { continue; }
            let t = tables(&sd.st, &u, sd.yard, ag);
            let (_c, bits, _l) = apply(&t, &r0layers);
            let score = (sd.yard - bits) * t.even_signs / ctx.book_even;
            if spec.round0_lines {
                let (_c1, b1, _) = apply(&t, &[Layer::Before1]);
                let (_c0, b0, _) = apply(&t, &[]);
                ll.push((ck.clone(), format!("\"yardstick\":{},\"score\":{},\"bits left\":{},\"bits left, unit rates\":{},\"bits left, 1 before\":{},\"chunking cost\":{},\"units\":{},\"kinds\":{},\"evenness\":{},\"word-list gain\":{}{}",
                    r4(sd.yard), r4(score), r4(bits), r4(b0), r4(b1), r4(t.cost / t.even_signs), t.units, t.kinds, r4(t.evenness), r4(t.spell_only - b0 + t.cost / t.even_signs),
                    ag.map_or(String::new(), |a| format!(",\"agreement with truth\":{}", r4(a))))));
            }
            local.push(R0 { ck, score, bits, fp: u.fp });
        } } }
        rows.lock().unwrap().extend(local);
        lines0.lock().unwrap().extend(ll);
    }); } });
    let names = names.into_inner().unwrap();
    let mut rows = rows.into_inner().unwrap();
    rows.sort_by(|a, b| (a.ck.s, &a.ck.sp, &a.ck.src, !a.ck.lines).cmp(&(b.ck.s, &b.ck.sp, &b.ck.src, !b.ck.lines)));
    let mut seenfp: HashSet<(u64, String)> = HashSet::new();
    rows.retain(|r| seenfp.insert((r.fp, ctx.defs[r.ck.s].style.clone())));
    let kept: HashSet<CK> = rows.iter().map(|r| r.ck.clone()).collect();
    let t_round0 = t0.elapsed().as_secs_f64();
    // ---- templates: each against the same number of words at random and against the words it leaves out
    let mut tbest: HashMap<usize, (f64, CK)> = HashMap::new();
    for r in &rows { if let Some(t) = ctx.defs[r.ck.s].tpl { let e = tbest.entry(t).or_insert((f64::NEG_INFINITY, r.ck.clone())); if r.score > e.0 { *e = (r.score, r.ck.clone()); } } }
    let mut tpl_pass: Vec<(f64, CK, String)> = vec![];
    for (i, t) in ctx.tpls.iter().enumerate() {
        if t.kind != 0 { continue; }
        let (me, ck) = match tbest.get(&i) { Some(x) => x.clone(), None => continue };
        let rnd = tbest.get(&(i + 1)).map(|x| x.0); let comp = tbest.get(&(i + 2)).map(|x| x.0);
        let kept = t.keep.iter().filter(|&&x| x).count();
        let margin = rnd.map(|r| me - r);
        emit(format!("{{\"type\":\"template\",\"book\":\"{}\",\"template\":\"{}\",\"words kept\":{},\"best score\":{},\"same number at random\":{},\"words not kept\":{},\"over random\":{},\"best chunking\":\"{}\"}}",
            jstr(&book.name), jstr(&t.name), kept, r4(me), rnd.map_or("null".into(), r4), comp.map_or("null".into(), r4), margin.map_or("null".into(), r4), jstr(&ctx.ckname(&ck))));
        if let Some(m) = margin { if m > spec.tpl_margin { tpl_pass.push((m, ck, t.name.clone())); } }
    }
    tpl_pass.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap());
    if spec.mix { mixtures(book, spec, &emit); }
    let gm = grille_making(book, spec.shuffles);
    let bestp = gm.iter().cloned().fold((0usize, f64::NEG_INFINITY), |acc, (p, a, b, c)| if a + b + c > acc.1 { (p, a + b + c) } else { acc });
    emit(format!("{{\"type\":\"grille making\",\"book\":\"{}\",\"periods\":[{}],\"best period\":{},\"its strength\":{}}}", jstr(&book.name),
        gm.iter().map(|(p, a, b, c)| format!("{{\"period\":{},\"first sign\":{},\"middle sign\":{},\"last sign\":{}}}", p, r4(*a), r4(*b), r4(*c))).collect::<Vec<_>>().join(","), bestp.0, r4(bestp.1)));
    let total = total.into_inner();
    if spec.round0_lines {
        let mut l0 = lines0.into_inner().unwrap();
        l0.sort_by(|a, b| (a.0.s, &a.0.sp, &a.0.src, !a.0.lines).cmp(&(b.0.s, &b.0.sp, &b.0.src, !b.0.lines)));
        let mut o = out.lock().unwrap();
        for (ck, f) in l0 { if kept.contains(&ck) { writeln!(o, "{{\"type\":\"round 0\",\"book\":\"{}\",\"chunking\":\"{}\",{}}}", jstr(&book.name), jstr(&ctx.ckname(&ck)), f).unwrap(); } }
    }
    rows.sort_by(|a, b| b.score.partial_cmp(&a.score).unwrap());
    // orders worth trying as neighbours: those among the best 5K of round 0, and the page order
    let mut good_orders: Vec<String> = vec!["page".into()];
    for r in rows.iter().take(5 * spec.beam_k) { let o = &ctx.defs[r.ck.s].order; if !good_orders.contains(o) && good_orders.len() < spec.order_neighbours + 1 { good_orders.push(o.clone()); } }
    let mut rng = Rng(hstr(&book.name) ^ bi as u64 ^ 0x72);
    let mut cands: Vec<Cand> = rows.iter().take(spec.beam_k).map(|r| Cand { ck: r.ck.clone(), layers: r0layers.clone(), path: vec![format!("start: {}", if r0layers.is_empty() { "unit rates".to_string() } else { r0layers.iter().map(|&l| lname(l)).collect::<Vec<_>>().join(" + ") })], score: r.score, bits: r.bits, gain: 0.0 }).collect();
    if rows.len() > spec.beam_k {
        let rest = &rows[spec.beam_k..];
        for _ in 0..spec.beam_random.min(rest.len()) { let r = &rest[rng.below(rest.len())]; cands.push(Cand { ck: r.ck.clone(), layers: r0layers.clone(), path: vec!["start: drawn at random (honesty)".into()], score: r.score, bits: r.bits, gain: 0.0 }); }
    }
    let mut history: Vec<Vec<Cand>> = vec![cands.clone()];
    let report = |round: usize, cs: &[Cand], best_prev: f64| {
        ctx.ensure(&cs.iter().map(|c| c.ck.clone()).collect::<Vec<_>>());
        for (rank, c) in cs.iter().enumerate() {
            let rem = ctx.get(&c.ck).map(|t| { let (cur, _b, _l) = apply(&t, &c.layers); (remainder(&t, &cur, spec.shuffles, hstr(&ctx.ckname(&c.ck))), t.agreement) });
            let remtxt = rem.map_or(String::new(), |((r, cl, lf), ag)| format!(",\"remainder ripple\":[{},{},{},{}],\"remainder page clumping\":{},\"remainder line-start surplus\":{}{}",
                r4(r[0]), r4(r[1]), r4(r[2]), r4(r[3]), r4(cl), r4(lf), ag.map_or(String::new(), |a| format!(",\"agreement with truth\":{}", r4(a)))));
            emit(format!("{{\"type\":\"beam\",\"book\":\"{}\",\"round\":{},\"rank\":{},\"chunking\":\"{}\",\"layers\":[{}],\"path\":[{}],\"bits left\":{},\"score\":{},\"gain\":{}{}}}",
                jstr(&book.name), round, rank + 1, jstr(&ctx.ckname(&c.ck)), c.layers.iter().map(|&l| format!("\"{}\"", lname(l))).collect::<Vec<_>>().join(","),
                c.path.iter().map(|p| format!("\"{}\"", jstr(p))).collect::<Vec<_>>().join(","), r4(c.bits), r4(c.score), r4(c.gain), remtxt));
        }
        let b = &cs[0];
        emit(format!("{{\"type\":\"round\",\"book\":\"{}\",\"round\":{},\"best score\":{},\"best bits left\":{},\"gain\":{},\"best chunking\":\"{}\",\"best layers\":{},\"seconds\":{:.1}}}",
            jstr(&book.name), round, r4(b.score), r4(b.bits), r4(b.score - best_prev), jstr(&ctx.ckname(&b.ck)), b.layers.len(), t0.elapsed().as_secs_f64()));
    };
    cands.sort_by(|a, b| b.score.partial_cmp(&a.score).unwrap());
    report(0, &cands, f64::NAN);
    // ---- the beam
    let mut small = 0;
    let mut round = 0;
    while round < spec.beam_rounds {
        round += 1;
        let best_prev = cands[0].score;
        let mut moves: Vec<Cand> = vec![];
        for c in &cands {
            for &l in LAYERS.iter() { if !c.layers.contains(&l) { let mut n = c.clone(); n.layers.push(l); n.path.push(format!("peel: {}", lname(l))); moves.push(n); } }
            for (nb, why) in ctx.neighbours(&c.ck, &names, &good_orders) { let mut n = c.clone(); n.ck = nb; n.path.push(why); moves.push(n); }
        }
        let mut seen: HashSet<(CK, Vec<Layer>)> = cands.iter().map(lkey).collect();
        moves.retain(|m| seen.insert(lkey(m)));
        ctx.eval_moves(&mut moves);
        // a layer that leaves the bits as they were is not a peel: drop it, so the beam does not fill with equal copies
        moves.retain(|m| !(m.path.last().map_or(false, |p| p.starts_with("peel")) && m.gain < 1e-5));
        let mut pool: Vec<Cand> = cands.clone();
        pool.extend(moves);
        pool.sort_by(|a, b| b.score.partial_cmp(&a.score).unwrap());
        pool.truncate(spec.beam_k);
        cands = pool;
        report(round, &cands, best_prev);
        history.push(cands.clone());
        let g = cands[0].score - best_prev;
        if g < spec.beam_gain { small += 1; } else { small = 0; }
        if small >= 2 { break; }
    }
    let t_beam = t0.elapsed().as_secs_f64() - t_round0;
    // ---- stage 2: keys on the final top few and the top few of each earlier round; unit figures for the final top few
    let mut chosen: Vec<(CK, String)> = vec![];
    for (r, cs) in history.iter().enumerate() {
        let take = if r + 1 == history.len() { spec.final_keys } else { spec.round_keys };
        let mut n = 0;
        for c in cs { if n >= take { break; } if !chosen.iter().any(|x| x.0 == c.ck) { chosen.push((c.ck.clone(), format!("round {} rank {}", r, n + 1))); } n += 1; }
    }
    for (m, ck, _nm) in tpl_pass.iter().take(spec.tpl_keys) { if !chosen.iter().any(|x| x.0 == *ck) { chosen.push((ck.clone(), format!("template over random by {:.3}", m))); } }
    let final_set: HashSet<CK> = history.last().unwrap().iter().take(spec.final_keys).map(|c| c.ck.clone()).collect();
    let tkey: HashMap<Vec<i32>, char> = book.tkey.iter().cloned().collect();
    let mut groups: Vec<Vec<(CK, String)>> = vec![];
    { let mut ch2 = chosen.clone(); ch2.sort_by_key(|x| x.0.s); for c in ch2 { if groups.last().map_or(true, |g: &Vec<(CK, String)>| g[0].0.s != c.0.s) { groups.push(vec![]); } groups.last_mut().unwrap().push(c); } }
    let next = AtomicUsize::new(0);
    let res: Mutex<Vec<(usize, String)>> = Mutex::new(vec![]);
    std::thread::scope(|sc| { for _ in 0..spec.threads.max(1) { sc.spawn(|| loop {
        let gi = next.fetch_add(1, Ordering::SeqCst);
        if gi >= groups.len() { break; }
        let sd = match ctx.stream(groups[gi][0].0.s) { Some(x) => x, None => continue };
        for (ck, why) in &groups[gi] {
            let (u, ag) = match ctx.units_of(&sd, ck, true) { Some(x) => x, None => continue };
            let name = ctx.ckname(ck);
            let seed = hstr(&name);
            let mut txt = format!("{{\"type\":\"keys\",\"book\":\"{}\",\"chunking\":\"{}\",\"chosen as\":\"{}\"", jstr(&book.name), jstr(&name), why);
            if let Some(a) = ag { txt += &format!(",\"agreement with truth\":{}", r4(a)); }
            if final_set.contains(ck) {
                let (rip, flow) = unit_figs(&sd.st, &u, spec.shuffles, seed);
                txt += &format!(",\"unit ripple\":[{},{},{},{}],\"flow across joins\":{}", r4(rip[0]), r4(rip[1]), r4(rip[2]), r4(rip[3]), r4(flow));
            }
            if spec.keys && !langs.is_empty() {
                let pl = pool(&sd.st, &u, &sd.lsp);
                let mut figs = vec![];
                let mut bestk: Option<(f64, usize, usize)> = None;
                if let Some(f) = &counts_out { writeln!(f.lock().unwrap(), "{}", counts_json(&book.name, &name, &pl)).unwrap(); }
                let kt = std::time::Instant::now();
                let mut looked = 0u64;
                let mut unit_res: Vec<(f64, f64, Vec<usize>)> = vec![];
                for (li, (lg, scr)) in langs.iter().enumerate() {
                    // one unit a letter: from count tables (fast); runs of 1 to 3 units: the run-key fit on the units
                    let (b, key, n1) = count_key(&pl, lg, spec.count_restarts, 1, seed ^ li as u64);
                    let (bs, _k, n2) = count_key(&pl, scr, spec.count_restarts, 1, seed ^ 0x77 ^ li as u64);
                    looked += n1 + n2;
                    figs.push(format!("\"one unit {}\":{{\"bits\":{},\"scrambled bits\":{}}}", lg.name, r4(b), r4(bs)));
                    if bestk.map_or(true, |x| b < x.0) { bestk = Some((b, li, 1)); }
                    unit_res.push((b, bs, key));
                    if spec.run_keys {
                        let k1 = fit(&pl, lg, true, 3, seed ^ li as u64 ^ 3, spec.fast_moves, false);
                        let b3 = key_bits(&pl, lg, &k1, 3);
                        let ks = fit(&pl, scr, true, 3, seed ^ 0x77 ^ li as u64 ^ 3, spec.fast_moves, false);
                        let bs3 = key_bits(&pl, scr, &ks, 3);
                        figs.push(format!("\"runs {}\":{{\"bits\":{},\"scrambled bits\":{}}}", lg.name, r4(b3), r4(bs3)));
                        if bestk.map_or(true, |x| b3 < x.0) { bestk = Some((b3, li, 3)); }
                    }
                }
                let ksec = kt.elapsed().as_secs_f64();
                figs.push(format!("\"count-key moves looked at per second\":{:.0}", looked as f64 / ksec.max(1e-9)));
                let (b, li, mr) = bestk.unwrap();
                let (lg, scr) = &langs[li];
                let (over, ag, tf);
                if mr == 1 {
                    let k_even = count_key_even(&pl, lg, spec.count_restarts, 1, seed ^ 0x202);
                    over = unit_res[li].1 - b;
                    ag = count_agree(&pl, &unit_res[li].2, &k_even);
                    let ko = KeyOut { run: (0..pl.top).map(|x| x as u64 + 1).collect(), letter: (0..pl.top).map(|x| { let v = unit_res[li].2[x]; if v >= lg.letters.len() { -1 } else { v as i32 } }).collect(), count: counts_of(&pl, false).n[..pl.top].to_vec() };
                    tf = truth_found(&pl, lg, &ko, &tkey);
                } else {
                    let k_odd = fit(&pl, lg, true, mr, seed ^ 0x101, spec.fast_moves, false);
                    let k_even = fit(&pl, lg, false, mr, seed ^ 0x202, spec.fast_moves, false);
                    let ks = fit(&pl, scr, true, mr, seed ^ 0x303, spec.fast_moves, false);
                    over = key_bits(&pl, scr, &ks, mr) - b;
                    ag = agree(&k_odd, &k_even);
                    tf = truth_found(&pl, lg, &k_odd, &tkey);
                }
                txt += &format!(",\"language\":\"{}\",\"fit\":\"{}\",\"key saving\":{},\"over scrambled\":{},\"odd-even agreement\":{},{}{}",
                                lg.name, if mr == 3 { "runs" } else { "one unit" }, r4(sd.yard - b), r4(over), r4(ag), figs.join(","),
                                tf.map_or(String::new(), |x| format!(",\"true key found\":{}", r4(x))));
            }
            txt += "}";
            let order = chosen.iter().position(|x| x.0 == *ck).unwrap();
            res.lock().unwrap().push((order, txt));
        }
    }); } });
    let mut res = res.into_inner().unwrap();
    res.sort_by_key(|x| x.0);
    for (_o, t) in res { emit(t); }
    let t_keys = t0.elapsed().as_secs_f64() - t_round0 - t_beam;
    emit(format!("{{\"type\":\"book\",\"book\":\"{}\",\"streams\":{},\"chunkings\":{},\"pruned same stream\":{},\"rounds\":{},\"best score\":{},\"best chunking\":\"{}\",\"best layers\":{},\"round 0 seconds\":{:.1},\"beam seconds\":{:.1},\"keys seconds\":{:.1},\"round 0 chunkings per minute\":{:.0}}}",
        jstr(&book.name), ctx.defs.len(), rows.len(), total - rows.len(), history.len() - 1, r4(cands[0].score), jstr(&ctx.ckname(&cands[0].ck)), cands[0].layers.len(),
        t_round0, t_beam, t_keys, total as f64 / t_round0.max(1e-9) * 60.0));
    out.lock().unwrap().flush().unwrap();
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let get = |k: &str| args.iter().position(|a| a == k).and_then(|i| args.get(i + 1)).map(|s| s.as_str());
    let mut spec = read_spec(get("--spec"));
    if let Some(t) = get("--threads") { spec.threads = t.parse().unwrap(); }
    if let Some(t) = get("--beam-k") { spec.beam_k = t.parse().unwrap(); }
    let tables = get("--tables");
    let langs: Vec<(Lang, Lang)> = match tables { Some(d) if spec.keys => spec.langs.iter().map(|l| (load_lang(d, l), load_lang(d, &format!("{}_scrambled", l)))).collect(), _ => vec![] };
    let spec = Arc::new(spec); let langs = Arc::new(langs);
    let books = read_books();
    let out = Arc::new(Mutex::new(io::stdout()));
    let counts_out = get("--counts-out").map(|p| Mutex::new(std::fs::File::create(p).expect("counts file")));
    for (bi, b) in books.iter().enumerate() { run_book(bi, b, &spec, &langs, &out, &counts_out); }
}
