//! The verifier as an **incomplete tomographer**.
//!
//! [`crate::spectrum`] photographs the layers with full access to the prover's state. This
//! module asks the complementary question: *what can the verifier reconstruct about the
//! committed object from the measurements it legitimately makes?*
//!
//! A [`VerifierView`] holds exactly what a verifier sees and nothing else — the Merkle
//! roots, the per-layer Diamantane syndromes, the Fiat–Shamir challenges it re-derives,
//! the `2s` opened values per layer with their authentication outcomes, and the final layer
//! sent in the clear. Everything downstream is computed from that view alone.
//!
//! ## Vocabulary (from `notes/tomography_petz_scan.md`, sourced terms)
//!
//! * **quorum** — an informationally complete measurement set. [`quorum`] reports, per
//!   layer, how far the view is from one: the *quorum deficit*.
//! * **linear inversion** — reconstruction from observed relative frequencies.
//!   [`fold_agreement`] is exactly that for the fold-consistency observable, with an exact
//!   (Clopper–Pearson) confidence interval that is honest about `s = 32`.
//! * **maximum likelihood** — [`fold_agreement`]'s point estimate is the binomial MLE, and
//!   [`evidence`] scores the view under two hypotheses (crystal vs melt).
//! * **fibre** — the set of states the probe cannot distinguish. [`incompleteness`] counts
//!   them: this tomographer prints what it *cannot* determine, not only what it can.
//!
//! Nothing here participates in proving or verifying; `observe` re-runs the verifier's own
//! decision as a cross-check (a unit test pins `observe(...).accepted == verify(...)`).

use diamantane::field::Field;
use diamantane::syndrome;

use crate::fri::{fold_pair, Params, Proof};
use crate::merkle::{verify_path, MerkleTree};
use crate::sha256::Digest;
use crate::transcript::Transcript;

/// One opened position of one layer: the entirety of what a query reveals.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Opened<F: Field> {
    pub position: usize,
    pub value: F,
}

/// Everything the verifier observes about one committed layer.
#[derive(Clone, Debug)]
pub struct LayerObservation<F: Field> {
    /// Layer index in fold order (0 = the committed codeword).
    pub index: usize,
    /// Layer length `m = n >> index`.
    pub m: usize,
    /// The Merkle root, or `None` for the final layer (which the verifier commits itself).
    pub root: Option<Digest>,
    /// The Fiat–Shamir challenge drawn after this layer, `None` for the final layer.
    pub challenge: Option<F>,
    /// The Diamantane syndrome bound into the transcript for this layer: `count` power sums
    /// `S_s = sum_i v_i omega^{i s}`, i.e. `m * c_{-s}` — direct spectral functionals.
    pub syndrome: Vec<F>,
    /// Distinct opened positions with their values, sorted by position.
    pub opened: Vec<Opened<F>>,
    /// True for the final layer: the whole vector is in the clear.
    pub cleartext: bool,
    /// Merkle authentication failures among this layer's openings.
    pub merkle_failures: usize,
    /// Fold-consistency checks of the fold *out of* this layer into the next one.
    pub fold_checks: usize,
    /// Failures among those checks.
    pub fold_failures: usize,
}

/// The verifier's complete measurement record for one proof.
#[derive(Clone, Debug)]
pub struct VerifierView<F: Field> {
    pub n: usize,
    pub params: Params,
    /// Number of folded (committed-by-root) layers; the tower has `num_folds + 1` layers.
    pub num_folds: usize,
    pub layers: Vec<LayerObservation<F>>,
    /// The final layer, sent in the clear — the one completely observed object.
    pub final_layer: Vec<F>,
    /// Whether the final layer is constant (the terminal RS code's membership test).
    pub final_layer_constant: bool,
    /// Whether the proof's shape passed the verifier's structural checks.
    pub structural_ok: bool,
    /// Whether the final layer's bound syndrome matched its recomputation.
    pub syndrome_recheck_ok: bool,
    /// Whether the queried positions matched the re-derived Fiat–Shamir positions.
    pub positions_ok: bool,
    /// The verifier's verdict, reproduced from the view.
    pub accepted: bool,
}

