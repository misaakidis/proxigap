#!/usr/bin/env python3
"""o026zo -- the 2-adic (tropical) determinant criterion on the bipartite systems of mu_16.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 8.  Runtime about 10 seconds,
standard library only, seeded.  O = Z[x]/(x^8 + 1), pi = 1 - x, v(pi) = 1, v(2) = 8; the residue
field O/pi is F_2, so every unit of O is 1 modulo pi.

[P] For a square matrix S over O with entry valuations w_ij, v(det S) >= trop(S), the minimum
weight of a perfect matching, with equality iff the number of minimum-weight perfect matchings
is odd.  (Expand the determinant; each minimal term is pi^trop times a unit, units are 1 mod pi,
and signs do not matter modulo 2.)

Claims encoded by the asserts ([T]/[M], N = 16, k = 4, a = 8, six challenges at distinct 16th
roots of unity, the 16 x 16 system of section 6 with P_1 = P_2 = 0 written in the Newton basis
prod_{l<e}(X - zeta^l), 25 seeded families of each kind).
1. In every non-singular case v(det) >= trop, with equality exactly when the parity of the
   minimum-weight matchings (computed over F_2 from the tight edges) is odd.
2. The first-order criterion certifies few systems: the gap v(det) - trop is 0 in at most a
   quarter of the random families.
3. The gap separates structure: its mean over families of antipodally symmetric sets exceeds its
   mean over random families by more than 15.

The prize is not proved.
"""
import random, itertools, sys
D8, K = 8, 1 << 900
def mul(a, b):
    out = [0] * D8
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    t = i + j
                    if t >= D8: out[t - D8] -= x * y
                    else: out[t] += x * y
    return [c % K for c in out]
def sub(a, b): return [(x - y) % K for x, y in zip(a, b)]
ZERO = [0] * D8; ONE = [1] + [0] * 7; RHO = [1] * 8          # pi * RHO = 2
def is_zero(a): return not any(a)
def div_pi(a):                                                # a in pi*O
    b = mul(a, RHO); assert all(c % 2 == 0 for c in b); return [(c // 2) % (K // 2) for c in b]
def val(a, cap=2000):
    if is_zero(a): return None
    v = 0; a = a[:]
    while sum(a) % 2 == 0:
        a = div_pi(a); v += 1
        if v > cap or is_zero(a): return None
    return v
def strip(a):
    v = 0; a = a[:]
    while sum(a) % 2 == 0: a = div_pi(a); v += 1
    return a, v
def inv_unit(u):
    y = ONE[:]
    for _ in range(14): y = mul(y, sub([2] + [0] * 7, mul(u, y)))
    return y
def det_val(S):
    """pi-adic valuation of det via elimination with minimal-valuation pivots (None if singular to working precision)."""
    S = [[e[:] for e in r] for r in S]; n = len(S); tot = 0
    for c in range(n):
        best = None
        for r in range(c, n):
            v = val(S[r][c])
            if v is not None and (best is None or v < best[0]): best = (v, r)
        if best is None: return None
        v, r = best; S[c], S[r] = S[r], S[c]; tot += v
        u, _ = strip(S[c][c]); ui = inv_unit(u)
        for r in range(c + 1, n):
            if is_zero(S[r][c]): continue
            q = S[r][c]
            for _ in range(v): q = div_pi(q)
            q = mul(q, ui)
            for j in range(c, n): S[r][j] = sub(S[r][j], mul(q, S[c][j]))
    return tot
def hungarian(W):
    n = len(W); INF = float("inf"); u = [0] * (n + 1); v = [0] * (n + 1); p = [0] * (n + 1); way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i; j0 = 0; minv = [INF] * (n + 1); used = [False] * (n + 1)
        while True:
            used[j0] = True; i0 = p[j0]; delta = INF; j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = W[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]: minv[j] = cur; way[j] = j0
                    if minv[j] < delta: delta = minv[j]; j1 = j
            if delta == INF: return None, None
            for j in range(n + 1):
                if used[j]: u[p[j]] += delta; v[j] -= delta
                else: minv[j] -= delta
            j0 = j1
            if p[j0] == 0: break
        while True:
            j1 = way[j0]; p[j0] = p[j1]; j0 = j1
            if j0 == 0: break
    cost = sum(W[p[j] - 1][j - 1] for j in range(1, n + 1))
    tight = [[1 if W[i][j] != INF and abs(W[i][j] - u[i + 1] - v[j + 1]) < 1e-9 else 0 for j in range(n)] for i in range(n)]
    return cost, tight
def parity(tight):                                            # det over F_2 = number of perfect matchings mod 2
    M = [r[:] for r in tight]; n = len(M)
    for c in range(n):
        pr = next((r for r in range(c, n) if M[r][c]), None)
        if pr is None: return 0
        M[c], M[pr] = M[pr], M[c]
        for r in range(c + 1, n):
            if M[r][c]: M[r] = [x ^ y for x, y in zip(M[r], M[c])]
    return 1
def zeta(e):
    e %= 16; v = [0] * 8; v[e % 8] = 1 if e < 8 else K - 1; return v
N, k, a = 16, 4, 8
NEWT = {}
def newton(e, x):                                             # prod_{l<e} (zeta^x - zeta^l)
    if (e, x) not in NEWT:
        r = ONE[:]
        for l in range(e): r = mul(r, sub(zeta(x), zeta(l)))
        NEWT[(e, x)] = r
    return NEWT[(e, x)]
def system(sets, zs):
    M = len(sets); rows = []
    for x in range(N):
        S = [i for i in range(M) if x in sets[i]]
        for j in S[2:]:
            i1, i2 = S[0], S[1]; row = [ZERO[:] for _ in range((M - 2) * k)]
            for i, coef in ((i1, sub(zs[i2], zs[j])), (i2, sub(zs[j], zs[i1])), (j, sub(zs[i1], zs[i2]))):
                if i >= 2:
                    for e in range(k): row[(i - 2) * k + e] = mul(coef, newton(e, x))
            rows.append(row)
    return rows
def family(M, sym, rnd):
    while True:
        if not sym: sets = [set(rnd.sample(range(N), a)) for _ in range(M)]
        else:
            sets = []
            for _ in range(M):
                h = rnd.sample(range(8), 4); sets.append(set(h) | {x + 8 for x in h})
        if all(sum(x in s for s in sets) >= 2 for x in range(N)): return sets


if __name__ == "__main__":
    rnd = random.Random(12)
    M = 6
    means = {}
    for sym in (False, True):
        gaps = []
        sing = 0
        for _ in range(25):
            sets = family(M, sym, rnd)
            zs = [zeta(e) for e in rnd.sample(range(16), M)]
            S = system(sets, zs)
            assert len(S) == (M - 2) * k
            W = [[(val(e) if val(e) is not None else float("inf")) for e in r] for r in S]
            trop, tight = hungarian(W)
            dv = det_val(S)
            if trop is None or dv is None:
                sing += 1
                continue
            assert dv >= trop and (dv == trop) == (parity(tight) == 1), (dv, trop)
            gaps.append(dv - trop)
        means[sym] = sum(gaps) / len(gaps)
        zero = sum(g == 0 for g in gaps)
        print(f"{'antipodal' if sym else 'random'} families: {len(gaps)} non-singular, {sing} singular or unmatched; "
              f"gap min {min(gaps)} mean {means[sym]:.1f} max {max(gaps)}; gap 0 in {zero}")
        if not sym:
            assert zero <= len(gaps) // 4
    assert means[True] - means[False] > 15, means
    print("PASS")
