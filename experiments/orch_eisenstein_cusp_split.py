#!/usr/bin/env python3
"""Is the published conjecture in open_problem.md missing a term?

open_problem.md states, for ALL p, s | p-1, m <= s, 1 <= w <= m:

    max_z X_z  <=  (m s)^{O(1)} * max(1, A),    A = C(s,m) / p^w.

The repo's own machine-checked class ceiling (ClassCeiling.card_le_choose_d0)
says the iterated-antipodal ("fold" / crystal) family has size

    L_fold(s, m, w) = C(s/D - 1, floor(m/D)),   D = 2^ceil(log2(w+1)),

which is a LOWER bound on max_z X_z whenever it is realizable.  This script:

  1. brute-forces max_z X_z exactly at small cells and checks L_fold against it;
  2. evaluates whether L_fold is super-polynomial in s while A <= 1 --- which
     would refute the published conjecture as literally stated;
  3. prints the prize cell, where L_fold collapses to 1, to check that the
     proposed repair still implies the prize.

Nothing is carried; every number is computed here.
"""

from itertools import combinations
from math import comb, log2, gcd


def d0(w):
    """Least power of two strictly exceeding w."""
    D = 1
    while D <= w:
        D *= 2
    return D


def l_fold(s, m, w):
    """The iterated-antipodal count: one defect coset + whole D-blocks."""
    D = d0(w)
    if s % D:
        return None
    return comb(s // D - 1, m // D)


def subgroup(p, s):
    """The order-s subgroup of F_p^*, as a list."""
    assert (p - 1) % s == 0
    g = 2
    while pow(g, (p - 1) // 2, p) == 1 or pow(g, (p - 1) // 3, p) == 1 if (p - 1) % 3 == 0 \
            else pow(g, (p - 1) // 2, p) == 1:
        g += 1
    z = pow(g, (p - 1) // s, p)
    H = [pow(z, i, p) for i in range(s)]
    assert len(set(H)) == s, "not a subgroup of order s"
    return H


def brute_max(p, s, m, w):
    """Exact max_z X_z by enumeration.  Only for small C(s,m)."""
    H = subgroup(p, s)
    fib = {}
    for M in combinations(H, m):
        key = tuple(sum(pow(a, j, p) for a in M) % p for j in range(1, w + 1))
        fib[key] = fib.get(key, 0) + 1
    return max(fib.values()), len(fib)


def main():
    print("=" * 78)
    print("PART 1 --- exact brute force: does L_fold match max_z X_z ?")
    print("=" * 78)
    print(f"{'p':>7} {'s':>4} {'m':>4} {'w':>3} {'D':>3} {'max X_z':>9} "
          f"{'L_fold':>8} {'A':>10}  verdict")
    cells = []
    for p, s in ((97, 16), (193, 16), (257, 16), (97, 32), (193, 32),
                 (257, 32), (353, 32)):
        if (p - 1) % s:
            continue
        for m in range(3, min(s, 10) + 1):
            for w in (1, 2, 3):
                if comb(s, m) > 400000:
                    continue
                cells.append((p, s, m, w))
    for (p, s, m, w) in cells:
        mx, nfib = brute_max(p, s, m, w)
        lf = l_fold(s, m, w)
        A = comb(s, m) / p ** w
        if lf is None:
            v = "D does not divide s"
        elif lf == mx:
            v = "EXACT"
        elif lf < mx:
            v = f"lower bound, max/L_fold = {mx/lf:.2f}"
        else:
            v = f"L_FOLD EXCEEDS MAX by {lf/mx:.2f}x  <-- not realizable here"
        print(f"{p:>7} {s:>4} {m:>4} {w:>3} {d0(w):>3} {mx:>9} "
              f"{str(lf):>8} {A:>10.3e}  {v}")

    print()
    print("=" * 78)
    print("PART 2 --- is the PUBLISHED conjecture refuted as literally stated?")
    print("   'for all p, s|p-1, m<=s, 1<=w<=m:  max_z X_z <= (ms)^O(1) max(1,A)'")
    print("   A counterexample needs L_fold super-polynomial in s WHILE A <= 1.")
    print("=" * 78)
    print(f"{'s':>7} {'w':>4} {'m':>7} {'log2 p':>8} {'log2 A':>9} "
          f"{'log2 L_fold':>12} {'deg needed':>11}")
    for v in (5, 6, 7, 8, 9, 10):
        s = 1 << v
        for w in (1, 2, 3):
            D = d0(w)
            m = s // 2 + 1
            m -= (m % D)          # make m a multiple of D where the family needs it
            m = max(m, D)
            lf = l_fold(s, m, w)
            if lf is None or lf <= 1:
                continue
            # choose the smallest log2 p making A <= 1, i.e. p^w >= C(s,m)
            need = log2(comb(s, m)) / w
            Lp = int(need) + 1
            A = log2(comb(s, m)) - w * Lp
            deg = log2(lf) / log2(m * s)      # (ms)^deg = L_fold
            print(f"{s:>7} {w:>4} {m:>7} {Lp:>8} {A:>9.2f} "
                  f"{log2(lf):>12.2f} {deg:>11.2f}")
    print()
    print("  'deg needed' is the exponent c with L_fold = (ms)^c.  If it GROWS")
    print("  with s at fixed w, no absolute constant O(1) can hold, and the")
    print("  conjecture as literally stated is false.")

    print()
    print("=" * 78)
    print("PART 3 --- the prize cell, and whether the repair still implies it")
    print("=" * 78)
    n = 1 << 20
    for (q, j) in ((4096, 520192), (4095, 520193)):
        m = n - j                       # agreement size in the fibre picture
        D = d0(q)
        B = n // D
        lf = comb(B - 1, (n // 2) // D) if B >= 1 else 0
        print(f"  q = {q:>5}  D = d0(q) = {D:>5}  B = n/D = {B:>5}  "
              f"C(B-1, floor(k/D)) = 2^{log2(lf):.2f}")
    print()
    s, w = 1 << 20, 4096
    D = d0(w)
    print(f"  at the prize (s = 2^20, w = 4096): D = {D}, s/D = {s//D}, "
          f"so the ITERATED-antipodal count at w = q is C({s//D - 1}, .) --")
    print(f"  the tower has been folded {int(log2(D))} times and only "
          f"{s//D} blocks remain.")
    print(f"  L_fold is therefore poly-sized in the exponent-1 sense ONLY if")
    print(f"  m/D is near 0 or B; at the prize it is C(127,64) = 2^123.17, which")
    print(f"  is exactly the known family --- so the repaired conjecture is")
    print(f"  NOT vacuous at the prize: it still has to beat 2^123.17 vs 2^128.")


if __name__ == "__main__":
    main()
