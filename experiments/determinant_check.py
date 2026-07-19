#!/usr/bin/env python3
"""Settle the flagged determinant question (specialist_review_layer1.md sec 6).

A0(3) records  det F_j = c_j * L_{chi_(j)}(t) (x) L_{psi(-1/4t)},  and the
corpus's SELECTION RULE is derived from it.

sec 6 flagged a possible factor of 2: completing the square gives
    T_j(t) = psi(-1/4t) * rho^{-j}(2t) * M_j(1/4t),
so psi(-1/4t) is a rank-1 factor of the WHOLE rank-2 sheaf, and for rank 2
det(L (x) H) = L^{(x)2} (x) det H -- suggesting the wild part of det should be
psi(-1/2t), NOT psi(-1/4t), unless det FT([2]_* L) supplies a compensating
psi(+1/4t).  I did not compute it there.  This does.

METHOD (the corpus's own Lefschetz route, handoff sec 7):
  T   = -tr(Frob | H^1_c),   T^(2) = -tr(Frob^2 | H^1_c)
  => for rank 2,  det = (T^2 + T^(2))/2   (PLUS, per the repo's sign note)
with
  T_j(t)     = sum_{a in F_p^*}   rho^j(a) psi(a + t a^2)
  T_j^(2)(t) = sum_{a in F_{p^2}^*} rho^j(Norm a) psi(Tr(a + t a^2)).
Representing F_{p^2} = F_p[x]/(x^2 - r) with r a non-residue, a = u + v x:
  Norm(a) = u^2 - r v^2,  Tr(a) = 2u,  Tr(a^2) = 2(u^2 + r v^2),
  so Tr(a + t a^2) = 2u + 2t(u^2 + r v^2).

TESTS:
 D1 PURITY: |det_j(t)| = p for all t != 0.  (Sanity on the whole computation --
    the repo notes this check once caught a sign error.)
 D2 THE WILD PART: if det_j(t) = c * chi(t) * psi(alpha/t), then
    det_j(t) * psi(-alpha/t) / c is a MULTIPLICATIVE character of t, so it must
    satisfy f(t1) f(t2) = f(t1 t2).  Test that for the two candidates
    alpha = -1/4 and alpha = -1/2, and report which (if either) is multiplicative.

PREDICTIONS (registered before running):
P1: purity holds, |det| = p.
P2: exactly ONE of alpha = -1/4, -1/2 gives a multiplicative residue.  My sec 6
    reasoning predicts alpha = -1/2 (i.e. A0(3) would be off by a factor 2);
    the corpus predicts alpha = -1/4.  FALSIFIED EITHER WAY -- this is a
    two-sided test and I have registered a prediction against the corpus.
"""

import cmath
import math


def ep(x, p):
    return cmath.exp(2j * math.pi * (x % p) / p)


def setup(p):
    for g in range(2, p):
        if len({pow(g, i, p) for i in range(p - 1)}) == p - 1:
            break
    log = {}
    x = 1
    for k in range(p - 1):
        log[x] = k
        x = x * g % p
    # a quadratic non-residue
    r = next(z for z in range(2, p) if pow(z, (p - 1) // 2, p) == p - 1)
    return g, log, r


def main():
    print("=" * 100)
    print("DETERMINANT CHECK -- is the wild part of det F_j  psi(-1/4t) or psi(-1/2t)?")
    print("=" * 100)

    for (p, d) in ((41, 8), (73, 8), (97, 8)):
        g, log, r = setup(p)

        def rho(j, a):
            return cmath.exp(2j * math.pi * ((j * log[a % p]) % d) / d)

        def T(j, t):
            return sum(rho(j, a) * ep(a + t * a * a, p) for a in range(1, p))

        def T2(j, t):
            s = 0
            for u in range(p):
                for v in range(p):
                    if u == 0 and v == 0:
                        continue
                    nrm = (u * u - r * v * v) % p
                    if nrm == 0:
                        continue
                    tr = (2 * u + 2 * t * (u * u + r * v * v)) % p
                    s += rho(j, nrm) * ep(tr, p)
            return s

        print(f"\n--- p={p} d={d} ---")
        j = 1
        # D1 purity
        dets = {}
        maxerr = 0.0
        for t in range(1, min(p, 25)):
            det = (T(j, t) ** 2 + T2(j, t)) / 2
            dets[t] = det
            maxerr = max(maxerr, abs(abs(det) - p))
        print(f"D1 purity: max | |det| - p | over t=1..{len(dets)} = {maxerr:.4e}"
              f"   {'OK' if maxerr < 1e-6 else 'FAIL'}")
        if maxerr > 1e-6:
            print("   (purity failed -- not testing D2; the det model or signs are off)")
            continue

        # D2 multiplicativity of the residue after removing psi(alpha/t)
        inv = lambda x: pow(x, p - 2, p)
        for name, alpha_num, alpha_den in (("-1/4t", -1, 4), ("-1/2t", -1, 2)):
            def resid(t):
                a = (alpha_num * inv(alpha_den) % p) * inv(t) % p
                return dets[t] * ep(-a, p) / p          # unit modulus
            bad = 0.0
            cnt = 0
            for t1 in list(dets)[:8]:
                for t2 in list(dets)[:8]:
                    t3 = t1 * t2 % p
                    if t3 == 0 or t3 not in dets:
                        continue
                    bad = max(bad, abs(resid(t1) * resid(t2) - resid(t3)))
                    cnt += 1
            print(f"D2 alpha={name:>6}: max |f(t1)f(t2) - f(t1t2)| over {cnt} pairs "
                  f"= {bad:.4f}   {'MULTIPLICATIVE' if bad < 1e-6 else 'not multiplicative'}")

    print()
    print("=" * 100)
    print("Reading: whichever alpha gives a MULTIPLICATIVE residue is the true wild")
    print("part of det. If it is -1/2t, A0(3) is off by a factor 2 and the selection")
    print("rule derived from it must be re-derived.")


if __name__ == "__main__":
    main()
