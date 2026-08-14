#!/usr/bin/env python3
r"""E4: ARE THE BAD GAMMAS TORSION-STRUCTURED?

The surviving fundamental for the basin residue (after E3 killed rank
accounting): rich lines' incidence DATA is field-independent -- in particular
the bad gammas should be torsion-structured (small multiplicative order /
2-power order), because the skeleton mechanisms solve x^(a-b) = -gamma-type
equations on subgroup fibres.  If so, the whole incidence data of rich lines
lives in a field-independent catalogue and the parity+norms+Markov averaging
extends from configurations to LINES -- crossing the field-averaging boundary.

MEASURE at (q=97, n=16, k=2, t=11): multiplicative orders of the bad gammas of
the three richest skeleton pencils and a hybrid, vs the uniform-baseline order
distribution in F_97^* (orders divide 96 = 2^5*3; '2-power order' means
order | 32).  PRE-REGISTERED: skeleton bad gammas concentrate on 2-power
orders far above the uniform baseline (32/96 = 1/3).
"""
import random

import numpy as np

Q, N, T = 97, 16, 11
L = N - T


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


G = primitive_root(Q)
W16 = pow(G, (Q - 1) // 16, Q)
DOM = np.array([pow(W16, i, Q) for i in range(N)], dtype=np.int64)
c0, c1 = np.meshgrid(np.arange(Q), np.arange(Q), indexing="ij")
CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * DOM[None, :]) % Q).astype(np.int16)


def mono(a):
    return np.array([pow(int(x), a, Q) for x in DOM], dtype=np.int64)


def order(x):
    if x == 0:
        return 0
    for d in sorted(d for d in range(1, 97) if 96 % d == 0):
        if pow(x, d, Q) == 1:
            return d
    return 96


def bad_gammas(f1, f2):
    g = np.arange(Q, dtype=np.int64)
    P = ((f1[None, :] + g[:, None] * f2[None, :]) % Q).astype(np.int16)
    agree = (CW[:, None, :] == P[None, :, :]).sum(axis=2)
    return [int(x) for x in np.nonzero(agree.max(axis=0) >= L)[0]]


def report(name, gams):
    if not gams:
        print(f"  {name:>24}: none")
        return
    ords = [order(x) for x in gams if x]
    two = sum(1 for o in ords if 32 % o == 0)
    print(f"  {name:>24}: {len(gams):>3} bad gammas, orders = {sorted(ords)}")
    print(f"  {'':>24}  2-power-order fraction = {two}/{len(ords)}"
          f"   (uniform baseline 1/3)")


def main():
    print("E4: torsion structure of the bad gammas (q=97: orders divide 96;"
          " 2-power order means order | 32)")
    for a, b in ((9, 4), (8, 5), (13, 4)):
        report(f"skeleton ({a},{b})", bad_gammas(mono(a), mono(b)))
    rng = random.Random(9)
    f1, f2 = mono(9).copy(), mono(4).copy()
    for _ in range(2):
        (f1 if rng.random() < 0.5 else f2)[rng.randrange(N)] = rng.randrange(Q)
    best = bad_gammas(f1, f2)
    for _ in range(250):
        which, i = rng.randrange(2), rng.randrange(N)
        old = (f1 if which == 0 else f2)[i]
        (f1 if which == 0 else f2)[i] = rng.randrange(Q)
        v = bad_gammas(f1, f2)
        if len(v) >= len(best):
            best = v
        else:
            (f1 if which == 0 else f2)[i] = old
    report("hybrid (greedy)", best)
    # uniform baseline check
    base = [order(x) for x in range(1, Q)]
    frac = sum(1 for o in base if 32 % o == 0) / len(base)
    print(f"\n  exact uniform baseline: {frac:.3f} of F_97^* has 2-power order")


if __name__ == "__main__":
    main()
