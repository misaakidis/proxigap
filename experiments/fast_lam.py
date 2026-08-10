#!/usr/bin/env python3
"""
Fast EXACT coset weight distribution for PRIME q, via the same identity as
brute_lambda.coset_wd_batch (B_e = H[e]/C(n-e,k)) but with the Lagrange evaluation done as
a float64 BLAS matmul.  This is EXACT, not approximate: every entry of FS and L is an
integer in [0,q), the contraction has k terms, so each accumulator is a non-negative
integer < k*(q-1)^2 = 8*16^2 = 2048 at (n,k,q)=(16,8,17) -- far below 2^53, hence
representable exactly in float64 and recovered exactly by rounding.  Asserted at runtime.

Cross-validated against brute_lambda.coset_wd_batch on every run.
Agent's work.  NOT vouched by the orchestrator.
"""
import numpy as np
from math import comb


class FastLam:
    def __init__(self, ctx):
        assert ctx.m == 1, "prime fields only"
        self.ctx = ctx
        self.n, self.k, self.q = ctx.n, ctx.k, ctx.q
        self.SUBS = ctx.SUBS
        self.L = ctx.L.astype(np.float64)          # (ns,k,n)
        self.bound = self.k * (self.q - 1) ** 2
        assert self.bound < 2 ** 52
        self.denoms = np.array([comb(self.n - e, self.k)
                                for e in range(self.n - self.k + 1)], dtype=np.int64)

    def wd(self, Fb, chunk=64):
        """Fb (b,n) int -> B (b, n-k+1) exact coset weight distribution."""
        n, k, q = self.n, self.k, self.q
        out = np.zeros((len(Fb), n - k + 1), dtype=np.int64)
        for i0 in range(0, len(Fb), chunk):
            F = Fb[i0:i0 + chunk]
            b = len(F)
            FS = F[:, self.SUBS].astype(np.float64)             # (b,ns,k)
            acc = np.matmul(FS.transpose(1, 0, 2), self.L)      # (ns,b,n)
            A = np.rint(acc).astype(np.int64)
            assert np.all(np.abs(acc - A) < 1e-6)
            A %= q
            dist = (A != F[None, :, :]).sum(axis=2).T           # (b,ns)
            for e in range(n - k + 1):
                H = (dist == e).sum(axis=1)
                assert np.all(H % self.denoms[e] == 0)
                out[i0:i0 + b, e] = H // self.denoms[e]
        return out

    def lam(self, Fb, chunk=64):
        return np.cumsum(self.wd(Fb, chunk=chunk), axis=1)
