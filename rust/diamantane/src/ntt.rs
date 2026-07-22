//! Iterative radix-2 number-theoretic transform over `mu_n subset F_p^x`.
//!
//! The forward NTT evaluates a coefficient vector at the powers of a primitive
//! `n`-th root of unity `omega` (`n` a power of two); the inverse recovers the
//! coefficients. This is the `O(n log n)` FFT butterfly on the smooth domain — the
//! same butterfly whose existence is "the price of FFT-friendliness" that the paper
//! studies, and the workhorse shared by both artifacts.

use crate::field::Field;

/// In-place bit-reversal permutation of `a` (length must be a power of two).
fn bit_reverse<F: Field>(a: &mut [F]) {
    let n = a.len();
    let mut j = 0usize;
    for i in 1..n {
        let mut bit = n >> 1;
        while j & bit != 0 {
            j ^= bit;
            bit >>= 1;
        }
        j ^= bit;
        if i < j {
            a.swap(i, j);
        }
    }
}

/// Core decimation-in-time butterfly. `root` is a primitive `n`-th root of unity for
/// the forward transform, or its inverse for the backward transform.
fn ntt_core<F: Field>(a: &mut [F], root: F) {
    let n = a.len();
    debug_assert!(n.is_power_of_two());
    bit_reverse(a);

    let mut len = 2usize;
    while len <= n {
        // w_len is a primitive len-th root of unity: root^{n/len}.
        let w_len = root.pow((n / len) as u64);
        let half = len / 2;
        let mut i = 0;
        while i < n {
            let mut w = F::one();
            for k in 0..half {
                let u = a[i + k];
                let v = a[i + k + half].mul(w);
                a[i + k] = u.add(v);
                a[i + k + half] = u.sub(v);
                w = w.mul(w_len);
            }
            i += len;
        }
        len <<= 1;
    }
}

/// Forward NTT: interpret `a` as coefficients and overwrite it with the evaluations
/// `a(omega^i)` on `mu_n`, where `omega` is a fixed primitive `n`-th root of unity.
/// `a.len()` must be a power of two not exceeding the field's two-adicity.
pub fn ntt<F: Field>(a: &mut [F]) {
    let n = a.len();
    if n <= 1 {
        return;
    }
    assert!(n.is_power_of_two(), "NTT length must be a power of two");
    let bits = n.trailing_zeros();
    let root = F::two_adic_root(bits);
    ntt_core(a, root);
}

/// Inverse NTT: the exact inverse of [`ntt`]. Overwrites evaluations on `mu_n` with
/// the coefficient vector.
pub fn intt<F: Field>(a: &mut [F]) {
    let n = a.len();
    if n <= 1 {
        return;
    }
    assert!(n.is_power_of_two(), "NTT length must be a power of two");
    let bits = n.trailing_zeros();
    let root = F::two_adic_root(bits).inv();
    ntt_core(a, root);
    let n_inv = F::from_u64(n as u64).inv();
    for x in a.iter_mut() {
        *x = x.mul(n_inv);
    }
}

/// Evaluate the polynomial with coefficients `coeffs` (low degree first) at a single
/// point `x` by Horner's rule.
pub fn horner<F: Field>(coeffs: &[F], x: F) -> F {
    let mut acc = F::zero();
    for &c in coeffs.iter().rev() {
        acc = acc.mul(x).add(c);
    }
    acc
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::field::{BabyBear, Goldilocks};

    fn roundtrip<F: Field>(log_n: u32) {
        let n = 1usize << log_n;
        let mut state = 0xdead_beef_0000_0001u64 ^ (n as u64);
        let mut next = || {
            state ^= state << 13;
            state ^= state >> 7;
            state ^= state << 17;
            state
        };
        let coeffs: Vec<F> = (0..n).map(|_| F::from_u64(next())).collect();
        let mut work = coeffs.clone();
        ntt(&mut work);

        // spot-check a few evaluations against Horner on the domain.
        let omega = F::two_adic_root(log_n);
        for &idx in &[0usize, 1, 2, n / 2, n - 1] {
            if idx >= n {
                continue;
            }
            let x = omega.pow(idx as u64);
            assert_eq!(work[idx], horner(&coeffs, x), "eval mismatch at {idx}");
        }

        intt(&mut work);
        assert_eq!(work, coeffs, "ntt/intt roundtrip");
    }

    #[test]
    fn ntt_roundtrip_goldilocks() {
        for log_n in 1..=12 {
            roundtrip::<Goldilocks>(log_n);
        }
    }

    #[test]
    fn ntt_roundtrip_babybear() {
        for log_n in 1..=12 {
            roundtrip::<BabyBear>(log_n);
        }
    }
}
