#!/usr/bin/env python3
"""
ROUND 78 -- the zero-un-fold chain:  B <= |Lambda(delta, LINE)|, and its annealed value is Elias.

 §1  1-BODY LEMMA.  gamma_u(x) := (u - f1)(x)/f2(x) is the unique gamma matching u at x.  So
     d(f1+gamma f2, u) <= delta n  iff  gamma is a value of gamma_u of multiplicity >= (1-delta)n.
     For delta < 1/2 that exceeds n/2, and a function on n points has at most ONE such value:
     ** each codeword is close to at most one point of the line.  No pairs: zero un-folds. **
 §2  Hence  B <= #{u : d(u, L) <= delta n} = |Lambda(delta, L)|  -- the list of the LINE.
 §3  E|Lambda(delta,L)| = q^{1 + n(rho-1+H_q(delta))}; against eps*|F| = q^{1/2} this is
     H_q(delta) <= 1 - rho - 1/(2n), i.e. the Elias radius to within 4.8e-7.
"""
import itertools
import math
import random


def prim(p):
    m, d, f = p-1, 2, []
    while d*d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        f.append(m)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in f):
            return g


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


def section1():
    print("="*100)
    print("§1  each codeword is close to at most ONE point of the line (delta < 1/2)")
    print("="*100)
    print(f"  {'p':>5} {'n':>4} {'k':>3} {'delta':>7} | {'codewords':>10} {'max #gamma per u':>18}")
    rng = random.Random(0)
    for (p, n, k) in [(17, 8, 3), (41, 8, 3), (97, 8, 4)]:
        z = pow(prim(p), (p-1)//n, p)
        L = [pow(z, i, p) for i in range(n)]
        for dnum in (2, 3):
            delta = dnum/8
            worst = cnt = 0
            for _ in range(8):
                f1 = [rng.randrange(p) for _ in range(n)]
                f2 = [rng.randrange(1, p) for _ in range(n)]
                for co in itertools.product(range(p), repeat=k):
                    u = [sum(co[j]*pow(x, j, p) for j in range(k)) % p for x in L]
                    worst = max(worst, sum(
                        1 for g in range(p)
                        if sum(1 for i in range(n) if (f1[i]+g*f2[i]) % p == u[i])
                        >= (1-delta)*n))
                    cnt += 1
                    if cnt > 1500:
                        break
                if cnt > 1500:
                    break
            print(f"  {p:>5} {n:>4} {k:>3} {delta:>7.4f} | {cnt:>10} {worst:>18}")


def section3():
    print()
    print("="*100)
    print("§3  the annealed line-list crosses the budget at the Elias radius")
    print("="*100)
    n, lq = 1 << 20, 255.0
    print(f"  {'rho':>6} {'Elias':>19} {'1-body line bound':>19} {'difference':>13}")
    for den in (2, 4, 8, 16):
        rho = 1/den
        e = solve(lambda d: Hq(d, lq), 1-rho)
        b = solve(lambda d: Hq(d, lq), 1-rho-1/(2*n))
        print(f"  1/{den:<4} {e:>19.9f} {b:>19.9f} {e-b:>13.3e}")
    print("\n  NOTE: §1's delta < 1/2 hypothesis holds at rho = 1/2 (Elias 0.496) but FAILS at")
    print("  rho = 1/4, 1/8, 1/16, where Elias exceeds 1/2.  §2's chain is unpatched there.")


if __name__ == "__main__":
    section1()
    section3()
