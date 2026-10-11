"""o026kz -- fold time and the three exponentials: a root of unity is e^(i pi k/n) at infinity, (1 + pi)^k at 2 and g^(k (p-1)/2n) mod p, i.e. the
angle's binary string read from the top, from the bottom and not at all; along fold time the 2-adic share of the norm of H = G/2 is conserved
while the archimedean budget halves with the degree, so every fold chain dies before the budget runs out (framework note section 160).

Claims.
  (1) [P] Euler's identity at the three places.  With pi = zeta - 1, exactly zeta^k = (1 + pi)^k = sum_s C(k, s) pi^s (the 2-adic Euler formula:
          the exponent k is the angle, the binomial series is the exponential; mod 2 Lucas keeps s ⊆ k, the square-wave model of sections 154, 156),
          and (1 + pi)^n = -1 like e^(i pi) = -1 and like g^((p-1)/2) = -1 for a primitive root g mod p (p = 257, n = 64).  Checked.
  (2) [P] The angle's binary string is read from opposite ends.  At 2 the size of zeta^k - 1 is set by the lowest bit, v(zeta^k - 1) = 2^v2(k), and
          the fold k -> 2k appends a zero bit at the bottom, v(zeta^(2k) - 1) = 2 v(zeta^k - 1) (depth doubles, |2|_2 = 1/2); at infinity
          |zeta^k - 1| = 2|sin(pi k / 2n)| is set by the top bits and the fold forgets the top bit (the Bernoulli shift, |2|_inf = 2); mod p the fold
          is squaring in F_p^x, a permutation of the odd part (|2|_p = 1), with no sizes.  Checked at 2.
  (3) [T] Fold time and the product formula.  For H_j = G(x^(2^j))/2 in its own field Q(zeta_(2 n_j)), n_j = n / 2^j, the 2-adic share
          V_j = v_2(N(H_j)) (= own-level depth) is conserved along the chain (the octave rule read in own units), while the archimedean
          log2 |N(H_j)| = V_j + (odd primes, the prize prime among them) shrinks with the degree.  Level 64: (21, 97, 41, 45, 49, 57, 125) has V = 108
          at levels 64 and 32, archimedean 452.66 and 226.30 bits (7.07 per conjugate both times), death at 16; (5, 13, 25, 97, 101, 53, 125) has
          V = 92, archimedean 328.43 and 124.70, death at 16 (scratch run foldtime.py also at 128: three chains, V = 108, 92, 164 conserved).
  (4) [P] Hence V <= n_j log2 sup|H| at every level the chain reaches (H_j is a nonzero algebraic integer): the conserved 2-adic share must fit
          in a budget that halves per fold, so every chain dies (meets a seed) by level V / log2 sup|H| (sup|G_7| about 2^28.6, section 127); with
          the measured per-conjugate averages (4 to 11 bits) instead of the sup, the predicted and observed death levels agree on the samples.
  (5) [M] The Haar average of log2 |G/2| on the torus (the Mahler measure, the archimedean budget per conjugate of a generic orbit) is about 1.6 bits
          for five points and 4.5 bits for seven (200,000 samples); chiral Galois orbits sample cluster subtori and average more.
Runtime: about 3 s.  The prize is not proved.
"""
import sys
import time
from math import comb

import mpmath as mp

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def arch_log2_norm(C, vec, j):
    n = C.n
    tot = mp.mpf(0)
    for a in range(1, 2 * n, 2):
        w = mp.exp(1j * mp.pi * a / n)
        tot += mp.log(abs(mp.fsum(c * w ** e for e, c in enumerate(vec) if c)), 2)
    return tot / 2 ** j


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    pi_ = C.sub(C.mono(1), C.mono(0))
    for k in (5, 37, 93, n):
        s, pw = [0] * n, C.mono(0)
        for j in range(k + 1):
            s = C.add(s, C.scal(comb(k, j), pw))
            pw = C.mul(pw, pi_)
        assert s == C.mono(k)
    assert C.mono(n) == C.scal(-1, C.mono(0))
    assert all((comb(37, s) % 2 == 1) == (s & 37 == s) for s in range(38))
    p = 257
    g = 3
    assert pow(g, (p - 1) // 2, p) == p - 1
    r = pow(g, (p - 1) // (2 * n), p)
    assert pow(r, n, p) == p - 1
    print(f"(1) zeta^k = (1 + pi)^k exactly; (1 + pi)^n = -1, e^(i pi) = -1, g^((p-1)/2) = -1 mod {p}; Lucas keeps s ⊆ k [{time.time() - t0:.0f} s]")
    v2 = lambda x: (x & -x).bit_length() - 1
    for k in range(1, n):
        d = C.val(C.sub(C.mono(k), C.mono(0)))
        assert d == 2 ** v2(k)
        if v2(k) < 6:
            assert C.val(C.sub(C.mono(2 * k), C.mono(0))) == 2 * d
    print(f"(2) v(zeta^k - 1) = 2^v2(k) (the lowest bit); the fold appends a zero bit and doubles the depth [{time.time() - t0:.0f} s]")
    mp.mp.dps = 50
    for ks, V0, arch in (([21, 97, 41, 45, 49, 57, 125], 108, (452.66, 226.30)), ([5, 13, 25, 97, 101, 53, 125], 92, (328.43, 124.70))):
        for j in range(3):
            G = C.G([(k << j) % (2 * n) for k in ks])
            nj = n >> j
            if j == 2:
                assert not any(G)  # death at level 16
                continue
            V = C.val(G) // 2 ** j - nj
            A = float(arch_log2_norm(C, G, j)) - nj
            assert V == V0 and abs(A - arch[j]) < 0.01 and A >= V, (ks, j, V, A)
    print(f"(3) two level-64 chains: 2-adic share V conserved (108, 92), archimedean budget halves, death at level 16 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
