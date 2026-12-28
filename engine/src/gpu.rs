//! The letter search on the graphics card, through OpenCL. OpenCL.dll is opened when first needed, so the program
//! also runs where there is no card. Each work item is one restart and walks the very same path as the processor's
//! `anneal::chain`, in whole numbers, so both must give the same key and score.
use crate::anneal::{Found, Problem};
use crate::util::Rng;
use std::collections::HashMap;
use std::ffi::{c_char, c_void, CString};
use std::ptr::{null, null_mut};
use std::sync::Mutex;
use std::time::{Duration, Instant};

type P = *mut c_void;

const SOURCE: &str = r#"
#define FREE 255
inline uint next(uint *x) { *x ^= *x << 13; *x ^= *x >> 17; *x ^= *x << 5; return *x; }
#define SIGN(r, i) (((r) >> (8 * (i))) & 255u)
inline uint at(uint lo, uint hi, const uchar *key) {
  uint h = 0;
  for (int i = 0; i < ORDER && i < 4; i++) h = h * BASE + key[SIGN(lo, i)];
#if ORDER > 4
  h = h * BASE + key[hi];
#endif
  return h;
}
inline bool has(uint lo, uint hi, uint a) {
  for (int i = 0; i < ORDER && i < 4; i++) if (SIGN(lo, i) == a) return true;
#if ORDER > 4
  if (hi == a) return true;
#endif
  return false;
}
__kernel void walk(__global const short *table, __global const uint2 *runs, __global const uchar *hi,
    __constant uint *start, __constant uint *signs, __global const int *nlogn,
    __constant uchar *propose, __constant int *lntab, __constant int *temps, __constant uchar *movable, __constant uchar *pinned,
    __global uchar *gkey, __global uchar *gbest, __global uint *gheld, __global uchar *gowner, __global uint *grng,
    __global int *gcur, __global int *gtop, uint from, uint todo, uint iters)
{
  const size_t me = get_global_id(0);
  uchar key[S + 1], owner[K]; uint held[K];
  __global uchar *gk = gkey + me * (S + 1), *gb = gbest + me * (S + 1), *go = gowner + me * K;
  __global uint *gh = gheld + me * K;
  for (int i = 0; i <= S; i++) key[i] = gk[i];
  for (int i = 0; i < K; i++) { owner[i] = go[i]; held[i] = gh[i]; }
  uint rng = grng[me]; int cur = gcur[me], top = gtop[me];
  for (uint it = from; it < from + todo; it++) {
    uint a = movable[mul_hi(next(&rng), (uint)MOV)];
    uint r = next(&rng), u = next(&rng) >> 22;
    uint ka = key[a], kb, b;
#if ONE
    kb = mul_hi(r, (uint)K); b = owner[kb];
    if (kb == ka || (b == FREE ? pinned[256 + kb] : pinned[b])) continue;
#else
    if ((r & 7) < 2) { b = movable[(uint)(((ulong)(r >> 3) * MOV) >> 29)]; kb = key[b]; }
    else { b = FREE; kb = propose[r >> 22]; }
    if (kb == ka) continue;
#endif
    // change in score: every run that holds sign a, then every run that holds b but not a
    int d = 0;
    uint sa = a, la = start[a], n = start[a + 1] - la, nb = b == FREE ? 0 : start[b + 1] - start[b], lb = b == FREE ? 0 : start[b];
    uchar nk[S + 1];
    for (int i = 0; i <= S; i++) nk[i] = key[i];
    nk[a] = kb; if (b != FREE) nk[b] = ka;
    for (uint j = 0; j < n + nb; j++) {
      uint w = j < n ? la + j : lb + j - n;
      uint2 run = runs[w];
      uint l = run.x, h = 0;
#if ORDER > 4
      h = hi[w];
#endif
      if (j >= n && has(l, h, sa)) continue;
      d += ((int)table[at(l, h, nk)] - (int)table[at(l, h, key)]) * (int)run.y;
    }
    uint ca = signs[a], cb = b == FREE ? 0 : signs[b];
    uint ha = held[ka], hb = held[kb], na = ha + cb - ca, nn = hb + ca - cb;
#if !ONE
    d += nlogn[ha] + nlogn[hb] - nlogn[na] - nlogn[nn];
#endif
    int t = temps[(uint)((ulong)it * 256 / iters)];
    if (d >= 0 || (long)d >= (((long)t * lntab[u]) >> 10)) {
      cur += d; held[ka] = na; held[kb] = nn; key[a] = kb; if (b != FREE) key[b] = ka;
#if ONE
      owner[kb] = a; owner[ka] = b;
#endif
      if (cur > top) { top = cur; for (int i = 0; i <= S; i++) gb[i] = key[i]; }
    }
  }
  for (int i = 0; i <= S; i++) gk[i] = key[i];
  for (int i = 0; i < K; i++) { go[i] = owner[i]; gh[i] = held[i]; }
  grng[me] = rng; gcur[me] = cur; gtop[me] = top;
}
"#;

