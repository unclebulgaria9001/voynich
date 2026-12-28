// Native homophonic solver v2 for the attack bank. std only.
// High-order scoring only (5-gram dense + 6-gram hashmap) so the objective's optimum is the true text,
// not common-English soup. Allocation-free incremental SA with swap moves, letter-mix (KL) penalty,
// and a greedy polish. Usage: solver2 <corpus> <cipher_ids> <plain> [iters] [restarts] [seed] [w6] [lam]
use std::collections::HashMap;
use std::env;
use std::fs;

struct Rng(u64);
impl Rng {
    fn new(s: u64) -> Self { Rng(s ^ 0x9E3779B97F4A7C15) }
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E3779B97F4A7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
        z ^ (z >> 31)
    }
    fn below(&mut self, n: usize) -> usize { (self.next() % n as u64) as usize }
    fn unif(&mut self) -> f64 { (self.next() >> 11) as f64 / ((1u64 << 53) as f64) }
}

fn main() {
    let a: Vec<String> = env::args().collect();
    let corpus = fs::read_to_string(&a[1]).unwrap();
    let cipher = fs::read_to_string(&a[2]).unwrap();
    let plain = fs::read_to_string(&a[3]).unwrap();
    let iters: usize = a.get(4).and_then(|s| s.parse().ok()).unwrap_or(8_000_000);
    let restarts: usize = a.get(5).and_then(|s| s.parse().ok()).unwrap_or(12);
    let seed: u64 = a.get(6).and_then(|s| s.parse().ok()).unwrap_or(1);
    let w6: f64 = a.get(7).and_then(|s| s.parse().ok()).unwrap_or(1.0);
    let lam: f64 = a.get(8).and_then(|s| s.parse().ok()).unwrap_or(0.3);
    let w5: f64 = 1.0;
    let t0: f64 = a.get(9).and_then(|s| s.parse().ok()).unwrap_or(150.0);
    let t1: f64 = a.get(10).and_then(|s| s.parse().ok()).unwrap_or(0.5);

    let lets: Vec<u8> = corpus.bytes().filter(|b| b.is_ascii_alphabetic())
        .map(|b| b.to_ascii_lowercase() - b'a').collect();

    // unigram english freq for the KL penalty
    let mut uc = [0f64; 26];
    for &c in &lets { uc[c as usize] += 1.0; }
    let ut: f64 = uc.iter().sum();
    let mut peng = [1e-6f64; 26];
    for i in 0..26 { if uc[i] > 0.0 { peng[i] = (uc[i] / ut).max(1e-6); } }

    // 5-gram dense log10 prob
    let size5 = 26usize.pow(5);
    let mut c5 = vec![0u32; size5];
    let tot5 = lets.len() - 4;
    { let mut idx = 0usize; let base = 26usize.pow(4);
      for i in 0..lets.len() { idx = (idx % base) * 26 + lets[i] as usize; if i >= 4 { c5[idx] += 1; } } }
    let fl5 = (0.1f64 / (tot5 as f64 + 1.0)).log10() as f32;
    let mut lp5 = vec![fl5; size5];
    for g in 0..size5 { if c5[g] > 0 { lp5[g] = ((c5[g] as f64) / tot5 as f64).log10() as f32; } }
    drop(c5);

    // 6-gram hashmap log10 prob
    let tot6 = lets.len() - 5;
    let mut c6: HashMap<u32, u32> = HashMap::with_capacity(4_000_000);
    { let mut idx = 0u64; let base = 26u64.pow(5);
      for i in 0..lets.len() { idx = (idx % base) * 26 + lets[i] as u64; if i >= 5 { *c6.entry(idx as u32).or_insert(0) += 1; } } }
    let fl6 = (0.1f64 / (tot6 as f64 + 1.0)).log10() as f32;
    let mut lp6: HashMap<u32, f32> = HashMap::with_capacity(c6.len());
    for (&g, &c) in &c6 { lp6.insert(g, ((c as f64) / tot6 as f64).log10() as f32); }
    drop(c6);

    let signs: Vec<usize> = cipher.split_whitespace().map(|x| x.parse().unwrap()).collect();
    let truth: Vec<u8> = plain.bytes().filter(|b| b.is_ascii_alphabetic())
        .map(|b| b.to_ascii_lowercase() - b'a').collect();
    let l = signs.len();
    let nsym = *signs.iter().max().unwrap() + 1;
    let mut pos: Vec<Vec<usize>> = vec![Vec::new(); nsym];
    for (i, &s) in signs.iter().enumerate() { pos[s].push(i); }

    let v5 = |dec: &[u8], s: usize| -> f64 {
        let mut idx = 0usize; for j in 0..5 { idx = idx * 26 + dec[s + j] as usize; }
        lp5[idx] as f64
    };
    let v6 = |dec: &[u8], s: usize| -> f64 {
        let mut idx = 0u32; for j in 0..6 { idx = idx * 26 + dec[s + j] as u32; }
        *lp6.get(&idx).unwrap_or(&fl6) as f64
    };
    let kl = |cnt: &[usize; 26]| -> f64 {
        let mut d = 0.0; for i in 0..26 { let ph = cnt[i] as f64 / l as f64;
            if ph > 0.0 { d += ph * (ph / peng[i]).ln(); } } d
    };
    let ngram_all = |dec: &[u8]| -> f64 {
        let mut g = 0.0; for s in 0..=(l - 5) { g += w5 * v5(dec, s); }
        for s in 0..=(l - 6) { g += w6 * v6(dec, s); } g
    };
    let obj_full = |dec: &[u8], cnt: &[usize; 26]| -> f64 { ngram_all(dec) - lam * l as f64 * kl(cnt) };

    let mut rng = Rng::new(seed);
    let mut order: Vec<usize> = (0..26).collect();
    order.sort_by(|&x, &y| peng[y].partial_cmp(&peng[x]).unwrap());

    let mut best_map: Vec<u8> = vec![0; nsym];
    let mut best_obj = f64::NEG_INFINITY;

    // reusable buffers
    let mut dec = vec![0u8; l];
    let mut stamp5 = vec![0u32; l];
    let mut stamp6 = vec![0u32; l];
    let mut aff5: Vec<usize> = Vec::with_capacity(256);
    let mut aff6: Vec<usize> = Vec::with_capacity(256);
    let mut changes: Vec<(usize, u8, u8)> = Vec::with_capacity(64);
    let mut gen: u32 = 0;

    for r in 0..restarts {
        let mut map: Vec<u8> = (0..nsym).map(|_| rng.below(26) as u8).collect();
        if r == 0 {
            let mut sbf: Vec<usize> = (0..nsym).collect();
            sbf.sort_by(|&x, &y| pos[y].len().cmp(&pos[x].len()));
            for (rank, &s) in sbf.iter().enumerate() { map[s] = order[rank.min(25)] as u8; }
        }
        for i in 0..l { dec[i] = map[signs[i]]; }
        let mut cnt = [0usize; 26];
        for &c in &dec { cnt[c as usize] += 1; }
        let mut ng = ngram_all(&dec);
        let mut obj = ng - lam * l as f64 * kl(&cnt);
        let mut cbm = map.clone();
        let mut cbo = obj;

        for it in 0..iters {
            let temp = t0 + (t1 - t0) * it as f64 / iters as f64;
            changes.clear();
            let sa; let sb;
            if rng.unif() < 0.35 && nsym > 1 {
                let a1 = rng.below(nsym); let b1 = rng.below(nsym);
                let (la, lb) = (map[a1], map[b1]);
                if a1 == b1 || la == lb { continue; }
                for &p in &pos[a1] { changes.push((p, la, lb)); }
                for &p in &pos[b1] { changes.push((p, lb, la)); }
                sa = a1 as isize; sb = b1 as isize;
            } else {
                let s = rng.below(nsym); let ol = map[s]; let nw = rng.below(26) as u8;
                if nw == ol { continue; }
                for &p in &pos[s] { changes.push((p, ol, nw)); }
                sa = s as isize; sb = -1;
            }
            // affected windows, deduped via stamp
            gen += 1; aff5.clear(); aff6.clear();
            for &(p, _, _) in &changes {
                let lo5 = if p >= 4 { p - 4 } else { 0 };
                let hi5 = if p <= l - 5 { p } else { l - 5 };
                for s in lo5..=hi5 { if stamp5[s] != gen { stamp5[s] = gen; aff5.push(s); } }
                let lo6 = if p >= 5 { p - 5 } else { 0 };
                let hi6 = if p <= l - 6 { p } else { l - 6 };
                for s in lo6..=hi6 { if stamp6[s] != gen { stamp6[s] = gen; aff6.push(s); } }
            }
            let mut olds = 0.0;
            for &s in &aff5 { olds += w5 * v5(&dec, s); }
            for &s in &aff6 { olds += w6 * v6(&dec, s); }
            for &(p, _, nw) in &changes { dec[p] = nw; }
            let mut news = 0.0;
            for &s in &aff5 { news += w5 * v5(&dec, s); }
            for &s in &aff6 { news += w6 * v6(&dec, s); }
            for &(_, o, nw) in &changes { cnt[o as usize] -= 1; cnt[nw as usize] += 1; }
            let dng = news - olds;
            let cand = (ng + dng) - lam * l as f64 * kl(&cnt);
            let d = cand - obj;
            if d >= 0.0 || rng.unif() < (d / temp).exp() {
                if sb < 0 { map[sa as usize] = changes[0].2; }
                else { let la = map[sa as usize]; map[sa as usize] = map[sb as usize]; map[sb as usize] = la; }
                ng += dng; obj = cand;
                if obj > cbo { cbo = obj; cbm.copy_from_slice(&map); }
            } else {
                for &(p, o, _) in &changes { dec[p] = o; }
                for &(_, o, nw) in &changes { cnt[nw as usize] -= 1; cnt[o as usize] += 1; }
            }
        }
        // polish
        let mut pm = cbm.clone();
        let mut pd = vec![0u8; l]; for i in 0..l { pd[i] = pm[signs[i]]; }
        let mut pc = [0usize; 26]; for &x in &pd { pc[x as usize] += 1; }
        let mut po = obj_full(&pd, &pc);
        for _ in 0..5 {
            let mut moved = false;
            for s in 0..nsym {
                let old = pm[s]; let mut bl = old; let mut bo = po;
                for ltr in 0..26u8 {
                    if ltr == old { continue; }
                    pm[s] = ltr; for &p in &pos[s] { pd[p] = ltr; }
                    pc[old as usize] -= pos[s].len(); pc[ltr as usize] += pos[s].len();
                    let o = obj_full(&pd, &pc);
                    pc[ltr as usize] -= pos[s].len(); pc[old as usize] += pos[s].len();
                    if o > bo { bo = o; bl = ltr; }
                }
                pm[s] = bl; for &p in &pos[s] { pd[p] = bl; }
                pc[old as usize] -= pos[s].len(); pc[bl as usize] += pos[s].len();
                if bl != old { po = bo; moved = true; }
            }
            if !moved { break; }
        }
        let (fm, fo) = if po > cbo { (pm, po) } else { (cbm, cbo) };
        if fo > best_obj { best_obj = fo; best_map = fm; }
    }

    let dec: Vec<u8> = signs.iter().map(|&s| best_map[s]).collect();
    let good = dec.iter().zip(truth.iter()).filter(|(a, b)| a == b).count();
    let s: String = dec.iter().map(|&c| (c + b'a') as char).collect();
    let t: String = truth.iter().map(|&c| (c + b'a') as char).collect();
    let mut tc = [0usize; 26]; for &x in &truth { tc[x as usize] += 1; }
    println!("recovered {}/{} = {:.0}%", good, l, 100.0 * good as f64 / l as f64);
    println!("found obj {:.0} | TRUE obj {:.0}", best_obj, obj_full(&truth, &tc));
    println!("decoded: {}", s);
    println!("truth:   {}", t);
    for w in ["ilikekilling", "killing", "people", "paradice", "forrest", "thrilling", "slaves", "danger"].iter() {
        if s.contains(w) { println!("   FOUND {}", w); }
    }
}
