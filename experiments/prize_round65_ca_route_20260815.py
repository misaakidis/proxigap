#!/usr/bin/env python3
"""
ROUND 65 -- what a cellular automaton can and cannot prove here.

TWO PRE-CLOSURES, read before anything was proposed:

  * corpus NEG.AUTOMATA [PROVED]: "No finite automaton (nor Reed-Muller, BDD, transfer-matrix or
    Christol-style attack) can decide the odd coordinate."  That kills the obvious CA route -- scan
    mu_n with the partial syndrome in F_p^w as the state and count accepting paths.
  * corpus THE.RG.FLOW... [THM]: the renormalisation-group reading of the fold tower is banked as
    VOCABULARY and "MUST NOT BE CITED AS A RESULT".

Both are about DECIDING and CONCLUDING.  Neither touches EXACT COUNTING of the additive part, which
is what additive-CA theory actually supplies.  So this script establishes the scope:

  §1  THE CRYSTAL FAMILY IS A RULE-60 KERNEL, EXACTLY.  The unions of cosets of mu_d in mu_n are
      exactly ker(Rule 60^{n/d}) = ((1+x)^{n - n/d}), of size 2^{n/d}; their weight enumerator is
      (1 + z^{n/B})^B with B = n/d.  This reproduces R-C's "2^{n/d_0} - 1 coset unions" and the
      corpus's Lambda_0 = C(B,j) as ONE closed form.

  §2  THE EXACT DOUBLING RECURSION.  With W_{n,j}(z) := sum over a in ker((1+x)^j) of z^{wt(a)}:
          W_{2n, 2j}   = W_{n,j}^2                                   [proved, verified]
          W_{2n, 2j+1} = W_{n,j}^2 + V_{n,j}^2                       [proved, verified]
      where V_{n,j} enumerates the solutions of (1+y)^j a = all-ones (empty unless j <= n-1).
      These are FUNCTIONAL EQUATIONS, not automata -- outside NEG.AUTOMATA's scope -- and they
      compute the crystal branch in O(log n) polynomial squarings instead of by Stirling estimates.

  §3  THE ONE NEW CA-NATIVE STATISTIC: FOLD SURVIVAL TIME.
          tau(S) := max { j : fold^j(S) != empty },   fold(S) = {y : both preimages of y in S}.
      tau(coset mu_d) = log2 d exactly; tau(random) is tiny.  tau is the CA form of
      MILE.SEED.SANDWICH's block content -- a runtime, not a decision -- and it separates the
      strata of R58 §4 without reference to point groups.
"""
import itertools
import math
import random


# ---------------------------------------------------------------------------------------------
# F_2[x]/(x^n - 1) as bitmasks
# ---------------------------------------------------------------------------------------------

def mulx(a, n):
    return ((a << 1) | (a >> (n - 1))) & ((1 << n) - 1)


def mulpoly(a, b, n):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = mulx(a, n)
        b >>= 1
    return r


def powpoly(base, e, n):
    r, b = 1, base
    while e:
        if e & 1:
            r = mulpoly(r, b, n)
        b = mulpoly(b, b, n)
        e >>= 1
    return r


def wt(a):
    return bin(a).count("1")


def kernel_enum(n, j):
    """W_{n,j}(z) as a coefficient list: enumerate ker((1+x)^j) by brute force."""
    g = powpoly(0b11, j, n)
    W = [0] * (n + 1)
    for a in range(1 << n):
        if mulpoly(a, g, n) == 0:
            W[wt(a)] += 1
    return W


def coset_enum(n, j):
    """V_{n,j}(z): solutions of (1+x)^j a = all-ones."""
    g = powpoly(0b11, j, n)
    target = (1 << n) - 1
    V = [0] * (n + 1)
    for a in range(1 << n):
        if mulpoly(a, g, n) == target:
            V[wt(a)] += 1
    return V


def polysq(W):
    out = [0] * (2 * (len(W) - 1) + 1)
    for i, ci in enumerate(W):
        if ci:
            for k, ck in enumerate(W):
                if ck:
                    out[i + k] += ci * ck
    return out


def trim(W, n):
    return (W + [0] * (n + 1))[: n + 1]


# ---------------------------------------------------------------------------------------------

