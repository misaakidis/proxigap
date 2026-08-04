//! THE SYNDROME-PROBE AUDIT — what is the free spectral data in the transcript worth?
//!
//! Crystalline binds a Diamantane syndrome per layer into the Fiat–Shamir transcript, and
//! `fri::verify` absorbs all of them but tests only the FINAL layer's. `tomography::
//! spectral_probe` established what those numbers are: `syndrome[s-1] = sum_i v_i
//! omega^{i s} = m * c_{(-s) mod m}`, i.e. exact spectral coefficients at the top of the
//! frequency axis, which a band-limited layer forces to vanish. This binary audits them.
//!
//! It answers the question the tomographer note posed and did not run: *how much does a
//! verifier that TESTS the forced-zero syndromes gain, and at what cost?* Three parts:
//!
//! 1. ENUMERATE the forced-zero probe set per layer, from the parameters alone.
//! 2. QUANTIFY detection: over many independent seeds, the per-probe violation rate and
//!    the instance detection rate for each corruption type, against the honest control,
//!    and alongside what `verify` itself decides on the same instances.
//! 3. ADAPT: an adversary that KNOWS about the test patches each committed layer on
//!    `forced` positions to zero its forced probes. This costs it `forced` linear
//!    conditions out of `m` degrees of freedom, and it is run rather than argued.
//!
//! Measurement only. Nothing here participates in proving or verifying, and nothing here
//! is a soundness claim: the adversaries are constructed, the rates are rates against
//! those constructions, and part 3 exists precisely so the reading stays honest.
//!
//! ```text
//! cargo run --release -p crystalline --bin syndrome_audit          # -> ../experiments
//! cargo run --release -p crystalline --bin syndrome_audit -- DIR 16 32
//! ```

use std::fmt::Write as _;
use std::fs;
use std::path::PathBuf;

use crystalline::tomography::{observe, spectral_probe};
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

#[derive(Clone, Copy, PartialEq, Debug)]
enum Adv {
    /// A genuine rate-1/8 codeword, folded faithfully.
    Honest,
    /// A codeword corrupted at `k` positions, still folded faithfully.
    Corrupt(usize),
    /// Faithful prover except layer `l`, which commits a vector differing from the folded
    /// one at `k` positions.
    Splice(usize, usize),
    /// `Corrupt(k)`, plus: at EVERY layer the committed vector is patched on the forced
    /// positions so that every forced-zero probe vanishes. The adversary that knows.
    Evade(usize),
}