/// Observe a proof exactly as the verifier does, recording the measurement record.
///
/// This replays `crate::fri::verify`'s algorithm — transcript replay, Merkle
/// authentication, fold consistency, terminal constancy — and keeps what was seen. It adds
/// no information the verifier does not have: in particular it never touches the prover's
/// unopened layer values.
pub fn observe<F: Field>(proof: &Proof<F>) -> VerifierView<F> {
    let n = proof.n;
    let final_len = 1usize << proof.params.log_blowup;
    let num_folds = proof.roots.len();

    let structural_ok = n.is_power_of_two()
        && proof.final_layer.len() == final_len
        && n >> num_folds == final_len
        && proof.layer_syndromes.len() == num_folds + 1
        && proof.queries.len() == proof.params.num_queries;

    let mut layers: Vec<LayerObservation<F>> = (0..=num_folds)
        .map(|r| LayerObservation {
            index: r,
            m: n >> r,
            root: proof.roots.get(r).copied(),
            challenge: None,
            syndrome: proof.layer_syndromes.get(r).cloned().unwrap_or_default(),
            opened: Vec::new(),
            cleartext: r == num_folds,
            merkle_failures: 0,
            fold_checks: 0,
            fold_failures: 0,
        })
        .collect();

    if !structural_ok {
        return VerifierView {
            n,
            params: proof.params,
            num_folds,
            layers,
            final_layer: proof.final_layer.clone(),
            final_layer_constant: false,
            structural_ok,
            syndrome_recheck_ok: false,
            positions_ok: false,
            accepted: false,
        };
    }

    // 1. Transcript replay: the challenges and query positions the verifier re-derives.
    let mut transcript = Transcript::new(b"crystalline-v1");
    transcript.absorb(&(n as u64).to_le_bytes());
    let mut challenges: Vec<F> = Vec::with_capacity(num_folds);
    for (r, layer) in layers.iter_mut().enumerate().take(num_folds) {
        transcript.absorb_digest(&proof.roots[r]);
        transcript.absorb_field(&proof.layer_syndromes[r]);
        let gamma: F = transcript.challenge();
        challenges.push(gamma);
        layer.challenge = Some(gamma);
    }
    let final_tree = MerkleTree::commit(&proof.final_layer);
    transcript.absorb_digest(&final_tree.root());
    let syn_len = proof.layer_syndromes[num_folds].len();
    let final_syn = syndrome(&proof.final_layer, syn_len);
    let syndrome_recheck_ok = final_syn == proof.layer_syndromes[num_folds];
    transcript.absorb_field(&final_syn);
    let positions: Vec<usize> = (0..proof.params.num_queries)
        .map(|_| transcript.challenge_index(n))
        .collect();

    // 2. The final layer is observed in full.
    for (i, &v) in proof.final_layer.iter().enumerate() {
        layers[num_folds].opened.push(Opened {
            position: i,
            value: v,
        });
    }
    let final_layer_constant = proof.final_layer.iter().all(|&v| v == proof.final_layer[0]);

    // 3. The query openings, with authentication and fold consistency.
    let mut positions_ok = true;
    let mut raw: Vec<Vec<Opened<F>>> = vec![Vec::new(); num_folds];
    for (q, query) in proof.queries.iter().enumerate() {
        if query.position != positions[q] || query.rounds.len() != num_folds {
            positions_ok = false;
            continue;
        }
        for (r, opening) in query.rounds.iter().enumerate() {
            let m = n >> r;
            let half = m / 2;
            let lo = (query.position % m) % half;
            let hi = lo + half;

            if !verify_path(&proof.roots[r], lo, opening.lo_val, &opening.lo_path) {
                layers[r].merkle_failures += 1;
            }
            if !verify_path(&proof.roots[r], hi, opening.hi_val, &opening.hi_path) {
                layers[r].merkle_failures += 1;
            }
            raw[r].push(Opened {
                position: lo,
                value: opening.lo_val,
            });
            raw[r].push(Opened {
                position: hi,
                value: opening.hi_val,
            });

            let omega = F::two_adic_root(m.trailing_zeros());
            let x = omega.pow(lo as u64);
            let folded = fold_pair(opening.lo_val, opening.hi_val, challenges[r], x);
            let next_val = if r + 1 < num_folds {
                let next = &query.rounds[r + 1];
                let m_next = n >> (r + 1);
                let half_next = m_next / 2;
                if query.position % m_next < half_next {
                    next.lo_val
                } else {
                    next.hi_val
                }
            } else {
                proof.final_layer[query.position % final_len]
            };
            layers[r].fold_checks += 1;
            if folded != next_val {
                layers[r].fold_failures += 1;
            }
        }
    }
    for (r, mut obs) in raw.into_iter().enumerate() {
        obs.sort_by_key(|o| o.position);
        obs.dedup_by_key(|o| o.position);
        layers[r].opened = obs;
    }

    let clean = layers
        .iter()
        .all(|l| l.merkle_failures == 0 && l.fold_failures == 0);
    let accepted =
        structural_ok && syndrome_recheck_ok && positions_ok && final_layer_constant && clean;

    VerifierView {
        n,
        params: proof.params,
        num_folds,
        layers,
        final_layer: proof.final_layer.clone(),
        final_layer_constant,
        structural_ok,
        syndrome_recheck_ok,
        positions_ok,
        accepted,
    }
}

