#!/usr/bin/env python3
"""S038: the S037 ledger on the full censuses + first realization data.

(1) Exact record valuations v(e_j), row ruler masses E_i, the ledger inequality,
    the shallow-point theorem, and v(Res(g, g(-z))) = mh + E, on all members.
(2) Realization first data: v(Res with e3 zeroed) vs mh + E, via division-free
    Berkowitz determinants of the Sylvester matrix over Z[zeta] (h = 8, and
    mass-6 members at h = 16).

Ring: Z[zeta_{2h}] = Z[x]/(x^h + 1). q = (1 - x), v(2) = h.
"""
import itertools
from collections import defaultdict

def pmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k >= h:
                        out[k - h] -= ai * bj
                    else:
                        out[k] += ai * bj
    return out

def zrot(a, e, h):
    """a * zeta^e."""
    e %= 2 * h
    s = 1
    if e >= h:
        e -= h; s = -1
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            k = i + e
            if k >= h:
                out[k - h] -= s * ai
            else:
                out[k] += s * ai
    return out

def val(a, h, cap=None):
    a = list(a)
    if cap is None:
        cap = 60 * h
    for i in range(cap):
        s = sum(a)
        if s % 2:
            return i
        b = [0] * h
        b[0] = a[0] - s // 2
        for j in range(1, h):
            b[j] = b[j - 1] + a[j]
        a = b
    return None

def v2(x):
    r = 0
    while x % 2 == 0:
        x //= 2; r += 1
    return r

def elementary(T, h):
    """[e_0, ..., e_m] of {zeta^t}, each a ring element."""
    m = len(T)
    e = [[0] * h for _ in range(m + 1)]
    e[0][0] = 1
    cnt = 0
    for t in T:
        cnt += 1
        for j in range(cnt, 0, -1):
            u = zrot(e[j - 1], t, h)
            e[j] = [x - y for x, y in zip(e[j], u)]  # e_j += (-1)? track: build prod(z - u)
    # note: recursion above accumulates e_j := e_j - zeta^t * e_{j-1}, which gives
    # coefficients of prod (z - u_i) as z^{m-j} coefficient = e[j] with sign folded in;
    # the true elementary symmetric is (-1)^j * that. Valuations are sign-blind.
    return e

def load32():
    out = []
    with open("experiments/s002_census32_members.txt") as f:
        for line in f:
            out.append(tuple(int(x) for x in line.split(",")))
    return out

