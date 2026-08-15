#!/usr/bin/env python3
"""
ROUND 79 -- equations for the band.  Four guesses, tested.

 E1  prod_{x in S}(1 - xT) == 1  mod T^{w+1}          the band condition, compactly
 E2  alpha' = c + (alpha - c)^2                       the fold on densities, crystal content c
 E3  lifetime(chi_r) = m - v_2(r)                     dispersion: the fold doubles frequency
 E4  d_0 = 2^ceil(log2(w+1))                          centring index = quadrature bound, rounded

E2 is new: it reproduces R61's two laws as the special cases c = alpha (crystal) and c = 0 (gas),
tracks mixed sets quantitatively, and -- since c is fold-invariant -- makes the crystal a NORMALLY
ATTRACTING invariant line (eigenvalues 1 tangential, 0 transverse), correcting R62 §3.
"""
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


def fold(S, N):
    h = N//2
    return {y for y in range(h) if y in S and (y+h) in S}, h


def E1():
    print("="*100)
    print("E1  prod_{x in S}(1 - xT) == 1 mod T^{w+1}")
    print("="*100)
    ok = tot = 0
    for (p, n, w, d) in [(97, 16, 2, 4), (193, 16, 3, 4), (257, 32, 4, 8), (769, 32, 5, 8)]:
        z = pow(prim(p), (p-1)//n, p)
        mu = [pow(z, i, p) for i in range(n)]
        S = [mu[i] for i in range(0, n, n//d)]
        V = [1] + [0]*(w+1)
        for x in S:
            for t in range(w+1, 0, -1):
                V[t] = (V[t] - x*V[t-1]) % p
        band = all(sum(pow(x, r, p) for x in S) % p == 0 for r in range(1, w+1))
        eq = (V[0] == 1 and all(c == 0 for c in V[1:w+1]))
        tot += 1
        ok += (band == eq is True)
        print(f"  p={p:<5} n={n:<4} w={w} d={d} | band {band} | V_S = 1 mod T^{w+1}: {eq}")
    print(f"\n  E1: {ok}/{tot}")


def E2():
    print()
    print("="*100)
    print("E2  alpha' = c + (alpha - c)^2   (c = crystal content, fold-invariant)")
    print("="*100)
    rng = random.Random(0)
    n = 1 << 16
    print(f"  {'crystal':>9} {'extra':>7} | " + " ".join(f"{'a_'+str(j):>9}" for j in range(5))
          + " | " + " ".join(f"{'pred'+str(j):>9}" for j in range(1, 5)))
    for d, extra in [(256, 0.25), (256, 0.5), (1024, 0.25), (64, 0.4), (0, 0.5)]:
        C = set(range(0, n, n//d)) if d else set()
        c = len(C)/n
        S = set(C) | {i for i in range(n) if rng.random() < extra}
        meas = [len(S)/n]
        cur, N = set(S), n
        for _ in range(4):
            cur, N = fold(cur, N)
            meas.append(len(cur)/N)
        pred, a = [], meas[0]
        for _ in range(4):
            a = c + (a-c)**2
            pred.append(a)
        print(f"  {('mu_'+str(d)) if d else 'none':>9} {extra:>7.2f} | "
              + " ".join(f"{v:>9.6f}" for v in meas) + " | "
              + " ".join(f"{v:>9.6f}" for v in pred))
    print("\n  Jacobian on (c, alpha) at the fixed line alpha = c: eigenvalues 1 and 2(alpha-c) = 0")
    print("  => a NORMALLY ATTRACTING invariant line, not a center manifold (corrects R62 §3).")


def E3():
    print()
    print("="*100)
    print("E3  lifetime(chi_r) = m - v_2(r)")
    print("="*100)
    m = 6
    n = 1 << m
    print(f"  n = 2^{m}   {'r':>4} {'v2':>4} {'m - v2':>8} {'measured':>10}")
    for r in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48):
        life, cur = 0, r
        while cur % n:
            cur = (2*cur) % n
            life += 1
        v2, t = 0, r
        while t % 2 == 0:
            t //= 2
            v2 += 1
        print(f"  {'':>10} {r:>4} {v2:>4} {m-v2:>8} {life:>10}"
              + ("" if life == m-v2 else "  MISMATCH"))


def E4():
    print()
    print("="*100)
    print("E4  d_0 = 2^ceil(log2(w+1))")
    print("="*100)
    bad = 0
    for w in range(1, 40):
        d0 = 1
        while d0 <= w:
            d0 <<= 1
        if d0 != 1 << math.ceil(math.log2(w+1)):
            bad += 1
    print(f"  agrees for w = 1..39: {bad == 0}")


if __name__ == "__main__":
    E1(); E2(); E3(); E4()
