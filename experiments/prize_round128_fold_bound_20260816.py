#!/usr/bin/env python3
"""ROUND 128 -- a structural bound from the DOMAIN's own fold.

R113 sec A (exact, verified): splitting r = (A,B) by parity of index,
    rho_q(P) = sum_mu S(mu) S(alpha^{h-1} mu),
where S(mu) = sum_{A in Z^{h/2}, A(gamma) = mu} q^{||A||^2} is the coset theta of
L_{h/2} = the prime of Z[zeta_{n/2}] above p, gamma = alpha^2.

Cauchy-Schwarz (the dilation mu -> c mu is a bijection, so both factors are equal):
    rho_q(P) <= sum_mu S(mu)^2,
and expanding by A - A' = d in L_{h/2}, completing the square, and applying
Banaszczyk to Z^{h/2}:
    sum_mu S(mu)^2 = sum_d q^{||d||^2/2} rho_{sigma/sqrt2}(Z^{h/2} + d/2)
                  <= theta(q^2)^{h/2} * rho_{sqrt q}(L_{h/2}).

The point: L_{h/2} has norm p in a field of degree h/2, so its certificate is
||r||^2 >= p^{2/(h/2)} = p^{4/h} -- FOUR times the exponent of P's own
certificate.  At the prize that is 250.5 instead of 15.8, which makes
rho_{sqrt q}(L_{h/2}) equal to 1 up to an astronomically small tail.

R113 sec B reported only the ITERATED version of this chain (2^136.46, a 4.47-bit
gain).  The single step is far stronger.
"""
import sys
from math import log2, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_banaszczyk_20260816 import q_and_A, lattice_short_vectors
from prize_round111_density_20260816 import norm_distribution
from prize_round111_selfreciprocal_20260816 import is_prime, setup


def theta(t, terms=200):
    return 1.0 + 2.0 * sum(t ** (m * m) for m in range(1, terms))


def main():
    h, s = 128, 130
    q, W = q_and_A(h, s)
    logp = 255.0
    eps = 2 ** 127 / W[0] - 1.0
    print("=" * 96)
    print("128. THE FOLD BOUND:  rho_q(P) <= theta(q^2)^{h/2} * rho_{sqrt q}(L_{h/2})")
    print("=" * 96)
    print(f"  q = {q:.6f}   target rho_q(P) <= {1+eps:.4f} = 2^{log2(1+eps):.3f}")
    triv = h * log2(theta(q))
    print(f"  trivial bound  theta(q)^{h} = 2^{triv:.2f}")
    print(f"  R119 coprime bound            = 2^102.46")
    print()
    c = (h // 2) * log2(theta(q * q))
    print(f"  theta(q^2)^{h//2} = theta({q*q:.6f})^{h//2} = 2^{c:.4f}")
    cert = 2.0 ** (4 * logp / h)
    lam = int(np.ceil(cert))
    print(f"  L_{h//2} = prime of Z[zeta_{h}] above p: norm p, degree {h//2},")
    print(f"     certificate ||r||^2 >= p^{{4/h}} = {cert:.2f}  ->  >= {lam}")
    cap = 1500
    acc = norm_distribution(sqrt(q), h // 2, cap)
    tail = float(acc[lam:].sum())
    print(f"  exact tail of Z^{h//2} at nome sqrt(q) = {sqrt(q):.6f} beyond {lam}:"
          f"  2^{log2(tail) if tail>0 else -999:.2f}")
    T = log2(1.0 + tail)
    bound = c + T
    print()
    print(f"  ==> rho_q(P) <= 2^{c:.4f} * (1 + 2^{log2(tail):.2f}) = 2^{bound:.4f}")
    print(f"      gain over trivial: {triv - bound:.2f} bits"
          f"   (R119 gained {triv-102.46:.2f})")
    print(f"      still short of the target by {bound - log2(1+eps):.2f} bits")

    print()
    print("=" * 96)
    print("  NUMERICAL CHECK AT n=16 (h=8): bound vs the exact truth")
    print("=" * 96)
    n2, h2 = 16, 8
    q2, W2 = q_and_A(h2, h2)
    print(f"  q = {q2:.6f},  theta(q^2)^{h2//2} = {theta(q2*q2)**(h2//2):.4f}")
    print(f"{'p':>7} {'truth rho_q(L_8)':>17} {'sum_mu S(mu)^2':>16} {'bound':>10} {'ok':>5}")
    for p in (257, 401, 577, 769, 1153):
        alpha, _ = setup(n2, p)
        g = pow(alpha, 2, p)
        R = 3
        ns = lattice_short_vectors(h2, p, alpha, R)
        truth = float(np.sum(q2 ** ns.astype(float)))
        # sum_mu S(mu)^2 directly
        pw = np.array([pow(g, i, p) for i in range(h2 // 2)], dtype=np.int64)
        syn = np.zeros(1, dtype=np.int64); w = np.ones(1)
        for a in pw:
            ss, ww = [], []
            for cc in range(-R, R + 1):
                ss.append((syn + cc * int(a)) % p); ww.append(w * (q2 ** (cc * cc)))
            syn = np.concatenate(ss); w = np.concatenate(ww)
        S = np.zeros(p); np.add.at(S, syn, w)
        s2 = float(np.dot(S, S))
        bnd = theta(q2 * q2) ** (h2 // 2)
        print(f"{p:7d} {truth:17.6f} {s2:16.6f} {bnd:10.4f}"
              f" {str(truth <= s2 + 1e-9 and s2 <= bnd * 1.0001):>5}")
    print()
    print("  (the middle column must lie between the other two; the bound theta(q^2)^{h/2}")
    print("   is p-independent, which is exactly why it cannot reach the target alone.)")


if __name__ == "__main__":
    main()
