//! FRI parameter selection under proximity regimes, separating what is proved from what is assumed.
//!
//! Deployed Ethereum-facing STARK stacks (Plonky3 and what builds on it) choose the FRI
//! proximity radius `delta` from an assumption enum `{UniqueDecoding, JohnsonBound,
//! CapacityBound}` and derive the query count from it. The capacity setting rests on a
//! conjecture that is now known to be false near capacity. This module keeps the two
//! proved settings and adds [`SecurityAssumption::HeightsConditional`], which is **not**
//! proved for general lines:
//!
//! * Proved (`notes/CONDITIONAL_THEOREM_20261022.md` §9.2 heights theorem with §9.7 exact
//!   shell recursion): for a Reed–Solomon code on a 2-power domain `mu_n` inside a prime
//!   field of `b` bits, the number of `j`-subsets whose first `h` power sums vanish equals
//!   its characteristic-zero value at every level whenever
//!   `delta <= 1 - rho - log2(n/2) / (2b)`. Proved and Lean-checked
//!   (`terminal-lean`, `mcaBadSet_eq_image`): the bad challenges of a line are exactly the
//!   challenges named by its witness sets.
//! * Assumed, named (G0′): that every line's bad challenges are controlled by those set
//!   counts. The corpus reduction (`M.mca_bounded_by_gapped_set_count`) is derived for the
//!   model line `f1 = x^j` only; for a general line a cofactor appears and the count is a
//!   rich-line problem that is open (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §6–7).
//!
//! Under (G0′) the per-round mutual-correlated-agreement error is at most
//! `2^{1/g} * n^tau / q_line`, `g = 1 - rho - delta`, `tau` the reduction's polynomial
//! factor (default 2). `b` is the size of the field that holds the domain; challenges from
//! an extension enlarge `q_line` but not `b`. The radius beats Johnson only when
//! `b > log2(n/2) / (2 (sqrt(rho) - rho))`, about 46 bits at `n = 2^20, rho = 1/2`: never on
//! 31-bit fields at production sizes; on Goldilocks with a cubic extension 17–31 % fewer
//! queries at `n = 2^20 … 2^24`; on 254-bit fields about half (harness
//! `experiments/o026xo_ethereum_fields_proved_delta.py`).
//!
//! [`SecurityConfig::recommend`] uses proved assumptions only; conditional ones must be
//! allowed explicitly through [`SecurityConfig::recommend_allowing`].

use diamantane::field::Field;

/// Which proximity regime the query count is derived from.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum SecurityAssumption {
    /// `delta = (1 - rho) / 2`.
    UniqueDecoding,
    /// `delta = 1 - sqrt(rho) - eta`, `eta = sqrt(rho) / 20` (the deployed Plonky3 setting).
    JohnsonBound,
    /// `delta = 1 - rho - log2(n/2) / (2 b)`. Proved: the set counts equal their
    /// characteristic-zero values at every level (heights plus the exact shell recursion).
    /// Assumed: (G0′), that a general line's bad challenges are controlled by those counts.
    HeightsConditional,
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
    /// The tube reduction's polynomial factor `n^tau`.
    pub tube_exponent: f64,
}

