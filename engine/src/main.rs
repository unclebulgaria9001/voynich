//! finder: search a book of unknown signs for a readable message, and say honestly when there is none.
mod anneal;
mod bell;
mod beside;
mod gpu;
mod groups;
mod lm;
mod make;
mod margins;
mod names;
#[cfg(test)]
mod tests;
mod text;
mod util;

use bell::*;
use lm::*;
use std::io::Write;
use std::path::{Path, PathBuf};
use text::Book;
use util::{jnums, jstr};

const HELP: &str = "finder <command> [settings]

  search <book.txt>     look for a message in a book (one line a line, words split by spaces); writes JSON
  proof                 hide old texts in made-up codes and see which come back
  empty <book> ...      run the same search on books with no message (.txt, or .tsv with the text in column 3)
  known <signs.txt> <answer.txt> <teaching text.txt>   a solved cipher as a check (sign numbers, spaces between)
  names <book.tsv>      search with names of drawn things as hints (bank=, things=); the book has page, line, text
  names-proof           hide names in made-up herbals (bank=) and see how many right names are needed
  beside <text.tsv>     passages with a key word beside them: each line is `text <tab> side word`
  beside-proof          the same on made-up books (passages=)
  speed                 keys tried each second, on the processor and on the graphics card
  gpu-check             does the graphics card give exactly the processor's scores and keys?
  models                how well each language model guesses books it never saw

settings (name=value):
  family=one,several,...   default: all.   designs=designs   folder of key design tables to run as well
  langs=latin,italian,german   or langs=all
  restarts=40 iters=60000      letter search: restarts per language, keys per restart
  starts=30 steps=40           group search: starts per language, improvement steps per start
  scrambles=9 threads=10 seed=1 cap=6000 order=4 t0=0.02 t1=0.0004 block=12
  gpu=yes                      use the graphics card for the letter search
  books=../data/compare        where the old texts are
  join=ch,sh                   runs of characters to read as one sign
  stream=yes                   the file is a plain run of signs with spaces between them, not lines of words
  cut=5                        the same, but the file is one run of characters: every 5 of them are one sign
  habits=file                  known habits to undo first: lines of `signs what-they-count-as`
  pins=file                    lines of `word meaning` that are taken as given
  out=file                     where to write the JSON (search) or the table (proof, empty)
  log=searches.csv             list of every search tried, with its number of keys
  show-text=yes                write the decoded text too. Off by default. Only for made-up books
  bank=names.tsv things=pages.tsv part=20   name bank (columns thing, language, name), the things guessed for each page
                        (columns page, thing), and pages in a part of the book when names are dealt to wrong pages
  least=5                      shortest name used, in letters
  rights=1,0.5,0.25,0.1        share of pages with a right name  (names-proof)
  change=0,0.1,0.35          share of message words given a writing habit  (proof)
  passages=20,30,45            (beside-proof)
  sizes=2000,10000 fillers=0,0.5 seeds=1,2      (proof)";

struct Args {
    files: Vec<String>,
    o: Opts,
    families: Vec<Family>,
    out: Option<String>,
    log: String,
    show: bool,
    join: Vec<String>,
    stream: bool,
    cut: usize,
    habits: Vec<(String, String)>,
    sizes: Vec<usize>,
    fillers: Vec<f64>,
    seeds: Vec<u64>,
    bank: Option<String>,
    things: Option<String>,
    part: usize,
    least: usize,
    rights: Vec<f64>,
    passages: Vec<usize>,
    changes: Vec<f64>,
}

fn num<T: std::str::FromStr>(v: &str) -> T {
    v.parse().unwrap_or_else(|_| panic!("not a number: {v}"))
}
fn many<T: std::str::FromStr>(v: &str) -> Vec<T> {
    v.split(',').map(num).collect()
}

