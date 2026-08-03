//! Crystalline — a FRI-style low-degree prover/verifier (§9.2).
//!
//! *Crystalline is Diamantane iterated along the canonical renormalization flow, together
//! with challenges and commitment.* Concretely: commit to a codeword on `mu_n`, then
//! **fold** `mu_n -> mu_{n/2} -> ...` by repeated **decimation steps**, each producing a
//! committed **layer**. Verifier challenges are drawn by Fiat–Shamir from the transcript
//! (Merkle roots + a Diamantane syndrome emitted per layer). A query phase opens
//! authentication paths and checks fold consistency across the tower.
//!
//! ## Vocabulary (canon, Amendment 6)
//! * **fold** — the even/odd map `f(x) = f_e(x^2) + x f_o(x^2)`.
//! * **decimation step** — one application of the fold `mu_m -> mu_{m/2}`.
//! * **layer** — the committed object at each level of the tower.
//! * **round** — one interactive challenge/commit step (a decimation step plus its
//!   Fiat–Shamir challenge).

use diamantane::field::Field;
use diamantane::syndrome;

use crate::merkle::{verify_path, MerkleTree};
use crate::sha256::Digest;
use crate::transcript::Transcript;

/// Default log2 of the Reed–Solomon inverse rate (rate `1/8`): an honest codeword on
/// `mu_n` is the evaluation of a polynomial of degree `< n / 8`.
pub const DEFAULT_LOG_BLOWUP: u32 = 3;

/// Number of Diamantane syndrome power sums emitted per layer into the transcript.
const LAYER_SYNDROME_LEN: usize = 8;

/// Setup-time errors from the field "defect inspection" (see [`inspect_prime`]).
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum SetupError {
    /// The chosen base prime is on the known exceptional list — a prime where the
    /// generic (self-averaging) behavior fails, flagged by the resultant discriminator of
    /// `notes/deployed_field_design_and_ledger.md` §3.4. The full resultant screen is not
    /// implemented here; this is the lightweight table lookup that documents the
    /// principle.
    ExceptionalPrime(u64),
}

impl core::fmt::Display for SetupError {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            SetupError::ExceptionalPrime(p) => {
                write!(f, "field defect: {p} is a known exceptional prime")
            }
        }
    }
}

impl std::error::Error for SetupError {}

/// The known exceptional primes (arithmetic-accident collisions at `p ~ n^2` scale;
/// `notes/deployed_field_design_and_ledger.md` §3.4, `blockfree_census_B4.md`). Deployed
/// FFT primes are orders of magnitude above these — the check is a documented principle,
/// the cryptographic analogue of quality inspection at setup, not a live constraint for
/// Goldilocks or BabyBear.
pub const EXCEPTIONAL_PRIMES: [u64; 5] = [1217, 1249, 2113, 2273, 2657];

/// Defect inspection on a raw prime: reject the known exceptional list.
///
/// The paper's full screen evaluates the resultant discriminator `Res(Phi_n, f_D)`; here
/// we only do the table lookup, which suffices to document the setup-time inspection
/// principle without the resultant computation.
pub fn inspect_prime(p: u64) -> Result<(), SetupError> {
    if EXCEPTIONAL_PRIMES.contains(&p) {
        Err(SetupError::ExceptionalPrime(p))
    } else {
        Ok(())
    }
}

/// Defect inspection on a [`Field`]: the setup-time check a deployment should run on its
/// chosen base field before committing to it.
pub fn inspect_field<F: Field>() -> Result<(), SetupError> {
    inspect_prime(F::MODULUS)
}

/// Prover parameters.
#[derive(Clone, Copy, Debug)]
pub struct Params {
    /// log2 of the inverse rate (blowup). Final layer has `2^log_blowup` points.
    pub log_blowup: u32,
    /// Number of query openings.
    pub num_queries: usize,
}

impl Default for Params {
    fn default() -> Self {
        Params {
            log_blowup: DEFAULT_LOG_BLOWUP,
            num_queries: 32,
        }
    }
}

/// The opening of one `(lo, hi)` pair at one layer, with Merkle authentication paths.
#[derive(Clone, Debug)]
pub struct RoundOpening<F: Field> {
    pub lo_val: F,
    pub hi_val: F,
    pub lo_path: Vec<Digest>,
    pub hi_path: Vec<Digest>,
}

