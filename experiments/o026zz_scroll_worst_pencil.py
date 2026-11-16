#!/usr/bin/env python3
"""o026zz -- the scroll picture of a pencil, and the smooth domain against random evaluation sets.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md.  Runtime about 30 seconds (numpy, every
search separately seeded).  RS[k] on N = 16 points X of F_p, w = N - k, t errors, c = w - t.
For a pencil u + z v with syndromes a, b (a_j = sum_x u(x) x^j, j = 1..w) and a t-set T with
locator Lambda_T = sum lambda_i X^i, put (Lambda_T * s)_j = sum_i lambda_i s_(j+i), j < c.

Claims encoded by the asserts.
1. [T] (T, z) is bad, i.e. u + z v agrees with a codeword off T, iff Lambda_T * (a + z b) = 0;
   checked against direct interpolation at p = 97, k = 6, t = 7 on the smooth domain: every pair
   the criterion returns passes the direct test, and on the 715 sets containing {0, 1, 2} the two
   lists of bad (T, z) coincide for all 97 values of z.
2. [M] p = 97, k = 8, t = 5 (one error beyond the Johnson radius 4.69), 1500 pencils per point
   set, each built by forcing m0 = floor((2w - 1)/c) = 5 bad pairs by linear algebra.  Mean number
   of distinct bad z / pencils with at least m0 + 3 / pencils with a vertex hit / maximum:
   smooth 5.575 / 44 / 661 / 10; random sets 5.678 / 53 / 661 / 10, 5.642 / 59 / 638 / 12,
   5.677 / 62 / 648 / 13.  The smooth domain shows no excess over the random sets in mean, tail
   or maximum (asserted); it is slightly below them in this sample.

The prize is not proved.
"""
import itertools, sys, math
import numpy as np
from collections import Counter
N = 16
def build(X, p, k, t):
    w = N - k; c = w - t
    Ts = list(itertools.combinations(range(N), t))
    A = np.zeros((len(Ts), c, w), dtype=np.int64)
    for n, T in enumerate(Ts):
        L = [1]
        for i in T:
            L = [(-X[i] * L[0]) % p] + [(L[j - 1] - X[i] * L[j]) % p for j in range(1, len(L))] + [L[-1]]
        for j in range(c): A[n, j, j:j + t + 1] = L
    return Ts, A, w, c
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
def evaluate(A, a, b, p):
    la = (A @ a) % p; lb = (A @ b) % p; c = la.shape[1]
    ok = np.ones(len(la), bool)
    for i in range(c):
        for j in range(i + 1, c): ok &= (la[:, i] * lb[:, j] - la[:, j] * lb[:, i]) % p == 0
    za = (la != 0).any(1); zb = (lb != 0).any(1)
    if (ok & ~za & ~zb).any(): return -1                      # vertex hit: correlated agreement
    zs = set()
    for n in np.nonzero(ok)[0]:
        if not zb[n]: zs.add(-1)
        else:
            j0 = int(np.nonzero(lb[n])[0][0]); zs.add((-int(la[n, j0]) * pow(int(lb[n, j0]), -1, p)) % p)
    return len(zs)
def search(X, p, k, t, samples, seed):
    rng = np.random.default_rng(seed)
    Ts, A, w, c = build(X, p, k, t); m0 = (2 * w - 1) // c
    hist = Counter()
    for _ in range(samples):
        idx = rng.choice(len(Ts), m0, replace=False); zs = rng.choice(p, m0, replace=False)
        M = np.concatenate([np.concatenate([A[n], (int(z) * A[n]) % p], axis=1) for n, z in zip(idx, zs)])
        v, rk = nullvec(M, p)
        if v is None: continue
        a = np.array(v[:w], dtype=np.int64); b = np.array(v[w:], dtype=np.int64)
        if not a.any() or not b.any(): continue
        hist[evaluate(A, a, b, p)] += 1
    return m0, len(Ts) / p ** (c - 1), hist


def direct_check():
    p, k, t = 97, 6, 7
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1)
    om = pow(g, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]
    Ts, A, w, c = build(X, p, k, t)
    for seed in range(2, 50):               # first seeded pencil that has at least two bad pairs
        rng = np.random.default_rng(seed)
        u = [int(x) for x in rng.integers(0, p, N)]
        v = [int(x) for x in rng.integers(0, p, N)]
        a = np.array([sum(u[i] * pow(X[i], j, p) for i in range(N)) % p for j in range(1, w + 1)], dtype=np.int64)
        b = np.array([sum(v[i] * pow(X[i], j, p) for i in range(N)) % p for j in range(1, w + 1)], dtype=np.int64)
        la0, lb0 = (A @ a) % p, (A @ b) % p
        if sum(1 for n in range(len(Ts)) for z in range(p) if not ((la0[n] + z * lb0[n]) % p).any()) >= 2:
            break

    def agrees(T, z):                       # rank of [Vandermonde | word] on the complement of T equals k
        S = [i for i in range(N) if i not in T]
        M = [[pow(X[i], e, p) for e in range(k)] + [(u[i] + z * v[i]) % p] for i in S]
        return nullvec([list(r) for r in zip(*M)], p)[1] == k

    la = (A @ a) % p
    lb = (A @ b) % p
    crit = set()
    for n, T in enumerate(Ts):
        for z in range(p):
            if not ((la[n] + z * lb[n]) % p).any():
                crit.add((T, z))
    for T, z in crit:
        assert agrees(T, z)
    sub = [T for T in Ts if T[:3] == (0, 1, 2)]
    assert len(sub) == 715
    for T in sub:
        for z in range(p):
            assert agrees(T, z) == ((T, z) in crit)
    return len(crit)


if __name__ == "__main__":
    n = direct_check()
    print(f"1  criterion = direct decoding ({n} bad pairs for the sampled pencil)")
    p, k, t = 97, 8, 5
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1)
    om = pow(g, (p - 1) // N, p)
    sets = [("smooth", [pow(om, i, p) for i in range(N)])]
    for r in range(3):
        rr = np.random.default_rng(100 + r)
        sets.append((f"random{r}", [int(x) for x in rr.choice(np.arange(1, p), N, replace=False)]))
    out = {}
    for j, (name, X) in enumerate(sets):
        m0, lam, hist = search(X, p, k, t, 1500, 7 + j)
        good = {a: b for a, b in hist.items() if a >= 0}
        tot = sum(good.values())
        out[name] = (round(sum(a * b for a, b in good.items()) / tot, 3),
                     sum(b for a, b in good.items() if a >= m0 + 3), hist.get(-1, 0), max(good))
        print(f"2  {name:<8} mean {out[name][0]}  tail {out[name][1]}  vertex {out[name][2]}  max {out[name][3]}")
    PIN = {"smooth": (5.575, 44, 661, 10), "random0": (5.678, 53, 661, 10),
           "random1": (5.642, 59, 638, 12), "random2": (5.677, 62, 648, 13)}
    assert PIN is None or out == PIN, out
    rnd = [out[f"random{r}"] for r in range(3)]
    for i in (0, 1, 3):                     # mean, tail, maximum: the smooth domain shows no excess
        assert out["smooth"][i] <= max(x[i] for x in rnd), (i, out)
    print("PASS")
