#!/usr/bin/env python3
"""
ROUND 77 -- the un-fold map, the ladder as its orbit, and the prize's body-count budget.

  fold on densities:  alpha -> alpha^2          (R61, verified 11600 checks)
  fold on radii:      F(delta)   = 1 - (1-delta)^2
  un-fold:            F^{-1}(delta) = 1 - sqrt(1-delta)   == [GCXK25]'s proximity loss

  F^{-1}(capacity) = Johnson, exactly, at every rate.
  F^{-j}(1-rho) = 1 - rho^{1/2^j}  is LANDING §4's radii ladder.
  A t-body argument costs log2(t) un-folds; the prize affords s ~ 0.016, i.e. t ~ 1.011.
"""
import math


def Hq(x, lq):
    def H2(z):
        return 0.0 if z <= 0 or z >= 1 else -z*math.log2(z) - (1-z)*math.log2(1-z)
    return x + H2(x)/lq


def solve(fn, target, lo=1e-12, hi=1-1e-12):
    for _ in range(300):
        m = (lo+hi)/2
        if fn(m) < target:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


def main():
    print("="*100)
    print("§1  F^{-1}(capacity) = Johnson")
    print("="*100)
    print(f"  {'rho':>6} {'capacity':>13} {'F^-1(capacity)':>16} {'1-sqrt(rho)':>14} | equal?")
    for den in (2, 4, 8, 16):
        rho = 1/den
        cap = 1-rho
        inv = 1 - math.sqrt(1-cap)
        print(f"  1/{den:<4} {cap:>13.9f} {inv:>16.9f} {1-math.sqrt(rho):>14.9f} | "
              f"{abs(inv-(1-math.sqrt(rho))) < 1e-15}")

    print()
    print("="*100)
    print("§2  the ladder is the un-fold orbit of capacity:  F^-j(1-rho) = 1 - rho^{1/2^j}")
    print("="*100)
    print(f"  {'j':>3} {'name':>12} | " + " ".join(f"{'rho=1/'+str(d):>12}" for d in (2, 4, 8, 16)))
    for j, name in [(0, "capacity"), (1, "JOHNSON"), (2, "two folds"), (3, "three folds")]:
        print(f"  {j:>3} {name:>12} | "
              + " ".join(f"{1-(1/den)**(1/2**j):>12.7f}" for den in (2, 4, 8, 16)))

    print()
    print("="*100)
    print("§3  the budget: t-body costs log2(t) un-folds; what can the prize afford?")
    print("="*100)
    print(f"  {'rho':>6} {'Elias':>13} | {'un-folds s':>12} {'body count t=2^s':>18} "
          f"{'known techniques':>18} {'shortfall':>11}")
    for den in (2, 4, 8, 16):
        rho = 1/den
        e = solve(lambda d: Hq(d, 255.0), 1-rho)
        s = -math.log2(math.log(1-e)/math.log(rho))
        print(f"  1/{den:<4} {e:>13.9f} | {s:>12.6f} {2**s:>18.6f} {'t = 2':>18} "
              f"{1/s:>10.1f}x")
    print()
    print("  every known technique is 2-body and pays one un-fold; the prize needs t ~ 1.011.")


if __name__ == "__main__":
    main()
