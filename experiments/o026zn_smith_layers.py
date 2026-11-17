#!/usr/bin/env python3
"""o026zn -- 2-adic elementary divisors of the bipartite system on mu_16: universal layers and a defect.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 9.  Runtime about 10 seconds,
standard library only, seeded.  O' = W[x]/(x^8 + 1) with W = Z[y]/(y^3 + y + 1): the unramified
extension of Z_2[zeta_16] with residue field F_8; pi = 1 - x, v(2) = 8.  Six challenges with the
six distinct residues 0, 1, y, y+1, y^2, y^2+1, so every difference of challenges is a unit.
The 16 x 16 system of section 6 (N = 16, k = 4, a = 8, P_1 = P_2 = 0) is reduced to its
elementary divisors by elimination with pivots of least valuation.  W(e) = sum_{j<=e} 2^(v_2(j)):
W(0..3) = 0, 1, 3, 4; base = (M - 2) * sum_{e<k} W(e) = 32.

Claims encoded by the asserts ([T]/[M], 7 seeded families of each kind).
1. [P] and checked: v(det) >= 32 for every non-singular family.
2. Random families: the first four divisors are 0 and the next four are 1 in every case, and the
   defect v(det) - 32 lies between 0 and 30.
3. Antipodally symmetric families: the defect is a multiple of 4 and at least 48 in every case.

The prize is not proved.
"""
import random

D8 = 8; K = 1 << 420
def wmul(a, b):                      # in Z[y]/(y^3 + y + 1):  y^3 = -y - 1, y^4 = -y^2 - y
    c0 = a[0]*b[0]; c1 = a[0]*b[1] + a[1]*b[0]; c2 = a[0]*b[2] + a[1]*b[1] + a[2]*b[0]
    c3 = a[1]*b[2] + a[2]*b[1]; c4 = a[2]*b[2]
    return ((c0 - c3) % K, (c1 - c3 - c4) % K, (c2 - c4) % K)
def mul(a, b):
    out = [[0, 0, 0] for _ in range(D8)]
    for i in range(D8):
        ai = a[i]
        if not (ai[0] or ai[1] or ai[2]): continue
        for j in range(D8):
            bj = b[j]
            if not (bj[0] or bj[1] or bj[2]): continue
            pr = wmul(ai, bj); t = i + j
            if t >= D8:
                o = out[t - D8]; o[0] -= pr[0]; o[1] -= pr[1]; o[2] -= pr[2]
            else:
                o = out[t]; o[0] += pr[0]; o[1] += pr[1]; o[2] += pr[2]
    return [tuple(c % K for c in o) for o in out]
def sub(a, b): return [tuple((x - y) % K for x, y in zip(p, q)) for p, q in zip(a, b)]
def const(w): return [tuple(w)] + [(0, 0, 0)] * 7
ZERO = const((0, 0, 0)); ONE = const((1, 0, 0)); RHO = [(1, 0, 0)] * 8
def is_zero(a): return not any(c for p in a for c in p)
def residue(a):                      # element of F_8 as bitmask of (1, y, y^2)
    s = [sum(p[i] for p in a) % 2 for i in range(3)]; return s[0] | (s[1] << 1) | (s[2] << 2)
def div_pi(a):
    b = mul(a, RHO); return [tuple((c // 2) % (K // 2) for c in p) for p in b]
def strip(a):
    v = 0
    while residue(a) == 0:
        a = div_pi(a); v += 1
        if v > 1500: return None, None
    return a, v
def val(a):
    if is_zero(a): return None
    return strip(a)[1]
def f8mul(a, b):
    r = 0
    for i in range(3):
        if (b >> i) & 1: r ^= a << i
    for i in (4, 3):
        if (r >> i) & 1: r ^= 0b1011 << (i - 3)
    return r
def f8inv(a):
    r = 1
    for _ in range(6): r = f8mul(r, a)
    return r
def inv_unit(u):
    r = f8inv(residue(u)); y = const((r & 1, (r >> 1) & 1, (r >> 2) & 1))
    two = const((2, 0, 0))
    for _ in range(13): y = mul(y, sub(two, mul(u, y)))
    return y
def det_val(S):
    S = [[e for e in r] for r in S]; n = len(S); tot = 0
    for c in range(n):
        best = None
        for r in range(c, n):
            if is_zero(S[r][c]): continue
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
def f8det(M):
    M = [r[:] for r in M]; n = len(M)
    for c in range(n):
        pr = next((r for r in range(c, n) if M[r][c]), None)
        if pr is None: return 0
        M[c], M[pr] = M[pr], M[c]; iv = f8inv(M[c][c])
        for r in range(c + 1, n):
            if M[r][c]:
                f = f8mul(M[r][c], iv); M[r] = [x ^ f8mul(f, y) for x, y in zip(M[r], M[c])]
    return 1
def zeta(e):
    e %= 16; v = [(0, 0, 0)] * 8; v[e % 8] = (1, 0, 0) if e < 8 else (K - 1, 0, 0); return v
N, k, a = 16, 4, 8
def make_newton(order):
    cache = {}
    def newton(e, x):
        if (e, x) not in cache:
            r = ONE
            for l in range(e): r = mul(r, sub(zeta(x), zeta(order[l])))
            cache[(e, x)] = r
        return cache[(e, x)]
    return newton
def system(sets, zs, newton):
    M = len(sets); rows = []
    for x in range(N):
        S = [i for i in range(M) if x in sets[i]]
        for j in S[2:]:
            i1, i2 = S[0], S[1]; row = [ZERO] * ((M - 2) * k)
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


def smith(S):
    S = [[e for e in r] for r in S]; n = len(S); divs = []
    for c in range(n):
        best = None
        for r in range(c, n):
            for j in range(c, n):
                if is_zero(S[r][j]): continue
                v = val(S[r][j])
                if v is not None and (best is None or v < best[0]): best = (v, r, j)
                if best and best[0] == (divs[-1] if divs else 0): break
            if best and best[0] == (divs[-1] if divs else 0): break
        if best is None: divs.append(None); return divs
        v, r, j = best; S[c], S[r] = S[r], S[c]
        for row in S: row[c], row[j] = row[j], row[c]
        divs.append(v)
        u, _ = strip(S[c][c]); ui = inv_unit(u)
        for r in range(c + 1, n):
            if is_zero(S[r][c]): continue
            q = S[r][c]
            for _ in range(v): q = div_pi(q)
            q = mul(q, ui)
            for jj in range(c, n): S[r][jj] = sub(S[r][jj], mul(q, S[c][jj]))
    return divs


if __name__ == "__main__":
    rnd = random.Random(12)
    M = 6
    zs = [const(w) for w in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1))]
    newton = make_newton(list(range(16)))
    for sym in (False, True):
        defects = []
        for _ in range(7):
            d = smith(system(family(M, sym, rnd), zs, newton))
            if None in d:
                continue
            tot = sum(d)
            assert tot >= 32, d
            defects.append(tot - 32)
            if not sym:
                assert d[:8] == [0, 0, 0, 0, 1, 1, 1, 1], d
        print(f"{'antipodal' if sym else 'random'} families: defects {sorted(defects)}")
        if sym:
            assert defects and all(x % 4 == 0 and x >= 48 for x in defects), defects
        else:
            assert defects and all(0 <= x <= 30 for x in defects), defects
    print("PASS")
