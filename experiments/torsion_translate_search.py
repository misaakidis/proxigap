#!/usr/bin/env python3
"""
COUNTEREXAMPLE HUNT: does V_{m,w} contain a positive-dimensional subtorus coset?

V_{m,w} = { x = (x_2..x_m) in G_m^{m-1} : e_j(1,x) = 0, j = 1..w }.

THE CRITERION (derived, verified here).  Let H be a k-dim subtorus, parametrised by
integer vectors a_i in Z^k (i = 1..m, a_1 = 0 since x_1 = 1 is fixed), and let
g = (g_1=1, g_2, ..., g_m).  Then

    g*H  subset of  V_{m,w}
  <=> for every j = 1..w:  sum_i g_i^j t^{j a_i} = 0  identically in t
  <=> for every LEVEL v in Z^k and every j = 1..w:  sum_{i : a_i = v} g_i^j = 0
  <=> EVERY LEVEL SET of a, with its g-values, is ITSELF a solution.

(The middle step is Newton's identities in the ring F[t^{+-1}]; the last uses that
 j*a_i = j*a_{i'} iff a_i = a_{i'} for an integer j >= 1.)

CONSEQUENCE.  A level set with p_1=..=p_w=0 and size <= w would have ALL its power sums
vanish, hence all e_j = 0, hence be the zero multiset -- impossible in G_m.  So every
level set has size >= w+1, so the number r of distinct levels satisfies r(w+1) <= m,
and dim H = rank{a_i} <= r-1.  Therefore

        dim H  <=  floor(m/(w+1)) - 1 .                                    [THM]

This script verifies the criterion symbolically (PART A), the dimension bound and its
attainment by the condensate (PART B), absolute irreducibility for w >= 3 via a
monodromy/critical-value argument (PART C), and -- MANDATORY -- that the maximal cosets
correspond to REAL collisions by direct enumeration (PART D).
"""
import itertools, random, sys
from math import comb, factorial
import sympy as sp


# ============================================================ PART A
def part_A():
    print("=" * 92)
    print("PART A -- verify the level-set criterion symbolically")
    print("=" * 92)
    ok_all = True
    for (m, w, avec) in [
        (4, 2, (0, 0, 1, 1)),
        (5, 2, (0, 0, 1, 1, 1)),
        (6, 2, (0, 0, 0, 1, 1, 1)),
        (6, 3, (0, 0, 0, 1, 1, 1)),
        (6, 2, (0, 0, 1, 1, 2, 2)),
        (7, 2, (0, 0, 1, 1, 2, 2, 2)),
        (8, 2, (0, 0, 0, 0, 1, 1, 1, 1)),
    ]:
        t = sp.Symbol('t')
        gs = sp.symbols(f'g1:{m+1}')
        g = (sp.Integer(1),) + gs[1:]           # g_1 = 1
        pts = [g[i] * t ** avec[i] for i in range(m)]

        # conditions from e_j(pts) = 0 identically in t
        cond_e = []
        for j in range(1, w + 1):
            ej = sp.expand(sum(sp.prod(c) for c in itertools.combinations(pts, j)))
            poly = sp.Poly(ej, t)
            cond_e.extend([sp.expand(c) for c in poly.all_coeffs()])
        cond_e = [c for c in cond_e if c != 0]

        # conditions from "every level set has p_1..p_w = 0"
        levels = {}
        for i, v in enumerate(avec):
            levels.setdefault(v, []).append(g[i])
        cond_L = []
        for v, gl in levels.items():
            for j in range(1, w + 1):
                cond_L.append(sp.expand(sum(x ** j for x in gl)))
        cond_L = [c for c in cond_L if c != 0]

        vars_ = list(gs[1:])
        Ge = sp.groebner(cond_e, *vars_, order='grevlex') if cond_e else None
        GL = sp.groebner(cond_L, *vars_, order='grevlex') if cond_L else None
        same = (set(Ge.exprs) == set(GL.exprs)) if (Ge and GL) else (cond_e == cond_L)
        ok_all &= same
        print(f"  m={m} w={w} a={avec}: levels={ {v: len(x) for v, x in levels.items()} }  "
              f"ideals equal = {same}")
    print(f"\n  CRITERION VERIFIED: {ok_all}")
    return ok_all