// ---------------------------------------------------------------- (a) quorum deficit

/// Per-layer quorum accounting: how much of the layer the view actually determines.
#[derive(Clone, Copy, Debug)]
pub struct QuorumRow {
    pub layer: usize,
    pub m: usize,
    /// Distinct positions opened (the whole layer, for the cleartext final layer).
    pub opened: usize,
    /// `opened / m` — the measured fraction of the layer.
    pub coverage: f64,
    /// Extra linear functionals the view holds: the layer's bound Diamantane syndrome.
    pub syndrome_functionals: usize,
    /// Independent field coordinates the view pins (capped at `m`).
    pub determined_cells: usize,
    /// `m * log2 p` — the layer's information content as a vector of field elements.
    pub state_bits: f64,
    /// `determined_cells * log2 p`.
    pub determined_bits: f64,
    /// `state_bits - determined_bits`: the quorum deficit, in bits.
    pub deficit_bits: f64,
    /// `deficit_bits / state_bits` in `[0, 1]`; zero exactly when the view is a quorum.
    pub deficit_frac: f64,
    /// True when the view determines the layer outright.
    pub is_quorum: bool,
}

/// The quorum deficit per layer — deliverable (a).
///
/// A layer of length `m` is `m` field coordinates. The view pins one coordinate per opened
/// position, plus `syndrome.len()` linear functionals of the whole layer (the bound power
/// sums, which are genuinely independent measurements — see [`spectral_probe`]). The Merkle
/// root is *binding but not revealing*: as information it is at most 256 bits about a layer
/// worth `m log2 p`, and it is not counted here.
pub fn quorum<F: Field>(view: &VerifierView<F>) -> Vec<QuorumRow> {
    let bits = (F::MODULUS as f64).log2();
    view.layers
        .iter()
        .map(|l| {
            let cells = if l.cleartext {
                l.m
            } else {
                (l.opened.len() + l.syndrome.len()).min(l.m)
            };
            let state_bits = l.m as f64 * bits;
            let determined_bits = cells as f64 * bits;
            QuorumRow {
                layer: l.index,
                m: l.m,
                opened: l.opened.len(),
                coverage: l.opened.len() as f64 / l.m as f64,
                syndrome_functionals: if l.cleartext { 0 } else { l.syndrome.len() },
                determined_cells: cells,
                state_bits,
                determined_bits,
                deficit_bits: state_bits - determined_bits,
                deficit_frac: 1.0 - determined_bits / state_bits,
                is_quorum: cells >= l.m,
            }
        })
        .collect()
}

// ------------------------------------------------- (b) distance / agreement estimator

/// Per-round fold agreement with an exact binomial confidence interval.
#[derive(Clone, Copy, Debug)]
pub struct AgreementRow {
    /// The round `r`: the fold of layer `r` into layer `r + 1`.
    pub round: usize,
    pub m: usize,
    pub checks: usize,
    pub passes: usize,
    /// The linear-inversion / MLE estimate of the agreement rate.
    pub agreement: f64,
    /// Exact (Clopper–Pearson) two-sided interval for the agreement rate.
    pub ci_lo: f64,
    pub ci_hi: f64,
    /// `1 - agreement`: the MLE of the per-round disagreement rate `delta`.
    pub delta_mle: f64,
    /// Exact upper confidence bound on `delta` — what `s` queries actually certify.
    pub delta_ci_hi: f64,
}

/// The verifier's distance estimator — deliverable (b).
///
/// Each query tests the fold relation at one random position of each round, so the passes
/// are `checks` Bernoulli samples of the agreement rate between the committed layer and the
/// fold of the layer above. The point estimate is linear inversion (observed relative
/// frequency); the interval is exact, not asymptotic, because `s = 32` is small.
pub fn fold_agreement<F: Field>(view: &VerifierView<F>, alpha: f64) -> Vec<AgreementRow> {
    view.layers
        .iter()
        .filter(|l| l.fold_checks > 0)
        .map(|l| {
            let passes = l.fold_checks - l.fold_failures;
            let (lo, hi) = clopper_pearson(passes, l.fold_checks, alpha);
            AgreementRow {
                round: l.index,
                m: l.m,
                checks: l.fold_checks,
                passes,
                agreement: passes as f64 / l.fold_checks as f64,
                ci_lo: lo,
                ci_hi: hi,
                delta_mle: l.fold_failures as f64 / l.fold_checks as f64,
                delta_ci_hi: 1.0 - lo,
            }
        })
        .collect()
}

