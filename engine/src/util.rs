//! Small helpers: a random number maker, low priority, a parallel map, JSON writing.
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Mutex;

/// 32-bit xorshift. The graphics card runs the very same steps, so both back ends walk the same path.
#[derive(Clone, Copy)]
pub struct Rng(pub u32);
impl Rng {
    pub fn new(seed: u64) -> Self {
        // splitmix64, folded to a non-zero 32-bit state
        let mut z = seed.wrapping_add(0x9E3779B97F4A7C15);
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
        z ^= z >> 31;
        let s = (z ^ (z >> 32)) as u32;
        Rng(if s == 0 { 0x1234567 } else { s })
    }
    #[inline(always)]
    pub fn next(&mut self) -> u32 {
        let mut x = self.0;
        x ^= x << 13;
        x ^= x >> 17;
        x ^= x << 5;
        self.0 = x;
        x
    }
    /// A whole number from 0 to n-1.
    #[inline(always)]
    pub fn below(&mut self, n: u32) -> u32 {
        ((self.next() as u64 * n as u64) >> 32) as u32
    }
    pub fn unit(&mut self) -> f64 {
        self.next() as f64 / 4294967296.0
    }
    pub fn shuffle<T>(&mut self, v: &mut [T]) {
        for i in (1..v.len()).rev() {
            let j = self.below(i as u32 + 1) as usize;
            v.swap(i, j);
        }
    }
    /// Draw an index from running totals.
    pub fn draw(&mut self, cum: &[f64]) -> usize {
        let x = self.unit() * cum[cum.len() - 1];
        cum.partition_point(|&c| c <= x).min(cum.len() - 1)
    }
}

pub fn cumulative(w: impl Iterator<Item = f64>) -> Vec<f64> {
    let mut t = 0.0;
    w.map(|x| {
        t += x;
        t
    })
    .collect()
}

#[cfg(windows)]
pub fn low_priority() {
    extern "system" {
        fn GetCurrentProcess() -> *mut core::ffi::c_void;
        fn SetPriorityClass(h: *mut core::ffi::c_void, c: u32) -> i32;
    }
    unsafe {
        SetPriorityClass(GetCurrentProcess(), 0x4000); // below normal: everything else goes first
    }
}
#[cfg(not(windows))]
pub fn low_priority() {}

/// Run f(0..n) on up to `threads` threads; results come back in order.
pub fn par_map<T: Send, F: Fn(usize) -> T + Sync>(n: usize, threads: usize, f: F) -> Vec<T> {
    let next = AtomicUsize::new(0);
    let out: Mutex<Vec<Option<T>>> = Mutex::new((0..n).map(|_| None).collect());
    std::thread::scope(|s| {
        for _ in 0..threads.min(n).max(1) {
            s.spawn(|| loop {
                let i = next.fetch_add(1, Ordering::Relaxed);
                if i >= n {
                    break;
                }
                let r = f(i);
                out.lock().unwrap()[i] = Some(r);
            });
        }
    });
    out.into_inner().unwrap().into_iter().map(|x| x.unwrap()).collect()
}

pub fn jstr(s: &str) -> String {
    let mut o = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            '\n' => o.push_str("\\n"),
            c if (c as u32) < 32 => o.push_str(&format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}
pub fn jnums(v: &[f64]) -> String {
    format!("[{}]", v.iter().map(|x| format!("{:.4}", x)).collect::<Vec<_>>().join(", "))
}