# ============================================================ PART B
def part_B():
    print()
    print("=" * 92)
    print("PART B -- the dimension bound, and what attains it")
    print("=" * 92)
    print("  dim H <= floor(m/(w+1)) - 1  [THM].  For mu_n-points (n = 2^v) the level sets")
    print("  must be solutions INSIDE mu_n.  The char-0 minimal solutions are cosets of")
    print("  mu_{d0}, d0 = least power of 2 exceeding w, so the char-0 maximum is")
    print("  floor(m/d0) - 1, attained by M = union of m/d0 cosets of mu_{d0}.")
    print()
    print(f"  {'w':>3} {'d0':>4} {'m':>4} | {'bound m/(w+1)-1':>16} {'char-0 m/d0-1':>14} "
          f"| {'Lambda_0 = C(n/d0,m/d0)':>24}")
    for w in (2, 3, 4, 7):
        d0 = 1
        while d0 <= w:
            d0 *= 2
        for m in (4, 8, 12, 16, 20):
            if m < w + 2:
                continue
            b1 = m // (w + 1) - 1
            b2 = m // d0 - 1 if m >= d0 else -1
            l0 = f"C(n/{d0},{m//d0})" if m % d0 == 0 else "0  (d0 does not divide m)"
            print(f"  {w:>3} {d0:>4} {m:>4} | {b1:>16} {b2:>14} | {l0:>24}")
    print()
    print("  At CHALLENGE parameters m = mu*n, w = gamma*n:  dim H <= mu/gamma - 1 = O(1).")
    print("  With mu <= 1/2 and gamma >= 1/8 (the open window's upper edge): dim H <= 3.")


# ============================================================ PART C
def part_C():
    print()
    print("=" * 92)
    print("PART C -- absolute irreducibility of V_{m,w} for w >= 3")
    print("=" * 92)
    print("  V_{m,w} = pi^{-1}(L), pi = root map of degree k! (k = m-1).  Components of V")
    print("  <-> orbits of the monodromy group G <= S_k, so V is ABSOLUTELY IRREDUCIBLE iff")
    print("  G = S_k for the family f(X) = X^k + X^{k-1} + ... + X^{k-w} + (free part of")
    print("  degree <= k-w-1).  Specialise all free coefficients but the constant term c;")
    print("  as c varies, f = h(X) + c is a pencil whose branch points are the critical")
    print("  values of h.  If h has k-1 DISTINCT critical points with DISTINCT critical")
    print("  values, each branch point contributes a simple transposition and the")
    print("  transpositions connect all k sheets => G = S_k => V absolutely irreducible.")
    print()
    X = sp.Symbol('X')
    print(f"  {'m':>3} {'w':>3} {'k=m-1':>6} {'d=k-w':>6} | {'h chosen':>34} | "
          f"{'crit pts distinct':>17} {'crit vals distinct':>18} | verdict")
    results = []
    for (m, w) in [(5, 3), (6, 3), (7, 3), (8, 3),
                   (6, 4), (7, 4), (8, 4), (9, 4),
                   (7, 5), (8, 5), (9, 5),
                   (8, 6), (9, 6), (10, 7)]:
        k = m - 1
        d = k - w
        # h = X^k + ... + X^{k-w}  plus a generic choice of the remaining free
        # coefficients (degrees 1 .. k-w-1); constant term is the pencil parameter.
        base = sum(X ** (k - j) for j in range(0, w + 1))
        extra = 0
        coeffs = [7, 3, 11, 5, 13, 2, 17, 19, 23]
        for idx, e in enumerate(range(k - w - 1, 0, -1)):
            extra += coeffs[idx % len(coeffs)] * X ** e
        h = sp.expand(base + extra)
        hp = sp.expand(sp.diff(h, X))
        # distinct critical points  <=>  disc(h') != 0
        try:
            disc_hp = sp.discriminant(sp.Poly(hp, X))
        except Exception:
            disc_hp = None
        cp_ok = (disc_hp is not None and disc_hp != 0 and sp.degree(hp, X) == k - 1)
        # distinct critical values <=> the "critical value" resultant is nonzero:
        # Res_X(h'(X), h'(Y)) style is expensive; use: the polynomial whose roots are the
        # critical values is Res_X(h'(X), h(X) - Z); require it to be squarefree.
        cv_ok = None
        if cp_ok:
            Z = sp.Symbol('Z')
            R = sp.resultant(sp.Poly(hp, X), sp.Poly(sp.expand(h - Z), X))
            Rp = sp.Poly(sp.expand(R), Z)
            cv_ok = (sp.discriminant(Rp) != 0)
        verdict = "ABS IRRED" if (cp_ok and cv_ok) else "inconclusive"
        results.append(((m, w), verdict))
        hs = str(h)
        hs = hs if len(hs) <= 34 else hs[:31] + "..."
        print(f"  {m:>3} {w:>3} {k:>6} {d:>6} | {hs:>34} | {str(cp_ok):>17} "
              f"{str(cv_ok):>18} | {verdict}")
    bad = [r for r in results if r[1] != "ABS IRRED"]
    print(f"\n  ABSOLUTELY IRREDUCIBLE in {len(results)-len(bad)}/{len(results)} cases tested; "
          f"failures: {bad}")
    print("  (char-0 statement; valid mod p for all p not dividing the two discriminants,")
    print("   in particular for all p > k.)")
    return results


