//! Diamantane benchmark harness — emits exact workloads + measured Diamantane sizes/times
//! as JSON on stdout, for `experiments/bench_compressors.py` to consume so every other coder
//! runs on the *identical* support sets.
//!
//! For each case we emit: field, log_n, n, w, workload label, the sorted support (indices
//! into mu_n), and Diamantane's measured compressed size (paper bit accounting AND a
//! byte-granular packing) plus encode/decode wall times (median of a few runs).
//!
//!     cargo run --release -p diamantane --bin bench-harness > experiments/bench_diamantane.json

use std::time::Instant;

use diamantane::field::{BabyBear, Field, Goldilocks};
use diamantane::{compress, decompress, log2_choose, sparse_source_bits};

struct Rng(u64);
impl Rng {
    fn new(seed: u64) -> Self {
        Rng(seed | 1)
    }
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
}

fn random_support(rng: &mut Rng, n: usize, w: usize) -> Vec<usize> {
    let mut set = std::collections::BTreeSet::new();
    while set.len() < w {
        set.insert((rng.next() % n as u64) as usize);
    }
    set.into_iter().collect()
}

/// A structured workload: `full_blocks` complete mu_{n/8}-cosets (blocks b = {i : i%8 == b})
/// plus `gas` random residual points landing in the *other* blocks. The full cosets are the
/// condensate; the gas is the syndrome-coded residual.
fn structured_support(rng: &mut Rng, n: usize, full_blocks: &[usize], gas: usize) -> Vec<usize> {
    let mut set = std::collections::BTreeSet::new();
    for &b in full_blocks {
        let mut i = b;
        while i < n {
            set.insert(i);
            i += 8;
        }
    }
    let mut added = 0;
    while added < gas {
        let i = (rng.next() % n as u64) as usize;
        if !full_blocks.contains(&(i % 8)) && set.insert(i) {
            added += 1;
        }
    }
    set.into_iter().collect()
}

struct Case {
    field: &'static str,
    log_n: u32,
    w: usize,
    workload: String,
    support: Vec<usize>,
    log2_p: f64,
    size_bits: usize,     // paper accounting: 2w*BITS + 8
    size_bytes: usize,    // byte-granular field-element packing: 2w*ceil(BITS/8) + 1
    condensate_index: u8,
    encode_us: f64,
    decode_us: f64,
    log2_choose: f64,
    sparse_valued: f64,
}

fn measure<F: Field>(field: &'static str, log_n: u32, w: usize, workload: &str, support: &[usize]) -> Case {
    let n = 1usize << log_n;
    let mut ind = vec![F::zero(); n];
    for &i in support {
        ind[i] = F::one();
    }
    // median of 5 encode/decode timings
    let mut enc = Vec::new();
    let mut dec = Vec::new();
    let mut compressed = None;
    for _ in 0..5 {
        let t0 = Instant::now();
        let c = compress(&ind, w).expect("compress");
        enc.push(t0.elapsed().as_secs_f64() * 1e6);
        let t1 = Instant::now();
        let rec = decompress(&c).expect("decompress");
        dec.push(t1.elapsed().as_secs_f64() * 1e6);
        assert_eq!(rec, support.to_vec(), "roundtrip failed {field} logn={log_n} w={w} {workload}");
        compressed = Some(c);
    }
    enc.sort_by(|a, b| a.partial_cmp(b).unwrap());
    dec.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let c = compressed.unwrap();
    let bytes_per = ((F::BITS + 7) / 8) as usize;
    Case {
        field,
        log_n,
        w,
        workload: workload.to_string(),
        support: support.to_vec(),
        log2_p: (F::MODULUS as f64).log2(),
        size_bits: c.size_bits(),
        size_bytes: 2 * w * bytes_per + 1,
        condensate_index: c.condensate_index,
        encode_us: enc[2],
        decode_us: dec[2],
        log2_choose: log2_choose(n, support.len()),
        sparse_valued: sparse_source_bits(n, support.len(), (F::MODULUS as f64).log2()),
    }
}

fn emit(cases: &[Case]) {
    println!("{{");
    println!("  \"cases\": [");
    for (idx, c) in cases.iter().enumerate() {
        let comma = if idx + 1 < cases.len() { "," } else { "" };
        let sup: Vec<String> = c.support.iter().map(|x| x.to_string()).collect();
        println!("    {{");
        println!("      \"field\": \"{}\",", c.field);
        println!("      \"log_n\": {},", c.log_n);
        println!("      \"n\": {},", 1usize << c.log_n);
        println!("      \"w\": {},", c.w);
        println!("      \"weight\": {},", c.support.len());
        println!("      \"workload\": \"{}\",", c.workload);
        println!("      \"log2_p\": {:.6},", c.log2_p);
        println!("      \"diamantane_size_bits\": {},", c.size_bits);
        println!("      \"diamantane_size_bytes\": {},", c.size_bytes);
        println!("      \"condensate_index\": {},", c.condensate_index);
        println!("      \"diamantane_encode_us\": {:.3},", c.encode_us);
        println!("      \"diamantane_decode_us\": {:.3},", c.decode_us);
        println!("      \"log2_choose_n_weight\": {:.4},", c.log2_choose);
        println!("      \"sparse_valued_opt_bits\": {:.4},", c.sparse_valued);
        println!("      \"support\": [{}]", sup.join(","));
        println!("    }}{}", comma);
    }
    println!("  ]");
    println!("}}");
}

fn main() {
    let random_grid = [(10u32, 8usize), (12, 16), (14, 32), (16, 64), (20, 64), (20, 128)];
    let mut cases = Vec::new();

    for &(log_n, w) in &random_grid {
        let n = 1usize << log_n;
        let mut rng = Rng::new(0xC0FFEE ^ ((log_n as u64) << 8) ^ w as u64);
        let sup = random_support(&mut rng, n, w);
        cases.push(measure::<Goldilocks>("Goldilocks", log_n, w, "random_sparse", &sup));
        cases.push(measure::<BabyBear>("BabyBear", log_n, w, "random_sparse", &sup));
    }

    // Structured / condensate workloads: full mu_{n/8}-cosets + small gas.
    // n = 2^16: block size 8192; fill 2 full blocks (16384 pts) + 10 gas. 2w < 8192 needs w<4096.
    for &(log_n, w, ref blocks, gas) in &[
        (16u32, 64usize, vec![0usize, 3usize], 10usize),
        (16, 64, vec![0usize, 1, 2, 3], 20),
        (14, 32, vec![2usize, 5], 8),
    ] {
        let n = 1usize << log_n;
        let mut rng = Rng::new(0xBEEF ^ ((log_n as u64) << 8) ^ w as u64);
        let sup = structured_support(&mut rng, n, blocks, gas);
        let label = format!("structured_{}full+{}gas", blocks.len(), gas);
        cases.push(measure::<Goldilocks>("Goldilocks", log_n, w, &label, &sup));
        cases.push(measure::<BabyBear>("BabyBear", log_n, w, &label, &sup));
    }

    emit(&cases);
}
