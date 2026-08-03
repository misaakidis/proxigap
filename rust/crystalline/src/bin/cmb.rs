//! The crystal's cosmic-background-radiation analogue, as seen from **inside** the space.
//!
//! Time is depth: the fold is the dynamics and the layer index is the time step, so the
//! tower is a radial coordinate on the tree and the tree's boundary-at-infinity is the sky.
//! This driver dumps what an interior observer would need to draw that sky:
//!
//! * `*_shells.csv`  — position-space values of every FRI layer, wrapped on the boundary
//!   circle by the tree arc (bit-reversed index) so the layers nest as dyadic arcs;
//! * `*_wavelet.csv` — the Haar detail coefficients by scale, the tree's multipole sky;
//! * `stark_cmb_haar.csv` — per-scale Haar power: the tree's angular power spectrum, with
//!   each scale's `2^k` redshift (B7: one factor-2 per fold step);
//! * `stark_cmb_runs.csv` — per run: verdict, terminal object, monopole, sky statistics.
//!
//! ```text
//! cargo run --release -p crystalline --bin cmb                 # -> ../experiments, log n = 16
//! cargo run --release -p crystalline --bin cmb -- DIR 14       # explicit dir and log n
//! cargo run --release -p crystalline --bin cmb -- DIR 16 full  # also dump the complete leaf fields
//! ```
//!
//! The codewords are the same three the crystallography heatmap photographs (same seeds),
//! so the sky and the film describe the same object. Measurement only.

use std::fmt::Write as _;
use std::fs;
use std::path::{Path, PathBuf};

use crystalline::haar::{haar_transform, redshift, scale_occupancy, scale_power, tree_arc};
use crystalline::spectrum::{band_edge, centered, intensity, lit_fraction, spectrum};
use crystalline::{layer_tower, prove, verify, Params, DEFAULT_LOG_BLOWUP};
use diamantane::field::{BabyBear, Field, Goldilocks};
use diamantane::ntt;

/// Angular cells written per shell / per scale (the sky is drawn at this resolution).
const CELLS: usize = 256;
const DEFAULT_LOG_N: u32 = 16;

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
}

