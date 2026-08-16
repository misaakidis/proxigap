#!/usr/bin/env python3
"""ROUND 135 -- BANASZCZYK FOR CODES exists, and it induces a Delsarte-type LP
for the SAFETY half.

The lattice attack half rests on Banaszczyk: rho_sigma(L+t) <= rho_sigma(L),
proved by positivity of the Gaussian's Fourier transform.  The same proof works
verbatim on F_p^n:

  LEMMA (coset domination).  If f: F_p^n -> R has f-hat >= 0 (positive
  definite), then for every linear code C and every w:
        sum_{v in C+w} f(v)  <=  sum_{v in C} f(v).
  Proof: sum_{C+w} f = |C|/p^n * sum_{u in C-perp} f-hat(u) psi(<u,w>)
         <= |C|/p^n * sum f-hat(u) = sum_C f.                      QED

  COROLLARY (the LP).  Let C have minimum distance d.  If a radial f satisfies
      (P1) f(a) >= 1 for a <= T          (majorize the ball indicator)
      (P2) f(a) >= 0 for T < a < d
      (P3) f(a)  = 0 for a >= d          (kill the code's weight enumerator)
      (P4) sum_a f(a) K_a(lam) >= 0 for all lam   (positive definite)
  then EVERY coset of EVERY such code contains at most f(0) vectors of
  weight <= T.  [K_a(lam) = p-ary Krawtchouk = sum over the weight-a sphere of
  psi(<u,v>) at wt(u) = lam.]

At the prize: n=256, d=129, T=125, and the crystal witnesses LP >= 2^124.15.
Safety at the last rung needs 2^127.  So the question "is the LP value within
2.85 bits of the crystal?" IS the safety half, in a finite, checkable form.

This script solves the LP exactly at small n and compares to the crystal.
"""
import sys
from fractions import Fraction
from math import comb, log2

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, "experiments")


def kraw_table(n, p):
    """K[a][lam] as exact ints."""
    K = [[0] * (n + 1) for _ in range(n + 1)]
    for a in range(n + 1):
        for lam in range(n + 1):
            s = 0
            for j in range(0, min(a, lam) + 1):
                s += (-1) ** j * comb(lam, j) * comb(n - lam, a - j) * (p - 1) ** (a - j)
            K[a][lam] = s
    return K


def solve_lp(n, p, T, d, verbose=False):
    """min f(0) s.t. (P1)-(P4).  Variables f(0..d-1); f(a>=d) = 0."""
    K = kraw_table(n, p)
    nv = d                                     # f(0..d-1)
    c = np.zeros(nv)
    c[0] = 1.0
    A_ub, b_ub = [], []
    # (P4): -sum_a f(a) K_a(lam) <= 0, rows normalised
    for lam in range(n + 1):
        row = np.array([-float(K[a][lam]) for a in range(nv)])
        m = np.abs(row).max()
        A_ub.append(row / m)
        b_ub.append(0.0)
    bounds = []
    for a in range(nv):
        if a <= T:
            bounds.append((1.0, None))         # (P1)
        else:
            bounds.append((0.0, None))         # (P2)
    res = linprog(c, A_ub=np.array(A_ub), b_ub=np.array(b_ub), bounds=bounds,
                  method="highs")
    if not res.success:
        return None, None
    f = res.x
    # ---- exact verification: rationalise, add slack if a PD row is slightly negative
    fr = [Fraction(x).limit_denominator(10 ** 12) for x in f]
    def pd_min(fr):
        vals = []
        for lam in range(n + 1):
            vals.append(sum(fr[a] * K[a][lam] for a in range(nv)))
        return min(vals)
    worst = pd_min(fr)
    bumps = 0
    while worst < 0 and bumps < 60:
        # bump f(0): K_0(lam) = 1 > 0 for all lam, so raising f(0) fixes PD
        need = Fraction(-worst)
        fr[0] += need + Fraction(1, 10 ** 6)
        worst = pd_min(fr)
        bumps += 1
    ok = worst >= 0 and all(fr[a] >= 1 for a in range(T + 1)) and \
        all(fr[a] >= 0 for a in range(T + 1, nv))
    return float(res.x[0]), (float(fr[0]) if ok else None)


def main():
    print("=" * 100)
    print("135. THE COSET LP -- every coset of every distance-d code has <= f(0) vectors of weight <= T")
    print("=" * 100)
    print(f"{'n':>4} {'k':>3} {'d':>4} {'t':>3} {'T':>4} {'p':>7}"
          f" {'LP value':>12} {'exact cert':>12} {'crystal':>9} {'LP/crystal':>11}")
    for n, k in ((16, 8), (24, 12), (32, 16)):
        d = n - k + 1
        for t in (3, 4, 5):
            T = n - k - t                      # agreement k+t  <=>  weight <= n-(k+t)
            if T < 0:
                continue
            # crystal witness at this rung: mu_2-coset family C(n/2, (k+t)/2) when k+t even
            cry = comb(n // 2, (k + t) // 2) if (k + t) % 2 == 0 else 0
            for p in (97, 1153):
                if (p - 1) % n:
                    continue
                lp, cert = solve_lp(n, p, T, d)
                if lp is None:
                    print(f"{n:4d} {k:3d} {d:4d} {t:3d} {T:4d} {p:7d}   INFEASIBLE")
                    continue
                rel = f"{lp/cry:11.3f}" if cry else "         --"
                print(f"{n:4d} {k:3d} {d:4d} {t:3d} {T:4d} {p:7d}"
                      f" {lp:12.3f} {str(round(cert,3) if cert else '--'):>12}"
                      f" {cry:9d} {rel}")
        print()
    print("  crystal = C(n/2,(k+t)/2), the mu_2 witness: LP >= crystal always (it is a valid coset).")
    print("  The safety half at the prize IS:  LP(256, d=129, T=125, p=2^255) <= 2^127,")
    print("  against the witness 2^124.15.  If LP/crystal stays polynomial in n, that holds.")
    print()
    print("  NOTE the LP needs no randomness, no genericity, and no attack-side input:")
    print("  a feasible f at prize scale IS an unconditional safety theorem, checkable")
    print("  in exact arithmetic.")


if __name__ == "__main__":
    main()
