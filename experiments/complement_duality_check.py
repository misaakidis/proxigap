#!/usr/bin/env python3
"""
Coordinator item (b): is the complement duality m <-> n-m an INVOLUTION on Lambda_max,
or does it relate different quantities?

CLAIM [THM].  Let w < n.  For M subset mu_n write sigma_M(X) = prod_{x in M}(X-x), and
let e(M) = (e_1,...,e_w) be its first w elementary symmetric functions.  Then
complementation M -> M^c := mu_n \ M is a bijection

    { |M| = m, e(M) = z }  ->  { |M'| = n-m, e(M') = phi(z) }

where phi : F_p^w -> F_p^w is the polynomial map determined by
    sigma_M(X) * sigma_{M^c}(X) = X^n - 1,
which is TRIANGULAR with unit diagonal, hence a BIJECTION of F_p^w.  Consequently

    Lambda_max(n, m, w) = Lambda_max(n, n-m, w)          EXACTLY.

At the distinguished fibre the statement is even simpler: p_j(mu_n) = 0 for 1 <= j < n,
so p_j(M^c) = -p_j(M), and z = 0 is a FIXED point of phi.  Hence

    N_sp(n, m) = N_sp(n, n-m)     and    G(0)_m = G(0)_{n-m}.

This script verifies all of it by brute force.
"""
import itertools
from math import comb
from collections import defaultdict
from sympy import isprime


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


def esym(vals, w, p):
    """First w elementary symmetric functions of vals, mod p."""
    e = [1] + [0] * w
    for v in vals:
        for j in range(min(w, len(e) - 1), 0, -1):
            e[j] = (e[j] + v * e[j - 1]) % p
    return tuple(e[1:w + 1])


def phi_map(z, n, m, p):
    """Given e(M) = z (length w), compute e(M^c) via sigma_M * sigma_{M^c} = X^n - 1."""
    w = len(z)
    # sigma_M coefficients (descending, monic): c_k = (-1)^k e_k
    # sigma_{M^c}: d_k = (-1)^k f_k.  Product coefficient of X^{n-t} = 0 for 1<=t<=w.
    # sum_{k=0}^{t} c_k d_{t-k} = 0  =>  d_t = -sum_{k=1}^{t} c_k d_{t-k}
    c = [1] + [((-1) ** k) * z[k - 1] % p for k in range(1, w + 1)]
    d = [1] + [0] * w
    for t in range(1, w + 1):
        s = 0
        for k in range(1, t + 1):
            s += c[k] * d[t - k]
        d[t] = (-s) % p
    return tuple(((-1) ** k) * d[k] % p for k in range(1, w + 1))


def fibres(n, p, m, w):
    S = mun(n, p)
    D = defaultdict(int)
    for M in itertools.combinations(S, m):
        D[esym(M, w, p)] += 1
    return D


def main():
    print("=" * 92)
    print("COMPLEMENT DUALITY  M -> mu_n \\ M   :  is it an involution on Lambda_max?")
    print("=" * 92)
    print(f"{'n':>4} {'p':>6} {'w':>3} {'m':>3} {'n-m':>4} | {'Lmax(m)':>8} {'Lmax(n-m)':>10} "
          f"{'equal':>6} | {'G(0)_m':>7} {'G(0)_{n-m}':>11} {'equal':>6} | {'phi bijective':>13}")
    allok = True
    for n, p in [(8, 73), (8, 89), (16, 97), (16, 193), (16, 241)]:
        for w in (2, 3):
            # verify phi is a bijection of F_p^w for small p only
            bij = None
            if p ** w <= 400000:
                seen = set()
                for z in itertools.product(range(p), repeat=w):
                    seen.add(phi_map(z, n, 0, p))
                bij = (len(seen) == p ** w)
            for m in range(w + 1, n // 2 + 1):
                Dm = fibres(n, p, m, w)
                Dc = fibres(n, p, n - m, w)
                Lm = max(Dm.values()) if Dm else 0
                Lc = max(Dc.values()) if Dc else 0
                z0 = tuple([0] * w)
                g0m, g0c = Dm.get(z0, 0), Dc.get(z0, 0)
                # stronger: check the fibrewise correspondence
                fibok = all(Dc.get(phi_map(z, n, m, p), 0) == v for z, v in Dm.items())
                ok = (Lm == Lc) and (g0m == g0c) and fibok
                allok &= ok
                print(f"{n:>4} {p:>6} {w:>3} {m:>3} {n-m:>4} | {Lm:>8} {Lc:>10} "
                      f"{str(Lm==Lc):>6} | {g0m:>7} {g0c:>11} {str(g0m==g0c):>6} | "
                      f"{str(bij):>13}   fibrewise={fibok}")
        print()
    print(f"ALL CHECKS PASS: {allok}")
    print()
    print("Consequences:")
    print("  * complementation IS an exact involution on Lambda_max (m <-> n-m), so")
    print("    m = n/2 is its unique fixed point -- the self-dual point.  The MEASURED")
    print("    peak of N_sp at m ~ n/2 therefore sits exactly at the self-dual point.")
    print("  * z = 0 is a FIXED point of phi (since p_j(mu_n) = 0 for 1 <= j < n), so the")
    print("    distinguished fibre maps to itself and N_sp(n,m) = N_sp(n,n-m) exactly.")
    print("  * BUT the two varieties live in DIFFERENT ambient dimensions (m-1 vs n-m-1),")
    print("    so the duality is NOT a morphism of varieties -- it is an equality of grid")
    print("    point counts across dimensions.  For the point count one should always work")
    print("    at min(m, n-m); the worst case is exactly m = n/2.")


if __name__ == '__main__':
    main()
