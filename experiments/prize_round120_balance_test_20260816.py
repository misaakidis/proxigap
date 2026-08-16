#!/usr/bin/env python3
"""ROUND 120 -- is BALANCE the missing hypothesis?

R114 proved ideal lattices are perfectly balanced (lambda_1 = ... = lambda_h,
since zeta^i beta are equinorm and independent) and that the P48p counterexample
to 111-E is violently unbalanced (its minimal vectors span 48 of 128).  R114
flagged but never tested the question that leaves:

    does "det = P AND balanced" bound rho_q(L\\0), where "det = P AND lambda_1
    large" provably does not?

All lattices here are index-P sublattices of Z^h of the form
L(a) = {r in Z^h : sum r_i a_i = 0 mod P}, enumerated IN COORDINATES over a box
(so nothing is missed by basis skew):
    a = alpha^i  (alpha of order 2h)  -> the prime ideal of Z[zeta_2h]  [h a power of 2]
    a random                          -> generic
    a = e_1                           -> L = P Z + Z^{h-1}, maximally unbalanced
    a = (1, 0, .., 0, m, 0, .., 0)    -> intermediate skew
Widths scaled to the prize: sigma / det^(1/h) = 2.1450 / 2^1.9922 = 0.5387.
"""
import sys
from math import exp, pi, log2, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root

PRIZE_RATIO = 2.1450 / 2 ** (255.0 / 128)


def enumerate_lattice(a, P, h, R):
    """all r in [-R,R]^h with sum r_i a_i = 0 mod P; returns (vectors, ||r||^2)."""
    syn = np.zeros(1, dtype=np.int64)
    nsq = np.zeros(1, dtype=np.int64)
    vecs = np.zeros((1, 0), dtype=np.int8)
    for i in range(h):
        parts_s, parts_n, parts_v = [], [], []
        for c in range(-R, R + 1):
            parts_s.append((syn + c * int(a[i])) % P)
            parts_n.append(nsq + c * c)
            col = np.full((vecs.shape[0], 1), c, dtype=np.int8)
            parts_v.append(np.hstack([vecs, col]))
        syn = np.concatenate(parts_s)
        nsq = np.concatenate(parts_n)
        vecs = np.vstack(parts_v)
    m = (syn == 0) & (nsq > 0)
    return vecs[m], nsq[m]


def stats(a, P, h, q, R):
    V, nsq = enumerate_lattice(a, P, h, R)
    if len(nsq) == 0:
        return 0.0, float('inf'), float('inf')
    rho = float(np.sum(q ** nsq.astype(float)))
    order = np.argsort(nsq)
    basis, lams = [], []
    for i in order:
        v = V[i].astype(float)
        if not basis:
            basis.append(v); lams.append(float(nsq[i])); continue
        if np.linalg.matrix_rank(np.array(basis + [v])) > len(basis):
            basis.append(v); lams.append(float(nsq[i]))
        if len(basis) == h:
            break
    lh = lams[-1] if len(lams) == h else float('inf')
    return rho, lams[0], lh


def main():
    print("=" * 98)
    print("120. IS BALANCE THE MISSING HYPOTHESIS?   (all lattices have det = P)")
    print("=" * 98)
    rng = np.random.default_rng(120)
    for (h, P0, R) in ((4, 2801, 6), (4, 12007, 6), (8, 1153, 3)):
        P = P0
        while (P - 1) % (2 * h) or not is_prime(P):
            P += 1
        sig = PRIZE_RATIO * P ** (1.0 / h)
        q = exp(-pi / sig ** 2)
        print(f"\n  h={h}  P={P}  sigma={sig:.3f}  q={q:.4f}  box |r_i|<={R}"
              f"   (det^(1/h)={P**(1.0/h):.3f})")
        print(f"{'family':>28} {'lam_1^2':>9} {'lam_h^2':>9} {'balance':>9} {'rho(L\\0)':>13}")
        rows = []
        g = primitive_root(P)
        al = pow(g, (P - 1) // (2 * h), P)
        rows.append(("IDEAL: a_i = alpha^i",) + stats([pow(al, i, P) for i in range(h)], P, h, q, R))
        for t in range(8):
            rows.append((f"random knapsack {t}",) + stats(rng.integers(1, P, size=h), P, h, q, R))
        e1 = [1] + [0] * (h - 1)
        rows.append(("skew: L = PZ + Z^(h-1)",) + stats(e1, P, h, q, R))
        for m in (3, 11, 41):
            aa = [1, m] + [0] * (h - 2)
            rows.append((f"skew: a = (1,{m},0..)",) + stats(aa, P, h, q, R))
        for nm, r, l1, lh in rows:
            bal = lh / l1 if l1 > 0 else float('inf')
            print(f"{nm:>28} {l1:9.2f} {lh:9.2f} {bal:9.2f} {r:13.5g}")
        b = np.array([r[3] / r[2] for r in rows if np.isfinite(r[3]) and r[2] > 0])
        y = np.array([max(r[1], 1e-14) for r in rows if np.isfinite(r[3]) and r[2] > 0])
        print(f"    correlation  log(balance) vs log rho :"
              f" {np.corrcoef(np.log(b), np.log(y))[0, 1]:+.3f}   ({len(b)} lattices)")
    print()
    print("  A strong positive correlation, with the IDEAL row perfectly balanced and at the")
    print("  bottom of the rho column, would say BALANCE is the hypothesis R114 was missing.")


if __name__ == "__main__":
    main()
