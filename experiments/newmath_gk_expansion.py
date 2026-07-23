#!/usr/bin/env python3
"""NEW-MATH Attempt A: THEORY-CHECK script — exact Gauss-sum expansion of F_3,
Stickelberger valuation DP, and the leading-coefficient-cancellation test.

Derivation being verified (notes/newmath_gross_koblitz_snp.md):
  Mellin pair:  M_j(chi) := sum_{t in F_p^x} chibar(t) T_j(t) = g(chibar) g(rho^j chi^2)
                for ALL chi, with the convention g(chi_0) = -1.
  Inversion:    T_j(t) = (1/n) sum_chi chi(t) g(chibar) g(rho^j chi^2),  n = p-1.
  12-Gauss expansion (Plancherel):
    F_3(J;K) = n^{-5} sum_{c1..c6, c1+c2+c3 = c4+c5+c6 (mod n)}
               [prod_{i=1..3} g(chibar_i) g(rho^{j_i} chi_i^2)]
               [prod_{i=4..6} conj( g(chibar_i) g(rho^{k_{i-3}} chi_i^2) )],
    chi_i = chi_1^{c_i} (chi_1 a fixed generator of the character group).
  Stickelberger ledger (chi = omega^{-c} labeling, rho = omega^{-r}, r = n/d):
    per-term pi-valuation V = sum of the 12 indices
      A1_i=(-c_i)%n, A2_i=(r j_i+2c_i)%n  (J-side),
      A3_i=(c_i)%n,  A4_i=(-r k_i-2c_i)%n (K-side);
    LEMMA V == 0 (mod n) on the constraint + sum-resonance;
    LEMMA V = 0 iff all c_i = 0 and J = K = (0,..,0)  => NP classes have V >= n,
    i.e. v_p(F_3^{NP}) >= 1 and p | S_NP.
  DP: V_min(J;K) by min-plus convolution over the constraint group Z/n.
  CANCELLATION TEST: measured v_frakp(F_3) (Teichmuller embedding, exact integers)
    vs V_min/n. Equality everywhere = NO leading-coefficient cancellation
    (the Gross-Koblitz Gamma_p-sum of the minimal stratum is a p-adic unit).

REGISTERED PREDICTIONS (before first run):
  E1: Mellin inversion exact (float check p=13,31, all j,t).
  E2: 12-Gauss expansion reproduces F_3 exactly at p=13, d=3 (several classes).
  E3: brute-force per-term V over all tuples at p=13: V % n == 0 always; V_min >= n
      for NP classes.
  E4: DP V_min/n multiset over classes*embeddings reproduces the measured
      valuation histogram ({1:238, 2:62} at d=3) => zero cancellation anywhere.
"""

import itertools
import math

import numpy as np

from mpmath import mp, mpc, mpf

mp.dps = 45


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def build(p, d):
    """Return (g, T[j][t-1], gauss[c], chi(t) table) with chi_c(g^i)=e(ci/n)."""
    n = p - 1
    g = primitive_root(p)
    zp = [mp.expjpi(mpf(2 * k) / p) for k in range(p)]
    zn = [mp.expjpi(mpf(2 * k) / n) for k in range(n)]
    a_of_i = [pow(g, i, p) for i in range(n)]
    dlog = {a_of_i[i]: i for i in range(n)}
    # T_j
    T = [[mpc(0)] * n for _ in range(d)]
    for tix, t in enumerate(range(1, p)):
        S = [mpc(0)] * d
        for i in range(n):
            a = a_of_i[i]
            S[i % d] += zp[(a + t * a * a) % p]
        for j in range(d):
            T[j][tix] = sum(mp.expjpi(mpf(2 * ((j * m) % d)) / d) * S[m]
                            for m in range(d))
    # Gauss sums g(chi_c) = sum_x chi_c(x) psi(x);  g(chi_0) = -1
    gauss = [mpc(0)] * n
    for c in range(n):
        gauss[c] = sum(zn[(c * i) % n] * zp[a_of_i[i]] for i in range(n))
    assert abs(gauss[0] + 1) < mpf("1e-30")
    return g, T, gauss, dlog, zn


def check_mellin(p, d):
    n = p - 1
    g, T, gauss, dlog, zn = build(p, d)
    r = n // d  # rho := chi_r  (order d)
    worst = mpf(0)
    for j in range(d):
        for tix, t in enumerate(range(1, p)):
            acc = mpc(0)
            for c in range(n):
                # chi_c(t) * g(chibar_c) * g(rho^j chi_c^2)
                acc += zn[(c * dlog[t]) % n] * gauss[(-c) % n] \
                    * gauss[(j * r + 2 * c) % n]
            worst = max(worst, abs(acc / n - T[j][tix]))
    print(f"E1 Mellin inversion p={p} d={d}: max dev = {float(worst):.2e} "
          f"{'PASS' if worst < mpf('1e-25') else 'FAIL'}")
    return g, T, gauss, dlog, zn


