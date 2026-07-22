//! Diamantane — the information-theoretically optimal compressor of §9.1.
//!
//! A diamondoid is a finite, self-contained fragment of the diamond lattice: a molecule
//! carrying the crystal's geometry. Diamantane compresses a sparse subset
//! `M subset mu_n` (the "occupied lattice sites") to
//!
//! ```text
//!     E_w(M)  +  condensate index
//! ```
//!
//! where `E_w(M)` is the **syndrome**: the first `2w` power sums
//! `S_s = sum_{i in M} (omega^i)^s`, `s = 1..=2w`, of the indicator's spectral transform,
//! and the **condensate index** is one byte recording which complete `mu_{d0}`-cosets
//! ("blocks") are fully occupied.
//!
//! ## The two-fluid split
//!
//! By the *systematic-absence lemma* (crystallographic extinction / character
//! orthogonality), a completely occupied block `g^b * mu_{d0}` contributes **zero** to
//! every power sum `S_s` with `d0 ∤ s`. So with the block size `d0 = n / 8` and the
//! syndrome window `2w < d0`, full blocks are invisible to the syndrome. Diamantane
//! therefore records them separately, in one byte (8 blocks), as the **condensate**, and
//! syndrome-codes only the block-free **residual** (the "gas").
//!
//! ## Decompression = classical syndrome decoding
//!
//! Berlekamp–Massey recovers the error-locator polynomial from the `2w` syndromes; its
//! roots on `mu_n` are the residual support. This is exactly unique decoding, and it
//! succeeds precisely **above the melting curve**: while the residual weight stays within
//! the unique-decoding bound `w`. Beyond it the compressor fails cleanly with
//! [`DiamantaneError::AboveMeltingCurve`].

use crate::field::Field;
use crate::ntt::horner;

/// Number of condensate blocks. The condensate index is a bitmask over these blocks and
/// fits in exactly one byte, matching the phase-edge block count `B = n/d0 = 8` of the
/// paper's covered cells (`Lambda_0 = C(8,4) = 70`).
pub const CONDENSATE_BLOCKS: usize = 8;

/// Errors from Diamantane compression / decompression.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum DiamantaneError {
    /// The residual (block-free) weight exceeds the unique-decoding budget `w` — the
    /// configuration lies below the melting curve, where decompression is not unique.
    AboveMeltingCurve { residual_weight: usize, budget: usize },
    /// The domain length is not a supported power of two, or is too small.
    BadDomain(String),
    /// Decoding produced a locator whose roots do not reproduce the syndrome — a
    /// corrupted or out-of-spec [`Compressed`].
    DecodeFailure,
    /// An index in the indicator is out of range for the domain.
    IndexOutOfRange(usize),
}

impl core::fmt::Display for DiamantaneError {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            DiamantaneError::AboveMeltingCurve {
                residual_weight,
                budget,
            } => write!(
                f,
                "below the melting curve: residual weight {residual_weight} exceeds unique-decoding budget {budget}"
            ),
            DiamantaneError::BadDomain(s) => write!(f, "bad domain: {s}"),
            DiamantaneError::DecodeFailure => write!(f, "decode failure: locator roots do not reproduce syndrome"),
            DiamantaneError::IndexOutOfRange(i) => write!(f, "index {i} out of range"),
        }
    }
}

impl std::error::Error for DiamantaneError {}

/// A compressed sparse subset of `mu_n`.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Compressed<F: Field> {
    /// Domain length `n` (a power of two).
    pub n: usize,
    /// Unique-decoding budget `w`: the syndrome carries `2w` power sums.
    pub w: usize,
    /// The syndrome `E_w(M) = (S_1, ..., S_{2w})` of the residual.
    pub syndrome: Vec<F>,
    /// The condensate index: bit `b` set iff block `b` (`= { i : i ≡ b mod 8 }`) is
    /// completely occupied.
    pub condensate_index: u8,
}

impl<F: Field> Compressed<F> {
    /// Size of this compressed representation in bits: the `2w` syndrome field elements
    /// (`F::BITS` each) plus the one-byte condensate index. `n` and `w` are protocol
    /// parameters (shared, not per-instance) and are not counted, matching the paper's
    /// accounting of `E_w(M) + condensate index`.
    pub fn size_bits(&self) -> usize {
        self.syndrome.len() * F::BITS as usize + 8
    }
}

/// Block index of a domain position: the coset of `mu_{n/8}` it lies in.
#[inline]
fn block_of(i: usize) -> usize {
    i % CONDENSATE_BLOCKS
}

