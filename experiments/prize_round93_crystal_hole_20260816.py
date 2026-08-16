#!/usr/bin/env python3
"""ROUND 93 -- the crystal-hole bridge.

THE UNIFICATION.  KKH's line is u0 = u/V, u1 = 1/V with V(x) = x^m - z^m.  Since V
is nowhere zero on mu_n (for z not in mu_n), multiplying by V is a HAMMING ISOMETRY,
and it sends the line to

    V*(u0 + lambda u1) = u + lambda * 1

-- a line in the direction of the ALL-ONES vector, tested against the code V*C.
That is exactly R86's transposition (Cor 86.3: codewords of C/f2 within delta of a
line, with f2 = u1 = 1/V so C/f2 = V*C).  **The deep-hole construction and the
transposition are the same object.**

THE BRIDGE TO TEST.  V(x) = x^m - z^m depends only on x^m, so V is CONSTANT ON
mu_m-COSETS -- a crystal function.  If that forces every large agreement set to be
mu_m-closed, then the configuration has resolution s = n/m in R83's sense, R83's
ceiling applies, and the corpus's single-pole collapse lemma (m = 1, proved)
extends to every crystal hole -- which is the open "engineered combinations" case.

Tested here by exhaustive enumeration: for each lambda and each codeword c, the
agreement set {x : u(x) + lambda = V(x) c(x)}, its size, and whether it is
mu_m-closed.  Run with a CRYSTAL centre u (a polynomial in x^m, as KKH's is) and
with a generic centre, to separate the two hypotheses.
"""
import itertools
from math import comb


def roots_of_unity(p, n):
    g = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    return [pow(w, i, p) for i in range(n)]


def is_closed(S, n, m):
    """is S a union of mu_m-cosets?  index i ~ i + n/m."""
    step = n // m
    ss = set(S)
    return all(((i + step) % n) in ss for i in ss)


def run(p, n, k, m, centre, label, thresh):
    L = roots_of_unity(p, n)
    step = n // m
    # z outside mu_n so that V = x^m - z^m is nowhere zero on mu_n
    mun = set(L)
    z = next(t for t in range(2, p) if t not in mun and pow(t, m, p) not in
             {pow(x, m, p) for x in L})
    V = [(pow(x, m, p) - pow(z, m, p)) % p for x in L]
    assert all(v for v in V), "V vanishes on mu_n"
    u = [centre(x) % p for x in L]

    bad = {}
    for lam in range(p):
        best, bestS = -1, None
        for co in itertools.product(range(p), repeat=k):
            c = [sum(co[j] * pow(x, j, p) for j in range(k)) % p for x in L]
            S = [i for i in range(n) if (u[i] + lam) % p == V[i] * c[i] % p]
            if len(S) > best:
                best, bestS = len(S), S
        if best >= thresh:
            bad[lam] = bestS
    closed = sum(1 for S in bad.values() if is_closed(S, n, m))
    print(f"  {label:>22} m={m} thresh={thresh}: {len(bad):>3} bad lambda, "
          f"{closed:>3} with mu_{m}-closed maximal agreement "
          f"({'ALL CLOSED' if closed == len(bad) and bad else 'not all' if bad else 'none bad'})")
    for lam, S in list(bad.items())[:3]:
        print(f"      lambda={lam:>3} |S|={len(S)} S={S} closed={is_closed(S,n,m)}")
    return len(bad), closed


def main():
    print("=" * 96)
    print("ROUND 93 -- the crystal-hole bridge: are large agreement sets "
          "mu_m-closed?")
    print("=" * 96)
    p, n, k = 17, 8, 2
    print(f"\n  p={p} n={n} k={k} (rho={k/n}), |C|={p**k:,}")
    for m in (2, 4):
        for thresh in (n // 2, n // 2 + 1):
            run(p, n, k, m, lambda x: pow(x, 2 * m, p),
                f"crystal u=x^{2*m}", thresh)
            run(p, n, k, m, lambda x: (pow(x, 3, p) + 5 * pow(x, 1, p)),
                "generic u", thresh)
            print()


if __name__ == "__main__":
    main()