/// A full query: the starting position and its opening at every layer.
#[derive(Clone, Debug)]
pub struct QueryProof<F: Field> {
    pub position: usize,
    pub rounds: Vec<RoundOpening<F>>,
}

/// A Crystalline proof.
#[derive(Clone, Debug)]
pub struct Proof<F: Field> {
    /// Domain length of layer 0.
    pub n: usize,
    pub params: Params,
    /// Merkle roots, one per folded layer (layer 0 .. penultimate). The final layer is
    /// sent in the clear.
    pub roots: Vec<Digest>,
    /// The Diamantane syndrome emitted per committed layer (including the final layer),
    /// bound into the Fiat–Shamir transcript. The final entry is re-checked by the
    /// verifier against the clear final layer.
    pub layer_syndromes: Vec<Vec<F>>,
    /// The final folded layer, sent in the clear (small).
    pub final_layer: Vec<F>,
    /// The query openings.
    pub queries: Vec<QueryProof<F>>,
}

/// The even/odd fold: given `f(x)` and `f(-x)`, the challenge `gamma`, and the point `x`,
/// return `f_e(x^2) + gamma * f_o(x^2)`.
///
/// Shared with [`crate::air`], which folds its composition codeword with the identical
/// rule so the two provers stay bit-compatible, and with [`crate::tomography`], which
/// replays the verifier's fold-consistency check on an observed proof.
#[inline]
pub fn fold_pair<F: Field>(f_lo: F, f_hi: F, gamma: F, x: F) -> F {
    let two_inv = F::from_u64(2).inv();
    let even = f_lo.add(f_hi).mul(two_inv); // f_e(x^2)
    let odd = f_lo.sub(f_hi).mul(two_inv).mul(x.inv()); // f_o(x^2)
    even.add(gamma.mul(odd))
}

/// One decimation step `mu_m -> mu_{m/2}`: fold `layer` (length `m`) into a new layer of
/// length `m/2` using challenge `gamma`. `omega` is the primitive `m`-th root of unity of
/// the current layer's domain.
fn decimation_step<F: Field>(layer: &[F], gamma: F, omega: F) -> Vec<F> {
    let m = layer.len();
    let half = m / 2;
    let mut out = Vec::with_capacity(half);
    let mut x = F::one(); // omega^i
    for i in 0..half {
        out.push(fold_pair(layer[i], layer[i + half], gamma, x));
        x = x.mul(omega);
    }
    out
}

/// The prover's decimation tower: every layer's evaluation vector together with its
/// Merkle commitment and its Diamantane syndrome, in fold order (layer 0 = the codeword,
/// last = the final layer).
struct Tower<F: Field> {
    layers: Vec<Vec<F>>,
    trees: Vec<MerkleTree>,
    syndromes: Vec<Vec<F>>,
}

/// Common setup shared by [`prove`] and [`layer_tower`]: defect inspection, domain
/// checks, and the freshly seeded Fiat–Shamir transcript. Returns `(final_len, transcript)`.
fn tower_setup<F: Field>(codeword: &[F], params: Params) -> (usize, Transcript) {
    inspect_field::<F>().expect("field failed defect inspection");
    let n = codeword.len();
    assert!(
        n.is_power_of_two() && n >= (1 << params.log_blowup) * 2,
        "domain too small"
    );
    assert!(
        n.trailing_zeros() <= F::TWO_ADICITY,
        "domain exceeds two-adicity"
    );
    let mut transcript = Transcript::new(b"crystalline-v1");
    transcript.absorb(&(n as u64).to_le_bytes());
    (1usize << params.log_blowup, transcript)
}