/// Whether the configuration is eligible for condensate (full-block) extraction: the
/// domain must be large enough that a full block is invisible to the `2w` syndrome
/// window, i.e. `2w < d0 = n/8`.
fn condensate_enabled(n: usize, w: usize) -> bool {
    n >= 64 && 2 * w < n / CONDENSATE_BLOCKS
}

/// Compute the syndrome (power sums) `S_s = sum_i values[i] * omega^{i*s}` for
/// `s = 1..=count`, where `omega` is the fixed primitive `n`-th root of unity.
///
/// This is the shared spectral primitive: Diamantane calls it on the residual indicator;
/// Crystalline emits it per layer ("a Diamantane emitted per layer").
pub fn syndrome<F: Field>(values: &[F], count: usize) -> Vec<F> {
    let n = values.len();
    if n <= 1 {
        return vec![F::zero(); count];
    }
    let bits = n.trailing_zeros();
    let omega = F::two_adic_root(bits);
    // Accumulate power sums with a running per-position power omega^{i*s}. We advance the
    // exponent by walking s in the outer loop and using omega^s as the step per position.
    let mut out = Vec::with_capacity(count);
    for s in 1..=count {
        let step = omega.pow(s as u64); // omega^s; position i contributes value * step^i
        let mut acc = F::zero();
        let mut xi = F::one(); // step^i
        for &v in values.iter() {
            if !v.is_zero() {
                acc = acc.add(v.mul(xi));
            }
            xi = xi.mul(step);
        }
        out.push(acc);
    }
    out
}

/// Syndrome of a support set `M` (indices into `mu_n`), each with coefficient 1.
fn syndrome_of_support<F: Field>(n: usize, support: &[usize], count: usize) -> Vec<F> {
    let bits = n.trailing_zeros();
    let omega = F::two_adic_root(bits);
    let mut out = Vec::with_capacity(count);
    for s in 1..=count {
        let base = omega.pow(s as u64); // omega^s
        let mut acc = F::zero();
        for &i in support {
            acc = acc.add(base.pow(i as u64));
        }
        out.push(acc);
    }
    out
}

/// Compress a subset `M subset mu_n` given as an indicator / weight vector.
///
/// `indicator[i]` nonzero means `omega^i in M`. `w` is the unique-decoding budget: the
/// syndrome will hold `2w` power sums, so any residual (block-free) support of weight
/// `<= w` decompresses uniquely. Full `mu_{n/8}`-cosets are peeled into the condensate
/// index for free.
///
/// Fails with [`DiamantaneError::AboveMeltingCurve`] when the residual weight exceeds
/// `w`.
pub fn compress<F: Field>(indicator: &[F], w: usize) -> Result<Compressed<F>, DiamantaneError> {
    let n = indicator.len();
    if n < 2 || !n.is_power_of_two() {
        return Err(DiamantaneError::BadDomain(format!(
            "length {n} must be a power of two >= 2"
        )));
    }
    if n.trailing_zeros() > F::TWO_ADICITY {
        return Err(DiamantaneError::BadDomain(format!(
            "length 2^{} exceeds field two-adicity {}",
            n.trailing_zeros(),
            F::TWO_ADICITY
        )));
    }

    let members: Vec<usize> = indicator
        .iter()
        .enumerate()
        .filter_map(|(i, v)| if v.is_zero() { None } else { Some(i) })
        .collect();

    // Detect completely-occupied blocks (the condensate) when the domain permits it.
    let mut condensate_index: u8 = 0;
    if condensate_enabled(n, w) {
        let block_size = n / CONDENSATE_BLOCKS;
        let mut counts = [0usize; CONDENSATE_BLOCKS];
        for &i in &members {
            counts[block_of(i)] += 1;
        }
        for (b, &c) in counts.iter().enumerate() {
            if c == block_size {
                condensate_index |= 1 << b;
            }
        }
    }

    // The residual (gas) is everything not living in a full block.
    let residual: Vec<usize> = members
        .into_iter()
        .filter(|&i| condensate_index & (1 << block_of(i)) == 0)
        .collect();

    if residual.len() > w {
        return Err(DiamantaneError::AboveMeltingCurve {
            residual_weight: residual.len(),
            budget: w,
        });
    }

    let syndrome = syndrome_of_support::<F>(n, &residual, 2 * w);

    Ok(Compressed {
        n,
        w,
        syndrome,
        condensate_index,
    })
}