def check_expansion(p, d, classes_to_check):
    """E2: full 12-Gauss expansion vs direct F_3, at small p."""
    n = p - 1
    g, T, gauss, dlog, zn = build(p, d)
    r = n // d
    G = np.array([[complex(x) for x in row] for row in T])  # complex128 ok at p=13
    gs = np.array([complex(x) for x in gauss])
    for (J, K) in classes_to_check:
        # direct
        gJ = G[J[0]] * G[J[1]] * G[J[2]]
        gK = G[K[0]] * G[K[1]] * G[K[2]]
        F_direct = (gJ * gK.conj()).sum()
        # expansion: sum over c1..c5 free, c6 = c1+c2+c3-c4-c5
        A = [gs[(-np.arange(n)) % n] * gs[(J[i] * r + 2 * np.arange(n)) % n]
             for i in range(3)]
        B = [np.conj(gs[(-np.arange(n)) % n] * gs[(K[i] * r + 2 * np.arange(n)) % n])
             for i in range(3)]
        # accumulate over c1..c3 into partial sums indexed by (c1+c2+c3) mod n
        P = np.zeros(n, dtype=complex)
        for c1 in range(n):
            for c2 in range(n):
                s12 = A[0][c1] * A[1][c2]
                idx = (c1 + c2 + np.arange(n)) % n
                np.add.at(P, idx, s12 * A[2])
        Q = np.zeros(n, dtype=complex)
        for c4 in range(n):
            for c5 in range(n):
                s45 = B[0][c4] * B[1][c5]
                idx = (c4 + c5 + np.arange(n)) % n
                np.add.at(Q, idx, s45 * B[2])
        F_exp = (P * Q).sum() / n ** 5
        dev = abs(F_exp - F_direct) / (1 + abs(F_direct))
        print(f"E2 expansion p={p} J={J} K={K}: direct={F_direct:.6g} "
              f"exp={F_exp:.6g} reldev={dev:.2e} {'PASS' if dev < 1e-9 else 'FAIL'}")


def brute_valuations(p, d, J, K):
    """E3: per-term valuation V over ALL constrained tuples (small p only)."""
    n = p - 1
    r = n // d
    c = np.arange(n)
    fJ = [(((-c) % n) + ((J[i] * r + 2 * c) % n)) for i in range(3)]
    fK = [((c % n) + ((-K[i] * r - 2 * c) % n)) for i in range(3)]
    # min-plus by brute force over c1..c5 in numpy blocks (n<=12 feasible fully)
    Vmin, badmod = None, 0
    for c1 in range(n):
        for c2 in range(n):
            for c3 in range(n):
                s123 = (c1 + c2 + c3) % n
                v123 = fJ[0][c1] + fJ[1][c2] + fJ[2][c3]
                for c4 in range(n):
                    for c5 in range(n):
                        c6 = (s123 - c4 - c5) % n
                        V = v123 + fK[0][c4] + fK[1][c5] + fK[2][c6]
                        if V % n != 0:
                            badmod += 1
                        if Vmin is None or V < Vmin:
                            Vmin = V
    return Vmin, badmod


def dp_vmin(p, d, J, K):
    """Min-plus convolution over Z/n of the six per-factor cost arrays."""
    n = p - 1
    r = n // d
    c = np.arange(n)
    costs = [(((-c) % n) + ((j * r + 2 * c) % n)) for j in J]
    # K-side reindexed by c' = -c so the constraint is sum of all six == 0
    for k in K:
        ck = (-c) % n
        costs.append(((ck % n) + ((-k * r - 2 * ck) % n)))
    acc = costs[0].astype(np.int64)
    for f in costs[1:]:
        # acc'[s] = min_c acc[s-c] + f[c]
        M = acc[(np.subtract.outer(np.arange(n), np.arange(n))) % n] + f[None, :]
        acc = M.min(axis=1)
    return int(acc[0])


def dp_histogram(p, d):
    """E4: multiset of ceil(V_min/n) over all NP sum-resonant classes x embeddings."""
    n = p - 1
    classes = list(itertools.product(range(d), repeat=3))
    perms = {J: set(itertools.permutations(J)) for J in classes}
    embeds = [u for u in range(1, d) if math.gcd(u, d) == 1]
    hist = {}
    npairs = 0
    for J in classes:
        for K in classes:
            if (sum(J) - sum(K)) % d != 0 or K in perms[J]:
                continue
            npairs += 1
            for u in embeds:
                Ju = tuple((u * x) % d for x in J)
                Ku = tuple((u * x) % d for x in K)
                V = dp_vmin(p, d, Ju, Ku)
                assert V % n == 0, (J, K, u, V)
                fl = V // n
                hist[fl] = hist.get(fl, 0) + 1
    print(f"E4 DP floors p={p} d={d}: NP classes={npairs}, "
          f"floor-hist over classes x {len(embeds)} embeddings = {hist}")
    return hist


if __name__ == "__main__":
    check_mellin(13, 3)
    check_mellin(31, 3)
    ctc = [((0, 1, 2), (1, 1, 1)), ((0, 0, 1), (2, 2, 0)), ((0, 0, 0), (1, 1, 1))]
    check_expansion(13, 3, ctc)
    for (J, K) in ctc:
        Vmin, badmod = brute_valuations(13, 3, J, K)
        print(f"E3 brute p=13 J={J} K={K}: V_min={Vmin} (n=12, floor={Vmin/12}), "
              f"terms with V %% n != 0: {badmod}  "
              f"{'PASS' if badmod == 0 and Vmin >= 12 else 'FAIL'}")
        assert dp_vmin(13, 3, J, K) == Vmin, "DP != brute force"
    print("DP == brute force on checked classes: PASS")
    for (p, d) in [(13, 3), (31, 3), (61, 3), (97, 3), (31, 6), (61, 4), (41, 2)]:
        dp_histogram(p, d)