/// Build the decimation tower, binding a Diamantane syndrome per layer into `transcript`.
/// On return the transcript is in exactly the state the query phase expects.
///
/// `hook` is the simulated-adversary hook of [`prove_with_layer_hook`]: it is handed each
/// layer, by index, *after* the fold produced it and *before* it is committed. Folding
/// continues from the untouched layer, so a hook that mutates entry `i` of layer `r`
/// models a prover that **commits one vector while folding another** — exactly the degree
/// of freedom the query phase exists to police. The honest prover passes a no-op.
fn build_tower<F: Field>(
    codeword: &[F],
    final_len: usize,
    transcript: &mut Transcript,
    hook: &mut dyn FnMut(usize, &mut Vec<F>),
) -> Tower<F> {
    let mut layers: Vec<Vec<F>> = Vec::new();
    let mut trees: Vec<MerkleTree> = Vec::new();
    let mut syndromes: Vec<Vec<F>> = Vec::new();

    let mut current = codeword.to_vec();
    let mut index = 0usize;
    loop {
        let m = current.len();
        let mut committed = current.clone();
        hook(index, &mut committed);

        let tree = MerkleTree::commit(&committed);
        transcript.absorb_digest(&tree.root());
        let syn = syndrome(&committed, LAYER_SYNDROME_LEN); // a Diamantane emitted per layer
        transcript.absorb_field(&syn);

        trees.push(tree);
        syndromes.push(syn);
        layers.push(committed);

        if m <= final_len {
            break;
        }
        let gamma: F = transcript.challenge();
        let omega = F::two_adic_root(m.trailing_zeros());
        current = decimation_step(&current, gamma, omega);
        index += 1;
    }

    Tower {
        layers,
        trees,
        syndromes,
    }
}

/// The evaluation vectors of every committed layer of the decimation tower, in fold order:
/// index `0` is the codeword on `mu_n`, index `r` is the layer on `mu_{n >> r}`, and the
/// last entry is the final layer sent in the clear by [`prove`].
///
/// This is the **instrumentation hook**: it replays exactly the tower [`prove`] builds
/// (same Fiat–Shamir challenges, same fold rule — both go through the same internal
/// builder), so a spectral analysis of these vectors is an analysis of the real prover's
/// layers. It performs no commitment opening and returns no proof.
pub fn layer_tower<F: Field>(codeword: &[F], params: Params) -> Vec<Vec<F>> {
    let (final_len, mut transcript) = tower_setup(codeword, params);
    build_tower(codeword, final_len, &mut transcript, &mut |_, _| {}).layers
}

/// [`prove`] with a **simulated-adversary hook**: `hook(layer_index, layer)` may rewrite
/// the layer the prover commits, while the fold continues from the untouched layer.
///
/// This exists for measurement — it is how [`crate::tomography`] manufactures a prover
/// that is faithful everywhere except a controlled fraction of one layer, so the
/// verifier's fold-consistency statistic has something to detect. `prove(cw, p)` is
/// exactly `prove_with_layer_hook(cw, p, |_, _| {})`, and a unit test pins that.
pub fn prove_with_layer_hook<F: Field>(
    codeword: &[F],
    params: Params,
    mut hook: impl FnMut(usize, &mut Vec<F>),
) -> Proof<F> {
    prove_inner(codeword, params, &mut hook)
}

/// Prove that `codeword` (evaluations on `mu_n`) is close to a rate-`2^{-log_blowup}`
/// Reed–Solomon codeword.
///
/// Panics if the chosen field fails [`inspect_field`] — the defect inspection is a
/// mandatory setup step.
pub fn prove<F: Field>(codeword: &[F], params: Params) -> Proof<F> {
    prove_inner(codeword, params, &mut |_, _| {})
}

fn prove_inner<F: Field>(
    codeword: &[F],
    params: Params,
    hook: &mut dyn FnMut(usize, &mut Vec<F>),
) -> Proof<F> {
    let n = codeword.len();
    let (final_len, mut transcript) = tower_setup(codeword, params);

    let Tower {
        layers,
        trees,
        syndromes: layer_syndromes,
    } = build_tower(codeword, final_len, &mut transcript, hook);

    let final_layer = layers.last().unwrap().clone();
    let roots: Vec<Digest> = trees[..trees.len() - 1].iter().map(|t| t.root()).collect();
    let num_folds = layers.len() - 1;

    // Query phase.
    let mut queries = Vec::with_capacity(params.num_queries);
    for _ in 0..params.num_queries {
        let position = transcript.challenge_index(n);
        let mut rounds = Vec::with_capacity(num_folds);
        for (r, tree) in trees.iter().take(num_folds).enumerate() {
            let m = layers[r].len();
            let half = m / 2;
            let j = position % m;
            let lo = j % half;
            let hi = lo + half;
            rounds.push(RoundOpening {
                lo_val: layers[r][lo],
                hi_val: layers[r][hi],
                lo_path: tree.open(lo),
                hi_path: tree.open(hi),
            });
        }
        queries.push(QueryProof { position, rounds });
    }

    Proof {
        n,
        params,
        roots,
        layer_syndromes,
        final_layer,
        queries,
    }
}