/// Tower-wide agreement, pooling every round's checks.
pub fn pooled_agreement<F: Field>(view: &VerifierView<F>, alpha: f64) -> AgreementRow {
    let checks: usize = view.layers.iter().map(|l| l.fold_checks).sum();
    let failures: usize = view.layers.iter().map(|l| l.fold_failures).sum();
    let passes = checks - failures;
    let (lo, hi) = clopper_pearson(passes, checks, alpha);
    AgreementRow {
        round: usize::MAX,
        m: view.n,
        checks,
        passes,
        agreement: if checks == 0 {
            f64::NAN
        } else {
            passes as f64 / checks as f64
        },
        ci_lo: lo,
        ci_hi: hi,
        delta_mle: if checks == 0 {
            f64::NAN
        } else {
            failures as f64 / checks as f64
        },
        delta_ci_hi: 1.0 - lo,
    }
}

// --------------------------------------------------------- (c) spectral probe + evidence

/// What the bound per-layer syndrome reveals spectrally.
#[derive(Clone, Copy, Debug)]
pub struct SpectralRow {
    pub layer: usize,
    pub m: usize,
    /// Number of power sums bound for this layer.
    pub probes: usize,
    /// How many of them a band-limited (rate `2^-log_blowup`) layer forces to vanish.
    pub forced_zero: usize,
    /// How many actually vanish in the view.
    pub observed_zero: usize,
    /// Whether the observation matches the band-limit prediction.
    pub consistent: bool,
}

/// The one genuinely spectral observable in the view — deliverable (c), first half.
///
/// `syndrome[s-1] = sum_i v_i omega^{i s} = m * c_{(-s) mod m}`: the bound Diamantane
/// syndrome *is* a direct readout of `probes` spectral coefficients at the top of the
/// frequency axis. A band-limited layer (coefficients supported on `r < m/8`) forces
/// `c_{(m - s) mod m} = 0` for every `s` with `(m - s) mod m >= m/8`, so those entries must
/// vanish exactly. This is measured from the view, not assumed.
///
/// Note the scope: `crate::fri::verify` binds these syndromes into the transcript but does
/// not test them for vanishing. This function reports what the view *contains*; it is not a
/// proposal about the protocol.
pub fn spectral_probe<F: Field>(view: &VerifierView<F>) -> Vec<SpectralRow> {
    let band = 1usize << view.params.log_blowup;
    view.layers
        .iter()
        .map(|l| {
            let probes = l.syndrome.len();
            let mut forced = 0usize;
            let mut zero = 0usize;
            for (idx, c) in l.syndrome.iter().enumerate() {
                let s = idx + 1;
                let freq = (l.m + l.m - s % l.m) % l.m; // (-s) mod m
                if freq >= l.m / band {
                    forced += 1;
                    if c.is_zero() {
                        zero += 1;
                    }
                } else if c.is_zero() {
                    zero += 1;
                }
            }
            let observed_forced_zero = l
                .syndrome
                .iter()
                .enumerate()
                .filter(|(idx, c)| {
                    let s = idx + 1;
                    let freq = (l.m + l.m - s % l.m) % l.m;
                    freq >= l.m / band && c.is_zero()
                })
                .count();
            SpectralRow {
                layer: l.index,
                m: l.m,
                probes,
                forced_zero: forced,
                observed_zero: zero,
                consistent: observed_forced_zero == forced,
            }
        })
        .collect()
}

/// Log-likelihood-ratio evidence, in bits, for *crystal* over *melt*.
#[derive(Clone, Copy, Debug)]
pub struct Evidence {
    /// Fold-consistency channel; `None` means a failure was observed, which has probability
    /// zero under the crystal hypothesis (decisive evidence for melt).
    pub fold_bits: Option<f64>,
    /// Terminal-constancy channel (the completely observed final layer).
    pub terminal_bits: Option<f64>,
    /// Spectral channel: the forced-zero syndrome entries.
    pub spectral_bits: Option<f64>,
    /// Sum of the three, `None` if any channel is decisive against.
    pub total_bits: Option<f64>,
    /// Which channels were decisive against the crystal hypothesis.
    pub decisive_against: [bool; 3],
}