fn read_args(a: &[String]) -> Args {
    let mut r = Args {
        files: vec![],
        o: Opts::default(),
        families: families(),
        out: None,
        log: "out/searches.csv".into(),
        show: false,
        join: vec![],
        stream: false,
        cut: 0,
        habits: vec![],
        sizes: vec![2000, 5000, 20000],
        fillers: vec![0.0, 0.25, 0.5],
        seeds: vec![1],
        bank: None,
        things: None,
        passages: vec![20, 30, 45],
        changes: vec![0.0],
        part: 20,
        least: 5,
        rights: vec![1.0, 0.5, 0.25, 0.1, 0.0],
    };
    let mut designs = vec![];
    for x in a {
        let Some((k, v)) = x.split_once('=') else {
            r.files.push(x.clone());
            continue;
        };
        match k {
            "family" => r.families = v.split(',').filter(|n| *n != "none").map(|n| family(n).unwrap_or_else(|| panic!("no family {n}"))).collect(),
            "designs" => {
                let mut p: Vec<PathBuf> = std::fs::read_dir(v).expect("designs folder").map(|e| e.unwrap().path()).collect();
                p.sort();
                designs = p.iter().map(|p| design_family(Design::load(p).unwrap())).collect();
            }
            "langs" if v == "all" => r.o.langs = LANGS.iter().map(|l| l.name.to_string()).collect(),
            "langs" => r.o.langs = v.split(',').map(|s| s.to_string()).collect(),
            "stream" => r.stream = v == "yes",
            "cut" => (r.stream, r.cut) = (true, num(v)),
            "passages" => r.passages = many(v),
            "change" => r.changes = many(v),
            "restarts" => r.o.restarts = num(v),
            "iters" => r.o.iters = num(v),
            "starts" => r.o.em_restarts = num(v),
            "steps" => r.o.em_steps = num(v),
            "scrambles" => r.o.scrambles = num(v),
            "threads" => r.o.threads = num(v),
            "seed" => r.o.seed = num(v),
            "cap" => r.o.cap = num(v),
            "order" => r.o.order = num(v),
            "block" => r.o.block = num(v),
            "t0" => r.o.t0 = num(v),
            "t1" => r.o.t1 = num(v),
            "gpu" => r.o.gpu = v == "yes",
            "books" => r.o.books = v.into(),
            "join" => r.join = v.split(',').map(|s| s.to_string()).collect(),
            "habits" => {
                let t = std::fs::read_to_string(v).expect("habits file");
                let lines = t.lines().map(|l| l.split('#').next().unwrap().trim()).filter(|l| !l.is_empty());
                r.habits = lines.map(|l| l.split_once(' ').expect("two columns")).map(|(a, b)| (a.into(), b.trim().into())).collect();
            }
            "pins" => {
                let t = std::fs::read_to_string(v).expect("pins file");
                r.o.pins = t.lines().filter_map(|l| l.split_once(char::is_whitespace)).map(|(a, b)| (a.into(), b.trim().into())).collect();
            }
            "out" => r.out = Some(v.into()),
            "log" => r.log = v.into(),
            "show-text" => r.show = v == "yes",
            "sizes" => r.sizes = many(v),
            "fillers" => r.fillers = many(v),
            "seeds" => r.seeds = many(v),
            "bank" => r.bank = Some(v.into()),
            "things" => r.things = Some(v.into()),
            "least" => r.least = num(v),
            "part" => r.part = num(v),
            "rights" => r.rights = many(v),
            _ => panic!("unknown setting {k}\n\n{HELP}"),
        }
    }
    r.families.extend(designs);
    if r.stream {
        // a stream has no words, so only searches that ignore spaces make sense, and its few lines take turns
        r.families.retain(|f| !f.spaced && f.kind != Kind::Parts);
        r.o.block = 1;
    }
    r
}

fn append(path: &str, head: &str, line: &str) {
    if let Some(d) = Path::new(path).parent() {
        let _ = std::fs::create_dir_all(d);
    }
    let new = !Path::new(path).exists();
    let mut f = std::fs::OpenOptions::new().create(true).append(true).open(path).expect("cannot write the list");
    if new {
        writeln!(f, "{head}").unwrap();
    }
    writeln!(f, "{line}").unwrap();
}