/// Verify a Crystalline proof. Returns `true` iff it is accepted.
pub fn verify<F: Field>(proof: &Proof<F>) -> bool {
    let n = proof.n;
    let final_len = 1usize << proof.params.log_blowup;
    if !n.is_power_of_two() || proof.final_layer.len() != final_len {
        return false;
    }
    let num_folds = proof.roots.len();
    if n >> num_folds != final_len {
        return false;
    }
    // One syndrome per committed layer (folded layers + final).
    if proof.layer_syndromes.len() != num_folds + 1 {
        return false;
    }
    if proof.queries.len() != proof.params.num_queries {
        return false;
    }

    // 1. Replay the Fiat–Shamir transcript to recover challenges and query positions,
    //    absorbing exactly what the prover absorbed: each folded layer's root and its
    //    Diamantane syndrome (carried in the proof), then the final layer.
    let mut transcript = Transcript::new(b"crystalline-v1");
    transcript.absorb(&(n as u64).to_le_bytes());

    let mut challenges: Vec<F> = Vec::with_capacity(num_folds);
    for r in 0..num_folds {
        transcript.absorb_digest(&proof.roots[r]);
        transcript.absorb_field(&proof.layer_syndromes[r]);
        let gamma: F = transcript.challenge();
        challenges.push(gamma);
    }
    // Final layer: its own commitment + Diamantane syndrome. The verifier recomputes the
    // root and syndrome from the clear layer and checks the bound syndrome matches.
    let final_tree = MerkleTree::commit(&proof.final_layer);
    transcript.absorb_digest(&final_tree.root());
    let final_syn = syndrome(&proof.final_layer, LAYER_SYNDROME_LEN);
    if final_syn != proof.layer_syndromes[num_folds] {
        return false;
    }
    transcript.absorb_field(&final_syn);

    // 2. Recompute query positions.
    let positions: Vec<usize> = (0..proof.params.num_queries)
        .map(|_| transcript.challenge_index(n))
        .collect();

    // 3. Final layer must be low degree: the terminal RS code (message degree < 1) is the
    //    constant code, so all points must be equal.
    if !final_layer_is_low_degree(&proof.final_layer) {
        return false;
    }

    // 4. Per-query Merkle authentication + fold consistency down the tower.
    for (q, query) in proof.queries.iter().enumerate() {
        if query.position != positions[q] || query.rounds.len() != num_folds {
            return false;
        }
        for (r, opening) in query.rounds.iter().enumerate() {
            let m = n >> r;
            let half = m / 2;
            let j = query.position % m;
            let lo = j % half;
            let hi = lo + half;

            if !verify_path(&proof.roots[r], lo, opening.lo_val, &opening.lo_path) {
                return false;
            }
            if !verify_path(&proof.roots[r], hi, opening.hi_val, &opening.hi_path) {
                return false;
            }

            let omega = F::two_adic_root(m.trailing_zeros());
            let x = omega.pow(lo as u64);
            let folded = fold_pair(opening.lo_val, opening.hi_val, challenges[r], x);

            let next_val = if r + 1 < num_folds {
                let next = &query.rounds[r + 1];
                let m_next = n >> (r + 1);
                let half_next = m_next / 2;
                let j_next = query.position % m_next; // == lo
                if j_next < half_next {
                    next.lo_val
                } else {
                    next.hi_val
                }
            } else {
                proof.final_layer[query.position % final_len]
            };

            if folded != next_val {
                return false;
            }
        }
    }

    true
}

/// The terminal RS code (rate `1/blowup`, message degree `< 1`) is the constant code, so a
/// valid final layer has all points equal.
fn final_layer_is_low_degree<F: Field>(layer: &[F]) -> bool {
    layer.iter().all(|&v| v == layer[0])
}

#[cfg(test)]
mod tests {
    use super::*;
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

