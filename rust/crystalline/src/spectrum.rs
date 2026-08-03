//! Spectral instrumentation for the decimation tower — "crystallography" of a layer.
//!
//! A layer is an evaluation vector on `mu_m`. Its **spectrum** is the coefficient vector
//! recovered by the inverse NTT: `f = sum_r c_r x^r`, so `c_r` is the amplitude at
//! frequency `r`. Reading the tower this way makes the fold visible as what the program's
//! vocabulary calls *peeling one frequency layer per decimation step*:
//!
//! * the honest rate-`1/8` codeword has `c_r = 0` for all `r >= m/8` — a **lit band**
//!   occupying the rate-sized fraction of the frequency axis, and an exactly dark
//!   high-frequency region (**systematic absences**, in the same crystallographic sense
//!   `diamantane`'s condensate lemma uses);
//! * a codeword corrupted well beyond the correction radius lights the whole axis —
//!   **diffuse scattering**, the melt.
//!
//! ## Intensity
//!
//! There is no absolute value on `F_p`, so an intensity has to be *chosen*. We use the
//! canonical centered lift: represent `c` by the integer in `(-p/2, p/2]`, divide by `p`,
//! and square — see [`intensity`]. It lies in `[0, 1/4]`, is comparable across fields, and
//! (the load-bearing property) vanishes **exactly** on the zero coefficient. The magnitude
//! within the lit band is therefore speckle from a pseudorandom lift, not a physical
//! amplitude; the support is the structural signal.
//!
//! Nothing here participates in proving or verifying: this module only measures.

use diamantane::field::Field;
use diamantane::ntt;

/// The spectrum of an evaluation vector on `mu_m`: its NTT coefficient vector, low
/// frequency first. `evals.len()` must be a power of two.
pub fn spectrum<F: Field>(evals: &[F]) -> Vec<F> {
    let mut coeffs = evals.to_vec();
    ntt::intt(&mut coeffs);
    coeffs
}

/// The centered representative of a field element as an `f64` in `(-p/2, p/2]`.
///
/// The subtraction is done in integers before the conversion: `p` itself is not exactly
/// representable in `f64` for 64-bit Goldilocks, so `v as f64 - p as f64` would cancel to
/// zero near the top of the range.
pub fn centered<F: Field>(c: F) -> f64 {
    let v = c.to_u64();
    if v > F::MODULUS / 2 {
        -((F::MODULUS - v) as f64)
    } else {
        v as f64
    }
}

/// Normalized intensity `|f_hat(r)|^2` of one spectral coefficient: the square of the
/// centered representative divided by `p`. In `[0, 1/4]`, and zero exactly when `c` is.
pub fn intensity<F: Field>(c: F) -> f64 {
    let u = centered(c) / F::MODULUS as f64;
    u * u
}

/// Per-frequency intensities of an evaluation vector: [`spectrum`] then [`intensity`].
pub fn intensities<F: Field>(evals: &[F]) -> Vec<f64> {
    spectrum(evals).into_iter().map(intensity).collect()
}

/// The `v_2`-shell of frequency `r` inside a layer of length `m` (a power of two).
///
/// For `r > 0` this is the 2-adic valuation `v_2(r)`; the DC coefficient `r = 0` is given
/// its own top shell `log2(m)`, so the shells partition `0..m` into `log2(m) + 1` classes.
pub fn shell(r: usize, m: usize) -> u32 {
    debug_assert!(m.is_power_of_two() && r < m);
    if r == 0 {
        m.trailing_zeros()
    } else {
        r.trailing_zeros()
    }
}

/// Number of shells of a layer of length `m`: `log2(m) + 1`.
pub fn num_shells(m: usize) -> usize {
    m.trailing_zeros() as usize + 1
}

/// Cardinality of each `v_2`-shell of a layer of length `m`: shell `j < log2(m)` holds the
/// `m / 2^{j+1}` odd multiples of `2^j`, and the top shell holds `r = 0` alone.
pub fn shell_sizes(m: usize) -> Vec<usize> {
    let k = m.trailing_zeros() as usize;
    let mut sizes: Vec<usize> = (0..k).map(|j| m >> (j + 1)).collect();
    sizes.push(1);
    sizes
}

