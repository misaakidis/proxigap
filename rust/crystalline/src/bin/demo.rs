//! Crystalline CLI demo.
//!
//! Proves and verifies honest rate-1/8 codewords over both fields, prints prove/verify
//! timings and proof sizes at `n = 2^16` and `2^20`, and shows the target soundness bits
//! for the query parameters. Also demonstrates that a corrupted codeword is rejected.

use std::time::Instant;

use crystalline::{inspect_field, prove, verify, Params};
use diamantane::field::{BabyBear, Field, Goldilocks};
use diamantane::ntt;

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

fn honest_codeword<F: Field>(log_n: u32, log_blowup: u32, seed: u64) -> Vec<F> {
    let n = 1usize << log_n;
    let deg_bound = n >> log_blowup;
    let mut rng = Rng::new(seed);
    let mut coeffs = vec![F::zero(); n];
    for c in coeffs.iter_mut().take(deg_bound) {
        *c = F::from_u64(rng.next());
    }
    ntt::ntt(&mut coeffs);
    coeffs
}

/// FRI per-query soundness (Johnson-radius heuristic): each query catches a far word with
/// probability >= 1 - (rho + delta) ~ 1 - 2*rho for a proximity ~ Johnson; we report the
/// conservative rate-only bound s * log2(1/rate) as target soundness bits.
fn target_bits(params: &Params) -> f64 {
    params.num_queries as f64 * params.log_blowup as f64
}

struct Timing {
    log_n: u32,
    prove_ms: f64,
    verify_ms: f64,
    proof_bytes: usize,
}

fn proof_size_bytes<F: Field>(p: &crystalline::Proof<F>) -> usize {
    // roots + per-query (values + paths) + final layer + syndromes, counted as raw bytes.
    let digest = 32usize;
    let felt = 8usize;
    let mut bytes = p.roots.len() * digest;
    bytes += p.final_layer.len() * felt;
    for syn in &p.layer_syndromes {
        bytes += syn.len() * felt;
    }
    for q in &p.queries {
        for r in &q.rounds {
            bytes += 2 * felt + (r.lo_path.len() + r.hi_path.len()) * digest;
        }
    }
    bytes
}

fn bench_field<F: Field>(name: &str, points: &[u32], params: Params) -> Vec<Timing> {
    println!(
        "\n=== Crystalline over {name}  (p has {} bits, rate 1/{}, {} queries) ===",
        F::BITS,
        1usize << params.log_blowup,
        params.num_queries
    );
    inspect_field::<F>().expect("defect inspection");
    println!(
        "{:>6} {:>12} {:>12} {:>14} {:>8}",
        "log n", "prove(ms)", "verify(ms)", "proof(bytes)", "result"
    );
    let mut out = Vec::new();
    for &log_n in points {
        let cw = honest_codeword::<F>(log_n, params.log_blowup, 0xC0DE ^ log_n as u64);

        let t0 = Instant::now();
        let proof = prove(&cw, params);
        let prove_ms = t0.elapsed().as_secs_f64() * 1e3;

        let t1 = Instant::now();
        let ok = verify(&proof);
        let verify_ms = t1.elapsed().as_secs_f64() * 1e3;

        let proof_bytes = proof_size_bytes(&proof);
        println!(
            "{:>6} {:>12.2} {:>12.3} {:>14} {:>8}",
            log_n,
            prove_ms,
            verify_ms,
            proof_bytes,
            if ok { "accept" } else { "REJECT" }
        );
        assert!(ok, "honest proof must verify");
        out.push(Timing {
            log_n,
            prove_ms,
            verify_ms,
            proof_bytes,
        });
    }
    out
}

fn main() {
    let params = Params::default();
    println!("Crystalline — FRI-style low-degree prover/verifier demo (§9.2)");
    println!(
        "Target soundness (rate-only lower bound): {:.0} bits  [s * log2(1/rate) = {} * {}]",
        target_bits(&params),
        params.num_queries,
        params.log_blowup
    );

    let points = [16u32, 20];
    let g = bench_field::<Goldilocks>("Goldilocks", &points, params);
    let b = bench_field::<BabyBear>("BabyBear", &points, params);

    println!("\n=== 64-bit (Goldilocks) vs 31-bit (BabyBear) prove+verify ===");
    println!(
        "{:>6} {:>18} {:>18} {:>10}",
        "log n", "Goldilocks p+v(ms)", "BabyBear p+v(ms)", "ratio G/B"
    );
    for (gr, br) in g.iter().zip(b.iter()) {
        let gt = gr.prove_ms + gr.verify_ms;
        let bt = br.prove_ms + br.verify_ms;
        println!(
            "{:>6} {:>18.2} {:>18.2} {:>9.2}x",
            gr.log_n, gt, bt, gt / bt
        );
    }
    let _ = (g.first().map(|t| t.proof_bytes), b.first().map(|t| t.proof_bytes));

    // Soundness demo: a corrupted codeword is rejected.
    println!("\n--- soundness demo (n = 2^16) ---");
    let log_n = 16u32;
    let n = 1usize << log_n;
    let mut cw = honest_codeword::<Goldilocks>(log_n, params.log_blowup, 1);
    let mut rng = Rng::new(999);
    for _ in 0..(n / 16) {
        let idx = (rng.next() as usize) % n;
        cw[idx] = cw[idx].add(Goldilocks::from_u64(rng.next() | 1));
    }
    let bad = prove(&cw, params);
    println!(
        "corrupted codeword ({} sites perturbed): verify = {}",
        n / 16,
        if verify(&bad) { "accept (BUG)" } else { "reject (correct)" }
    );
}
