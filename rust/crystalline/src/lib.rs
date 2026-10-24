//! # Crystalline
//!
//! Reference implementation of the §9.2 STARK/prover from
//! *"Information Crystals: worst-case list decoding of Reed–Solomon codes on smooth
//! domains."*
//!
//! Crystalline is a FRI-style low-degree prover/verifier over the same smooth domain
//! `mu_n subset F_p^x` used by [`diamantane`]. The canonical relation:
//!
//! > *Crystalline is Diamantane iterated along the canonical renormalization flow,
//! > together with challenges and commitment.*
//!
//! It commits to a codeword with a Merkle tree (this crate's own SHA-256), folds the
//! domain `mu_n -> mu_{n/2} -> ...` by repeated **decimation steps** — one committed
//! **layer** each — with Fiat–Shamir challenges drawn from the transcript, emits a
//! Diamantane syndrome per layer, and checks `s` query openings for fold consistency.
//!
//! Zero external dependencies beyond [`diamantane`] (whose [`Field`](diamantane::Field)
//! and NTT it reuses).
//!
//! ## Example
//!
//! ```
//! use diamantane::field::{Field, Goldilocks};
//! use diamantane::ntt;
//! use crystalline::{prove, verify, Params};
//!
//! // an honest rate-1/8 codeword: a degree < n/8 polynomial evaluated on mu_n.
//! let log_n = 8;
//! let n = 1usize << log_n;
//! let mut coeffs = vec![Goldilocks::zero(); n];
//! for (i, c) in coeffs.iter_mut().take(n / 8).enumerate() {
//!     *c = Goldilocks::from_u64((i as u64 + 1) * 3);
//! }
//! ntt::ntt(&mut coeffs); // evaluations on mu_n
//! let proof = prove(&coeffs, Params::default());
//! assert!(verify(&proof));
//! ```

pub mod air;
pub mod fri;
pub mod haar;
pub mod merkle;
pub mod security;
pub mod sha256;
pub mod spectrum;
pub mod tomography;
pub mod transcript;

pub use air::{
    prove_inner_product, prove_matmul, prove_matvec, verify_inner_product, verify_reset, AirProof,
    AirQuery, ResetAirProof,
};
pub use fri::{
    fold_pair, inspect_field, inspect_prime, layer_tower, prove, prove_with_layer_hook, verify,
    Params, Proof, QueryProof, RoundOpening, SetupError, DEFAULT_LOG_BLOWUP, EXCEPTIONAL_PRIMES,
};
pub use haar::{
    haar_inverse, haar_step, haar_transform, redshift, scale_occupancy, scale_power, tree_arc,
};
pub use spectrum::{
    band_edge, bin_intensities, intensities, intensity, lit_fraction, shell, shell_energies,
    shell_occupancy, spectrum, Bin,
};
pub use tomography::{
    clopper_pearson, evidence, fold_agreement, incompleteness, observe, pooled_agreement, quorum,
    spectral_probe, AgreementRow, Evidence, IncompletenessRow, LayerObservation, Opened, QuorumRow,
    SpectralRow, VerifierView,
};
pub use merkle::MerkleTree;
pub use security::{SecurityAssumption, SecurityConfig};
pub use sha256::{sha256, Digest};
pub use transcript::Transcript;
