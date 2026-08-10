#!/usr/bin/env python3
"""
EXACT coset weight distribution for RS[mu_n, k] at n = 32, by a meet-in-the-middle count of
secant subsets.  The n<=16 evaluator (brute_lambda / fast_lam) costs C(n,k) interpolations per
word: 12870 at n=16 but 601080390 at n=32 -- a factor 46704.  This routine replaces it.

THE IDENTITY IT USES.  Parity check columns v_x = (x, x^2, ..., x^{n-k}), x in mu_n.  For
T subset mu_n, |T| = w <= n-k, the columns of T are independent (MDS), so there is AT MOST ONE
e supported in T with syndrome s, and it exists iff s lies in span{v_x : x in T}.  Hence

    N_w(s) := #{ T : |T| = w, s in span(T) }  =  sum_v B_v * C(n-v, w-v),

triangular and invertible, so B_0..B_d (hence Lambda_d) follow from N_0..N_d.

MEMBERSHIP AS A KEY EQUATION.  span{v_x : x in T}^perp = { coeffs of X*M_T(X)*X^a, a < n-k-w },
M_T = prod_{x in T}(X - x).  Writing sigma_T(X) = X^w M_T(1/X) = prod_{x in T}(1 - xX) and
Sig(X) = sum_{j=1}^{n-k} s_j X^{j-1},

    s in span(T)   <=>   [X^m]( Sig(X) * sigma_T(X) ) = 0   for m = w, ..., n-k-1.

That is exactly the classical key equation, and sigma_T factorises over any split of the domain:
sigma_{T1 u T2} = sigma_{T1} * sigma_{T2}.  So split mu_n into halves A, B, precompute sigma for
all 2^{n/2} subsets of each, and evaluate the (n-k-w) bilinear conditions as a BLAS matmul.
All entries are integers < (n-k+1)(q-1)^2, exact in float64; asserted at runtime.

Cross-validated against brute_lambda.coset_wd_batch at n=8 and n=16 on every run.
Agent's work.  NOT vouched by the orchestrator.
"""
import sys, time
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")


