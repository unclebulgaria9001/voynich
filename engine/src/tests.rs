//! Quick checks on a tiny home-made language, so that they need no books and take seconds.
use crate::anneal::{self, Found, Problem};
use crate::bell::*;
use crate::lm::*;
use crate::make;
use crate::names;
use crate::text::{scramble, Book, Scramble};
use crate::util::Rng;
use crate::{gpu, margins};

/// Lines of made-up words with firm habits: syllables from a small stock, some words far commoner than others.
fn lines(seed: u64, n: usize) -> Vec<Vec<String>> {
    let mut stock = Rng::new(77);
    let syl = ["ta", "re", "mi", "lon", "ses", "qui", "bar", "do", "um", "est", "ca", "ne", "tis", "pro", "gu", "fe"];
    let words: Vec<String> = (0..300).map(|_| (0..1 + stock.below(3)).map(|_| syl[stock.below(16) as usize]).collect()).collect();
    let mut r = Rng::new(seed);
    (0..n).map(|_| (0..8).map(|_| words[(300.0 * r.unit() * r.unit()) as usize].clone()).collect()).collect()
}
fn opts() -> Opts {
    Opts { restarts: 40, iters: 30_000, em_restarts: 12, em_steps: 25, scrambles: 3, threads: 4, langs: vec!["test".into()], ..Opts::default() }
}
fn model(f: &Family, order: usize) -> Model {
    Model::build("test", &lines(1, 4000), &f.form, f.spaced, order)
}

#[test]
fn chances_add_up_to_one() {
    let m = model(&family("one").unwrap(), 3);
    for c in [0, 7, 55, 130] {
        let s: f64 = (0..m.base).map(|b| (m.table[c * m.base + b] as f64 / 1000.0).exp()).sum();
        assert!((s - 1.0).abs() < 0.01, "{s}");
    }
}

#[test]
fn junk_scores_below_language() {
    let m = model(&family("one").unwrap(), 4);
    let mut q = m.encode(&lines(2, 200));
    let good = m.mean_logp(&q);
    Rng::new(1).shuffle(&mut q);
    assert!(m.mean_logp(&q) < good - 1.0);
}

#[test]
fn pairs_scramble_keeps_the_habits_it_claims() {
    let b = Book::parse("daiin chol daiin\nshol chol qokeedy daiin\nchol dar", &[]).unwrap();
    let s = scramble(&b, Scramble::Pairs, &mut Rng::new(3));
    assert_eq!(s.lines[0][0], s.lines[0][2]);
    assert_eq!(s.lines[0][0], s.lines[1][3]);
    let shape = |b: &Book| b.lines.iter().map(|l| l.iter().map(|w| w.len()).collect::<Vec<_>>()).collect::<Vec<_>>();
    assert_eq!(shape(&b), shape(&s));
}

#[test]
fn backward_twice_is_the_same_book() {
    let b = Book::parse("daiin chol\nshol dar ol", &["ch".into(), "sh".into()]).unwrap();
    let mut r = Rng::new(1);
    let s = scramble(&scramble(&b, Scramble::Backward, &mut r), Scramble::Backward, &mut r);
    assert_eq!(b.lines, s.lines);
    assert_eq!(b.lines[0][1].len(), 3);
}

#[test]
fn the_running_score_matches_a_full_count() {
    for n in ["one", "several"] {
        let f = family(n).unwrap();
        let m = model(&f, 4);
        let b = make::make(&lines(5, 400), &f, &m, 2000, 0.0, 1).book;
        let p = problem(&b, &b.halves(12), &f, &m, &opts(), b.signs.len(), 6000);
        let r = anneal::chain(&p, &m.table, 4, 5000);
        assert_eq!(r.score, p.score(&m.table, &r.key));
        let mut q = Found { score: p.score(&m.table, &p.start_key(&mut Rng::new(8))), key: p.start_key(&mut Rng::new(8)) };
        anneal::polish(&p, &m.table, &mut q);
        assert_eq!(q.score, p.score(&m.table, &q.key));
    }
}

