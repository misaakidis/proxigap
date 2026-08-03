//! Crystallography heatmap driver: dump the spectrum of every FRI layer of a Crystalline
//! proof to CSV, for an honest codeword and for corrupted ones.
//!
//! For each field and each codeword variant this runs the real prover pipeline
//! ([`crystalline::prove`] / [`crystalline::verify`]) at Ethereum-ish STARK parameters,
//! replays the same decimation tower through the instrumentation hook
//! [`crystalline::layer_tower`], and writes, per layer:
//!
//! * `*_spectrum.csv`  — per-frequency intensity `|f_hat(r)|^2` (normalized centered lift);
//! * `*_binned.csv`    — the same axis downsampled to at most `BINS` bins (mean/max/lit);
//! * `*_tomogram.csv`  — the layer tomogram: energy and occupancy per `v_2(r)` shell.
//!
//! Plus two roll-ups, `stark_heatmap_runs.csv` (one row per run) and
//! `stark_heatmap_summary.csv` (one row per layer).
//!
//! ```text
//! cargo run --release -p crystalline --bin heatmap            # defaults: ../experiments, log n = 16
//! cargo run --release -p crystalline --bin heatmap -- DIR 14  # explicit output dir and log n
//! ```
//!
//! Measurement only: nothing here is part of proving or verifying.

use std::fmt::Write as _;
use std::fs;
use std::path::{Path, PathBuf};
use std::time::Instant;

use crystalline::spectrum::{
    band_edge, bin_intensities, intensities, lit_fraction, num_shells, shell_energies,
    shell_occupancy, shell_sizes, spectrum,
};
use crystalline::{layer_tower, prove, verify, Params, DEFAULT_LOG_BLOWUP};
use diamantane::field::{BabyBear, Field, Goldilocks};
use diamantane::ntt;

/// Frequency bins in the downsampled files (a layer shorter than this gets one bin per
/// frequency).
const BINS: usize = 512;

/// Default domain size exponent: `n = 2^16`, the size the README benchmarks.
const DEFAULT_LOG_N: u32 = 16;

/// xorshift64 — the same toy generator the crate's tests use.
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
}

/// The three codewords we photograph.
#[derive(Clone, Copy, PartialEq, Eq)]
enum Variant {
    /// A random polynomial of degree `< n/8` on `mu_n`: the crystal.
    Honest,
    /// The same, perturbed at `n/16` positions well beyond the correction radius: the melt.
    Corrupt,
    /// The same, plus the indicator of one full coset of `mu_{n/8}` — Diamantane's
    /// condensate block, whose spectrum lives only on the multiples of `n/8`.
    Coset,
}

impl Variant {
    fn name(self) -> &'static str {
        match self {
            Variant::Honest => "honest",
            Variant::Corrupt => "corrupt",
            Variant::Coset => "coset",
        }
    }
}

/// An honest rate-`1/8` codeword: random polynomial of degree `< n/8` evaluated on `mu_n`.
fn honest_codeword<F: Field>(log_n: u32, seed: u64) -> Vec<F> {
    let n = 1usize << log_n;
    let mut rng = Rng(seed | 1);
    let mut coeffs = vec![F::zero(); n];
    for c in coeffs.iter_mut().take(n >> DEFAULT_LOG_BLOWUP) {
        *c = F::from_u64(rng.next() % (F::MODULUS - 1) + 1);
    }
    ntt::ntt(&mut coeffs);
    coeffs
}

/// Build the codeword for a variant; returns it together with the number of touched
/// positions (0 for the honest one).
fn codeword<F: Field>(variant: Variant, log_n: u32, seed: u64) -> (Vec<F>, usize) {
    let n = 1usize << log_n;
    let mut cw = honest_codeword::<F>(log_n, seed);
    match variant {
        Variant::Honest => (cw, 0),
        Variant::Corrupt => {
            let mut rng = Rng(seed ^ 0x7777_7777);
            let touched = n / 16;
            for _ in 0..touched {
                let idx = (rng.next() as usize) % n;
                cw[idx] = cw[idx].add(F::from_u64(rng.next() | 1));
            }
            (cw, touched)
        }
        Variant::Coset => {
            // one full block of the domain: the indices congruent to 3 mod 8, i.e. a coset
            // of mu_{n/8} inside mu_n.
            let mut touched = 0;
            for (i, e) in cw.iter_mut().enumerate() {
                if i % 8 == 3 {
                    *e = e.add(F::one());
                    touched += 1;
                }
            }
            (cw, touched)
        }
    }
}

/// One run's roll-up row.
struct RunRow {
    field: &'static str,
    variant: &'static str,
    log_n: u32,
    layers: usize,
    verified: bool,
    prove_ms: f64,
    verify_ms: f64,
    touched: usize,
    modulus: u64,
}

fn path(out: &Path, name: &str) -> PathBuf {
    out.join(name)
}