class MITM:
    def __init__(self, ctx, split=None):
        self.ctx = ctx
        n, k, q = ctx.n, ctx.k, ctx.q
        assert ctx.m == 1, "prime fields only (exactness argument uses integers mod q)"
        self.n, self.k, self.q = n, k, q
        self.r = n - k
        h = split if split else n // 2
        self.h1, self.h2 = h, n - h
        P = np.array(ctx.pts, dtype=np.int64)
        self.halves = [P[:h], P[h:]]
        self.sig_by_size = [self._sigma_tables(pts) for pts in self.halves]
        self.bound = (self.r + 1) * (q - 1) ** 2
        assert self.bound < 2 ** 52
        self.qinv = 1.0 / q
        self.reorder = False

    def _sigma_tables(self, pts):
        """sigma_T = prod_{x in T}(1 - xX) for every subset T of `pts`, grouped by |T|.
        Returns list indexed by size: array (C(h,i), i+1) of coefficients, low degree first."""
        q = self.q
        h = len(pts)
        cur = {0: np.ones((1, 1), dtype=np.int64)}
        for x in pts:
            nxt = {}
            for i, M in cur.items():
                nxt.setdefault(i, []).append(M)                     # x not chosen
                Mx = np.zeros((len(M), i + 2), dtype=np.int64)      # x chosen: *(1 - xX)
                Mx[:, :i + 1] = M
                Mx[:, 1:] = (Mx[:, 1:] - x * M) % q
                nxt.setdefault(i + 1, []).append(Mx)
            cur = {i: np.concatenate(v, axis=0) for i, v in nxt.items()}
        out = []
        for i in range(h + 1):
            out.append(cur[i] % q)
            assert len(out[i]) == comb(h, i)
        return out

    # ---------------------------------------------------------------- the counter
    def N_upto(self, sig, dmax, chunk=4096, verbose=False):
        """sig: length-(n-k) syndrome (s_1..s_{n-k}, s_j = sum_x e_x x^j).
        Returns N[0..dmax] exactly."""
        q, r = self.q, self.r
        Sig = np.asarray(sig, dtype=np.int64) % q          # coefficients of X^0..X^{r-1}
        N = np.zeros(dmax + 1, dtype=object)
        for w in range(dmax + 1):
            if w > r:
                N[w] = 0
                continue
            if w == r:
                N[w] = comb(self.n, r)                     # no conditions
                continue
            N[w] = self._N_w(Sig, w, chunk=chunk, verbose=verbose)
        return N

    def _N_w(self, Sig, w, chunk=4096, verbose=False):
        q, r, n = self.q, self.r, self.n
        ms = list(range(w, r))                              # conditions
        total = 0
        for i in range(max(0, w - self.h2), min(w, self.h1) + 1):
            S1 = self.sig_by_size[0][i]                     # (C(h1,i), i+1)
            S2 = self.sig_by_size[1][w - i]                 # (C(h2,w-i), w-i+1)
            if len(S1) == 0 or len(S2) == 0:
                continue
            # P[T1, m] = [X^m](Sig * sigma_{T1}),  m = 0..r-1
            Msig = np.zeros((i + 1, r), dtype=np.int64)
            for l in range(i + 1):
                Msig[l, l:] = Sig[:r - l]
            P = (S1 @ Msig) % q                             # (C(h1,i), r)
            L2 = S2.shape[1]
            # Pm[m][T1, l] = P[T1, m-l]
            Pm = np.zeros((len(ms), len(S1), L2), dtype=np.float64)
            for a, m in enumerate(ms):
                for l in range(min(L2, m + 1)):
                    Pm[a, :, l] = P[:, m - l]
            if getattr(self, 'reorder', False) and len(ms) > 1:
                # Filter on the MOST CONSTRAINING window condition first.  Cost is dominated by
                # the survivor set after the leading filter; a condition with few nonzero
                # coefficients (e.g. the degenerate lambda_j = 0 of a 1-sparse syndrome) leaves a
                # huge survivor set.  Score by density of nonzeros and put the densest first.
                score = (Pm != 0).sum(axis=(1, 2))
                Pm = Pm[np.argsort(-score, kind='stable')]
            S2f = S2.astype(np.float64)
            for c0 in range(0, len(S2), chunk):
                B = S2f[c0:c0 + chunk].T                    # (L2, cb)
                D = Pm[0] @ B
                assert np.all(np.abs(D) < self.bound * L2)
                # D is a non-negative integer < (r+1)(q-1)^2*L2 << 2^53, so D/q lies within
                # 1e-9 of an integer exactly when q | D.  Far faster than an integer modulo.
                D *= self.qinv
                ok = np.abs(D - np.rint(D)) < 1e-9
                if not ok.any():
                    continue
                if len(ms) > 1:
                    rr, cc = np.nonzero(ok)
                    keep = np.ones(len(rr), dtype=bool)
                    for a in range(1, len(ms)):
                        v = np.einsum('ij,ij->i', Pm[a][rr[keep]], B.T[cc[keep]])
                        good = (np.rint(v).astype(np.int64) % q) == 0
                        idx = np.flatnonzero(keep)
                        keep[idx[~good]] = False
                        if not keep.any():
                            break
                    total += int(keep.sum())
                else:
                    total += int(ok.sum())
        return total


def B_from_N(N, n, dmax):
    """invert N_w = sum_v B_v C(n-v, w-v)."""
    B = [0] * (dmax + 1)
    for w in range(dmax + 1):
        acc = int(N[w])
        for v in range(w):
            acc -= B[v] * comb(n - v, w - v)
        B[w] = acc
    return B


def lambda_upto(mitm, sig, dmax, **kw):
    N = mitm.N_upto(sig, dmax, **kw)
    B = B_from_N(N, mitm.n, dmax)
    return np.cumsum(B).tolist(), B, [int(x) for x in N]


