//! Quantum tomographer for the Crystalline verifier: what can the verifier reconstruct
//! about the committed object from the measurements it legitimately makes?
//!
//! Runs the real prover/verifier at Ethereum-ish STARK parameters (BabyBear and Goldilocks,
//! `log n = 16`, rate `1/8`, `s = 32`), builds a [`crystalline::tomography::VerifierView`]
//! from each proof, and reports the four estimators of that module:
//!
//! * **quorum deficit** per layer — how tomographically complete the view is, layer by
//!   layer, ending at the fully observed final layer;
//! * **distance estimator** — per-round fold agreement with exact Clopper–Pearson bounds;
//! * **crystal-vs-melt evidence** — a three-channel log-likelihood ratio in bits;
//! * **stated incompleteness** — the bits and fibres the view provably cannot fix.
//!
//! ```text
//! cargo run --release -p crystalline --bin tomograph            # -> ../experiments
//! cargo run --release -p crystalline --bin tomograph -- DIR 14  # explicit dir and log n
//! ```
//!
//! Measurement only: nothing here participates in proving or verifying.

use std::fmt::Write as _;
use std::fs;
use std::path::{Path, PathBuf};

use crystalline::spectrum::intensity;
use crystalline::tomography::{
    evidence, fold_agreement, incompleteness, observe, pooled_agreement, quorum, spectral_probe,
    VerifierView,
};
use crystalline::{prove, prove_with_layer_hook, verify, Params, DEFAULT_LOG_BLOWUP};
use diamantane::field::{BabyBear, Field, Goldilocks};
use diamantane::ntt;

const DEFAULT_LOG_N: u32 = 16;
/// Confidence level of every interval printed: 95%.
const ALPHA: f64 = 0.05;
/// The layer the simulated adversary splices.
const SPLICE_LAYER: usize = 6;
/// Buckets for the opened-value uniformity check (chi-square with 15 d.o.f.).
const CHI_BUCKETS: usize = 16;
/// 95% critical value of chi-square with 15 degrees of freedom.
const CHI_CRIT_15: f64 = 24.996;

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
}

#[derive(Clone, Copy, PartialEq)]
enum Scenario {
    /// A genuine rate-1/8 codeword, folded faithfully.
    Honest,
    /// A codeword corrupted far beyond the correction radius, folded faithfully.
    Corrupt,
    /// An honest codeword, but the prover commits a vector differing from the layer it
    /// folds, on a `delta` fraction of one layer.
    Splice(f64),
}

impl Scenario {
    fn name(self) -> String {
        match self {
            Scenario::Honest => "honest".to_string(),
            Scenario::Corrupt => "corrupt".to_string(),
            Scenario::Splice(d) => format!("splice{:02}", (d * 100.0).round() as u32),
        }
    }
    fn describe(self) -> String {
        match self {
            Scenario::Honest => "honest rate-1/8 codeword, faithful prover".to_string(),
            Scenario::Corrupt => {
                "codeword corrupted at n/16 positions, still folded faithfully".to_string()
            }
            Scenario::Splice(d) => format!(
                "faithful prover except layer {SPLICE_LAYER}: commits a vector differing from the folded one on {:.0}% of positions",
                d * 100.0
            ),
        }
    }
}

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

/// Build the proof for a scenario, and return it with the verifier's verdict.
fn make_proof<F: Field>(scenario: Scenario, log_n: u32, params: Params) -> (crystalline::Proof<F>, bool) {
    let seed = 0x051D_51D5 ^ log_n as u64;
    let n = 1usize << log_n;
    let proof = match scenario {
        Scenario::Honest => prove(&honest_codeword::<F>(log_n, seed), params),
        Scenario::Corrupt => {
            let mut cw = honest_codeword::<F>(log_n, seed);
            let mut rng = Rng(seed ^ 0x7777);
            for _ in 0..(n / 16) {
                let i = (rng.next() as usize) % n;
                cw[i] = cw[i].add(F::from_u64(rng.next() | 1));
            }
            prove(&cw, params)
        }
        Scenario::Splice(delta) => {
            let cw = honest_codeword::<F>(log_n, seed);
            let mut rng = Rng(seed ^ 0xBEEF);
            prove_with_layer_hook(&cw, params, move |idx, layer| {
                if idx != SPLICE_LAYER {
                    return;
                }
                let m = layer.len();
                let target = ((delta * m as f64).round() as usize).min(m);
                let mut chosen = vec![false; m];
                let mut done = 0;
                while done < target {
                    let i = (rng.next() as usize) % m;
                    if !chosen[i] {
                        chosen[i] = true;
                        done += 1;
                    }
                }
                for (i, v) in layer.iter_mut().enumerate() {
                    if chosen[i] {
                        *v = v.add(F::one());
                    }
                }
            })
        }
    };
    let ok = verify(&proof);
    (proof, ok)
}

