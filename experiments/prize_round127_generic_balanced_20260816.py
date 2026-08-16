#!/usr/bin/env python3
"""ROUND 127 -- conjecture 126-A tested on GENERIC balanced lattices.

R126 tested  det(L) * rho_q(L\\0) <= theta(q)^h - 1  only on Z^h, cZ^h, D_h, A_h
-- all highly symmetric.  The stated weakness was that no generic balanced
lattice had been tried.  Here is a generic family:

  take a positive-definite INTEGRAL Gram matrix Q with CONSTANT DIAGONAL a;
  if min_{z != 0} z^T Q z = a, then e_1..e_h are h independent minimal vectors,
  so lambda_1 = lambda_h = sqrt(a) and L is balanced.

Random symmetric integer off-diagonals give a genuinely generic such family, with
determinants ranging over many values.  This is the sharpest available test of
126-A.
"""
import sys
import itertools
from math import log2
import numpy as np


def theta(q, t=120):
    return 1.0 + 2.0 * sum(q ** (m * m) for m in range(1, t))


def shortest_and_rho(Q, q, R):
    """min_{z!=0} z^T Q z  and  rho_q(L\\0), by enumeration over |z_i| <= R."""
    h = Q.shape[0]
    Z = np.array(list(itertools.product(range(-R, R + 1), repeat=h)), dtype=np.int64)
    Z = Z[np.any(Z != 0, axis=1)]
    nsq = np.einsum('ij,jk,ik->i', Z, Q, Z)
    if nsq.min() <= 0:
        return None, None
    rho = float(np.sum(q ** nsq.astype(float)))
    return int(nsq.min()), rho


def main():
    rng = np.random.default_rng(127)
    print("=" * 100)
    print("127. CONJECTURE 126-A ON GENERIC BALANCED LATTICES")
    print("     Q integral, constant diagonal a, min = a  =>  lambda_1 = lambda_h = sqrt(a).")
    print("     ratio := det(L) * rho_q(L\\0) / (theta(q)^h - 1)   must be <= 1.")
    print("=" * 100)
    for q in (0.3, 0.5052, 0.7):
        print(f"\n  q = {q}")
        print(f"{'h':>3} {'#balanced tested':>17} {'det range':>22} {'max ratio':>11}"
              f" {'#violations':>12}")
        for h in (3, 4, 5):
            R = 4 if h <= 4 else 3
            found = 0
            worst = 0.0
            worst_Q = None
            viol = 0
            dets = []
            tries = 0
            while found < (200 if h <= 4 else 90) and tries < 40000:
                tries += 1
                a = int(rng.integers(2, 10))
                t = max(1, a // 2)
                E = np.zeros((h, h), dtype=np.int64)
                for i in range(h):
                    for j in range(i + 1, h):
                        E[i, j] = E[j, i] = int(rng.integers(-t, t + 1))
                Q = a * np.eye(h, dtype=np.int64) + E
                ev = np.linalg.eigvalsh(Q.astype(float))
                if ev.min() <= 1e-9:
                    continue
                mn, rho = shortest_and_rho(Q, q, R)
                if mn is None or mn != a:
                    continue                      # not balanced at the basis vectors
                found += 1
                d = float(np.linalg.det(Q.astype(float))) ** 0.5
                dets.append(d)
                ratio = d * rho / (theta(q) ** h - 1)
                if ratio > worst:
                    worst, worst_Q = ratio, Q.copy()
                if ratio > 1 + 1e-9:
                    viol += 1
            print(f"{h:3d} {found:17d} {f'{min(dets):.2f} .. {max(dets):.2f}':>22}"
                  f" {worst:11.6f} {viol:12d}")
            if viol:
                print("      WORST Q:\n", worst_Q)
    print()
    print("  A single violation would refute 126-A and would reopen everything")
    print("  downstream of it (R126 section D).  Zero violations across a generic")
    print("  family is the strongest evidence available at these dimensions.")


if __name__ == "__main__":
    main()
