"""ROUND 171 -- proximity gaps below unique decoding ARE Bezout for the rational normal curve.

On a smooth domain L = mu_n, RS[L,k] is the cyclic code of band-limited functions, and the
syndrome map  s_j(u) = sum_{x in L} u(x) x^{-j},  j = k..n-1,  sends a single error a*e_y to

    a * ( y^{-k}, ..., y^{-(n-1) })  =  a y^{-k} * (1, w, w^2, ..., w^{d}),   w = y^{-1},

i.e. to a point of the RATIONAL NORMAL CURVE of degree d = n-k-1 in P^d.  Hence

    u is t-close to RS   <=>   s(u) lies on the t-th secant variety sigma_t(RNC_d)
                               (with the extra finite-field condition: locator roots in L).

sigma_t(RNC_d) has dim 2t-1 and degree  C(d-t+1, t)  (the Hankel/catalecticant determinantal
degree; t=1 gives d, the degree of the RNC itself).  Bezout therefore gives a PROXIMITY GAP with
an explicit constant:

    a line u_0 + z*u_1 either lies inside sigma_t, or meets it in at most C(d-t+1,t) points.

and it dies exactly when 2t-1 >= d, i.e. t >= (n-k)/2 -- the unique decoding radius.  This tests
the constant by searching for lines with as many t-close points as possible.
"""
import random
from itertools import combinations


def is_prime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def rootn(p, n):
    for g in range(2, 2000):
        a = pow(g, (p - 1) // n, p)
        if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in (2,) if n % q == 0):
            return a
    raise RuntimeError


class Setup:
    def __init__(self, n, k, p):
        self.n, self.k, self.p = n, k, p
        al = rootn(p, n)
        self.L = [pow(al, i, p) for i in range(n)]
        self.Lset = set(self.L)
        self.m = n - k                       # syndrome length
        self.d = n - k - 1                   # RNC degree

    def syndrome(self, u):
        p, n, k = self.p, self.n, self.k
        s = []
        for j in range(k, n):
            acc = 0
            for x, ux in zip(self.L, u):
                acc += ux * pow(x, (-j) % (self.n) * 1, p) if False else 0
            s.append(acc)
        return s

    def syn(self, u):
        """s_j = sum_x u(x) x^{-j}, j = k..n-1."""
        p = self.p
        inv = [pow(x, p - 2, p) for x in self.L]
        out = []
        for j in range(self.k, self.n):
            acc = 0
            for x_inv, ux in zip(inv, u):
                acc = (acc + ux * pow(x_inv, j, p)) % p
            out.append(acc)
        return out

    def close_rank(self, s, tmax):
        """least t <= tmax with s on sigma_t AND locator roots in L; else None."""
        p, m = self.p, self.m
        if all(v == 0 for v in s):
            return 0
        for t in range(1, tmax + 1):
            # locator: find lambda with s_{j+t} = sum_i lambda_i s_{j+i}, j = 0..m-1-t
            rows, rhs = [], []
            for j in range(0, m - t):
                rows.append([s[j + i] for i in range(t)])
                rhs.append(s[j + t])
            lam = solve(rows, rhs, p)
            if lam is None:
                continue
            # locator poly  X^t - lam_{t-1}X^{t-1} - ... - lam_0 ; roots must lie in L
            roots = [w for w in self.L
                     if (pow(w, t, p) - sum(lam[i] * pow(w, i, p) for i in range(t))) % p == 0]
            if len(roots) >= t:
                return t
        return None


def solve(rows, rhs, p):
    """least-structured solve: consistent solution of rows*lam = rhs over F_p, or None."""
    if not rows:
        return None
    ncol = len(rows[0])
    A = [r[:] + [b] for r, b in zip(rows, rhs)]
    nrow = len(A)
    piv = []
    r = 0
    for c in range(ncol):
        pr = next((i for i in range(r, nrow) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], p - 2, p)
        A[r] = [v * iv % p for v in A[r]]
        for i in range(nrow):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(ncol + 1)]
        piv.append(c)
        r += 1
        if r == nrow:
            break
    for i in range(r, nrow):
        if A[i][ncol] % p:
            return None                       # inconsistent
    lam = [0] * ncol
    for i, c in enumerate(piv):
        lam[c] = A[i][ncol] % p
    return lam


def codeword(S, coeffs):
    p = S.p
    return [sum(c * pow(x, i, p) for i, c in enumerate(coeffs)) % p for x in S.L]


def line_hits(S, u0, u1, t):
    """#{z in F_p : u0 + z u1 is t-close}, and whether the whole line is t-close."""
    p = S.p
    cnt = 0
    for z in range(p):
        u = [(a + z * b) % p for a, b in zip(u0, u1)]
        r = S.close_rank(S.syn(u), t)
        if r is not None and r <= t:
            cnt += 1
    return cnt


def search(n, k, p, t, trials, rng):
    S = Setup(n, k, p)
    best, bestinfo = 0, None
    for _ in range(trials):
        # build a line through two prescribed t-close words
        pts = []
        for _ in range(2):
            c = codeword(S, [rng.randrange(p) for _ in range(k)])
            u = c[:]
            for x in rng.sample(range(n), t):
                u[x] = (u[x] + rng.randrange(1, p)) % p
            pts.append(u)
        z1, z2 = 0, 1
        u1 = [((b - a) * pow(z2 - z1, p - 2, p)) % p for a, b in zip(pts[0], pts[1])]
        u0 = [(a - z1 * v) % p for a, v in zip(pts[0], u1)]
        h = line_hits(S, u0, u1, t)
        if h > best:
            best, bestinfo = h, (u0, u1)
        if h >= p:                            # contained branch
            break
    return best


if __name__ == "__main__":
    rng = random.Random(7)
    print("bound = deg sigma_t(RNC_d) = C(d-t+1, t),  d = n-k-1;  "
          "gap dies at t >= (n-k)/2 (unique decoding)\n")
    from math import comb
    for (n, k) in ((8, 4), (16, 8)):
        d = n - k - 1
        for p in [q for q in range(17, 400) if q % n == 1 and is_prime(q)][:3]:
            line = f"n={n} k={k} p={p:>4} d={d}: "
            for t in range(1, (n - k) // 2 + 1):
                bound = comb(d - t + 1, t) if d - t + 1 >= t else None
                got = search(n, k, p, t, trials=60 if n == 8 else 25, rng=rng)
                tag = f"t={t}: max hits {got:>3} / bound {bound}"
                line += tag + "   "
            print(line)
