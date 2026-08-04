//! THE TERMINAL-CHECK ADVERSARY — the registered question the syndrome-probe audit left open.
//!
//! `notes/syndrome_probe_audit.md` §6(c) named exactly one thing as undelivered:
//!
//! > "The adaptive adversary is the simplest one. It zeroes the probes and does nothing
//! > else, and is still rejected by the terminal-constancy check. The question *can the
//! > probes be zeroed while also passing the terminal check* is **not answered** here —
//! > that is the next thing to build, and it is the one that would decide whether the
//! > filter has any adversarial value at all."
//!
//! This binary answers it. Four parts, in order:
//!
//! 1. THE JOINT CONSTRAINT SYSTEM, by rank over the actual field. Per layer the probe
//!    conditions are `forced` linear functionals of the committed vector; the terminal
//!    check is `final_len - 1` more. The question is whether the union has rank
//!    `probes + terminal` (independent — the adversary pays twice) or less.
//! 2. THE SPECTRAL TRAJECTORY CENSUS, exhaustive over all `n` frequencies: which
//!    single-frequency perturbations of an honest codeword evade EVERY forced probe of
//!    a faithfully folded tower? This is the `gamma`-independent attack surface and it
//!    is enumerated, not sampled.
//! 3. THE CONSTRAINED ADVERSARIES, run against the real prover and the real verifier,
//!    with the rejection decomposed BY CHANNEL (structural / syndrome recheck /
//!    positions / terminal constancy / Merkle / fold consistency) so that "verify
//!    rejects" is never reported without saying which check did it.
//! 4. THE FRONTIER: patching only the layers above a cutoff trades audit detection
//!    against fold-consistency detection. Swept.
//!
//! Measurement only. The adversaries are constructed; the rates are rates against those
//! constructions; nothing here is a soundness claim.
//!
//! ```text
//! cargo run --release -p crystalline --bin terminal_adversary -- ../experiments 16 32
//! ```

use std::fmt::Write as _;
use std::fs;
use std::path::PathBuf;

use crystalline::tomography::observe;
use crystalline::{prove, prove_with_layer_hook, verify, Params, DEFAULT_LOG_BLOWUP};
use diamantane::compress::syndrome;
use diamantane::field::{BabyBear, Field, Goldilocks};
use diamantane::ntt;

const DEFAULT_LOG_N: u32 = 16;
const DEFAULT_SEEDS: u64 = 32;
const SYN_LEN: usize = 8;

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
}

/// The forced-zero probe set for a layer of length `m` — identical to the audit's, and
/// generated from the parameters alone.
fn forced_probes(m: usize, log_blowup: u32) -> Vec<usize> {
    let band = 1usize << log_blowup;
    (1..=SYN_LEN)
        .filter(|&s| {
            let freq = (m + m - s % m) % m;
            freq >= m / band
        })
        .collect()
}

/// The DFT frequency a probe `s` reads on a layer of length `m`.
fn probe_freq(m: usize, s: usize) -> usize {
    (m + m - s % m) % m
}

fn solve<F: Field>(mut a: Vec<Vec<F>>, mut b: Vec<F>) -> Option<Vec<F>> {
    let k = b.len();
    for i in 0..k {
        let piv = (i..k).find(|&r| !a[r][i].is_zero())?;
        a.swap(i, piv);
        b.swap(i, piv);
        let inv = a[i][i].inv();
        for v in a[i].iter_mut().skip(i) {
            *v = v.mul(inv);
        }
        b[i] = b[i].mul(inv);
        let pivot_row = a[i].clone();
        for r in 0..k {
            if r != i && !a[r][i].is_zero() {
                let f = a[r][i];
                for (v, &pv) in a[r].iter_mut().zip(pivot_row.iter()).skip(i) {
                    *v = v.sub(f.mul(pv));
                }
                b[r] = b[r].sub(f.mul(b[i]));
            }
        }
    }
    Some(b)
}