impl Adv {
    fn name(self) -> String {
        match self {
            Adv::Honest => "honest".into(),
            Adv::Corrupt(k) => format!("corrupt_k{k}"),
            Adv::Splice(l, k) => format!("splice_L{l}_k{k}"),
            Adv::Evade(k) => format!("evade_k{k}"),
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

/// The forced-zero probe set for a layer of length `m`: those `s` in `1..=SYN_LEN` whose
/// frequency `(-s) mod m` lies outside the band `[0, m/2^log_blowup)`. Generated from the
/// parameters alone — no access to any layer.
fn forced_probes(m: usize, log_blowup: u32) -> Vec<usize> {
    let band = 1usize << log_blowup;
    (1..=SYN_LEN)
        .filter(|&s| {
            let freq = (m + m - s % m) % m;
            freq >= m / band
        })
        .collect()
}

/// Solve `A x = b` over `F` by Gaussian elimination; `None` if singular.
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

/// Patch `layer` on `forced.len()` positions so that every forced probe vanishes.
/// Returns the number of positions touched, or 0 if no invertible position set was found.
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
        // current forced syndrome entries
        let syn = syndrome(layer, SYN_LEN);
        let b: Vec<F> = forced.iter().map(|&s| syn[s - 1].neg()).collect();
        // A[row][col] = omega^{pos[col] * s_row}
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

struct Row {
    field: String,
    adv: String,
    seed: u64,
    layer: usize,
    m: usize,
    probes: usize,
    forced: usize,
    satisfied: usize,
    violated: usize,
}

struct Inst {
    field: String,
    adv: String,
    seed: u64,
    verify_ok: bool,
    audit_fires: bool,
    first_violation_layer: i64,
    total_forced: usize,
    total_violated: usize,
    patched_positions: usize,
}

#[allow(clippy::type_complexity)]
fn run_one<F: Field>(
    field: &str,
    adv: Adv,
    log_n: u32,
    params: Params,
    seed: u64,
    rows: &mut Vec<Row>,
    insts: &mut Vec<Inst>,
) {
    let n = 1usize << log_n;
    let mut patched = 0usize;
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
        Adv::Splice(lay, k) => {
            let cw = honest_codeword::<F>(log_n, seed);
            let mut rng = Rng(seed ^ 0xBEEF);
            prove_with_layer_hook(&cw, params, move |idx, layer| {
                if idx != lay {
                    return;
                }
                let m = layer.len();
                let target = k.min(m);
                let mut done = 0;
                let mut chosen = vec![false; m];
                while done < target {
                    let i = (rng.next() as usize) % m;
                    if !chosen[i] {
                        chosen[i] = true;
                        layer[i] = layer[i].add(F::one());
                        done += 1;
                    }
                }
            })
        }
        Adv::Evade(k) => {
            let mut cw = honest_codeword::<F>(log_n, seed);
            let mut rng = Rng(seed ^ 0x7777);
            for _ in 0..k {
                let i = (rng.next() as usize) % n;
                cw[i] = cw[i].add(F::from_u64(rng.next() % (F::MODULUS - 1) + 1));
            }
            let mut hrng = Rng(seed ^ 0xE7A5);
            let lb = params.log_blowup;
            let mut touched = 0usize;
            let pf = prove_with_layer_hook(&cw, params, |_idx, layer| {
                let forced = forced_probes(layer.len(), lb);
                touched += zero_forced_probes(layer, &forced, &mut hrng);
            });
            patched = touched;
            pf
        }
    };
    let ok = verify(&proof);
    let view = observe(&proof);
    let sp = spectral_probe(&view);
    let mut total_forced = 0usize;
    let mut total_violated = 0usize;
    let mut first = -1i64;
    for r in &sp {
        // spectral_probe reports consistency; the split is recomputed explicitly here so
        // the audit does not depend on that struct's bookkeeping.
        let l = &view.layers[r.layer];
        let forced = forced_probes(l.m, params.log_blowup);
        let mut sat = 0usize;
        for &s in &forced {
            if l.syndrome.get(s - 1).map(|c| c.is_zero()).unwrap_or(false) {
                sat += 1;
            }
        }
        let viol = forced.len() - sat;
        if viol > 0 && first < 0 {
            first = r.layer as i64;
        }
        total_forced += forced.len();
        total_violated += viol;
        rows.push(Row {
            field: field.into(),
            adv: adv.name(),
            seed,
            layer: r.layer,
            m: l.m,
            probes: l.syndrome.len(),
            forced: forced.len(),
            satisfied: sat,
            violated: viol,
        });
    }
    insts.push(Inst {
        field: field.into(),
        adv: adv.name(),
        seed,
        verify_ok: ok,
        audit_fires: total_violated > 0,
        first_violation_layer: first,
        total_forced,
        total_violated,
        patched_positions: patched,
    });
}

fn advs(log_n: u32) -> Vec<Adv> {
    let n = 1usize << log_n;
    vec![
        Adv::Honest,
        Adv::Corrupt(1),
        Adv::Corrupt(2),
        Adv::Corrupt(8),
        Adv::Corrupt(n / 256),
        Adv::Corrupt(n / 16),
        Adv::Splice(0, 1),
        Adv::Splice(3, 1),
        Adv::Splice(6, 1),
        Adv::Splice(6, 16),
        Adv::Splice(9, 1),
        Adv::Evade(n / 16),
    ]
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

    let mut rows: Vec<Row> = Vec::new();
    let mut insts: Vec<Inst> = Vec::new();
    for adv in advs(log_n) {
        for seed in 0..seeds {
            let sd = 0x051D_51D5u64 ^ (log_n as u64) ^ (seed << 32);
            run_one::<BabyBear>("babybear", adv, log_n, params, sd, &mut rows, &mut insts);
            run_one::<Goldilocks>("goldilocks", adv, log_n, params, sd, &mut rows, &mut insts);
        }
    }

    // ---- the forced-probe enumeration, generated from parameters alone ----
    let mut enum_csv = String::from("m,layer,probes,forced,forced_s_list\n");
    let mut m = 1usize << log_n;
    let mut layer = 0usize;
    let mut total_forced_expected = 0usize;
    let final_m = 1usize << params.log_blowup;
    loop {
        let f = forced_probes(m, params.log_blowup);
        total_forced_expected += f.len();
        let list: Vec<String> = f.iter().map(|s| s.to_string()).collect();
        let _ = writeln!(
            enum_csv,
            "{m},{layer},{SYN_LEN},{},\"{}\"",
            f.len(),
            list.join(" ")
        );
        if m <= final_m {
            break;
        }
        m /= 2;
        layer += 1;
    }
    fs::write(out.join("syndrome_audit_enumeration.csv"), &enum_csv).unwrap();

    let mut csv = String::from("field,adv,seed,layer,m,probes,forced,satisfied,violated\n");
    for r in &rows {
        let _ = writeln!(
            csv,
            "{},{},{},{},{},{},{},{},{}",
            r.field, r.adv, r.seed, r.layer, r.m, r.probes, r.forced, r.satisfied, r.violated
        );
    }
    fs::write(out.join("syndrome_audit_layers.csv"), &csv).unwrap();

    let mut icsv = String::from(
        "field,adv,seed,verify_ok,audit_fires,first_violation_layer,total_forced,total_violated,patched_positions\n",
    );
    for i in &insts {
        let _ = writeln!(
            icsv,
            "{},{},{},{},{},{},{},{},{}",
            i.field,
            i.adv,
            i.seed,
            i.verify_ok,
            i.audit_fires,
            i.first_violation_layer,
            i.total_forced,
            i.total_violated,
            i.patched_positions
        );
    }
    fs::write(out.join("syndrome_audit_instances.csv"), &icsv).unwrap();

    println!(
        "syndrome audit: log_n={log_n}, seeds={seeds}, {} adversaries, {} instances, {} layer rows",
        advs(log_n).len(),
        insts.len(),
        rows.len()
    );
    println!("forced-zero probes per tower, generated from parameters alone: {total_forced_expected}");
    println!("wrote syndrome_audit_{{enumeration,layers,instances}}.csv to {}", out.display());
}
