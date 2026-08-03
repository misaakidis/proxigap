//! The **tree basis**: Haar multiresolution on the fold's own pairing.
//!
//! The corpus fold pairs antipodal positions, `(fold c)(y) = c(y) + c(y + m/2)`, and B7
//! records its spectral action `DFT(fold c)(r) = c_hat(2r)` — one factor-2 **redshift** per
//! step. That pairing is exactly a **Haar scaling step**: the sums are the coarse field the
//! next layer sees, the differences are the layer that is peeled. So the binary tree over
//! the domain carries a Haar multiresolution whose scales are the fold's own time steps,
//! and (on a tree) the per-scale Haar decomposition plays the role the spherical harmonics
//! play on a sphere: **per-scale Haar power is the tree's angular power spectrum**.
//!
//! Two exact facts this module implements and tests:
//!
//! * `c(y) - c(y + m/2) = 2 * sum_{r odd} c_hat(r) omega^{ry}`, so the scale-`k` detail
//!   vector vanishes **exactly** when the `v_2(r) = k - 1` shell of
//!   [`crate::spectrum`] is extinct — the tree basis and the frequency basis see the same
//!   layers.
//! * iterating the scaling step to the end leaves one number, `sum_i c(i)` — the **monopole**,
//!   which is the plain fold's terminal object.
//!
//! The angular coordinate of the tree's boundary is the **bit-reversed** index
//! ([`tree_arc`]): the fold pairs positions differing in the top bit, so bit reversal makes
//! siblings adjacent and every layer's cells are exactly the dyadic arcs of the boundary
//! circle. Measurement only; nothing here proves or verifies.

use diamantane::field::Field;

use crate::spectrum::intensity;

/// One Haar/fold step: `(scaling, detail)` with
/// `scaling[y] = v[y] + v[y + m/2]` (the plain fold) and `detail[y] = v[y] - v[y + m/2]`.
///
/// Panics unless `v.len()` is a power of two greater than 1.
pub fn haar_step<F: Field>(v: &[F]) -> (Vec<F>, Vec<F>) {
    let m = v.len();
    assert!(m > 1 && m.is_power_of_two(), "Haar step needs a power of two");
    let half = m / 2;
    let mut scaling = Vec::with_capacity(half);
    let mut detail = Vec::with_capacity(half);
    for y in 0..half {
        scaling.push(v[y].add(v[y + half]));
        detail.push(v[y].sub(v[y + half]));
    }
    (scaling, detail)
}

/// The full Haar multiresolution of an evaluation vector.
///
/// Returns the detail vectors by scale — index `k - 1` holds scale `k`, of length
/// `m / 2^k`, for `k = 1 ..= log2(m)` — together with the surviving **monopole**
/// `sum_i v[i]`.
pub fn haar_transform<F: Field>(v: &[F]) -> (Vec<Vec<F>>, F) {
    assert!(!v.is_empty() && v.len().is_power_of_two(), "length must be 2^k");
    let mut details = Vec::with_capacity(v.len().trailing_zeros() as usize);
    let mut current = v.to_vec();
    while current.len() > 1 {
        let (scaling, detail) = haar_step(&current);
        details.push(detail);
        current = scaling;
    }
    (details, current[0])
}

/// Invert [`haar_transform`]: rebuild the field from its details and monopole.
///
/// The step is `v[y] = (scaling[y] + detail[y]) / 2`, available because `p` is odd.
pub fn haar_inverse<F: Field>(details: &[Vec<F>], monopole: F) -> Vec<F> {
    let two_inv = F::from_u64(2).inv();
    let mut current = vec![monopole];
    for detail in details.iter().rev() {
        let half = detail.len();
        debug_assert_eq!(current.len(), half);
        let mut next = vec![F::zero(); 2 * half];
        for y in 0..half {
            next[y] = current[y].add(detail[y]).mul(two_inv);
            next[y + half] = current[y].sub(detail[y]).mul(two_inv);
        }
        current = next;
    }
    current
}

/// The redshift of scale `k`: a signal `k` fold steps deep arrives with its frequencies
/// scaled by `2^k` (B7's `c_hat(2r)`, iterated).
pub fn redshift(scale: usize) -> u64 {
    1u64 << scale
}

/// Summed [`intensity`] of a detail vector — the scale's **power**.
pub fn scale_power<F: Field>(detail: &[F]) -> f64 {
    detail.iter().map(|&c| intensity(c)).sum()
}