/// Rank of a matrix over `F` by Gaussian elimination. Exact.
fn rank<F: Field>(mut a: Vec<Vec<F>>) -> usize {
    if a.is_empty() {
        return 0;
    }
    let cols = a[0].len();
    let rows = a.len();
    let mut r = 0usize;
    for c in 0..cols {
        if r == rows {
            break;
        }
        let Some(piv) = (r..rows).find(|&i| !a[i][c].is_zero()) else {
            continue;
        };
        a.swap(r, piv);
        let inv = a[r][c].inv();
        for v in a[r].iter_mut() {
            *v = v.mul(inv);
        }
        let pr = a[r].clone();
        for (i, row) in a.iter_mut().enumerate() {
            if i != r && !row[c].is_zero() {
                let f = row[c];
                for (v, &pv) in row.iter_mut().zip(pr.iter()) {
                    *v = v.sub(f.mul(pv));
                }
            }
        }
        r += 1;
    }
    r
}

/// Patch `layer` on `forced.len()` positions so every forced probe vanishes.
fn zero_forced_probes<F: Field>(layer: &mut [F], forced: &[usize], rng: &mut Rng) -> usize {
    let m = layer.len();
    if forced.is_empty() || m <= forced.len() {
        return 0;
    }
    let bits = m.trailing_zeros();
    let omega = F::two_adic_root(bits);
    let k = forced.len();
    for _attempt in 0..16 {
        let mut pos: Vec<usize> = Vec::with_capacity(k);
        while pos.len() < k {
            let p = (rng.next() as usize) % m;
            if !pos.contains(&p) {
                pos.push(p);
            }
        }
        let syn = syndrome(layer, SYN_LEN);
        let b: Vec<F> = forced.iter().map(|&s| syn[s - 1].neg()).collect();
        let a: Vec<Vec<F>> = forced
            .iter()
            .map(|&s| {
                pos.iter()
                    .map(|&p| omega.pow(((p as u64) * (s as u64)) % (m as u64)))
                    .collect()
            })
            .collect();
        if let Some(x) = solve::<F>(a, b) {
            for (j, &p) in pos.iter().enumerate() {
                layer[p] = layer[p].add(x[j]);
            }
            return k;
        }
    }
    0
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

/// An honest codeword plus a single out-of-band FREQUENCY `j`. The prover then folds
/// FAITHFULLY: every fold relation, every Merkle path, holds exactly. Only the spectrum
/// is wrong. This is the `gamma`-independent attack surface of part 2, realised.
fn spectral_corrupt<F: Field>(log_n: u32, seed: u64, j: usize) -> Vec<F> {
    let n = 1usize << log_n;
    let mut rng = Rng(seed | 1);
    let mut coeffs = vec![F::zero(); n];
    for c in coeffs.iter_mut().take(n >> DEFAULT_LOG_BLOWUP) {
        *c = F::from_u64(rng.next() % (F::MODULUS - 1) + 1);
    }
    coeffs[j] = F::from_u64(rng.next() % (F::MODULUS - 1) + 1);
    ntt::ntt(&mut coeffs);
    coeffs
}

#[derive(Clone, Copy, PartialEq, Debug)]
enum Adv {
    Honest,
    Corrupt(usize),
    /// corrupt(k) + zero the forced probes at EVERY layer, final layer INCLUDED.
    /// This is the constrained adversary the registered question asks for.
    PatchAll(usize),
    /// corrupt(k) + zero the forced probes only at layers of index <= `lmax`.
    PatchDown(usize, usize),
    /// corrupt(k) + zero the forced probes ONLY at the final layer, i.e. make the final
    /// layer constant and touch nothing else. Isolates the terminal patch's own cost.
    PatchFinalOnly(usize),
    /// honest codeword + one out-of-band frequency; folds faithfully, never patches.
    Spectral(usize),
}

impl Adv {
    fn name(self) -> String {
        match self {
            Adv::Honest => "honest".into(),
            Adv::Corrupt(k) => format!("corrupt_k{k}"),
            Adv::PatchAll(k) => format!("patchall_k{k}"),
            Adv::PatchDown(k, l) => format!("patchdown_k{k}_L{l}"),
            Adv::PatchFinalOnly(k) => format!("patchfinalonly_k{k}"),
            Adv::Spectral(j) => format!("spectral_j{j}"),
        }
    }
}

struct Inst {
    field: String,
    adv: String,
    seed: u64,
    verify_ok: bool,
    audit_fires: bool,
    total_forced: usize,
    total_violated: usize,
    /// probe violations at the FINAL layer only — these are the terminal check restated.
    final_violated: usize,
    terminal_constant: bool,
    merkle_failures: usize,
    fold_failures: usize,
    fold_checks: usize,
    patched_positions: usize,
    first_violation_layer: i64,
    fold_fail_by_layer: Vec<usize>,
    patched_by_layer: Vec<usize>,
}

#[allow(clippy::too_many_lines)]
fn run_one<F: Field>(
    field: &str,
    adv: Adv,
    log_n: u32,
    params: Params,
    seed: u64,
    insts: &mut Vec<Inst>,
) {
    let n = 1usize << log_n;
    let mut patched = 0usize;
    let mut patched_layers = vec![0usize; (log_n - params.log_blowup) as usize + 1];
    let lb = params.log_blowup;
    let proof = match adv {
        Adv::Honest => prove(&honest_codeword::<F>(log_n, seed), params),
        Adv::Corrupt(k) => {
            let mut cw = honest_codeword::<F>(log_n, seed);
            let mut rng = Rng(seed ^ 0x7777);
            for _ in 0..k {
                let i = (rng.next() as usize) % n;
                cw[i] = cw[i].add(F::from_u64(rng.next() % (F::MODULUS - 1) + 1));
            }
            prove(&cw, params)
        }
        Adv::PatchAll(k) | Adv::PatchDown(k, _) | Adv::PatchFinalOnly(k) => {
            let last = (log_n - lb) as usize;
            let (lmin, lmax) = match adv {
                Adv::PatchDown(_, l) => (0usize, l),
                Adv::PatchFinalOnly(_) => (last, last),
                _ => (0usize, usize::MAX),
            };
            let mut cw = honest_codeword::<F>(log_n, seed);
            let mut rng = Rng(seed ^ 0x7777);
            for _ in 0..k {
                let i = (rng.next() as usize) % n;
                cw[i] = cw[i].add(F::from_u64(rng.next() % (F::MODULUS - 1) + 1));
            }
            let mut hrng = Rng(seed ^ 0xE7A5);
            let mut touched = 0usize;
            let by_layer = &mut patched_layers;
            let pf = prove_with_layer_hook(&cw, params, |idx, layer| {
                if idx > lmax || idx < lmin {
                    return;
                }
                let forced = forced_probes(layer.len(), lb);
                let t = zero_forced_probes(layer, &forced, &mut hrng);
                touched += t;
                by_layer[idx] = t;
            });
            patched = touched;
            pf
        }
        Adv::Spectral(j) => prove(&spectral_corrupt::<F>(log_n, seed, j), params),
    };

    let ok = verify(&proof);
    let view = observe(&proof);
    let num_layers = view.layers.len();
    let mut total_forced = 0usize;
    let mut total_violated = 0usize;
    let mut final_violated = 0usize;
    let mut first = -1i64;
    let mut merkle = 0usize;
    let mut fold_f = 0usize;
    let mut fold_c = 0usize;
    let mut fold_by_layer = vec![0usize; num_layers];
    for (li, l) in view.layers.iter().enumerate() {
        let forced = forced_probes(l.m, lb);
        let mut viol = 0usize;
        for &s in &forced {
            let sat = l.syndrome.get(s - 1).map(|c| c.is_zero()).unwrap_or(false);
            if !sat {
                viol += 1;
            }
        }
        if viol > 0 && first < 0 {
            first = li as i64;
        }
        if li + 1 == num_layers {
            final_violated = viol;
        }
        total_forced += forced.len();
        total_violated += viol;
        merkle += l.merkle_failures;
        fold_f += l.fold_failures;
        fold_c += l.fold_checks;
        fold_by_layer[li] = l.fold_failures;
    }
    insts.push(Inst {
        field: field.into(),
        adv: adv.name(),
        seed,
        verify_ok: ok,
        audit_fires: total_violated > 0,
        total_forced,
        total_violated,
        final_violated,
        terminal_constant: view.final_layer_constant,
        merkle_failures: merkle,
        fold_failures: fold_f,
        fold_checks: fold_c,
        patched_positions: patched,
        first_violation_layer: first,
        fold_fail_by_layer: fold_by_layer,
        patched_by_layer: patched_layers,
    });
}

/// PART 1 — the joint constraint system, by rank over `F`.
fn rank_report<F: Field>(field: &str, log_n: u32, params: Params, csv: &mut String) {
    let lb = params.log_blowup;
    let final_len = 1usize << lb;
    let mut m = 1usize << log_n;
    let mut layer = 0usize;
    let (mut sum_p, mut sum_t, mut sum_j) = (0usize, 0usize, 0usize);
    loop {
        let forced = forced_probes(m, lb);
        let omega = F::two_adic_root(m.trailing_zeros());
        // probe rows: P[r][i] = omega^{i * s_r}
        let prob: Vec<Vec<F>> = forced
            .iter()
            .map(|&s| {
                (0..m)
                    .map(|i| omega.pow(((i as u64) * (s as u64)) % (m as u64)))
                    .collect()
            })
            .collect();
        // terminal rows (final layer only): v_i - v_0 = 0 for i = 1..m-1
        let term: Vec<Vec<F>> = if m == final_len {
            (1..m)
                .map(|i| {
                    let mut row = vec![F::zero(); m];
                    row[i] = F::one();
                    row[0] = F::one().neg();
                    row
                })
                .collect()
        } else {
            Vec::new()
        };
        let rp = rank::<F>(prob.clone());
        let rt = rank::<F>(term.clone());
        let mut both = prob.clone();
        both.extend(term.iter().cloned());
        let rj = rank::<F>(both);
        sum_p += rp;
        sum_t += rt;
        sum_j += rj;
        let _ = writeln!(
            csv,
            "{field},{layer},{m},{},{rp},{},{rt},{rj},{}",
            forced.len(),
            term.len(),
            m - rj
        );
        if m <= final_len {
            break;
        }
        m /= 2;
        layer += 1;
    }
    let _ = writeln!(csv, "{field},TOTAL,0,0,{sum_p},0,{sum_t},{sum_j},0");
}

/// PART 2 — the spectral trajectory census, exhaustive over all `n` frequencies.
/// A single frequency `j` of the committed codeword folds to index `j >> r` at layer `r`
/// (mixing with its partner, with a `gamma` factor). It evades a layer's probes iff
/// `j >> r` is not one of that layer's probed frequencies.
fn trajectory_census(log_n: u32, params: Params) -> (usize, usize, usize, usize) {
    let n = 1usize << log_n;
    let lb = params.log_blowup;
    let final_len = 1usize << lb;
    let band = n >> lb;
    let mut evade_all = 0usize; // evades every layer, final layer included
    let mut evade_nonfinal = 0usize; // evades layers 0..last-1 but not necessarily the last
    let mut evade_all_out_of_band = 0usize;
    let mut evade_nonfinal_out_of_band = 0usize;
    for j in 0..n {
        let mut ok_all = true;
        let mut ok_nonfinal = true;
        let mut m = n;
        let mut r = 0usize;
        loop {
            let idx = j >> r;
            let probed: Vec<usize> = forced_probes(m, lb)
                .into_iter()
                .map(|s| probe_freq(m, s))
                .collect();
            let hit = probed.contains(&idx);
            if hit {
                ok_all = false;
                if m > final_len {
                    ok_nonfinal = false;
                }
            }
            if m <= final_len {
                break;
            }
            m /= 2;
            r += 1;
        }
        if ok_all {
            evade_all += 1;
            if j >= band {
                evade_all_out_of_band += 1;
            }
        }
        if ok_nonfinal {
            evade_nonfinal += 1;
            if j >= band {
                evade_nonfinal_out_of_band += 1;
            }
        }
    }
    (
        evade_all,
        evade_all_out_of_band,
        evade_nonfinal,
        evade_nonfinal_out_of_band,
    )
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let out = PathBuf::from(
        args.get(1)
            .cloned()
            .unwrap_or_else(|| "../experiments".to_string()),
    );
    let log_n: u32 = args
        .get(2)
        .and_then(|s| s.parse().ok())
        .unwrap_or(DEFAULT_LOG_N);
    let seeds: u64 = args
        .get(3)
        .and_then(|s| s.parse().ok())
        .unwrap_or(DEFAULT_SEEDS);
    let params = Params::default();
    let n = 1usize << log_n;
    let num_layers = (log_n - params.log_blowup) as usize + 1;

    // ---- PART 1: rank of the joint constraint system ----
    let mut rank_csv = String::from(
        "field,layer,m,probe_rows,probe_rank,terminal_rows,terminal_rank,joint_rank,solution_dim\n",
    );
    rank_report::<BabyBear>("babybear", log_n, params, &mut rank_csv);
    rank_report::<Goldilocks>("goldilocks", log_n, params, &mut rank_csv);
    fs::write(out.join("terminal_adversary_ranks.csv"), &rank_csv).unwrap();

    // ---- PART 2: the spectral trajectory census ----
    let (ea, eaoob, en, enoob) = trajectory_census(log_n, params);
    let mut traj_csv = String::from("statistic,value\n");
    let _ = writeln!(traj_csv, "n,{n}");
    let _ = writeln!(traj_csv, "band,{}", n >> params.log_blowup);
    let _ = writeln!(traj_csv, "frequencies_evading_all_probes,{ea}");
    let _ = writeln!(
        traj_csv,
        "frequencies_evading_all_probes_out_of_band,{eaoob}"
    );
    let _ = writeln!(traj_csv, "frequencies_evading_nonfinal_probes,{en}");
    let _ = writeln!(
        traj_csv,
        "frequencies_evading_nonfinal_probes_out_of_band,{enoob}"
    );
    fs::write(out.join("terminal_adversary_trajectory.csv"), &traj_csv).unwrap();

    // pick a witness frequency for the Spectral adversary: out of band, evading as many
    // NON-FINAL layers as possible. Generated from the census, not chosen by hand.
    let band = n >> params.log_blowup;
    let mut witness = band; // fallback
    'outer: for j in band..n {
        let mut m = n;
        let mut r = 0usize;
        let mut ok = true;
        loop {
            let idx = j >> r;
            let probed: Vec<usize> = forced_probes(m, params.log_blowup)
                .into_iter()
                .map(|s| probe_freq(m, s))
                .collect();
            if probed.contains(&idx) && m > (1usize << params.log_blowup) {
                ok = false;
            }
            if m <= (1usize << params.log_blowup) {
                break;
            }
            m /= 2;
            r += 1;
        }
        if ok {
            witness = j;
            break 'outer;
        }
    }

    // ---- PART 3 + 4: the adversaries ----
    let k = n / 16;
    let mut advs = vec![
        Adv::Honest,
        Adv::Corrupt(k),
        Adv::PatchAll(k),
        Adv::Spectral(witness),
    ];
    advs.push(Adv::PatchFinalOnly(k));
    for l in 0..num_layers {
        advs.push(Adv::PatchDown(k, l));
    }

    let mut insts: Vec<Inst> = Vec::new();
    for adv in &advs {
        for seed in 0..seeds {
            let sd = 0x7E29_11A1_u64 ^ (log_n as u64) ^ (seed << 32);
            run_one::<BabyBear>("babybear", *adv, log_n, params, sd, &mut insts);
            run_one::<Goldilocks>("goldilocks", *adv, log_n, params, sd, &mut insts);
        }
    }

    let mut icsv = String::from(
        "field,adv,seed,verify_ok,audit_fires,total_forced,total_violated,final_violated,terminal_constant,merkle_failures,fold_failures,fold_checks,patched_positions,first_violation_layer,fold_fail_by_layer,patched_by_layer\n",
    );
    for i in &insts {
        let _ = writeln!(
            icsv,
            "{},{},{},{},{},{},{},{},{},{},{},{},{},{},\"{}\",\"{}\"",
            i.field,
            i.adv,
            i.seed,
            i.verify_ok,
            i.audit_fires,
            i.total_forced,
            i.total_violated,
            i.final_violated,
            i.terminal_constant,
            i.merkle_failures,
            i.fold_failures,
            i.fold_checks,
            i.patched_positions,
            i.first_violation_layer,
            i.fold_fail_by_layer
                .iter()
                .map(|x| x.to_string())
                .collect::<Vec<_>>()
                .join(" "),
            i.patched_by_layer
                .iter()
                .map(|x| x.to_string())
                .collect::<Vec<_>>()
                .join(" ")
        );
    }
    fs::write(out.join("terminal_adversary_instances.csv"), &icsv).unwrap();

    println!(
        "terminal-check adversary: log_n={log_n}, seeds={seeds}, {} adversaries, {} instances",
        advs.len(),
        insts.len()
    );
    println!("spectral witness frequency (out of band, evading every NON-final layer): {witness}");
    println!("frequencies evading ALL probes: {ea} (out of band: {eaoob}); evading all NON-final: {en} (out of band: {enoob})");
    println!(
        "wrote terminal_adversary_{{ranks,trajectory,instances}}.csv to {}",
        out.display()
    );
}
