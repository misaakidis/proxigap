#!/usr/bin/env python3
"""
o026vr — the odd power sums see only the singles: pair-blind windows, the hook window classified, bounded cores for staircase
windows, and the tower identity of the Graeffe descent (round note §209).

Runtime: about 1 min.  numpy only.

Setting.  N = 2^m, T ⊂ mu_N, T = P ⊔ R (antipodal pairs, singles), X = e_1(R) = p_1(T), sigma_c: zeta -> zeta^c.

Claims.
(1) [P] Graeffe grading.  p_c(T) = p_c(R) = sigma_c(X) for odd c (x^c + (-x)^c = 0), and p_{2k}(T) = p_k(T^2) with T^2 the multiset of
    squares.  So every symmetric function f = sum_nu g_nu(p_1, p_3, ...) p_{2nu} gives f(T) = sum_nu g_nu(X, sigma_3 X, ...) p_nu(T^2):
    the singles enter through the Galois twists of one algebraic integer X, everything else through the squared multiset one level down.
    f is pair-blind as a symmetric-function identity (f(t, -t, x) = f(x)) iff f lies in Gamma = Q[p_1, p_3, p_5, ...], the ring of
    Schur Q-functions (classical: Macdonald, Symmetric Functions and Hall Polynomials, Ch. III §8).
(2) [T] The Schur functions in Gamma of degree <= 10 are exactly the staircases (1), (2,1), (3,2,1), (4,3,2,1) (cancellation test
    s(t, -t, x) = s(x) on random points).  Exact expansions [P]: s_21 = (p_1^3 - p_3)/3 and
    s_321 = p_1^6/45 - p_1^3 p_3/9 - p_3^2/9 + p_1 p_5/5.
(3) [P] Energy dominance.  For f in Gamma homogeneous of degree n with c_{1^n} != 0, an antipodal-free zero R has
    |R| <= sum_{mu != 1^n} |c_mu| / |c_{1^n}|: with M_q = E_iota |iota X|^q, ||X^n|| = M_{2n}^{1/2}, ||prod sigma_{mu_i} X|| <= M_{2 l(mu)}^{1/2}
    (Hoelder: the twists have the law of X), l(mu) <= n - 2, and M_{2n} >= s^n.  For s_21 the bound is 1, so
    **s_21(T) = 0 iff T has at most one single** (antipodal pairs plus at most one point), for every N = 2^m; checked exhaustively at
    N = 16.
    For s_321 the bound is 19; the antipodal-free zeros at N = 8, 16 are only the trivial ones (|R| <= 2 < l(321) = 3).
(4) [P] Tower identity.  Let L = floor(log2 j) >= 1, T_{>=L} the union of the maximal cosets x·mu_{2^i} ⊂ T with i >= L, T' = T minus it,
    and R^L the 2^L-th powers of the maximal mu_{2^L}-cosets.  Then e_j(T) = e_j(T') - e_{j - 2^L}(T') e_1(R^L).  Checked on 400 random
    sets at N = 32 and 200 at N = 64.

The prize is not proved.
"""
import itertools

import numpy as np

rng = np.random.default_rng(207)


def hvec(x, n):
    h = np.zeros(n + 1, dtype=complex)
    h[0] = 1
    for v in x:
        for k in range(1, n + 1):
            h[k] += v * h[k - 1]
    return h


def schur(lam, x):
    n = sum(lam) + len(lam) + 2
    h = hvec(x, n)
    l = len(lam)
    M = np.array([[h[lam[i] - i + j] if 0 <= lam[i] - i + j <= n else 0 for j in range(l)] for i in range(l)])
    return np.linalg.det(M)


def partitions(n, m=None):
    m = m or n
    if n == 0:
        yield ()
        return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k):
            yield (k,) + p


def in_gamma(lam, trials=4):
    for _ in range(trials):
        x = list(rng.normal(size=len(lam) + 3) + 1j * rng.normal(size=len(lam) + 3))
        t = rng.normal() + 1j * rng.normal()
        a, b = schur(lam, [t, -t] + x), schur(lam, x)
        if abs(a - b) > 1e-7 * max(1, abs(b)):
            return False
    return True


def mul(a, b, h):
    f = np.convolve(a, b)
    o = f[:h].copy()
    o[: len(f) - h] -= f[h:]
    return o


def pk(exps, N, k):
    h = N // 2
    v = np.zeros(h, dtype=np.int64)
    for e in exps:
        e = (k * e) % N
        if e < h:
            v[e] += 1
        else:
            v[e - h] -= 1
    return v


def esym(exps, N, jmax):
    h = N // 2
    E = [np.zeros(h, dtype=np.int64) for _ in range(jmax + 1)]
    E[0][0] = 1
    for a in exps:
        x = pk([a], N, 1)
        for j in range(jmax, 0, -1):
            E[j] = E[j] + mul(E[j - 1], x, h)
    return E