/// Chi-square statistic of the opened values against the uniform distribution on `F_p`.
fn opened_value_uniformity<F: Field>(view: &VerifierView<F>) -> (usize, f64) {
    let mut counts = [0usize; CHI_BUCKETS];
    let mut total = 0usize;
    for l in view.layers.iter().filter(|l| !l.cleartext) {
        for o in &l.opened {
            let b = ((o.value.to_u64() as u128 * CHI_BUCKETS as u128) / F::MODULUS as u128) as usize;
            counts[b.min(CHI_BUCKETS - 1)] += 1;
            total += 1;
        }
    }
    if total == 0 {
        return (0, f64::NAN);
    }
    let expected = total as f64 / CHI_BUCKETS as f64;
    let stat = counts
        .iter()
        .map(|&c| {
            let d = c as f64 - expected;
            d * d / expected
        })
        .sum();
    (total, stat)
}

#[allow(clippy::too_many_arguments)]
fn run<F: Field>(
    field: &str,
    scenario: Scenario,
    log_n: u32,
    params: Params,
    out: &Path,
    csv: &mut Csv,
    report: &mut String,
) {
    let (proof, verdict) = make_proof::<F>(scenario, log_n, params);
    let view = observe(&proof);
    assert_eq!(view.accepted, verdict, "the view must reproduce the verdict");

    let name = scenario.name();
    let q = quorum(&view);
    let agree = fold_agreement(&view, ALPHA);
    let pooled = pooled_agreement(&view, ALPHA);
    let spec = spectral_probe(&view);
    let ev = evidence(&view);
    let inc = incompleteness(&view);
    let (opened_total, chi) = opened_value_uniformity(&view);

    // ---- CSV rows
    for r in &q {
        let _ = writeln!(
            csv.quorum,
            "{field},{name},{},{},{},{:.9},{},{},{:.1},{:.1},{:.9},{}",
            r.layer,
            r.m,
            r.opened,
            r.coverage,
            r.syndrome_functionals,
            r.determined_cells,
            r.state_bits,
            r.deficit_bits,
            r.deficit_frac,
            r.is_quorum
        );
    }
    for r in &agree {
        let _ = writeln!(
            csv.distance,
            "{field},{name},{},{},{},{},{:.6},{:.6},{:.6},{:.6},{:.6}",
            r.round, r.m, r.checks, r.passes, r.agreement, r.ci_lo, r.ci_hi, r.delta_mle,
            r.delta_ci_hi
        );
    }
    let _ = writeln!(
        csv.distance,
        "{field},{name},pooled,{},{},{},{:.6},{:.6},{:.6},{:.6},{:.6}",
        pooled.m, pooled.checks, pooled.passes, pooled.agreement, pooled.ci_lo, pooled.ci_hi,
        pooled.delta_mle, pooled.delta_ci_hi
    );
    for r in &spec {
        let _ = writeln!(
            csv.spectral,
            "{field},{name},{},{},{},{},{},{}",
            r.layer, r.m, r.probes, r.forced_zero, r.observed_zero, r.consistent
        );
    }
    for r in &inc {
        let _ = writeln!(
            csv.incompleteness,
            "{field},{name},{},{},{},{},{:.1},{}",
            r.layer, r.m, r.unobserved, r.free_cells, r.free_bits, r.fibre_degenerate_pairs
        );
    }
    let fmt = |b: Option<f64>| match b {
        Some(v) => format!("{v:.1}"),
        None => "-inf".to_string(),
    };
    let _ = writeln!(
        csv.evidence,
        "{field},{name},{},{},{},{},{},{},{},{:.3},{opened_total},{chi:.3}",
        view.accepted,
        fmt(ev.fold_bits),
        fmt(ev.terminal_bits),
        fmt(ev.spectral_bits),
        fmt(ev.total_bits),
        if ev.total_bits.is_some() { "crystal" } else { "melt" },
        pooled.checks,
        pooled.delta_ci_hi,
    );

    // ---- opened positions, for the sparse-film rendering
    let mut opened = format!(
        "# verifier view: field={field} scenario={name} log_n={log_n} queries={} accepted={}\n\
         layer,m,position,value_intensity,cleartext\n",
        params.num_queries, view.accepted
    );
    for l in &view.layers {
        for o in &l.opened {
            let _ = writeln!(
                opened,
                "{},{},{},{:.6e},{}",
                l.index,
                l.m,
                o.position,
                intensity(o.value),
                l.cleartext
            );
        }
    }
    fs::write(
        out.join(format!("stark_tomograph_{field}_{name}_opened.csv")),
        opened,
    )
    .expect("write opened csv");

    // ---- human-readable report
    let _ = writeln!(
        report,
        "\n================================================================================\n\
         {} / {}  —  {}\n\
         verifier verdict: {}\n\
         ================================================================================",
        field.to_uppercase(),
        name,
        scenario.describe(),
        if view.accepted { "ACCEPT" } else { "REJECT" }
    );
    let _ = writeln!(
        report,
        "\n(a) QUORUM DEFICIT  — how much of each layer the view determines\n\
         layer      m   opened  coverage  +syn  determined/m   deficit (bits)   quorum?"
    );
    for r in &q {
        let _ = writeln!(
            report,
            "{:>5} {:>7} {:>8} {:>9.5} {:>5} {:>9}/{:<7} {:>14.0}   {}",
            r.layer,
            r.m,
            r.opened,
            r.coverage,
            r.syndrome_functionals,
            r.determined_cells,
            r.m,
            r.deficit_bits,
            if r.is_quorum { "YES (complete)" } else { "no" }
        );
    }
    let total_deficit: f64 = q.iter().map(|r| r.deficit_bits).sum();
    let total_state: f64 = q.iter().map(|r| r.state_bits).sum();
    let _ = writeln!(
        report,
        "tower total: {:.0} of {:.0} state bits undetermined ({:.4}% determined)",
        total_deficit,
        total_state,
        100.0 * (1.0 - total_deficit / total_state)
    );

    let _ = writeln!(
        report,
        "\n(b) DISTANCE ESTIMATOR — fold agreement per round, exact 95% Clopper-Pearson\n\
         round      m  checks  pass  agreement   95% CI (agreement)     delta_MLE  delta <= (95%)"
    );
    for r in &agree {
        let _ = writeln!(
            report,
            "{:>5} {:>7} {:>7} {:>5} {:>10.4}   [{:.4}, {:.4}]   {:>9.4}   {:>10.4}",
            r.round, r.m, r.checks, r.passes, r.agreement, r.ci_lo, r.ci_hi, r.delta_mle,
            r.delta_ci_hi
        );
    }
    let _ = writeln!(
        report,
        "pooled {:>25} {:>10.4}   [{:.4}, {:.4}]   {:>9.4}   {:>10.4}",
        format!("{} checks", pooled.checks),
        pooled.agreement,
        pooled.ci_lo,
        pooled.ci_hi,
        pooled.delta_mle,
        pooled.delta_ci_hi
    );

    let _ = writeln!(
        report,
        "\n(c) CRYSTAL vs MELT — log-likelihood ratio in bits (log2 p per satisfied constraint)\n\
         fold-consistency channel : {:>12}   ({} checks, {} failures)\n\
         terminal-constancy channel: {:>12}   (final layer of {} points, fully observed)\n\
         spectral (syndrome) channel: {:>11}   ({} forced-zero probes over the tower)\n\
         TOTAL                     : {:>12}   verdict: {}",
        fmt(ev.fold_bits),
        pooled.checks,
        pooled.checks - pooled.passes,
        fmt(ev.terminal_bits),
        view.final_layer.len(),
        fmt(ev.spectral_bits),
        spec.iter().map(|r| r.forced_zero).sum::<usize>(),
        fmt(ev.total_bits),
        if ev.total_bits.is_some() {
            "CRYSTAL"
        } else {
            "MELT (a channel is decisive against)"
        }
    );
    let _ = writeln!(
        report,
        "opened VALUES alone: {opened_total} field elements, chi-square vs uniform over {CHI_BUCKETS} buckets = {chi:.2} \
         (95% critical value {CHI_CRIT_15} on 15 d.o.f.) -> {}",
        if chi < CHI_CRIT_15 {
            "indistinguishable from uniform: the values carry no spectral information"
        } else {
            "deviates from uniform"
        }
    );

    let _ = writeln!(
        report,
        "\n(d) WHAT THE VIEW CANNOT DETERMINE\n\
         layer      m  unobserved   free cells   free bits   fibre-degenerate pairs"
    );
    for r in &inc {
        let _ = writeln!(
            report,
            "{:>5} {:>7} {:>11} {:>12} {:>11.0} {:>24}",
            r.layer, r.m, r.unobserved, r.free_cells, r.free_bits, r.fibre_degenerate_pairs
        );
    }
    let free_bits: f64 = inc.iter().map(|r| r.free_bits).sum();
    let fibres: usize = inc.iter().map(|r| r.fibre_degenerate_pairs).sum();
    let _ = writeln!(
        report,
        "tower total: {free_bits:.0} bits free, {fibres} fold pairs with neither element opened\n\
         (each such pair is a p-element fibre: the probe cannot distinguish states differing along it)"
    );

    println!(
        "{field:<11}{name:<10}verdict={:<7}pooled agreement={:.4} [{:.4},{:.4}]  evidence={}",
        if view.accepted { "ACCEPT" } else { "REJECT" },
        pooled.agreement,
        pooled.ci_lo,
        pooled.ci_hi,
        fmt(ev.total_bits)
    );
}

