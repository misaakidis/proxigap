#!/usr/bin/env python3
"""Audit for section 16 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

Averaged level decorrelation through Newton's identity and Jensen's formula.
Notation: D = mu_N in F_p (N | p - 1), h < N, xi in F_p^h,
f_xi(x) = sum_{j<=h} xi_j x^j, e_p(a) = exp(2 pi i a / p),
W_xi = sum_{x in D} e_p(f_xi(x))   (window Weyl sum),
Z_t = #{A in D : |A| = t, p_1(A) = ... = p_h(A) = 0}.

Claims asserted:

  1. Orthogonality: Z_t = p^-h sum_xi S_t(xi), S_t(xi) = [u^t] P_xi(u),
     P_xi(u) = prod_{x in D} (1 + u e_p(f_xi(x))).   (exact, N = 16, p = 97)
  2. Newton-Jensen: for |u| < 1,
        log P_xi(u) = sum_{k>=1} (-1)^(k+1) u^k W_(k xi) / k.   (float, 1e-9)
  3. Gaussian moments: for m <= h (and m < p),
        p^-h sum_xi |W_xi|^(2m) = #{(x, y) in D^m x D^m : y a rearrangement of x}
                                <= m! N^m.                      (exact)
  4. The theorem's inequality holds: for 0 < r < 1,
        |Z_t - C(N,t) p^-h| <= r^-t exp(omega N L(r) + (N/p) log(1/(1-r^p))),
     omega = max_{xi != 0} |W_xi| / N, L(r) = log(1/(1-r)).  Checked at
     N = 16, p = 97, h = 1, 2 for every t and r = t/(N-t) (t < N/2).
  5. Structured frequencies: if N/2 <= h, then omega >= cos(2 pi / p)
     (xi = e_(N/2): f = x^(N/2) takes only the values +1, -1).
  6. Theorem (uniform form): with omega* = max(omega, 1/p) <= 1/2,
        |Z_t - C(N,t) p^-h| <= exp(1 + omega* N log(e/omega*))  for every t.
     Checked at N = 16, p = 97, h = 1, 2.
  7. Barrier: if p >= N^2 and 1 <= m <= min(h, N-1), then
        omega >= (m! N!/(N-m)! / 2)^(1/(2m)) / N.
     Checked at (N, p, h) = (8, 97, 2), (8, 97, 3), (16, 257, 2).

Runtime: about a minute.  Stdlib only.
"""
import cmath
import itertools
import math
import random
from math import comb, factorial