/// Photograph one (field, variant) pair: prove, replay the tower, dump the spectra.
fn run<F: Field>(
    field: &'static str,
    variant: Variant,
    log_n: u32,
    params: Params,
    out: &Path,
    dump_full: bool,
    summary: &mut String,
) -> RunRow {
    let (cw, touched) = codeword::<F>(variant, log_n, 0xABCD_EF01 ^ log_n as u64);

    let t0 = Instant::now();
    let proof = prove(&cw, params);
    let prove_ms = t0.elapsed().as_secs_f64() * 1e3;
    let t1 = Instant::now();
    let verified = verify(&proof);
    let verify_ms = t1.elapsed().as_secs_f64() * 1e3;

    let layers = layer_tower(&cw, params);
    assert_eq!(layers.len(), proof.roots.len() + 1);

    let stem = format!("stark_heatmap_{field}_{}", variant.name());
    let header = format!(
        "# crystalline FRI layer spectra | field={field} p={} log_n={log_n} rate=1/{} \
         queries={} variant={} touched={touched} layers={} verified={verified}\n",
        F::MODULUS,
        1usize << params.log_blowup,
        params.num_queries,
        variant.name(),
        layers.len(),
    );

    let mut full = String::new();
    let mut binned = String::new();
    let mut tomo = String::new();
    if dump_full {
        full.push_str(&header);
        full.push_str("# m = n >> layer; intensity is |f_hat(r)|^2 with the normalized centered lift, exactly 0 on a zero coefficient\n");
        full.push_str("layer,r,v2,intensity\n");
    }
    binned.push_str(&header);
    binned.push_str("# frequency axis downsampled to at most 512 bins per layer\n");
    binned.push_str("layer,m,bin,lo,hi,mean_intensity,max_intensity,nonzero_frac\n");
    tomo.push_str(&header);
    tomo.push_str("# layer tomogram: energy per v2(r) shell (shell log2(m) is the DC coefficient r=0)\n");
    tomo.push_str("layer,m,shell,shell_size,energy,nonzero_count\n");

    for (li, layer) in layers.iter().enumerate() {
        let m = layer.len();
        let spec = spectrum(layer);
        let ints: Vec<f64> = intensities(layer);

        if dump_full {
            for (r, &i) in ints.iter().enumerate() {
                let v2 = crystalline::spectrum::shell(r, m);
                if i == 0.0 {
                    let _ = writeln!(full, "{li},{r},{v2},0");
                } else {
                    let _ = writeln!(full, "{li},{r},{v2},{i:.6e}");
                }
            }
        }

        for (b, bin) in bin_intensities(&ints, BINS).iter().enumerate() {
            let _ = writeln!(
                binned,
                "{li},{m},{b},{},{},{:.6e},{:.6e},{:.6}",
                bin.lo, bin.hi, bin.mean, bin.max, bin.nonzero_frac
            );
        }

        let energies = shell_energies(&ints);
        let occ = shell_occupancy(&spec);
        let sizes = shell_sizes(m);
        for j in 0..num_shells(m) {
            let _ = writeln!(
                tomo,
                "{li},{m},{j},{},{:.6e},{}",
                sizes[j], energies[j], occ[j]
            );
        }

        let edge = band_edge(&spec);
        let total: f64 = ints.iter().sum();
        let _ = writeln!(
            summary,
            "{field},{},{log_n},{li},{m},{edge},{:.6},{:.6},{:.6e}",
            variant.name(),
            edge as f64 / m as f64,
            lit_fraction(&spec),
            total
        );
    }

    if dump_full {
        fs::write(path(out, &format!("{stem}_spectrum.csv")), &full).expect("write spectrum csv");
    }
    fs::write(path(out, &format!("{stem}_binned.csv")), &binned).expect("write binned csv");
    fs::write(path(out, &format!("{stem}_tomogram.csv")), &tomo).expect("write tomogram csv");

    println!(
        "{field:<11}{:<9}log_n={log_n} layers={:<3} verified={verified:<5} prove={prove_ms:.0}ms verify={verify_ms:.1}ms",
        variant.name(),
        layers.len()
    );

    RunRow {
        field,
        variant: variant.name(),
        log_n,
        layers: layers.len(),
        verified,
        prove_ms,
        verify_ms,
        touched,
        modulus: F::MODULUS,
    }
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let out: PathBuf = match args.get(1) {
        Some(d) => PathBuf::from(d),
        None => PathBuf::from(concat!(env!("CARGO_MANIFEST_DIR"), "/../../experiments")),
    };
    let log_n: u32 = args
        .get(2)
        .map(|s| s.parse().expect("log_n must be an integer"))
        .unwrap_or(DEFAULT_LOG_N);
    fs::create_dir_all(&out).expect("create output directory");

    let params = Params::default();
    println!(
        "crystallography heatmap: log_n={log_n} rate=1/{} queries={} -> {}",
        1usize << params.log_blowup,
        params.num_queries,
        out.display()
    );

    let mut summary =
        String::from("field,variant,log_n,layer,m,band_edge,band_frac,lit_fraction,total_energy\n");
    let mut runs: Vec<RunRow> = Vec::new();

    // BabyBear is the headline run: full per-frequency dumps for the honest/corrupt pair.
    for variant in [Variant::Honest, Variant::Corrupt, Variant::Coset] {
        let full = variant != Variant::Coset;
        runs.push(run::<BabyBear>(
            "babybear",
            variant,
            log_n,
            params,
            &out,
            full,
            &mut summary,
        ));
    }
    // Goldilocks: the same photograph, binned + tomogram only (the full dumps would be
    // several MB of duplicate structure).
    for variant in [Variant::Honest, Variant::Corrupt, Variant::Coset] {
        runs.push(run::<Goldilocks>(
            "goldilocks",
            variant,
            log_n,
            params,
            &out,
            false,
            &mut summary,
        ));
    }

    let mut runs_csv = String::from(
        "field,modulus,variant,log_n,layers,touched_positions,verified,prove_ms,verify_ms\n",
    );
    for r in &runs {
        let _ = writeln!(
            runs_csv,
            "{},{},{},{},{},{},{},{:.3},{:.3}",
            r.field,
            r.modulus,
            r.variant,
            r.log_n,
            r.layers,
            r.touched,
            r.verified,
            r.prove_ms,
            r.verify_ms
        );
    }
    fs::write(path(&out, "stark_heatmap_runs.csv"), runs_csv).expect("write runs csv");
    fs::write(path(&out, "stark_heatmap_summary.csv"), summary).expect("write summary csv");
    println!("wrote stark_heatmap_*.csv to {}", out.display());
}
