#!/usr/bin/env python3
"""
General (m,w): the sporadic variety is

    V_{m,w} = { x = (x_2..x_m) in A^{m-1} : e_j(1,x) = 0, j = 1..w }
            = pi^{-1}(L),   pi = roots -> coefficients (finite flat, degree (m-1)!),
            L = { e_1 = -1, e_2 = +1, ..., e_w = (-1)^w }  affine linear, codim w.

CLAIMS to test:
  (i)   dim V = m-1-w                                    (complete intersection)
  (ii)  deg V = w!                                       (Bezout, degrees 1,2,...,w)
  (iii) V absolutely irreducible

TESTS:
  (ii)  slice with a random affine linear space of dimension w (complementary) over a
        big prime and count F_p-points of the 0-dim intersection over F_pbar via
        resultants -- cheaper proxy: count over several F_p and check it stabilises at w!.
        We instead count deg directly with sympy Groebner (Hilbert series) for small cases.
  (i)/(iii) Lang-Weil: #V(F_p) = p^d + O(p^{d-1/2}) iff absolutely irreducible.
        If V had c absolutely irreducible components each defined over F_p, the count
        would be ~ c p^d.  Count exactly by brute force over small p and fit.
"""
import itertools, sys
from math import factorial
import sympy as sp
from sympy import GF, isprime


def gens(m, w):
    xs = sp.symbols(f'x2:{m+1}')
    allv = (sp.Integer(1),) + xs
    return xs, [sp.expand(sum(sp.prod(c) for c in itertools.combinations(allv, j)))
                for j in range(1, w + 1)]


def dim_deg_via_groebner(m, w):
    """Dimension and degree from the Hilbert series of the homogenised ideal."""
    xs, gs = gens(m, w)
    x0 = sp.Symbol('x0')
    hs = [sp.Poly(g, *xs).homogenize(x0).as_expr() for g in gs]
    V = (x0,) + xs
    G = sp.groebner(hs, *V, order='grevlex')
    lead = [sp.Poly(f, *V).LM(order='grevlex') for f in G.exprs]
    lead = [tuple(sp.Poly(f, *V).monoms(order='grevlex')[0]) for f in G.exprs]
    # Hilbert function of the monomial quotient, computed by direct enumeration
    N = len(V)
    def in_ideal(mon):
        return any(all(mon[i] >= l[i] for i in range(N)) for l in lead)
    d_expect = m - 1 - w
    HF = []
    for deg in range(0, 12):
        c = 0
        for mon in itertools.combinations_with_replacement(range(N), deg):
            e = [0] * N
            for i in mon: e[i] += 1
            if not in_ideal(tuple(e)): c += 1
        HF.append(c)
    return HF, d_expect


def count_points_Fp(m, w, p):
    """Brute-force #V(F_p) for V in A^{m-1}."""
    xs, gs = gens(m, w)
    fs = [sp.lambdify(xs, g, 'math') for g in gs]
    tot = 0
    for x in itertools.product(range(p), repeat=m - 1):
        if all(f(*x) % p == 0 for f in fs):
            tot += 1
    return tot


def main():
    print("=" * 90)
    print("(i)+(ii)  Hilbert function of the projective closure  (dim from growth, deg from")
    print("          leading coefficient of the Hilbert polynomial)")
    print("=" * 90)
    for (m, w) in [(4, 2), (5, 2), (6, 2), (5, 3), (6, 3), (7, 3), (6, 4), (7, 4)]:
        HF, d = dim_deg_via_groebner(m, w)
        # for a projective variety of dim d (affine dim d, projective dim d) the Hilbert
        # polynomial of the CONE has degree d+1 ... use finite differences
        diffs = HF[:]
        for _ in range(d):
            diffs = [diffs[i+1] - diffs[i] for i in range(len(diffs)-1)]
        tail = diffs[-4:]
        print(f"  m={m} w={w}: expected dim={d}, deg=w!={factorial(w)} | "
              f"HF={HF[:8]} | {d}-th difference tail={tail}"
              f"  -> deg reads {tail[-1]}")

    print()
    print("=" * 90)
    print("(iii) Lang-Weil: #V(F_p) / p^d  ->  1 iff absolutely irreducible (and reduced)")
    print("=" * 90)
    print(f"{'m':>3} {'w':>3} {'d':>3} | " + " ".join(f"{'p='+str(p):>12}" for p in (11, 13, 17, 19, 23)))
    for (m, w) in [(4, 2), (5, 2), (6, 2), (5, 3), (6, 3), (6, 4), (7, 4)]:
        d = m - 1 - w
        if m - 1 > 5:
            continue
        row = []
        for p in (11, 13, 17, 19, 23):
            c = count_points_Fp(m, w, p)
            row.append(f"{c}/{p**d}={c/p**d:.3f}")
        print(f"{m:>3} {w:>3} {d:>3} | " + " ".join(f"{r:>12}" for r in row))


if __name__ == '__main__':
    main()
