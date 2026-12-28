//! Language models: how likely is each letter after the ones before it?
//!
//! Each table holds log chances in whole thousandths of a nat, so that sums are exact and the processor and the
//! graphics card give the same score to the last digit. Smoothing is Witten-Bell: a run never seen falls back to
//! shorter runs and is always charged for doing so, so rare junk is never rewarded.
use std::collections::{HashMap, HashSet};
use std::path::Path;

pub struct Lang {
    pub name: &'static str,
    pub train: &'static [&'static str],
    pub test: &'static [&'static str],
}

/// Which books teach each language, and which other books it is tested on (all from data/compare).
pub const LANGS: &[Lang] = &[
    Lang {
        name: "latin",
        train: &["latin_1484_travel.train", "latin_0400_confessions", "latin_1310_trial", "latin_0077_plants_pliny", "latin_1521_medicine"],
        test: &["latin_0030_medicine_celsus", "latin_0400_cookery", "latin_1070_herbal_verse"],
    },
    Lang {
        name: "italian",
        train: &["italian_1568_plants_mattioli", "italian_1585_plants_sassetti"],
        test: &["italian_1350s_chronicle", "italian_1350_recipes_cucina14"],
    },
    Lang {
        name: "german",
        train: &["german_1350_plants_megenberg-bavarian", "german_1550_plants_roesslin", "german_1611_plants_mattioli"],
        test: &["german_1464_building.train", "german_1350_recipes_guterspeise"],
    },
    Lang {
        name: "french",
        train: &["french_1557_plants_dodoens", "french_1393_recipes_menagier", "french_1771_plants_rousseau"],
        test: &["french_1370s_chronicle", "french_1490_recipes_taillevent"],
    },
    Lang {
        name: "spanish",
        train: &["spanish_1545_medicine_sevillana-medicina", "spanish_1335_prose_conde-lucanor"],
        test: &["spanish_1423_prose_villena-arte-cisoria"],
    },
    Lang { name: "catalan", train: &["catalan_1328_chronicle_muntaner"], test: &["catalan_1490_prose_tirant-lo-blanch-ch1-78"] },
    Lang {
        name: "venetian",
        train: &["venetian_1453_chronicle_barbaro-constantinople", "venetian_1530_prose_sanudo-testament-chinazzo"],
        test: &["venetian_1387_law_mariegole-chioggia"],
    },
    Lang { name: "occitan", train: &["occitan_1356_prose_leys-d-amors-grammar"], test: &[] },
    Lang { name: "czech", train: &["czech_1920s_novel.train"], test: &["czech_1877_recipes_trivaldova"] },
    Lang { name: "finnish", train: &["finnish_1849_verse.train"], test: &["finnish_1849_verse"] },
    Lang { name: "greek", train: &["greek_0065_plants_dioscorides"], test: &["greek_0400bc_medicine_hippocrates"] },
    Lang { name: "hebrew", train: &["hebrew_1204_philosophy.train"], test: &["hebrew_1180_medicine_maimonides-deot"] },
    Lang { name: "arabic", train: &["arabic_classical_quran.train"], test: &[] },
];

pub fn lang(name: &str) -> Option<&'static Lang> {
    LANGS.iter().find(|l| l.name == name)
}

/// One character to the old alphabet: no accents, j as i, v as u. None for a word break.
fn fold(c: char) -> Option<&'static str> {
    const ONE: [&str; 26] = [
        "a", "b", "c", "d", "e", "f", "g", "h", "i", "i", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "u", "w", "x", "y", "z",
    ];
    // letters that stand for themselves
    const SAME: &str = "βγδζθκλμνξπρτφχψαεηιουωσאבגדהוזחטילסעקרשתכמנפצابتثجحخدذرزسشصضطظعغفقكلمنهوي";
    let c = c.to_lowercase().next().unwrap();
    if c.is_ascii_lowercase() {
        return Some(ONE[c as usize - 97]);
    }
    if let Some(i) = SAME.find(c) {
        return Some(&SAME[i..i + c.len_utf8()]);
    }
    Some(match c {
        'à' | 'á' | 'â' | 'ã' | 'ä' | 'å' | 'ā' => "a",
        'æ' => "ae",
        'œ' => "oe",
        'ç' | 'č' | 'ć' => "c",
        'ď' => "d",
        'è' | 'é' | 'ê' | 'ë' | 'ě' | 'ē' | 'ę' => "e",
        'ì' | 'í' | 'î' | 'ï' => "i",
        'ñ' | 'ň' => "n",
        'ò' | 'ó' | 'ô' | 'õ' | 'ö' | 'ø' => "o",
        'ř' => "r",
        'š' | 'ſ' => "s",
        'ß' => "ss",
        'ť' => "t",
        'ù' | 'ú' | 'û' | 'ü' | 'ů' => "u",
        'ý' | 'ÿ' => "y",
        'ž' => "z",
        'ά' => "α",
        'έ' => "ε",
        'ή' => "η",
        'ί' | 'ϊ' | 'ΐ' => "ι",
        'ό' => "ο",
        'ύ' | 'ϋ' | 'ΰ' => "υ",
        'ώ' => "ω",
        'ς' => "σ",
        'ך' => "כ",
        'ם' => "מ",
        'ן' => "נ",
        'ף' => "פ",
        'ץ' => "צ",
        'أ' | 'إ' | 'آ' | 'ٱ' | 'ء' => "ا",
        'ى' | 'ئ' => "ي",
        'ة' => "ه",
        'ؤ' => "و",
        _ => return None,
    })
}

