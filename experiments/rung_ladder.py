#!/usr/bin/env python3
"""Reconcile the coset staircase against the Shangguan-Tamo rung ladder.

ROUTES.md R2 states that at rho = 1/2 the grand list challenge for mu_{2^20}
IS the single statement "ST20 rung 127 holds", that rung 128 is already known
false, that 127 is "the last conceivably-true rung", and that "the budget
2^128 is irrelevant -- the prize is a radius question, not a counting question".

This script checks that against the paper's OWN Corollary C.7 (the antipodal
family), evaluated at every dyadic s, not only at the s that maximises radius.

  rung ell "holds" (= the evaluation configuration attains the generalized
  Singleton bound at ell) means |Lambda(C, delta)| <= ell for every grid point
  j = delta*n with floor((ell+1)j/ell) <= n-k, i.e. j <= floor((n-k+1)*ell/(ell+1)).

  Cor C.7 at s (even), r = rho*s + 1 odd, q = 1: window (r-2)m < k <= rm with
  m = n/s, radius 1 - r/s, list C(s/2 - 1, (r-1)/2).

A family with count > ell sitting at j <= j_ell refutes rung ell.
"""
from math import comb, log2

n, k = 2**20, 2**19
rho = k / n
NK1 = n - k + 1


def j_rung(ell):
    """largest grid point rung `ell` covers"""
    return (NK1 * ell) // (ell + 1)


def antipodal(s):
    """Cor C.7 at block size s: (radius grid point j, list size), or None."""
    m = n // s
    r = int(rho * s) + 1
    if not ((r - 2) * m < k <= r * m):
        return None
    j = n - r * m                      # radius 1 - r/s, times n
    cnt = comb(s // 2 - 1, (r - 1) // 2) if r % 2 else comb(s // 2, r // 2)
    return j, cnt


def main():
    print(f"n=2^20  k=2^19  rho=1/2   n-k+1 = {NK1}\n")
    print(f"{'s':>8} {'m':>8} {'r':>7} {'j (radius)':>11} {'log2 list':>10} "
          f"{'min rung it reaches':>19} {'rungs refuted':>22}")
    killed = []
    for e in range(3, 21):
        s = 2**e
        a = antipodal(s)
        if a is None:
            continue
        j, cnt = a
        ell = 1                        # least ell with j_rung(ell) >= j
        while j_rung(ell) < j:
            ell += 1
        hi = cnt - 1                   # refutes ell' for ell <= ell' < cnt
        rng = (f"[{ell}, 2^{log2(hi):.1f}]" if hi >= ell
               else "none (count <= rung)")
        if hi >= ell:
            killed.append((ell, hi))
        print(f"{s:>8} {n//s:>8} {int(rho*s)+1:>7} {j:>11} {log2(cnt):>10.2f} "
              f"{ell:>19} {rng:>22}")

    lo = min(a for a, _ in killed)
    hi = max(b for _, b in killed)
    # contiguity check
    cov, cur = True, lo - 1
    for a, b in sorted(killed):
        if a > cur + 1:
            cov = False
        cur = max(cur, b)
    print(f"\nunion of refuted rungs: [{lo}, 2^{log2(hi):.2f}]  contiguous: {cov}")
    print(f"largest surviving rung from this family: {lo - 1}")

    print("\nthe two rungs ROUTES R2 names:")
    for ell in (127, 128):
        print(f"  rung {ell}: covers j <= {j_rung(ell)};  "
              f"antipodal s=256 sits at j = {antipodal(256)[0]} with "
              f"2^{log2(antipodal(256)[1]):.2f} codewords  -> "
              f"{'REFUTED' if antipodal(256)[0] <= j_rung(ell) and antipodal(256)[1] > ell else 'survives'}")

    print("\nprize criterion is the BUDGET, not the rung:")
    j, cnt = antipodal(256)
    print(f"  at j = {j}: list 2^{log2(cnt):.2f} vs budget 2^128 -> "
          f"{'under (delta* survives)' if cnt <= 2**128 else 'OVER'}, "
          f"slack {128 - log2(cnt):.2f} bits")


if __name__ == "__main__":
    main()