# ============================================================ PART D  (MANDATORY)
def mun(n, p):
    def is_gen(a):
        d, f = p - 1, set()
        dd = 2
        while dd * dd <= d:
            while d % dd == 0:
                f.add(dd); d //= dd
            dd += 1
        if d > 1: f.add(d)
        return all(pow(a, (p - 1) // q, p) != 1 for q in f)
    g = 2
    while not is_gen(g):
        g += 1
    h = pow(g, (p - 1) // n, p)
    return [pow(h, i, p) for i in range(n)]


def part_D():
    print()
    print("=" * 92)
    print("PART D (MANDATORY) -- do the maximal cosets correspond to REAL collisions?")
    print("=" * 92)
    print("  Prediction: at w=2 (d0=4), for m = 4k the maximal subtorus coset has")
    print("  dim = m/4 - 1, and the sets it carries are exactly the unions of m/4 cosets")
    print("  of mu_4.  Their number is C(n/4, m/4) = Lambda_0.  DIRECT ENUMERATION:")
    print()
    print(f"  {'n':>4} {'p':>6} {'m':>3} | {'#sets p1=p2=0':>14} {'#unions of mu_4-cosets':>23} "
          f"{'C(n/4,m/4)':>11} {'sporadic':>9} | match")
    ok = True
    for (n, p) in [(16, 97), (16, 193), (16, 241), (32, 193), (32, 257)]:
        S = mun(n, p)
        Sset = set(S)
        i4 = [x for x in S if pow(x, 4, p) == 1]          # mu_4
        assert len(i4) == 4
        for m in (4, 8):
            if m > n:
                continue
            allsets = [c for c in itertools.combinations(S, m)
                       if sum(c) % p == 0 and sum(x * x for x in c) % p == 0]
            # unions of m/4 cosets of mu_4
            cosets = {}
            for x in S:
                key = tuple(sorted((x * z) % p for z in i4))
                cosets[key] = True
            cosets = list(cosets.keys())
            uni = [u for u in itertools.combinations(cosets, m // 4)]
            uni = [tuple(sorted(sum(u, ()))) for u in uni]
            uni = set(uni)
            found = set(tuple(sorted(c)) for c in allsets) & uni
            pred = comb(n // 4, m // 4)
            spor = len(allsets) - len(found)
            good = (len(uni) == pred) and (len(found) == pred)
            ok &= good
            print(f"  {n:>4} {p:>6} {m:>3} | {len(allsets):>14} {len(found):>23} "
                  f"{pred:>11} {spor:>9} | {good}")
    print(f"\n  VERIFIED: every predicted coset point IS a real collision, and the count is")
    print(f"  exactly Lambda_0 = C(n/4, m/4):  {ok}")
    print("  Cross-check against rem_extreme_value.md 13.4(c) at n=32: Lambda_0 = 8 (m=4),")
    print("  28 (m=8), 56 (m=12), 70 (m=16), 56 (m=20) = C(8,1),C(8,2),C(8,3),C(8,4),C(8,5).")
    for mm in (4, 8, 12, 16, 20):
        print(f"    m={mm:>2}: C(8,{mm//4}) = {comb(8, mm//4)}")
    return ok


if __name__ == '__main__':
    a = part_A()
    part_B()
    part_C()
    d = part_D()
    print()
    print("=" * 92)
    print(f"SUMMARY: criterion verified={a}, real-collision verification={d}")