def censusN(h):
    out = []
    for bits in range(1 << h):
        S = [s for s in range(h) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        c = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            c[(i + j + k) % h] += 1
        if all(v % 2 == 0 for v in c):
            out.append(tuple(S))
    return out

def berkowitz_det(M, h):
    """Division-free determinant over Z[x]/(x^h+1) (Berkowitz)."""
    n = len(M)
    # char poly coefficients via Berkowitz; det = (-1)^n * p[0] sign handling below
    one = [0] * h; one[0] = 1
    C = [[one if False else ([0] * h) for _ in range(1)] for _ in range(1)]
    # Use the standard iterative Berkowitz: vector of char poly coeffs.
    p = [[0] * h for _ in range(2)]
    p[0] = [0] * h; p[0][0] = 1          # leading 1
    p[1] = [-x for x in M[0][0]]
    for k in range(1, n):
        # principal submatrix A_k = M[:k+1][:k+1]; R = row, Ccol = col, a = M[k][k]
        a = M[k][k]
        R = [M[k][j] for j in range(k)]
        Ccol = [M[i][k] for i in range(k)]
        A = [row[:k] for row in M[:k]]
        # Toeplitz column: t_0 = 1, t_1 = -a, t_{i+2} = -(R . A^i . Ccol)
        t = [[0] * h for _ in range(k + 2)]
        t[0][0] = 1
        t[1] = [-x for x in a]
        vcur = Ccol
        for i in range(k):
            # t_{i+2} = - R . vcur ; then vcur = A . vcur
            acc = [0] * h
            for j in range(k):
                acc = [x + y for x, y in zip(acc, pmul(R[j], vcur[j], h))]
            t[i + 2] = [-x for x in acc]
            if i < k - 1:
                vnew = []
                for r in range(k):
                    s = [0] * h
                    for j in range(k):
                        s = [x + y for x, y in zip(s, pmul(A[r][j], vcur[j], h))]
                    vnew.append(s)
                vcur = vnew
        # new p = Toeplitz(t) * old p  (old p has length k+1)
        newp = [[0] * h for _ in range(k + 2)]
        for i in range(k + 2):
            acc = [0] * h
            for j in range(max(0, i - k), min(i, len(t) - 1) + 1):
                if i - j < len(p):
                    acc = [x + y for x, y in zip(acc, pmul(t[j], p[i - j], h))]
            newp[i] = acc
        p = newp
    detv = p[n]  # char poly evaluated: p(z) = z^n + ... + p_n ; det = (-1)^n p_n
    return detv  # sign irrelevant for valuations

def sylvester(c1, c2, h):
    """Sylvester matrix of two degree-m monic coefficient lists (len m+1, z^m..z^0)."""
    m = len(c1) - 1
    n = 2 * m
    M = [[[0] * h for _ in range(n)] for _ in range(n)]
    for r in range(m):
        for j, c in enumerate(c1):
            M[r][r + j] = list(c)
    for r in range(m):
        for j, c in enumerate(c2):
            M[m + r][r + j] = list(c)
    return M

mem8, mem16, mem32 = censusN(8), censusN(16), load32()
fails = defaultdict(int)

print("== ledger + shallow-point on the censuses ==")
depth_stats = defaultdict(int)
for h, mems in ((8, mem8), (16, mem16), (32, mem32)):
    N = 2 * h
    for S in mems:
        T = list(S)  # canonical all-positive word, pair-free in Z/2h
        m = len(T)
        Ei = {a: sum(2 ** v2((a - b) % N) for b in T if b != a) for a in T}
        E = sum(Ei.values())
        e = elementary(T, h)
        ve = {j: val(e[j], h) for j in range(1, m + 1)}
        # ledger inequality at every point: min_j [h*v2(m-j) + v(e_j)] <= E_i
        # (j = 0 term is v(m * 1) = h*v2(m); e_j = None means +infinity)
        terms = [h * v2(m)] + [h * v2(m - j) + ve[j] for j in range(1, m)
                               if ve[j] is not None]
        best = min(terms)
        for a in T:
            if best > Ei[a]:
                fails["ledger inequality"] += 1
        # shallow-point theorem: E_i < h => min over odd j of v(e_j) <= E_i
        modd = min((ve[j] for j in range(1, m + 1, 2) if ve[j] is not None),
                   default=None)
        for a in T:
            if Ei[a] < h:
                if modd is None or modd > Ei[a]:
                    fails["shallow-point"] += 1
        # v(Res(g, g(-z))) = mh + E via the product formula
        res = [0] * h; res[0] = 1
        for a in T:
            for b in T:
                s = [x + y for x, y in zip(zrot([1] + [0] * (h - 1), a, h),
                                           zrot([1] + [0] * (h - 1), b, h))]
                res = pmul(res, s, h)
        if val(res, h, cap=(m * h + E) + 2 * h) != m * h + E:
            fails["v(Res)=mh+E"] += 1
        depth_stats[(h, "ruler-deep-everywhere")] += all(Ei[a] >= h for a in T)
        depth_stats[(h, "members")] += 1
print("   failures:", dict(fails) or "none")
print("   ruler-deep-everywhere members:",
      {k: v for k, v in sorted(depth_stats.items())})

print("\n== realization first data: v(Res | e3 -> 0) vs mh + E ==")
targets = [(8, S) for S in mem8] + [(16, S) for S in mem16 if len(S) == 6]
for h, S in targets:
    N = 2 * h
    T = list(S)
    m = len(T)
    E = sum(2 ** v2((a - b) % N) for a in T for b in T if b != a)
    e = elementary(T, h)
    # coefficient lists of g(z) and g(-z), z^m .. z^0 (from the recursion: c_j = e[j])
    c1 = [list(e[j]) for j in range(m + 1)]
    c2 = [[(-1) ** (m - j) * x for x in e[j]] for j in range(m + 1)]
    # sanity: v(det Sylvester) = mh + E
    d_full = berkowitz_det(sylvester(c1, c2, h), h)
    vfull = val(d_full, h, cap=m * h + E + 3 * h)
    # zero out the e3 coefficient (z^{m-3}) in both
    c1z = [list(c) for c in c1]; c2z = [list(c) for c in c2]
    c1z[3] = [0] * h; c2z[3] = [0] * h
    d_z = berkowitz_det(sylvester(c1z, c2z, h), h)
    vz = val(d_z, h, cap=m * h + E + 6 * h)
    ve3 = val(e[3], h)
    tag = ("REALIZATION NEEDS e3" if (vz is None or vz > m * h + E)
           else "e3-free part carries the min")
    print(f"   h={h} S={T}: mh+E={m*h+E}, v(det)={vfull}, "
          f"v(det|e3=0)={vz}, v(e3)={ve3}  -> {tag}")
    if vfull != m * h + E:
        fails["berkowitz sanity"] += 1

print("\nFAILURES:", dict(fails) or "none")
