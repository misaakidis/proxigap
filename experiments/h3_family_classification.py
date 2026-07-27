#!/usr/bin/env python3
"""Do the h >= 3 syndromes sit in the RESIDUE or in the relation families?

The prediction (notes/hmax_is_O1_what_is_provable.md Sec. 5): collisions are inflated above Poisson
at k = 2 but DEFLATED at k = 3, and the proposed mechanism is that the relation families pair
exactly TWO multisets over a syndrome and never three.  If that is right, the h >= 3 syndromes that
do occur should be RESIDUE -- not carrying any family relation.

For a collision pair (A, B) we use Theorem O's parametrisation: write A = P u {alpha},
B = Q u {beta} with P = {x,y}, Q = {z,w}; there are 9 choices.  A pair is "in family F" if SOME
choice realises F.

  product / swap    xy = zw                (equivalently lambda = 0)
  ratio             xw = yz  or  xz = yw
  signed ratio      xw = -yz or  xz = -yw
  negation          -a in B for some a in A          (choice-independent)
  quadrature        u^2 + v^2 = 0 for two elements u,v of A (or of B)   (choice-independent)

Also reports the two SYNDROME conditions e1 in mu_n and p2 = e1^2 - 2 e2 in mu_{n/2}.

Usage:
  python3 h3_family_classification.py witness          # the banked n=1024 witness
  python3 h3_family_classification.py harvest <n> ...  # full windows: find h>=3, classify
"""
import sys
from collections import defaultdict

import numpy as np

from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu
from rotation_normalized_h3 import scan


def multisets_over(U, Uset, p, e1, e2):
    """All multisets {x,y,z} in mu_n with the given (e1,e2)."""
    out = set()
    for x in U:
        s = (e1 - x) % p                      # y + z
        q = (e2 - x * s) % p                  # y z
        d = (s * s - 4 * q) % p
        r = pow(d, (p - 1) // 4, p) if p % 4 == 1 else None
        # sqrt of d mod p (p = 1 mod 4 always here): Tonelli-Shanks, small helper
        r = sqrt_mod(d, p)
        if r is None:
            continue
        inv2 = (p + 1) // 2
        y = (s + r) * inv2 % p
        z = (s - r) * inv2 % p
        if y in Uset and z in Uset:
            out.add(tuple(sorted((x, y, z))))
    return sorted(out)


def sqrt_mod(a, p):
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * c % p, r * b % p
    return r


def has_quadrature(M, p):
    """PER-MULTISET property: some 2-subset {u,v} of M has u^2 + v^2 = 0 (v = +-i u).
    NB this is a property of ONE multiset, not a relation between two -- so a single
    quadrature multiset over a syndrome flags EVERY pair it belongs to.  Reported separately."""
    return any((M[i] ** 2 + M[j] ** 2) % p == 0 for i in range(3) for j in range(i + 1, 3))


def classify_pair(A, B, p, Uset, i_ord4):
    """Genuine PAIR relations only (quadrature handled per-multiset).  Returns a set of names."""
    fam = set()
    if any((-a) % p in set(B) for a in A):
        fam.add("negation")
    # choice-dependent: 9 ways to single out alpha in A, beta in B
    for ia in range(3):
        P = [A[k] for k in range(3) if k != ia]
        for ib in range(3):
            Q = [B[k] for k in range(3) if k != ib]
            x, y = P
            z, w = Q
            if x * y % p == z * w % p:
                fam.add("product")
            if x * w % p == y * z % p or x * z % p == y * w % p:
                fam.add("ratio")
            if (x * w + y * z) % p == 0 or (x * z + y * w) % p == 0:
                fam.add("signed_ratio")
    return fam


def report(n, p, e1, e2, U, Uset, i_ord4):
    Ms = multisets_over(U, Uset, p, e1, e2)
    h = len(Ms)
    half = {pow(u, 2, p) for u in U}                       # mu_{n/2}
    p2 = (e1 * e1 - 2 * e2) % p
    quad = [has_quadrature(M, p) for M in Ms]
    lines = []
    allfam = set()
    npairs = 0
    nres = 0
    for i in range(h):
        for j in range(i + 1, h):
            f = classify_pair(Ms[i], Ms[j], p, Uset, i_ord4)
            allfam |= f
            npairs += 1
            if not f:
                nres += 1
            lines.append(f"      pair ({i},{j}): " + (", ".join(sorted(f)) if f else "RESIDUE"))
    print(f"  n={n} p={p} z=({e1},{e2})  h={h}   e1 in mu_n: {e1 in Uset}   "
          f"p2 in mu_(n/2): {p2 in half}   quadrature multisets: {sum(quad)}/{h}")
    for i, m in enumerate(Ms):
        print(f"      A{i} = {m}" + ("   [quadrature]" if quad[i] else ""))
    for L in lines:
        print(L)
    print(f"      -> {nres}/{npairs} pairs are RESIDUE; union of families = "
          f"{sorted(allfam) if allfam else '{} (fully residue)'}")
    return h, npairs, nres, allfam


def setup(n, p):
    U = [int(x) for x in mu(n, p)]
    return U, set(U)


def witness():
    n, p = 1024, 1492993
    e1, e2 = 1, 170161
    U, Uset = setup(n, p)
    print(f"banked witness (HMAX_3_AT_N_1024_REFUTED.md): n={n}, p={p}, z=({e1},{e2})")
    report(n, p, e1, e2, U, Uset, None)


def harvest(ns):
    tot_pairs = tot_res = tot_syn = 0
    fully_res = 0
    for n in ns:
        W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
        for p in W:
            _, _, _, h3, cand = scan(n, p)
            if not cand:
                continue
            U, Uset = setup(n, p)
            for (e1, e2, hh) in cand:
                h, np_, nr, fam = report(n, p, e1, e2, U, Uset, None)
                tot_syn += 1
                tot_pairs += np_
                tot_res += nr
                if not fam:
                    fully_res += 1
            sys.stdout.flush()
    print(f"\nTOTAL  h>=3 syndromes {tot_syn}   pairs {tot_pairs}   RESIDUE pairs {tot_res}"
          f"   fully-residue syndromes {fully_res}")


if __name__ == "__main__":
    if sys.argv[1] == "witness":
        witness()
    else:
        harvest([int(a) for a in sys.argv[2:]])