/// The crystal-vs-melt likelihood ratio — deliverable (c), second half.
///
/// Under **H_crystal** (the committed object is a faithful fold tower of a band-limited
/// codeword) each of the view's constraints holds with probability 1. Under **H_melt** (the
/// committed values are uniform in `F_p`) each holds with probability `1/p`. Each satisfied
/// constraint is therefore `log2 p` bits of evidence for crystal, and any violated
/// constraint is decisive against it.
///
/// The three channels are exactly the three kinds of constraint the view contains:
/// `fold` (one per query per round), `terminal` (`final_len - 1` equalities in the
/// clear-text layer), and `spectral` (the forced-zero syndrome entries).
pub fn evidence<F: Field>(view: &VerifierView<F>) -> Evidence {
    let bits = (F::MODULUS as f64).log2();

    let checks: usize = view.layers.iter().map(|l| l.fold_checks).sum();
    let failures: usize = view.layers.iter().map(|l| l.fold_failures).sum();
    let fold_bits = if failures == 0 {
        Some(checks as f64 * bits)
    } else {
        None
    };

    let terminal_bits = if view.final_layer_constant {
        Some((view.final_layer.len().saturating_sub(1)) as f64 * bits)
    } else {
        None
    };

    let spec = spectral_probe(view);
    let forced: usize = spec.iter().map(|r| r.forced_zero).sum();
    let spectral_bits = if spec.iter().all(|r| r.consistent) {
        Some(forced as f64 * bits)
    } else {
        None
    };

    let total_bits = match (fold_bits, terminal_bits, spectral_bits) {
        (Some(a), Some(b), Some(c)) => Some(a + b + c),
        _ => None,
    };
    Evidence {
        fold_bits,
        terminal_bits,
        spectral_bits,
        total_bits,
        decisive_against: [
            fold_bits.is_none(),
            terminal_bits.is_none(),
            spectral_bits.is_none(),
        ],
    }
}

// ------------------------------------------------------------- (d) stated incompleteness

/// What the view provably cannot determine, per layer.
#[derive(Clone, Copy, Debug)]
pub struct IncompletenessRow {
    pub layer: usize,
    pub m: usize,
    /// Positions never opened.
    pub unobserved: usize,
    /// Free field coordinates after counting the syndrome functionals: `max(0, m - opened -
    /// probes)`. Each carries `log2 p` bits the view does not fix.
    pub free_cells: usize,
    pub free_bits: f64,
    /// Fold pairs `(x, -x)` of this layer with neither element opened. The next layer pins
    /// at most one linear combination of such a pair, so a whole `p`-element **fibre** of
    /// states is consistent with the view.
    pub fibre_degenerate_pairs: usize,
}

/// The tomographer's statement of its own incompleteness — deliverable (d).
pub fn incompleteness<F: Field>(view: &VerifierView<F>) -> Vec<IncompletenessRow> {
    let bits = (F::MODULUS as f64).log2();
    view.layers
        .iter()
        .map(|l| {
            if l.cleartext {
                return IncompletenessRow {
                    layer: l.index,
                    m: l.m,
                    unobserved: 0,
                    free_cells: 0,
                    free_bits: 0.0,
                    fibre_degenerate_pairs: 0,
                };
            }
            let half = l.m / 2;
            let opened_lo: Vec<usize> = l
                .opened
                .iter()
                .map(|o| o.position % half)
                .collect::<std::collections::BTreeSet<_>>()
                .into_iter()
                .collect();
            let free_cells = l.m.saturating_sub(l.opened.len() + l.syndrome.len());
            IncompletenessRow {
                layer: l.index,
                m: l.m,
                unobserved: l.m - l.opened.len(),
                free_cells,
                free_bits: free_cells as f64 * bits,
                fibre_degenerate_pairs: half - opened_lo.len(),
            }
        })
        .collect()
}

// ------------------------------------------------------------------------ statistics

/// Natural log of the gamma function (Lanczos, `g = 7`, 9 coefficients).
fn ln_gamma(x: f64) -> f64 {
    const C: [f64; 9] = [
        0.999_999_999_999_809_9,
        676.520_368_121_885_1,
        -1_259.139_216_722_402_8,
        771.323_428_777_653_1,
        -176.615_029_162_140_6,
        12.507_343_278_686_905,
        -0.138_571_095_265_720_12,
        9.984_369_578_019_572e-6,
        1.505_632_735_149_311_6e-7,
    ];
    if x < 0.5 {
        // reflection: Gamma(x) Gamma(1-x) = pi / sin(pi x)
        (std::f64::consts::PI / (std::f64::consts::PI * x).sin()).ln() - ln_gamma(1.0 - x)
    } else {
        let x = x - 1.0;
        let mut a = C[0];
        let t = x + 7.5;
        for (i, c) in C.iter().enumerate().skip(1) {
            a += c / (x + i as f64);
        }
        0.5 * (2.0 * std::f64::consts::PI).ln() + (x + 0.5) * t.ln() - t + a.ln()
    }
}