const SEARCH_HEAD: &str = "book,signs,family,languages,keys_on_the_book,comparison_runs,keys_on_each_comparison,keys_in_all,seed,card,lead,reading";

/// A list of every search tried: more keys mean more lucky hits, so nothing may be left out.
fn log_search(a: &Args, what: &str, b: &Book, v: &Verdict) {
    let copies = 1 + v.scr.len() as u64;
    append(
        &a.log,
        SEARCH_HEAD,
        &format!(
            "{what},{},{},{},{},{},{},{},{},{},{:.4},{}",
            b.n_signs(), v.family.name, a.o.langs.join("+"), v.tried, v.scr.len(), v.tried, v.tried * copies, a.o.seed, a.o.gpu, v.lead_gain(), margins::reads(v)
        ),
    );
}

fn json(v: &Verdict, reading: Option<&Reading>) -> String {
    let scr = |f: fn(&(text::Scramble, String, f64, f64)) -> f64| jnums(&v.scr.iter().map(f).collect::<Vec<_>>());
    let mut s = format!(
        "{{\"family\": {}, \"what\": {}, \"reading\": {}, \"margin\": {:.3}, \"lead\": {:.4}, \"lead_over_habit\": {:.4}, \"language\": {}, \"found_half\": {:.4}, \"kept_back_half\": {:.4}, \"kept_back_gain\": {:.4}, \"scrambles_kept_back\": {}, \"scrambles_gain\": {}, \"scramble_kinds\": [{}], \"languages\": {{{}}}, \"keys_tried\": {}, \"keys_tried_on_each_scramble\": {}, \"seconds\": {:.1}",
        jstr(&v.family.name), jstr(&v.family.what), margins::reads(v), margins::margin(&v.family, v.signs), v.lead(), v.lead_gain(), jstr(&v.lang), v.train, v.held.plain, v.held.gain,
        scr(|x| x.2), scr(|x| x.3),
        v.scr.iter().map(|x| jstr(&format!("{:?}", x.0))).collect::<Vec<_>>().join(", "),
        v.per_lang.iter().map(|(l, x)| format!("{}: {:.4}", jstr(l), x)).collect::<Vec<_>>().join(", "),
        v.tried, v.tried, v.secs
    );
    if let Some(r) = reading {
        let t: Vec<String> = r.iter().map(|l| jstr(&l.iter().map(|x| x.1.as_str()).collect::<String>())).collect();
        s += &format!(", \"kept_back_text\": [{}]", t.join(", "));
    }
    s + "}"
}

/// A book's text with known habits undone (the same for the book and all its scrambles).
fn parse(t: &str, a: &Args) -> Book {
    let t = a.habits.iter().fold(t.to_string(), |t, (from, to)| t.replace(from, to));
    if a.stream {
        return Book::stream(&t, a.cut).unwrap_or_else(|e| panic!("{e}"));
    }
    Book::parse(&t, &a.join).unwrap_or_else(|e| panic!("{e}"))
}

fn load_book(p: &str, a: &Args) -> Book {
    let t = std::fs::read_to_string(p).unwrap_or_else(|e| panic!("cannot read the book: {e}"));
    let t = if p.ends_with(".tsv") { t.lines().filter_map(|l| l.split('\t').nth(2)).collect::<Vec<_>>().join("\n") } else { t };
    parse(&t, a)
}

