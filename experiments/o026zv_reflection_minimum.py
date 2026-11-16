#!/usr/bin/env python3
"""o026zv -- is the minimum of the quarter-window lattice attained on reflection-fixed vectors?

Harness for notes/INDEPENDENT_JACOBI_REFLECTION_20261116.md sections 6-8.  Needs fpylll
(pip install fpylll); runtime about 90 seconds.  Notation as in o026zu: N = 2^n, d = N/2,
Lambda = a_W = (J_1, J_2) for W = {t odd, t < N/4}, rho = conj(J_2)/J_1,
iota_c(alpha) = zeta^c conj(rho alpha), Fix_c its fixed lattice (rank d/2).

Claims encoded by the asserts.

1. [T] Exact minima (LLL, BKZ-30, full enumeration) over the first 150 split primes:
   N = 16: every minimal vector is fixed at all 150 primes.
   N = 32: at 149; at p = 16673 no minimal vector is fixed.
   N = 64: at 148; at p = 641 one third of the minimal vectors are fixed; at p = 3137 none is.
   So "every minimal vector is fixed" and "some minimal vector is fixed" are both false.
2. [T] covol(Fix_c)^2 = 2^(d/2 - 1 + c) p^(d/4) for c = 0, 1 at six (N, p), N = 16 .. 128.
3. [T] N = 128 (rank 64): exact minima of Fix_0, Fix_1 are (60, 72) at p = 257 and (234, 224) at
   p = 2689; at p = 2689 block reduction of the full lattice finds a vector of norm^2 < 224 that
   is not fixed, so lambda_1(Lambda) < lambda_1(Fix) there.
4. [P], checked on every instance: 2 * (norm^2 of any lattice vector) >= min(Fix_c) for each c.

The prize is not proved.
"""
import math
import sys
from fractions import Fraction

from fpylll import BKZ, GSO, LLL, Enumeration, EvaluatorStrategy, IntegerMatrix
from fpylll.fplll.bkz_param import BKZParam


def isprime(p): return all(p % q for q in range(2, int(p**.5) + 1))
def mul(a, b):
    d = len(a); out = [0] * d
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y:
                    t = i + k
                    if t >= d: out[t - d] -= x * y
                    else: out[t] += x * y
    return out
def conj(a):            # zeta -> zeta^-1
    d = len(a); out = [0] * d; out[0] = a[0]
    for i in range(1, d): out[d - i] -= a[i]
    return out
