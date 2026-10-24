//! FRI parameter selection under proximity regimes, separating what is proved from what is assumed.
//!
//! Deployed Ethereum-facing STARK stacks (Plonky3 and what builds on it) choose the FRI
//! proximity radius `delta` from an assumption enum `{UniqueDecoding, JohnsonBound,
//! CapacityBound}` and derive the query count from it. The capacity setting rests on a
//! conjecture that is now known to be false near capacity. This module keeps the two proved
//! settings and adds two **conditional** ones, each carrying its named assumptions
//! ([`SecurityAssumption::assumptions`]):
//!
//! * [`SecurityAssumption::HeightsConditional`]: `delta = 1 - rho - log2(n/2) / (2b)`.
//! * [`SecurityAssumption::HeightsProtected`]: `delta = 1 - rho - beta_P / b`, where heights cover
//!   every level below the first level whose planted-lattice attack costs at least `2^lambda`
//!   (`beta_P = 4.5` at 128 bits classically, `5` against quantum sieving).
//!
//! What is proved (`notes/CONDITIONAL_THEOREM_20261022.md` §9.2, §9.7; `terminal-lean`
//! `Chain/Bridge.mcaBadSet_eq_image`, `Chain/Shrink.mcaBadSet_eq_image_card_eq`): for a
//! Reed–Solomon code on a 2-power domain `mu_n` inside a prime field of `b` bits, the number of
//! `j`-subsets whose first `h` power sums vanish equals its characteristic-zero value at every
//! level whenever the constraint bits per spin `beta = g b` satisfy `2^{2 beta} >= d` at that
//! level; and the bad challenges of any line are exactly those named by its witness sets of
//! the single threshold size.
//!
//! What is assumed:
//! * **(G0′)** every line's bad challenges per FRI round number at most `n_i * Gamma_per(delta, g)`:
//!   one full factor of the round's domain size (the published lower bound `floor(delta n)`,
//!   ABF26 Lemma 4.16, and the orbit lines, Ethereum note §6) times the periodic envelope
//!   `Gamma_per = max C(N, (1 - delta) N)` over `N = 2^j <= 2/g`, which dominates every known
//!   structured family: two-term lines pierced by `mu_M`-periodic sets reach every window
//!   `h <= 2M`, i.e. `N = n/M <= 2/g` (`notes/PRIZE_PROOF_O026_20260902.md` §115–§116). Open for
//!   general lines, a rich-line statement (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §6–11).
//! * **lattice** (protected regime only): accidents at levels not covered by heights cost at
//!   least `2^lambda` to find, by the 2016 unique-SVP estimate with core-SVP exponent
//!   `lattice_exponent` (0.292 classical, 0.265 quantum).
//!
//! `b` is the size of the field that holds the domain; challenges from an extension enlarge
//! the line field `p^ext` but not `b`. [`SecurityConfig::recommend`] uses proved assumptions
//! only; conditional ones must be allowed explicitly through
//! [`SecurityConfig::recommend_allowing`].

use diamantane::field::Field;

/// Which proximity regime the query count is derived from.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum SecurityAssumption {
    /// `delta = (1 - rho) / 2`. Proved.
    UniqueDecoding,
    /// `delta = 1 - sqrt(rho) - eta`, `eta = sqrt(rho) / 20` (the deployed Plonky3 setting). Proved.
    JohnsonBound,
    /// `delta = 1 - rho - log2(n/2) / (2 b)`: heights at every level. Conditional on (G0′).
    HeightsConditional,
    /// `delta = 1 - rho - beta_P / b`: heights below the first lattice-protected level.
    /// Conditional on (G0′) and on lattice hardness.
    HeightsProtected,
}

impl SecurityAssumption {
    /// The named hypotheses a regime rests on; empty for the proved regimes.
    pub fn assumptions(self) -> &'static [&'static str] {
        match self {
            SecurityAssumption::UniqueDecoding | SecurityAssumption::JohnsonBound => &[],
            SecurityAssumption::HeightsConditional => &[
                "G0': every line's bad challenges per round are at most n_i * max_{N <= 2/g} C(N, (1 - delta) N) (open for general lines)",
            ],
            SecurityAssumption::HeightsProtected => &[
                "G0': every line's bad challenges per round are at most n_i * max_{N <= 2/g} C(N, (1 - delta) N) (open for general lines)",
                "lattice: an accident at a level not covered by heights costs at least 2^lambda to find (2016 unique-SVP estimate)",
            ],
        }
    }
}

