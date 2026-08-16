#!/usr/bin/env python3
"""ROUND 134 -- the theta series of p as a Z/p LATTICE GAUGE THEORY.

In the coefficient embedding, Z[zeta_n] = Z^h with h = phi(n), multiplication by
zeta is the NEGACYCLIC SHIFT, and p = {r : sum r_i alpha^i = 0 mod p} is one
global linear constraint on h sites.  That is a 1-dimensional lattice model with
h sites, on-site weight q^{r_i^2}, no nearest-neighbour coupling, and a single
global constraint.  Fourier-dualising the constraint introduces a Z/p gauge
field (a holonomy) c and DECOUPLES the sites:

    rho_sigma(p)  =  (1/p) * sum_{c=0}^{p-1} prod_{i=0}^{h-1} theta_3(c*alpha^i/p ; q)

    theta_3(x;q) = sum_{r in Z} q^{r^2} e^{2 pi i r x}     (positive for 0<q<1)

The c = 0 term is exactly theta(q)^h / p -- the Gaussian/random-lattice
heuristic.  So the ENTIRE residual is the statement that the sum over nontrivial
holonomies does not beat the trivial one: in gauge-theory language, that the
model sits in the trivial-holonomy phase.

By Poisson,  prod_i theta_3(c alpha^i/p) ~ sigma^h exp(-pi sigma^2 D(c)),
    D(c) = sum_i || c alpha^i / p ||^2      (distance to nearest integer),
so D is the ACTION of the holonomy c and small-D holonomies are the instantons.

This script verifies the identity exactly at small (n, p).
"""
import sys
import math
import itertools

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup


def theta3(x, q, R=40):
    """sum_{r in Z} q^{r^2} e^{2 pi i r x}  (real: 1 + 2 sum q^{r^2} cos 2 pi r x)."""
    s = 1.0
    for r in range(1, R + 1):
        t = q ** (r * r)
        if t < 1e-18:
            break
        s += 2.0 * t * math.cos(2.0 * math.pi * r * x)
    return s


def direct(h, p, alpha, q, B):
    """sum over r in p cap [-B,B]^h of q^{||r||^2}, by enumeration."""
    rng = np.arange(-B, B + 1)
    pw = np.array([pow(int(alpha), i, p) for i in range(h)], dtype=np.int64)
    tot = 0.0
    for tail in itertools.product(rng, repeat=h - 1):
        tail = np.array(tail, dtype=np.int64)
        syn_t = int((tail * pw[1:]).sum() % p)
        n2_t = int((tail * tail).sum())
        for r0 in rng:
            if (r0 * int(pw[0]) + syn_t) % p == 0:
                tot += q ** (n2_t + int(r0) * int(r0))
    return tot


def holonomy(h, p, alpha, q):
    """(1/p) sum_c prod_i theta_3(c alpha^i / p)."""
    pw = [pow(int(alpha), i, p) for i in range(h)]
    tot = 0.0
    for c in range(p):
        pr = 1.0
        for i in range(h):
            pr *= theta3((c * pw[i] % p) / p, q)
        tot += pr
    return tot / p


def action(h, p, alpha):
    """D(c) = sum_i ||c alpha^i/p||^2 for every c; returns (min over c!=0, mean)."""
    pw = np.array([pow(int(alpha), i, p) for i in range(h)], dtype=np.int64)
    c = np.arange(1, p, dtype=np.int64)
    x = (c[:, None] * pw[None, :]) % p
    d = np.minimum(x, p - x) / p
    D = (d * d).sum(axis=1)
    return float(D.min()), float(D.mean())


def main():
    print("=" * 100)
    print("134. rho_sigma(p) = (1/p) sum_c prod_i theta_3(c alpha^i / p ; q)   -- the holonomy form")
    print("=" * 100)
    print(f"{'n':>4} {'h':>3} {'p':>6} {'q':>6} {'direct sum':>16} {'holonomy sum':>16}"
          f" {'rel err':>10} {'c=0 term':>14}")
    for n, q, B in ((8, 0.5, 7), (8, 0.3, 6), (16, 0.3, 3), (16, 0.25, 3)):
        h = n // 2
        for p in [x for x in range(n + 1, 90, n) if is_prime(x)][:3]:
            alpha, _ = setup(n, p)
            d = direct(h, p, alpha, q, B)
            g = holonomy(h, p, alpha, q)
            c0 = theta3(0.0, q) ** h / p
            print(f"{n:4d} {h:3d} {p:6d} {q:6.2f} {d:16.10f} {g:16.10f}"
                  f" {abs(d-g)/max(g,1e-30):10.2e} {c0:14.10f}")
    print()
    print("  (direct enumeration is truncated to a box, so it is a slight UNDER-estimate;")
    print("   the holonomy sum is exact.)")

    print()
    print("=" * 100)
    print("THE HOLONOMY ACTION D(c) = sum_i ||c alpha^i / p||^2 -- where are the instantons?")
    print("=" * 100)
    print(f"{'n':>4} {'h':>3} {'p':>8} {'min D (c!=0)':>13} {'mean D = h/12':>14}"
          f" {'ratio':>8} {'#c':>9}")
    for n in (8, 16, 32):
        h = n // 2
        for p in [x for x in range(n + 1, 200000, n) if x > 1000 and is_prime(x)][:2]:
            alpha, _ = setup(n, p)
            mn, mean = action(h, p, alpha)
            print(f"{n:4d} {h:3d} {p:8d} {mn:13.6f} {mean:14.6f} {mn/mean:8.4f} {p-1:9d}")
    print()
    print("  min D over c != 0 is the LARGEST term after the trivial holonomy: it is")
    print("  exactly lambda_1 of the dual, i.e. the same short-vector question -- but the")
    print("  gauge form makes the target explicit:  sum_{c != 0} e^{-pi sigma^2 D(c)}")
    print("  must not exceed the c = 0 term times p * (target) / theta(q)^h.")


if __name__ == "__main__":
    main()