/// The layer tomogram row: total intensity per `v_2`-shell, index `j = 0 ..= log2(m)`.
pub fn shell_energies(ints: &[f64]) -> Vec<f64> {
    let m = ints.len();
    let mut out = vec![0.0f64; num_shells(m)];
    for (r, &i) in ints.iter().enumerate() {
        out[shell(r, m) as usize] += i;
    }
    out
}

/// Number of nonzero coefficients per `v_2`-shell — the occupancy counterpart of
/// [`shell_energies`], insensitive to the choice of lift.
pub fn shell_occupancy<F: Field>(spec: &[F]) -> Vec<usize> {
    let m = spec.len();
    let mut out = vec![0usize; num_shells(m)];
    for (r, c) in spec.iter().enumerate() {
        if !c.is_zero() {
            out[shell(r, m) as usize] += 1;
        }
    }
    out
}

/// One past the highest nonzero frequency — the observed degree bound, i.e. the **band
/// edge**. Zero for the all-zero spectrum.
pub fn band_edge<F: Field>(spec: &[F]) -> usize {
    for (r, c) in spec.iter().enumerate().rev() {
        if !c.is_zero() {
            return r + 1;
        }
    }
    0
}

/// Fraction of frequencies carrying nonzero amplitude — the **lit fraction** of the layer.
pub fn lit_fraction<F: Field>(spec: &[F]) -> f64 {
    let nz = spec.iter().filter(|c| !c.is_zero()).count();
    nz as f64 / spec.len() as f64
}

/// One downsampled bin of a layer's frequency axis.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Bin {
    /// First frequency in the bin (inclusive).
    pub lo: usize,
    /// Last frequency in the bin (exclusive).
    pub hi: usize,
    /// Mean intensity over the bin.
    pub mean: f64,
    /// Largest intensity in the bin.
    pub max: f64,
    /// Fraction of frequencies in the bin with nonzero amplitude.
    pub nonzero_frac: f64,
}

