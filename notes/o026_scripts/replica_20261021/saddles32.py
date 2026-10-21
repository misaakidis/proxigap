#!/usr/bin/env python3
"""Replica test at N = 32 (mu_32 a proper subgroup). Sampled t-subsets; window = (e_{t-p1}, e_{t-p1+1}, e_{t-p2}, e_{t-p2+1}) (margin 2) and the
margin-1 window (e_{t-p1}, e_{t-p2}). Characteristic-0 classes are taken as equality modulo two auxiliary primes near 2^30 (both = 1 mod 32);
test primes p = 97, 193, 257, 353, 449, 577 (all = 1 mod 32). Prediction: random merging of the characteristic-0 classes, E_2 = S2 + (X^2 - S2)/P."""
import numpy as np, math, json, sys
from collections import Counter
from sympy import isprime, primitive_root

N = 32
def aux_primes(k):
    out = []; q = (2 ** 30 // N) * N + 1
    while len(out) < k:
        q -= N
        if isprime(q): out.append(q)
    return out
def omega(q): g = primitive_root(q); return pow(g, (q - 1) // N, q)
def esym_mod(Tidx, q, mmax):
    w = omega(q); pw = np.array([pow(w, i, q) for i in range(N)], dtype=np.int64)
    n, t = Tidx.shape; E = [np.ones(n, dtype=np.int64)] + [np.zeros(n, dtype=np.int64) for _ in range(mmax)]
    for i in range(t):
        x = pw[Tidx[:, i]]
        for m in range(min(i + 1, mmax), 0, -1): E[m] = (E[m] + x * E[m - 1]) % q
    return E
rng = np.random.default_rng(7); t = 14; nset = 200000
Tidx = np.array([rng.choice(N, t, replace=False) for _ in range(nset)], dtype=np.int64)
Tidx.sort(axis=1); Tidx = np.unique(Tidx, axis=0); X = len(Tidx)
Q = aux_primes(2); Eq = [esym_mod(Tidx, q, t) for q in Q]
tests = [97, 193, 257, 353, 449, 577]; Ep = {p: esym_mod(Tidx, p, t) for p in tests}
for (p1, p2) in [(7, 9), (6, 9), (7, 10), (5, 9)]:
    for a in (1, 2):
        idx = [t - p1 + j for j in range(a)] + [t - p2 + j for j in range(a)]
        k0 = Counter(zip(*[Eq[0][m] for m in idx], *[Eq[1][m] for m in idx]))
        S2 = sum(c * c for c in k0.values())
        for p in tests:
            P = p ** (2 * a); kp = Counter(zip(*[Ep[p][m] for m in idx]))
            E2 = sum(c * c for c in kp.values()); off = E2 - S2; offp = (X * X - S2) / P
            print(json.dumps(dict(line=(p1, p2), a=a, p=p, X=X, char0_classes_nontrivial=sum(1 for c in k0.values() if c > 1),
                                  offclass_pairs=off, pred=round(offp, 1), ratio=round(off / offp, 3), z=round((off - offp) / math.sqrt(2 * offp), 2))))
            sys.stdout.flush()