fn search(a: &Args) {
    let b = load_book(&a.files[0], a);
    let mut done = vec![];
    for fam in &a.families {
        let v = ring(&b, fam, &fam.models(&a.o), &a.o);
        log_search(a, "search", &b, &v);
        eprintln!("{:<24} {:<9} lead {:+.3} (needs {:.3}) {} {:.0}s", fam.name, v.lang, v.lead_gain(), margins::margin(fam, v.signs), if margins::reads(&v) { "READING" } else { "no reading" }, v.secs);
        done.push(json(&v, if a.show { Some(&v.reading) } else { None }));
    }
    let keys = a.families.len();
    let s = format!(
        "{{\"signs\": {}, \"different_signs\": {}, \"words\": {}, \"lines\": {}, \"seed\": {}, \"card\": {}, \"families_tried\": {keys}, \"decoded_text_written\": {},\n \"families\": [\n  {}\n ]}}\n",
        b.n_signs(), b.signs.len(), b.n_words(), b.lines.len(), a.o.seed, a.o.gpu, a.show, done.join(",\n  ")
    );
    match &a.out {
        Some(p) => std::fs::write(p, s).expect("cannot write the answer"),
        None => print!("{s}"),
    }
}

const HEAD: &str = "kind,family,signs,different_signs,filler,true_language,language,pieces_right,lead,lead_over_habit,reading,seconds,keys";
const PROOF_HEAD: &str = "kind,family,signs,different_signs,filler,changed,true_language,language,pieces_right,lead,lead_over_habit,reading,seconds,keys";

fn proof(a: &Args) {
    let out = a.out.clone().unwrap_or("out/proof.csv".into());
    for fam in &a.families {
        let ms = fam.models(&a.o);
        for lg in &a.o.langs {
            let lines = books_of(&a.o.books, lg, true);
            if lines.is_empty() {
                continue;
            }
            let mm = Model::load(&a.o.books, lg, &fam.form, fam.spaced, 2);
            for &n in &a.sizes {
                for &fl in &a.fillers {
                    for &ch in &a.changes {
                        for &seed in &a.seeds {
                            let made = make::make_dressed(&lines, fam, &mm, n, fl, ch, seed * 1000 + n as u64);
                            if made.book.n_signs() < n * 8 / 10 {
                                continue; // the old text is too short for this size
                            }
                            let mut o = a.o.clone();
                            o.seed = seed;
                            let v = ring(&made.book, fam, &ms, &o);
                            let right = make::right(&made.truth, &v.reading, &made.book.halves(o.block));
                            let l = format!(
                                "planted,{},{},{},{},{},{},{},{:.3},{:.4},{:.4},{},{:.1},{}",
                                fam.name, made.book.n_signs(), made.book.signs.len(), fl, ch, lg, v.lang, right, v.lead(), v.lead_gain(), margins::reads(&v), v.secs, v.tried
                            );
                            println!("{l}");
                            append(&out, PROOF_HEAD, &l);
                            log_search(a, "planted", &made.book, &v);
                        }
                    }
                }
            }
        }
    }
}

fn empty(a: &Args) {
    let out = a.out.clone().unwrap_or("out/empty.csv".into());
    for fam in &a.families {
        let ms = fam.models(&a.o);
        for f in &a.files {
            let whole = load_book(f, a);
            let p = Path::new(f);
            let name = format!("{}/{}", p.parent().and_then(|x| x.file_name()).map_or("".into(), |x| x.to_string_lossy()), p.file_stem().unwrap().to_string_lossy());
            for &n in &a.sizes {
                // the first lines, up to about n signs
                let mut b = whole.clone();
                let mut t = 0;
                let k = b.lines.iter().position(|l| {
                    t += l.iter().map(|w| w.len()).sum::<usize>();
                    t >= n
                });
                b.lines.truncate(k.map_or(b.lines.len(), |k| k + 1));
                let v = ring(&b, fam, &ms, &a.o);
                let l = format!(
                    "{name},{},{},{},,,{},,{:.4},{:.4},{},{:.1},{}",
                    fam.name, b.n_signs(), b.signs.len(), v.lang, v.lead(), v.lead_gain(), margins::reads(&v), v.secs, v.tried
                );
                println!("{l}");
                append(&out, HEAD, &l);
                log_search(a, &name, &b, &v);
            }
        }
    }
}

