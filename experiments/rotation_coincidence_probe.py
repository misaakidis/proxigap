#!/usr/bin/env python3
"""Verifications for `notes/rotation_coincidence_picture.md`.

Four independent checks, all exact / to machine zero:

  A. Theorem R  -- the 3-point DFT reformulation.  With w a primitive cube root of
     unity, (p1,p2) determines and is determined by (hat0, hat1*hat2), where
     hat0 = a+b+c, hat1 = a+wb+w^2c, hat2 = a+w^2b+wc.  So a collision is
     "same DC component, same NORM of the AC component".

  B. Theorem T  -- the rotation identity.  With T = the stabiliser torus and
     M_lam = F^{-1} diag(1,lam,lam^{-1}) F  (a circulant = a rotation about the
     [111] axis),
            R3(n,p)  =  sum_{lam in T} N(lam)  -  n(p-2),
            N(lam)   =  #{P in mu_n^3 : M_lam P in mu_n^3},
     the correction being the n constant triples, which the whole torus fixes.

  C. The integer analogue.  J(N) - D(N) for the same system over [1,N] grows like
     N^3 log N (Vinogradov at the critical index s = k(k+1)/2 = 3), whereas
     Exc(n,p)/n^3 is measured FLAT.  This is the "missing log n" of the corpus,
     located: it is a Z-artifact.

  D. The multiplicative differencing identity and the Cayley/rapidity coordinate:
            |S(u,v)|^2 = sum_{r in mu_n} S(u(1-r), v(1-r^2)),
            c(r) = (1+r)/(1-r),   c(rs) = (c(r)c(s)+1)/(c(r)+c(s)).

Usage:  python3 experiments/rotation_coincidence_probe.py [A|B|C|D|all]
"""

import cmath
import itertools
import math
import sys
from collections import Counter, defaultdict


# ---------------------------------------------------------------- helpers

