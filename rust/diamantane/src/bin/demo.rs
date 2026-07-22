//! Diamantane CLI demo.
//!
//! Round-trips random sparse subsets of `mu_n` through the syndrome compressor and prints
//! an honest head-to-head of the achieved compressed size against two analytic optima:
//!
//!   (a) Diamantane's actual compressed size in bits,
//!   (b) the combinatorial optimum `log2 C(n, w)` for a position-only set,
//!   (c) the sparse-vector-source optimum `w * (log2 p + log2(n/w))` for a valued set,
//!   (d) the achieved overhead ratios (a)/(b) and (a)/(c).
//!
//! It runs the whole battery over both fields so 64-bit (Goldilocks) and 31-bit-friendly
//! (BabyBear) timings can be compared side by side.

use std::time::Instant;

use diamantane::field::{BabyBear, Field, Goldilocks};
use diamantane::{compress, decompress, log2_choose, sparse_source_bits};

/// Deterministic xorshift RNG for reproducible demos.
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

fn random_indicator<F: Field>(rng: &mut Rng, n: usize, w: usize) -> (Vec<F>, Vec<usize>) {
    let mut set = std::collections::BTreeSet::new();
    while set.len() < w {
        set.insert((rng.next() % n as u64) as usize);
    }
    let support: Vec<usize> = set.into_iter().collect();
    let mut ind = vec![F::zero(); n];
    for &i in &support {
        ind[i] = F::one();
    }
    (ind, support)
}

struct Row {
    log_n: u32,
    w: usize,
    compress_us: f64,
    decompress_us: f64,
}

fn bench_field<F: Field>(name: &str, cases: &[(u32, usize)]) -> Vec<Row> {
    println!("\n=== Diamantane over {name}  (p has {} bits) ===", F::BITS);
    println!(
        "{:>6} {:>8} {:>12} {:>13} {:>15} {:>8} {:>8} {:>11} {:>12}",
        "log n",
        "w",
        "compressed",
        "log2 C(n,w)",
        "w(lgp+lg n/w)",
        "vs (b)",
        "vs (c)",
        "compress",
        "decompress"
    );
    let mut rows = Vec::new();
    let log2_p = (F::MODULUS as f64).log2();
    for &(log_n, w) in cases {
        let n = 1usize << log_n;
        let mut rng = Rng::new(0xC0FFEE ^ ((log_n as u64) << 8) ^ w as u64);
        let (ind, support) = random_indicator::<F>(&mut rng, n, w);

        let t0 = Instant::now();
        let c = compress(&ind, w).expect("compress");
        let compress_us = t0.elapsed().as_secs_f64() * 1e6;

        let t1 = Instant::now();
        let rec = decompress(&c).expect("decompress");
        let decompress_us = t1.elapsed().as_secs_f64() * 1e6;

        assert_eq!(rec, support, "round trip failed");

        let compressed_bits = c.size_bits();
        let opt_positions = log2_choose(n, w);
        let opt_valued = sparse_source_bits(n, w, log2_p);

        println!(
            "{:>6} {:>8} {:>12} {:>13.1} {:>15.1} {:>8.2} {:>8.2} {:>9.1}us {:>10.1}us",
            log_n,
            w,
            compressed_bits,
            opt_positions,
            opt_valued,
            compressed_bits as f64 / opt_positions,
            compressed_bits as f64 / opt_valued,
            compress_us,
            decompress_us,
        );

        rows.push(Row {
            log_n,
            w,
            compress_us,
            decompress_us,
        });
    }
    rows
}

fn main() {
    println!("Diamantane — syndrome compressor demo (§9.1)");
    println!("Compressed size = 2w field elements + 1 condensate byte.");
    println!(
        "(a) compressed  (b) log2 C(n,w) position optimum  (c) w(log2 p + log2 n/w) valued optimum"
    );

    // A spread of (log n, w). w is kept below n/16 so the condensate window is valid and
    // the residual stays within the unique-decoding budget for random subsets.
    let small = [(10u32, 8usize), (12, 16), (14, 32), (16, 64)];
    // Large-n timing points requested for the report.
    let large = [(16u32, 64usize), (20, 64), (20, 128)];

    bench_field::<Goldilocks>("Goldilocks", &small);
    bench_field::<BabyBear>("BabyBear", &small);

    println!("\n--- large-n timing (n = 2^16 and 2^20) ---");
    let g_large = bench_field::<Goldilocks>("Goldilocks", &large);
    let b_large = bench_field::<BabyBear>("BabyBear", &large);

    // Pairwise 64-bit vs 31-bit timing comparison at the report points.
    println!("\n=== 64-bit (Goldilocks) vs 31-bit (BabyBear) compress+decompress ===");
    println!(
        "{:>6} {:>6} {:>16} {:>16} {:>10}",
        "log n", "w", "Goldilocks(us)", "BabyBear(us)", "ratio G/B"
    );
    for (gr, br) in g_large.iter().zip(b_large.iter()) {
        let g = gr.compress_us + gr.decompress_us;
        let b = br.compress_us + br.decompress_us;
        println!(
            "{:>6} {:>6} {:>16.1} {:>16.1} {:>9.2}x",
            gr.log_n, gr.w, g, b, g / b
        );
    }
}