fn log_names(a: &Args, what: &str, b: &Book, fam: &Family, v: &names::Named) {
    append(
        &a.log,
        SEARCH_HEAD,
        &format!(
            "{what},{},{},{},{},{},{},{},{},false,{:.4},{}",
            b.n_signs(), fam.name, a.o.langs.join("+"), v.keys, v.wrong.len(), v.keys, v.keys * (1 + v.wrong.len() as u64), a.o.seed, v.lead(), margins::named(v)
        ),
    );
}

fn names_search(a: &Args) {
    let read = |p: &str| std::fs::read_to_string(p).unwrap_or_else(|e| panic!("cannot read {p}: {e}"));
    let (text, page_of, pages) = names::read_pages(&read(&a.files[0]));
    let b = parse(&text, a);
    let things = a.things.as_ref().map(|p| read(p));
    let bank = names::read_bank(&read(a.bank.as_ref().expect("bank= is needed")), things.as_deref(), &pages, a.least);
    let mut done = vec![];
    for fam in &a.families {
        let v = names::ring(&b, &page_of, &bank, fam, &fam.models(&a.o), &a.o, a.part);
        log_names(a, "names", &b, fam, &v);
        done.push(format!(
            "{{\"family\": {}, \"reading\": {}, \"language\": {}, \"left_out_pages_name_score\": {:.2}, \"wrong_page_runs\": {}, \"left_out_pages_with_a_name\": {}, \"left_out_pages_that_have_names\": {}, \"language_gain\": {:.4}, \"keys_tried\": {}, \"seconds\": {:.1}}}",
            jstr(&fam.name), margins::named(&v), jstr(&v.lang), v.kept_back, jnums(&v.wrong), v.pages_hit, v.pages_named, v.gain, v.keys, v.secs
        ));
    }
    let s = format!("{{\"pages\": {}, \"families\": [\n  {}\n]}}\n", pages.len(), done.join(",\n  "));
    match &a.out {
        Some(p) => std::fs::write(p, s).expect("cannot write the answer"),
        None => print!("{s}"),
    }
}

fn names_proof(a: &Args) {
    let out = a.out.clone().unwrap_or("out/names.csv".into());
    let rows = names::read_names(&std::fs::read_to_string(a.bank.as_ref().expect("bank= is needed")).expect("cannot read the bank"), a.least);
    for fam in &a.families {
        let ms = fam.models(&a.o);
        for lg in &a.o.langs {
            let lines = books_of(&a.o.books, lg, true);
            let mm = Model::load(&a.o.books, lg, &fam.form, fam.spaced, 2);
            // things with a name in this language; that name first, then a few names in other languages
            let mut things: Vec<(String, names::Hint)> = vec![];
            for own in [true, false] {
                for (r, w, trust) in &rows {
                    if r["language"].to_lowercase().contains(lg.as_str()) != own || !w.is_ascii() {
                        continue;
                    }
                    match things.iter_mut().find(|t| t.0 == r["thing"]) {
                        Some(t) if t.1.len() < 6 && !t.1.iter().any(|x| x.0 == *w) => t.1.push((w.clone(), *trust)),
                        None if own => things.push((r["thing"].clone(), vec![(w.clone(), *trust)])),
                        _ => {}
                    }
                }
            }
            let things: Vec<names::Hint> = things.into_iter().map(|t| t.1).collect();
            for &n in &a.sizes {
                for &right in &a.rights {
                    for &fl in &a.fillers {
                        for &seed in &a.seeds {
                            let plain = make::make(&lines, fam, &mm, n, fl, seed * 1000 + n as u64);
                            let (made, page_of, bank) = make::herbal(&plain, &mm, &things, right, &mut util::Rng::new(seed + 5));
                            let mut o = a.o.clone();
                            o.seed = seed;
                            let v = names::ring(&made.book, &page_of, &bank, fam, &ms, &o, a.part);
                            let half: Vec<bool> = page_of.iter().map(|p| p % 2 == 0).collect();
                            let l = format!(
                                "{},{},{fl},{lg},{},{right},{},{},{},{:.3},{:.1},{:.1},{:.3},{},{:.1}",
                                fam.name, made.book.n_signs(), v.lang, bank.len(), v.pages_hit, v.pages_named, make::right(&made.truth, &v.reading, &half), v.kept_back, v.lead(), v.gain, margins::named(&v), v.secs
                            );
                            println!("{l}");
                            append(&out, "family,signs,filler,true_language,language,share_of_right_names,pages,left_out_pages_hit,left_out_pages_named,pieces_right,name_score,lead_over_wrong_pages,language_gain,reading,seconds", &l);
                            log_names(a, "herbal", &made.book, fam, &v);
                        }
                    }
                }
            }
        }
    }
}