impl SecurityConfig {
    /// A configuration over a concrete base field `F`, with `tau = 2`.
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
            tube_exponent: 2.0,
        }
    }

    /// `rho = 2^-log_blowup`.
    pub fn rate(&self) -> f64 {
        (2.0f64).powi(-(self.log_blowup as i32))
    }

    /// The proximity radius of an assumption, or `None` when it does not apply.
    pub fn delta(&self, a: SecurityAssumption) -> Option<f64> {
        let rho = self.rate();
        match a {
            SecurityAssumption::UniqueDecoding => Some((1.0 - rho) / 2.0),
            SecurityAssumption::JohnsonBound => Some(1.0 - rho.sqrt() - rho.sqrt() / 20.0),
            SecurityAssumption::HeightsConditional => {
                if self.log_n == 0 || self.log_n > self.two_adicity {
                    return None;
                }
                let d = 1.0 - rho - (self.log_n as f64 - 1.0) / (2.0 * self.field_bits);
                if d > 0.0 { Some(d) } else { None }
            }
        }
    }

    /// Queries so that the query phase contributes at most `2^-lambda`:
    /// `ceil((lambda - pow_bits) / -log2(1 - delta))`.
    pub fn queries(&self, a: SecurityAssumption) -> Option<usize> {
        let d = self.delta(a)?;
        let bits = (self.security_bits.saturating_sub(self.pow_bits)) as f64;
        Some((bits / -(1.0 - d).log2()).ceil() as usize)
    }

    /// Security of the commit phase in the heights regime, in bits:
    /// `ext * b - 1/g - tau * log_n - log2(log_n)` (per-round bound summed over the rounds).
    pub fn heights_commit_bits(&self) -> Option<f64> {
        let d = self.delta(SecurityAssumption::HeightsConditional)?;
        let g = 1.0 - self.rate() - d;
        Some(
            self.ext_degree as f64 * self.field_bits
                - 1.0 / g
                - self.tube_exponent * self.log_n as f64
                - (self.log_n as f64).log2(),
        )
    }

    /// The heights regime is used only when its radius exceeds the Johnson setting and its
    /// commit phase meets the security target.
    pub fn heights_admissible(&self) -> bool {
        match (
            self.delta(SecurityAssumption::HeightsConditional),
            self.delta(SecurityAssumption::JohnsonBound),
            self.heights_commit_bits(),
        ) {
            (Some(h), Some(j), Some(c)) => h > j && c >= self.security_bits as f64,
            _ => false,
        }
    }

    /// Whether an assumption is proved for every line (no named hypothesis).
    pub fn is_proved(a: SecurityAssumption) -> bool {
        matches!(a, SecurityAssumption::UniqueDecoding | SecurityAssumption::JohnsonBound)
    }

    /// The proved assumption with the fewest queries: Johnson.
    pub fn recommend(&self) -> (SecurityAssumption, f64, usize) {
        self.recommend_allowing(&[])
    }

    /// The assumption with the fewest queries among the proved ones and those explicitly
    /// `allowed` by the caller. The heights regime is used only when its radius exceeds the
    /// Johnson setting and its commit phase meets the target. (Johnson's own commit-phase
    /// term is not modelled here.)
    pub fn recommend_allowing(&self, allowed: &[SecurityAssumption]) -> (SecurityAssumption, f64, usize) {
        let a = if allowed.contains(&SecurityAssumption::HeightsConditional) && self.heights_admissible() {
            SecurityAssumption::HeightsConditional
        } else {
            SecurityAssumption::JohnsonBound
        };
        (a, self.delta(a).unwrap(), self.queries(a).unwrap())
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

    #[test]
    fn goldilocks_cubic_uses_heights_only_when_allowed() {
        let c = SecurityConfig::for_field::<Goldilocks>(3, 20, 1, 128, 0);
        assert_eq!(c.two_adicity, 32);
        let h = c.delta(SecurityAssumption::HeightsConditional).unwrap();
        assert!((h - 0.3516).abs() < 1e-4, "{h}");
        assert_eq!(c.queries(SecurityAssumption::HeightsConditional), Some(205));
        assert_eq!(c.queries(SecurityAssumption::JohnsonBound), Some(298));
        assert!((c.heights_commit_bits().unwrap() - 140.9).abs() < 0.2);
        assert_eq!(c.recommend().0, SecurityAssumption::JohnsonBound);
        assert_eq!(c.params().num_queries, 298);
        let allow = [SecurityAssumption::HeightsConditional];
        assert_eq!(c.recommend_allowing(&allow).0, SecurityAssumption::HeightsConditional);
        assert_eq!(c.params_allowing(&allow).num_queries, 205);
        assert!(!SecurityConfig::is_proved(SecurityAssumption::HeightsConditional));
    }

    #[test]
    fn babybear_quintic_keeps_johnson_at_production_size() {
        let c = SecurityConfig::for_field::<BabyBear>(5, 20, 1, 128, 0);
        let h = c.delta(SecurityAssumption::HeightsConditional).unwrap();
        let j = c.delta(SecurityAssumption::JohnsonBound).unwrap();
        assert!(h < j, "{h} {j}");
        assert_eq!(c.recommend().0, SecurityAssumption::JohnsonBound);
        assert_eq!(c.recommend().2, 298);
    }

    #[test]
    fn babybear_small_domain_fails_commit_budget() {
        // delta_H beats Johnson at n = 2^12, rho = 1/4, but the commit phase is 121 bits < 128.
        let c = SecurityConfig::for_field::<BabyBear>(5, 12, 2, 128, 0);
        assert!(c.delta(SecurityAssumption::HeightsConditional).unwrap()
            > c.delta(SecurityAssumption::JohnsonBound).unwrap());
        assert!(c.heights_commit_bits().unwrap() < 128.0);
        assert!(!c.heights_admissible());
    }

    #[test]
    fn large_field_halves_the_queries() {
        // BLS12-381 scalar field (254.857 bits, v2 = 32), n = 2^20, rho = 1/2.
        let c = SecurityConfig {
            field_bits: 254.857,
            two_adicity: 32,
            ext_degree: 1,
            log_n: 20,
            log_blowup: 1,
            security_bits: 128,
            pow_bits: 0,
            tube_exponent: 2.0,
        };
        assert_eq!(c.queries(SecurityAssumption::HeightsConditional), Some(143));
        assert_eq!(c.recommend_allowing(&[SecurityAssumption::HeightsConditional]).0,
                   SecurityAssumption::HeightsConditional);
        // n = 2^32: delta_H = 0.4392 (the prize instance).
        let top = SecurityConfig { log_n: 32, ..c };
        assert!((top.delta(SecurityAssumption::HeightsConditional).unwrap() - 0.4392).abs() < 1e-4);
    }

    #[test]
    fn domain_larger_than_two_adicity_is_rejected() {
        let c = SecurityConfig::for_field::<BabyBear>(5, 28, 1, 128, 0);
        assert_eq!(c.delta(SecurityAssumption::HeightsConditional), None);
        assert!(!c.heights_admissible());
    }
}
