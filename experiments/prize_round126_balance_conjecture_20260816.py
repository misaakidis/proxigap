#!/usr/bin/env python3
"""ROUND 126 -- the BALANCE CONJECTURE, tested.

Conjecture (126-A).  For an INTEGRAL lattice L of rank h that is BALANCED
(lambda_1(L) = lambda_h(L)):

        det(L) * rho_q(L\\0)  <=  theta(q)^h - 1     for all q in (0,1),

with equality exactly at L = Z^h.

Why it matters: at the prize L = P is integral (a sublattice of Z^128) and
balanced (R114 sec B: zeta^i beta are equinorm and independent), det = p, h = 128,
q = 0.5052, so the conjecture gives
    rho_q(P\\0) <= (theta(q)^128 - 1)/p = 2^{140.93-255} = 2^{-114.07}
against Open 111-A's target of 6.215 -- closing it with 116 bits to spare.

Balance is necessary: P Z + Z^{h-1} is integral with det = p and violates the
inequality by a factor ~ p/theta (it is the R111-E counterexample family), and
R114's c*Lambda_48 PERP 4Z^79 PERP 2^63 Z is likewise violently unbalanced.
"""
import sys
import itertools
from math import exp, pi, sqrt, log2
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root


def theta(q, t=80):
    return 1.0 + 2.0 * sum(q ** (m * m) for m in range(1, t))


def enum_stats(B, q, R):
    """rho_q(L\\0), lambda_1^2, lambda_h^2 for L = Z^h B (rows of B a basis)."""
    h = B.shape[0]
    Z = np.array(list(itertools.product(range(-R, R + 1), repeat=h)), dtype=np.int64)
    Z = Z[np.any(Z != 0, axis=1)]
    V = Z @ B
    nsq = (V * V).sum(axis=1)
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


def families(h):
    out = []
    out.append((f"Z^{h}", np.eye(h, dtype=np.int64)))
    for c in (2, 3):
        out.append((f"{c}Z^{h}", c * np.eye(h, dtype=np.int64)))
    # D_h : even coordinate sum
    B = np.zeros((h, h), dtype=np.int64)
    B[0, 0] = 1; B[0, 1] = 1
    for i in range(1, h):
        B[i, i - 1] = -1; B[i, i] = 1
    out.append((f"D_{h}", B))
    # A_h inside Z^{h+1}
    A = np.zeros((h, h + 1), dtype=np.int64)
    for i in range(h):
        A[i, i] = 1; A[i, i + 1] = -1
    out.append((f"A_{h}", A))
    return out


def knapsack_basis(a, P, h):
    B = np.zeros((h, h), dtype=np.int64)
    B[0, 0] = P
    inv = pow(int(a[0]), -1, P)
    for i in range(1, h):
        B[i, 0] = (-int(a[i]) * inv) % P
        B[i, i] = 1
    return B


def main():
    rng = np.random.default_rng(126)
    print("=" * 100)
    print("126. THE BALANCE CONJECTURE:  det(L) * rho_q(L\\0)  <=  theta(q)^h - 1")
    print("     for INTEGRAL, BALANCED L.   ratio = LHS/RHS must be <= 1.")
    print("=" * 100)
    for q in (0.3, 0.5052, 0.7):
        print(f"\n  q = {q}   (theta(q) = {theta(q):.6f})")
        print(f"{'lattice':>14} {'h':>3} {'det':>8} {'lam_1^2':>8} {'lam_h^2':>9}"
              f" {'balanced':>9} {'ratio':>12}")
        rows = []
        for h in (2, 3, 4, 5):
            R = 7 if h <= 4 else 5
            for nm, B in families(h):
                d = float(abs(np.linalg.det((B @ B.T).astype(float))) ** 0.5)
                rho, l1, lh = enum_stats(B, q, R)
                bal = abs(lh - l1) < 1e-9
                ratio = d * rho / (theta(q) ** h - 1)
                rows.append((nm, h, d, l1, lh, bal, ratio))
            # random knapsack sublattices of Z^h (integral, det = P)
            for _ in range(6):
                P = int(rng.integers(20, 400))
                while not is_prime(P):
                    P += 1
                a = rng.integers(1, P, size=h)
                B = knapsack_basis(a, P, h)
                rho, l1, lh = enum_stats(B, q, R)
                bal = abs(lh - l1) < 1e-9
                rows.append((f"knapsack P={P}", h, float(P), l1, lh, bal, P * rho / (theta(q) ** h - 1)))
        worst_bal = 0.0
        for nm, h, d, l1, lh, bal, r in rows:
            if bal:
                worst_bal = max(worst_bal, r)
            flag = "  <== VIOLATES" if (bal and r > 1 + 1e-9) else ""
            if bal or r > 1:
                print(f"{nm:>14} {h:3d} {d:8.3f} {l1:8.1f} {lh:9.1f} {str(bal):>9}"
                      f" {r:12.6f}{flag}")
        print(f"    worst ratio among BALANCED lattices at this q: {worst_bal:.6f}")

    print()
    print("=" * 100)
    print("  BALANCE IS NECESSARY: the unbalanced counterexample families")
    print("=" * 100)
    q = 0.5052
    for h, P in ((4, 101), (4, 1009), (5, 101)):
        B = np.diag([P] + [1] * (h - 1)).astype(np.int64)
        rho, l1, lh = enum_stats(B, q, 6)
        print(f"    P Z + Z^{h-1}, P={P:5d}: lambda_1^2={l1:.0f} lambda_h^2={lh:.0f}"
              f"  ratio = {P*rho/(theta(q)**h - 1):10.3f}   (balanced: {abs(lh-l1)<1e-9})")


if __name__ == "__main__":
    main()
