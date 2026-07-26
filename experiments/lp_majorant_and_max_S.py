#!/usr/bin/env python3
"""The Delsarte / Cohn-Elkies majorant, set up honestly -- and the quantity it reduces to.

SETUP.  nu(z) = #{x in mu_n^3 : Sigma(x) = z}, so R_3 = sum_z nu(z)^2 and, by Plancherel,
R_3 = (1/p^2) sum_{u,v} |S(u,v)|^6 with S(u,v) = sum_{t in mu_n} e_p(ut + v t^2).

THE MAJORANT.  For ANY F : F_p^2 -> R with F >= delta_0 pointwise (no condition on F-hat,
since nu >= 0):
        R_3 = sum_{a,b} nu(a)nu(b) delta(a-b)  <=  sum_{a,b} nu(a)nu(b) F(a-b)
            = (1/p^2) sum_w F-hat(w) |S(w)|^6 .
F = delta gives equality, so the majorant can only help by letting us EVALUATE the right side
from partial information about |S|.  What we can actually prove about |S|:

    (i)   sum_w |S(w)|^2 = n p^2                      EXACT
    (ii)  sum_w |S(w)|^4 = (2n^2 - n) p^2             EXACT  (this is R_2, i.e. 2-universality)
    (iii) |S(0,0)| = n ;  Weil gives |S| <= C sqrt(p) ~ C n  -- TRIVIAL at the critical scale
    (iv)  |S| is CONSTANT on the weight-(1,2) dilation orbits (u,v) -> (u/lam, v/lam^2), lam in mu_n

Holder against the exact 4th moment gives
        sum |S|^6  <=  max|S|^2 * sum|S|^4  =  max|S|^2 (2n^2-n) p^2 ,
so   Conj:SA  <==  max |S| <= C sqrt(n) ,   with constant  2C^2.

This script (1) measures max|S|/sqrt(n) over the whole (u,v)-plane, (2) verifies the exact 2nd
and 4th moments, (3) solves the moment-only LP to show it is hopeless, and (4) reports the
dyadic profile that any majorant would have to exploit.

Usage: python3 experiments/lp_majorant_and_max_S.py [n ...]
"""
import sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu


def S_table(n, p):
    """|S(u,v)|^2 for all (u,v) in F_p^2, via p FFTs of length p."""
    U = mu(n, p)
    T = np.asarray(U, dtype=np.int64)
    T2 = (T * T) % p
    out = np.empty((p, p))
    e = np.exp(2j * np.pi * np.arange(p) / p)
    for v in range(p):
        a = np.zeros(p, dtype=complex)
        np.add.at(a, T % p, e[(v * T2) % p])
        Su = np.fft.fft(a)               # S(u,v) = sum_t a[t] e(-ut/p) up to sign of u
        out[v] = np.abs(Su) ** 2
    return out


def main(ns):
    for n in ns:
        p = next(q for q in range(n * n + 1, 4 * n * n, n) if isprime(q))
        A = S_table(n, p)                    # A[v,u] = |S(u,v)|^2
        m2 = A.sum()
        m4 = (A ** 2).sum()
        m6 = (A ** 3).sum()
        R3 = m6 / p ** 2
        D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
        mx = A.max()
        A0 = A.copy(); A0[0, 0] = 0
        mx_nz = A0.max()

        print(f"\n=== n={n}  p={p}  (c = p/n^2 = {p/n**2:.3f}) ===")
        print(f"  moments:  sum|S|^2 = {m2:.6g}   exact n p^2 = {n*p**2:.6g}"
              f"   ratio {m2/(n*p**2):.9f}")
        print(f"            sum|S|^4 = {m4:.6g}   exact (2n^2-n)p^2 = {(2*n*n-n)*p**2:.6g}"
              f"   ratio {m4/((2*n*n-n)*p**2):.9f}")
        print(f"            sum|S|^6 = {m6:.6g}   -> R_3 = {R3:.1f}   D_3 = {D3}"
              f"   Exc = {R3-D3:.1f}")
        print(f"  max |S| = {np.sqrt(mx):.3f} = {np.sqrt(mx)/np.sqrt(n):.4f} sqrt(n)   (at (0,0): {n})")
        print(f"  max |S| off (0,0) = {np.sqrt(mx_nz):.3f} = {np.sqrt(mx_nz)/np.sqrt(n):.4f} sqrt(n)")
        print(f"  ==> Holder bound R_3 <= max|S|^2 (2n^2-n) = {mx_nz*(2*n*n-n):.4g}"
              f"   vs truth {R3:.4g}   (factor {mx_nz*(2*n*n-n)/R3:.1f})")
        print(f"      as a multiple of n^3: {mx_nz*(2*n*n-n)/n**3:.2f} n^3")

        # dyadic profile of |S| in units of sqrt(n): share of (u,v) and share of sum|S|^6
        s = np.sqrt(A0.ravel()) / np.sqrt(n)
        w = A0.ravel() ** 3
        print("  dyadic profile of |S|/sqrt(n):")
        edges = [0, 1, 2, 4, 8]
        for lo, hi in zip(edges, edges[1:] + [np.inf]):
            m = (s >= lo) & (s < hi)
            if m.sum():
                print(f"    [{lo},{hi}) : {100*m.mean():6.2f} % of (u,v) ,"
                      f" {100*w[m].sum()/w.sum():6.2f} % of sum|S|^6")

        # moment-only LP: max sum a^3 given sum a = A2, sum a^2 = A4, a >= 0
        A2, A4 = m2, m4
        print(f"  moment-only LP:  max sum|S|^6 given the exact 2nd and 4th moments"
              f"  =  A4^(3/2) = {A4**1.5:.4g}  ->  R_3 <= {A4**1.5/p**2:.4g}"
              f"  = {A4**1.5/p**2/n**3:.4g} n^3   [HOPELESS]")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [16, 32])
