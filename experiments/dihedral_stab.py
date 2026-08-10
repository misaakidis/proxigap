#!/usr/bin/env python3
"""
The FULL monomial automorphism group of C = RS[mu_n, k] that acts on the evaluation domain.

Besides the torus T_a : f(x) -> f(zeta^a x)  (rotation of coordinates), the reciprocal map
    R : f(x) -> x^{k-1} f(1/x)
is a monomial automorphism of C (it permutes mu_n by x -> 1/x and rescales coordinate i by
x_i^{k-1}; on polynomials of degree <= k-1 it is coefficient reversal, so R(C) = C).  R is an
involution and R T_a R = T_{-a}, so <T, R> is DIHEDRAL of order 2n.  Monomial maps preserve
Hamming weight, so Lambda is constant on <T,R>-orbits of cosets.

On syndrome coordinates s = (a_k, ..., a_{n-1}) (see syndrome_tools) and n = 2k:
    T_a : s_t -> h^{a(k+t)} s_t        (diagonal)
    R   : s_t -> s_{n-k-1-t}           (reversal)

We report the PROJECTIVE stabiliser order in the dihedral group (fixing the coset up to a
scalar, since Lambda(c*f) = Lambda(f)).

Agent's work.  NOT vouched by the orchestrator.
"""
import sys
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")


def dihedral_pstab(ctx, S):
    """S (b, n-k) syndromes -> (b,) order of the projective stabiliser in the dihedral group
    of order 2n, and a flag whether a REFLECTION is in the stabiliser."""
    n, k, q = ctx.n, ctx.k, ctx.q
    assert n == 2 * k
    r = n - k
    h = ctx.pts[1]                       # generator of mu_n
    pw = np.ones((n, n), dtype=np.int64)   # pw[a, j] = h^{a j}
    for a in range(n):
        v = 1
        for j in range(n):
            pw[a, j] = v
            v = ctx.MUL[v, ctx.pts[a]]
    b = len(S)
    order = np.zeros(b, dtype=np.int64)
    hasrefl = np.zeros(b, dtype=bool)
    Srev = S[:, ::-1]
    nz = S != 0
    anynz = nz.any(axis=1)
    lead = np.argmax(nz, axis=1)
    lv = S[np.arange(b), lead]
    cnt = np.zeros(b, dtype=np.int64)
    refl = np.zeros(b, dtype=bool)
    for a in range(n):
        diag = pw[a, k:n]                                  # h^{a(k+t)}
        for base, isr in ((S, False), (Srev, True)):
            G = ctx.MUL[base, diag[None, :]]
            gv = G[np.arange(b), lead]
            c = np.where(lv != 0, ctx.MUL[gv, ctx.INV[np.maximum(lv, 1)]], 0)
            hit = np.all(G == ctx.MUL[c[:, None], S], axis=1) & anynz
            cnt += hit
            if isr:
                refl |= hit
    order = np.where(anynz, cnt, 2 * n)
    hasrefl = np.where(anynz, refl, True)
    return order, hasrefl
