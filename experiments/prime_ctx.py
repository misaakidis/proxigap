#!/usr/bin/env python3
"""TABLE-FREE prime-field context.  Same interface as symmetry_lib.Ctx (ADD/MUL/NEG/INV as
[]-indexable operators, pts, canon), but nothing is tabulated -- so q is limited only by int64,
not by a q x q array.  The tabulated Ctx stays intact as the regression oracle; this path is
cross-validated against it before use.  Agent's work.  NOT vouched by the orchestrator."""
import numpy as np


class _Bin:
    def __init__(self, q, add):
        self.q, self.add = q, add
    def __getitem__(self, idx):
        a, b = idx
        a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
        return ((a + b) if self.add else (a * b)) % self.q


class _Neg:
    def __init__(self, q): self.q = q
    def __getitem__(self, a): return (-np.asarray(a, dtype=np.int64)) % self.q


class _Inv:
    def __init__(self, q): self.q = q
    def __getitem__(self, a):
        a = np.asarray(a, dtype=np.int64) % self.q
        r = np.ones_like(a); base = a.copy(); e = self.q - 2
        while e:
            if e & 1: r = (r * base) % self.q
            base = (base * base) % self.q
            e >>= 1
        return r


def _order_n_elem(q, n):
    e = (q - 1) // n
    for a in range(2, 10000):
        h = pow(a, e, q)
        if pow(h, n // 2, q) != 1 and pow(h, n, q) == 1:
            return h
    raise RuntimeError("no element of order n")


class PrimeCtx:
    def __init__(self, n, k, q, build_subsets=False):
        assert (q - 1) % n == 0
        self.n, self.k, self.q, self.m, self.p = n, k, q, 1, q
        self.ADD = _Bin(q, True); self.MUL = _Bin(q, False)
        self.NEG = _Neg(q); self.INV = _Inv(q)
        h = _order_n_elem(q, n)
        pts, x = [], 1
        for _ in range(n):
            pts.append(x); x = x * h % q
        assert len(set(pts)) == n
        self.pts = pts
        self.P = np.array(pts, dtype=np.int64)
        self.tr = None
        self.Lk = self._lagrange(list(range(k)))

    def _lagrange(self, S):
        q, n, k = self.q, self.n, self.k
        P = self.P
        D = (P[:, None] - P[None, :]) % q
        Lk = np.zeros((k, n), dtype=np.int64)
        for j in range(k):
            num = np.ones(n, dtype=np.int64); den = 1
            for t in range(k):
                if t == j: continue
                num = num * D[:, S[t]] % q
                den = den * D[S[j], S[t]] % q
            Lk[j, :] = num * pow(int(den), q - 2, q) % q
        return Lk

    def canon(self, F):
        one = (F.ndim == 1)
        Fb = F[None, :] if one else F
        acc = np.zeros_like(Fb)
        for j in range(self.k):
            acc = (acc + Fb[:, j][:, None] * self.Lk[None, j, :]) % self.q
        out = (Fb - acc) % self.q
        return out[0] if one else out
