#!/usr/bin/env python3
"""
ROUND 61 §3-6 -- the fold squares the agreement rate, and the radii ladder is ONE parameter.

THE LAW.  Folding c(x) = c_0(x^2) + x c_1(x^2) sends mu_n -> mu_{n/2} and HALVES BOTH n AND k, so
the rate is preserved.  A point y = x^2 is an agreement of the folded pair iff BOTH preimages +-x
are agreements of c (verified exactly in prize_round61_gaussian_band_20260815.py §4).  Hence for a
generic agreement set of density alpha:

    alpha_{j+1} = alpha_j^2          -- THE AGREEMENT RATE SQUARES AT EVERY FOLD.

THE LADDER.  A codeword on the level-j domain (size n/2^j, dimension k/2^j = rho * n/2^j) is pinned
only while its agreement density exceeds the rate.  So the walk survives j folds iff

    (1-delta)^{2^j} >= rho     <=>     delta <= 1 - rho^{1/2^j}.

    j = 0 : delta <= 1 - rho          = CAPACITY
    j = 1 : delta <= 1 - sqrt(rho)    = JOHNSON
    j = 2 : delta <= 1 - rho^{1/4}
and the same exponent t = 2^j is the ORDER OF THE MOMENT in R59 §5's t-body count, whose threshold
was (1-delta)^t > rho.  ** The moment ladder, the fold tower and LANDING §4's radii table are one
parameter t, and the radius 1 - rho^{1/t} DECREASES in t. **

  * t = 1 (capacity) is the annealed count -- no correlation control at all.
  * t = 2 (Johnson)  is the SMALLEST order that controls anything, hence the best provable radius.
  * every t > 2 is strictly worse.

So the only room between Johnson and capacity is a FRACTIONAL order t in (1,2) -- exactly the
Aizenman-Molchanov move that rescues Anderson localisation when the second moment diverges.
"""
import math
import random


def primitive_root(p):
    m, d, f = p - 1, 2, []
    while d * d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        f.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g
    raise RuntimeError


def section3():
    print("=" * 100)
    print("§3  the fold squares the agreement rate:  alpha_{j+1} = alpha_j^2")
    print("=" * 100)
    print("  A random agreement set S of density alpha in mu_n folds to")
    print("  S' = {y : both preimages in S}, of density |S'|/(n/2).")
    print()
    print(f"  {'n':>7} {'alpha':>7} | {'measured alpha_1':>17} {'alpha^2':>9} | "
          f"{'measured alpha_2':>17} {'alpha^4':>9} | {'alpha_3':>9} {'alpha^8':>9}")
    rng = random.Random(0)
    for n in (1 << 14, 1 << 16, 1 << 18):
        for alpha in (0.9, 0.7071, 0.5, 0.3):
            S = set(i for i in range(n) if rng.random() < alpha)
            rates = []
            cur, N = S, n
            for _ in range(3):
                h = N // 2
                cur = set(y for y in range(h) if y in cur and (y + h) in cur)
                N = h
                rates.append(len(cur) / N)
            print(f"  {n:>7} {alpha:>7.4f} | {rates[0]:>17.6f} {alpha**2:>9.6f} | "
                  f"{rates[1]:>17.6f} {alpha**4:>9.6f} | {rates[2]:>9.6f} {alpha**8:>9.6f}")