def tower_split(T, N, L):
    """T' (cosets of level < L) and R^L (2^L-th powers of the maximal mu_{2^L}-cosets), by the Graeffe recursion"""
    level, cur, Tp = 0, set(T), []
    n = N
    while level < L:
        sing = [a for a in cur if (a + n // 2) % n not in cur]
        pairs = [a for a in cur if (a + n // 2) % n in cur and a < n // 2]
        # a single at this level is a maximal coset: lift it back to mu_N
        for a in sing:
            Tp += [b for b in range(N) if (b * 2 ** level) % N == (a * (N // n)) % N]
        cur = {(2 * a) % n // 2 for a in pairs}          # squares, as exponents in Z/(n/2)
        cur = {a % (n // 2) for a in cur}
        n //= 2
        level += 1
    RL = [a for a in cur if (a + n // 2) % n not in cur] if n >= 2 else list(cur)
    return Tp, RL, n


def check_tower(N, trials):
    for _ in range(trials):
        t = int(rng.integers(2, N))
        T = sorted(rng.choice(N, size=t, replace=False).tolist())
        j = int(rng.integers(2, t + 1))
        L = j.bit_length() - 1
        if (1 << L) >= N:
            continue
        Tp, RL, n = tower_split(T, N, L)
        lhs = esym(T, N, j)[j]
        Ep = esym(Tp, N, j)
        e1R = pk([a * (N // n) for a in RL], N, 1)            # e_1(R^L) inside Z[zeta_N] via zeta_n = zeta^{N/n}
        rhs = Ep[j] - mul(Ep[j - (1 << L)], e1R, N // 2)
        assert np.array_equal(lhs, rhs), (N, T, j)
    return trials


def s21(exps, N):
    h = N // 2
    p1 = pk(exps, N, 1)
    v = mul(mul(p1, p1, h), p1, h) - pk(exps, N, 3)
    assert not (v % 3).any()
    return v // 3


def s321x45(exps, N):
    h = N // 2
    P = {k: pk(exps, N, k) for k in (1, 3, 5)}
    p1sq = mul(P[1], P[1], h)
    p1cu = mul(p1sq, P[1], h)
    return mul(p1cu, p1cu, h) - 5 * mul(p1cu, P[3], h) - 5 * mul(P[3], P[3], h) + 9 * mul(P[1], P[5], h)


def main():
    g = {n: [lam for lam in partitions(n) if in_gamma(lam)] for n in range(1, 11)}
    assert {n: v for n, v in g.items() if v} == {1: [(1,)], 3: [(2, 1)], 6: [(3, 2, 1)], 10: [(4, 3, 2, 1)]}, g
    print("(2) Schur functions in Gamma up to degree 10: the staircases only")
    for _ in range(5):                                       # exact expansions, on random points
        x = rng.normal(size=6) + 1j * rng.normal(size=6)
        p = lambda k: np.sum(x ** k)
        assert abs(schur((2, 1), list(x)) - (p(1) ** 3 - p(3)) / 3) < 1e-8
        assert abs(schur((3, 2, 1), list(x)) - (p(1) ** 6 / 45 - p(1) ** 3 * p(3) / 9 - p(3) ** 2 / 9 + p(1) * p(5) / 5)) < 1e-8
    print("(2) s_21 = (p1^3 - p3)/3, s_321 = p1^6/45 - p1^3 p3/9 - p3^2/9 + p1 p5/5; core bounds 1 and (1/9 + 1/9 + 1/5)·45 = 19")
    N = 16
    h = N // 2
    zeros = 0
    for mask in range(1, 1 << N):
        T = {e for e in range(N) if mask >> e & 1}
        z = not s21(sorted(T), N).any()
        singles = sum(1 for a in T if (a + h) % N not in T)
        assert z == (singles <= 1), sorted(T)
        zeros += z
    assert zeros == 2 ** (N // 2) * (1 + N // 2) - 1
    print("(3) N = 16: s_21(T) = 0 exactly when T has at most one single (%d nonempty zeros)" % zeros)
    for N in (8, 16):
        h = N // 2
        found = {}
        for choice in itertools.product((0, 1, 2), repeat=h):
            R = [(a if c == 1 else a + h) for a, c in zip(range(h), choice) if c]
            if R and not s321x45(R, N).any():
                found[len(R)] = found.get(len(R), 0) + 1
        assert max(found) <= 2, found
        print("(3) N = %d: antipodal-free zeros of s_321 by size %s (all trivial: fewer than 3 points)" % (N, dict(sorted(found.items()))))
    print("(4) tower identity checked on %d random sets at N = 32 and %d at N = 64" % (check_tower(32, 400), check_tower(64, 200)))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
