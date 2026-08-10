#!/usr/bin/env python3
"""Level-2 count (words of agreement exactly k+2, i.e. weight exactly 6 at u=16) for MANY
syndromes at once.  For each w-subset E of mu_u the condition "s in span(E)" is K_E s = 0 with
K_E a basis of the left null space of the (u-k) x w column matrix; stacking over all E makes the
whole scan a single matmul.  N_w -> B_w by the triangular inversion.  Exact (prime fields,
integers < (u-k)(q-1)^2 in float64, asserted).  Agent's work.  NOT vouched by the orchestrator."""
import sys, itertools
from math import comb
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")


class L2:
    def __init__(self, ctx, wmax):
        n, k, q = ctx.n, ctx.k, ctx.q
        self.n, self.k, self.q, self.wmax = n, k, q, wmax
        r = n - k
        V = np.zeros((n, r), dtype=np.int64)
        for i, x in enumerate(ctx.pts):
            v = x
            for j in range(r):
                V[i, j] = v
                v = ctx.MUL[v, x]
        self.K = {}
        for w in range(wmax + 1):
            rows = []
            for E in itertools.combinations(range(n), w):
                M = V[list(E), :].T % q if w else np.zeros((r, 0), dtype=np.int64)
                A = np.concatenate([M, np.eye(r, dtype=np.int64)], axis=1)
                # gauss-jordan over F_q pivoting only in the first w columns
                r0 = 0
                for c in range(w):
                    p = next((rr for rr in range(r0, r) if A[rr, c] % q), None)
                    if p is None:
                        continue
                    A[[r0, p]] = A[[p, r0]]
                    A[r0] = (A[r0] * pow(int(A[r0, c]) % q, q - 2, q)) % q
                    for rr in range(r):
                        if rr != r0 and A[rr, c] % q:
                            A[rr] = (A[rr] - A[rr, c] * A[r0]) % q
                    r0 += 1
                rows.append(A[r0:, w:] % q)
            self.K[w] = (np.concatenate(rows, axis=0).astype(np.float64) if rows
                         else np.zeros((0, r)), [len(x) for x in rows])
        self.qinv = 1.0 / q

    def B(self, S, chunk=1500):
        """S: (m, n-k) syndromes -> (m, wmax+1) exact weight distribution B_0..B_wmax."""
        q, n = self.q, self.n
        m = len(S)
        N = np.zeros((m, self.wmax + 1), dtype=np.int64)
        Sf = S.astype(np.float64).T
        for w in range(self.wmax + 1):
            Kw, sizes = self.K[w]
            nrows = Kw.shape[0]
            if nrows == 0:
                N[:, w] = comb(n, w)
                continue
            per = sizes[0]
            cnt = np.zeros(m, dtype=np.int64)
            for c0 in range(0, m, chunk):
                D = Kw @ Sf[:, c0:c0 + chunk]
                D *= self.qinv
                ok = np.abs(D - np.rint(D)) < 1e-9
                ok = ok.reshape(len(sizes), per, -1).all(axis=1)
                cnt[c0:c0 + chunk] = ok.sum(axis=0)
            N[:, w] = cnt
        B = np.zeros_like(N)
        for w in range(self.wmax + 1):
            acc = N[:, w].copy()
            for v in range(w):
                acc -= B[:, v] * comb(n - v, w - v)
            B[:, w] = acc
        return B