macro_rules! api {
    ($($name:ident($($t:ty),*) -> $r:ty;)*) => {
        #[allow(non_snake_case)]
        struct Api { $($name: unsafe extern "system" fn($($t),*) -> $r,)* }
        impl Api {
            unsafe fn open() -> Result<Api, String> {
                let h = dll()?;
                Ok(Api { $($name: std::mem::transmute(symbol(h, concat!(stringify!($name), "\0"))?),)* })
            }
        }
    };
}
api! {
    clGetPlatformIDs(u32, *mut P, *mut u32) -> i32;
    clGetPlatformInfo(P, u32, usize, *mut c_void, *mut usize) -> i32;
    clGetDeviceIDs(P, u64, u32, *mut P, *mut u32) -> i32;
    clCreateContext(*const isize, u32, *const P, P, P, *mut i32) -> P;
    clCreateCommandQueue(P, P, u64, *mut i32) -> P;
    clCreateProgramWithSource(P, u32, *const *const c_char, *const usize, *mut i32) -> P;
    clBuildProgram(P, u32, *const P, *const c_char, P, P) -> i32;
    clGetProgramBuildInfo(P, P, u32, usize, *mut c_void, *mut usize) -> i32;
    clCreateKernel(P, *const c_char, *mut i32) -> P;
    clCreateBuffer(P, u64, usize, *mut c_void, *mut i32) -> P;
    clSetKernelArg(P, u32, usize, *const c_void) -> i32;
    clEnqueueNDRangeKernel(P, P, u32, *const usize, *const usize, *const usize, u32, *const P, *mut P) -> i32;
    clEnqueueReadBuffer(P, P, u32, usize, usize, *mut c_void, u32, *const P, *mut P) -> i32;
    clFinish(P) -> i32;
    clReleaseMemObject(P) -> i32;
}

#[cfg(windows)]
fn dll() -> Result<P, String> {
    extern "system" {
        fn LoadLibraryA(n: *const c_char) -> P;
    }
    let h = unsafe { LoadLibraryA(c"OpenCL.dll".as_ptr()) };
    if h.is_null() { Err("OpenCL.dll is not here".into()) } else { Ok(h) }
}
#[cfg(windows)]
unsafe fn symbol(h: P, n: &str) -> Result<P, String> {
    extern "system" {
        fn GetProcAddress(h: P, n: *const c_char) -> P;
    }
    let p = GetProcAddress(h, n.as_ptr() as *const c_char);
    if p.is_null() { Err(format!("OpenCL.dll has no {}", n.trim_end_matches('\0'))) } else { Ok(p) }
}
#[cfg(not(windows))]
fn dll() -> Result<P, String> {
    Err("the graphics card is only supported on Windows".into())
}
#[cfg(not(windows))]
unsafe fn symbol(_: P, _: &str) -> Result<P, String> {
    Err(String::new())
}

struct Card {
    api: Api,
    device: P,
    context: P,
    queue: P,
    kernels: HashMap<String, P>,
    /// when the temperature was last looked at
    checked: Instant,
}
unsafe impl Send for Card {}
static CARD: Mutex<Option<Result<Card, String>>> = Mutex::new(None);

fn ok(code: i32, what: &str) -> Result<(), String> {
    if code == 0 { Ok(()) } else { Err(format!("{what} failed (OpenCL code {code})")) }
}