def mu(n, p):
    """The subgroup of n-th roots of unity in F_p^*  (n a 2-power, n | p-1)."""
    for a in range(2, p):
        x = pow(a, (p - 1) // n, p)
        if pow(x, n // 2, p) != 1 and pow(x, n, p) == 1:
            return [pow(x, i, p) for i in range(n)]
    raise ValueError((n, p))


def cube_root(p):
    """A primitive cube root of unity in F_p (requires p = 1 mod 3)."""
    if p % 3 != 1:
        return None
    for a in range(2, p):
        c = pow(a, (p - 1) // 3, p)
        if c != 1:
            return c
    raise ValueError(p)


def fibres(n, p):
    """The pushforward F(e1,e2) of counting measure on mu_n^3."""
    U = mu(n, p)
    d = defaultdict(int)
    for t in itertools.product(U, repeat=3):
        d[(sum(t) % p, sum(x * x for x in t) % p)] += 1
    return d


def R3(n, p):
    return sum(v * v for v in fibres(n, p).values())


def D3(n):
    return 6 * n ** 3 - 9 * n ** 2 + 4 * n


# ---------------------------------------------------------------- A

def check_A(cases=((8, 73), (16, 337), (16, 193), (32, 1217))):
    print("A. Theorem R -- (p1,p2)  <->  (hat0, hat1*hat2)")
    for n, p in cases:
        w = cube_root(p)
        if w is None:
            print(f"   n={n:3d} p={p:5d}   p = 2 mod 3, omega lives in F_p^2 -- skipped here")
            continue
        U = mu(n, p)
        fwd, bwd, ok = {}, {}, True
        for a, b, c in itertools.product(U, repeat=3):
            k1 = ((a + b + c) % p, (a * a + b * b + c * c) % p)
            h1 = (a + w * b + w * w * c) % p
            h2 = (a + w * w * b + w * c) % p
            k2 = (k1[0], h1 * h2 % p)
            if fwd.setdefault(k1, k2) != k2:
                ok = False
            if bwd.setdefault(k2, k1) != k1:
                ok = False
        print(f"   n={n:3d} p={p:5d}   bijective on the image: {ok}   (#fibres {len(fwd)})")


# ---------------------------------------------------------------- B

def check_B(cases=((8, 73), (8, 97), (16, 337))):
    print("B. Theorem T -- R3 = sum_lam N(lam) - n(p-2)")
    for n, p in cases:
        w = cube_root(p)
        if w is None:
            continue
        U = mu(n, p)
        Us = set(U)
        inv3 = pow(3, p - 2, p)
        wi = pow(w, p - 2, p)
        w2i = pow(w * w % p, p - 2, p)
        total = 0
        for lam in range(1, p):
            li = pow(lam, p - 2, p)
            m0 = (1 + lam + li) * inv3 % p
            m1 = (1 + lam * wi + li * w) * inv3 % p
            m2 = (1 + lam * w2i + li * w * w) * inv3 % p
            for a, b, c in itertools.product(U, repeat=3):
                if (m0 * a + m1 * b + m2 * c) % p not in Us:
                    continue
                if (m2 * a + m0 * b + m1 * c) % p not in Us:
                    continue
                if (m1 * a + m2 * b + m0 * c) % p not in Us:
                    continue
                total += 1
        lhs, rhs = R3(n, p), total - n * (p - 2)
        print(f"   n={n:3d} p={p:5d}   R3={lhs:8d}   sum_lam N - n(p-2)={rhs:8d}   {'OK' if lhs == rhs else 'MISMATCH'}")


# ---------------------------------------------------------------- C

def check_C(Ns=(10, 20, 40, 60, 80, 110, 150)):
    print("C. The integer analogue:  Exc_Z(N)/N^3  ~  log N")
    print("      N          J          D        Exc    Exc/N^3   Exc/(N^3 lnN)")
    for N in Ns:
        d = defaultdict(int)
        for t in itertools.product(range(1, N + 1), repeat=3):
            d[(sum(t), sum(x * x for x in t))] += 1
        J = sum(v * v for v in d.values())
        D = 0
        for t in itertools.combinations_with_replacement(range(1, N + 1), 3):
            o = 6
            for v in Counter(t).values():
                o //= math.factorial(v)
            D += o * o
        E = J - D
        print(f"   {N:4d} {J:10d} {D:10d} {E:10d}   {E/N**3:7.4f}   {E/(N**3*math.log(N)):7.4f}")
    print("   contrast (corpus, full windows):  max Exc/n^3 = .141 .141 .281 .0396 .0282")
    print("                                     for n =        16   32   64   128    256")


# ---------------------------------------------------------------- D

def check_D(cases=((8, 73), (16, 337), (16, 257), (32, 1217))):
    print("D. Differencing identity and the Cayley/rapidity law")
    for n, p in cases:
        U = mu(n, p)

        def S(u, v):
            return sum(cmath.exp(2j * math.pi * ((u * x + v * x * x) % p) / p) for x in U)

        worst = 0.0
        for u, v in ((1, 1), (3, 5), (7, 2), (11, 29), (1, 0), (0, 1)):
            lhs = abs(S(u, v)) ** 2
            rhs = sum(S(u * (1 - r) % p, v * (1 - r * r) % p) for r in U)
            worst = max(worst, abs(lhs - rhs))
        inv = lambda z: pow(z, p - 2, p)
        c = lambda r: (1 + r) * inv((1 - r) % p) % p
        bad = 0
        for r, s in itertools.product(U, repeat=2):
            if 1 in (r, s) or r * s % p == 1 or (c(r) + c(s)) % p == 0:
                continue
            if (c(r) * c(s) + 1) * inv((c(r) + c(s)) % p) % p != c(r * s % p):
                bad += 1
        cs = {c(r) for r in U if r != 1}
        print(f"   n={n:3d} p={p:5d}   max |LHS-RHS| = {worst:.2e}   rapidity violations = {bad}"
              f"   c(mu_n\\1) negation-symmetric: {cs == {(-z) % p for z in cs}}")


# ----------------------------------------------------------------

if __name__ == "__main__":
    which = (sys.argv[1] if len(sys.argv) > 1 else "all").upper()
    for tag, fn in (("A", check_A), ("B", check_B), ("C", check_C), ("D", check_D)):
        if which in ("ALL", tag):
            fn()
            print()
