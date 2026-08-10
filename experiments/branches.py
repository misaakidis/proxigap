#!/usr/bin/env python3
"""
The ROTATION branch and the REFLECTION branch of the symmetry conjecture, as syndrome families.

Syndrome coordinates: s = (a_k, ..., a_{n-1}), index t = j - k.  Torus T_a : a_j -> h^{aj} a_j.
Reflection R_a := T^a R : a_j -> h^{aj} a_{M-j},  M := n+k-1  (syndrome_tools / ORCH_the_reflection).

STRUCTURAL FACT (proved by inspection, verified in code): for k = n/2 and n a power of 2,
M = 3n/2 - 1 is ODD, so 2r = M (mod m) has NO solution for even m.  Hence NO nonzero syndrome is
fixed by both a nontrivial rotation and a reflection: <C_m, R_a>-fixed = {0} for every m >= 2.
The two branches are DISJOINT families, and "max over dihedral subgroups" means the order-2
subgroups <R_a>.

  ROTATION branch  C_m :  supp(s) inside one residue class mod m.  Free dim = (n-k)/m.
  REFLECTION branch <R_a> : s_{M-j} = c h^{-aj} s_j, c^2 = h^{aM}.  Free dim = (n-k)/2.

Exhaustively enumerable only when the free dimension is small; both branches are sampled
identically when it is not.  Agent's work.  NOT vouched by the orchestrator.
"""
import sys
from math import gcd
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")


def proj_reps_on(q, positions, r, rng=None, nsample=None):
    """syndromes in F_q^r supported inside `positions`, first nonzero = 1 (projective reps).
    If nsample is given, sample that many instead of enumerating."""
    m = len(positions)
    if nsample is not None:
        S = np.zeros((nsample, r), dtype=np.int64)
        V = rng.integers(0, q, size=(nsample, m))
        nz = V.any(axis=1)
        V = V[nz]
        lead = np.argmax(V != 0, axis=1)
        inv = np.array([0] + [pow(x, q - 2, q) for x in range(1, q)], dtype=np.int64)
        V = (V * inv[V[np.arange(len(V)), lead]][:, None]) % q
        S = np.zeros((len(V), r), dtype=np.int64)
        for a, p in enumerate(positions):
            S[:, p] = V[:, a]
        return S
    blocks = []
    for lead in range(m):
        t = m - lead - 1
        cnt = q ** t
        digs = np.empty((cnt, t), dtype=np.int64)
        x = np.arange(cnt, dtype=np.int64)
        for j in range(t - 1, -1, -1):
            digs[:, j] = x % q
            x //= q
        V = np.concatenate([np.zeros((cnt, lead), dtype=np.int64),
                            np.ones((cnt, 1), dtype=np.int64), digs], axis=1)
        S = np.zeros((cnt, r), dtype=np.int64)
        for a, p in enumerate(positions):
            S[:, p] = V[:, a]
        blocks.append(S)
    return np.concatenate(blocks, axis=0)


def hpow(ctx, e):
    v = 1
    for _ in range(e % ctx.n):
        v = ctx.MUL[v, ctx.pts[1]]
    return v


def rotation_family(ctx, m, rng=None, nsample=None):
    """all (or nsample) projective syndrome classes with supp in one residue class mod m."""
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    out = []
    for res in range(m):
        pos = [t for t in range(r) if (k + t) % m == res]
        if not pos:
            continue
        out.append(proj_reps_on(q, pos, r, rng=rng, nsample=nsample))
    return np.concatenate(out, axis=0)


def reflection_family(ctx, a_list=(0, 1), rng=None, nsample=None, pairs_only=None):
    """projective syndrome classes fixed up to a scalar by R_a = T^a R.
    pairs_only: if an int p, restrict the support to p reflection-orbit pairs {j, M-j}."""
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    M = n + k - 1
    half = r // 2
    out, meta = [], []
    for a in a_list:
        target = hpow(ctx, a * M)
        cs = [c for c in range(1, q) if ctx.MUL[c, c] == target]
        for c in cs:
            if pairs_only is None:
                free = proj_reps_on(q, list(range(half)), half, rng=rng, nsample=nsample)
            else:
                blocks = []
                import itertools
                for combo in itertools.combinations(range(half), pairs_only):
                    blocks.append(proj_reps_on(q, list(combo), half))
                free = np.concatenate(blocks, axis=0)
            S = np.zeros((len(free), r), dtype=np.int64)
            S[:, :half] = free
            for t in range(half):
                j = k + t
                # s_{M-j} = c * h^{-a j} * s_j ; index of M-j is (M-j)-k = r-1-t
                S[:, r - 1 - t] = ctx.MUL[ctx.MUL[c, ctx.INV[hpow(ctx, a * j)]], free[:, t]]
            # verify the fixed-point equation on every coordinate
            for t in range(r):
                j = k + t
                lhs = ctx.MUL[hpow(ctx, a * j), S[:, r - 1 - t]]
                assert np.all(lhs == ctx.MUL[c, S[:, t]]), (a, c, t)
            out.append(S)
            meta += [(a, c)] * len(S)
    if not out:
        return np.zeros((0, r), dtype=np.int64), []
    return np.concatenate(out, axis=0), meta


def pair_family(ctx, npairs=1):
    """ALL projective syndrome classes supported inside `npairs` reflection-orbit pairs
    {j, M-j} -- a superset of the reflection-fixed ones with that support."""
    import itertools
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    half = r // 2
    out = []
    for combo in itertools.combinations(range(half), npairs):
        pos = sorted([t for t in combo] + [r - 1 - t for t in combo])
        out.append(proj_reps_on(q, pos, r))
    return np.concatenate(out, axis=0)


def torus_canon(ctx, S):
    """canonical form of each syndrome under the torus x scalars; returns encoded int64 keys."""
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    use_int = q ** r < 2 ** 62
    best = None
    for a in range(n):
        diag = np.array([hpow(ctx, a * (k + t)) for t in range(r)], dtype=np.int64)
        G = ctx.MUL[S, diag[None, :]]
        nz = G != 0
        anynz = nz.any(axis=1)
        lead = np.argmax(nz, axis=1)
        lv = G[np.arange(len(G)), lead]
        sc = np.where(anynz, ctx.INV[np.maximum(lv, 1)], 1)
        G = ctx.MUL[sc[:, None], G]
        key = np.zeros(len(G), dtype=np.int64 if use_int else object)
        for t in range(r):
            key = key * q + G[:, t]
        if not use_int:
            key = np.array([int(x) for x in key], dtype=object)
        best = key if best is None else np.minimum(best, key)
    return best


def dedupe(ctx, S):
    keys = torus_canon(ctx, S)
    if keys.dtype != object:
        _, idx = np.unique(keys, return_index=True)
    else:
        _, idx = np.unique(np.array([str(x) for x in keys]), return_index=True)
    return S[np.sort(idx)]
