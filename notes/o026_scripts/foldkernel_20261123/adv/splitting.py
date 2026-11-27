"""Jacobian syzygies (derivation module) of planar arrangements attached to mu_N on the conic (1, x, x^2).

A_sec: the C(N,2) secant lines of the conic through pairs of moment points; A_Z: the N lines dual to the moment points.
For Q = prod of the linear forms (degree d), mdr = min k with a nonzero syzygy a Q_x + b Q_y + c Q_z = 0, deg a = deg b = deg c = k
(the Euler relation is not a syzygy since it gives d Q).  For a free / nearly free arrangement the generic splitting type of the
derivation bundle is (mdr, d - 1 - mdr); CHMN: the dual point set admits unexpected curves of degree j iff a < j <= b - 1 roughly
(a = mdr, b = d - 1 - mdr), so a balanced type (b - a <= 1) means none.  Smooth domain mu_N versus random points on the conic.
Exact mod p by evaluating at random points (the identity has degree k + d - 1; more points than monomials of that degree).
usage: python3 splitting.py N p kinds(smooth,random) which(sec,dual)
"""
import sys, random
from math import comb
import numpy as np
N, p = int(sys.argv[1]), int(sys.argv[2]); KINDS = sys.argv[3].split(','); WHICH = sys.argv[4].split(',')
rng = random.Random(5)


def rank_mod(M):
    M = M % p; n, m = M.shape; r = 0
    for c in range(m):
        if r == n: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]
        if i != r: M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = M[r] * inv % p
        col = M[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            M[nzr] = (M[nzr] - (col[nzr, None] * M[r][None, :]) % p) % p
        r += 1
    return r


def monos(k):
    return [(i, j, k - i - j) for i in range(k + 1) for j in range(k + 1 - i)]


def lines_for(kind, which):
    if kind == 'fermat':                                             # (x^n - y^n)(y^n - z^n)(z^n - x^n), n = N
        g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
        w = pow(g, (p - 1) // N, p); zs = [pow(w, i, p) for i in range(N)]
        return [(1, (-z) % p, 0) for z in zs] + [(0, 1, (-z) % p) for z in zs] + [((-z) % p, 0, 1) for z in zs]
    if kind == 'pencil':                                             # N lines through (0:0:1)
        return [(1, rng.randrange(1, p), 0) for _ in range(N)]
    if kind == 'smooth':
        g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
        w = pow(g, (p - 1) // N, p); xs = [pow(w, i, p) for i in range(N)]
    else:
        xs = rng.sample(range(2, p), N)
    pts = [(1, x, x * x % p) for x in xs]
    if which == 'dual':
        return pts                                                   # line u + x v + x^2 w = 0 has coefficients = point
    L = []
    for i in range(N):
        for j in range(i + 1, N):
            a, b = pts[i], pts[j]                                    # line through two points: cross product
            L.append(((a[1] * b[2] - a[2] * b[1]) % p, (a[2] * b[0] - a[0] * b[2]) % p, (a[0] * b[1] - a[1] * b[0]) % p))
    return L


def mdr(L, kmax):
    d = len(L)
    for k in range(0, kmax + 1):
        ms = monos(k); nu = 3 * len(ms)
        npts = comb(k + d - 1 + 2, 2) + 30
        rows = []
        for _ in range(npts):
            P = [rng.randrange(1, p) for _ in range(3)]
            vals = [(l[0] * P[0] + l[1] * P[1] + l[2] * P[2]) % p for l in L]
            if any(v == 0 for v in vals): continue
            Q = 1
            for v in vals: Q = Q * v % p
            grad = [0, 0, 0]
            for l, v in zip(L, vals):
                iv = pow(v, p - 2, p)
                for t in range(3): grad[t] = (grad[t] + l[t] * iv) % p
            grad = [Q * gt % p for gt in grad]
            mv = [pow(P[0], m[0], p) * pow(P[1], m[1], p) % p * pow(P[2], m[2], p) % p for m in ms]
            rows.append([mvi * grad[t] % p for t in range(3) for mvi in mv])
        M = np.array(rows, dtype=np.int64).reshape(len(rows), nu)
        if rank_mod(M) < nu:
            return k, d
    return None, d


for which in WHICH:
    for kind in KINDS:
        L = lines_for(kind, which)
        k, d = mdr(L, len(L) - 2)
        if k is None:
            print(f"N={N} {which:4s} {kind:6s}: d = {d}, no syzygy up to degree {(d - 1) // 2 + 1} (balanced, type ~ ({(d - 1) // 2}, {d - 1 - (d - 1) // 2}))", flush=True)
        else:
            print(f"N={N} {which:4s} {kind:6s}: d = {d} lines, mdr = {k}, generic splitting type ({k}, {d - 1 - k}), "
                  f"gap b - a = {d - 1 - 2 * k}", flush=True)
