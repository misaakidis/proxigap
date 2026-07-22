//! Finite-field arithmetic for the two artifacts.
//!
//! The evaluation domains are the smooth multiplicative subgroups `mu_n subset F_p^x`
//! (`n` a power of two, `n | p - 1`). Everything downstream — the NTT, the Diamantane
//! syndrome compressor, and the Crystalline decimation tower — is generic over the
//! [`Field`] trait, so the same code runs over any FFT-friendly prime.
//!
//! Two fields are provided, matching the paper's deployed-field ledger:
//!
//! * [`Goldilocks`]  `p = 2^64 - 2^32 + 1`, two-adicity 32 — native on 64-bit CPUs.
//! * [`BabyBear`]    `p = 2^31 - 2^27 + 1`, two-adicity 27 — the standard 31-bit STARK
//!   field, good on 32-bit CPUs and 4-per-lane SIMD.

use core::fmt::Debug;

/// A prime field with a smooth (2-adic) multiplicative subgroup.
///
/// Elements are stored canonically in `[0, MODULUS)`; [`Field::to_u64`] always returns
/// the canonical representative and equality is exact.
pub trait Field: Copy + Clone + PartialEq + Eq + Debug + Default {
    /// The prime modulus `p`.
    const MODULUS: u64;
    /// Two-adicity `v_2(p - 1)`: the largest `k` with `2^k | p - 1`, i.e. the largest
    /// power-of-two multiplicative subgroup `mu_{2^k}` available.
    const TWO_ADICITY: u32;
    /// A multiplicative generator of `F_p^x` (order exactly `p - 1`).
    const GENERATOR: u64;
    /// `ceil(log2 p)` — the number of bits one field element occupies. Used by the
    /// Diamantane size accounting.
    const BITS: u32;

    /// Reduce an arbitrary `u64` into the field.
    fn from_u64(x: u64) -> Self;
    /// The canonical representative in `[0, MODULUS)`.
    fn to_u64(self) -> u64;

    fn add(self, rhs: Self) -> Self;
    fn sub(self, rhs: Self) -> Self;
    fn mul(self, rhs: Self) -> Self;
    fn neg(self) -> Self;

    #[inline]
    fn zero() -> Self {
        Self::from_u64(0)
    }
    #[inline]
    fn one() -> Self {
        Self::from_u64(1)
    }
    #[inline]
    fn is_zero(self) -> bool {
        self.to_u64() == 0
    }

    /// Square-and-multiply exponentiation.
    fn pow(self, mut exp: u64) -> Self {
        let mut base = self;
        let mut acc = Self::one();
        while exp > 0 {
            if exp & 1 == 1 {
                acc = acc.mul(base);
            }
            base = base.mul(base);
            exp >>= 1;
        }
        acc
    }

    /// Multiplicative inverse via Fermat's little theorem, `a^{p-2}`.
    /// Panics on zero.
    fn inv(self) -> Self {
        assert!(!self.is_zero(), "inverse of zero");
        self.pow(Self::MODULUS - 2)
    }

    /// A primitive `2^bits`-th root of unity, i.e. a generator of `mu_{2^bits}`.
    ///
    /// Requires `bits <= TWO_ADICITY`.
    fn two_adic_root(bits: u32) -> Self {
        assert!(
            bits <= Self::TWO_ADICITY,
            "requested 2^{bits} root exceeds two-adicity {}",
            Self::TWO_ADICITY
        );
        let exp = (Self::MODULUS - 1) >> bits;
        Self::from_u64(Self::GENERATOR).pow(exp)
    }
}

// ============================================================================
// Goldilocks:  p = 2^64 - 2^32 + 1
// ============================================================================

/// The Goldilocks field, `p = 2^64 - 2^32 + 1`, two-adicity 32.
#[derive(Copy, Clone, PartialEq, Eq, Default)]
pub struct Goldilocks(u64);

impl Debug for Goldilocks {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        write!(f, "Gl({})", self.0)
    }
}

