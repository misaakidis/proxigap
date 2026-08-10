#!/usr/bin/env python3
"""
EXACT Lambda over all cosets with a NONTRIVIAL stabiliser in the DIHEDRAL monomial
automorphism group <T, R> of order 2n (see dihedral_stab.py).

Torus-fixed part: syndrome support inside one residue class mod h  (syndrome_tools).
Reflection-fixed part: T^a R fixes s up to scalar c iff
    h^{a(k+t)} s_{r-1-t} = c s_t   for all t,   r = n-k,
which forces c^2 = h^{a(2k+r-1)} and then determines the second half of s from the first.
Reflections T^a R with a of the same parity are conjugate under the torus
(T^b (T^a R) T^{-b} = T^{a+2b} R) and conjugate subgroups give the same Lambda_H, so only
a in {0,1} needs enumerating.  Lambda(c*s) = Lambda(s), so only projective reps of the
free half are enumerated.

Agent's work.  NOT vouched by the orchestrator.
"""
import sys
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from syndrome_tools import words_from_syndrome


def reflection_fixed_syndromes(ctx, a_list=(0, 1)):
    """all projective reps of syndromes fixed up to scalar by T^a R, for a in a_list."""
    n, k, q = ctx.n, ctx.k, ctx.q
    r = n - k
    assert r % 2 == 0
    half = r // 2
    # h^{m} table
    hp = np.ones(2 * n, dtype=np.int64)
    for m in range(1, 2 * n):
        hp[m] = ctx.MUL[hp[m - 1], ctx.pts[1]]
    out = []
    meta = []
    # projective reps of the free half
    reps = []
    for lead in range(half):
        t = half - lead - 1
        cnt = q ** t
        digs = np.empty((cnt, t), dtype=np.int64)
        x = np.arange(cnt, dtype=np.int64)
        for j in range(t - 1, -1, -1):
            digs[:, j] = x % q
            x //= q
        blk = np.concatenate([np.zeros((cnt, lead), dtype=np.int64),
                              np.ones((cnt, 1), dtype=np.int64), digs], axis=1)
        reps.append(blk)
    reps = np.concatenate(reps, axis=0)
    for a in a_list:
        target = hp[(a * (2 * k + r - 1)) % n]
        cs = [c for c in range(1, q) if ctx.MUL[c, c] == target]
        for c in cs:
            S = np.zeros((len(reps), r), dtype=np.int64)
            S[:, :half] = reps
            for t in range(half):
                # s_{r-1-t} = c * h^{-a(k+t)} * s_t
                inv = ctx.INV[hp[(a * (k + t)) % n]]
                S[:, r - 1 - t] = ctx.MUL[ctx.MUL[c, inv], reps[:, t]]
            # verify
            for t in range(r):
                lhs = ctx.MUL[hp[(a * (k + t)) % n], S[:, r - 1 - t]]
                assert np.all(lhs == ctx.MUL[c, S[:, t]]), (a, c, t)
            out.append(S)
            meta.append((a, c))
    return (np.concatenate(out, axis=0) if out else np.zeros((0, r), dtype=np.int64)), meta