impl Card {
    unsafe fn open() -> Result<Card, String> {
        let api = Api::open()?;
        let mut ps = [null_mut(); 8];
        let mut n = 0;
        ok((api.clGetPlatformIDs)(8, ps.as_mut_ptr(), &mut n), "listing cards")?;
        for &p in &ps[..n.min(8) as usize] {
            let mut name = [0u8; 256];
            (api.clGetPlatformInfo)(p, 0x0902, 255, name.as_mut_ptr() as P, null_mut());
            if !String::from_utf8_lossy(&name).contains("NVIDIA") {
                continue;
            }
            let mut device = null_mut();
            ok((api.clGetDeviceIDs)(p, 4, 1, &mut device, null_mut()), "finding the card")?;
            let mut e = 0;
            let context = (api.clCreateContext)(null(), 1, &device, null_mut(), null_mut(), &mut e);
            ok(e, "opening the card")?;
            let queue = (api.clCreateCommandQueue)(context, device, 0, &mut e);
            ok(e, "opening the queue")?;
            return Ok(Card { api, device, context, queue, kernels: HashMap::new(), checked: Instant::now() - Duration::from_secs(60) });
        }
        Err("no NVIDIA card".into())
    }

    unsafe fn kernel(&mut self, opts: &str) -> Result<P, String> {
        if let Some(k) = self.kernels.get(opts) {
            return Ok(*k);
        }
        let src = CString::new(SOURCE).unwrap();
        let mut e = 0;
        let prog = (self.api.clCreateProgramWithSource)(self.context, 1, &src.as_ptr(), null(), &mut e);
        ok(e, "loading the program")?;
        let o = CString::new(opts).unwrap();
        if (self.api.clBuildProgram)(prog, 1, &self.device, o.as_ptr(), null_mut(), null_mut()) != 0 {
            let mut log = vec![0u8; 20_000];
            (self.api.clGetProgramBuildInfo)(prog, self.device, 0x1183, log.len(), log.as_mut_ptr() as P, null_mut());
            return Err(format!("building the program failed: {}", String::from_utf8_lossy(&log).trim_end_matches('\0')));
        }
        let k = (self.api.clCreateKernel)(prog, c"walk".as_ptr(), &mut e);
        ok(e, "finding the program")?;
        self.kernels.insert(opts.to_string(), k);
        Ok(k)
    }

    unsafe fn buffer<T>(&self, v: &[T], bufs: &mut Bufs) -> Result<P, String> {
        let mut e = 0;
        // 1 = read and write, 32 = copy now
        let b = (self.api.clCreateBuffer)(self.context, 33, std::mem::size_of_val(v).max(4), v.as_ptr() as P, &mut e);
        ok(e, "making room on the card")?;
        bufs.0.push(b);
        Ok(b)
    }

    unsafe fn read<T: Default + Clone>(&self, b: P, n: usize) -> Result<Vec<T>, String> {
        let mut v = vec![T::default(); n];
        ok((self.api.clEnqueueReadBuffer)(self.queue, b, 1, 0, std::mem::size_of_val(&v[..]), v.as_mut_ptr() as P, 0, null(), null_mut()), "reading from the card")?;
        Ok(v)
    }

    /// Every three seconds: at 82 C stop, and wait for 76 C, so that the card never reaches 85 C by our doing.
    fn cool(&mut self) {
        if self.checked.elapsed() < Duration::from_secs(3) {
            return;
        }
        if temperature().is_some_and(|t| t >= 82) {
            while temperature().is_some_and(|t| t > 76) {
                std::thread::sleep(Duration::from_secs(1));
            }
        }
        self.checked = Instant::now();
    }
}

pub fn temperature() -> Option<u32> {
    let o = std::process::Command::new("nvidia-smi").args(["--query-gpu=temperature.gpu", "--format=csv,noheader"]).output().ok()?;
    String::from_utf8_lossy(&o.stdout).lines().next()?.trim().parse().ok()
}

#[derive(Default)]
struct Bufs(Vec<P>);

/// Restarts run at once on the card.
const BATCH: usize = 8192;
/// Longest single run aimed at, so that the screen never freezes.
const SLICE: f64 = 0.15;

/// All restarts on the card, in restart order, with the same seeds as `anneal::run_cpu`.
pub fn run(p: &Problem, table: &[i16], seed: u64, restarts: usize, iters: u32) -> Result<Vec<Found>, String> {
    if p.movable.is_empty() {
        return Err("every sign is pinned".into());
    }
    let mut g = CARD.lock().unwrap();
    let card = g.get_or_insert_with(|| unsafe { Card::open() }).as_mut().map_err(|e| e.clone())?;
    let mut out = vec![];
    let mut from = 0;
    while from < restarts {
        let n = BATCH.min(restarts - from);
        let mut bufs = Bufs::default();
        let r = unsafe { batch(card, p, table, seed.wrapping_add(from as u64), n, iters, &mut bufs) };
        for b in bufs.0 {
            unsafe { (card.api.clReleaseMemObject)(b) };
        }
        out.extend(r?);
        from += n;
    }
    Ok(out)
}

