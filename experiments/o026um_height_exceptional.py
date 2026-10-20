#!/usr/bin/env python3
"""
o026um — the height lemma and the exceptional prime sets of the structured attacks (round note §178).

Runtime: about 2 s.  Pure Python + numpy; no field arithmetic, no sampling.

Claims encoded (status tags as in the round note):

(1) Height lemma [P], checked numerically at N = 16, 32 on 200 random coefficient vectors each:
    for alpha in Z[zeta_N] with power-basis coefficient vector c (length N/2), the power basis is trace-orthogonal, so
        sum_sigma |sigma(alpha)|^2 = (N/2) * ||c||^2      (exact, checked to 1e-6 relative),
    and by AM-GM  log2 |Norm(alpha)| <= (N/4) * log2 ||c||^2  (checked, never violated).
    Consequence: a nonzero alpha with ||c||^2 <= Q lies in at most floor((N/4) log2 Q / b) degree-one prime ideals of norm >= 2^b.

(2) E_fam for the antipodal-pair family at (N, a) = (256, 2) [P] modulo PNT in progressions [D]:
    values gamma = e_1(Y), differences in the box {-2..2}^82 x {-1,0,1}^2, so Q = 82*4 + 2 = 330,
    log2 |Norm| <= 64 * log2 330 = 535.44, at most 2 prime ideals of norm >= 2^252 per nonzero box element,
    (5^82 * 9 - 1)/2 = 2^192.57 box elements up to sign, hence
        |E_fam ∩ [2^252, 2^256)| <= 2^193.57,
    against ~ 2^229.45 primes p ≡ 1 (mod 2^20) in [2^252, 2^256) (x/(phi(q) ln x), [D]): density <= 2^-35.9.
    Per octave b: density(b) <= floor(535.44/b) * 2^192.57 * 2^19 * b ln 2 / 2^b; nontrivial (< 1) from b = 220,
    = 2^-32.0 at b = 252, 2^-35.0 at b = 255.  The attack needs 3^82 >= 2^-128 p, i.e. p < 3^82 * 2^128 = 2^257.97.
    Outside E_fam the 3^82 values are pairwise distinct modulo every degree-one prime above p, for every identification of zeta.

(3) Markov form at (256, 3) [P | count]: with t' = 126 the Klein-four-group ratio gamma = alpha/beta has a chord-product
    numerator of house <= 2^126 and a dipole-sum denominator of house <= 126 (proved bounds, not sampled), so the cross term
    alpha_i beta_j - alpha_j beta_i has house <= 2 * 2^126 * 126 = 2^133.98 and log2 |Norm| <= 128 * 133.98 = 17149.5,
    hence lies in at most 68 prime ideals of norm >= 2^252.  Given >= 2^128 distinct characteristic-zero values, take 2^128 of them:
    a prime at which fewer than half stay distinct has >= 2^127 colliding pairs; Markov over the 2^225.55 admissible primes of
    the octave [2^252, 2^253) gives a fraction <= 2^128 * 68 / 2^225.55 = 2^-91.5 of bad primes (the note's 2^-81.2 was weaker
    and rested on a sampled house bound; this one does not).  Nothing here certifies the named prime r.

(4) E_lin (the linear-type layer-2 stratum, round note §401-§402 of the framework): its list sizes are not reconstructible from the
    repository text, so no number is asserted; its density claim 2^-139 stays [D] (owed: the lists with their sizes and heights).

The prize is not proved.
"""
import math
import numpy as np

rng = np.random.default_rng(20261020)


