"""Pencil rigidity census (§43(c)): every pencil <Lambda_E, Lambda_E'> of locators of e-subsets of mu_N over F_p.

The split members of the pencil are h * (fibres of phi = f/g) with h = Lambda_{E cap E'}, t = |E cap E'|, fibre size
L = e - t. V(pencil) = 2 + #{c : |phi^{-1}(c) cap mu_N'| = L}, mu_N' = mu_N minus (E cup E'). Pencil lemma [P]:
V <= (N - t)/(e - t). Distinct pencils are counted with orbit weights under rotation (first vertex over rotation-orbit
representatives, second over all); a pencil with V vertices is met V(V-1) times as an ordered pair.
Glass prediction per pair (no fitting): extra fibres ~ Poisson(lambda), lambda = C(N - 2e + t, L) p^{-(L-1)}.
usage: python3 pencils.py N e p1 p2 ...   -> one line per (p, t): distinct pencils by V
"""
import sys, itertools
from math import comb
from collections import defaultdict
import numpy as np


def root(N, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // N, p)
        if pow(w, N // 2, p) != 1:
            return w


def run(N, e, p):
    w = root(N, p)
    dom = [pow(w, i, p) for i in range(N)]
    subs = list(itertools.combinations(range(N), e))
    idx = {s: i for i, s in enumerate(subs)}
    n = len(subs)
    Ev = np.ones((n, N), dtype=np.int64)
    for i, s in enumerate(subs):
        for a in s:
            Ev[i] = Ev[i] * ((np.array(dom, dtype=np.int64) - dom[a]) % p) % p
    inv = np.zeros_like(Ev)
    nz = Ev != 0
    inv[nz] = np.array([pow(int(v), p - 2, p) for v in Ev[nz]], dtype=np.int64)
    bits = np.array([sum(1 << a for a in s) for s in subs], dtype=np.int64)
    # rotation orbit representatives and orbit sizes
    reps, orb = [], []
    seen = set()
    for s in subs:
        if s in seen:
            continue
        o = {tuple(sorted((a + r) % N for a in s)) for r in range(N)}
        seen |= o
        reps.append(idx[s]); orb.append(len(o))
    sentinel = -1 - np.arange(N, dtype=np.int64)          # distinct, never equal to a field value
    acc = defaultdict(float)                              # (t, V) -> weighted ordered-pair count
    for i, o in zip(reps, orb):
        js = np.arange(n); js = js[js != i]
        t = np.array([bin(int(x)).count('1') for x in (bits[js] & bits[i])])
        R = Ev[i][None, :] * inv[js] % p
        mask = (Ev[i][None, :] != 0) & (Ev[js] != 0)
        R = np.where(mask, R, sentinel[None, :])
        S = np.sort(R, axis=1)
        for tt in range(e):
            sel = t == tt
            if not sel.any():
                continue
            L = e - tt
            St = S[sel]
            if L == 1:
                full = (St >= 0).sum(1)
            else:
                start = np.ones(St.shape, dtype=bool); start[:, 1:] = St[:, 1:] != St[:, :-1]
                hit = np.zeros(St.shape, dtype=bool)
                hit[:, :N - L + 1] = (St[:, :N - L + 1] == St[:, L - 1:]) & start[:, :N - L + 1] & (St[:, :N - L + 1] >= 0)
                full = hit.sum(1)
            V = 2 + full
            for v, c in zip(*np.unique(V, return_counts=True)):
                acc[(tt, int(v))] += o * c
    out = defaultdict(dict)
    for (tt, v), c in acc.items():
        out[tt][v] = c / (v * (v - 1))
    return out


if __name__ == '__main__':
    N, e = int(sys.argv[1]), int(sys.argv[2])
    for p in map(int, sys.argv[3:]):
        assert (p - 1) % N == 0
        out = run(N, e, p)
        for tt in sorted(out):
            L = e - tt
            lam = comb(N - 2 * e + tt, L) * p ** (-(L - 1)) if L > 1 else None
            bound = (N - tt) // (e - tt)
            dist = {v: round(c, 3) for v, c in sorted(out[tt].items())}
            print(f"N={N} e={e} p={p} t={tt} L={L} bound={bound} lambda={lam if lam is None else f'{lam:.3g}'} pencils_by_V={dist}", flush=True)
