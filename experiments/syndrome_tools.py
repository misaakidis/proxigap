#!/usr/bin/env python3
"""
Syndrome coordinates and the exact form of the torus stabiliser.

Every f on mu_n is uniquely a polynomial of degree < n:  f_i = sum_j a_j x_i^j,
a_j = n^{-1} sum_i f_i x_i^{-j}.  C = RS[mu_n,k] = {a_k = ... = a_{n-1} = 0}, so the
coset f+C is exactly the vector  s(f) = (a_k, ..., a_{n-1}) in F_q^{n-k}.

The torus acts by f(x) -> f(zeta x), i.e.  a_j -> zeta^j a_j  -- DIAGONAL with character j.
Hence, with J = supp(s(f)) subset {k,...,n-1}:

    LINEAR      stabiliser order = gcd(J union {n})
    PROJECTIVE  stabiliser order = gcd({j - j0 : j in J} union {n})   (= n if |J| <= 1)

So "coset with projective stabiliser order divisible by h" <=> "J lies in a single residue
class mod h".  That makes Lambda_H EXACTLY computable: enumerate the h-arithmetic-progression
subspaces of the syndrome space.

Agent's work.  NOT vouched by the orchestrator.
"""
import sys
from math import gcd
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")


def syndrome_matrix(ctx):
    """(n, n-k) matrix W with s(f)_t = sum_i f_i * W[i,t], t = 0..n-k-1 meaning a_{k+t}.
    a_j = n^{-1} sum_i f_i x_i^{-j}."""
    n, k, q = ctx.n, ctx.k, ctx.q
    MUL, INV, ADD = ctx.MUL, ctx.INV, ctx.ADD
    ninv = INV[_int_in_field(ctx, n % ctx.p if ctx.m == 1 else n)]
    W = np.zeros((n, n - k), dtype=np.int64)
    for i, x in enumerate(ctx.pts):
        xi = INV[x]
        v = 1
        for j in range(n):
            if j >= k:
                W[i, j - k] = MUL[ninv, v]
            v = MUL[v, xi]
    return W


def _int_in_field(ctx, m):
    """image of the integer m in F_q, as a field index."""
    acc, one = 0, 1
    for _ in range(m % ctx.p):
        acc = ctx.ADD[acc, one]
    return acc


def synd(ctx, Fb, W):
    """Fb (b,n) -> (b, n-k) syndromes."""
    acc = np.zeros((len(Fb), ctx.n - ctx.k), dtype=np.int64)
    for i in range(ctx.n):
        acc = ctx.ADD[acc, ctx.MUL[Fb[:, i][:, None], W[None, i, :]]]
    return acc


def stab_from_syndrome(S, n, k):
    """S (b, n-k) syndromes -> (lin, prj) stabiliser orders, per row."""
    b = len(S)
    lin = np.zeros(b, dtype=np.int64)
    prj = np.zeros(b, dtype=np.int64)
    for r in range(b):
        J = [k + t for t in range(S.shape[1]) if S[r, t] != 0]
        if not J:
            lin[r] = prj[r] = n
            continue
        g = n
        for j in J:
            g = gcd(g, j)
        lin[r] = g
        g2 = n
        for j in J[1:]:
            g2 = gcd(g2, j - J[0])
        prj[r] = g2
    return lin, prj


def words_from_syndrome(ctx, S):
    """(b,n-k) syndromes -> (b,n) words f_i = sum_t S[t] x_i^{k+t}."""
    n, k = ctx.n, ctx.k
    V = np.zeros((n, n - k), dtype=np.int64)
    for i, x in enumerate(ctx.pts):
        v = 1
        for j in range(k):
            v = ctx.MUL[v, x]
        for t in range(n - k):
            V[i, t] = v
            v = ctx.MUL[v, x]
    F = np.zeros((len(S), n), dtype=np.int64)
    for t in range(n - k):
        F = ctx.ADD[F, ctx.MUL[S[:, t][:, None], V[None, :, t]]]
    return F