/// Decompress: recover the exact subset `M subset mu_n`, returned as sorted domain
/// indices.
///
/// Runs Berlekamp–Massey on the `2w` syndromes to obtain the error-locator polynomial,
/// finds its roots on `mu_n`, re-adds the condensate blocks, and self-checks by
/// recomputing the syndrome. A mismatch yields [`DiamantaneError::DecodeFailure`].
pub fn decompress<F: Field>(c: &Compressed<F>) -> Result<Vec<usize>, DiamantaneError> {
    let n = c.n;
    if n < 2 || !n.is_power_of_two() {
        return Err(DiamantaneError::BadDomain(format!("length {n}")));
    }
    if c.syndrome.len() != 2 * c.w {
        return Err(DiamantaneError::DecodeFailure);
    }

    // 1. Berlekamp–Massey -> error-locator polynomial sigma(x) = prod (1 - X_i x).
    let locator = berlekamp_massey(&c.syndrome);
    let deg = locator.len().saturating_sub(1);

    // 2. Find residual support by locating i with sigma(omega^{-i}) = 0.
    let bits = n.trailing_zeros();
    let omega = F::two_adic_root(bits);
    let omega_inv = omega.inv();
    let mut residual = Vec::new();
    let mut xinv = F::one(); // omega^{-i}
    for i in 0..n {
        if horner(&locator, xinv).is_zero() {
            residual.push(i);
        }
        xinv = xinv.mul(omega_inv);
    }

    // The number of roots must match the locator degree, else decoding is inconsistent.
    if residual.len() != deg {
        return Err(DiamantaneError::DecodeFailure);
    }

    // 3. Self-check: the recovered residual must reproduce the syndrome exactly.
    let check = syndrome_of_support::<F>(n, &residual, c.syndrome.len());
    if check != c.syndrome {
        return Err(DiamantaneError::DecodeFailure);
    }

    // 4. Re-add the condensate blocks.
    let mut out = residual;
    if c.condensate_index != 0 {
        let block_size = n / CONDENSATE_BLOCKS;
        for b in 0..CONDENSATE_BLOCKS {
            if c.condensate_index & (1 << b) != 0 {
                for j in 0..block_size {
                    out.push(b + j * CONDENSATE_BLOCKS);
                }
            }
        }
    }
    out.sort_unstable();
    Ok(out)
}

/// Berlekamp–Massey over a field: given syndromes `s_1, s_2, ...`, return the connection
/// (error-locator) polynomial `C(x) = 1 + c_1 x + ... + c_L x^L` of the shortest LFSR
/// generating the sequence. Coefficients are low-degree first, `C[0] = 1`.
pub fn berlekamp_massey<F: Field>(s: &[F]) -> Vec<F> {
    let mut c = vec![F::one()]; // current connection polynomial
    let mut b = vec![F::one()]; // last connection polynomial before the last length change
    let mut l = 0usize; // current LFSR length
    let mut m = 1usize; // steps since last length change
    let mut b_delta = F::one(); // discrepancy at the last length change

    for n in 0..s.len() {
        // discrepancy d = s[n] + sum_{i=1..L} c_i s[n-i]
        let mut d = s[n];
        for i in 1..=l {
            if i < c.len() {
                d = d.add(c[i].mul(s[n - i]));
            }
        }

        if d.is_zero() {
            m += 1;
        } else if 2 * l <= n {
            // length change
            let t = c.clone();
            let coeff = d.mul(b_delta.inv());
            // c(x) <- c(x) - coeff * x^m * b(x)
            grow(&mut c, m + b.len());
            for (i, &bi) in b.iter().enumerate() {
                let idx = i + m;
                c[idx] = c[idx].sub(coeff.mul(bi));
            }
            l = n + 1 - l;
            b = t;
            b_delta = d;
            m = 1;
        } else {
            let coeff = d.mul(b_delta.inv());
            grow(&mut c, m + b.len());
            for (i, &bi) in b.iter().enumerate() {
                let idx = i + m;
                c[idx] = c[idx].sub(coeff.mul(bi));
            }
            m += 1;
        }
    }

    // Trim to length L+1.
    c.truncate(l + 1);
    if c.is_empty() {
        c.push(F::one());
    }
    c
}

fn grow<F: Field>(v: &mut Vec<F>, len: usize) {
    if v.len() < len {
        v.resize(len, F::zero());
    }
}

// ---------------------------------------------------------------------------
// Information-theoretic accounting helpers (used by the CLI head-to-head).
// ---------------------------------------------------------------------------

/// `log2 C(n, w)` — the combinatorial optimum for a *position-only* subset of size `w`
/// (the entropy `n H(w/n)` of the source). Computed in log space for large `n`.
pub fn log2_choose(n: usize, w: usize) -> f64 {
    if w == 0 || w >= n {
        return 0.0;
    }
    let mut acc = 0.0f64;
    // sum_{k=1..w} log2((n - w + k) / k)
    for k in 1..=w {
        acc += ((n - w + k) as f64 / k as f64).log2();
    }
    acc
}

