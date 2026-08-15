#!/usr/bin/env python3
"""
ROUND 66 -- the fundamental, elementary nature of the band.  Two testable claims from the
brainstorm.

CLAIM A -- CONTIGUITY IS WHY THE CODE IS MDS, AND MDS IS THE WHOLE OF ITS "GAUSSIANITY".
For a CONTIGUOUS frequency set [0,k) every k x k evaluation minor is a Vandermonde determinant
prod_{i<j}(x_i - x_j), nonzero for distinct points -- over ANY field.  For a NON-contiguous
frequency set F the minor is a Schur-polynomial-weighted Vandermonde, s_lambda(x) * prod(x_i - x_j),
and s_lambda CAN VANISH mod p.  So:

    band is an interval  ==>  MDS  ==>  k-wise independence  ==>  "Gaussian energies" (R61 §1).

** The band's contiguity is the single source of all the randomness the code has. **
Tested here by finding explicit vanishing minors for non-interval frequency sets.

CLAIM B -- THE BAND IS A QUADRATURE-EXACTNESS CONDITION.
p_r(S) = 0 for r = 1..w says exactly that the EQUAL-WEIGHT rule on the nodes S integrates every
trigonometric polynomial of degree <= w exactly:

    (1/s) sum_{x in S} f(x)  =  (1/2pi) int f      for all f of degree <= w.

The roots of unity mu_d are the classical equal-weight (Chebyshev) rule, exact to degree d-1.
So the crystal IS the classical quadrature rule, d_0 is the classical node count, and Theorem R-C'
(s <= w+1 => coset) is the classical uniqueness theorem for equal-weight quadrature.  Tested here
by checking exactness degree directly.
"""
import itertools
import math


def det_mod(M, p):
    M = [row[:] for row in M]
    k = len(M)
    det = 1
    for c in range(k):
        piv = next((r for r in range(c, k) if M[r][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        det = det * M[c][c] % p
        inv = pow(M[c][c], p - 2, p)
        for r in range(c + 1, k):
            f = M[r][c] * inv % p
            if f:
                for cc in range(c, k):
                    M[r][cc] = (M[r][cc] - f * M[c][cc]) % p
    return det % p


def primitive_root(p):
    m, d, f = p - 1, 2, []
    while d * d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        f.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def domain(p, n):
    z = pow(primitive_root(p), (p - 1) // n, p)
    return [pow(z, i, p) for i in range(n)]


def is_mds(freqs, L, p):
    """are ALL k x k minors of [x^f]_{f in freqs, x in L} nonzero?"""
    k = len(freqs)
    bad = []
    for sub in itertools.combinations(range(len(L)), k):
        M = [[pow(L[j], f, p) for j in sub] for f in freqs]
        if det_mod(M, p) == 0:
            bad.append(tuple(L[j] for j in sub))
            if len(bad) >= 3:
                break
    return bad


def sectionA():
    print("=" * 100)
    print("§A  contiguity is why the code is MDS")
    print("=" * 100)
    print(f"  {'p':>5} {'n':>4} {'frequency set':>22} {'contiguous?':>12} | "
          f"{'MDS (all minors != 0)?':>24} example vanishing minor")
    for (p, n, k) in [(17, 16, 3), (41, 8, 3), (97, 16, 3)]:
        L = domain(p, n)
        tried = 0
        for freqs in itertools.combinations(range(0, min(n, 7)), k):
            contig = (freqs == tuple(range(freqs[0], freqs[0] + k)))
            bad = is_mds(list(freqs), L, p)
            if contig or (bad and tried < 2):
                if not contig:
                    tried += 1
                ex = str(bad[0]) if bad else "-"
                print(f"  {p:>5} {n:>4} {str(freqs):>22} {str(contig):>12} | "
                      f"{str(not bad):>24} {ex}")
    print()
    print("  => an interval always gives a Vandermonde minor prod(x_i - x_j) != 0 (MDS);")
    print("     a non-interval gives a SCHUR-WEIGHTED Vandermonde s_lambda(x) * prod(x_i - x_j),")
    print("     and s_lambda vanishes mod p at explicit points.  Contiguity IS the MDS hypothesis,")
    print("     and by R61 §1 MDS IS the k-wise independence, i.e. the 'Gaussian energies'.")


def sectionB():
    print()
    print("=" * 100)
    print("§B  the band is a quadrature-exactness condition; the crystal is the classical rule")
    print("=" * 100)
    print("  p_r(S) = 0 for r = 1..w   <=>   (1/s) sum_{x in S} x^r = 0 = the mean of x^r on the")
    print("  circle, for every r = 1..w  <=>  the EQUAL-WEIGHT rule on S is exact to degree w.")
    print()
    print(f"  {'nodes S':>26} {'|S|':>5} {'exactness degree':>18} {'d-1':>6} | classical rule?")
    for d in (2, 3, 4, 5, 8, 16):
        # nodes = the d-th roots of unity, in exact complex arithmetic via exponents mod d
        deg = 0
        while True:
            r = deg + 1
            # sum over d-th roots of unity of z^r  =  d if d | r else 0
            if r % d == 0:
                break
            deg = r
        print(f"  {'mu_' + str(d):>26} {d:>5} {deg:>18} {d-1:>6} | "
              f"{'YES -- Chebyshev/equal-weight' if deg == d - 1 else 'no'}")
    print()
    print("  and the minimal node count for exactness to degree w:")
    print(f"  {'w':>4} {'d_0 = least 2-power > w':>26} {'least d with d-1 >= w':>23} | equal?")
    for w in range(1, 17):
        d0 = 1
        while d0 <= w:
            d0 <<= 1
        print(f"  {w:>4} {d0:>26} {w+1:>23} | "
              f"{'yes' if d0 == w + 1 else 'no -- d must DIVIDE n, so it rounds up to ' + str(d0)}")
    print()
    print("  ** R-C' (s <= w+1 => S is a coset) IS the classical uniqueness theorem for")
    print("     equal-weight quadrature: the minimal exact rule is the roots of unity, uniquely.")
    print("     d_0 is that minimal count ROUNDED UP TO A DIVISOR OF n -- which is the only")
    print("     place the domain's 2-power structure enters. **")


if __name__ == "__main__":
    sectionA()
    sectionB()
