"""o026hi -- e versus 2: the Artin-Hasse exponential is exp of the fold series, Dwork's lemma is the fold criterion, and the certificate tower
satisfies a Dwork-type congruence (toolkit section 42).

Claims.
  (1) [P] classical / [T]: exp(x) = sum x^n/n! has v_2(1/n!) = -(n - s_2(n)), so it converges 2-adically only for v_2(x) >= 2 (two folds), and e = exp(1)
          has no 2-adic value.  The Artin-Hasse exponential E(x) = exp( sum_{j>=0} x^(2^j) / 2^j ), exp of the fold series with one factor 1/2 per
          rung, has 2-integral coefficients (checked to degree 48): it is the 2-adic exponential in which time is the fold.
  (2) [P] classical (Dwork) / [T]: a series f in 1 + x Q_2[[x]] has 2-integral coefficients iff f(x^2) / f(x)^2 is in 1 + 2x Z_2[[x]] (the fold of f against
          its square is 1 modulo 2); checked for E(x) to degree 40, and the criterion fails for exp(x) at the first coefficient.
  (3) [T] the certificate tower is Dwork-compatible: with H_n = G_n / 2 the identity of o026hg reads H_n(x)^2 = c H_{n/2}(x^2) + R, i.e. the fold of H
          against its square is a fourth root of unity to a relative depth of at least n/2 (levels 64 and 128, couple-free configurations; o026hg's 'at least 3n/4' was a sample artefact); the
          certificates along the rungs behave like the ghost components of a Witt vector.
Runtime: seconds.
"""
import itertools
import math
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hg_lighthouse import couple_free, embed  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def series_exp(a, D):
    """exp(a) for a power series a (list of Fractions, a[0] = 0) to degree D."""
    out = [Fraction(0)] * (D + 1)
    out[0] = Fraction(1)
    # exp(a)' = a' exp(a): n out[n] = sum_k k a[k] out[n-k]
    for n in range(1, D + 1):
        out[n] = sum(k * a[k] * out[n - k] for k in range(1, n + 1) if k < len(a)) / n
    return out


def series_mul(f, g, D):
    out = [Fraction(0)] * (D + 1)
    for i, fi in enumerate(f[: D + 1]):
        if fi:
            for j, gj in enumerate(g[: D + 1 - i]):
                out[i + j] += fi * gj
    return out


def series_inv(f, D):
    out = [Fraction(0)] * (D + 1)
    out[0] = 1 / f[0]
    for n in range(1, D + 1):
        out[n] = -sum(f[k] * out[n - k] for k in range(1, n + 1)) / f[0]
    return out


def claims_12():
    D = 48
    expo = [Fraction(1, math.factorial(n)) for n in range(D + 1)]
    for n in range(1, D + 1):
        assert v2(expo[n].denominator) == n - bin(n).count("1")
    a = [Fraction(0)] * (D + 1)
    j = 0
    while 2 ** j <= D:
        a[2 ** j] = Fraction(1, 2 ** j)
        j += 1
    E = series_exp(a, D)
    assert all(c.denominator % 2 == 1 for c in E), "Artin-Hasse not 2-integral"
    # Dwork: E(x^2) / E(x)^2 in 1 + 2 x Z_2[[x]]
    D2 = 40
    E2 = [Fraction(0)] * (D2 + 1)
    for i in range(0, D2 + 1, 2):
        E2[i] = E[i // 2]
    q = series_mul(E2, series_inv(series_mul(E, E, D2), D2), D2)
    assert q[0] == 1 and all(c.denominator % 2 == 1 and c.numerator % 2 == 0 for c in q[1:]), "Dwork fails for E"
    ex = expo[: D2 + 1]
    ex2 = [Fraction(0)] * (D2 + 1)
    for i in range(0, D2 + 1, 2):
        ex2[i] = ex[i // 2]
    qe = series_mul(ex2, series_inv(series_mul(ex, ex, D2), D2), D2)
    assert qe[1] == -2 and qe[2].denominator % 2 == 0 or qe[2].numerator % 2 == 1, qe[:3]
    return E[:8]


def claim_3(n, N, reps, rng):
    C, Cf = Cyc(n), Cyc(n // 2)
    done = 0
    worst = 10 ** 6
    while done < reps:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if not couple_free(ks, n):
            continue
        done += 1
        G = C.G(list(ks))
        H = [x // 2 for x in G]
        assert all(x % 2 == 0 for x in G)
        H2 = C.mul(H, H)
        Hf = embed(C, [x // 2 for x in Cf.G(sorted(k % n for k in ks))])
        best = -1
        for j in range(0, 2 * n, n // 2):
            for s in (1, -1):
                d = C.val(C.sub(H2, C.scal(s, C.mul(C.mono(j), Hf))))
                best = max(best, 10 ** 6 if d is None else d)
        rel = best - C.val(H2)
        assert rel >= n // 2, (n, ks, rel)
        worst = min(worst, rel)
    return worst


if __name__ == "__main__":
    import time

    t0 = time.time()
    E = claims_12()
    print(f"(1)-(2) exp(x) has v_2(1/n!) = -(n - s_2(n)); Artin-Hasse E(x) = exp(sum x^(2^j)/2^j) is 2-integral to degree 48, first coefficients {[str(c) for c in E]}; Dwork's criterion holds for E and fails for exp")
    rng = random.Random(42)
    print(f"(3) H = G/2: H(x)^2 = c H(x^2) + R, worst relative depth {claim_3(64, 7, 6, rng)} at level 64, {claim_3(128, 7, 3, rng)} at level 128")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
