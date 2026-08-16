#!/usr/bin/env python3
"""ROUND 111 part I -- the numbers of Theorem 111-B at the prize cell, and the
convergence check of the truncated theta at n=16.

Theorem 111-B.   max_lambda N(lambda) <= crystal * rho_sigma(L),
                 rho_sigma(L) = sum_{r in L} q^{||r||^2},  q = max_k (W(k)/W(0))^{1/k}.

At the prize (n,s,p) = (256,130,2^255) the target max_lambda N <= 2^127 is
therefore implied by  sum_{r in L, r != 0} q^{||r||^2} <= 2^127/crystal - 1.

Inputs:
  * lambda_1(L)^2 >= p^{2/phi(n)}  (the cyclotomic norm certificate, R98.1
    generalised from ternary to all of Z^h -- the proof only uses
    Tr(beta bar-beta) = phi(n) * sum r_i^2 and |N(beta)| >= p).
  * the random-lattice (Gaussian) heuristic for a uniform index-p sublattice
    of Z^h:  E[rho_sigma(L) - 1] = (theta(q)^h - 1)/p,  theta(q) = sum_m q^{m^2}.
"""
import sys
from math import comb, log2, pi, sqrt, log
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup  # noqa: E402
from prize_round111_banaszczyk_20260816 import (  # noqa: E402
    q_and_A, lattice_short_vectors)


def theta(q, terms=40):
    return 1.0 + 2.0 * sum(q ** (m * m) for m in range(1, terms))


def main():
    print("=" * 92)
    print("I1. THE PRIZE CELL:  n=256, s=130, p ~ 2^255")
    print("=" * 92)
    n, s = 256, 130
    h = n // 2
    q, W = q_and_A(h, s)
    sig2 = pi / log(1 / q)
    cry = W[0]
    logp = 255.0
    print(f"  crystal  C(128,65)          = 2^{log2(cry):.4f}")
    print(f"  target   max_l N(l)         <= 2^127   (= {2**127/cry:.4f} crystals)")
    print(f"  q                           = {q:.6f} = 2^{log2(q):.4f}")
    print(f"  sigma                       = {sqrt(sig2):.4f}  (sigma^2 = {sig2:.4f})")
    eps = 2**127 / cry - 1.0
    print(f"  => 111-B needs  rho_sigma(L\\0) <= {eps:.4f}")
    cert = 2.0 ** (2 * logp / h)
    print(f"  norm certificate  ||r||^2   >= p^(2/phi(n)) = {cert:.4f} -> >= 16")
    print(f"  so every single nonzero term is <= q^16 = 2^{16*log2(q):.4f}"
          f" = {q**16:.3e}")
    print(f"  => a violation needs at least {eps/q**16:,.0f} = 2^"
          f"{log2(eps/q**16):.2f} lattice vectors at the minimum norm")
    th = theta(q)
    heur = h * log2(th) - logp
    print()
    print(f"  theta(q) = {th:.6f};  theta(q)^h = 2^{h*log2(th):.4f}")
    print(f"  random-lattice heuristic  E[rho(L\\0)] = (theta^h - 1)/p = 2^{heur:.4f}")
    print(f"  Markov: fraction of index-p sublattices violating 111-B"
          f"  <= 2^{heur - log2(eps):.4f}")
    print()
    print("  For comparison, the OLD criterion (no ternary relation at all):")
    tern = sum(comb(h, k) * 2**k for k in range(1, h + 1))
    print(f"    E[#ternary relations] = (3^h - 1)/p = 2^{log2(tern) - logp:.4f}"
          f"   [R105 measured density 2^-36.7 by a sharper count]")
    print(f"    the new criterion is weaker by {log2(eps/q**16):.1f} bits of"
          f" multiplicity at the minimum norm.")

    print()
    print("=" * 92)
    print("I2. HOW THE CONSTANTS MOVE WITH n  (s = the prize's 'half plus one')")
    print("=" * 92)
    print(f"{'n':>6} {'s':>5} {'q':>9} {'sigma':>7} {'log2 crystal':>13}"
          f" {'log2 cert':>10} {'lam1^2':>7} {'q^lam1^2':>11}"
          f" {'log2 E[rho-1]':>14}")
    for a in range(4, 13):
        n = 2 ** a
        h = n // 2
        s = h + 2 if h % 2 == 0 else h + 1
        q, W = q_and_A(h, s)
        lp = 255.0                      # the prize field size, held fixed
        cert = 2.0 ** (2 * lp / h)
        lam = max(1, int(np.ceil(cert)))
        th = theta(q)
        print(f"{n:6d} {s:5d} {q:9.6f} {sqrt(pi/log(1/q)):7.4f}"
              f" {log2(W[0]):13.2f} {log2(cert):10.4f} {lam:7d}"
              f" {q**lam:11.3e} {h*log2(th) - lp:14.2f}")
    print("  (cert = p^{2/phi(n)}; at fixed |F| = 2^255 the certificate gets")
    print("   WEAKER as n grows -- lambda_1^2 >= 16 at n=256, >= 4 at n=512.)")

    print()
    print("=" * 92)
    print("I3. TRUNCATION CONVERGENCE of rho_sigma(L) at n=16")
    print("=" * 92)
    n = 16
    h = s = 8
    q, W = q_and_A(h, s)
    th = theta(q)
    print(f"  q = {q:.6f}, theta(q) = {th:.6f}, theta^8 = {th**8:.2f}")
    print(f"{'p':>7} {'R=2':>10} {'R=3':>10} {'R=4':>10} {'heuristic':>10}")
    for p in (257, 401, 577, 769, 1153, 1297):
        alpha, _ = setup(n, p)
        row = []
        for R in (2, 3, 4):
            nsq = lattice_short_vectors(h, p, alpha, R)
            row.append(float(np.sum(q ** nsq.astype(np.float64))))
        print(f"{p:7d} {row[0]:10.5f} {row[1]:10.5f} {row[2]:10.5f}"
              f" {1 + (th**8 - 1)/p:10.5f}")


if __name__ == "__main__":
    main()