/// Continued fraction for the incomplete beta function (modified Lentz).
fn beta_cf(x: f64, a: f64, b: f64) -> f64 {
    const TINY: f64 = 1e-300;
    let qab = a + b;
    let qap = a + 1.0;
    let qam = a - 1.0;
    let mut c = 1.0;
    let mut d = 1.0 - qab * x / qap;
    if d.abs() < TINY {
        d = TINY;
    }
    d = 1.0 / d;
    let mut h = d;
    for m in 1..300 {
        let m = m as f64;
        let m2 = 2.0 * m;
        let aa = m * (b - m) * x / ((qam + m2) * (a + m2));
        d = 1.0 + aa * d;
        if d.abs() < TINY {
            d = TINY;
        }
        c = 1.0 + aa / c;
        if c.abs() < TINY {
            c = TINY;
        }
        d = 1.0 / d;
        h *= d * c;
        let aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2));
        d = 1.0 + aa * d;
        if d.abs() < TINY {
            d = TINY;
        }
        c = 1.0 + aa / c;
        if c.abs() < TINY {
            c = TINY;
        }
        d = 1.0 / d;
        let del = d * c;
        h *= del;
        if (del - 1.0).abs() < 1e-15 {
            break;
        }
    }
    h
}

/// The regularized incomplete beta function `I_x(a, b)`.
pub fn incomplete_beta(x: f64, a: f64, b: f64) -> f64 {
    if x <= 0.0 {
        return 0.0;
    }
    if x >= 1.0 {
        return 1.0;
    }
    let front =
        (ln_gamma(a + b) - ln_gamma(a) - ln_gamma(b) + a * x.ln() + b * (1.0 - x).ln()).exp();
    if x < (a + 1.0) / (a + b + 2.0) {
        front * beta_cf(x, a, b) / a
    } else {
        1.0 - front * beta_cf(1.0 - x, b, a) / b
    }
}

