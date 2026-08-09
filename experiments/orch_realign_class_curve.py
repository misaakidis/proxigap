#!/usr/bin/env python3
"""Realignment: the coset/class family as ONE curve in the paper's own variables.

[ABF26] Theorem 3.15 (from KKH26) constructs, for n = m*s with L = mu_n and
r = ceil(k/m), a word with list C(s,r) at radius delta_min - (rm-k+1)/n.  That is
the same object the corpus banks as the class ceiling ClassCeiling.card_le_choose_d0.

Unified statement.  Let j be the radius, A := n - j the agreement, and
q := n - k - j the number of syndrome conditions.  Put D := d0(q) (least 2-power
exceeding q) and B := n/D (number of blocks).  The whole-block family gives

    Lambda_class(j) = C(B, A/D)         if D | A
                    = C(B-1, floor(A/D)) otherwise (one defect block).

This script computes the full curve, locates the smallest j at which it exceeds
the budget eps*|F|, and checks that the three constructions the corpus records
separately are the same point of this curve.  Every number is derived here.
"""

from math import comb, log2

N_BITS, RHO_NUM, RHO_DEN = 20, 1, 2
N = 1 << N_BITS
K = N * RHO_NUM // RHO_DEN
BUDGET = 128           # log2(eps*|F|) = 256 - 128


def d0(q):
    D = 1
    while D <= q:
        D *= 2
    return D


def lam_class(j, n=N, k=K):
    """Whole-block family size at radius j; None if the shape is degenerate."""
    q = n - k - j
    if q < 0:
        return None
    A = n - j
    D = d0(q)
    if D > n:
        return None
    B = n // D
    if A % D == 0:
        t = A // D
        return comb(B, t) if 0 <= t <= B else None
    t = A // D
    return comb(B - 1, t) if 0 <= t <= B - 1 else None


def main():
    print(f"n = 2^{N_BITS}, k = {K} (rho = {RHO_NUM}/{RHO_DEN}), "
          f"budget = 2^{BUDGET}\n")

    print("=== the curve near the prize grid point ===")
    print(f"{'j':>8} {'q=n-k-j':>9} {'D=d0(q)':>8} {'B=n/D':>7} "
          f"{'A/D':>9} {'log2 Lambda':>12}  verdict")
    for j in range(520188, 520200):
        L = lam_class(j)
        q = N - K - j
        D = d0(q)
        A = N - j
        v = "REFUTES" if (L and log2(L) > BUDGET) else "under budget"
        print(f"{j:>8} {q:>9} {D:>8} {N//D:>7} {A/D:>9.4f} "
              f"{log2(L) if L else float('nan'):>12.2f}  {v}")

    print("\n=== the SMALLEST radius at which the class family refutes ===")
    best = None
    for j in range(400000, K + 1):
        L = lam_class(j)
        if L and log2(L) > BUDGET:
            best = (j, L)
            break
    if best:
        j, L = best
        print(f"  j = {j}   delta = {j/N:.9f}   log2 Lambda = {log2(L):.2f}"
              f"   (over budget by {log2(L)-BUDGET:.2f} bits)")
        print(f"  q = {N-K-j}, D = {d0(N-K-j)}, B = {N//d0(N-K-j)}, "
              f"A = {N-j}, A/D = {(N-j)/d0(N-K-j):.4f}")
    print("  largest radius still UNDER budget, scanning down from there:")
    for j in range(best[0] - 1, best[0] - 4, -1):
        L = lam_class(j)
        print(f"    j = {j}: q = {N-K-j:>5}, D = {d0(N-K-j):>5}, "
              f"log2 Lambda = {log2(L) if L else float('nan'):.2f}")

    print("\n=== the three 'independent' constructions are ONE point ===")
    # (a) subgroup index u = 256, one linear condition (my staircase, c = 1)
    u = 256
    m = N // u
    j_a = N - m * (u * RHO_NUM // RHO_DEN + 1)
    lam_a = comb(u // 2 - 1, u // 4)
    # (b) q = 4096 conditions at the n-scale (the banked class ceiling)
    j_b = N - K - 4096
    lam_b = lam_class(j_b)
    # (c) ABF26 Thm 3.15 shape: n = m*s, r = ceil(k/m), list C(s,r)
    s, mm = 256, N // 256
    r = -(-K // mm)
    j_c = N - r * mm
    lam_c = comb(s, r)
    for lab, jj, ll in (("(a) u=256, one condition ", j_a, lam_a),
                        ("(b) q=4096 class ceiling ", j_b, lam_b),
                        ("(c) ABF Thm 3.15, s=256  ", j_c, lam_c)):
        print(f"  {lab}: j = {jj:>7}, log2 Lambda = {log2(ll):>7.2f}")
    print(f"  (a) and (b) coincide: {j_a == j_b and lam_a == lam_b}")
    print(f"  (c) sits at q = {N-K-j_c} conditions, i.e. the SAME family with"
          f" no condition imposed,")
    print(f"  hence one radius grid-block higher and 2^{log2(lam_c)-log2(lam_a):.2f}"
          f" times larger.")

    print("\n=== ABF26 Thm 3.15 / KKH26 reproduced: list n^c at delta_min - O(1/log n) ===")
    print(f"{'s':>6} {'m':>10} {'n=ms':>12} {'log2 n':>8} {'r':>7} "
          f"{'log2 C(s,r)':>12} {'radius loss':>12} {'x 1/log2 n':>11}")
    for s in (64, 128, 256, 512, 1024):
        for mlog in (6, 10, 14):
            m = 1 << mlog
            n = m * s
            k = n * RHO_NUM // RHO_DEN
            r = -(-k // m)
            loss = (r * m - k + 1) / n
            print(f"{s:>6} {m:>10} {n:>12} {log2(n):>8.1f} {r:>7} "
                  f"{log2(comb(s, r)):>12.2f} {loss:>12.3e} "
                  f"{loss*log2(n):>11.4f}")
    print("  'x 1/log2 n' is the radius loss in units of 1/log2 n --- bounded,")
    print("  which is the Theta(1/log n) shape of Table 1's last row.")


if __name__ == "__main__":
    main()