def section3b():
    """THE FIXED POINT.  Generic sets square; COSETS ARE FIXED.  A coset c*mu_d with d even is
    closed under negation (-1 = zeta_d^{d/2} in mu_d), so BOTH preimages of every folded point lie
    in it: it folds to c^2*mu_{d/2} inside mu_{n/2}, of density (d/2)/(n/2) = d/n -- UNCHANGED.
    ** The crystal is the fixed point of the fold map on agreement densities. **"""
    import random as _r
    print()
    print("=" * 100)
    print("§3b  the fixed point: generic sets square, COSETS ARE FIXED")
    print("=" * 100)
    print(f"  {'set':<30} {'alpha_0':>9} {'alpha_1':>9} {'alpha_2':>9} {'alpha_3':>9} "
          f"{'alpha_4':>9} | law")

    def fold(S, N):
        h = N // 2
        return set(y for y in range(h) if y in S and (y + h) in S), h

    rng = _r.Random(0)
    n = 1 << 16
    for d in (16, 256, 1024):
        S = set(range(0, n, n // d))
        N, cur, rates = n, set(range(0, n, n // d)), [d / n]
        for _ in range(4):
            cur, N = fold(cur, N)
            rates.append(len(cur) / N)
        print(f"  {'coset mu_' + str(d):<30} " + " ".join(f"{r:>9.6f}" for r in rates)
              + "  | alpha -> alpha  FIXED")
    for alpha in (0.5, 0.25):
        S = set(i for i in range(n) if rng.random() < alpha)
        N, cur, rates = n, S, [len(S) / n]
        for _ in range(4):
            cur, N = fold(cur, N)
            rates.append(len(cur) / N)
        print(f"  {'random, density ' + format(alpha, '.2f'):<30} "
              + " ".join(f"{r:>9.6f}" for r in rates) + "  | alpha -> alpha^2")
    S = set(range(0, n, n // 256)) | set(i for i in range(n) if rng.random() < 0.25)
    N, cur, rates = n, S, [len(S) / n]
    for _ in range(4):
        cur, N = fold(cur, N)
        rates.append(len(cur) / N)
    print(f"  {'coset mu_256 U random 0.25':<30} " + " ".join(f"{r:>9.6f}" for r in rates)
          + "  | the random part dies,")
    print(f"  {'':<30} {'':>49}    the coset survives")


def section4():
    print()
    print("=" * 100)
    print("§4  ONE ladder:  radius(t) = 1 - rho^{1/t},  t = fold depth = moment order")
    print("=" * 100)
    print(f"  {'t':>5} {'name':>28} | {'rho=1/2':>9} {'rho=1/4':>9} {'rho=1/8':>9} {'rho=1/16':>9}")
    rows = [(1, "capacity  (annealed / 1st moment)"),
            (1.5, "-"),
            (2, "JOHNSON  (2nd moment / 1 fold)"),
            (3, "'1.5 Johnson' [GKL24/BGKS20]"),
            (4, "2 folds"),
            (8, "3 folds")]
    for t, name in rows:
        vals = [1 - (1 / den) ** (1 / t) for den in (2, 4, 8, 16)]
        print(f"  {t:>5} {name:>28} | " + " ".join(f"{v:>9.6f}" for v in vals))
    print()
    print("  LANDING §4's table, for comparison:")
    print(f"  {'':>5} {'unique decoding (1-rho)/2':>28} | " +
          " ".join(f"{(1-1/den)/2:>9.6f}" for den in (2, 4, 8, 16)))
    print(f"  {'':>5} {'Elias (H_q = 1-rho)':>28} | " +
          "  0.496079  0.746799  0.872845  0.936157")
    print()
    print("  => the published radii 1-rho, 1-sqrt(rho), 1-rho^(1/3) are t = 1, 2, 3 of ONE formula,")
    print("     and the radius DECREASES in t.  Johnson is the smallest t that controls anything.")
    print("     The only room left is a FRACTIONAL t in (1,2):")
    print()
    print(f"  {'s':>6} {'radius 1-rho^{1/s} at rho=1/2':>32} {'gain over Johnson':>19}")
    joh = 1 - math.sqrt(0.5)
    for s in (2.0, 1.8, 1.6, 1.4, 1.2, 1.1, 1.05, 1.01):
        r = 1 - 0.5 ** (1 / s)
        print(f"  {s:>6.2f} {r:>32.6f} {r-joh:>19.6f}")


def section5():
    print()
    print("=" * 100)
    print("§5  why the prize is stated for MCA: interleaving is free for MCA, and costs a square")
    print("    for plain agreement")
    print("=" * 100)
    print("  Plain agreement under one fold:   alpha -> alpha^2      (§3, and LANDING Def 2.9:")
    print("      in C^{=2} 'a position is an error if ANY row disagrees')")
    print("  MCA under interleaving:           eps_mca(C^{=t}, delta) = eps_mca(C, delta)")
    print("      EXACTLY -- LANDING Thm 4.7 [Jo26].")
    print()
    print("  So the fold costs a SQUARE in the metric world and NOTHING in the MCA world.")
    print("  ** That is the structural reason MCA can hold past Johnson while every metric")
    print("     argument stops at t = 2.  The prize asks for the bound that survives the fold")
    print("     without paying the square. **")


if __name__ == "__main__":
    section3()
    section3b()
    section4()
    section5()
