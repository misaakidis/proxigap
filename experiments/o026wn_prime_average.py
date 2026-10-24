"""o026wn: statistics over primes, orbits and lattices -- what averaging proves (notes/CONDITIONAL_THEOREM_20261022.md 9.9).

Objects.  K_v = Q(zeta_{N_v}), N_v = 2^v, d = N_v/2 = [K_v : Q]; a ternary element T = sum_{e<d} t_e zeta^e, t_e in {0, +-1}, of
weight s; N(T) = prod_{k odd < d} |T(zeta^k)|^2 (one factor per conjugate pair); nu_p(T) = number of odd k with sigma_k(T) in a fixed
degree-one prime above p.  (U) at (N_v, p) at the prize ratio: nu_p(T) < h_o = d/64 for every pair-free T.

Claims.
  1. [P] Heights.  sum_sigma |sigma(T)|^2 = d s (trace form), so N(T) <= s^(d/2) <= d^(d/2) and, for b-bit primes,
         sum_p nu_p(T) <= (d/2) log2(d)/b,     #{p : nu_p(T) >= d/64} <= floor(32 log2(d)/b).
     At b = 255: one prime per T for d <= 2^15, two for d <= 2^23, three at the prize conductor d = 2^31.  Asserted.
  2. [D] Dirichlet law for the norm.  With E_k = |T(zeta^k)|^2 / s, Parseval forces sum_k E_k = d/2 exactly; modelling (E_k) as
     (d/2) Dirichlet(1,...,1) (exponentials conditioned on Parseval) gives, in nats, n = d/2,
         E[ln N(T)] = n ln s - gamma n + 1/2 + O(1/n),       Var[ln N(T)] = (pi^2/6 - 1) n + O(1),
     against (pi^2/6) n for independent exponentials (the constraint removes exactly the variance of the common scale).
  3. [M] Monte Carlo, 4000 random +-1 polynomials (s = d) per conductor, seed 1, d = 128, 256, 512:
         |mean - closed form| < 1.5 bits (standard error 0.3), sd within 12 % of sqrt((pi^2/6 - 1) d/2)/ln 2 and below 0.75 of the
         independent-exponential value, and at d = 512 the fraction of T with N(T) >= r^8 = 2^2040 (the (U) threshold at conductor
         1024 for a 255-bit prime) exceeds 0.98 (measured 0.996; mean 2091.1 vs 2091.5, sd 18.5 vs 18.5).
     Consequence [D]: the heights' charge of (U)-failures to large-norm T is vacuous at conductor 1024.
  4. [D] Non-divergence constant.  A ternary vector has coefficient norm^2 <= d while the Gaussian heuristic for the index-p^(h_o)
     sublattice a_W of Z^d gives lambda_1^2 ~ (d/2 pi e) p^(2 h_o/d); the ratio is 2 pi e 2^(-255/32) = 1/14.7, so lambda_1 >= GH/3.83
     for every a_W suffices for B.  Asserted to three digits.
  5. [D] Recurrence threshold.  Dirichlet's theorem returns all N phases of the dilation orbit within 1/4 of 0 at some 1 <= c <= 4^N;
     this is below the period p only for N <= b/2 = 127 at b = 255, i.e. conductor 128 and below, inside the heights' reach (512).

Runtime: about 5 s.
"""
import math
import numpy as np

G = 0.5772156649015329
LN2 = math.log(2)


def heights_primes_per_T(d, b=255):
    return math.floor(32 * math.log2(d) / b)


def dirichlet_mean_bits(d, s):
    n = d // 2
    return (n * math.log(s) - G * n + 0.5) / LN2


def dirichlet_sd_bits(d):
    n = d // 2
    return math.sqrt((math.pi ** 2 / 6 - 1) * n) / LN2


def sample(d, n_samples, rng):
    T = rng.choice([-1.0, 1.0], size=(n_samples, d))
    F = np.fft.fft(T, n=2 * d, axis=1)[:, 1:d:2]  # odd k < d: one embedding per conjugate pair
    return np.log2(np.abs(F) ** 2).sum(axis=1)


def main():
    # 1. heights: primes per T in the prize range
    assert all(heights_primes_per_T(2 ** v) == 1 for v in range(9, 16))
    assert all(heights_primes_per_T(2 ** v) == 2 for v in range(16, 24))
    assert all(heights_primes_per_T(2 ** v) == 3 for v in range(24, 32))
    # 4. non-divergence constant
    ratio = 2 * math.pi * math.e * 2 ** (-255 / 32)
    assert abs(1 / math.sqrt(ratio) - 3.83) < 0.005, 1 / math.sqrt(ratio)
    assert abs(1 / ratio - 14.7) < 0.05, 1 / ratio
    # 5. recurrence threshold
    assert max(N for N in range(1, 300) if 4 ** N <= 2 ** 255) == 127
    # 2 + 3. Dirichlet law for the norm, Monte Carlo
    rng = np.random.default_rng(1)
    for d in (128, 256, 512):
        L = sample(d, 4000, rng)
        m, sd = dirichlet_mean_bits(d, d), dirichlet_sd_bits(d)
        indep = math.sqrt((math.pi ** 2 / 6) * d / 2) / LN2
        assert abs(L.mean() - m) < 1.5, (d, L.mean(), m)
        assert abs(L.std() / sd - 1) < 0.12, (d, L.std(), sd)
        assert L.std() < 0.75 * indep, (d, L.std(), indep)
        frac = (L >= 255 * d / 64).mean()
        if d == 512:
            assert frac > 0.98, frac
        print(f"d={d}: mean {L.mean():.1f} (closed form {m:.1f}) sd {L.std():.1f} (closed form {sd:.1f}, "
              f"independent {indep:.1f}) fraction N(T) >= 2^(255d/64): {frac:.3f}  AM-GM max {d / 2 * math.log2(d):.0f}")
    print("o026wn: prime-average bounds, the Dirichlet norm law, the non-divergence and recurrence constants verified")


if __name__ == "__main__":
    main()