struct Csv {
    quorum: String,
    distance: String,
    spectral: String,
    evidence: String,
    incompleteness: String,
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
    let scenarios = [
        Scenario::Honest,
        Scenario::Corrupt,
        Scenario::Splice(0.25),
        Scenario::Splice(0.02),
    ];

    let mut csv = Csv {
        quorum: String::from(
            "field,scenario,layer,m,opened,coverage,syndrome_functionals,determined_cells,state_bits,deficit_bits,deficit_frac,is_quorum\n",
        ),
        distance: String::from(
            "field,scenario,round,m,checks,passes,agreement,ci_lo,ci_hi,delta_mle,delta_ci_hi\n",
        ),
        spectral: String::from(
            "field,scenario,layer,m,probes,forced_zero,observed_zero,consistent\n",
        ),
        evidence: String::from(
            "field,scenario,accepted,fold_bits,terminal_bits,spectral_bits,total_bits,verdict,fold_checks,delta_ci_hi,opened_values,chi_square\n",
        ),
        incompleteness: String::from(
            "field,scenario,layer,m,unobserved,free_cells,free_bits,fibre_degenerate_pairs\n",
        ),
    };

    let mut report = format!(
        "CRYSTALLINE VERIFIER — TOMOGRAPHY REPORT\n\
         =========================================\n\
         The verifier is an incomplete tomographer. This report contains only what a\n\
         verifier observes: Merkle roots, per-layer Diamantane syndromes, re-derived\n\
         Fiat-Shamir challenges, {} query openings per layer, and the final layer in the\n\
         clear. Parameters: log n = {log_n}, rate 1/8, s = {} queries, 95% intervals.\n\
         Descriptive instrumentation; no soundness claim is made or implied.\n",
        2 * params.num_queries,
        params.num_queries
    );

    for scenario in scenarios {
        run::<BabyBear>("babybear", scenario, log_n, params, &out, &mut csv, &mut report);
    }
    for scenario in scenarios {
        run::<Goldilocks>("goldilocks", scenario, log_n, params, &out, &mut csv, &mut report);
    }

    fs::write(out.join("stark_tomograph_quorum.csv"), csv.quorum).expect("write quorum csv");
    fs::write(out.join("stark_tomograph_distance.csv"), csv.distance).expect("write distance csv");
    fs::write(out.join("stark_tomograph_spectral.csv"), csv.spectral).expect("write spectral csv");
    fs::write(out.join("stark_tomograph_evidence.csv"), csv.evidence).expect("write evidence csv");
    fs::write(
        out.join("stark_tomograph_incompleteness.csv"),
        csv.incompleteness,
    )
    .expect("write incompleteness csv");
    fs::write(out.join("stark_tomograph_report.txt"), &report).expect("write report");
    println!("wrote stark_tomograph_*.csv and stark_tomograph_report.txt to {}", out.display());
}