def root(N, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // N, p)
        if pow(z, N // 2, p) == p - 1:
            return z


def ep(a, p):
    return cmath.exp(2j * math.pi * (a % p) / p)


def weyl(dom, xi, p):
    return sum(ep(sum(c * pow(x, j + 1, p) for j, c in enumerate(xi)), p)
               for x in dom)


def esym_complex(vals, t):
    e = [1] + [0] * t
    for v in vals:
        for i in range(t, 0, -1):
            e[i] += e[i - 1] * v
    return e[t]


def main():
    rng = random.Random(16)
    N, p = 16, 97
    dom = [pow(root(N, p), i, p) for i in range(N)]

    # exact Z_t for h = 1, 2 by enumeration
    Z = {}
    for h in (1, 2):
        cnt = [0] * (N + 1)
        for mask in range(1 << N):
            A = [dom[i] for i in range(N) if mask >> i & 1]
            if all(sum(pow(x, j, p) for x in A) % p == 0 for j in range(1, h + 1)):
                cnt[len(A)] += 1
        Z[h] = cnt

    # 1. orthogonality
    for h in (1, 2):
        for t in (3, 6, 8):
            tot = 0
            for xi in itertools.product(range(p), repeat=h):
                vals = [ep(sum(c * pow(x, j + 1, p) for j, c in enumerate(xi)), p)
                        for x in dom]
                tot += esym_complex(vals, t)
            assert abs(tot / p ** h - Z[h][t]) < 1e-6
    print("1. Z_t = p^-h sum_xi S_t(xi)")

    # 2. Newton-Jensen series
    for _ in range(30):
        h = rng.randint(1, 3)
        xi = [rng.randrange(p) for _ in range(h)]
        u = 0.6 * cmath.exp(2j * math.pi * rng.random())
        lhs = sum(cmath.log(1 + u * ep(sum(c * pow(x, j + 1, p)
                                             for j, c in enumerate(xi)), p))
                  for x in dom)
        rhs = sum((-1) ** (k + 1) * u ** k
                  * weyl(dom, [k * c % p for c in xi], p) / k
                  for k in range(1, 200))
        assert abs(lhs - rhs) < 1e-9
    print("2. log P_xi(u) = sum_k (-1)^(k+1) u^k W_(k xi)/k")

    # 3. Gaussian moments up to order h
    for h in (2, 3):
        W = [weyl(dom, xi, p) for xi in itertools.product(range(p), repeat=h)]
        for m in range(1, h + 1):
            mom = sum(abs(w) ** (2 * m) for w in W) / p ** h
            rearr = 0
            for x in itertools.product(range(N), repeat=m):
                c = {}
                for v in x:
                    c[v] = c.get(v, 0) + 1
                r = factorial(m)
                for v in c.values():
                    r //= factorial(v)
                rearr += r
            assert abs(mom - rearr) < 1e-6 * rearr, (h, m, mom, rearr)
            assert rearr <= factorial(m) * N ** m
    print("3. E_xi |W_xi|^(2m) = #rearrangement pairs <= m! N^m for m <= h")

    # 4. the inequality
    for h in (1, 2):
        omega = max(abs(weyl(dom, xi, p))
                    for xi in itertools.product(range(p), repeat=h)
                    if any(xi)) / N
        for t in range(1, N // 2):
            r = t / (N - t)
            L = math.log(1 / (1 - r))
            bound = r ** (-t) * math.exp(omega * N * L
                                         + (N / p) * math.log(1 / (1 - r ** p)))
            assert abs(Z[h][t] - comb(N, t) / p ** h) <= bound
        print(f"4. h={h}: omega = {omega:.4f}; inequality holds for every t < N/2")

    # 5. structured frequency
    N2, p2 = 8, 17
    dom2 = [pow(root(N2, p2), i, p2) for i in range(N2)]
    h = N2 // 2
    xi = [0] * h
    xi[N2 // 2 - 1] = 1
    assert abs(abs(weyl(dom2, xi, p2)) / N2 - math.cos(2 * math.pi / p2)) < 1e-12
    print("5. window containing N/2: omega >= cos(2 pi/p)")

    # 6. uniform theorem
    for h in (1, 2):
        omega = max(abs(weyl(dom, xi, p))
                    for xi in itertools.product(range(p), repeat=h)
                    if any(xi)) / N
        om = max(omega, 1 / p)
        if om <= 0.5:
            bound = math.exp(1 + om * N * math.log(math.e / om))
            for t in range(N + 1):
                assert abs(Z[h][t] - comb(N, t) / p ** h) <= bound
            print(f"6. h={h}: |Z_t - C(N,t)/p^h| <= exp(1 + omega N log(e/omega)) "
                  f"= {bound:.3g} for all t")
        else:
            print(f"6. h={h}: omega = {omega:.3f} > 1/2, theorem vacuous here")

    # 7. lower bound on omega
    for (N3, p3, h3) in ((8, 97, 2), (8, 97, 3), (16, 257, 2)):
        dom3 = [pow(root(N3, p3), i, p3) for i in range(N3)]
        omega = max(abs(weyl(dom3, xi, p3))
                    for xi in itertools.product(range(p3), repeat=h3)
                    if any(xi)) / N3
        for m in range(1, min(h3, N3 - 1) + 1):
            lb = (factorial(m) * factorial(N3) / factorial(N3 - m) / 2) \
                ** (1 / (2 * m)) / N3
            assert omega >= lb - 1e-12, (N3, p3, h3, m, omega, lb)
        print(f"7. (N,p,h)=({N3},{p3},{h3}): omega = {omega:.4f} >= "
              f"moment lower bound {lb:.4f}")
    print("PASS")


if __name__ == "__main__":
    main()
