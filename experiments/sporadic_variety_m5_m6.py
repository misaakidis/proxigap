#!/usr/bin/env python3
"""
JOB (1)+(2): derive the sporadic-collision variety at general (m,w), specialise to
w=2, m=4,5,6,7,8, and establish its geometry (dimension, degree, absolute
irreducibility, singular locus).

Setting (matches notes/rem_extreme_value.md 13.1, the m=4 conic):
  n = 2^v, p prime, n | p-1, mu_n <= F_p^x.
  A sporadic collision at the distinguished fibre z=0 is an m-subset M of mu_n with
      p_1(M) = p_2(M) = ... = p_w(M) = 0   (equivalently e_1 = ... = e_w = 0)
  that is not a char-0 (mu_{d_0}-coset-exchange) solution.
  Normalise by the mu_n dilation action: put a_1 = 1.

Output: the explicit affine variety, its invariants, and the degeneracy locus.
"""
import itertools, sys
import sympy as sp


# ---------------------------------------------------------------- general (m,w)
def variety_general(m, w):
    """Return the ideal generators e_1..e_w of {1,x_2..x_m} in variables x_2..x_m."""
    xs = sp.symbols(f'x2:{m+1}')          # x2..xm, that's m-1 variables
    allv = (sp.Integer(1),) + xs
    gens = []
    for j in range(1, w + 1):
        gens.append(sp.expand(sum(sp.prod(c) for c in itertools.combinations(allv, j))))
    return xs, gens


# ---------------------------------------------------------------- w = 2 closed form
def Q(m):
    """Eliminate x_m via p_1=0 from {p_1=p_2=0}. Returns (vars, polynomial)."""
    xs = sp.symbols(f'x2:{m+1}')
    p1 = sp.Integer(1) + sum(xs)
    p2 = sp.Integer(1) + sum(x**2 for x in xs)
    xm = sp.solve(p1, xs[-1])[0]
    q = sp.expand(p2.subs(xs[-1], xm))
    # strip the overall factor 2
    q = sp.expand(sp.cancel(q / 2))
    return xs[:-1], sp.expand(q)


def claimed_Q(vs):
    """Q_m = sum x_i^2 + sum_{i<j} x_i x_j + sum x_i + 1  in r = m-2 variables."""
    return sp.expand(sum(v**2 for v in vs)
                     + sum(a * b for a, b in itertools.combinations(vs, 2))
                     + sum(vs) + 1)


def gram(vs, q):
    """Symmetric Gram matrix of the projective closure (homogenise by x0)."""
    x0 = sp.Symbol('x0')
    h = sp.expand(sp.Poly(q, *vs).homogenize(x0).as_expr())
    V = (x0,) + tuple(vs)
    r = len(V)
    M = sp.zeros(r, r)
    for i in range(r):
        for j in range(r):
            M[i, j] = sp.Rational(1, 2) * sp.diff(h, V[i], V[j])
    return M


def main():
    print("=" * 78)
    print("PART A.  General (m,w): the ideal is (e_1,...,e_w) of {1,x_2,...,x_m}")
    print("=" * 78)
    for (m, w) in [(4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 4)]:
        xs, gens = variety_general(m, w)
        degs = [sp.Poly(g, *xs).total_degree() for g in gens]
        print(f"  m={m} w={w}: {len(xs)} vars, {w} gens of degrees {degs} -> "
              f"expected dim = {len(xs)-w}, expected deg = {sp.factorial(w)} (= w!)")

    print()
    print("=" * 78)
    print("PART B.  w = 2: explicit elimination")
    print("=" * 78)
    for m in range(4, 9):
        vs, q = Q(m)
        ok = sp.simplify(q - claimed_Q(vs)) == 0
        M = gram(vs, q)
        r = len(vs)
        det = sp.simplify(M.det())
        rank = M.rank()
        # singular locus of the AFFINE quadric
        print(f"\n  m = {m}   (r = m-2 = {r} affine variables x_2..x_{m-1}; x_m = -(1+sum))")
        print(f"    Q_{m} = {q}")
        print(f"    matches  sum x_i^2 + sum_{{i<j}} x_i x_j + sum x_i + 1 : {ok}")
        print(f"    Gram matrix (proj., size {r+1}) = (I+J)/2 : "
              f"{M == sp.Rational(1,2)*(sp.eye(r+1)+sp.ones(r+1,r+1))}")
        print(f"    det = {det} = m/2^(m-1) : {sp.simplify(det - sp.Rational(m, 2**(m-1)))==0}")
        print(f"    rank over Q = {rank}   (=> smooth quadric, abs. irred. iff rank >= 3)")
        # irreducibility over Q and over Qbar (a quadric is abs irred iff rank>=3)
        fac = sp.factor_list(q)
        print(f"    #factors over Q = {len(fac[1])}  (1 = irreducible)")
        print(f"    dim = {r-1} = m-3,  deg = 2")

    print()
    print("=" * 78)
    print("PART C.  degeneracy: rank drops only when p | m")
    print("=" * 78)
    print("  det(Gram) = m / 2^(m-1).  Eigenvalues of I+J on r+1=m-1 dims: (m-1)+1 = m")
    print("  once, and 1 with multiplicity m-2.  So over F_p:")
    print("    p does not divide m  ->  rank = m-1 (full), smooth quadric")
    print("    p divides m          ->  rank = m-2, a CONE over a smooth quadric")
    print("  Abs. irreducible iff rank >= 3, i.e. m >= 4 (p!|m) or m >= 5 (p|m).")

    print()
    print("=" * 78)
    print("PART D.  leading form: is Q_m ever a torsion translate of a subtorus?")
    print("=" * 78)
    for m in range(4, 9):
        vs, q = Q(m)
        lead = sum(v**2 for v in vs) + sum(a*b for a, b in itertools.combinations(vs, 2))
        Ml = sp.zeros(len(vs), len(vs))
        for i in range(len(vs)):
            for j in range(len(vs)):
                Ml[i, j] = sp.Rational(1, 2)*sp.diff(sp.expand(lead), vs[i], vs[j])
        print(f"  m={m}: leading quadratic form rank = {Ml.rank()}, det = {sp.simplify(Ml.det())}"
              f"  (= (m-1)/2^(m-2))")
    print("  Q_m has 1 + r + r(r+1)/2 monomials >> 2, so it is NEVER binomial,")
    print("  hence never a torsion translate of a subtorus (Lang/Laurent):")
    print("  only finitely many torsion points on it.")


if __name__ == '__main__':
    main()
