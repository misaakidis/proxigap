"""ROUND 171 -- the elementary proximity gap: "no three points of an arc are collinear".

Syndrome map  s_j(u) = sum_x u(x) x^{-j},  j = k..n-1.  A single error a*e_y has syndrome
a*y^{-k} * v(w), w = y^{-1}, where v(w) = (1,w,...,w^{m-1}), m = n-k -- a point of the MOMENT
CURVE.  So a t-error word has syndrome = a sum of t curve points, and

    THE SYNDROME MAP SENDS A LINE OF WORDS TO A LINE OF SYNDROMES.

Claim (Thm 171-A).  If 3t <= n-k then on any line u_0 + z*u_1, either every point is t-close, or
at most TWO are.
Proof.  Three t-close points give three syndromes in a 2-plane, hence a nontrivial dependence
lam_1 s_1 + lam_2 s_2 + lam_3 s_3 = 0.  Expanding each s_i over its <= t curve points gives a
vanishing combination of at most 3t <= m distinct points v(w).  But ANY m distinct points v(w)
are linearly independent (Vandermonde) -- the moment curve is an ARC, which is exactly the MDS
property of RS.  So every coefficient vanishes; each lam_i s_i = 0.  If some s_i = 0 the line
meets the code, and then s(u_z) = (z-z_i)*s_dir is a scalar multiple of a FIXED vector, so the
line is all-close or one-close.  Otherwise all lam_i = 0, contradiction.  QED

Range: 3t <= n-k  <=>  delta <= (1-rho)/3.  Constant 2 is optimal (two prescribed t-close words
determine a line).  This tests it with EXACT distances (enumerating error supports).
"""
import random
from itertools import combinations
from math import comb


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
    for g in range(2, 5000):
        a = pow(g, (p - 1) // n, p)
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return a
    raise RuntimeError


class RS:
    def __init__(self, n, k, p, smooth=True, rng=None):
        self.n, self.k, self.p, self.m = n, k, p, n - k
        if smooth:
            al = rootn(p, n)
            self.L = [pow(al, i, p) for i in range(n)]
        else:                                   # generic (non-group) domain
            self.L = rng.sample(range(1, p), n)
        inv = [pow(x, p - 2, p) for x in self.L]
        self.M = [[pow(xi, j, p) for xi in inv] for j in range(k, n)]   # m x n
        # precompute curve points v(w), w = x^{-1}, scaled: syndrome of e_y is y^{-k} v(y^{-1})
        self.V = [[pow(w, j, p) for j in range(self.m)] for w in inv]

    def syn(self, u):
        p = self.p
        return [sum(mij * ui for mij, ui in zip(row, u)) % p for row in self.M]

    def close(self, s, t):
        """exact: is s a combination of <= t curve points (with nonzero coeffs)?"""
        p, m = self.p, self.m
        if all(v == 0 for v in s):
            return True
        for r in range(1, t + 1):
            for sub in combinations(range(self.n), r):
                # solve  sum_i a_i V[sub[i]] = s   using the first r coordinates, then verify
                A = [[self.V[j][row] for j in sub] for row in range(r)]
                b = [s[row] for row in range(r)]
                a = gauss(A, b, p)
                if a is None:
                    continue
                ok = all(sum(a[i] * self.V[sub[i]][row] for i in range(r)) % p == s[row]
                         for row in range(m))
                if ok:
                    return True
        return False


def gauss(A, b, p):
    n = len(A)
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    for c in range(n):
        pr = next((i for i in range(c, n) if M[i][c] % p), None)
        if pr is None:
            return None
        M[c], M[pr] = M[pr], M[c]
        iv = pow(M[c][c], p - 2, p)
        M[c] = [v * iv % p for v in M[c]]
        for i in range(n):
            if i != c and M[i][c] % p:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[c][j]) % p for j in range(n + 1)]
    return [M[i][n] % p for i in range(n)]


def hits_on_line(C, sa, sb, t):
    p = C.p
    out = []
    for z in range(p):
        s = [(x + z * y) % p for x, y in zip(sa, sb)]
        if C.close(s, t):
            out.append(z)
    return out


def trial(C, t, rng):
    """line through two prescribed t-close words, at DISTINCT error supports."""
    p, n, k = C.p, C.n, C.k
    pts = []
    sup = rng.sample(range(n), t)
    sup2 = rng.sample([i for i in range(n) if i not in sup], t)
    for S in (sup, sup2):
        c = [sum(rng.randrange(p) * pow(x, i, p) for i in range(k)) % p for x in C.L]
        # rebuild consistently: pick coeffs once
        coef = [rng.randrange(p) for _ in range(k)]
        c = [sum(coef[i] * pow(x, i, p) for i in range(k)) % p for x in C.L]
        u = c[:]
        for i in S:
            u[i] = (u[i] + rng.randrange(1, p)) % p
        pts.append(u)
    u1 = [(b - a) % p for a, b in zip(pts[0], pts[1])]
    u0 = pts[0]
    return C.syn(u0), C.syn(u1)


if __name__ == "__main__":
    rng = random.Random(3)
    print("Thm 171-A: 3t <= n-k  =>  a line is all-close or at-most-2-close.\n")
    for (n, k) in ((8, 4), (16, 8)):
        m = n - k
        ps = [q for q in range(n + 1, 300) if q % n == 1 and is_prime(q)][:3]
        for p in ps:
            for smooth in (True, False):
                C = RS(n, k, p, smooth=smooth, rng=rng)
                row = f"n={n} k={k} p={p:>3} m={m} {'smooth mu_n':>12}" if smooth else \
                      f"n={n} k={k} p={p:>3} m={m} {'generic dom':>12}"
                for t in range(1, m // 2 + 1):
                    inrange = 3 * t <= m
                    best, contained = 0, 0
                    for _ in range(40):
                        sa, sb = trial(C, t, rng)
                        h = hits_on_line(C, sa, sb, t)
                        if len(h) == p:
                            contained += 1
                        elif len(h) > best:
                            best = len(h)
                    flag = "OK" if (not inrange or best <= 2) else "VIOLATION"
                    row += (f"  | t={t}{'*' if inrange else ' '} max={best} "
                            f"cont={contained} {flag if inrange else ''}")
                print(row)
    print("\n(* = 3t <= n-k, the range where Thm 171-A applies; cont = #lines fully contained)")
