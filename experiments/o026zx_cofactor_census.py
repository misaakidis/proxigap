#!/usr/bin/env python3
"""o026zx -- cofactors of ternary accidents at N = 32, read in the Gaussian integers.

Harness for notes/INDEPENDENT_JACOBI_REFLECTION_20261116.md section 10.  Runtime about 1 minute
(numpy).  K = Q(zeta_32), P = (p, zeta - omega) a degree-one prime, alpha = sum c_b zeta^b with
c in {-1,0,1}^16 an accident if alpha lies in P.  p = varpi * conj(varpi) in Z[i] with varpi under
P; the cofactor of an accident is c(alpha) = N_{K/Q(i)}(alpha) / varpi in Z[i], of norm N(alpha)/p.

Claims encoded by the asserts ([T], complete enumeration of all 3^16 ternary vectors).
1. p = 786433: exactly 96 accidents, in three rotation orbits of 32 (weights 8, 10, 13); the
   division by varpi is exact for every one, and the three orbits have three distinct cofactors,
   of norms 2, 32 and 97.
2. p = 65537: no accident (here omega is a power of 2 and a signed binary expansion of 0 is 0).
3. For every accident, |c|^2 <= k^8 / p (k the weight): the arithmetic-geometric bound.

The prize is not proved.
"""
import numpy as np, math, sys
from collections import Counter
N, d = 32, 16
def isprime(p): return all(p % q for q in range(2, int(p**.5) + 1))
def relnorm(v):
    m = len(v); out = [0] * (m // 2)
    for i in range(m):
        if v[i]:
            for k in range(i % 2, m, 2):
                t = i + k; out[(t % m) // 2] += (-1 if t >= m else 1) * (-1) ** k * v[i] * v[k]
    return out
def to_gauss(v):
    v = [int(x) for x in v]
    while len(v) > 2: v = relnorm(v)
    return complex(0), v           # v = [x, y] meaning x + y*i
def root(p):
    for g in range(2, p):
        r = pow(g, (p - 1) // N, p)
        if pow(r, N // 2, p) == p - 1: return r
def accidents(p):
    w = root(p); h = d // 2
    grid = np.stack(np.meshgrid(*[np.arange(-1, 2)] * h, indexing="ij"), -1).reshape(-1, h).astype(np.int64)
    pw = np.array([pow(w, b, p) for b in range(d)], dtype=np.int64)
    L = (grid @ pw[:h]) % p; R = (-(grid @ pw[h:])) % p
    order = np.argsort(R, kind="stable"); Rs = R[order]
    lo = np.searchsorted(Rs, L, "left"); hi = np.searchsorted(Rs, L, "right")
    out = []
    for i in np.nonzero(hi > lo)[0]:
        for j in order[lo[i]:hi[i]]:
            a = np.concatenate([grid[i], grid[j]])
            if a.any(): out.append(a)
    return w, out


def census(p):
    w, acc = accidents(p)
    im = pow(w, N // 4, p)
    a, b = next((a, b) for a in range(1, int(p ** .5) + 1) for b in [math.isqrt(p - a * a)] if a * a + b * b == p)
    A, B = next((x, y) for x, y in [(a, b), (a, -b), (b, a), (b, -a)] if (x + y * im) % p == 0)
    rows = []
    for v in acc:
        _, (x, y) = to_gauss(v)
        cx, rx = divmod(x * A + y * B, p)
        cy, ry = divmod(y * A - x * B, p)
        assert rx == 0 and ry == 0
        k = int((v != 0).sum())
        M = cx * cx + cy * cy
        assert M * p <= k ** 8
        rows.append((k, M))
    return rows


if __name__ == "__main__":
    rows = census(786433)
    assert sorted(Counter(rows).items()) == [((8, 2), 32), ((10, 32), 32), ((13, 97), 32)], Counter(rows)
    print("1  p = 786433: 96 accidents = 3 orbits; (weight, cofactor norm) = (8, 2), (10, 32), (13, 97)")
    assert census(65537) == []
    print("2  p = 65537: no accident")
    print("PASS")