/// Lines of clean words in the old alphabet.
pub fn clean(text: &str) -> Vec<Vec<String>> {
    let mut out = vec![];
    for ln in text.lines() {
        let mut ws = vec![];
        let mut w = String::new();
        for c in ln.chars() {
            // loose accents and vowel points
            if matches!(c, '\u{300}'..='\u{36f}' | '\u{64b}'..='\u{65f}' | '\u{591}'..='\u{5c7}') {
                continue;
            }
            match fold(c) {
                Some(s) => w.push_str(s),
                None => {
                    if !w.is_empty() {
                        ws.push(std::mem::take(&mut w));
                    }
                }
            }
        }
        if !w.is_empty() {
            ws.push(w);
        }
        if !ws.is_empty() {
            out.push(ws);
        }
    }
    out
}

pub fn read_books(dir: &Path, names: &[&str]) -> Vec<Vec<String>> {
    let mut out = vec![];
    for n in names {
        let p = dir.join(format!("{n}.txt"));
        let b = std::fs::read(&p).unwrap_or_else(|e| panic!("cannot read {}: {e}", p.display()));
        out.extend(clean(&String::from_utf8_lossy(&b)));
    }
    out
}

/// The teaching or the unseen books of a language; `latin+italian` means the two mixed, a line of each in turn.
pub fn books_of(dir: &Path, name: &str, unseen: bool) -> Vec<Vec<String>> {
    let get = |n: &str| {
        let l = lang(n).unwrap_or_else(|| panic!("unknown language {n}"));
        read_books(dir, if unseen { l.test } else { l.train })
    };
    let mut all: Vec<_> = name.split('+').map(|n| get(n).into_iter()).collect();
    if all.len() == 1 {
        return all.pop().unwrap().collect();
    }
    let mut out = vec![];
    // stop with the shortest, so that the mix stays even
    'mix: loop {
        for a in all.iter_mut() {
            match a.next() {
                Some(l) => out.push(l),
                None => break 'mix out,
            }
        }
    }
}

/// How the plain text is cut into the pieces that one sign (or group) stands for.
#[derive(Clone, PartialEq, Debug)]
pub enum Form {
    Letters,
    NoVowels,
    NoEndings,
    Syllables,
    Pairs,
    Design(Design),
}

/// A key design of the 1400s, read from a small table file (see designs/).
#[derive(Clone, PartialEq, Debug)]
pub struct Design {
    pub name: String,
    pub vowel: usize,
    /// signs for a common and for a rare consonant
    pub consonant: (usize, usize),
    pub empty: usize,
    pub doubled: bool,
    pub pairs: Vec<String>,
    pub codewords: usize,
    /// are the spaces in the book real word breaks?
    pub spaces: bool,
}
impl Design {
    pub fn parse(name: &str, text: &str) -> Result<Design, String> {
        let mut d = Design { name: name.into(), vowel: 1, consonant: (1, 1), empty: 0, doubled: false, pairs: vec![], codewords: 0, spaces: true };
        for ln in text.lines() {
            let ln = ln.split('#').next().unwrap().trim();
            if ln.is_empty() {
                continue;
            }
            let (k, v) = ln.split_once(char::is_whitespace).ok_or(format!("bad line: {ln}"))?;
            let v = v.trim();
            let num = |x: &str| x.trim().parse::<usize>().map_err(|_| format!("bad number: {ln}"));
            match k {
                "signs_per_vowel" => d.vowel = num(v)?.max(1),
                "signs_per_consonant" => {
                    let (a, b) = v.split_once('-').unwrap_or((v, v));
                    d.consonant = (num(b)?.max(1), num(a)?.max(1));
                }
                "empty_signs" => d.empty = num(v)?,
                "doubled_letters" => d.doubled = v == "yes",
                "pair_signs" => d.pairs = v.split_whitespace().filter(|x| *x != "none").map(|x| x.to_string()).collect(),
                "spaces" => d.spaces = v != "no",
                "code_words" => d.codewords = num(v)?,
                _ => return Err(format!("unknown setting: {k}")),
            }
        }
        Ok(d)
    }
    pub fn load(p: &Path) -> Result<Design, String> {
        let t = std::fs::read_to_string(p).map_err(|e| format!("{}: {e}", p.display()))?;
        Design::parse(p.file_stem().unwrap().to_str().unwrap(), &t)
    }
}