fn effort(a: &Args, seed: u64) -> beside::Effort {
    let o = &a.o;
    beside::Effort { restarts: o.restarts, iters: o.iters, deals: o.scrambles, threads: o.threads, seed, heat: (o.t0, o.t1) }
}
fn plain_models(a: &Args, langs: &[String]) -> Vec<Model> {
    langs.iter().map(|l| Model::load(&a.o.books, l, &Form::Letters, true, a.o.order)).collect()
}

/// Every search goes on the list, with its keys.
fn log_beside(a: &Args, what: &str, way: &str, n: usize, v: &beside::Beside) {
    let l = format!("{what},{n} passages,beside {way},{},{},{},{},{},{},false,{:.4},{}", a.o.langs.join("+"), v.keys, v.wrong.len(), v.keys, v.keys * (1 + v.wrong.len() as u64), a.o.seed, v.lead(), margins::beside(v));
    append(&a.log, SEARCH_HEAD, &l);
}

fn beside_search(a: &Args) {
    let t = std::fs::read_to_string(&a.files[0]).unwrap_or_else(|e| panic!("cannot read {}: {e}", a.files[0]));
    let t = a.habits.iter().fold(t, |t, (from, to)| t.replace(from, to));
    let (ps, signs) = beside::parse(&t);
    let ms = plain_models(a, &a.o.langs);
    let mut j = vec![];
    for (name, way) in beside::WAYS {
        let v = beside::ring(&ps, signs.len(), way, &ms, &effort(a, a.o.seed));
        log_beside(a, "beside", name, ps.len(), &v);
        eprintln!("{name:<16} {:<9} lead {:+.3} (needs {:.3}) {}", v.lang, v.lead(), margins::beside_mark(way, ps.len()), if margins::beside(&v) { "LINK FOUND" } else { "no link" });
        let text = if a.show { format!(",\"kept_back_text\":[{}]", v.text.iter().map(|x| jstr(&x.1)).collect::<Vec<_>>().join(",")) } else { String::new() };
        j.push(format!(
            "{{\"way\":{},\"link\":{},\"margin\":{},\"lead\":{:.4},\"language\":{},\"kept_back_passages\":{:.4},\"wrong_side_words\":{},\"keys_tried\":{},\"keys_tried_on_each_wrong_dealing\":{},\"seconds\":{:.1}{text}}}",
            jstr(name), margins::beside(&v), margins::beside_mark(way, ps.len()), v.lead(), jstr(&v.lang), v.own, jnums(&v.wrong), v.keys, v.keys, v.secs
        ));
    }
    let j = format!("{{\"passages\":{},\"signs\":{},\"ways\":[\n{}\n]}}\n", ps.len(), signs.len(), j.join(",\n"));
    match &a.out {
        Some(p) => std::fs::write(p, j).expect("cannot write the answer"),
        None => print!("{j}"),
    }
}

