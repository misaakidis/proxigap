#!/usr/bin/env python3
"""ROUND 91 -- Open 90-A, expanded: the b>=1 part IS the ternary count.

Expanding prod_{i<h}(1 + c_i T + T^2), h = n/2, with c_i = z_i + conj(z_i):

    e_s(u) = sum_b C(h-b, (s-b)/2) * e_b(c(u)),

and e_b(c) = sum over signed b-subsets (B,eps) of chi(u * sum_{i in B} eps_i alpha^i).
So the Fourier coefficient

    W_b(lambda) := p^{-1} sum_u chi(-u lambda) e_b(c(u))
                 = #{ d in {-1,0,1}^h : ||d||_0 = b, sum_i d_i alpha^i = lambda }
                 =: T_b(lambda)

EXACTLY -- a count of ternary vectors, not a bound.  Hence

    ** N(lambda) = sum_b C(h-b, (s-b)/2) * T_b(lambda) **

which is R85 Theorem 85.1 verbatim, re-derived from the character side.  So
OPEN 90-A IS THE TERNARY CRITERION: the duality route is not independent of the
moment and transposition routes.  All four converge on one problem.

Verified here: W_b = T_b for every b and lambda, and the reassembly N(lambda).
"""
import itertools
from cmath import exp, pi
from math import comb


def isprime(m):
    if m < 2:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return False
        i += 1
    return True


def nth_root(p, n):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) == p - 1:
            return z
    raise RuntimeError


def chi(a, p):
    return exp(2j * pi * (a % p) / p)


def e_b_of_c(c, b):
    poly = [1.0 + 0j]
    for ci in c:
        poly = [(poly[j] if j < len(poly) else 0)
                + (poly[j - 1] * ci if j else 0)
                for j in range(len(poly) + 1)]
    return poly[b] if b < len(poly) else 0


def ternary_counts(n, p, alpha):
    """T_b(lambda) by direct enumeration over {-1,0,1}^{n/2}."""
    h = n // 2
    pw = [pow(alpha, i, p) for i in range(h)]
    T = {}
    for d in itertools.product((0, 1, -1), repeat=h):
        b = sum(1 for x in d if x)
        lam = sum(x * v for x, v in zip(d, pw)) % p
        T[(b, lam)] = T.get((b, lam), 0) + 1
    return T


def main():
    print("=" * 92)
    print("ROUND 91 -- Open 90-A expanded: W_b(lambda) = T_b(lambda) exactly")
    print("=" * 92)
    for (n, p) in ((8, 17), (8, 41), (12, 13)):
        if (p - 1) % n:
            continue
        h = n // 2
        alpha = nth_root(p, n)
        T = ternary_counts(n, p, alpha)
        print(f"\n  ---- n={n} h={h} p={p} alpha={alpha} ----")

        # W_b(lambda) via the character sum
        worst = 0.0
        for b in range(h + 1):
            for lam in range(p):
                tot = 0j
                for u in range(p):
                    c = [2 * chi(u * pow(alpha, i, p), p).real for i in range(h)]
                    tot += chi(-u * lam, p) * e_b_of_c(c, b)
                worst = max(worst, abs((tot / p).real - T.get((b, lam), 0)))
        print(f"  W_b(lambda) == T_b(lambda) for all b,lambda: "
              f"max error {worst:.2e}")

        # reassembly: N(lambda) = sum_b C(h-b,(s-b)/2) T_b(lambda)
        for s in (4, 6):
            if s > n:
                continue
            pw = [pow(alpha, i, p) for i in range(n)]
            true = {}
            for S in itertools.combinations(range(n), s):
                lam = sum(pw[i] for i in S) % p
                true[lam] = true.get(lam, 0) + 1
            err = 0
            for lam in range(p):
                pred = 0
                for b in range(h + 1):
                    if (s - b) % 2 or s < b or (s - b) // 2 > h - b:
                        continue
                    pred += comb(h - b, (s - b) // 2) * T.get((b, lam), 0)
                err = max(err, abs(pred - true.get(lam, 0)))
            cry = comb(h, s // 2) if s % 2 == 0 else 0
            print(f"  s={s}: N(lambda) = sum_b C(h-b,(s-b)/2) T_b(lambda) "
                  f"reproduced exactly: {err == 0}   "
                  f"[b=0 term = C({h},{s//2}) = {cry}, "
                  f"max N = {max(true.values())}]")

        # how the b>=1 mass is distributed -- the concentration question
        tot_b = {}
        for (b, lam), v in T.items():
            tot_b.setdefault(b, [0, 0])
            tot_b[b][0] += v
            tot_b[b][1] = max(tot_b[b][1], v)
        print(f"  {'b':>3} {'#ternary d':>12} {'C(h,b)2^b':>11} "
              f"{'max_lam T_b':>12} {'average':>10} {'concentration':>14}")
        for b in sorted(tot_b):
            tot, mx = tot_b[b]
            print(f"  {b:>3} {tot:>12,} {comb(h,b)*2**b:>11,} {mx:>12,} "
                  f"{tot/p:>10.3f} {mx*p/max(tot,1):>14.2f}")
    print("\n  -> max_lambda T_b is the Littlewood-Offord concentration of the "
          "signed sums of mu_n.")
    print("     Inverse LO: large concentration forces additive structure in "
          "{alpha^i} -- and multiplicative")
    print("     subgroups are additively unstructured (sum-product). That is the "
          "named route.")


if __name__ == "__main__":
    main()