/// The piece names of an empty sign and of a sign for a whole word.
pub const EMPTY: &str = "_";
pub const WORD: &str = "<word>";
/// How often an empty sign is expected, as a share of all signs.
const EMPTY_SHARE: f64 = 0.05;

impl Form {
    #[allow(dead_code)]
    pub fn name(&self) -> &str {
        match self {
            Form::Letters => "letters",
            Form::NoVowels => "no-vowels",
            Form::NoEndings => "no-endings",
            Form::Syllables => "syllables",
            Form::Pairs => "pairs",
            Form::Design(d) => &d.name,
        }
    }
}
pub fn is_vowel(c: char) -> bool {
    "aeiouyαεηιουωאוياو".contains(c)
}

/// Cut one word into pieces. An empty answer means the word vanishes.
pub fn pieces(w: &str, form: &Form) -> Vec<String> {
    let c: Vec<char> = w.chars().collect();
    match form {
        Form::Letters => c.iter().map(|x| x.to_string()).collect(),
        Form::NoVowels => c.iter().filter(|x| !is_vowel(**x)).map(|x| x.to_string()).collect(),
        Form::NoEndings => {
            // cut from the last vowel on, for words of four letters or more, leaving at least two letters
            let mut n = c.len();
            if n >= 4 {
                if let Some(p) = c.iter().rposition(|x| is_vowel(*x)) {
                    n = p.max(2);
                }
            }
            c[..n].iter().map(|x| x.to_string()).collect()
        }
        Form::Syllables => {
            let (mut o, mut i) = (vec![], 0);
            while i < c.len() {
                let two = i + 1 < c.len() && !is_vowel(c[i]) && is_vowel(c[i + 1]);
                let n = if two { 2 } else { 1 };
                o.push(c[i..i + n].iter().collect());
                i += n;
            }
            o
        }
        Form::Pairs => c.chunks(2).map(|x| x.iter().collect()).collect(),
        Form::Design(d) => {
            let (mut o, mut i) = (vec![], 0);
            while i < c.len() {
                let two: String = c[i..(i + 2).min(c.len())].iter().collect();
                let join = i + 1 < c.len() && ((d.doubled && c[i] == c[i + 1]) || d.pairs.contains(&two));
                if join {
                    o.push(two);
                    i += 2;
                } else {
                    o.push(c[i].to_string());
                    i += 1;
                }
            }
            o
        }
    }
}

pub struct Model {
    pub lang: String,
    pub form: Form,
    pub spaced: bool,
    /// the pieces a sign may stand for, commonest first
    pub units: Vec<String>,
    pub k: usize,
    /// table base: k, or k+1 when the space counts as a letter (number k)
    pub base: usize,
    pub order: usize,
    /// log chance of the last letter of a run given the others, in thousandths of a nat
    pub table: Vec<i16>,
    pub freq: Vec<f64>,
    /// first-order chances (for the group search): bi[a*base+b] = chance of b after a
    pub bi: Vec<f32>,
    /// the common words that have a sign of their own (designs only)
    pub codewords: Vec<String>,
}

impl Model {
    /// Cut a word as this model does; a word with its own sign is one piece.
    pub fn cut(&self, w: &str) -> Vec<String> {
        if self.codewords.iter().any(|x| x == w) {
            return vec![WORD.into()];
        }
        pieces(w, &self.form)
    }