fn beside_proof(a: &Args) {
    let out = a.out.clone().unwrap_or("out/beside.csv".into());
    let ms = plain_models(a, &a.o.langs);
    for (lg, m) in a.o.langs.iter().zip(&ms) {
        let lines = books_of(&a.o.books, lg, true);
        for (name, way) in beside::WAYS {
            for &n in &a.passages {
                for linked in [true, false] {
                    for &fl in &a.fillers {
                        for &seed in &a.seeds {
                            let (ps, signs, truth) = beside::make(&lines, m, way, n, linked, fl, seed * 1000 + n as u64);
                            let v = beside::ring(&ps, signs, way, &ms, &effort(a, seed));
                            let words: usize = ps.iter().map(|p| p.words.len()).sum();
                            let l = format!("{name},{n},{words},{fl},{linked},{lg},{},{:.3},{:.4},{:.4},{},{:.1},{}", v.lang, beside::right(&v, &truth), v.own, v.lead(), margins::beside(&v), v.secs, v.keys);
                            println!("{l}");
                            append(&out, "way,passages,words,filler,side_word_is_the_key,true_language,language,letters_right,kept_back_score,lead,link_found,seconds,keys", &l);
                            log_beside(a, "beside-proof", name, n, &v);
                        }
                    }
                }
            }
        }
    }
}

fn known(a: &Args) {
    let read = |p: &str| std::fs::read_to_string(p).unwrap_or_else(|e| panic!("cannot read {p}: {e}"));
    let signs: Vec<u8> = read(&a.files[0]).split_whitespace().map(num).collect();
    let fold = |t: &str| clean(t).concat().concat();
    let answer: Vec<char> = fold(&read(&a.files[1])).chars().collect();
    let m = Model::build("teaching text", &clean(&read(&a.files[2])), &Form::Letters, false, a.o.order);
    let s = *signs.iter().max().unwrap() as usize + 1;
    let p = anneal::Problem::new(&[signs.clone()], s, &m, false, vec![], a.o.t0, a.o.t1);
    let t = std::time::Instant::now();
    let runs = if a.o.gpu { gpu::run(&p, &m.table, a.o.seed, a.o.restarts, a.o.iters).expect("graphics card") } else { anneal::run_cpu(&p, &m.table, a.o.seed, a.o.restarts, a.o.iters, a.o.threads) };
    let secs = t.elapsed().as_secs_f64();
    let share = |k: &[u8]| signs.iter().zip(&answer).filter(|(x, c)| m.units[k[**x as usize] as usize] == c.to_string()).count();
    let mut f = runs.iter().max_by_key(|f| f.score).unwrap().clone();
    anneal::polish(&p, &m.table, &mut f);
    // the answer's own score, to tell a search that failed from a language model that misleads
    let mut votes = vec![vec![0u32; m.k]; s];
    for (x, c) in signs.iter().zip(&answer) {
        votes[*x as usize][m.units.iter().position(|u| *u == c.to_string()).unwrap()] += 1;
    }
    let mut truth: Vec<u8> = votes.iter().map(|v| (0..m.k).max_by_key(|&i| v[i]).unwrap() as u8).collect();
    truth.push(m.k as u8);
    println!(
        "letters right: {} of {}; score {} (the true key scores {}); {} restarts of {} keys in {:.1}s, {:.0} keys a second",
        share(&f.key), signs.len(), f.score, p.score(&m.table, &truth), a.o.restarts, a.o.iters, secs, a.o.restarts as f64 * a.o.iters as f64 / secs
    );
}

fn sample(a: &Args, fam: &Family, n: usize) -> (Model, anneal::Problem) {
    let m = Model::load(&a.o.books, "latin", &fam.form, fam.spaced, fam.order(a.o.order));
    let made = make::make(&read_books(&a.o.books, lang("latin").unwrap().test), fam, &m, n, 0.0, 5);
    let s = made.book.signs.len();
    let mut q = vec![s as u8];
    for w in made.book.lines.iter().flatten() {
        q.extend(w);
        if fam.spaced {
            q.push(s as u8);
        }
    }
    if !fam.spaced {
        q.remove(0);
    }
    let p = anneal::Problem::new(&[q], s, &m, fam.kind == Kind::OneToOne, vec![], a.o.t0, a.o.t1);
    (m, p)
}