/// A FRI configuration to be priced.
#[derive(Clone, Copy, Debug)]
pub struct SecurityConfig {
    /// `log2 p` of the prime field that holds the evaluation domain.
    pub field_bits: f64,
    /// `v2(p - 1)`: the largest 2-power domain inside the field.
    pub two_adicity: u32,
    /// Challenges are drawn from `F_{p^ext_degree}`; `q_line = p^ext_degree`.
    pub ext_degree: u32,
    /// The top FRI layer is `mu_n`, `n = 2^log_n`.
    pub log_n: u32,
    /// Rate `rho = 2^-log_blowup`.
    pub log_blowup: u32,
    /// Target security `lambda` in bits.
    pub security_bits: u32,
    /// Query proof-of-work bits.
    pub pow_bits: u32,
    /// Core-SVP exponent of the lattice estimate: 0.292 classical, 0.265 quantum.
    pub lattice_exponent: f64,
    /// Proof-of-work bits on each folding challenge (commit-phase grinding).
    pub commit_pow_bits: u32,
}

/// Root Hermite factor of BKZ with block size `b` (the 2016 estimate).
fn bkz_delta(b: f64) -> f64 {
    let e = std::f64::consts::E;
    let pi = std::f64::consts::PI;
    (b / (2.0 * pi * e) * (pi * b).powf(1.0 / b)).powf(1.0 / (2.0 * (b - 1.0)))
}