#[test]
fn planted_messages_come_back_and_beat_the_scrambles() {
    for n in ["one", "one-run", "several", "groups"] {
        let f = family(n).unwrap();
        let ms = [model(&f, 4)];
        let made = make::make(&lines(6, 2000), &f, &ms[0], 6000, 0.25, 2);
        let v = ring(&made.book, &f, &ms, &opts());
        let right = make::right(&made.truth, &v.reading, &made.book.halves(12));
        assert!(right > 0.8, "{n}: {right}");
        assert!(margins::reads(&v), "{n}: {}", v.lead_gain());
    }
}

#[test]
fn a_dressed_message_still_comes_back() {
    // About a third of the message words are given scribe's habits (added strokes, look-alike swaps). The answer
    // bookkeeping must stay right and the message must still be read.
    for n in ["one", "groups"] {
        let f = family(n).unwrap();
        let ms = [model(&f, 4)];
        let plain = make::make(&lines(6, 2000), &f, &ms[0], 6000, 0.0, 3);
        let made = make::make_dressed(&lines(6, 2000), &f, &ms[0], 6000, 0.0, 0.35, 3);
        let dressed: usize = made.book.lines.iter().flatten().map(|w| w.len()).sum();
        let bare: usize = plain.book.lines.iter().flatten().map(|w| w.len()).sum();
        assert!(dressed > bare, "{n}: dressing should add signs ({dressed} vs {bare})");
        let v = ring(&made.book, &f, &ms, &opts());
        let right = make::right(&made.truth, &v.reading, &made.book.halves(12));
        assert!(right > 0.6, "{n}: dressed reading only {right}");
        assert!(margins::reads(&v), "{n}: {}", v.lead_gain());
    }
}

#[test]
fn a_book_of_habit_only_gives_no_reading() {
    let f = family("several").unwrap();
    let ms = [model(&f, 4)];
    let made = make::make(&lines(6, 2000), &f, &ms[0], 6000, 0.0, 2);
    let junk = scramble(&made.book, Scramble::Pairs, &mut Rng::new(99));
    assert!(!margins::reads(&ring(&junk, &f, &ms, &opts())));
}

#[test]
fn designs_are_read_and_solved() {
    let d = Design::parse("t", "signs_per_vowel 2 # two\nsigns_per_consonant 1-2\nempty_signs 2\ndoubled_letters yes\npair_signs qu\ncode_words 3").unwrap();
    assert_eq!((d.vowel, d.consonant, d.empty, d.codewords), (2, (2, 1), 2, 3));
    assert!(Design::parse("t", "surprise 3").is_err());
    let f = design_family(d);
    let ms = [model(&f, 4)];
    assert!(ms[0].units.iter().any(|u| u == EMPTY) && ms[0].units.iter().any(|u| u == "qu"));
    let made = make::make(&lines(6, 2000), &f, &ms[0], 8000, 0.0, 2);
    let v = ring(&made.book, &f, &ms, &opts());
    let right = make::right(&made.truth, &v.reading, &made.book.halves(12));
    assert!(right > 0.7, "{right}");
}

#[test]
fn pins_are_kept() {
    let f = family("several").unwrap();
    let m = model(&f, 4);
    let made = make::make(&lines(6, 2000), &f, &m, 3000, 0.0, 2);
    let o = Opts { pins: vec![(made.book.signs[0].clone(), "a".into())], ..opts() };
    let p = problem(&made.book, &made.book.halves(12), &f, &m, &o, made.book.signs.len(), 6000);
    let r = anneal::chain(&p, &m.table, 4, 5000);
    assert_eq!(m.units[r.key[0] as usize], "a");
}

#[test]
fn wrong_dealing_leaves_no_page_its_own_names() {
    let bank: names::Bank = (0..50).map(|i| if i % 7 == 0 { vec![] } else { vec![(format!("name{i}"), 1.0)] }).collect();
    let d = names::deal_wrong(&bank, 10, &mut Rng::new(4));
    assert!((0..50).all(|i| bank[i].is_empty() == d[i].is_empty() && (bank[i].is_empty() || bank[i] != d[i])));
}

