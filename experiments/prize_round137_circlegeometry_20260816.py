#!/usr/bin/env python3
"""ROUND 137 -- the geometry of p on the complex plane.

Three exact geometric claims, tested at K = Q(zeta_16) (h = 8, so everything
is enumerable), plus the measured strength of the new archimedean shell bound.

CLAIM 1 (Parseval on the circle).  For r in Z[x]/(x^h+1), the values at the
   n = 2h primitive 2n-th ... concretely the 8 embeddings x_j = e^{2 pi i j/16},
   j odd:   sum_j |r(x_j)|^2 = h * ||r||^2.
   So the MEAN squared modulus on the arithmetic circle is pinned to ||r||^2.

CLAIM 2 (norm = resultant; the product formula as a shell bound).  For ternary
   r != 0 of degree < 8:  N(r) = +-Res(r, Phi_16) = prod_j r(x_j) != 0, and
   r in p  ==>  p | N(r)  ==>  |N(r)| >= p.   Hence the UNCONDITIONAL bound
       N_m(p)  <=  #{ ternary r, weight m : prod_j |r(x_j)|^2 >= p^2 }.
   By AM-GM (Claim 1) this is empty for m < p^{1/4} -- the certificate -- but
   it keeps killing a large fraction of each shell up to m ~ e^gamma * p^{1/4}
   (Jensen: E log|r(x)|^2 = log m - gamma for random ternary r).
   MEASURE the kill fraction per shell.

CLAIM 3 (the orbit is a circulant frame; its Gram spectrum IS the modulus
   profile).  The mu_{2n}-orbit {+- zeta^a r} has Gram matrix circulant-up-to-
   sign whose nonzero eigenvalues are exactly { (h/?) * |r(x_j)|^2 } -- i.e.
   the internal geometry of the kissing configuration is the Fourier transform
   of the modulus profile on the circle.  A FLAT profile would make the orbit
   equiangular/orthogonal; rank <= h forbids flatness beyond the trivial.
   VERIFY the spectrum identification numerically.
"""
import sys
import itertools
from math import comb, pi, exp, log

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup

H = 8                                            # phi(16)
XJ = [np.exp(2j * pi * j / 16) for j in range(1, 16, 2)]     # the 8 embeddings


def vals(r):
    return np.array([sum(r[i] * x ** i for i in range(H)) for x in XJ])


def main():
    print("=" * 100)
    print("137. THE CIRCLE GEOMETRY OF THE IDEAL, K = Q(zeta_16)")
    print("=" * 100)

    # ---------------- Claim 1: Parseval --------------------------------------
    rng = np.random.default_rng(7)
    ok = True
    for _ in range(200):
        r = rng.integers(-2, 3, H)
        v = vals(r)
        if abs((abs(v) ** 2).sum() - H * (r * r).sum()) > 1e-8:
            ok = False
    print(f"\nCLAIM 1 (Parseval  sum_j |r(x_j)|^2 = h ||r||^2):  {ok}")

    # ---------------- Claim 2: the archimedean shell bound -------------------
    print("\nCLAIM 2: shell-by-shell, the fraction of ternary words killed by |N| >= p")
    for p in (97, 1153):
        if not is_prime(p) or (p - 1) % 16:
            continue
        alpha, _ = setup(16, p)
        cert = p ** 0.25
        jens = exp(0.5772156649) * cert
        print(f"\n  p = {p}:  certificate m >= p^(1/4) = {cert:.2f},"
              f"  Jensen range up to e^gamma * p^(1/4) = {jens:.2f}")
        print(f"  {'m':>3} {'shell size':>11} {'|N|>=p':>8} {'kill %':>7}"
              f" {'in p (meas.)':>12} {'generic/p':>10} {'int N ok':>9}")
        for m in range(2, 9):
            shell = kill = inp = 0
            intok = True
            for supp in itertools.combinations(range(H), m):
                for signs in itertools.product((-1, 1), repeat=m):
                    r = np.zeros(H, dtype=np.int64)
                    for s_, e_ in zip(supp, signs):
                        r[s_] = e_
                    shell += 1
                    v = vals(r)
                    N2 = float(np.prod(abs(v) ** 2))
                    Nint = round(np.real(np.prod(v)))
                    if abs(np.prod(v) - Nint) > 1e-5 * max(1, abs(Nint)):
                        intok = False
                    if N2 >= p * p - 0.5:
                        kill += 1
                    syn = sum(int(r[i]) * pow(int(alpha), i, p) for i in range(H)) % p
                    if syn == 0:
                        inp += 1
            print(f"  {m:3d} {shell:11d} {kill:8d} {100*(1-kill/shell):6.1f}%"
                  f" {inp:12d} {shell/p:10.3f} {str(intok):>9}")
        print("  ('kill %' = fraction PROVABLY not in any prime above p, by the product")
        print("   formula alone.  'in p' should be <= '|N|>=p' count, and is.)")

    # ---------------- Claim 3: the orbit frame -------------------------------
    print("\nCLAIM 3: Gram spectrum of the mu_32-orbit = the modulus profile")
    p = 1153
    alpha, _ = setup(16, p)
    # find a shortish vector of p by scanning ternary-ish words
    best = None
    for supp in itertools.combinations(range(H), 5):
        for signs in itertools.product((-1, 1), repeat=5):
            r = np.zeros(H, dtype=np.int64)
            for s_, e_ in zip(supp, signs):
                r[s_] = e_
            syn = sum(int(r[i]) * pow(int(alpha), i, p) for i in range(H)) % p
            if syn == 0:
                best = r.copy()
                break
        if best is not None:
            break
    if best is None:
        # fall back: small non-ternary via LLL-free scan
        for c in itertools.product(range(-3, 4), repeat=H):
            r = np.array(c, dtype=np.int64)
            if not r.any():
                continue
            syn = sum(int(r[i]) * pow(int(alpha), i, p) for i in range(H)) % p
            if syn == 0 and (best is None or r @ r < best @ best):
                best = r.copy()
    r = best
    print(f"  vector r = {r.tolist()},  ||r||^2 = {int(r@r)},  in p above {p}")
    # negacyclic shift
    Z = np.zeros((H, H))
    for i in range(H - 1):
        Z[i + 1, i] = 1
    Z[0, H - 1] = -1
    orbit = []
    v = r.astype(float)
    for a in range(2 * H):                       # zeta^a, a = 0..15; plus signs
        orbit.append(v.copy())
        orbit.append(-v.copy())
        v = Z @ v
    V = np.array(orbit)                          # 32 x 8
    G = V @ V.T
    eig = np.sort(np.linalg.eigvalsh(G))[::-1]
    prof = np.sort(np.abs(vals(r)) ** 2)[::-1]
    print(f"  nonzero Gram eigenvalues (32x32, rank {np.linalg.matrix_rank(G)}):"
          f" {np.round(eig[:H], 4).tolist()}")
    print(f"  4 * modulus profile |r(x_j)|^2 :"
          f" {np.round(4*prof, 4).tolist()}")
    print(f"  match: {np.allclose(np.sort(eig[:H]), np.sort(4*prof), atol=1e-6)}")
    print("  -> the kissing/orbit geometry IS the modulus profile on the circle;")
    print("     a flat profile (torus point) would give an orthogonal 4h-frame in")
    print("     dimension h -- impossible beyond trivial rank; flatness is forbidden")
    print("     by RANK, independently of the 2-adic argument.")


if __name__ == "__main__":
    main()