/// Sparse-vector-source optimum `w * (log2 p + log2(n/w))` for a weight-`w` vector that
/// carries a field value at each occupied site (position + value).
pub fn sparse_source_bits(n: usize, w: usize, log2_p: f64) -> f64 {
    if w == 0 {
        return 0.0;
    }
    w as f64 * (log2_p + (n as f64 / w as f64).log2())
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::field::{BabyBear, Goldilocks};

    /// Deterministic xorshift for reproducible test subsets.
    struct Rng(u64);
    impl Rng {
        fn next(&mut self) -> u64 {
            self.0 ^= self.0 << 13;
            self.0 ^= self.0 >> 7;
            self.0 ^= self.0 << 17;
            self.0
        }
    }

    fn indicator<F: Field>(n: usize, support: &[usize]) -> Vec<F> {
        let mut v = vec![F::zero(); n];
        for &i in support {
            v[i] = F::one();
        }
        v
    }

    fn random_subset(rng: &mut Rng, n: usize, w: usize) -> Vec<usize> {
        let mut set = std::collections::BTreeSet::new();
        while set.len() < w {
            set.insert((rng.next() % n as u64) as usize);
        }
        set.into_iter().collect()
    }

    fn roundtrip<F: Field>() {
        let mut rng = Rng(0x51ed_1234_abcd_0001);
        for &log_n in &[6u32, 8, 10, 12] {
            let n = 1usize << log_n;
            let w = 16.min(n / 32).max(1);
            for _ in 0..20 {
                let weight = (rng.next() as usize) % (w + 1);
                let support = random_subset(&mut rng, n, weight);
                let ind = indicator::<F>(n, &support);
                let c = compress(&ind, w).expect("compress");
                let rec = decompress(&c).expect("decompress");
                assert_eq!(rec, support, "roundtrip n={n} w={w}");
            }
        }
    }

    #[test]
    fn roundtrip_goldilocks() {
        roundtrip::<Goldilocks>();
    }
    #[test]
    fn roundtrip_babybear() {
        roundtrip::<BabyBear>();
    }

    #[test]
    fn empty_subset_roundtrips() {
        let n = 256;
        let ind = indicator::<Goldilocks>(n, &[]);
        let c = compress(&ind, 8).unwrap();
        assert_eq!(decompress(&c).unwrap(), Vec::<usize>::new());
    }

    #[test]
    fn condensate_block_is_captured() {
        // n = 256, 8 blocks of size 32. Fill block 3 entirely (the condensate) and add a
        // few gas sites in other blocks. Full block is invisible to the syndrome; the
        // condensate byte must carry it.
        let n = 256usize;
        let w = 8usize; // 2w = 16 < d0 = 32, condensate enabled
        let mut support: Vec<usize> = (0..n).filter(|i| i % 8 == 3).collect(); // full block 3
        support.extend_from_slice(&[0, 9, 22, 100]); // gas in blocks 0,1,6,4
        support.sort_unstable();
        let ind = indicator::<Goldilocks>(n, &support);
        let c = compress(&ind, w).unwrap();
        assert_ne!(c.condensate_index & (1 << 3), 0, "block 3 flagged");
        let rec = decompress(&c).unwrap();
        assert_eq!(rec, support);
    }

    #[test]
    fn below_melting_curve_fails_cleanly() {
        // A residual of weight w+1 (all in distinct non-full blocks) must fail.
        let n = 1024usize;
        let w = 8usize;
        let support = random_subset(&mut Rng(7), n, w + 5);
        let ind = indicator::<BabyBear>(n, &support);
        match compress(&ind, w) {
            Err(DiamantaneError::AboveMeltingCurve { .. }) => {}
            other => panic!("expected AboveMeltingCurve, got {other:?}"),
        }
    }

    #[test]
    fn corrupted_syndrome_is_rejected() {
        let n = 256usize;
        let w = 8usize;
        let support = random_subset(&mut Rng(99), n, w);
        let ind = indicator::<Goldilocks>(n, &support);
        let mut c = compress(&ind, w).unwrap();
        // Corrupt one syndrome coordinate.
        c.syndrome[0] = c.syndrome[0].add(Goldilocks::one());
        // Decoding must not silently return the original set; it either errors or returns
        // a different set. It must NOT equal the original support.
        match decompress(&c) {
            Err(_) => {}
            Ok(rec) => assert_ne!(rec, support, "corruption slipped through"),
        }
    }
}