fn speed(a: &Args) {
    println!("family,signs_of_text,order,back_end,restarts,keys,seconds,keys_a_second");
    for fam in a.families.iter().filter(|f| !matches!(f.kind, Kind::Groups | Kind::Parts)) {
        for &n in &a.sizes {
            let (m, p) = sample(a, fam, n);
            let t = std::time::Instant::now();
            let r = anneal::run_cpu(&p, &m.table, 1, a.o.restarts, a.o.iters, a.o.threads);
            let s = t.elapsed().as_secs_f64();
            let k = r.len() as u64 * a.o.iters as u64;
            println!("{},{},{},processor x{},{},{},{:.2},{:.0}", fam.name, p.n, p.order, a.o.threads, r.len(), k, s, k as f64 / s);
            let g = 8192;
            let t = std::time::Instant::now();
            match gpu::run(&p, &m.table, 1, g, a.o.iters) {
                Ok(r) => {
                    let s = t.elapsed().as_secs_f64();
                    let k = r.len() as u64 * a.o.iters as u64;
                    println!("{},{},{},graphics card,{},{},{:.2},{:.0}", fam.name, p.n, p.order, r.len(), k, s, k as f64 / s);
                }
                Err(e) => println!("{},{},{},graphics card,,,,none: {e}", fam.name, p.n, p.order),
            }
        }
    }
}

fn gpu_check(a: &Args) {
    let mut bad = 0;
    for fam in a.families.iter().filter(|f| !matches!(f.kind, Kind::Groups | Kind::Parts)) {
        let (m, p) = sample(a, fam, a.sizes[0]);
        let c = anneal::run_cpu(&p, &m.table, 9, a.o.restarts, a.o.iters, a.o.threads);
        let g = gpu::run(&p, &m.table, 9, a.o.restarts, a.o.iters).unwrap_or_else(|e| panic!("no graphics card: {e}"));
        let same = c.iter().zip(&g).filter(|(x, y)| x == y).count();
        let off = c.iter().zip(&g).map(|(x, y)| (x.score - y.score).abs()).max().unwrap();
        let recount = g.iter().filter(|f| p.score(&m.table, &f.key) == f.score).count();
        println!("{:<24} same score and key: {same} of {}; largest difference {off}; card's scores confirmed by a full recount: {recount}", fam.name, c.len());
        bad += c.len() - same;
    }
    println!("{}", if bad == 0 { "the card and the processor agree exactly" } else { "THEY DIFFER" });
}

fn models(a: &Args) {
    println!("language,letters,run_length,nats_per_letter_on_its_teaching_books,on_unseen_books,letters_shuffled");
    for l in LANGS {
        for order in 3..=5 {
            let m = Model::load(&a.o.books, l.name, &Form::Letters, true, order);
            let own = m.mean_logp(&m.encode(&read_books(&a.o.books, l.train)));
            let (mut un, mut sh) = (f64::NAN, f64::NAN);
            if !l.test.is_empty() {
                let mut q = m.encode(&read_books(&a.o.books, l.test));
                un = m.mean_logp(&q);
                util::Rng::new(1).shuffle(&mut q);
                sh = m.mean_logp(&q);
            }
            println!("{},{},{order},{own:.3},{un:.3},{sh:.3}", l.name, m.k);
        }
    }
}

fn main() {
    util::low_priority();
    let a: Vec<String> = std::env::args().skip(1).collect();
    let Some(cmd) = a.first().cloned() else { return println!("{HELP}") };
    let a = read_args(&a[1..]);
    match (cmd.as_str(), a.files.len()) {
        ("search", 1) => search(&a),
        ("proof", 0) => proof(&a),
        ("empty", 1..) => empty(&a),
        ("known", 3) => known(&a),
        ("names", 1) => names_search(&a),
        ("names-proof", 0) => names_proof(&a),
        ("beside", 1) => beside_search(&a),
        ("beside-proof", 0) => beside_proof(&a),
        ("speed", 0) => speed(&a),
        ("gpu-check", 0) => gpu_check(&a),
        ("models", 0) => models(&a),
        _ => println!("{HELP}"),
    }
}