def setup(N, p):
    d = N // 2
    g = next(r for r in range(2, p) if all(pow(r, (p - 1) // q, p) != 1 for q in set(f for f in range(2, p) if (p - 1) % f == 0 and isprime(f))))
    ind = {pow(g, i, p): i for i in range(p - 1)}
    w = pow(g, (p - 1) // N, p)
    def jac(a, b):
        v = [0] * d
        for x in range(2, p):
            e = (a * ind[x] + b * ind[(1 - x) % p]) % N
            if e >= d: v[e - d] -= 1
            else: v[e] += 1
        return v
    return d, w, jac
def ev(v, w, t, p): return sum(c * pow(w, t * b, p) for b, c in enumerate(v)) % p



def relnorm(v):
    d = len(v); out = [0] * (d // 2)
    for i in range(d):
        if v[i]:
            for k in range(i % 2, d, 2):
                t = i + k; out[(t % d) // 2] += (-1 if t >= d else 1) * (-1) ** k * v[i] * v[k]
    return out
def norm(v):
    v = list(v)
    while len(v) > 1: v = relnorm(v)
    return abs(v[0])
def shifts(v):
    out, cur = set(), list(v)
    for _ in range(2 * len(v)): out.add(tuple(cur)); cur = [-cur[-1]] + cur[:-1]
    return out
def basis(N, p, w, win):
    d = N // 2; m = len(win)
    M = [[pow(w, t * b, p) for b in range(d)] for t in win]
    # row-reduce over F_p: head m columns to identity
    for i in range(m):
        piv = next(r for r in range(i, m) if M[r][i] % p); M[i], M[piv] = M[piv], M[i]
        inv = pow(M[i][i], -1, p); M[i] = [x * inv % p for x in M[i]]
        for r in range(m):
            if r != i and M[r][i]:
                f = M[r][i]; M[r] = [(x - f * y) % p for x, y in zip(M[r], M[i])]
    B = [[0] * d for _ in range(d)]
    for i in range(m): B[i][i] = p
    for j in range(m, d):
        B[j][j] = 1
        for i in range(m): B[j][i] = (-M[i][j]) % p
    return B
def short_vectors(B, slack):
    d, nc = len(B), len(B[0]); A = IntegerMatrix.from_matrix(B); LLL.reduction(A)
    BKZ.reduction(A, BKZParam(block_size=min(d, 30)))
    Mg = GSO.Mat(A); Mg.update_gso()
    best = min(sum(A[i, j] ** 2 for j in range(nc)) for i in range(d))
    for _ in range(3):
        E = Enumeration(Mg, nr_solutions=20000, strategy=EvaluatorStrategy.BEST_N_SOLUTIONS)
        sols = E.enumerate(0, d, best + slack + 0.5, 0)
        vecs = []
        for dist, coef in sols:
            v = [0] * nc
            for i, c in enumerate(coef):
                c = int(round(c))
                if c:
                    for j in range(nc): v[j] += c * A[i, j]
            vecs.append(v)
        nb = min(sum(x * x for x in v) for v in vecs)
        if nb == best: break
        best = nb
    return best, vecs


def zshift(v, c):
    cur = list(v)
    for _ in range(c): cur = [-cur[-1]] + cur[:-1]
    return cur
def kernel(T):                       # integer kernel of rows-as-images: vectors x with x.T = 0
    d = len(T); K = 10 ** 9
    A = IntegerMatrix.from_matrix([[int(i == j) for j in range(d)] + [K * x for x in T[i]] for i in range(d)])
    LLL.reduction(A)
    return [[A[i, j] for j in range(d)] for i in range(d) if all(A[i, j] == 0 for j in range(d, 2 * d))]


def ctx(N, p):
    d, w, jac = setup(N, p)
    num = mul(conj(jac(2, 2)), conj(jac(1, 1)))
    return d, w, num, list(range(1, N // 4, 2))


def is_fixed(v, num, p):
    return tuple(c // p for c in mul(v, num)) in shifts(conj(v))


def fix_basis(d, num, p, c):
    T = []
    for i in range(d):
        e = [0] * d
        e[i] = 1
        T.append([x - y for x, y in zip(mul(e, num), [p * x for x in zshift(conj(e), c)])])
    Kb = kernel(T)
    assert len(Kb) == d // 2
    return Kb


def det(G):
    n = len(G)
    G = [[Fraction(x) for x in r] for r in G]
    D = Fraction(1)
    for i in range(n):
        piv = next(r for r in range(i, n) if G[r][i] != 0)
        if piv != i:
            G[i], G[piv] = G[piv], G[i]
            D = -D
        D *= G[i][i]
        for r in range(i + 1, n):
            f = G[r][i] / G[i][i]
            if f:
                G[r] = [a - f * b for a, b in zip(G[r], G[i])]
    return D


def census(N, cnt):
    res = []
    for p in [p for p in range(N + 1, 10 ** 7, N) if isprime(p)][:cnt]:
        d, w, num, win = ctx(N, p)
        best, vecs = short_vectors(basis(N, p, w, win), 0)
        mins = [v for v in vecs if sum(x * x for x in v) == best]
        f = sum(is_fixed(v, num, p) for v in mins)
        res.append((p, len(mins), f))
    return res


if __name__ == "__main__":
    r = census(16, 150)
    assert all(n == f for p, n, f in r)
    r = census(32, 150)
    assert [(p, f) for p, n, f in r if f != n] == [(16673, 0)]
    r = census(64, 150)
    assert [(p, 3 * f == n, f) for p, n, f in r if f != n] == [(641, True, 32), (3137, False, 0)]
    print("1  minimal vectors: all fixed at 150/150 (N=16), 149/150 (N=32), 148/150 (N=64)")
    for N, p in ((16, 97), (32, 97), (64, 193), (64, 257), (128, 257), (128, 641)):
        d, w, num, win = ctx(N, p)
        for c in (0, 1):
            Kb = fix_basis(d, num, p, c)
            D = det([[sum(a * b for a, b in zip(u, v)) for v in Kb] for u in Kb])
            assert D == 2 ** (d // 2 - 1 + c) * p ** (d // 4), (N, p, c)
    print("2  covol(Fix_c)^2 = 2^(d/2-1+c) p^(d/4): OK")
    for p, want in ((257, (60, 72)), (2689, (234, 224))):
        N = 128
        d, w, num, win = ctx(N, p)
        fx = tuple(short_vectors(fix_basis(d, num, p, c), 0)[0] for c in (0, 1))
        assert fx == want, fx
        A = IntegerMatrix.from_matrix(basis(N, p, w, win))
        LLL.reduction(A)
        for bs in (20, 30, 40):
            BKZ.reduction(A, BKZParam(block_size=bs, flags=BKZ.AUTO_ABORT | BKZ.MAX_LOOPS, max_loops=6))
        rows = [[A[i, j] for j in range(d)] for i in range(d)]
        v = min(rows, key=lambda r: sum(x * x for x in r))
        k = sum(x * x for x in v)
        assert all(sum(c * pow(w, t * b, p) for b, c in enumerate(v)) % p == 0 for t in win)
        assert 2 * k >= max(fx)
        if p == 2689:
            assert k < min(fx) and not is_fixed(v, num, p), k
        print(f"3  N=128 p={p}: min(Fix_0), min(Fix_1) = {fx}; reduced full lattice reaches {k}"
              f" ({'fixed' if is_fixed(v, num, p) else 'not fixed'})")
    print("PASS")
    sys.exit(0)