def check_height_lemma(N, trials=200):
    deg = N // 2
    odd = np.arange(1, N, 2)                       # Galois group of Q(zeta_N)/Q
    powers = np.arange(deg)
    emb = np.exp(2j * np.pi * np.outer(odd, powers) / N)   # sigma_s(zeta^i)
    worst_gap = -math.inf
    for _ in range(trials):
        c = rng.integers(-3, 4, size=deg).astype(float)
        if not c.any():
            continue
        vals = emb @ c
        lhs = float(np.sum(np.abs(vals) ** 2))
        rhs = deg * float(c @ c)
        assert abs(lhs - rhs) <= 1e-6 * rhs, (N, lhs, rhs)
        log2norm = float(np.sum(np.log2(np.abs(vals))))
        bound = (N / 4) * math.log2(float(c @ c))
        assert log2norm <= bound + 1e-6, (N, log2norm, bound)
        worst_gap = max(worst_gap, log2norm - bound)
    return worst_gap


def primes_in(lo_exp, hi_exp, q_exp=20):
    """PNT in progressions [D]: number of p ≡ 1 (mod 2^q_exp) in [2^lo_exp, 2^hi_exp), log2."""
    x_hi, x_lo = 2.0 ** hi_exp, 2.0 ** lo_exp
    mid_ln = math.log(2) * (lo_exp + hi_exp) / 2
    count = (x_hi - x_lo) / (2.0 ** (q_exp - 1) * mid_ln)
    return math.log2(count)


def main():
    # (1)
    for N in (16, 32):
        gap = check_height_lemma(N)
        print(f"height lemma N={N}: trace identity exact, AM-GM slack >= {-gap:.3f} bits over the trials (never violated)")

    # (2) E_fam at (256, 2)
    N = 256
    s_pairs, s_single = 82, 2
    Q = s_pairs * 4 + s_single * 1
    assert Q == 330
    log2norm = (N / 4) * math.log2(Q)
    assert abs(log2norm - 535.44) < 0.01
    log2boxes = math.log2((5 ** s_pairs * 3 ** s_single - 1) / 2)
    assert abs(log2boxes - 192.57) < 0.01
    per_elem = int(log2norm // 252)
    assert per_elem == 2
    log2E = log2boxes + math.log2(per_elem)
    log2P = primes_in(252, 256)
    assert abs(log2P - 229.45) < 0.02, log2P
    density = log2E - log2P
    assert -35.95 < density < -35.85, density
    print(f"E_fam(256,2): Q={Q}, log2|Norm|<={log2norm:.2f}, boxes 2^{log2boxes:.2f}, <= {per_elem} primes each,"
          f" admissible primes 2^{log2P:.2f}, density <= 2^{density:.2f}")
    first_nontrivial = None
    for b in range(200, 260):
        k = int(log2norm // b)
        d = math.log2(k) + log2boxes + 19 + math.log2(b * math.log(2)) - b if k else -math.inf
        if first_nontrivial is None and d < 0:
            first_nontrivial = b
        if b in (252, 255):
            print(f"  octave b={b}: density <= 2^{d:.2f}")
            assert (b == 252 and abs(d + 32.0) < 0.05) or (b == 255 and abs(d + 35.0) < 0.05), (b, d)
    assert first_nontrivial == 220, first_nontrivial
    range_exp = 82 * math.log2(3) + 128
    assert abs(range_exp - 257.97) < 0.01
    print(f"  nontrivial from octave b={first_nontrivial}; attack range p < 2^{range_exp:.2f}")

    # (3) Markov form at (256, 3)
    t_prime = 126
    log2house_cross = 1 + t_prime + math.log2(t_prime)
    assert abs(log2house_cross - 133.98) < 0.01
    log2norm_cross = 128 * log2house_cross
    k = int(log2norm_cross // 252)
    assert k == 68, k
    log2P_oct = 252 - 19 - math.log2(252 * math.log(2))
    assert abs(log2P_oct - 225.55) < 0.02
    frac = 128 + math.log2(k) - log2P_oct
    assert -91.6 < frac < -91.4, frac
    print(f"Markov(256,3): cross-term house 2^{log2house_cross:.2f}, <= {k} primes per pair, octave primes 2^{log2P_oct:.2f},"
          f" bad-prime fraction <= 2^{frac:.2f} given 2^128 distinct values (improves 2^-81.2; house bound proved)")
    print("E_lin: not asserted (list sizes not on file) — stays [D].")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