#[derive(Clone, Copy, PartialEq, Eq)]
enum Variant {
    Honest,
    Corrupt,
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

/// The same three codewords the heatmap driver builds, with the same seeds.
fn codeword<F: Field>(variant: Variant, log_n: u32) -> Vec<F> {
    let n = 1usize << log_n;
    let seed = 0xABCD_EF01 ^ log_n as u64;
    let mut rng = Rng(seed | 1);
    let mut coeffs = vec![F::zero(); n];
    for c in coeffs.iter_mut().take(n >> DEFAULT_LOG_BLOWUP) {
        *c = F::from_u64(rng.next() % (F::MODULUS - 1) + 1);
    }
    ntt::ntt(&mut coeffs);
    let mut cw = coeffs;
    match variant {
        Variant::Honest => {}
        Variant::Corrupt => {
            let mut rng = Rng(seed ^ 0x7777_7777);
            for _ in 0..(n / 16) {
                let i = (rng.next() as usize) % n;
                cw[i] = cw[i].add(F::from_u64(rng.next() | 1));
            }
        }
        Variant::Coset => {
            for (i, e) in cw.iter_mut().enumerate() {
                if i % 8 == 3 {
                    *e = e.add(F::one());
                }
            }
        }
    }
    cw
}

/// Bin a vector onto the boundary circle by tree arc, keeping an average (the smoothed
/// sky), a sample (the sky at drawing resolution, which preserves the speckle), the sampled
/// value itself, and the occupancy.
///
/// The sampled *value* is normalized to `[0, 1)` by `p` and is **injective** on field
/// elements, so a shell that is genuinely constant renders as one colour; the intensity is
/// the squared centered lift and cannot separate `c` from `-c`.
fn wrap_on_boundary<F: Field>(v: &[F]) -> Vec<(usize, f64, f64, f64, f64)> {
    let m = v.len();
    let cells = CELLS.min(m);
    let mut sum = vec![0.0f64; cells];
    let mut count = vec![0usize; cells];
    let mut nonzero = vec![0usize; cells];
    let mut sample = vec![f64::NAN; cells];
    let mut sample_value = vec![f64::NAN; cells];
    for (i, &value) in v.iter().enumerate() {
        let arc = tree_arc(i, m);
        let cell = arc * cells / m;
        let x = intensity(value);
        sum[cell] += x;
        count[cell] += 1;
        if !value.is_zero() {
            nonzero[cell] += 1;
        }
        if sample[cell].is_nan() {
            sample[cell] = x;
            sample_value[cell] = value.to_u64() as f64 / F::MODULUS as f64;
        }
    }
    (0..cells)
        .map(|c| {
            (
                c,
                sum[c] / count[c] as f64,
                sample[c],
                sample_value[c],
                nonzero[c] as f64 / count[c] as f64,
            )
        })
        .collect()
}

/// Mean and relative fluctuation of the sky's intensity — the `delta T / T` analogue.
fn sky_statistics<F: Field>(v: &[F]) -> (f64, f64) {
    let n = v.len() as f64;
    let mean: f64 = v.iter().map(|&x| intensity(x)).sum::<f64>() / n;
    let var: f64 = v
        .iter()
        .map(|&x| {
            let d = intensity(x) - mean;
            d * d
        })
        .sum::<f64>()
        / n;
    (mean, var.sqrt() / mean)
}

#[allow(clippy::too_many_arguments)]
fn run<F: Field>(
    field: &str,
    variant: Variant,
    log_n: u32,
    params: Params,
    out: &Path,
    dump_full: bool,
    haar_csv: &mut String,
    runs_csv: &mut String,
    fall_haar: &mut String,
    fall_metrics: &mut String,
) {
    let cw = codeword::<F>(variant, log_n);
    let proof = prove(&cw, params);
    let accepted = verify(&proof);
    let layers = layer_tower(&cw, params);
    let name = variant.name();

    let header = format!(
        "# crystalline sky | field={field} p={} log_n={log_n} variant={name} \
         rate=1/{} layers={} accepted={accepted} cells<={CELLS}\n",
        F::MODULUS,
        1usize << params.log_blowup,
        layers.len()
    );

    // ---- the radial shells: every FRI layer wrapped on the boundary circle
    let mut shells = header.clone();
    shells.push_str(
        "# cell = dyadic arc of the tree boundary (bit-reversed index); sample_* = the arc's first position\n\
         # sample_value is the canonical representative over p: injective on field elements, so a constant shell is one colour\n\
         layer,m,cells,cell,mean_intensity,sample_intensity,sample_value,nonzero_frac\n",
    );
    for (li, layer) in layers.iter().enumerate() {
        let wrapped = wrap_on_boundary(layer);
        let cells = wrapped.len();
        for (cell, mean, sample, value, nz) in wrapped {
            let _ = writeln!(
                shells,
                "{li},{},{cells},{cell},{mean:.4e},{sample:.4e},{value:.6},{nz:.4}",
                layer.len()
            );
        }
    }
    fs::write(
        out.join(format!("stark_cmb_{field}_{name}_shells.csv")),
        shells,
    )
    .expect("write shells csv");

    // ---- the multipole sky: Haar details by scale
    let (details, monopole) = haar_transform(&cw);
    let mut wavelet = header.clone();
    wavelet.push_str(
        "# scale k: detail vector of length m/2^k, redshift 2^k; cell = dyadic arc\n\
         scale,cells_total,redshift,cells,cell,mean_intensity,sample_intensity,sample_value,nonzero_frac\n",
    );
    for (k1, detail) in details.iter().enumerate() {
        let scale = k1 + 1;
        let wrapped = wrap_on_boundary(detail);
        let cells = wrapped.len();
        for (cell, mean, sample, value, nz) in wrapped {
            let _ = writeln!(
                wavelet,
                "{scale},{},{},{cells},{cell},{mean:.4e},{sample:.4e},{value:.6},{nz:.4}",
                detail.len(),
                redshift(scale)
            );
        }
    }
    fs::write(
        out.join(format!("stark_cmb_{field}_{name}_wavelet.csv")),
        wavelet,
    )
    .expect("write wavelet csv");

    // ---- the angular power spectrum
    for (k1, detail) in details.iter().enumerate() {
        let scale = k1 + 1;
        let cells = detail.len();
        let power = scale_power(detail);
        let occ = scale_occupancy(detail);
        let _ = writeln!(
            haar_csv,
            "{field},{name},{scale},{cells},{},{power:.6e},{:.6e},{occ},{:.6}",
            redshift(scale),
            power / cells as f64,
            occ as f64 / cells as f64
        );
    }

    // ---- THE FALL: one frame per fold step, the sky as seen from depth k.
    //
    // Frame k is built from the remaining tower (layers k and below), so its sky is layer
    // k's evaluation vector. Two towers are measured: the FRI gamma-fold (the prover's own
    // frames) and the plain corpus fold `c(y) + c(y + m/2)`, along which B7's shift is an
    // identity. The infall is universal and scheduled: one layer per time step, terminating
    // at the tower bottom.
    let n = cw.len();
    let mut plain: Vec<Vec<F>> = vec![cw.clone()];
    while plain.last().unwrap().len() > layers.last().unwrap().len() {
        let (scaling, _) = crystalline::haar::haar_step(plain.last().unwrap());
        plain.push(scaling);
    }
    let leaf_details = haar_transform(&cw).0;

    for (tower, frames) in [("fri", &layers), ("plain", &plain)] {
        let mut previous: Option<Vec<Vec<F>>> = None;
        for (k, frame) in frames.iter().enumerate() {
            let m = frame.len();
            let (details, _) = haar_transform(frame);
            let spec = spectrum(frame);

            // does the ladder shift by exactly one scale relative to the previous frame?
            let shift_exact = match &previous {
                None => true,
                Some(prev) => {
                    details.len() + 1 == prev.len()
                        && details.iter().zip(prev.iter().skip(1)).all(|(a, b)| a == b)
                }
            };
            // and relative to the leaf frame, dropping k scales?
            let shift_from_leaf = details.len() + k == leaf_details.len()
                && details
                    .iter()
                    .zip(leaf_details.iter().skip(k))
                    .all(|(a, b)| a == b);

            let dark: Vec<usize> = details
                .iter()
                .enumerate()
                .filter(|(_, d)| scale_occupancy(d) == 0)
                .map(|(k1, _)| k1 + 1)
                .collect();

            for (k1, detail) in details.iter().enumerate() {
                let scale = k1 + 1;
                let cells = detail.len();
                let power = scale_power(detail);
                let occ = scale_occupancy(detail);
                let _ = writeln!(
                    fall_haar,
                    "{field},{name},{tower},{k},{m},{scale},{cells},{},{power:.6e},{:.6e},{occ},{:.6}",
                    redshift(scale),
                    power / cells as f64,
                    occ as f64 / cells as f64
                );
            }

            let (mean, contrast) = sky_statistics(frame);
            // the horizon ledger behind the observer: every peeled layer contributed m/2
            // cells to the traced-out register, and they sum to n - m.
            let erased = n - m;
            let _ = writeln!(
                fall_metrics,
                "{field},{name},{tower},{k},{m},{},{},{},{},{},{:.6},{:.6},{mean:.6},{contrast:.6},{erased},{:.1},{shift_exact},{shift_from_leaf}",
                frames.len() - k,
                details.len(),
                details.len() - dark.len(),
                dark.len(),
                band_edge(&spec),
                band_edge(&spec) as f64 / m as f64,
                lit_fraction(&spec),
                erased as f64 * (F::MODULUS as f64).log2(),
            );
            previous = Some(details);
        }
    }

    // ---- the run row
    let final_layer = layers.last().unwrap();
    let constant = final_layer.iter().all(|&v| v == final_layer[0]);
    let (mean, contrast) = sky_statistics(&cw);
    let _ = writeln!(
        runs_csv,
        "{field},{name},{log_n},{},{accepted},{constant},{},{:.6},{mean:.6},{contrast:.6}",
        layers.len(),
        monopole.to_u64(),
        centered(final_layer[0]) / F::MODULUS as f64,
    );

    if dump_full {
        let mut leaf = header.clone();
        leaf.push_str("# the complete leaf field (layer 0)\nposition,tree_arc,intensity\n");
        for (i, &value) in cw.iter().enumerate() {
            let _ = writeln!(
                leaf,
                "{i},{},{:.6e}",
                tree_arc(i, cw.len()),
                intensity(value)
            );
        }
        fs::write(
            out.join(format!("stark_cmb_{field}_{name}_leaf.csv")),
            leaf,
        )
        .expect("write leaf csv");
    }

    let dark: Vec<usize> = details
        .iter()
        .enumerate()
        .filter(|(_, d)| scale_occupancy(d) == 0)
        .map(|(k1, _)| k1 + 1)
        .collect();
    println!(
        "{field:<11}{name:<9}accepted={accepted:<6}terminal={:<9}monopole={:<21}dT/T={contrast:.3}  dark scales={dark:?}",
        if constant { "constant" } else { "speckled" },
        monopole.to_u64()
    );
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
    let dump_full = args.get(3).map(|s| s == "full").unwrap_or(false);
    fs::create_dir_all(&out).expect("create output directory");

    let params = Params::default();
    println!(
        "crystal sky: log_n={log_n} rate=1/{} -> {}",
        1usize << params.log_blowup,
        out.display()
    );

    let mut haar_csv = String::from(
        "field,variant,scale,cells,redshift,power,power_per_cell,nonzero_cells,occupancy\n",
    );
    let mut runs_csv = String::from(
        "field,variant,log_n,layers,accepted,terminal_constant,monopole,terminal_value_centered,sky_mean_intensity,sky_contrast\n",
    );

    let mut fall_haar = String::from(
        "field,variant,tower,frame,m,scale,cells,redshift,power,power_per_cell,nonzero_cells,occupancy\n",
    );
    let mut fall_metrics = String::from(
        "field,variant,tower,frame,m,layers_remaining,scales,lit_scales,dark_scales,band_edge,band_frac,spectral_lit_fraction,sky_mean_intensity,sky_contrast,erased_cells,erased_bits,shift_exact_vs_previous,shift_exact_vs_leaf\n",
    );

    for variant in [Variant::Honest, Variant::Corrupt, Variant::Coset] {
        run::<BabyBear>(
            "babybear",
            variant,
            log_n,
            params,
            &out,
            dump_full,
            &mut haar_csv,
            &mut runs_csv,
            &mut fall_haar,
            &mut fall_metrics,
        );
    }
    for variant in [Variant::Honest, Variant::Corrupt, Variant::Coset] {
        run::<Goldilocks>(
            "goldilocks",
            variant,
            log_n,
            params,
            &out,
            dump_full,
            &mut haar_csv,
            &mut runs_csv,
            &mut fall_haar,
            &mut fall_metrics,
        );
    }

    fs::write(out.join("stark_cmb_haar.csv"), haar_csv).expect("write haar csv");
    fs::write(out.join("stark_cmb_fall_haar.csv"), fall_haar).expect("write fall haar csv");
    fs::write(out.join("stark_cmb_fall_metrics.csv"), fall_metrics).expect("write fall metrics csv");
    fs::write(out.join("stark_cmb_runs.csv"), runs_csv).expect("write runs csv");
    println!("wrote stark_cmb_*.csv to {}", out.display());
}