const GL_P: u64 = 0xFFFF_FFFF_0000_0001; // 2^64 - 2^32 + 1
const GL_EPSILON: u64 = 0xFFFF_FFFF; // 2^32 - 1  (note p = 2^64 - EPSILON)

impl Goldilocks {
    /// Reduce a full 128-bit product modulo `p`, exploiting `2^64 ≡ 2^32 - 1` and
    /// `2^96 ≡ -1 (mod p)`. Returns a value in `[0, 2^64)` congruent to `x`; the
    /// result may be non-canonical and is canonicalized by [`Goldilocks::canonicalize`].
    #[inline]
    fn reduce128(x: u128) -> u64 {
        let x_lo = x as u64;
        let x_hi = (x >> 64) as u64;
        let x_hi_hi = x_hi >> 32; // top 32 bits: weight 2^96 ≡ -1
        let x_hi_lo = x_hi & GL_EPSILON; // next 32 bits: weight 2^64 ≡ EPSILON

        // subtract the 2^96 part (≡ -1)
        let (mut t0, borrow) = x_lo.overflowing_sub(x_hi_hi);
        if borrow {
            // wrapping added 2^64 ≡ EPSILON, correct by subtracting EPSILON
            t0 = t0.wrapping_sub(GL_EPSILON);
        }
        // add the 2^64 part times EPSILON (32-bit * 32-bit fits in 64 bits)
        let t1 = x_hi_lo.wrapping_mul(GL_EPSILON);
        let (mut res, carry) = t0.overflowing_add(t1);
        if carry {
            res = res.wrapping_add(GL_EPSILON);
        }
        res
    }

    #[inline]
    fn canonicalize(x: u64) -> u64 {
        if x >= GL_P {
            x - GL_P
        } else {
            x
        }
    }
}

impl Field for Goldilocks {
    const MODULUS: u64 = GL_P;
    const TWO_ADICITY: u32 = 32;
    const GENERATOR: u64 = 7;
    const BITS: u32 = 64;

    #[inline]
    fn from_u64(x: u64) -> Self {
        Goldilocks(Self::canonicalize(x))
    }
    #[inline]
    fn to_u64(self) -> u64 {
        self.0
    }
    #[inline]
    fn add(self, rhs: Self) -> Self {
        let s = self.0 as u128 + rhs.0 as u128;
        Goldilocks(if s >= GL_P as u128 {
            (s - GL_P as u128) as u64
        } else {
            s as u64
        })
    }
    #[inline]
    fn sub(self, rhs: Self) -> Self {
        // a - b = a + (p - b)
        self.add(rhs.neg())
    }
    #[inline]
    fn neg(self) -> Self {
        Goldilocks(if self.0 == 0 { 0 } else { GL_P - self.0 })
    }
    #[inline]
    fn mul(self, rhs: Self) -> Self {
        let prod = self.0 as u128 * rhs.0 as u128;
        Goldilocks(Self::canonicalize(Self::reduce128(prod)))
    }
}

// ============================================================================
// BabyBear:  p = 2^31 - 2^27 + 1
// ============================================================================

/// The BabyBear field, `p = 2^31 - 2^27 + 1 = 15 * 2^27 + 1`, two-adicity 27.
#[derive(Copy, Clone, PartialEq, Eq, Default)]
pub struct BabyBear(u64);

impl Debug for BabyBear {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        write!(f, "Bb({})", self.0)
    }
}

const BB_P: u64 = 0x7800_0001; // 2^31 - 2^27 + 1 = 2013265921

impl Field for BabyBear {
    const MODULUS: u64 = BB_P;
    const TWO_ADICITY: u32 = 27;
    const GENERATOR: u64 = 31;
    const BITS: u32 = 31;