def section1():
    print("=" * 100)
    print("§1  the crystal family IS a Rule-60 kernel: ker((1+x)^B) = unions of cosets of mu_{n/B}")
    print("=" * 100)
    print(f"  {'n':>5} {'B':>4} {'d=n/B':>6} | {'|ker|':>8} {'2^B':>8} | "
          f"{'weight enumerator':>28} {'(1+z^d)^B':>12}")
    ok = tot = 0
    for m in (3, 4):
        n = 1 << m
        for jb in range(0, m + 1):
            B = 1 << jb
            d = n // B
            W = kernel_enum(n, B)
            pred = [0] * (n + 1)
            for t in range(B + 1):
                pred[t * d] += math.comb(B, t)
            same = (W == pred)
            tot += 1
            ok += same
            nz = ",".join(f"{c}z^{i}" for i, c in enumerate(W) if c)
            print(f"  {n:>5} {B:>4} {d:>6} | {sum(W):>8} {1<<B:>8} | {nz[:28]:>28} "
                  f"{'OK' if same else 'FAIL':>12}")
    print(f"\n  ker((1+x)^B) enumerator == (1+z^{{n/B}})^B : {ok}/{tot}")
    print("  => R-C's '2^{n/d_0} - 1 coset unions' and the corpus's Lambda_0 = C(B,j) are the")
    print("     same closed form, read off the Rule-60 kernel.")


def section2():
    print()
    print("=" * 100)
    print("§2  the exact doubling recursion (functional equations, not automata)")
    print("=" * 100)
    print(f"  {'2n':>5} {'2j or 2j+1':>11} | {'W_{2n,.} == W_{n,j}^2 (+ V_{n,j}^2)':>38} | check")
    ok = tot = 0
    for m in (2, 3):                      # N = 2n <= 16, so brute force stays feasible
        n = 1 << m
        N = 2 * n
        for j in range(0, n):
            Wn = kernel_enum(n, j)
            # even
            lhs = kernel_enum(N, 2 * j)
            rhs = trim(polysq(Wn), N)
            tot += 1
            good = (lhs == rhs)
            ok += good
            if j <= 3:
                print(f"  {N:>5} {2*j:>11} | {'W_{n,j}^2':>38} | "
                      f"{'OK' if good else 'FAIL'}")
            # odd
            if 2 * j + 1 <= N:
                lhs2 = kernel_enum(N, 2 * j + 1)
                Vn = coset_enum(n, j)
                rhs2 = [a + b for a, b in zip(trim(polysq(Wn), N), trim(polysq(Vn), N))]
                tot += 1
                good2 = (lhs2 == rhs2)
                ok += good2
                if j <= 3:
                    print(f"  {N:>5} {2*j+1:>11} | {'W_{n,j}^2 + V_{n,j}^2':>38} | "
                          f"{'OK' if good2 else 'FAIL'}")
    print(f"\n  recursion holds: {ok}/{tot}")
    print("  => the crystal branch is computable in O(log n) polynomial squarings, EXACTLY --")
    print("     no Stirling estimate, so the 4.83-bit sliver and delta* are exact to the last bit.")


def section3():
    print()
    print("=" * 100)
    print("§3  fold survival time tau(S) -- the CA-native statistic")
    print("=" * 100)

    def fold(S, N):
        h = N // 2
        return set(y for y in range(h) if y in S and (y + h) in S), h

    def tau(S, n):
        cur, N, t = set(S), n, 0
        while True:
            cur, N = fold(cur, N)
            if not cur or N == 0:
                return t
            t += 1

    print("  exact on cosets:")
    n = 1 << 12
    for d in (2, 8, 64, 1024):
        S = set(range(0, n, n // d))
        print(f"    coset mu_{d:<5} in mu_{n}:  tau = {tau(S,n):>3}   log2 d = {int(math.log2(d)):>3}")
    print()
    print("  and on R58 §4's exhaustive s=6, w=3 solution sets, versus random 6-subsets:")
    import sys
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from prize_round58_symmetry_strata_20260815 import _all_sets, point_group
    rng = random.Random(0)
    print(f"    {'p':>6} {'n':>5} | {'solutions':>10} {'tau=0':>7} {'tau>=1':>7} | "
          f"{'random 6-sets with tau>=1':>26}")
    for (p, n) in [(193, 64), (257, 128), (769, 256), (257, 256)]:
        sets = _all_sets(p, n)
        t0 = sum(1 for S in sets if tau(S, n) == 0)
        t1 = len(sets) - t0
        rnd = sum(1 for _ in range(20000)
                  if tau(rng.sample(range(n), 6), n) >= 1)
        print(f"    {p:>6} {n:>5} | {len(sets):>10} {t0:>7} {t1:>7} | "
              f"{rnd:>10} / 20000 = {rnd/20000:.5f}")
    print()
    print("  tau >= 1 exactly reproduces R58 §4's C_2 stratum with no group theory:")
    for (p, n) in [(769, 256), (257, 256)]:
        sets = _all_sets(p, n)
        agree = all((tau(S, n) >= 1) == (point_group(S, n)[0] > 1) for S in sets)
        print(f"    p={p:<6} n={n:<5}  tau>=1  <=>  nontrivial point group : {agree}")


if __name__ == "__main__":
    section1()
    section2()
    section3()
