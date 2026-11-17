#!/usr/bin/env python3
"""o026zm -- the Hadamard law for symmetric families, and the tensor rank profile of an error set.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 10.  Runtime about 2 seconds,
standard library only, seeded.  Ring as in o026zn: W(F_8)[x]/(x^8 + 1), pi = 1 - x, v(2) = 8,
so v(sqrt 2) = 4.

Claims encoded by the asserts.
1. [P] and [T]: for a family of antipodally symmetric sets on mu_16 whose bipartite system S is
   square, v(det S) = (M - 2) k v(sqrt 2) + 2 v(det E), where E is the same system one level
   down (points x^2 in mu_8, the squared sets, polynomials of degree < k/2).  9 of 9 families
   (M = 6 and M = 4, k = 4).
2. [P] and [T]: for a word supported on a set T of mu_64 (over F_193), the tensor
   F[j] = sum_x f(x) x^(-j), flattened as (low r bits of j) x (high bits of j), has rank
   min(|T^(2^r)|, 2^r) for r = 1..5.  30 of 30 cases (random sets, coset unions, an arc).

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


def zeta(e):
    e %= 16; v = [(0, 0, 0)] * 8; v[e % 8] = (1, 0, 0) if e < 8 else (K - 1, 0, 0); return v


def system_level8(sets8, zs, kk):
    M = len(sets8); rows = []
    for yb in range(8):                       # y = zeta_16^(2 yb)
        S = [i for i in range(M) if yb in sets8[i]]
        for j in S[2:]:
            i1, i2 = S[0], S[1]; row = [ZERO] * ((M - 2) * kk)
            for i, coef in ((i1, sub(zs[i2], zs[j])), (i2, sub(zs[j], zs[i1])), (j, sub(zs[i1], zs[i2]))):
                if i >= 2:
                    for e in range(kk): row[(i - 2) * kk + e] = mul(coef, zeta(2 * yb * e))
            rows.append(row)
    return rows
def system_mono(sets, zs, kk):
    M = len(sets); rows = []
    for x in range(16):
        S = [i for i in range(M) if x in sets[i]]
        for j in S[2:]:
            i1, i2 = S[0], S[1]; row = [ZERO] * ((M - 2) * kk)
            for i, coef in ((i1, sub(zs[i2], zs[j])), (i2, sub(zs[j], zs[i1])), (j, sub(zs[i1], zs[i2]))):
                if i >= 2:
                    for e in range(kk): row[(i - 2) * kk + e] = mul(coef, zeta(x * e))
            rows.append(row)
    return rows


if __name__ == "__main__":
    rnd = random.Random(31)
    F8 = [(0,0,0), (1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,0,1), (0,1,1), (1,1,1)]
    ok = tot = 0; rows_out = []
    for M, kk, half in ((6, 4, 4), (4, 4, 5)):         # a = 2*half; square when all degrees >= 2
        zs = [const(w) for w in F8[:M]]
        done = 0
        while done < 5:
            sets8 = [set(rnd.sample(range(8), half)) for _ in range(M)]
            if not all(sum(y in s for s in sets8) >= 2 for y in range(8)): continue
            if sum(max(0, sum(y in s for s in sets8) - 2) for y in range(8)) != (M - 2) * kk // 2: continue
            sets = [s | {y + 8 for y in s} for s in sets8]
            v16 = det_val(system_mono(sets, zs, kk)); v8 = det_val(system_level8(sets8, zs, kk // 2))
            done += 1
            if v16 is None or v8 is None: continue
            tot += 1; pred = (M - 2) * kk * 4 + 2 * v8; ok += v16 == pred; rows_out.append((M, v16, v8, pred))
    assert ok == tot == 9, (ok, tot)
    print(f"(1) Hadamard law v16 = (M-2)k*4 + 2*v8 holds in {ok}/{tot} symmetric families; samples (M, v16, v8, predicted): {rows_out[:6]}")
    # (2) flattening ranks over F_p
    p, N, n = 193, 64, 6
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
    def rank(Mx):
        Mx = [r[:] for r in Mx]; rk = 0
        for c in range(len(Mx[0])):
            pr = next((i for i in range(rk, len(Mx)) if Mx[i][c] % p), None)
            if pr is None: continue
            Mx[rk], Mx[pr] = Mx[pr], Mx[rk]; inv = pow(Mx[rk][c], -1, p); Mx[rk] = [x * inv % p for x in Mx[rk]]
            for i in range(len(Mx)):
                if i != rk and Mx[i][c] % p: f = Mx[i][c]; Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[rk])]
            rk += 1
        return rk
    good = cnt = 0; ex = []
    for kind in ("random", "cosets of mu_4 plus 3 points", "arc"):
        for _ in range(10):
            if kind == "random": T = rnd.sample(range(N), 14)
            elif kind == "arc": T = list(range(20, 34))
            else: T = sorted({(c + 16 * i) % N for c in rnd.sample(range(16), 3) for i in range(4)} | set(rnd.sample(range(N), 3)))
            e = {a: rnd.randrange(1, p) for a in T}
            F = [sum(v * pow(om, (-a * j) % N, p) for a, v in e.items()) % p for j in range(N)]
            prof = []; pred = []
            for r in range(1, n):
                Mx = [[F[lo + (hi << r)] for hi in range(N >> r)] for lo in range(1 << r)]
                prof.append(rank(Mx)); pred.append(min(len({(a << r) % N for a in T}), 1 << r, N >> r) if False else len({(a << r) % N for a in T}))
            pred = [min(x, 1 << (i + 1)) for i, x in enumerate(pred)]
            cnt += 1; good += prof == pred
            if len(ex) < 3 or kind != "random" and len([1 for q in ex if q[0] == kind]) < 1: ex.append((kind, len(T), prof))
    assert good == cnt == 30, (good, cnt)
    print(f"(2) flattening rank at cut r equals min(|T^(2^r)|, 2^r) in {good}/{cnt} cases; (kind, |T|, ranks at r = 1..5): {ex}")
    print("PASS")
