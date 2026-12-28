//! Books as lines of words of signs: reading, halving, and the scrambles used as the honest comparison.
use crate::util::{cumulative, Rng};
use std::collections::HashMap;

pub type Word = Vec<u8>;

#[derive(Clone, Debug)]
pub struct Book {
    /// what each sign number looks like in the file; commonest first
    pub signs: Vec<String>,
    pub lines: Vec<Vec<Word>>,
}

impl Book {
    /// One line a line, words split by spaces, every character a sign. `join` lists runs of characters that are
    /// to be read as one sign (longest match first): this is where known writing habits can be undone.
    pub fn parse(text: &str, join: &[String]) -> Result<Book, String> {
        let mut raw: Vec<Vec<Vec<String>>> = vec![];
        let join: Vec<Vec<char>> = join.iter().map(|j| j.chars().collect()).collect();
        for ln in text.lines() {
            let mut ws = vec![];
            for w in ln.split_whitespace() {
                let c: Vec<char> = w.chars().collect();
                let (mut i, mut o) = (0, vec![]);
                while i < c.len() {
                    let n = join.iter().filter(|j| c[i..].starts_with(j)).map(|j| j.len()).max().unwrap_or(1).max(1);
                    o.push(c[i..i + n].iter().collect::<String>());
                    i += n;
                }
                ws.push(o);
            }
            if !ws.is_empty() {
                raw.push(ws);
            }
        }
        Book::from_strings(&raw)
    }

    /// A plain run of signs. `cut` 0: spaces stand between signs; otherwise spaces mean nothing and every `cut`
    /// characters are one sign (a last piece that is too short is left out). It is laid out as at least 8 lines of one
    /// word each, so that the two halves come from all over the stream.
    pub fn stream(text: &str, cut: usize) -> Result<Book, String> {
        let signs: Vec<String> = if cut == 0 {
            text.split_whitespace().map(String::from).collect()
        } else {
            let c: Vec<char> = text.chars().filter(|c| !c.is_whitespace()).collect();
            c.chunks_exact(cut).map(|x| x.iter().collect()).collect()
        };
        let long = (signs.len() / 8).clamp(1, 60);
        Book::from_strings(&signs.chunks(long).map(|l| vec![l.to_vec()]).collect::<Vec<_>>())
    }

    pub fn from_strings(raw: &[Vec<Vec<String>>]) -> Result<Book, String> {
        let mut cnt: HashMap<&str, usize> = HashMap::new();
        for s in raw.iter().flatten().flatten() {
            *cnt.entry(s).or_default() += 1;
        }
        let mut v: Vec<(&str, usize)> = cnt.into_iter().collect();
        v.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
        if v.is_empty() {
            return Err("the book is empty".into());
        }
        if v.len() > 250 {
            return Err(format!("{} different signs; at most 250 are allowed", v.len()));
        }
        let id: HashMap<&str, u8> = v.iter().enumerate().map(|(i, s)| (s.0, i as u8)).collect();
        Ok(Book {
            signs: v.iter().map(|x| x.0.to_string()).collect(),
            lines: raw.iter().map(|l| l.iter().map(|w| w.iter().map(|s| id[s.as_str()]).collect()).collect()).collect(),
        })
    }

    pub fn n_signs(&self) -> usize {
        self.lines.iter().flatten().map(|w| w.len()).sum()
    }
    pub fn n_words(&self) -> usize {
        self.lines.iter().map(|l| l.len()).sum()
    }

    /// Lines for finding the key (true) and lines kept back (false), in turn, in blocks. Blocks keep most copies
    /// of a near-by word on the same side.
    pub fn halves(&self, block: usize) -> Vec<bool> {
        // a book too short for three blocks of each kind gets smaller blocks
        let b = block.min((self.lines.len() / 6).max(1));
        (0..self.lines.len()).map(|i| (i / b) % 2 == 0).collect()
    }
}

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Scramble {
    /// Every different word is swapped, everywhere it stands, for one made-up word of the same length, drawn from
    /// the book's own sign pairs inside words. Kept: word lengths, line shapes, how often and where each word comes
    /// back, copied runs, nearly the same sign shares, which signs start and end words, which sign follows which.
    /// Lost: any order that needs three signs or more.
    Pairs,
    /// Every line is written from right to left. Kept: everything countable about order, at every length, except
    /// its direction. There is only one of these per book.
    Backward,
}

pub fn scramble(b: &Book, how: Scramble, rng: &mut Rng) -> Book {
    let mut out = b.clone();
    if how == Scramble::Backward {
        for l in out.lines.iter_mut() {
            l.reverse();
            for w in l.iter_mut() {
                w.reverse();
            }
        }
        return out;
    }
    let s = b.signs.len();
    let mut first = vec![0.0; s];
    let mut mid = vec![vec![1e-4; s]; s];
    let mut end = vec![vec![1e-4; s]; s]; // the last pair has its own table, so that word ends keep their look
    for w in b.lines.iter().flatten() {
        first[w[0] as usize] += 1.0;
        for (i, p) in w.windows(2).enumerate() {
            let t = if i + 2 == w.len() { &mut end } else { &mut mid };
            t[p[0] as usize][p[1] as usize] += 1.0;
        }
    }
    let cf = cumulative(first.iter().copied());
    let cm: Vec<Vec<f64>> = mid.iter().map(|r| cumulative(r.iter().copied())).collect();
    let ce: Vec<Vec<f64>> = (0..s).map(|a| cumulative((0..s).map(|x| end[a][x] + 0.01 * mid[a][x]))).collect();
    let mut map: HashMap<Word, Word> = HashMap::new();
    for w in out.lines.iter_mut().flatten() {
        if w.len() == 1 {
            continue;
        }
        let n = map.entry(w.clone()).or_insert_with(|| {
            let mut v = vec![rng.draw(&cf) as u8];
            while v.len() < w.len() {
                let a = v[v.len() - 1] as usize;
                let c = if v.len() + 1 == w.len() { &ce[a] } else { &cm[a] };
                v.push(rng.draw(c) as u8);
            }
            v
        });
        *w = n.clone();
    }
    out
}

/// Sign-pair chances inside words, learned from some words: what plain habit alone would predict.
pub struct Habit {
    s: usize,
    t: Vec<f32>,
}
impl Habit {
    pub fn learn<'a>(s: usize, words: impl Iterator<Item = &'a Word>) -> Habit {
        let n = s + 1;
        let mut c = vec![0f64; n * n];
        for w in words {
            let mut a = s;
            for &x in w.iter().chain(&[s as u8]) {
                c[a * n + x as usize] += 1.0;
                a = x as usize;
            }
        }
        let mut u = vec![1.0; n];
        for a in 0..n {
            for b in 0..n {
                u[b] += c[a * n + b];
            }
        }
        let tu: f64 = u.iter().sum();
        let mut t = vec![0f32; n * n];
        for a in 0..n {
            let r: f64 = c[a * n..a * n + n].iter().sum();
            for b in 0..n {
                t[a * n + b] = ((c[a * n + b] + 5.0 * u[b] / tu) / (r + 5.0)).ln() as f32;
            }
        }
        Habit { s, t }
    }
    pub fn word(&self, w: &[u8]) -> f32 {
        let n = self.s + 1;
        let mut a = self.s;
        let mut r = 0.0;
        for &x in w {
            r += self.t[a * n + x as usize];
            a = x as usize;
        }
        r + self.t[a * n + self.s]
    }
}
