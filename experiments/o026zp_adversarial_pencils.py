#!/usr/bin/env python3
"""o026zp -- adversarial pencils on the smooth domain and on a random point set, classified by correlated agreement.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 7.  Runtime about 10 seconds
(numpy, every search seeded with 3; the random point set is seeded with 50 + p).
N = 16, k = 8, t = 5, w = 8, c = 3; lambda = C(16, 5)/p^2; Schubert count 2(w - 2)/(c - 1) = 6.
A pencil is built by imposing five random bad pairs (T_i, z_i), distinct z_i, by linear algebra.
It is then classified: imposed system of rank < 15; degenerate (the two syndromes proportional);
correlated agreement at t errors; at t + 1 errors; none up to t + 1.  For the last class the
number of distinct bad challenges is counted.

Claims encoded by the asserts ([M], 1200 pencils per domain and prime, p = 193 and p = 1009).
1. The class counts on the smooth domain and on the random point set differ by at most 30 in
   every class, at both primes.
2. With no correlated agreement up to t + 1: the mean number of bad challenges beyond the five
   imposed is within 0.03 of lambda at p = 193 (lambda = 0.117) and at most 0.012 at p = 1009
   (lambda = 0.004), on both domains; at p = 1009 no such pencil has more than 6 bad challenges.
3. Pencils with correlated agreement at t + 1 have at least 6 bad challenges in at least 95% of
   cases, on both domains.

The prize is not proved.
"""
import itertools
import math
from collections import Counter

import numpy as np

N, k, t = 16, 8, 5
w = N - k; c = w - t
def build(X, p, size):
    cc = w - size
    Ts = list(itertools.combinations(range(N), size))
    A = np.zeros((len(Ts), cc, w), dtype=np.int64)
    for n, T in enumerate(Ts):
        L = [1]
        for i in T:
            L = [(-X[i] * L[0]) % p] + [(L[j - 1] - X[i] * L[j]) % p for j in range(1, len(L))] + [L[-1]]
        for j in range(cc): A[n, j, j:j + size + 1] = L
    return A
def count_bad(A, a, b, p):
    la = (A @ a) % p; lb = (A @ b) % p
    ok = np.ones(len(la), bool)
    for i in range(c):
        for j in range(i + 1, c): ok &= (la[:, i] * lb[:, j] - la[:, j] * lb[:, i]) % p == 0
    zb = (lb != 0).any(1); zs = set()
    for n in np.nonzero(ok)[0]:
        if not zb[n]: zs.add(-1)
        else:
            j0 = int(np.nonzero(lb[n])[0][0]); zs.add((-int(la[n, j0]) * pow(int(lb[n, j0]), -1, p)) % p)
    return len(zs)
def has_ca(Asz, a, b, p):
    return bool((((Asz @ a) % p == 0).all(1) & ((Asz @ b) % p == 0).all(1)).any())


def nullvec(M, p):
    M = [list(map(int, r)) for r in M]; rows, cols = len(M), len(M[0]); piv = []; r = 0
    for col in range(cols):
        pr = next((i for i in range(r, rows) if M[i][col] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; inv = pow(M[r][col], -1, p); M[r] = [x * inv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][col] % p:
                f = M[i][col]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1
        if r == rows: break
    free = [c for c in range(cols) if c not in piv]
    if not free: return None, r
    v = [0] * cols; v[free[0]] = 1
    for i, col in enumerate(piv): v[col] = (-M[i][free[0]]) % p
    return v, r


def proportional(a, b, p):
    i = int(np.nonzero(a)[0][0]); r = int(b[i]) * pow(int(a[i]), -1, p) % p
    return not ((b - r * a) % p).any()
def run(X, p, samples, seed):
    rng = np.random.default_rng(seed)
    A = {s: build(X, p, s) for s in (t, t + 1)}
    m0 = (2 * w - 1) // c; hist = Counter(); cls = Counter()
    for _ in range(samples):
        idx = rng.choice(len(A[t]), m0, replace=False); zs = rng.choice(p, m0, replace=False)
        M = np.concatenate([np.concatenate([A[t][n], (int(z) * A[t][n]) % p], axis=1) for n, z in zip(idx, zs)])
        v, rk = nullvec(M, p)
        a = np.array(v[:w], dtype=np.int64); b = np.array(v[w:], dtype=np.int64)
        if rk < 15: cls["system rank < 15"] += 1; continue
        if not a.any() or not b.any() or proportional(a, b, p): cls["degenerate (one word)"] += 1; continue
        if has_ca(A[t], a, b, p): cls["CA at t"] += 1; continue
        if has_ca(A[t + 1], a, b, p): cls["CA at t+1"] += 1; hist[("ca1", count_bad(A[t], a, b, p))] += 1; continue
        cls["no CA up to t+1"] += 1; hist[("none", count_bad(A[t], a, b, p))] += 1
    return m0, hist, cls


if __name__ == "__main__":
    for p in (193, 1009):
        g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1)
        om = pow(g, (p - 1) // N, p)
        rr = np.random.default_rng(50 + p)
        doms = {"smooth": [pow(om, i, p) for i in range(N)],
                "random": [int(x) for x in rr.choice(np.arange(1, p), N, replace=False)]}
        lam = math.comb(N, t) / p ** (c - 1)
        out = {}
        for name, X in doms.items():
            m0, hist, cls = run(X, p, 1200, 3)
            none = {kk[1]: v for kk, v in hist.items() if kk[0] == "none"}
            ca1 = {kk[1]: v for kk, v in hist.items() if kk[0] == "ca1"}
            tot = sum(none.values())
            mean = sum((kk - m0) * v for kk, v in none.items()) / tot
            out[name] = (cls, mean, max(none), ca1)
            print(f"p={p} {name}: classes {dict(sorted(cls.items()))}; no CA up to t+1: extra mean {mean:.3f} "
                  f"(lambda {lam:.3f}), totals {dict(sorted(none.items()))}; CA at t+1: totals {dict(sorted(ca1.items()))}")
            if p == 193:
                assert abs(mean - lam) < 0.03, (name, mean)
            else:
                assert mean <= 0.012 and max(none) <= 6, (name, mean, max(none))
            assert sum(v for kk, v in ca1.items() if kk >= 6) >= 0.95 * sum(ca1.values()), (name, ca1)
        for key in set(out["smooth"][0]) | set(out["random"][0]):
            assert abs(out["smooth"][0].get(key, 0) - out["random"][0].get(key, 0)) <= 30, (p, key)
    print("PASS")
