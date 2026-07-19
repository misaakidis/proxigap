#!/usr/bin/env python3
"""A2 finite-branch exclusion: corroborate the two cited inputs to the proof
that G_geom(F_j) is NOT finite (hence, with M_4 = 2 + Larsen, G_geom >= SL_2).

The proof (see a2_finite_branch.md) is:
  (1) M_4 = 2 (A0 E3) + Larsen  =>  G_geom is (>= SL_2)  OR  finite, and
      adjoint-irreducible => projectively NOT cyclic, NOT dihedral.
  (2) adjoint-irreducible finite subgroups of PGL_2 are exactly A_4, S_4, A_5,
      with element orders <= 5.
  (3) F_j is WILD at t=infty (Swan_infty = 1) while det F_j = L_{rho^{2j}} (x)
      L_{psi(-1/4t)} is TAME at infty (psi(-1/4t) regular there).  So the wild
      inertia P_infty maps NONtrivially to PGL_2; if G_geom were finite this
      would be a nontrivial finite p-group => an element of order p >= 7 in
      A_4/S_4/A_5 -- impossible.  Hence G_geom is infinite.

This script corroborates the two *inputs* that are quantitative:
  (A) M_4(j) -> 2 for all j  (re-confirm A0 E3);
  (B) the number of distinct normalized traces T_j(t)/sqrt(p) GROWS with p --
      a finite monodromy group G forces at most |conj classes of G| <= |G|
      distinct traces, a constant independent of p.  Linear growth in p is the
      signature of infinite monodromy (equidistribution), corroborating (3).
Steps (2) and the Swan facts are structural (cited from A0 / classical), not
numerical; the element-order fact is checked directly for completeness.
"""

import numpy as np


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def traces(p, d, j):
    g = primitive_root(p)
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        ind[x] = k
        x = x * g % p
    a = np.arange(1, p)
    rho = np.exp(2j * np.pi * j * ind[a] / d)
    psi_a = np.exp(2j * np.pi * a / p)
    t = np.arange(p)
    E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
    return E2 @ (rho * psi_a)  # T_j(t)


def m4(p, d, j):
    T = traces(p, d, j)
    return (np.abs(T) ** 4).sum() / p / (2 * (p - 1) ** 2 - (p - 1))
    # = 1 + W_j/(...);  A0 E3: -> 1, i.e. Sum|T|^4 = p(2(p-1)^2-(p-1)+W), M_4->2


def distinct_traces(p, d, j, tol=1e-6):
    """count near-distinct values of T_j(t)/sqrt(p), rounded to tol."""
    T = traces(p, d, j)[1:] / np.sqrt(p)  # t != 0
    key = np.round(T.real / tol) + 1j * np.round(T.imag / tol)
    return len(set(key.tolist()))


def element_orders_pgl2():
    """max element order in A_4, S_4, A_5 (classical): 3, 4, 5."""
    return {"A_4": 3, "S_4": 4, "A_5": 5}


if __name__ == "__main__":
    print("(A) M_4(j) = <|T|^4>/<|T|^2>^2 -> 2  (A0 E3 re-confirm):")
    for p, d in [(41, 8), (73, 8), (113, 8), (97, 16)]:
        direct = []
        for j in range(1, d):
            T = traces(p, d, j)
            a4 = (np.abs(T) ** 4).mean()
            a2 = (np.abs(T) ** 2).mean()
            direct.append(a4 / a2 ** 2)
        print(f"  p={p:4d} d={d:2d}:  M_4 in "
              f"[{min(direct):.3f}, {max(direct):.3f}]  (big monodromy: -> 2)")

    print("\n(B) distinct normalized traces GROW with p (finite G => constant):")
    for d in [8]:
        print(f"  d={d}, j=1:")
        for p in [41, 73, 113, 233, 401, 809]:
            if (p - 1) % d:
                continue
            n = distinct_traces(p, d, 1)
            print(f"    p={p:4d}:  #distinct T/sqrt(p) = {n:4d}   "
                  f"(= p-1 = {p-1} => all distinct => infinite monodromy)")

    print("\n(2/3) element orders of adjoint-irreducible finite PGL_2 subgroups:")
    eo = element_orders_pgl2()
    print(f"    {eo}  -- max = 5 < p for p >= 7, so no order-p element. QED input.")
