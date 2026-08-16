#!/usr/bin/env python3
"""ROUND 119 -- the coprime-ideal Gaussian inequality, and the first unconditional
sub-trivial bound on Open 111-A's quantity.

THEOREM 119-A.  For lattices A, B in R^h and any sigma > 0,
    rho_sigma(A) rho_sigma(B)  <=  rho_{sigma sqrt2}(A+B) * rho_{sigma/sqrt2}(A cap B).
Proof.  Reparametrise the double sum by u = a - b in A+B; for fixed u the vectors
a range over a coset of A cap B; complete the square,
    ||a||^2 + ||a-u||^2 = 2||a - u/2||^2 + ||u||^2/2 ;
and apply Banaszczyk (rho of a coset <= rho of the lattice).  QED

APPLICATION.  A = P, B = P' two of the 128 conjugate primes above p.  They are
coprime (A + B = Z[zeta] = Z^128), they meet in P P' (norm p^2), and they are
ISOMETRIC (R114 section 4: Galois acts by signed permutations), so

    rho_q(P)^2  <=  theta(q^{1/2})^{128} * rho_{q^2}(P P').

The intersection carries a MUCH stronger norm certificate: ||r||^2 >= (p^2)^{2/128}.
"""
import sys
from math import log2, log, pi, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_banaszczyk_20260816 import q_and_A
from prize_round111_density_20260816 import norm_distribution


def theta(t, terms=200):
    return 1.0 + 2.0 * sum(t ** (m * m) for m in range(1, terms))


def main():
    h, s = 128, 130
    q, W = q_and_A(h, s)
    logp = 255.0
    eps = 2 ** 127 / W[0] - 1.0
    print("=" * 96)
    print("119. THE COPRIME-IDEAL INEQUALITY AND THE FIRST SUB-TRIVIAL UNCONDITIONAL BOUND")
    print("=" * 96)
    print(f"  q = {q:.6f}   target rho_q(P\\0) <= {eps:.4f}   (i.e. rho_q(P) <= {1+eps:.4f})")
    triv = h * log2(theta(q))
    print(f"  trivial bound (drop the lattice):  rho_q(P) <= theta(q)^{h} = 2^{triv:.2f}")
    print()
    c0 = h * log2(theta(sqrt(q)))
    print(f"  A + B = Z^{h}  ->  rho_(q^1/2)(Z^{h}) = theta({sqrt(q):.6f})^{h} = 2^{c0:.2f}")
    cert = 2.0 ** (2 * 2 * logp / h)
    print(f"  A cap B = P P', norm p^2  ->  certificate ||r||^2 >= (p^2)^(2/{h})"
          f" = {cert:.2f}  ->  >= {int(np.ceil(cert))}")
    lam = int(np.ceil(cert))

    cap = 1400
    acc = norm_distribution(q * q, h, cap)
    tail = float(acc[lam:].sum())
    total = float(acc.sum())
    print(f"  exact tail over Z^{h} at nome q^2 = {q*q:.6f}:")
    print(f"      total theta(q^2)^{h}            = 2^{log2(total):.2f}")
    print(f"      mass at ||r||^2 >= {lam}          = 2^{log2(tail):.2f}"
          f"   (computed to ||r||^2 <= {cap})")
    T1 = log2(1.0 + tail)
    print(f"  => rho_(q^2)(P P') <= 1 + tail = 2^{T1:.2f}")
    print()
    bound = (c0 + T1) / 2
    print(f"  THEOREM 119-B:  rho_q(P) <= 2^(({c0:.2f} + {T1:.2f})/2) = 2^{bound:.2f}")
    print(f"     against the trivial 2^{triv:.2f}  -- a gain of {triv - bound:.2f} bits")
    print(f"     against the target  2^{log2(1+eps):.2f}  -- still {bound - log2(1+eps):.2f} bits short")
    print()
    print("  For comparison, R113's fold + Cauchy-Schwarz gave 2^136.46 (a 4.47-bit gain).")

    print()
    print("=" * 96)
    print("  HOW THE GAIN SCALES, AND WHY IT CANNOT BE ITERATED TO THE TARGET")
    print("=" * 96)
    print(f"  gain = h*(log2 theta(q) - (1/2) log2 theta(sqrt q)) - T1/2")
    print(f"       = {h}*({log2(theta(q)):.4f} - {0.5*log2(theta(sqrt(q))):.4f})"
          f" - {T1/2:.2f} = {triv-bound:.2f} bits, i.e. {(triv-bound)/h:.4f} per dimension.")
    print()
    print("  Unrolling the recursion instead of using the certificate at level 1:")
    tot = 0.0
    for j in range(0, 8):
        cj = h * log2(theta(q ** (2.0 ** (j - 1))))
        tot += cj / 2 ** (j + 1)
        print(f"    level {j}: nome q^{2**j:<4d}  c_j = 128 log2 theta(q^{2**(j-1)}) ="
              f" {cj:8.2f}   running bound 2^{tot:.2f}")
    print(f"  the fully unrolled recursion gives 2^{tot:.2f} -- WORSE than trivial,")
    print("  because each level pays theta at a larger nome.  Stopping at level 1 and")
    print("  using the p^2 certificate is strictly better, and that is the bound above.")


if __name__ == "__main__":
    main()
