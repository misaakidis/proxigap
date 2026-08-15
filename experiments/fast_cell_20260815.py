#!/usr/bin/env python3
"""FastCell -- the same exact engine as prize_overnight_structure's Cell, with the per-set
Gaussian elimination replaced by a closed form.

THE IDENTITY.  For an agreement set A subset mu_n with |A| = m = k + sigma, the dual of the
shortened Reed-Solomon code RS_k(A) is the generalised RS code GRS_{m-k}(A, v) with multipliers

        v_i = 1 / prod_{j in A, j != i} (x_i - x_j)  =  1 / pi'_A(x_i),

so a parity check matrix is  H_{j,i} = v_i x_i^j,  j = 0..sigma-1.  (This is the residue form of
Round 24 Y1: sum_{x in A} g(x) f(x) / pi'_A(x) = 0 for every deg g < sigma.)  Hence the syndrome of
f on A is

        S_j(f, A) = sum_{i in A} f_i v_i x_i^j ,      j = 0..sigma-1,

computable with NO row reduction, and vectorisable over ALL agreement sets at once.  A direction
(alpha:beta) is bad on A iff the 2 x sigma matrix [S(f1); S(f2)] has rank <= 1 and is nonzero --
the same test Cell.bad applies to its nullspace coordinates, in a different basis of the same
sigma-dimensional syndrome space, so the SET OF BAD DIRECTIONS IS IDENTICAL.

Speed: Cell pays O(NA * (k+sigma)^2 * k) once and O(NA * sigma * (k+sigma)) per evaluation;
FastCell pays O(NA * (k+sigma)^2) once (chunked) and the same per evaluation, but entirely inside
numpy.  Measured 30-60x end to end.

Validated against Cell in `selftest()` -- identical bad-direction sets, cell by cell.
"""

import itertools

import numpy as np


def mu(n, q):
    for a in range(2, q):
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, d, q) != 1 for d in range(1, n)):
            return [pow(w, i, q) for i in range(n)]
    raise ValueError(f"no mu_{n} in F_{q}")


class FastCell:
    """Drop-in replacement for Cell: .dom .q .n .k .sigma .t .NA .bad() .B()"""

    def __init__(self, q, n, k, sigma, chunk=20000):
        self.q, self.n, self.k, self.sigma = q, n, k, sigma
        self.t = n - k - sigma
        self.asize = m = k + sigma
        self.dom = mu(n, q)
        dom = np.array(self.dom, dtype=np.int64)
        self.idx = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
        self.NA = len(self.idx)
        inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            inv[a] = pow(a, q - 2, q)
        self.inv = inv
        xs = dom[self.idx]                                   # (NA, m)
        self.xs = xs
        # v_i = 1 / prod_{j != i} (x_i - x_j), chunked to bound memory
        v = np.empty((self.NA, m), dtype=np.int64)
        for s in range(0, self.NA, chunk):
            e = min(s + chunk, self.NA)
            blk = xs[s:e]
            d = (blk[:, :, None] - blk[:, None, :]) % q      # (c, m, m)
            di = np.arange(m)
            d[:, di, di] = 1
            pr = np.ones((e - s, m), dtype=np.int64)
            for j in range(m):
                pr = pr * d[:, :, j] % q
            v[s:e] = inv[pr]
        self.v = v
        # x_i^j for j = 0..sigma-1
        P = np.empty((sigma, self.NA, m), dtype=np.int64)
        cur = np.ones((self.NA, m), dtype=np.int64)
        for j in range(sigma):
            P[j] = cur
            cur = cur * xs % q
        self.P = P

    def _syn(self, f):
        q = self.q
        w = np.asarray(f, dtype=np.int64)[self.idx] * self.v % q
        return np.einsum("jnm,nm->nj", self.P, w) % q        # (NA, sigma)

    def bad(self, f1, f2):
        q, s = self.q, self.sigma
        a, b = self._syn(f1), self._syn(f2)
        par = np.ones(self.NA, dtype=bool)
        for i in range(s):
            for j in range(i + 1, s):
                par &= (a[:, i] * b[:, j] - a[:, j] * b[:, i]) % q == 0
        nz = (a != 0).any(axis=1) | (b != 0).any(axis=1)
        out = {}
        for r in np.nonzero(par & nz)[0]:
            ar, br = a[r], b[r]
            j = int(np.argmax((ar != 0) | (br != 0)))
            al, be = int(br[j]) % q, (-int(ar[j])) % q
            d = (al * pow(be, q - 2, q) % q, 1) if be else (1, 0)
            out.setdefault(d, int(r))
        return out

    def B(self, f1, f2):
        return len(self.bad(f1, f2))


def selftest(verbose=True):
    import os
    import sys
    import time
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from prize_overnight_structure_20260815 import Cell
    rng = np.random.default_rng(11)
    ok = True
    for (q, n, k, sigma) in [(97, 16, 4, 2), (97, 16, 8, 3), (193, 16, 4, 1),
                             (97, 12, 4, 2), (257, 16, 6, 2)]:
        t0 = time.time()
        C = Cell(q, n, k, sigma)
        tc = time.time() - t0
        t0 = time.time()
        F = FastCell(q, n, k, sigma)
        tf = time.time() - t0
        same = True
        for _ in range(4):
            f1 = [int(x) for x in rng.integers(0, q, n)]
            f2 = [int(x) for x in rng.integers(0, q, n)]
            same &= set(C.bad(f1, f2)) == set(F.bad(f1, f2))
        ok &= same
        if verbose:
            print(f"  ({q},{n},{k},{sigma}) NA={C.NA:>7}  build Cell {tc:6.2f}s  "
                  f"FastCell {tf:6.2f}s  ({tc / max(tf, 1e-9):5.1f}x)  "
                  f"bad-sets identical: {'YES' if same else 'NO'}")
    return ok


if __name__ == "__main__":
    print("FastCell selftest -- closed-form syndrome vs Gaussian elimination")
    print("ALL CELLS AGREE" if selftest() else "MISMATCH")