#[test]
fn right_names_are_found_and_wrong_ones_are_not() {
    let f = family("several").unwrap();
    let ms = [model(&f, 4)];
    let plain = make::make(&lines(6, 2000), &f, &ms[0], 8000, 0.0, 2);
    let things: Vec<names::Hint> = (0..20).map(|i| vec![(lines(500 + i, 1).concat().concat().chars().take(8).collect(), 1.0)]).collect();
    for (share, want) in [(1.0, true), (0.0, false)] {
        let (made, page_of, bank) = make::herbal(&plain, &ms[0], &things, share, &mut Rng::new(9));
        let v = names::ring(&made.book, &page_of, &bank, &f, &ms, &opts(), 20);
        assert_eq!(margins::named(&v), want, "{} {:?}", v.kept_back, v.wrong);
    }
}

#[test]
fn the_card_walks_the_same_path_as_the_processor() {
    for (n, order) in [("one", 4), ("several", 5)] {
        let f = family(n).unwrap();
        let m = model(&f, order);
        let b = make::make(&lines(5, 400), &f, &m, 2000, 0.0, 1).book;
        let p: Problem = problem(&b, &b.halves(12), &f, &m, &opts(), b.signs.len(), 6000);
        match gpu::run(&p, &m.table, 3, 40, 2000) {
            Ok(g) => {
                let c: Vec<Found> = anneal::run_cpu(&p, &m.table, 3, 40, 2000, 4);
                assert_eq!(c, g);
            }
            Err(e) => eprintln!("no card, not checked: {e}"),
        }
    }
}

#[test]
fn word_tables_are_found_without_a_language() {
    // 12 fronts and 12 backs, every word one of each, half of them with a lead that means nothing
    let mut r = Rng::new(5);
    let sign = |r: &mut Rng, lo: u32| (lo + r.below(8)) as u8;
    let fronts: Vec<Vec<u8>> = (0..12).map(|_| (0..2).map(|_| sign(&mut r, 0)).collect()).collect();
    let backs: Vec<Vec<u8>> = (0..12).map(|_| (0..2).map(|_| sign(&mut r, 8)).collect()).collect();
    let mut words = std::collections::HashMap::new();
    for i in 0..3000 {
        let lead: &[u8] = if i % 2 == 0 { &[16] } else { &[] };
        let w = [lead, &fronts[r.below(12) as usize], &backs[r.below(12) as usize]].concat();
        *words.entry(w).or_insert(0.0) += 1.0;
    }
    let t = crate::groups::Tables::learn(&words);
    let good = words.keys().filter(|w| t.cut(w).is_some_and(|c| c.0 == w.len() - 4 && c.1 == 2)).count();
    assert!(good as f64 > 0.9 * words.len() as f64, "{good} of {}", words.len());
}

#[test]
fn a_key_beside_the_text_is_found_only_when_it_is_the_key() {
    use crate::beside;
    let m = model(&families()[0], 4);
    let e = beside::Effort { restarts: 12, iters: 20_000, deals: 2, threads: 4, seed: 3, heat: (0.02, 0.0004) };
    for (name, way) in beside::WAYS {
        for linked in [true, false] {
            let (ps, signs, truth) = beside::make(&lines(5, 6000), &m, way, 20, linked, 0.0, 9);
            let v = beside::ring(&ps, signs, way, std::slice::from_ref(&m), &e);
            println!("{name} linked {linked}: right {:.2}, lead {:.3}", beside::right(&v, &truth), v.lead());
            assert!(!margins::beside(&v) || linked, "{name}: a link where there is none");
            assert!(margins::beside(&v) || !linked || way == beside::Way::Pick, "{name}: link missed");
        }
    }
    let none = beside::Effort { deals: 0, ..e };
    let (ps, signs, _) = beside::make(&lines(5, 6000), &m, beside::Way::Start, 4, true, 0.0, 9);
    assert!(!margins::beside(&beside::ring(&ps, signs, beside::Way::Start, std::slice::from_ref(&m), &none)));
}

#[test]
fn a_stream_is_cut_as_asked() {
    let b = Book::stream("01010 11100\n01010 1", 5).unwrap();
    let all: Vec<String> = b.lines.iter().flatten().flatten().map(|&x| b.signs[x as usize].clone()).collect();
    assert_eq!(all, ["01010", "11100", "01010"]);
    assert_eq!(Book::stream("a bb a c", 0).unwrap().n_signs(), 4);
}