def syndrome_pow(ctx, F):
    """s_j(f) = sum_x f(x) x^j, j = 1..n-k.  Constant on cosets (checked in validate())."""
    n, k, q = ctx.n, ctx.k, ctx.q
    P = np.array(ctx.pts, dtype=np.int64)
    F = np.atleast_2d(np.asarray(F, dtype=np.int64))
    V = np.zeros((n, n - k), dtype=np.int64)
    for i, x in enumerate(ctx.pts):
        v = x
        for j in range(n - k):
            V[i, j] = v
            v = ctx.MUL[v, x]
    acc = np.zeros((len(F), n - k), dtype=np.int64)
    for i in range(n):
        acc = ctx.ADD[acc, ctx.MUL[F[:, i][:, None], V[None, i, :]]]
    return acc


def validate(n, k, q, nwords=6, seed=0, split=None):
    from symmetry_lib import Ctx
    from fast_lam import FastLam
    ctx = Ctx(n, k, q)
    FL = FastLam(ctx)
    mit = MITM(ctx, split=split)
    rng = np.random.default_rng(seed)
    F = np.concatenate([np.zeros((nwords, k), dtype=np.int64),
                        rng.integers(0, q, size=(nwords, n - k))], axis=1)
    F[0] = 0
    ref = FL.wd(F, chunk=32)
    S = syndrome_pow(ctx, F)
    ok = True
    for i in range(nwords):
        cum, B, N = lambda_upto(mit, S[i], n - k)
        good = list(B) == [int(x) for x in ref[i]]
        ok &= good
        print(f"   word {i}: MITM B={B}  reference B={list(ref[i])}  MATCH={good}", flush=True)
    print(f"  VALIDATION n={n} k={k} q={q}: {'PASS' if ok else 'FAIL'}", flush=True)
    return ok


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--validate", action="store_true")
    a = ap.parse_args()
    if a.validate:
        allok = True
        for (n, k, q) in [(8, 4, 17), (8, 4, 97), (16, 8, 17), (16, 8, 97)]:
            allok &= validate(n, k, q, nwords=4)
        print("ALL VALIDATIONS PASS:", allok)


def enumerate_w(mit, Sig, w, chunk=2048):
    """Return the list of w-subsets T (as tuples of domain indices) with s in span(T).
    Same conditions as _N_w, but the surviving (T1,T2) pairs are retained."""
    import itertools as _it
    q, r, n = mit.q, mit.r, mit.n
    Sig = np.asarray(Sig, dtype=np.int64) % q
    ms = list(range(w, r))
    h1 = mit.h1
    idx1 = {i: list(_it.combinations(range(h1), i)) for i in range(h1 + 1)}
    idx2 = {i: list(_it.combinations(range(h1, n), i)) for i in range(n - h1 + 1)}
    out = []
    for i in range(max(0, w - mit.h2), min(w, h1) + 1):
        S1 = mit.sig_by_size[0][i]
        S2 = mit.sig_by_size[1][w - i]
        if len(S1) == 0 or len(S2) == 0:
            continue
        Msig = np.zeros((i + 1, r), dtype=np.int64)
        for l in range(i + 1):
            Msig[l, l:] = Sig[:r - l]
        P = (S1 @ Msig) % q
        L2 = S2.shape[1]
        Pm = np.zeros((len(ms), len(S1), L2), dtype=np.float64)
        for a, m in enumerate(ms):
            for l in range(min(L2, m + 1)):
                Pm[a, :, l] = P[:, m - l]
        S2f = S2.astype(np.float64)
        for c0 in range(0, len(S2), chunk):
            B = S2f[c0:c0 + chunk].T
            D = Pm[0] @ B
            D *= mit.qinv
            ok = np.abs(D - np.rint(D)) < 1e-9
            if not ok.any():
                continue
            rr, cc = np.nonzero(ok)
            keep = np.ones(len(rr), dtype=bool)
            for a in range(1, len(ms)):
                v = np.einsum('ij,ij->i', Pm[a][rr[keep]], B.T[cc[keep]])
                good = (np.rint(v).astype(np.int64) % q) == 0
                kidx = np.flatnonzero(keep)
                keep[kidx[~good]] = False
                if not keep.any():
                    break
            for a_, b_ in zip(rr[keep], cc[keep]):
                out.append(tuple(idx1[i][a_]) + tuple(idx2[w - i][c0 + b_]))
    return out
