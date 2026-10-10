"""o026hc -- what trigonometry can and cannot do for the five-point certificate (framework section 63).

Angles theta_k = k pi / n (x_k = zeta_{2n}^k), half-differences a_ij = (theta_i - theta_j)/2, half-sums b_ij = (theta_i + theta_j)/2.
Claims.
  (1) [P] classical / [T]: the Vandermonde of the real coordinates is a product of sines, eta_i - eta_j = -4 sin a_ij sin b_ij, with
          v(2 sin a_ij) = v(2 cos a_ij) = E_ij (the chord; the cosine too, since v_2(Delta + n) = v_2(Delta)) and v(2 sin b_ij) = v(2 cos b_ij) = 2 for chiral
          points ((k_i + k_j)/2 odd), so the five-point floor n + E + 20 is the trigonometric product formula; tan a_ij, cot a_ij, tan b_ij, cot b_ij are units.
  (2) [T] no half-angle product is the unit: for the named configurations at levels 32 and 64, G_5 / (2 Vand(eta) * c) with c any of
          prod tan a, prod cot a, prod tan b, prod cot b, prod tan a tan b, prod cot a tan b, prod tan a cot b agrees with a root of unity to exactly
          the same depth (6, 12 or 14) as G_5 / (2 Vand(eta)) itself: the antisymmetric unit of section 59 is not a trigonometric product.
  (3) [T] the Fourier side (Theorem C): v(G) = n * content + Lucas order of the odd coefficient pattern.  Level 32, all 1792 five-point
          configurations: (|pattern|, order, E) is (4, 20, 64) 1024 times, (8, 28, 72) 512 times, (2, 4, 80) 256 times.  For E = 64 the pattern is
          {+-m} + {0, n/2} with m in {2, 6}, the support of (1 + i)(zeta^m + zeta^-m): the certificate modulo 2^{content+1} is a product of two
          chords, (1 + i) of depth n/2 = 16 and a chord of depth 4, order 16 + 4 = 20.  For E = 80 the pattern is a single chord {a, b} with
          v(1 + zeta^{b-a}) = 4 and content 4.  Modulo 2 every element of Z[zeta] is a power of the uniformiser u = zeta + 1 times a unit, and
          u^ord = prod over the binary digits of ord of the chords (1 + zeta^{2^j}): the Fourier-side statement is the u-adic order of the
          certificate modulo 2^{content+1}, a finite computation per configuration whose uniformity is the open problem.
Runtime: about 30 s.
"""
import itertools
import math
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gy_parity_law import divide, prod_pairs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def root_depth(C, r):
    best = -1
    for j in range(2 * C.n):
        d = C.val(C.sub(r, C.mono(j)))
        best = max(best, 10 ** 6 if d is None else d)
    return best


def claims_12(n, ks):
    C = Cyc(n)
    I = C.mono(n // 2)
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    G = C.G(list(ks))
    V = C.scal(2, prod_pairs(C, eta, -1))
    S = {}
    for i, j in itertools.combinations(range(5), 2):
        da, sb = (ks[i] - ks[j]) // 2, (ks[i] + ks[j]) // 2
        S[(i, j, "sa")] = C.mul(C.scal(-1, I), C.sub(C.mono(da), C.mono(-da)))
        S[(i, j, "ca")] = C.add(C.mono(da), C.mono(-da))
        S[(i, j, "sb")] = C.mul(C.scal(-1, I), C.sub(C.mono(sb), C.mono(-sb)))
        S[(i, j, "cb")] = C.add(C.mono(sb), C.mono(-sb))
        E_ij = 2 ** v2((ks[i] - ks[j]) % (2 * n))
        assert C.val(S[(i, j, "sa")]) == C.val(S[(i, j, "ca")]) == E_ij and C.val(S[(i, j, "sb")]) == C.val(S[(i, j, "cb")]) == 2, (ks, i, j)
        assert C.sub(eta[i], eta[j]) == C.scal(-1, C.mul(S[(i, j, "sa")], S[(i, j, "sb")])), "claim 1 product formula"
    base = root_depth(C, [int(f) for f in divide(C, G, V)])
    assert C.val(G) == n + energy(ks, n) + 20
    for combo in (("sa", "ca"), ("ca", "sa"), ("sb", "cb"), ("cb", "sb"), ("sa", "ca", "sb", "cb"), ("ca", "sa", "sb", "cb"), ("sa", "ca", "cb", "sb")):
        num, den = C.mono(0), C.mono(0)
        for i, j in itertools.combinations(range(5), 2):
            for t in range(0, len(combo), 2):
                num = C.mul(num, S[(i, j, combo[t])])
                den = C.mul(den, S[(i, j, combo[t + 1])])
        r = divide(C, C.mul(G, den), C.mul(V, num))
        assert all(f.denominator == 1 for f in r)
        assert root_depth(C, [int(f) for f in r]) == base, ("claim 2", ks, combo)
    return base


def claim_3():
    n = 32
    C = Cyc(n)
    from collections import Counter
    stats = Counter()
    for ks in itertools.combinations(range(1, 64, 4), 5):
        if len({k % n for k in ks}) < 5:
            continue
        c_e = C.G(list(ks))
        g = 0
        for x in c_e:
            g = math.gcd(g, x)
        c = v2(g)
        M = [e for e in range(n) if (c_e[e] >> c) & 1]
        ordk = min(k for k in range(n) if sum(1 for e in M if (k & ~e) == 0) % 2 == 1)
        E = energy(ks, n)
        assert n * c + ordk == C.val(c_e) == n + E + 20
        stats[(len(M), ordk, E)] += 1
        if E == 64:
            m = min(M)
            assert m in (2, 6) and sorted(M) == sorted({x % n for x in (m, n - m, m + n // 2, n - m + n // 2)}), (ks, M)
        if E == 80:
            a, b = M
            assert c == 4 and C.val(C.add(C.mono(0), C.mono(b - a))) == 4, (ks, M)
    assert stats == {(4, 20, 64): 1024, (8, 28, 72): 512, (2, 4, 80): 256}, stats
    return dict(stats)


if __name__ == "__main__":
    import time

    t0 = time.time()
    depths = {}
    for n, confs in ((32, ((1, 5, 9, 13, 17), (5, 13, 17, 41, 57), (13, 37, 41, 53, 61))), (64, ((9, 13, 25, 53, 93), (13, 21, 29, 57, 109)))):
        for ks in confs:
            depths[(n, ks)] = claims_12(n, ks)
    assert set(depths.values()) == {6, 12, 14}, depths
    print(f"(1)-(2) product formula for the Vandermonde holds; no half-angle tan/cot product improves on it: residual depths {depths}")
    print(f"(3) level 32 odd patterns (|M|, order, E): {claim_3()}; E = 64 pattern = support of (1+i)(zeta^m + zeta^-m), m in {{2, 6}}; E = 80 a single chord of depth 4 with content 4")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