/// Smallest BKZ block size that finds the lightest accident at level `d`, whose norm equals
/// the per-dimension determinant (`sqrt(s) = 2^beta`, so `beta` cancels); `None` below dim 61.
fn bkz_block(d: u64) -> Option<u64> {
    if d <= 60 {
        return None;
    }
    let ok = |b: u64| -> bool {
        let bf = b as f64;
        let df = d as f64;
        (bf / df).sqrt() <= bkz_delta(bf).powf(2.0 * bf - df - 1.0)
    };
    if !ok(d) {
        return Some(d);
    }
    let (mut lo, mut hi) = (50u64, d);
    while lo < hi {
        let mid = (lo + hi) / 2;
        if ok(mid) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    Some(lo)
}

fn binomial(n: u64, r: u64) -> f64 {
    if r > n {
        return 0.0;
    }
    let r = r.min(n - r);
    (0..r).fold(1.0, |acc, i| acc * (n - i) as f64 / (i + 1) as f64)
}

impl SecurityConfig {
    /// A configuration over a concrete base field `F`, classical lattice estimate.
    pub fn for_field<F: Field>(
        ext_degree: u32,
        log_n: u32,
        log_blowup: u32,
        security_bits: u32,
        pow_bits: u32,
    ) -> Self {
        SecurityConfig {
            field_bits: (F::MODULUS as f64).log2(),
            two_adicity: (F::MODULUS - 1).trailing_zeros(),
            ext_degree,
            log_n,
            log_blowup,
            security_bits,
            pow_bits,
            lattice_exponent: 0.292,
            commit_pow_bits: 0,
        }
    }

    /// `rho = 2^-log_blowup`.
    pub fn rate(&self) -> f64 {
        (2.0f64).powi(-(self.log_blowup as i32))
    }

    /// `log2` of the first level `d = 2^L` at which finding an accident costs `2^lambda`.
    pub fn first_protected_level(&self) -> Option<u32> {
        (6..=40).find(|&l| {
            bkz_block(1u64 << l)
                .map(|b| self.lattice_exponent * b as f64 >= self.security_bits as f64)
                .unwrap_or(false)
        })
    }

    /// The proximity radius of an assumption, or `None` when it does not apply.
    pub fn delta(&self, a: SecurityAssumption) -> Option<f64> {
        let rho = self.rate();
        let heights_ok = self.log_n >= 1 && self.log_n <= self.two_adicity;
        let beta_h = (self.log_n as f64 - 1.0) / 2.0; // every level proved: 2^{2 beta} >= n/2
        let d = match a {
            SecurityAssumption::UniqueDecoding => (1.0 - rho) / 2.0,
            SecurityAssumption::JohnsonBound => 1.0 - rho.sqrt() - rho.sqrt() / 20.0,
            SecurityAssumption::HeightsConditional => {
                if !heights_ok {
                    return None;
                }
                1.0 - rho - beta_h / self.field_bits
            }
            SecurityAssumption::HeightsProtected => {
                if !heights_ok {
                    return None;
                }
                let lp = self.first_protected_level()? as f64;
                let beta_p = (lp - 1.0) / 2.0; // heights cover every level below 2^lp
                1.0 - rho - beta_h.min(beta_p) / self.field_bits
            }
        };
        if d > 0.0 { Some(d) } else { None }
    }

    /// Queries so that the query phase contributes at most `2^-lambda`:
    /// `ceil((lambda - pow_bits) / -log2(1 - delta))`.
    pub fn queries(&self, a: SecurityAssumption) -> Option<usize> {
        let d = self.delta(a)?;
        let bits = (self.security_bits.saturating_sub(self.pow_bits)) as f64;
        Some((bits / -(1.0 - d).log2()).ceil() as usize)
    }

    /// Commit-phase security in bits under (G0′) at radius `delta`: `ext * b + commit_pow_bits`
    /// minus `log2` of the bad challenges summed over the FRI rounds, `n_i * Gamma_per` per round.
    pub fn g0_commit_bits(&self, delta: f64) -> f64 {
        let g = 1.0 - self.rate() - delta;
        let n = 1u64 << self.log_n;
        let mut gamma = 1.0f64;
        let mut big_n = 2u64;
        while (big_n as f64) <= 2.0 / g + 1e-12 && big_n <= n {
            let x = (1.0 - delta) * big_n as f64;
            gamma = gamma
                .max(binomial(big_n, x.floor() as u64))
                .max(binomial(big_n, x.ceil() as u64));
            big_n *= 2;
        }
        let rounds: f64 = (0..self.log_n.saturating_sub(self.log_blowup))
            .map(|i| (1u64 << (self.log_n - i)) as f64)
            .sum();
        self.ext_degree as f64 * self.field_bits + self.commit_pow_bits as f64
            - (rounds * gamma).max(1.0).log2()
    }

    /// Commit-phase bits for a conditional regime; `None` for the proved ones (their commit
    /// term is computed by the existing tooling and is not modelled here).
    pub fn commit_bits(&self, a: SecurityAssumption) -> Option<f64> {
        match a {
            SecurityAssumption::HeightsConditional | SecurityAssumption::HeightsProtected => {
                Some(self.g0_commit_bits(self.delta(a)?))
            }
            _ => None,
        }
    }

    /// A conditional regime is usable only when its radius exceeds the Johnson setting and its
    /// commit phase meets the security target.
    pub fn admissible(&self, a: SecurityAssumption) -> bool {
        if Self::is_proved(a) {
            return self.delta(a).is_some();
        }
        match (self.delta(a), self.delta(SecurityAssumption::JohnsonBound), self.commit_bits(a)) {
            (Some(h), Some(j), Some(c)) => h > j && c >= self.security_bits as f64,
            _ => false,
        }
    }

    /// Whether an assumption is proved for every line (no named hypothesis).
    pub fn is_proved(a: SecurityAssumption) -> bool {
        a.assumptions().is_empty()
    }

    /// The proved assumption with the fewest queries: Johnson.
    pub fn recommend(&self) -> (SecurityAssumption, f64, usize) {
        self.recommend_allowing(&[])
    }

    /// The admissible assumption with the fewest queries among the proved ones and those
    /// explicitly `allowed` by the caller.
    pub fn recommend_allowing(&self, allowed: &[SecurityAssumption]) -> (SecurityAssumption, f64, usize) {
        let mut best = SecurityAssumption::JohnsonBound;
        for &a in allowed {
            if !Self::is_proved(a)
                && self.admissible(a)
                && self.queries(a).unwrap() < self.queries(best).unwrap()
            {
                best = a;
            }
        }
        (best, self.delta(best).unwrap(), self.queries(best).unwrap())
    }

    /// FRI parameters for [`crate::fri::prove`] under the recommended proved assumption.
    pub fn params(&self) -> crate::fri::Params {
        self.params_allowing(&[])
    }

    /// FRI parameters allowing the listed conditional assumptions.
    pub fn params_allowing(&self, allowed: &[SecurityAssumption]) -> crate::fri::Params {
        crate::fri::Params {
            log_blowup: self.log_blowup,
            num_queries: self.recommend_allowing(allowed).2,
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use diamantane::field::{BabyBear, Goldilocks};
    use SecurityAssumption::*;

    const ALL: [SecurityAssumption; 2] = [HeightsConditional, HeightsProtected];

    fn custom(field_bits: f64, two_adicity: u32, ext_degree: u32, log_n: u32, log_blowup: u32) -> SecurityConfig {
        SecurityConfig {
            field_bits,
            two_adicity,
            ext_degree,
            log_n,
            log_blowup,
            security_bits: 128,
            pow_bits: 0,
            lattice_exponent: 0.292,
            commit_pow_bits: 0,
        }
    }

    #[test]
    fn proved_regimes_carry_no_assumptions() {
        assert!(SecurityConfig::is_proved(UniqueDecoding) && SecurityConfig::is_proved(JohnsonBound));
        assert_eq!(HeightsConditional.assumptions().len(), 1);
        assert_eq!(HeightsProtected.assumptions().len(), 2);
    }

    #[test]
    fn first_protected_level_classical_and_quantum() {
        let c = SecurityConfig::for_field::<Goldilocks>(3, 20, 1, 128, 0);
        assert_eq!(c.first_protected_level(), Some(10)); // d = 1024, 2^133
        let q = SecurityConfig { lattice_exponent: 0.265, ..c };
        assert_eq!(q.first_protected_level(), Some(11)); // d = 2048 against quantum sieving
    }

    #[test]
    fn goldilocks_cubic() {
        let c = SecurityConfig::for_field::<Goldilocks>(3, 20, 1, 128, 0);
        assert_eq!(c.two_adicity, 32);
        assert!((c.delta(HeightsConditional).unwrap() - 0.3516).abs() < 1e-4);
        assert_eq!(c.queries(HeightsConditional), Some(205));
        assert!((c.delta(HeightsProtected).unwrap() - 0.4297).abs() < 1e-4);
        assert_eq!(c.queries(HeightsProtected), Some(158));
        assert_eq!(c.queries(JohnsonBound), Some(298));
        assert!((c.commit_bits(HeightsProtected).unwrap() - 157.5).abs() < 0.2);
        assert_eq!(c.recommend().0, JohnsonBound);
        assert_eq!(c.params().num_queries, 298);
        assert_eq!(c.recommend_allowing(&[HeightsConditional]).2, 205);
        assert_eq!(c.recommend_allowing(&ALL).0, HeightsProtected);
        assert_eq!(c.params_allowing(&ALL).num_queries, 158);
    }

    #[test]
    fn babybear_quintic_rate_quarter_needs_one_bit_of_commit_grinding() {
        let c = SecurityConfig::for_field::<BabyBear>(5, 20, 2, 128, 0);
        assert!(c.delta(HeightsConditional).unwrap() < c.delta(JohnsonBound).unwrap());
        assert!(!c.admissible(HeightsConditional));
        assert!((c.delta(HeightsProtected).unwrap() - 0.6044).abs() < 1e-4);
        assert_eq!(c.queries(HeightsProtected), Some(96));
        let cb = c.commit_bits(HeightsProtected).unwrap();
        assert!((cb - 127.4).abs() < 0.2, "{cb}");
        assert!(!c.admissible(HeightsProtected));
        assert_eq!(c.recommend_allowing(&ALL).0, JohnsonBound);
        let g = SecurityConfig { commit_pow_bits: 1, ..c };
        assert!(g.admissible(HeightsProtected));
        assert_eq!(g.recommend_allowing(&ALL).0, HeightsProtected);
        assert_eq!(g.recommend_allowing(&ALL).2, 96);
        let sextic = SecurityConfig::for_field::<BabyBear>(6, 20, 2, 128, 0);
        assert!((sextic.commit_bits(HeightsProtected).unwrap() - 158.3).abs() < 0.2);
        assert!(sextic.admissible(HeightsProtected));
    }

    #[test]
    fn koalabear_ef4_line_field_too_small() {
        // KoalaBear p = 2^31 - 2^24 + 1 with a quartic extension: q_line ~ 2^124 < 2^128.
        let p = ((1u64 << 31) - (1u64 << 24) + 1) as f64;
        let c = custom(p.log2(), 24, 4, 20, 1);
        assert!(c.commit_bits(HeightsProtected).unwrap() < 128.0);
        assert!(!c.admissible(HeightsProtected));
        assert_eq!(c.recommend_allowing(&ALL).0, JohnsonBound);
    }

    #[test]
    fn large_field() {
        // BLS12-381 scalar field (254.857 bits, v2 = 32), n = 2^20, rho = 1/2.
        let c = custom(254.857, 32, 1, 20, 1);
        assert_eq!(c.queries(HeightsConditional), Some(143));
        assert_eq!(c.queries(HeightsProtected), Some(135));
        assert_eq!(c.recommend_allowing(&[HeightsConditional]).0, HeightsConditional);
        let top = custom(254.857, 32, 1, 32, 1);
        assert!((top.delta(HeightsConditional).unwrap() - 0.4392).abs() < 1e-4);
        assert!((top.delta(HeightsProtected).unwrap() - 0.4823).abs() < 1e-4);
    }

    #[test]
    fn domain_larger_than_two_adicity_is_rejected() {
        let c = SecurityConfig::for_field::<BabyBear>(5, 28, 1, 128, 0);
        assert_eq!(c.delta(HeightsConditional), None);
        assert_eq!(c.delta(HeightsProtected), None);
        assert_eq!(c.recommend_allowing(&ALL).0, JohnsonBound);
    }
}