    #[inline]
    fn from_u64(x: u64) -> Self {
        BabyBear(x % BB_P)
    }
    #[inline]
    fn to_u64(self) -> u64 {
        self.0
    }
    #[inline]
    fn add(self, rhs: Self) -> Self {
        let s = self.0 + rhs.0; // both < p < 2^31, sum < 2^32
        BabyBear(if s >= BB_P { s - BB_P } else { s })
    }
    #[inline]
    fn sub(self, rhs: Self) -> Self {
        BabyBear(if self.0 >= rhs.0 {
            self.0 - rhs.0
        } else {
            self.0 + BB_P - rhs.0
        })
    }
    #[inline]
    fn neg(self) -> Self {
        BabyBear(if self.0 == 0 { 0 } else { BB_P - self.0 })
    }
    #[inline]
    fn mul(self, rhs: Self) -> Self {
        // product < 2^62, fits in u64
        BabyBear((self.0 * rhs.0) % BB_P)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn is_primitive_root<F: Field>() -> bool {
        // GENERATOR must have multiplicative order exactly p - 1: check that raising it
        // to (p-1)/q is not 1 for each prime q dividing p - 1.
        let order = F::MODULUS - 1;
        let g = F::from_u64(F::GENERATOR);
        // factor p-1 by trial division (small prime factors suffice here)
        let mut m = order;
        let mut primes = Vec::new();
        let mut d = 2u64;
        while d * d <= m {
            if m % d == 0 {
                primes.push(d);
                while m % d == 0 {
                    m /= d;
                }
            }
            d += 1;
        }
        if m > 1 {
            primes.push(m);
        }
        primes.iter().all(|&q| g.pow(order / q) != F::one())
    }

    #[test]
    fn generators_are_primitive() {
        assert!(is_primitive_root::<Goldilocks>(), "Goldilocks generator");
        assert!(is_primitive_root::<BabyBear>(), "BabyBear generator");
    }

    fn field_axioms<F: Field>() {
        let a = F::from_u64(123456789);
        let b = F::from_u64(987654321);
        let c = F::from_u64(555555555);
        // commutativity, associativity, distributivity
        assert_eq!(a.add(b), b.add(a));
        assert_eq!(a.mul(b), b.mul(a));
        assert_eq!(a.add(b).add(c), a.add(b.add(c)));
        assert_eq!(a.mul(b).mul(c), a.mul(b.mul(c)));
        assert_eq!(a.mul(b.add(c)), a.mul(b).add(a.mul(c)));
        // additive/multiplicative identities and inverses
        assert_eq!(a.add(F::zero()), a);
        assert_eq!(a.mul(F::one()), a);
        assert_eq!(a.sub(a), F::zero());
        assert_eq!(a.add(a.neg()), F::zero());
        assert_eq!(a.mul(a.inv()), F::one());
        // (a-b)+b = a
        assert_eq!(a.sub(b).add(b), a);
    }

    #[test]
    fn axioms_hold() {
        field_axioms::<Goldilocks>();
        field_axioms::<BabyBear>();
    }

    #[test]
    fn goldilocks_mul_matches_u128_reference() {
        // deterministic pseudo-random cross-check of the fast reduction against the
        // obviously-correct u128 remainder.
        let mut state = 0x1234_5678_9abc_def0u64;
        let mut next = || {
            state ^= state << 13;
            state ^= state >> 7;
            state ^= state << 17;
            state
        };
        let p = GL_P as u128;
        for _ in 0..200_000 {
            let a = next() % GL_P;
            let b = next() % GL_P;
            let fast = Goldilocks::from_u64(a).mul(Goldilocks::from_u64(b)).to_u64();
            let refv = ((a as u128 * b as u128) % p) as u64;
            assert_eq!(fast, refv, "a={a} b={b}");
        }
    }

    #[test]
    fn roots_of_unity_have_correct_order() {
        fn check<F: Field>(bits: u32) {
            let w = F::two_adic_root(bits);
            let n = 1u64 << bits;
            // w^n = 1
            assert_eq!(w.pow(n), F::one());
            // w^{n/2} = -1  (primitive, not a lower-order root)
            assert_eq!(w.pow(n / 2), F::one().neg());
        }
        for bits in 1..=20 {
            check::<Goldilocks>(bits);
            check::<BabyBear>(bits);
        }
    }
}