unsafe fn batch(card: &mut Card, p: &Problem, table: &[i16], seed: u64, n: usize, iters: u32, bufs: &mut Bufs) -> Result<Vec<Found>, String> {
    let (s, k) = (p.s, p.k);
    let kernel = card.kernel(&format!(
        "-DS={s} -DK={k} -DBASE={}u -DORDER={} -DONE={} -DMOV={}",
        p.base, p.order, p.one_to_one as u8, p.movable.len()
    ))?;
    // the runs laid out sign by sign, so that the card reads them in one sweep: four signs packed, then the count
    let runs: Vec<[u32; 2]> = p.list.iter().map(|&w| (&p.runs[w as usize], p.count[w as usize])).map(|(r, c)| [u32::from_le_bytes([r[0], r[1], r[2], r[3]]), c]).collect();
    let hi: Vec<u8> = p.list.iter().map(|&w| p.runs[w as usize][4]).collect();
    // which signs may not move, then which letters are taken by them
    let mut pinned = vec![0u8; 512];
    for (i, f) in p.fixed.iter().enumerate() {
        if let Some(l) = f {
            pinned[i] = 1;
            pinned[256 + *l as usize] = 1;
        }
    }
    let (mut keys, mut held, mut owner, mut rng, mut cur) = (vec![], vec![0u32; n * k], vec![255u8; n * k], vec![], vec![]);
    for i in 0..n {
        let mut r = Rng::new(seed.wrapping_add(i as u64));
        let key = p.start_key(&mut r);
        for a in 0..s {
            held[i * k + key[a] as usize] += p.signs[a];
            owner[i * k + key[a] as usize] = a as u8;
        }
        cur.push(p.score(table, &key));
        rng.push(r.0);
        keys.extend(key);
    }
    let gbest = card.buffer(&keys, bufs)?;
    let gtop = card.buffer(&cur, bufs)?;
    let args = [
        card.buffer(table, bufs)?, card.buffer(&runs, bufs)?, card.buffer(&hi, bufs)?,
        card.buffer(&p.start, bufs)?, card.buffer(&p.signs, bufs)?, card.buffer(&p.nlogn, bufs)?,
        card.buffer(&p.propose, bufs)?, card.buffer(&p.lntab, bufs)?, card.buffer(&p.temps, bufs)?, card.buffer(&p.movable, bufs)?,
        card.buffer(&pinned, bufs)?, card.buffer(&keys, bufs)?, gbest, card.buffer(&held, bufs)?, card.buffer(&owner, bufs)?,
        card.buffer(&rng, bufs)?, card.buffer(&cur, bufs)?, gtop,
    ];
    for (i, a) in args.iter().enumerate() {
        ok((card.api.clSetKernelArg)(kernel, i as u32, 8, a as *const P as *const c_void), "setting up")?;
    }
    ok((card.api.clSetKernelArg)(kernel, 20, 4, &iters as *const u32 as *const c_void), "setting up")?;
    let (mut done, mut slice) = (0u32, 16u32);
    while done < iters {
        card.cool();
        let todo = slice.min(iters - done);
        ok((card.api.clSetKernelArg)(kernel, 18, 4, &done as *const u32 as *const c_void), "setting up")?;
        ok((card.api.clSetKernelArg)(kernel, 19, 4, &todo as *const u32 as *const c_void), "setting up")?;
        let t = Instant::now();
        ok((card.api.clEnqueueNDRangeKernel)(card.queue, kernel, 1, null(), &n, null(), 0, null(), null_mut()), "running")?;
        ok((card.api.clFinish)(card.queue), "running")?;
        let s = t.elapsed().as_secs_f64();
        done += todo;
        // aim for the wanted length, never more than doubling at once
        slice = ((todo as f64 * (SLICE / s.max(1e-4)).min(2.0)) as u32).max(1);
    }
    let best: Vec<u8> = card.read(gbest, n * (s + 1))?;
    let top: Vec<i32> = card.read(gtop, n)?;
    Ok(top.into_iter().zip(best.chunks(s + 1)).map(|(score, key)| Found { score, key: key.to_vec() }).collect())
}