    /// Build an honest rate-1/8 codeword: random polynomial of degree < n/8 evaluated on
    /// mu_n.
    fn honest_codeword<F: Field>(log_n: u32, seed: u64) -> Vec<F> {
        let n = 1usize << log_n;
        let deg_bound = n >> DEFAULT_LOG_BLOWUP;
        let mut rng = Rng(seed | 1);
        let mut coeffs = vec![F::zero(); n];
        for c in coeffs.iter_mut().take(deg_bound) {
            *c = F::from_u64(rng.next());
        }
        ntt::ntt(&mut coeffs); // now evaluations on mu_n
        coeffs
    }

    fn honest_verifies<F: Field>() {
        for log_n in [6u32, 8, 10, 12] {
            let cw = honest_codeword::<F>(log_n, 0xABCDEF ^ log_n as u64);
            let proof = prove(&cw, Params::default());
            assert!(verify(&proof), "honest proof at n=2^{log_n}");
        }
    }

    #[test]
    fn honest_goldilocks() {
        honest_verifies::<Goldilocks>();
    }
    #[test]
    fn honest_babybear() {
        honest_verifies::<BabyBear>();
    }

    #[test]
    fn inspect_field_accepts_deployed_and_rejects_exceptional() {
        assert!(inspect_field::<Goldilocks>().is_ok());
        assert!(inspect_field::<BabyBear>().is_ok());
        for p in EXCEPTIONAL_PRIMES {
            assert_eq!(inspect_prime(p), Err(SetupError::ExceptionalPrime(p)));
        }
        assert!(inspect_prime(Goldilocks::MODULUS).is_ok());
    }

    #[test]
    fn corrupted_codeword_fails() {
        // Corrupt a random low-degree codeword at many positions (a far-from-code
        // perturbation), and confirm rejection across seeds.
        let log_n = 10u32;
        let n = 1usize << log_n;
        let mut rejects = 0;
        let trials = 20;
        for seed in 0..trials {
            let mut cw = honest_codeword::<Goldilocks>(log_n, 0x1234 + seed);
            let mut rng = Rng(0x777 + seed);
            for _ in 0..(n / 16) {
                let idx = (rng.next() as usize) % n;
                cw[idx] = cw[idx].add(Goldilocks::from_u64(rng.next() | 1));
            }
            let proof = prove(
                &cw,
                Params {
                    log_blowup: DEFAULT_LOG_BLOWUP,
                    num_queries: 40,
                },
            );
            if !verify(&proof) {
                rejects += 1;
            }
        }
        assert_eq!(rejects, trials, "all corrupted codewords must be rejected");
    }

    /// The instrumentation hook must reproduce exactly the prover's tower: one layer per
    /// committed root plus the final layer, and the same final layer contents.
    #[test]
    fn layer_tower_matches_prover() {
        fn check<F: Field>(log_n: u32) {
            let cw = honest_codeword::<F>(log_n, 0x5EED ^ log_n as u64);
            let params = Params::default();
            let proof = prove(&cw, params);
            let layers = layer_tower(&cw, params);
            assert_eq!(layers.len(), proof.roots.len() + 1, "layer count");
            assert_eq!(layers[0], cw, "layer 0 is the codeword");
            for (r, layer) in layers.iter().enumerate() {
                assert_eq!(layer.len(), (1usize << log_n) >> r, "layer {r} length");
            }
            assert_eq!(*layers.last().unwrap(), proof.final_layer, "final layer");
        }
        check::<Goldilocks>(10);
        check::<BabyBear>(12);
    }

    #[test]
    fn tampered_merkle_path_fails() {
        let cw = honest_codeword::<Goldilocks>(10, 42);
        let mut proof = prove(&cw, Params::default());
        proof.queries[0].rounds[0].lo_path[0][0] ^= 0xff;
        assert!(!verify(&proof), "tampered path must be rejected");
    }

    #[test]
    fn tampered_value_fails() {
        let cw = honest_codeword::<BabyBear>(10, 7);
        let mut proof = prove(&cw, Params::default());
        proof.queries[0].rounds[0].lo_val = proof.queries[0].rounds[0].lo_val.add(BabyBear::one());
        assert!(!verify(&proof), "tampered opened value must be rejected");
    }
}