/// Number of nonzero coefficients in a detail vector: the scale's occupancy, a
/// lift-independent statement about its support.
pub fn scale_occupancy<F: Field>(detail: &[F]) -> usize {
    detail.iter().filter(|c| !c.is_zero()).count()
}

/// The boundary arc of a position: the bit-reversal of `i` within `m`.
///
/// The fold pairs `i` and `i + m/2` — positions differing in the **top** bit — so under bit
/// reversal siblings are adjacent, a layer's cells are the dyadic arcs of the tree's
/// boundary circle, and the arcs of a layer nest exactly inside those of the next layer up.
pub fn tree_arc(i: usize, m: usize) -> usize {
    debug_assert!(m.is_power_of_two() && i < m);
    let bits = m.trailing_zeros();
    let mut out = 0usize;
    for b in 0..bits {
        if i & (1 << b) != 0 {
            out |= 1 << (bits - 1 - b);
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::fri::{layer_tower, Params, DEFAULT_LOG_BLOWUP};
    use crate::spectrum::{shell_energies, intensities, spectrum};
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

    /// The scaling half of the Haar step is the corpus fold, and the transform inverts.
    #[test]
    fn haar_is_the_fold_and_is_invertible() {
        let v = honest_codeword::<Goldilocks>(8, 5);
        let (scaling, detail) = haar_step(&v);
        for y in 0..v.len() / 2 {
            assert_eq!(scaling[y], v[y].add(v[y + v.len() / 2]));
            assert_eq!(detail[y], v[y].sub(v[y + v.len() / 2]));
        }
        let (details, monopole) = haar_transform(&v);
        assert_eq!(details.len(), 8);
        assert_eq!(details[0].len(), 128);
        assert_eq!(details[7].len(), 1);
        assert_eq!(haar_inverse(&details, monopole), v);
    }

    /// The monopole is the sum of the field — the plain fold's terminal object, which for an
    /// evaluation vector is `m * c_hat(0)`.
    #[test]
    fn monopole_is_the_total() {
        let v = honest_codeword::<BabyBear>(9, 21);
        let (_, monopole) = haar_transform(&v);
        let total = v.iter().fold(BabyBear::zero(), |a, &b| a.add(b));
        assert_eq!(monopole, total);
        let c0 = spectrum(&v)[0];
        assert_eq!(monopole, c0.mul(BabyBear::from_u64(v.len() as u64)));
    }

    /// The tree basis and the frequency basis see the same layers: scale `k`'s detail
    /// vanishes exactly when the `v_2 = k - 1` shell is extinct.
    #[test]
    fn scales_match_the_v2_shells() {
        fn check<F: Field>(log_n: u32, v: &[F]) {
            let (details, _) = haar_transform(v);
            let shells = shell_energies(&intensities(v));
            for (k1, detail) in details.iter().enumerate() {
                let empty_scale = scale_occupancy(detail) == 0;
                let extinct_shell = shells[k1] == 0.0;
                assert_eq!(
                    empty_scale, extinct_shell,
                    "log_n={log_n}: scale {} vs shell {k1}",
                    k1 + 1
                );
            }
        }
        // honest: the top three shells are extinct, so the three coarsest scales vanish
        let v = honest_codeword::<BabyBear>(12, 3);
        check(12, &v);
        let (details, _) = haar_transform(&v);
        let k = 12usize;
        for (k1, detail) in details.iter().enumerate() {
            let coarse = k1 + 1 > k - DEFAULT_LOG_BLOWUP as usize;
            assert_eq!(
                scale_occupancy(detail) == 0,
                coarse,
                "scale {} should {}vanish",
                k1 + 1,
                if coarse { "" } else { "not " }
            );
        }
        // corrupted: no scale vanishes
        let mut bad = honest_codeword::<Goldilocks>(12, 9);
        let mut rng = Rng(0x1234);
        for _ in 0..(bad.len() / 16) {
            let i = (rng.next() as usize) % bad.len();
            bad[i] = bad[i].add(Goldilocks::from_u64(rng.next() | 1));
        }
        check(12, &bad);
        let (details, _) = haar_transform(&bad);
        assert!(details.iter().all(|d| scale_occupancy(d) > 0));
    }

    /// A full condensate coset is invisible to every fine scale and appears only in the
    /// three coarsest — exactly the scales the crystal leaves dark.
    #[test]
    fn condensate_coset_lives_in_the_coarsest_scales() {
        let log_n = 12u32;
        let mut v = honest_codeword::<BabyBear>(log_n, 77);
        let honest = v.clone();
        for (i, e) in v.iter_mut().enumerate() {
            if i % 8 == 3 {
                *e = e.add(BabyBear::one());
            }
        }
        let (a, _) = haar_transform(&honest);
        let (b, _) = haar_transform(&v);
        let k = log_n as usize;
        for (k1, (da, db)) in a.iter().zip(b.iter()).enumerate() {
            let coarse = k1 + 1 > k - DEFAULT_LOG_BLOWUP as usize;
            if coarse {
                assert!(scale_occupancy(da) == 0 && scale_occupancy(db) > 0, "scale {}", k1 + 1);
            } else {
                assert_eq!(da, db, "the coset must cancel at scale {}", k1 + 1);
            }
        }
    }

    /// Bit-reversed indexing makes the tree's arcs nest: a layer's cell splits into exactly
    /// the two cells of the layer below it.
    #[test]
    fn tree_arcs_nest() {
        for log_m in 1..10u32 {
            let m = 1usize << log_m;
            let half = m / 2;
            let arcs: Vec<usize> = (0..m).map(|i| tree_arc(i, m)).collect();
            let mut sorted = arcs.clone();
            sorted.sort_unstable();
            sorted.dedup();
            assert_eq!(sorted.len(), m, "bit reversal must be a bijection");
            for j in 0..half {
                assert_eq!(tree_arc(j, m), 2 * tree_arc(j, half));
                assert_eq!(tree_arc(j + half, m), 2 * tree_arc(j, half) + 1);
            }
        }
    }

    /// **The fall's exact statement.** Along the plain corpus fold the ladder shifts by
    /// exactly one scale per step, bit for bit: the details of `fold(c)` are the details of
    /// `c` with the finest scale dropped. Along the FRI `gamma`-fold the *structure* shifts
    /// identically (one scale fewer, the same dark scales) but the amplitudes do not — the
    /// challenge re-randomizes them.
    #[test]
    fn the_ladder_shifts_by_one_scale_per_fold() {
        let log_n = 12u32;
        let cw = honest_codeword::<BabyBear>(log_n, 2024);
        let (leaf, _) = haar_transform(&cw);

        // plain fold: bit-level shift, at every depth
        let mut current = cw.clone();
        for k in 1..=6usize {
            current = haar_step(&current).0;
            let (details, _) = haar_transform(&current);
            assert_eq!(details.len() + k, leaf.len(), "one scale fewer per step");
            for (s, d) in details.iter().enumerate() {
                assert_eq!(d, &leaf[s + k], "plain fold, depth {k}, scale {}", s + 1);
            }
        }

        // FRI fold: the dark-scale pattern shifts exactly, the amplitudes do not
        let tower = layer_tower(&cw, Params::default());
        let dark = |d: &[Vec<BabyBear>]| -> Vec<usize> {
            d.iter()
                .enumerate()
                .filter(|(_, x)| scale_occupancy(x) == 0)
                .map(|(i, _)| i + 1)
                .collect()
        };
        let mut differs = false;
        for (k, layer) in tower.iter().enumerate() {
            let (details, _) = haar_transform(layer);
            let scales = details.len();
            assert_eq!(scales + k, leaf.len(), "FRI tower loses one scale per step");
            // the top three scales are extinct while the band is wider than a point
            if scales > DEFAULT_LOG_BLOWUP as usize {
                assert_eq!(
                    dark(&details),
                    ((scales - DEFAULT_LOG_BLOWUP as usize + 1)..=scales).collect::<Vec<_>>(),
                    "FRI tower, depth {k}: the three coarsest scales must be dark"
                );
            }
            if k > 0 && details.iter().enumerate().any(|(s, d)| d != &leaf[s + k]) {
                differs = true;
            }
        }
        assert!(
            differs,
            "the gamma-fold must not reproduce the plain fold's coefficients"
        );
    }

    /// The redshift ladder: each fold step scales frequencies by 2.
    #[test]
    fn redshift_ladder_is_powers_of_two() {
        assert_eq!(redshift(0), 1);
        assert_eq!(redshift(3), 8);
        assert_eq!(redshift(16), 65536);
        // and the tower's layer lengths halve in step with it
        let v = honest_codeword::<BabyBear>(10, 4);
        for (r, layer) in layer_tower(&v, Params::default()).iter().enumerate() {
            assert_eq!(layer.len() as u64 * redshift(r), v.len() as u64);
        }
    }
}
