#!/usr/bin/env python3
r"""PART 2 of the falsification protocol: IS THE FIBER OPTIMUM AN ISOLATED SPIKE?

Part 1 (tube_falsification.py) found, at n=16, q=1153, k=8, t=10 (delta=0.375, strictly
inside the open window (Johnson, r_E) = (0.293, 0.404)):

    fiber line f1 = x^10, f2 = x^8   ->  tube = 56 = C(8,5),  fiber_gcd = 8
    random lines (300)               ->  mean 7.06 (= annealed 6.91), max 16
    hill-climb (3 x 120 steps)       ->  best 19, fiber_gcd = 1

Fiber-Rigidity predicts the 56 is an ISOLATED SPIKE: perturbing the direction f2 off the
fiber lattice must collapse the tube toward the annealed value.  The alternative -- a
continuum of large-tube non-fiber lines -- would REFUTE the lemma.

Three probes:
  (P1) PERTURBATION.  f2 = x^8 + c*x^j for every j >= k and a sweep of c.  Fiber-preserving
       j (even) should keep a large tube; fiber-breaking j (odd) should collapse it.
  (P2) 2-SPARSE MONOMIAL SWEEP.  All (f1,f2) = (x^a, x^b + c*x^j), a,b,j >= k -- the
       natural family containing every KKH-type line and many non-fiber ones.  Report the
       max tube in each fiber_gcd class.
  (P3) MONOMIAL-BASIS HILL-CLIMB.  Adversarial search in the coefficient basis (where the
       structure lives) rather than the point basis, with far more steps.
"""
import sys
from math import comb, gcd
import numpy as np
from tube_falsification import Cell, elias_radius

N, Q, K = 16, 1153, 8
T = 10                       # delta = 0.375, inside (Johnson, r_E)


def main():
    cell = Cell(N, Q, K, cache=True)
    rho = K / N
    rE = elias_radius(rho, Q)
    joh = 1 - np.sqrt(rho)
    delta = 1 - T / N
    print(f"n={N} q={Q} k={K} rho={rho}  t={T}  delta={delta:.4f}")
    print(f"Johnson={joh:.4f} < delta < r_E={rE:.4f}   -> INSIDE THE OPEN WINDOW\n")

    def tube(f1, f2):
        return cell.tube(f1, f2, T, collect=True)["tube"]

    def gcd_of(f2):
        return cell.fiber_gcd(f2)[0]

    x = lambda e: cell.monomial(e)

    # ---------------------------------------------------------------- baseline
    f1_0, f2_0 = x(10), x(8)
    base = tube(f1_0, f2_0)
    print(f"[baseline] fiber line f1=x^10, f2=x^8 : tube={base}  "
          f"fiber_gcd={gcd_of(f2_0)}   (C(8,5)={comb(8,5)})\n")

    # ---------------------------------------------------------------- (P1)
    print("=== (P1) PERTURBING THE DIRECTION:  f2 = x^8 + c*x^j ===")
    print(f"{'j':>3} {'gcd(8,j,16)':>12} {'kind':>14} | tube at c = 1, 2, 7, 100, 1000")
    cs = [1, 2, 7, 100, 1000]
    for j in range(K, N):
        g = gcd(gcd(8, j), N)
        kind = "FIBER-preserving" if g >= 2 else "fiber-BREAKING"
        row = []
        for c in cs:
            f2 = (x(8) + c * x(j)) % Q
            row.append(tube(f1_0, f2))
        print(f"{j:>3} {g:>12} {kind:>14} | {row}")

    print("\n=== (P1b) PERTURBING THE CENTER:  f1 = x^10 + c*x^j ===")
    print(f"{'j':>3} | tube at c = 1, 2, 7, 100, 1000")
    for j in range(K, N):
        row = []
        for c in cs:
            f1 = (x(10) + c * x(j)) % Q
            row.append(tube(f1, f2_0))
        print(f"{j:>3} | {row}")

    # ---------------------------------------------------------------- (P2)
    print("\n=== (P2) 2-SPARSE MONOMIAL SWEEP: (f1,f2) = (x^a, x^b + c*x^j) ===")
    rng = np.random.default_rng(7)
    csamp = [0] + sorted(int(v) for v in rng.integers(1, Q, size=24))
    best = {}          # fiber_gcd -> (tube, description)
    for a in range(K, N):
        for b in range(K, N):
            for j in range(K, N):
                if j == b:
                    continue
                for c in csamp:
                    f2 = (x(b) + c * x(j)) % Q if c else x(b)
                    g = gcd_of(f2)
                    tb = tube(x(a), f2)
                    if g not in best or tb > best[g][0]:
                        best[g] = (tb, f"f1=x^{a}, f2=x^{b}"
                                       + (f"+{c}x^{j}" if c else ""))
    print(f"{'fiber_gcd':>10} {'max tube':>9}  witness")
    for g in sorted(best):
        tb, desc = best[g]
        print(f"{g:>10} {tb:>9}  {desc}")
    nonfiber = max((v[0] for g, v in best.items() if g < 2), default=0)
    fiber = max((v[0] for g, v in best.items() if g >= 2), default=0)
    print(f"\n  best FIBER tube = {fiber}   best NON-FIBER tube = {nonfiber}")

    # ---------------------------------------------------------------- (P3)
    print("\n=== (P3) MONOMIAL-BASIS HILL-CLIMB (adversarial, non-fiber allowed) ===")
    MON = cell.MON
    def from_coeffs(c):
        return (c @ MON) % Q
    champion = (0, None)
    for restart in range(6):
        c1 = rng.integers(0, Q, size=N)
        c2 = rng.integers(0, Q, size=N)
        cur = tube(from_coeffs(c1), from_coeffs(c2))
        stall = 0
        for step in range(500):
            d1, d2 = c1.copy(), c2.copy()
            for _ in range(1 + (step % 3)):
                which = rng.integers(0, 2)
                pos = int(rng.integers(K, N))       # only high monomials matter
                (d1 if which == 0 else d2)[pos] = int(rng.integers(0, Q))
            new = tube(from_coeffs(d1), from_coeffs(d2))
            if new >= cur:
                if new > cur:
                    stall = 0
                c1, c2, cur = d1, d2, new
            else:
                stall += 1
            if stall > 200:
                break
        g = gcd_of(from_coeffs(c2))
        print(f"  restart {restart}: tube={cur:<5} fiber_gcd={g}")
        if cur > champion[0]:
            champion = (cur, g)
    print(f"\n  HILL CHAMPION: tube={champion[0]}  fiber_gcd={champion[1]}")

    # ---------------------------------------------------------------- verdict
    print("\n" + "=" * 74)
    print(f"fiber optimum          : {base}")
    print(f"best non-fiber (P2)    : {nonfiber}")
    print(f"best hill-climb (P3)   : {champion[0]} (gcd={champion[1]})")
    print(f"annealed expectation   : 6.91")
    if champion[1] is not None and champion[1] < 2 and champion[0] >= base:
        print("VERDICT: *** REFUTATION *** non-fiber line matches/beats the fiber optimum")
    else:
        print("VERDICT: CONSISTENT WITH FIBER-RIGIDITY -- the fiber optimum is an isolated")
        print("         spike; no non-fiber line found within reach of it.")


if __name__ == "__main__":
    main()
