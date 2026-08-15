#!/usr/bin/env python3
"""
ROUND 76 -- THEOREM R-A (the alphabet no-go), from LANDING Thm 4.7.

  eps_mca(C^{=t}, delta) = eps_mca(C, delta)  EXACTLY  [LANDING Thm 4.7, Jo26]

and C^{=t} has the same n, the same rho and the same delta_min -- only the alphabet changes from q
to q^t.  But every information-theoretic radius is alphabet-sensitive and rises to CAPACITY as t
grows.  So no volume/entropy quantity can be the mechanism of an MCA bound.

Also verifies the elementary lemma from LANDING Def 4.3: for each fixed S with |S| > k, either S is
a JOINT agreement set (no gamma is S-bad) or AT MOST ONE gamma is S-bad.
"""
import itertools
import math
import random


def H2(x):
    return 0.0 if x <= 0 or x >= 1 else -x*math.log2(x) - (1-x)*math.log2(1-x)


def Hq(x, lq):
    """exact up to x*log_q(1-1/q) ~ -x/(q ln q); < 2^-250 at these parameters"""
    return x + H2(x)/lq


def solve(fn, target, lo=1e-12, hi=1-1e-12):
    for _ in range(300):
        mid = (lo+hi)/2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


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


def interp_ok(vals, pts, k, p):
    M = [[pow(x, j, p) for j in range(k)] + [v] for x, v in zip(pts, vals)]
    r = 0
    for c in range(k):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p-2, p)
        M[r] = [v*inv % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return all(any(row[:k]) or row[k] == 0 for row in M)


def section1():
    print("="*100)
    print("§1  R-A: eps_mca is alphabet-invariant, the Elias radius is not")
    print("="*100)
    print(f"  {'t':>8} {'log2|Sigma|':>14} | "
          + " ".join(f"{'Elias rho=1/'+str(d):>15}" for d in (2, 4, 8, 16)))
    for t in (1, 2, 4, 16, 256, 4096, 10**6, 10**12):
        lq = 256.0*t
        row = [solve(lambda x: Hq(x, lq), 1-1/den) for den in (2, 4, 8, 16)]
        print(f"  {t:>8} {lq:>14.0f} | " + " ".join(f"{v:>15.9f}" for v in row))
    print(f"  {'inf':>8} {'infinity':>14} | "
          + " ".join(f"{1-1/den:>15.9f}" for den in (2, 4, 8, 16)) + "   <- CAPACITY")
    print("\n  eps_mca(C^{=t}) = eps_mca(C) for every t, while the Elias radius rises to capacity.")
    print("  => no entropy/volume quantity can be the MECHANISM of an MCA bound.")


def section2():
    print()
    print("="*100)
    print("§2  LANDING Def 4.3: at most ONE bad gamma per S (once joint sets are excluded)")
    print("="*100)
    rng = random.Random(0)
    print(f"  {'p':>5} {'n':>3} {'k':>3} {'|S|':>4} | {'#S':>6} {'joint':>6} {'max BAD/S':>10}")
    allok = True
    for (p, n, k) in [(17, 8, 3), (17, 8, 4), (41, 8, 3), (97, 8, 4), (41, 8, 5)]:
        z = pow(prim(p), (p-1)//n, p)
        L = [pow(z, i, p) for i in range(n)]
        for size in (k+1, k+2, k+3):
            if size > n:
                continue
            worst = cnt = joint = 0
            for _ in range(30):
                f1 = [rng.randrange(p) for _ in range(n)]
                f2 = [rng.randrange(p) for _ in range(n)]
                for S in itertools.combinations(range(n), size):
                    cnt += 1
                    pts = [L[i] for i in S]
                    if (interp_ok([f1[i] for i in S], pts, k, p)
                            and interp_ok([f2[i] for i in S], pts, k, p)):
                        joint += 1
                        continue
                    worst = max(worst, sum(
                        1 for g in range(p)
                        if interp_ok([(f1[i] + g*f2[i]) % p for i in S], pts, k, p)))
                    if cnt > 200:
                        break
                if cnt > 200:
                    break
            allok &= (worst <= 1)
            print(f"  {p:>5} {n:>3} {k:>3} {size:>4} | {cnt:>6} {joint:>6} {worst:>10}")
    print(f"\n  max BAD gammas per S <= 1 at every cell: {allok}")


if __name__ == "__main__":
    section1()
    section2()