    pub fn build(lang: &str, lines: &[Vec<String>], form: &Form, spaced: bool, order: usize) -> Model {
        let mut codewords: Vec<String> = vec![];
        let mut empty = false;
        if let Form::Design(d) = form {
            let mut c: HashMap<&str, usize> = HashMap::new();
            for w in lines.iter().flatten() {
                *c.entry(w).or_default() += 1;
            }
            let mut v: Vec<(&str, usize)> = c.into_iter().collect();
            v.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
            codewords = v.iter().take(d.codewords).map(|x| x.0.to_string()).collect();
            empty = d.empty > 0;
        }
        let code: HashSet<&str> = codewords.iter().map(|x| x.as_str()).collect();
        let words: Vec<Vec<String>> = lines
            .iter()
            .flatten()
            .map(|w| if code.contains(w.as_str()) { vec![WORD.to_string()] } else { pieces(w, form) })
            .filter(|p| !p.is_empty())
            .collect();
        let mut cnt: HashMap<&str, usize> = HashMap::new();
        for u in words.iter().flatten() {
            *cnt.entry(u).or_default() += 1;
        }
        let total: usize = cnt.values().sum();
        let mut u: Vec<(&str, usize)> = cnt.into_iter().collect();
        u.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
        // the largest table is about 40 million bytes
        let cap = match form {
            Form::Pairs => 250,
            Form::Syllables => 120,
            Form::Design(_) => 60,
            _ => 32,
        };
        // letters rarer than 1 in 50,000 are typing noise
        u.retain(|x| x.1 * 50_000 > total);
        u.truncate(cap);
        let mut units: Vec<String> = u.iter().map(|x| x.0.to_string()).collect();
        if empty {
            units.push(EMPTY.into());
        }
        let k = units.len();
        let base = if spaced { k + 1 } else { k };
        let id: HashMap<&str, usize> = units.iter().enumerate().map(|(i, s)| (s.as_str(), i)).collect();
        let mut seq: Vec<usize> = vec![];
        if spaced {
            seq.push(k);
        }
        for w in &words {
            let before = seq.len();
            seq.extend(w.iter().filter_map(|x| id.get(x.as_str()).copied()));
            if spaced && seq.len() > before {
                seq.push(k);
            }
        }
        let mut freq = vec![0f64; base];
        for &x in &seq {
            freq[x] += 1.0;
        }
        // Witten-Bell, built up from the even chance
        let mut all: Vec<Vec<f32>> = vec![];
        for n in 1..=order {
            let size = base.pow(n as u32);
            let ctx = size / base;
            let mut c = vec![0u32; size];
            let mut h = 0usize;
            for (i, &x) in seq.iter().enumerate() {
                h = (h * base + x) % size;
                if i + 1 >= n {
                    c[h] += 1;
                }
            }
            let mut p = vec![0f32; size];
            let lctx = (ctx / base).max(1);
            for a in 0..ctx {
                let row = &c[a * base..(a + 1) * base];
                let tot: u32 = row.iter().sum();
                let kinds = row.iter().filter(|x| **x > 0).count() as f32;
                let lam = if tot == 0 { 1.0 } else { kinds / (tot as f32 + kinds) };
                for b in 0..base {
                    let low = if n == 1 { 1.0 / base as f32 } else { all[n - 2][(a % lctx) * base + b] };
                    let own = if tot == 0 { 0.0 } else { row[b] as f32 / tot as f32 };
                    p[a * base + b] = (1.0 - lam) * own + lam * low;
                }
            }
            all.push(p);
        }
        let bi = all.get(1).cloned().unwrap_or_default();
        let ln = |p: f64| (p.max(1e-12).ln() * 1000.0).round().max(-32000.0) as i16;
        let mut table: Vec<i16> = all[order - 1].iter().map(|&p| ln(p as f64)).collect();
        if empty {
            // an empty sign is as likely anywhere; after one, the letters before it count as if it were not there
            let z = k - 1;
            for h in 0..table.len() {
                let mut d = [0usize; 8];
                let mut r = h;
                for i in (0..order).rev() {
                    d[i] = r % base;
                    r /= base;
                }
                if d[order - 1] == z {
                    table[h] = ln(EMPTY_SHARE);
                } else {
                    let (mut idx, mut n) = (0, 0);
                    for &x in d[..order].iter().filter(|x| **x != z) {
                        idx = idx * base + x;
                        n += 1;
                    }
                    let own = if d[order - 1] == k { 1.0 } else { 1.0 - EMPTY_SHARE };
                    table[h] = ln(all[n - 1][idx] as f64 * own);
                }
            }
        }
        let t: f64 = freq[..k].iter().sum();
        freq.truncate(k);
        for f in freq.iter_mut() {
            *f /= t;
        }
        if empty {
            freq[k - 1] = EMPTY_SHARE;
        }
        Model { lang: lang.to_string(), form: form.clone(), spaced, units, k, base, order, table, freq, bi, codewords }
    }

    pub fn load(dir: &Path, name: &str, form: &Form, spaced: bool, order: usize) -> Model {
        Model::build(name, &books_of(dir, name, false), form, spaced, order)
    }

    /// Text as piece numbers, for testing a model on books it never saw.
    pub fn encode(&self, lines: &[Vec<String>]) -> Vec<usize> {
        let mut q = if self.spaced { vec![self.k] } else { vec![] };
        for w in lines.iter().flatten() {
            q.extend(self.cut(w).iter().filter_map(|p| self.units.iter().position(|u| u == p)));
            if self.spaced {
                q.push(self.k);
            }
        }
        q
    }

    /// Mean log chance (nats) per symbol of a run of pieces.
    pub fn mean_logp(&self, seq: &[usize]) -> f64 {
        let n = self.order;
        let s: i64 = seq.windows(n).map(|w| self.table[w.iter().fold(0, |a, &x| a * self.base + x)] as i64).sum();
        s as f64 / 1000.0 / (seq.len() + 1).saturating_sub(n).max(1) as f64
    }
}