/// Downsample a layer's per-frequency intensities into at most `bins` equal bins (fewer
/// when the layer is shorter than `bins`). Binning averages away the lift's speckle and
/// leaves the band structure.
///
/// Panics if `bins == 0` or the layer is empty.
pub fn bin_intensities(ints: &[f64], bins: usize) -> Vec<Bin> {
    assert!(bins > 0 && !ints.is_empty(), "empty binning");
    let m = ints.len();
    let bins = bins.min(m);
    let width = m / bins;
    let mut out = Vec::with_capacity(bins);
    for b in 0..bins {
        let lo = b * width;
        let hi = if b + 1 == bins { m } else { lo + width };
        let slice = &ints[lo..hi];
        let sum: f64 = slice.iter().sum();
        let max = slice.iter().copied().fold(0.0f64, f64::max);
        let nz = slice.iter().filter(|&&i| i > 0.0).count();
        out.push(Bin {
            lo,
            hi,
            mean: sum / slice.len() as f64,
            max,
            nonzero_frac: nz as f64 / slice.len() as f64,
        });
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::fri::{layer_tower, Params, DEFAULT_LOG_BLOWUP};
    use diamantane::field::{BabyBear, Goldilocks};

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

    /// The honest codeword is lit exactly on the rate-sized band, and every folded layer
    /// keeps that band: the fold peels one frequency layer per decimation step.
    #[test]
    fn honest_band_is_the_rate_fraction_at_every_layer() {
        let log_n = 12u32;
        let cw = honest_codeword::<BabyBear>(log_n, 0xC0FFEE);
        for (r, layer) in layer_tower(&cw, Params::default()).iter().enumerate() {
            let m = layer.len();
            let spec = spectrum(layer);
            let edge = band_edge(&spec);
            assert!(edge <= m >> DEFAULT_LOG_BLOWUP, "layer {r}: band edge {edge} > m/8");
            assert!(
                lit_fraction(&spec) <= 1.0 / 8.0 + 1e-12,
                "layer {r}: lit fraction exceeds the rate"
            );
            // the high-frequency region is exactly dark (systematic absence)
            let ints = intensities(layer);
            for (f, &i) in ints.iter().enumerate().skip(m >> DEFAULT_LOG_BLOWUP) {
                assert_eq!(i, 0.0, "layer {r}: frequency {f} outside the band is lit");
            }
        }
    }

    /// Corruption well beyond the correction radius fills the dark region: diffuse
    /// scattering, at every layer of the tower.
    #[test]
    fn corruption_fills_the_dark_region() {
        let log_n = 12u32;
        let n = 1usize << log_n;
        let mut cw = honest_codeword::<Goldilocks>(log_n, 0xBADC0DE);
        let mut rng = Rng(0x777);
        for _ in 0..(n / 16) {
            let idx = (rng.next() as usize) % n;
            cw[idx] = cw[idx].add(Goldilocks::from_u64(rng.next() | 1));
        }
        for (r, layer) in layer_tower(&cw, Params::default()).iter().enumerate() {
            let spec = spectrum(layer);
            assert!(
                lit_fraction(&spec) > 0.9,
                "layer {r}: corrupted layer should be broadly lit"
            );
        }
    }

    /// A full coset of `mu_{n/8}` (Diamantane's condensate block) is spectrally supported
    /// on the multiples of `n/8` only — the systematic absences the syndrome cannot see.
    #[test]
    fn condensate_coset_lives_on_the_absence_lattice() {
        let n = 1usize << 10;
        let block = n / 8;
        let mut evals = vec![BabyBear::zero(); n];
        for (i, e) in evals.iter_mut().enumerate() {
            if i % 8 == 3 {
                *e = BabyBear::one();
            }
        }
        let spec = spectrum(&evals);
        for (r, c) in spec.iter().enumerate() {
            assert_eq!(
                c.is_zero(),
                r % block != 0,
                "frequency {r} on the wrong side of the absence lattice"
            );
        }
    }

    #[test]
    fn shells_partition_the_frequency_axis() {
        for log_m in 1..12u32 {
            let m = 1usize << log_m;
            let sizes = shell_sizes(m);
            assert_eq!(sizes.len(), num_shells(m));
            assert_eq!(sizes.iter().sum::<usize>(), m);
            let mut counted = vec![0usize; num_shells(m)];
            for r in 0..m {
                counted[shell(r, m) as usize] += 1;
            }
            assert_eq!(counted, sizes);
        }
    }

    #[test]
    fn tomogram_conserves_energy() {
        let cw = honest_codeword::<BabyBear>(9, 11);
        let ints = intensities(&cw);
        let total: f64 = ints.iter().sum();
        let shells: f64 = shell_energies(&ints).iter().sum();
        assert!((total - shells).abs() <= 1e-9 * total.max(1.0));
    }

    #[test]
    fn intensity_is_zero_only_on_zero_and_binning_is_faithful() {
        assert_eq!(intensity(BabyBear::zero()), 0.0);
        assert!(intensity(BabyBear::one()) > 0.0);
        assert!(intensity(Goldilocks::one().neg()) > 0.0);
        // the centered lift is symmetric: c and -c have equal intensity.
        let c = BabyBear::from_u64(12345);
        assert!((intensity(c) - intensity(c.neg())).abs() < 1e-18);

        let ints = vec![1.0, 0.0, 0.0, 3.0];
        let bins = bin_intensities(&ints, 2);
        assert_eq!(bins.len(), 2);
        assert_eq!(bins[0].mean, 0.5);
        assert_eq!(bins[0].max, 1.0);
        assert_eq!(bins[0].nonzero_frac, 0.5);
        assert_eq!(bins[1].hi, 4);
        assert_eq!(bins[1].mean, 1.5);
        // asking for more bins than frequencies yields one bin per frequency.
        assert_eq!(bin_intensities(&ints, 16).len(), 4);
    }
}
