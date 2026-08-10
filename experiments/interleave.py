#!/usr/bin/env python3
"""
INTERLEAVED LIST SIZE  Lambda(C^{=m}, d)  for C = RS[mu_n, k]  (ORCH_revalidating_the_source sec 2).

C^{=m} = {(u_1..u_m) : u_i in C}, a position is an error if ANY row disagrees.  So with
e_i = f_i - u_i, the joint error support is U = union_i supp(e_i) and

    Lambda(C^{=m}, d, f) = #{ (e_1..e_m) in prod_i (f_i + C) : |union_i supp(e_i)| <= d }.

EXACT REDUCTION, valid for every d <= n-k (the whole sub-capacity regime, delta <= 1-rho).
For |U| <= n-k a coset has AT MOST ONE element supported in U (two would differ by a nonzero
codeword of weight <= n-k < d_min).  So the tuple is DETERMINED by U, and:

  * e_i exists for all i  <=>  s_i in span{v_x : x in U} for all i  <=>  V := span(s_1..s_m)
    is contained in span(U);
  * union_i supp(e_i) = supp of the whole lifted subspace W_U = {e supported in U :
    syndrome(e) in V}, because for a subspace the union of supports of any spanning set is the
    same set.

Hence the count depends on the s_i ONLY through the subspace V they span, and

    Lambda(C^{=m}, d) = max over subspaces V of F_q^{n-k} with dim V <= m of
                        #{ U subset [n] : |U| <= d,  V subset span(U),  supp(W_U) = U }.

m enters only as a bound on dim V.  m = 1 gives the ordinary Lambda(C,d) (and reproduces its
scalar-invariance).  This is checked numerically against brute_lambda / fast_lam on every run.

Agent's work.  NOT vouched by the orchestrator.
"""
import sys, itertools, json, argparse
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")


class Interleave:
    def __init__(self, ctx, dmax):
        n, k, q = ctx.n, ctx.k, ctx.q
        assert dmax <= n - k, "reduction is valid only for d <= n-k"
        self.ctx, self.n, self.k, self.q, self.dmax = ctx, n, k, q, dmax
        self.r = n - k
        # parity columns v_x = (x, x^2, ..., x^{n-k})
        V = np.zeros((n, self.r), dtype=np.int64)
        for i, x in enumerate(ctx.pts):
            v = x
            for j in range(self.r):
                V[i, j] = v
                v = ctx.MUL[v, x]
        self.V = V
        self.Us = []
        self.Kperp = []     # rows spanning span(U)^perp : membership test K s = 0
        self.Solve = []     # c = Solve @ s  gives the coefficients of the lift
        for w in range(1, dmax + 1):
            for U in itertools.combinations(range(n), w):
                M = V[list(U), :].T                      # (r, w) columns v_x
                K, S = self._perp_and_solve(M)
                self.Us.append(U)
                self.Kperp.append(K)
                self.Solve.append(S)

    def _fmul(self, A, B):
        """matrix product over F_q using the field tables."""
        ctx = self.ctx
        A = np.atleast_2d(A); B = np.atleast_2d(B)
        out = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
        for t in range(A.shape[1]):
            out = ctx.ADD[out, ctx.MUL[A[:, t][:, None], B[None, t, :]]]
        return out

    def _rref(self, A, maxcol=None):
        """Gauss-Jordan over F_q (field tables), pivoting only on columns < maxcol."""
        ctx = self.ctx
        A = A.copy()
        rows, cols = A.shape
        maxcol = cols if maxcol is None else maxcol
        r0 = 0
        for c in range(maxcol):
            p = None
            for rr in range(r0, rows):
                if A[rr, c]:
                    p = rr
                    break
            if p is None:
                continue
            A[[r0, p]] = A[[p, r0]]
            A[r0] = ctx.MUL[ctx.INV[A[r0, c]], A[r0]]
            for rr in range(rows):
                if rr != r0 and A[rr, c]:
                    A[rr] = ctx.ADD[A[rr], ctx.NEG[ctx.MUL[A[rr, c], A[r0]]]]
            r0 += 1
            if r0 == rows:
                break
        return A, r0

    def _perp_and_solve(self, M):
        """M: (r, w), independent columns.  K spans the left null space (s in col(M) iff
        K s = 0); S gives the lift coefficients c = S s."""
        r, w = M.shape
        A = np.concatenate([M, np.eye(r, dtype=np.int64)], axis=1)
        # the identity block must be built with the FIELD's one, not the integer 1
        A[:, w:] = 0
        for i in range(r):
            A[i, w + i] = 1
        R, rank = self._rref(A, maxcol=w)
        assert rank == w, (rank, w)
        return R[w:, w:].copy(), R[:w, w:].copy()

    def lam_V(self, basis):
        """basis: (t, r) row basis of V (rows independent, t>=1).  Returns Lambda_d for
        d = 0..dmax as a cumulative list."""
        q = self.q
        t = len(basis)
        cnt = np.zeros(self.dmax + 1, dtype=np.int64)
        for idx, U in enumerate(self.Us):
            K, S = self.Kperp[idx], self.Solve[idx]
            if K.shape[0]:
                if np.any(self._fmul(basis, K.T)):
                    continue
            C = self._fmul(basis, S.T)          # (t, |U|) lift coefficients
            if not np.all(C.any(axis=0)):       # support of the lifted subspace must be all of U
                continue
            cnt[len(U)] += 1
        return np.cumsum(cnt)


def subspaces(q, r, dim, ctx):
    """all dim-dimensional subspaces of F_q^r, as row-reduced echelon bases."""
    out = []
    for piv in itertools.combinations(range(r), dim):
        free = [(i, c) for i in range(dim) for c in range(piv[i] + 1, r) if c not in piv]
        for vals in itertools.product(range(q), repeat=len(free)):
            B = np.zeros((dim, r), dtype=np.int64)
            for i in range(dim):
                B[i, piv[i]] = 1
            for (i, c), v in zip(free, vals):
                B[i, c] = v
            out.append(B)
    return out