/// Inverse of [`incomplete_beta`] in `x`, by bisection (monotone in `x`).
fn incomplete_beta_inv(p: f64, a: f64, b: f64) -> f64 {
    let (mut lo, mut hi) = (0.0f64, 1.0f64);
    for _ in 0..200 {
        let mid = 0.5 * (lo + hi);
        if incomplete_beta(mid, a, b) < p {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    0.5 * (lo + hi)
}

/// The exact **Clopper–Pearson** two-sided interval for a binomial proportion: `k`
/// successes in `n` trials at confidence `1 - alpha`.
///
/// Exact rather than normal-approximate, because the verifier's sample is `s = 32` and a
/// Wald interval would be dishonest there. Returns `(0, 1)` for `n == 0`.
pub fn clopper_pearson(k: usize, n: usize, alpha: f64) -> (f64, f64) {
    if n == 0 {
        return (0.0, 1.0);
    }
    let (kf, nf) = (k as f64, n as f64);
    let lo = if k == 0 {
        0.0
    } else {
        incomplete_beta_inv(alpha / 2.0, kf, nf - kf + 1.0)
    };
    let hi = if k == n {
        1.0
    } else {
        incomplete_beta_inv(1.0 - alpha / 2.0, kf + 1.0, nf - kf)
    };
    (lo, hi)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::fri::{prove, prove_with_layer_hook, verify, DEFAULT_LOG_BLOWUP};
    use diamantane::field::{BabyBear, Goldilocks};
    use diamantane::ntt;

    struct Rng(u64);
    impl Rng {
        fn next(&mut self) -> u64 {
            self.0 ^= self.0 << 13;
            self.0 ^= self.0 >> 7;
            self.0 ^= self.0 << 17;
            self.0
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

    /// The hooked prover with a no-op hook is the honest prover, bit for bit.
    #[test]
    fn hooked_prover_with_noop_equals_prove() {
        let cw = honest_codeword::<BabyBear>(10, 3);
        let a = prove(&cw, Params::default());
        let b = prove_with_layer_hook(&cw, Params::default(), |_, _| {});
        assert_eq!(a.roots, b.roots);
        assert_eq!(a.final_layer, b.final_layer);
        assert_eq!(a.layer_syndromes, b.layer_syndromes);
        assert_eq!(a.queries.len(), b.queries.len());
        for (qa, qb) in a.queries.iter().zip(b.queries.iter()) {
            assert_eq!(qa.position, qb.position);
            for (ra, rb) in qa.rounds.iter().zip(qb.rounds.iter()) {
                assert_eq!((ra.lo_val, ra.hi_val), (rb.lo_val, rb.hi_val));
                assert_eq!(ra.lo_path, rb.lo_path);
            }
        }
    }

    /// The view reproduces the verifier's verdict on every scenario, including tampered
    /// proofs — it observes exactly what the verifier observes.
    #[test]
    fn view_reproduces_the_verdict() {
        let params = Params::default();
        let cw = honest_codeword::<Goldilocks>(10, 42);
        let honest = prove(&cw, params);
        assert!(observe(&honest).accepted && verify(&honest));

        let n = 1usize << 10;
        let mut bad = cw.clone();
        let mut rng = Rng(9);
        for _ in 0..(n / 16) {
            let i = (rng.next() as usize) % n;
            bad[i] = bad[i].add(Goldilocks::from_u64(rng.next() | 1));
        }
        let corrupt = prove(&bad, params);
        assert_eq!(observe(&corrupt).accepted, verify(&corrupt));
        assert!(!observe(&corrupt).accepted);

        // a prover that commits one vector while folding another
        let spliced = prove_with_layer_hook(&cw, params, |idx, layer| {
            if idx == 3 {
                let quarter = layer.len() / 4;
                for v in layer.iter_mut().take(quarter) {
                    *v = v.add(Goldilocks::one());
                }
            }
        });
        assert_eq!(observe(&spliced).accepted, verify(&spliced));

        let mut tampered = prove(&cw, params);
        tampered.queries[0].rounds[0].lo_path[0][0] ^= 0xff;
        assert_eq!(observe(&tampered).accepted, verify(&tampered));
        let mut tampered2 = prove(&cw, params);
        tampered2.queries[0].rounds[0].lo_val = tampered2.queries[0].rounds[0].lo_val.add(Goldilocks::one());
        assert_eq!(observe(&tampered2).accepted, verify(&tampered2));
    }

    /// Quorum grows down the tower and is reached exactly at the final layer.
    #[test]
    fn quorum_completes_at_the_tower_bottom() {
        let cw = honest_codeword::<BabyBear>(12, 7);
        let view = observe(&prove(&cw, Params::default()));
        let rows = quorum(&view);
        assert_eq!(rows.len(), view.num_folds + 1);
        for w in rows.windows(2) {
            assert!(
                w[1].coverage >= w[0].coverage,
                "coverage must not shrink down the tower"
            );
        }
        assert!(!rows[0].is_quorum, "layer 0 cannot be a quorum at s = 32");
        assert!(rows[0].deficit_bits > 0.0);
        let last = rows.last().unwrap();
        assert!(last.is_quorum && last.deficit_bits == 0.0 && last.coverage == 1.0);
    }

    /// The syndrome bound per layer really is a spectral readout: for a band-limited layer
    /// the forced entries vanish exactly, and corruption lights them up.
    #[test]
    fn syndrome_is_a_spectral_probe() {
        let params = Params::default();
        let cw = honest_codeword::<BabyBear>(10, 5);
        let good = spectral_probe(&observe(&prove(&cw, params)));
        assert!(good.iter().all(|r| r.consistent), "honest layers must vanish where the band forces it");
        assert!(good[0].forced_zero == good[0].probes);

        let n = 1usize << 10;
        let mut bad = cw;
        let mut rng = Rng(11);
        for _ in 0..(n / 16) {
            let i = (rng.next() as usize) % n;
            bad[i] = bad[i].add(BabyBear::from_u64(rng.next() | 1));
        }
        let melted = spectral_probe(&observe(&prove(&bad, params)));
        assert!(
            melted.iter().any(|r| !r.consistent),
            "a corrupted tower must break the forced-zero pattern"
        );
    }

    /// Fold agreement detects a spliced layer at roughly the spliced rate, and the exact
    /// interval covers the truth.
    #[test]
    fn fold_agreement_sees_a_spliced_layer() {
        let params = Params::default();
        let cw = honest_codeword::<BabyBear>(12, 13);
        let honest = observe(&prove(&cw, params));
        let rows = fold_agreement(&honest, 0.05);
        assert!(rows.iter().all(|r| r.agreement == 1.0 && r.ci_hi == 1.0));
        // 32 all-pass samples cannot certify better than ~89% agreement
        assert!(rows[0].ci_lo > 0.85 && rows[0].ci_lo < 0.95);

        let spliced = prove_with_layer_hook(&cw, params, |idx, layer| {
            if idx == 4 {
                let half = layer.len() / 2;
                for v in layer.iter_mut().take(half) {
                    *v = v.add(BabyBear::one());
                }
            }
        });
        let view = observe(&spliced);
        assert!(!view.accepted);
        let rows = fold_agreement(&view, 0.05);
        let total_failures: usize = rows.iter().map(|r| r.checks - r.passes).sum();
        assert!(total_failures > 0, "a spliced layer must show up in the fold channel");
        assert!(rows[3].delta_mle > 0.0, "round 3 folds into the spliced layer 4");
    }

    /// The evidence is decisive for the honest proof and against the corrupted one.
    #[test]
    fn evidence_separates_crystal_from_melt() {
        let params = Params::default();
        let cw = honest_codeword::<BabyBear>(10, 17);
        let e = evidence(&observe(&prove(&cw, params)));
        assert!(e.total_bits.unwrap() > 1000.0);
        assert_eq!(e.decisive_against, [false, false, false]);

        let n = 1usize << 10;
        let mut bad = cw;
        let mut rng = Rng(23);
        for _ in 0..(n / 16) {
            let i = (rng.next() as usize) % n;
            bad[i] = bad[i].add(BabyBear::from_u64(rng.next() | 1));
        }
        let e = evidence(&observe(&prove(&bad, params)));
        assert!(e.total_bits.is_none());
        assert!(e.decisive_against[1] || e.decisive_against[2]);
        // the fold channel alone cannot see it: a faithful prover folds a bad word honestly
        assert!(e.fold_bits.is_some(), "faithful folding of a bad word is still consistent");
    }

    /// The tomographer states its own blind spot.
    #[test]
    fn incompleteness_is_reported() {
        let cw = honest_codeword::<BabyBear>(12, 29);
        let view = observe(&prove(&cw, Params::default()));
        let rows = incompleteness(&view);
        assert!(rows[0].unobserved > 0 && rows[0].free_bits > 0.0);
        assert!(rows[0].fibre_degenerate_pairs > 0);
        assert_eq!(rows.last().unwrap().unobserved, 0);
        assert_eq!(rows.last().unwrap().fibre_degenerate_pairs, 0);
    }

    /// Clopper–Pearson against closed-form and published values.
    #[test]
    fn clopper_pearson_matches_known_values() {
        // k = 0: upper = 1 - (alpha/2)^(1/n); k = n: lower = (alpha/2)^(1/n)
        let (lo, hi) = clopper_pearson(0, 10, 0.05);
        assert!(lo == 0.0 && (hi - (1.0 - 0.025f64.powf(0.1))).abs() < 1e-9);
        let (lo, hi) = clopper_pearson(10, 10, 0.05);
        assert!(hi == 1.0 && (lo - 0.025f64.powf(0.1)).abs() < 1e-9);
        // the textbook 5/10 interval
        let (lo, hi) = clopper_pearson(5, 10, 0.05);
        assert!((lo - 0.187086).abs() < 1e-5, "lo = {lo}");
        assert!((hi - 0.812914).abs() < 1e-5, "hi = {hi}");
        // 32 out of 32 — the verifier's actual sample size
        let (lo, hi) = clopper_pearson(32, 32, 0.05);
        assert!(hi == 1.0 && (lo - 0.025f64.powf(1.0 / 32.0)).abs() < 1e-9);
        assert!((lo - 0.8917).abs() < 1e-3, "lo = {lo}");
        // monotone in k
        let a = clopper_pearson(16, 32, 0.05);
        assert!(a.0 < 0.5 && a.1 > 0.5);
    }

    #[test]
    fn incomplete_beta_is_a_cdf() {
        assert_eq!(incomplete_beta(0.0, 2.0, 3.0), 0.0);
        assert_eq!(incomplete_beta(1.0, 2.0, 3.0), 1.0);
        // I_x(1,1) = x
        for x in [0.1f64, 0.3, 0.75] {
            assert!((incomplete_beta(x, 1.0, 1.0) - x).abs() < 1e-12);
        }
        // symmetry I_x(a,b) = 1 - I_{1-x}(b,a)
        let v = incomplete_beta(0.4, 3.0, 7.0);
        assert!((v - (1.0 - incomplete_beta(0.6, 7.0, 3.0))).abs() < 1e-12);
    }
}
