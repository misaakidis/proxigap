#!/usr/bin/env python3
"""ROUND 122 -- the attack word is x^r, written down explicitly.

For w = x^r on the domain L and an r-subset S, the interpolant of x^r through S
is  x^r mod prod_{v in S}(x - v),  whose coefficients of x^{k}..x^{r-1} are
exactly e_1(S), ..., e_{r-k}(S)  (up to sign).  Hence

    S carries a codeword agreeing with w on S   <=>   e_1(S) = ... = e_{r-k}(S) = 0,

which is LANDING C.5's "one more rung below capacity costs one more pinned
elementary symmetric function", made completely explicit:

    w = x^r,  agreement r,  delta = 1 - r/n,  and the family is
    F_j(L) := {S subset L : |S| = r, e_1(S) = ... = e_j(S) = 0},  j = r - k.

This script (a) verifies the equivalence, (b) evaluates |Lambda(x^r, delta)|
exactly with R121's tool, and (c) compares mu_n against generic domains -- the
comparison R121's hill climb could not resolve, now with the right word.
"""
import sys
import itertools
from math import comb, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root
from prize_round121_listsearch_20260816 import build, list_size


def family(dom, r, j, p):
    """{S : |S| = r, e_1(S) = ... = e_j(S) = 0}, by brute force over subsets."""
    n = len(dom)
    out = []
    for S in itertools.combinations(range(n), r):
        vals = [dom[i] % p for i in S]
        ok = True
        for t in range(1, j + 1):
            e = 0
            for C in itertools.combinations(vals, t):
                pr = 1
                for x in C:
                    pr = pr * x % p
                e = (e + pr) % p
            if e:
                ok = False
                break
        if ok:
            out.append(S)
    return out


def verify_equivalence(dom, k, p, r, subs, L):
    """check: S in family  <=>  the interpolant of x^r through S has degree < k."""
    n = len(dom)
    D = np.array(dom, dtype=np.int64) % p
    w = np.array([pow(int(v), r, p) for v in D], dtype=np.int64)
    j = r - k
    fam = set(family(dom, r, j, p))
    bad = 0
    tested = 0
    for S in itertools.combinations(range(n), r):
        tested += 1
        # interpolate w on the first k points of S, check agreement on all of S
        Sl = list(S)
        A = np.array([[pow(int(D[i]), c, p) for c in range(k)] for i in Sl[:k]],
                     dtype=np.int64)
        rhs = w[Sl[:k]]
        try:
            from prize_round121_listsearch_20260816 import build as _b
        except Exception:
            pass
        coef = solve_mod(A, rhs, p)
        if coef is None:
            continue
        vals = np.array([sum(int(coef[c]) * pow(int(D[i]), c, p) for c in range(k)) % p
                         for i in Sl], dtype=np.int64)
        deg_lt_k = bool(np.all(vals == w[Sl]))
        if deg_lt_k != (S in fam):
            bad += 1
    return tested, bad, len(fam)


def solve_mod(A, b, p):
    n = A.shape[0]
    M = np.concatenate([A % p, (b % p).reshape(-1, 1)], axis=1)
    for c in range(n):
        piv = next((rr for rr in range(c, n) if M[rr, c] % p), None)
        if piv is None:
            return None
        M[[c, piv]] = M[[piv, c]]
        M[c] = M[c] * pow(int(M[c, c]), -1, p) % p
        for rr in range(n):
            if rr != c and M[rr, c]:
                M[rr] = (M[rr] - M[rr, c] * M[c]) % p
    return M[:, n] % p


def main():
    rng = np.random.default_rng(122)
    n, k = 16, 8
    rho = k / n
    print("=" * 96)
    print(f"122. THE ATTACK WORD IS x^r.   n={n} k={k} rho={rho}"
          f"  Johnson={1-sqrt(rho):.4f} capacity={1-rho:.4f}")
    print("=" * 96)
    p = 257
    g = primitive_root(p)
    a = pow(g, (p - 1) // n, p)
    mu = [pow(a, i, p) for i in range(n)]
    print("\n  (a) verifying   S in F_j  <=>  interpolant of x^r through S has degree < k")
    for r in (9, 10):
        subs, L = build(mu, k, p)
        tested, bad, fs = verify_equivalence(mu, k, p, r, subs, L)
        print(f"      r={r} (j={r-k}): {tested} subsets tested, {bad} mismatches,"
              f" |F_j| = {fs}")

    print("\n  (b) the list at w = x^r, exactly, mu_n vs generic domains")
    print(f"{'p':>6} {'r':>3} {'j':>3} {'delta':>8} {'domain':>10} {'|F_j|':>7}"
          f" {'|Lambda(x^r)|':>14} {'best hill-climb':>16}")
    hill = {(257, 9): 79, (257, 10): 4, (257, 11): 1}
    for p in (257, 641, 1153):
        if (p - 1) % n:
            continue
        g = primitive_root(p)
        a = pow(g, (p - 1) // n, p)
        mu = [pow(a, i, p) for i in range(n)]
        doms = [("mu_16", mu)]
        for t in range(2):
            doms.append((f"random {t}",
                         [int(x) for x in rng.choice(np.arange(1, p), size=n, replace=False)]))
        for nm, dom in doms:
            subs, L = build(dom, k, p)
            D = np.array(dom, dtype=np.int64) % p
            for r in (9, 10, 11):
                w = np.array([pow(int(v), r, p) for v in D], dtype=np.int64)
                lam = list_size(w, subs, L, p, r)
                fs = len(family(dom, r, r - k, p))
                hc = hill.get((p, r), None)
                print(f"{p:6d} {r:3d} {r-k:3d} {1-r/n:8.4f} {nm:>10} {fs:7d}"
                      f" {lam:14d} {('%d' % hc) if hc else '-':>16}")
            print()


if __name__ == "__main__":
    main()
