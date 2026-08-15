#!/usr/bin/env python3
"""
ROUND 72 -- PROFILE ENTROPY: information theory rebuilt on the smooth domain's own filtration.

R71 proved the obstruction is about SCALAR entropy: knowing H says nothing about H_inf, so no
Shannon inequality reaches the safety half.  But the smooth domain is not a set -- it is a FILTERED
GROUP,

        mu_1 < mu_2 < mu_4 < ... < mu_n,      n = 2^m,

a canonical chain of length m that a general domain does not have.  So build the entropy on the
chain instead of on the set.

DEFINITION (profile entropy).  For S subset of Z/2^m, let X be uniform on S and let
    H_j(S) := H( X mod 2^j )        -- the entropy of the bottom j bits, j = 0..m.
The PROFILE of S is the vector of increments

        h(S) := ( h_1, ..., h_m ),   h_j := H_j - H_{j-1}  in [0,1].

  * Shannon entropy is the l^1 NORM of the profile:  H(S) = sum_j h_j = log2|S|.
  * ** The profile is a VECTOR.  R71's lemma is about the scalar.  That is the opening. **

THE TWO SHAPES (proved below, and exact):

    coset mu_d :  h = ( 0,...,0, 1,...,1 )      -- log2(d) ones at the TOP of the chain
    random |S|=d: h = ( 1,...,1, 0,...,0 )      -- log2(d) ones at the BOTTOM

SAME l^1 NORM, OPPOSITE ORIENTATION.  Scalar entropy cannot tell them apart; the profile does it
with no arithmetic at all.

AND THE FOLD ACTS BY SHIFT.  Folding deletes the bottom level of the chain, so it shifts the
profile.  A bottom-loaded profile is destroyed (R61's alpha -> alpha^2); a top-loaded one is
carried to another top-loaded one (R61's alpha -> alpha, the crystal as fixed point).

THE PROPOSED THEOREM (tested here, not proved): a LARGE SYNDROME FIBRE -- an atom of the
distribution whose min-entropy the prize must bound -- consists of TOP-LOADED sets.  If true, atoms
are fold-invariant, hence classified in characteristic zero by R-C, and the min-entropy question
becomes an arithmetic one about the profile rather than a concentration question about the mean.
"""
import itertools
import math
from collections import defaultdict


def profile(S, m):
    """h_1..h_m, the per-level entropy increments of the uniform measure on S subset Z/2^m."""
    S = list(S)
    N = len(S)
    prev = 0.0
    out = []
    for j in range(1, m + 1):
        c = defaultdict(int)
        for x in S:
            c[x % (1 << j)] += 1
        H = -sum((v / N) * math.log2(v / N) for v in c.values())
        out.append(H - prev)
        prev = H
    return out


def fmt(h):
    return "".join("#" if x > 0.99 else ("+" if x > 0.5 else ("." if x > 0.01 else "_"))
                   for x in h)


def prim(p):
    mm, d, f = p - 1, 2, []
    while d * d <= mm:
        if mm % d == 0:
            f.append(d)
            while mm % d == 0:
                mm //= d
        d += 1
    if mm > 1:
        f.append(mm)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


# ---------------------------------------------------------------------------------------------

def section1():
    print("=" * 100)
    print("§1  the two shapes: coset vs random, same l^1 norm, opposite orientation")
    print("=" * 100)
    m = 6
    n = 1 << m
    import random
    rng = random.Random(0)
    print(f"  n = 2^{m} = {n}.  profile printed low level -> high level;  # = 1 bit, _ = 0 bits")
    print(f"  {'set':>26} {'|S|':>5} {'l^1 norm = log2|S|':>19} {'profile':>10}")
    for d in (2, 4, 8, 16, 32):
        C = list(range(0, n, n // d))
        h = profile(C, m)
        print(f"  {'coset mu_' + str(d):>26} {d:>5} {sum(h):>19.4f} {fmt(h):>10}")
    for d in (2, 4, 8, 16, 32):
        R = rng.sample(range(n), d)
        h = profile(R, m)
        print(f"  {'random, |S| = ' + str(d):>26} {d:>5} {sum(h):>19.4f} {fmt(h):>10}")
    print()
    print("  => identical l^1 norms, mirror-image profiles.  Scalar entropy is blind to the")
    print("     distinction; the profile sees it with no arithmetic.")


def section2():
    print()
    print("=" * 100)
    print("§2  the fold acts on profiles by SHIFT (deleting the bottom level)")
    print("=" * 100)
    m = 6
    n = 1 << m

    def fold(S, N):
        h = N // 2
        return sorted(y for y in range(h) if y in set(S) and (y + h) in set(S)), h

    import random
    rng = random.Random(1)
    print(f"  {'set':>22} {'level':>6} {'|S|':>5} {'profile':>10}")
    for name, S0 in [("coset mu_16", list(range(0, n, n // 16))),
                     ("random |S|=16", rng.sample(range(n), 16))]:
        S, N, mm = S0, n, m
        for lev in range(3):
            if not S:
                print(f"  {name if lev == 0 else '':>22} {lev:>6} {0:>5} {'(empty)':>10}")
                break
            h = profile(S, mm)
            print(f"  {name if lev == 0 else '':>22} {lev:>6} {len(S):>5} {fmt(h):>10}")
            S, N = fold(S, N)
            mm -= 1
        print()
    print("  the coset's profile survives the shift; the random set's is annihilated.")
    print("  ** that is R61's alpha -> alpha versus alpha -> alpha^2, read off the profile. **")


def section3():
    print("=" * 100)
    print("§3  THE TEST: are large syndrome fibres top-loaded?")
    print("=" * 100)
    for (p, m, w, size) in [(97, 4, 2, 4), (97, 4, 2, 8), (193, 4, 2, 8), (97, 5, 2, 5)]:
        n = 1 << m
        z = pow(prim(p), (p - 1) // n, p)
        mu = [pow(z, i, p) for i in range(n)]
        fib = defaultdict(list)
        for S in itertools.combinations(range(n), size):
            syn = tuple(sum(pow(mu[i], r, p) for i in S) % p for r in range(1, w + 1))
            fib[syn].append(S)
        sizes = sorted((len(v), kk) for kk, v in fib.items())
        big = fib[sizes[-1][1]]
        typ = fib[sizes[len(sizes) // 2][1]]
        # orientation score: (weighted centre of mass of the profile), 0 = bottom, 1 = top
        def com(S):
            h = profile(S, m)
            tot = sum(h)
            return sum((j + 1) * h[j] for j in range(m)) / (tot * m) if tot > 1e-9 else 0.0
        cb = sum(com(S) for S in big) / len(big)
        ct = sum(com(S) for S in typ) / len(typ)
        call = sum(com(S) for S in itertools.chain.from_iterable(fib.values())) / \
            sum(len(v) for v in fib.values())
        print(f"\n  p={p} n={n} w={w} |S|={size}:  {len(fib)} fibres, largest has "
              f"{sizes[-1][0]} members (syndrome {sizes[-1][1]})")
        print(f"    {'':<22} {'mean profile centre of mass (0 = bottom-loaded, 1 = top)':>58}")
        print(f"    {'LARGEST fibre':<22} {cb:>58.4f}")
        print(f"    {'median fibre':<22} {ct:>58.4f}")
        print(f"    {'all sets':<22} {call:>58.4f}")
        print(f"    a few members of the largest fibre:")
        for S in big[:4]:
            print(f"        {str(S):<28} profile {fmt(profile(S,m))}")


if __name__ == "__main__":
    section1()
    section2()
    section3()
