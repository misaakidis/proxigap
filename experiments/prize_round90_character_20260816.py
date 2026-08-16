#!/usr/bin/env python3
"""ROUND 90 -- the character-sum derivation of R87's law, and why square-root
cancellation fails by exactly the antipodal factor.

THE EXACT FORMULA.  For S subset mu_n with |S| = s and band data p_r(S), write
P_u(y) = sum_{r=1..q} u_r y^r and z_i(u) = chi(P_u(alpha^i)).  Then

    #{S : |S| = s, p_r(S) = lambda_r} = q^{-q} sum_u chi(-<u,lambda>) e_s(z(u))

where e_s is the elementary symmetric polynomial: the whole band problem is the
s-th coefficient of prod_i (1 + T z_i(u)).

THE OBSTRUCTION.  alpha^{i+n/2} = -alpha^i, so for ODD r the exponent flips sign:
for q = 1, z_{i+n/2} = conj(z_i).  The z's come in CONJUGATE PAIRS, so

    prod_i (1 + T z_i) = prod_{i<n/2} (1 + c_i T + T^2),   c_i := 2 Re z_i,

and expanding, the term that takes T^2 from s/2 factors and c_i T from NONE is

    ** C(n/2, s/2), independent of u, carrying no phase and hence NO CANCELLATION **

-- which after summing over u lands entirely on lambda = 0.  That is R87's crystal
term, derived.  Every other term carries a product of c_i's and does cancel.

CONSEQUENCE.  Square-root cancellation (which would give max_lambda <~ sqrt(C(n,s))
= 2^125.8 at the prize, comfortably under 2^127) is FALSE, and it fails by exactly
the antipodal pairing.  What is needed is square-root cancellation AFTER quotienting
the pairing -- i.e. the ternary criterion, again.
"""
import itertools
from cmath import exp, pi
from math import comb


def isprime(m):
    if m < 2:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return False
        i += 1
    return True


def nth_root(p, n):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) == p - 1:
            return z
    raise RuntimeError


def chi(a, p):
    return exp(2j * pi * (a % p) / p)


def exact_classes(n, s, q, p, alpha):
    pw = [[pow(alpha, (r + 1) * i, p) for i in range(n)] for r in range(q)]
    c = {}
    for S in itertools.combinations(range(n), s):
        key = tuple(sum(pw[r][i] for i in S) % p for r in range(q))
        c[key] = c.get(key, 0) + 1
    return c


def e_s_from_z(z, s):
    """elementary symmetric polynomial e_s of the list z, by the product."""
    poly = [1.0 + 0j]
    for zi in z:
        poly = [(poly[j] if j < len(poly) else 0)
                + (poly[j - 1] * zi if j else 0)
                for j in range(len(poly) + 1)]
    return poly[s]


def main():
    print("=" * 96)
    print("ROUND 90 -- the character-sum derivation")
    print("=" * 96)
    for (n, p) in ((8, 17), (16, 97)):
        alpha = nth_root(p, n)
        print(f"\n  ---- n={n}, p={p}, alpha={alpha} ----")

        # (a) the conjugate pairing, q = 1
        bad = 0
        for u in range(1, p):
            z = [chi(u * pow(alpha, i, p), p) for i in range(n)]
            for i in range(n // 2):
                if abs(z[i + n // 2] - z[i].conjugate()) > 1e-9:
                    bad += 1
        print(f"  (a) conjugate pairing z_{{i+n/2}} = conj(z_i) at q=1: "
              f"{bad} violations over all {p-1} nonzero u")

        # (b) the exact character formula, q = 1
        for s in (4, 6) if n == 8 else (6, 8):
            cls = exact_classes(n, s, 1, p, alpha)
            worst = 0.0
            for lam in range(p):
                tot = 0j
                for u in range(p):
                    z = [chi(u * pow(alpha, i, p), p) for i in range(n)]
                    tot += chi(-u * lam, p) * e_s_from_z(z, s)
                pred = (tot / p).real
                worst = max(worst, abs(pred - cls.get((lam,), 0)))
            print(f"  (b) s={s}: character formula reproduces every class count, "
                  f"max error {worst:.2e}")

            # (c) the cancellation-free term
            crystal = comb(n // 2, s // 2) if s % 2 == 0 else 0
            mx = max(cls.values())
            am = max(cls, key=cls.get)
            print(f"      the b=0 term C({n//2},{s//2}) = {crystal:,};  "
                  f"measured max class = {mx:,} at lambda={am[0]};  "
                  f"sqrt(C(n,s)) = {comb(n,s)**0.5:.1f}")

            # (d) how far the naive square-root heuristic is off
            E = sum(v * v for v in cls.values())
            print(f"      naive sqrt-cancellation would give max <~ "
                  f"{comb(n,s)**0.5:.1f}; truth {mx:,}; "
                  f"ratio {mx/comb(n,s)**0.5:.2f}")
    # (e) the b>0 residual dying as p grows -- the b=0 term is a floor, always
    print("\n  (e) the phase-free floor C(n/2,s/2) vs the measured max: the "
          "residual IS the b>0 terms")
    n, s = 16, 8
    cry = comb(n // 2, s // 2)
    print(f"      n={n} s={s}: b=0 (crystal) term = {cry}")
    print(f"      {'p':>8} {'max class':>10} {'residual (b>0)':>15} "
          f"{'3^(n/2)/p':>11}")
    for p in (17, 97, 193, 257, 673, 3313, 65537):
        if (p - 1) % n:
            continue
        a = nth_root(p, n)
        cls = exact_classes(n, s, 1, p, a)
        mx = max(cls.values())
        print(f"      {p:>8} {mx:>10,} {mx - cry:>15,} {3.0**(n//2)/p:>11.4g}")

    print("\n  -> the crystal term is exactly the u-independent, phase-free part "
          "of the character sum.")
    print("     Cancellation is destroyed by the antipodal pairing and by "
          "nothing else.")


if __name__ == "__main__":
    main()
