#!/usr/bin/env python3
r"""ATTACK ON THE STEP (DERIVATION Sec 5.3b).

REDUCTION CHAIN (all elementary, see the md):
  tube codeword w with witness gamma and agreement set A
    <=> the vanishing polynomial z_A(x) = prod_{a in A}(x-a) has its coefficients in
        degrees k..|A|-1 all zero
    <=> (Newton, char p > |A|)  the power sums vanish:  sum_{a in A} a^i = 0, i = 1..h,
        where h := |A| - k
    <=> (A subset of mu_n, so a^i is a character)  the DFT of the indicator vanishes:
        Ahat(1) = ... = Ahat(h) = 0.

So THE STEP is a statement about subsets of mu_n = Z/2^b whose first h Fourier
coefficients vanish.  This script:

  (1) PROVES-BY-EXHAUSTION the characteristic-zero rigidity theorem
        Ahat(i) = 0 in C for i = 1..h   <=>   A is a union of cosets of the subgroup of
        order M = 2^{nu+1}, where 2^nu <= h < 2^{nu+1},
      hence the char-0 solution count of size j is exactly C(n/M, j/M).
      (Proof in the md is 5 lines: {zeta^e}_{e<n/2} is a Z-basis of Z[zeta_{2^b}] and
       zeta^{n/2} = -1, so Ahat(1)=0 iff A = A + n/2; then descend.)

  (2) MEASURES THE RESIDUAL GAP: over F_p the condition is only Ahat(i) = 0 (mod p), so
      there are extra "accidental" solutions.  We count them exactly and compare with the
      annealed prediction C(n,j)/p^h.  THE STEP IS PROVED once accidental solutions are
      shown to be O(poly * max(1, annealed)) -- this script measures whether that holds.
"""
import itertools
from math import comb, gcd
import sys


# ---------------------------------------------------------------- char 0, exact
def char0_vanishes(A, n, h):
    """Sum_{a in A} zeta^{i a} == 0 in Z[zeta_n] for i = 1..h?   n = 2^b.

    Z[zeta_n] has Z-basis {zeta^e : e < n/2} with zeta^{n/2} = -1, so reducing the
    exponent vector mod (x^{n/2} + 1) and testing zero is exact integer arithmetic.
    """
    half = n // 2
    for i in range(1, h + 1):
        c = [0] * half
        for a in A:
            e = (i * a) % n
            if e < half:
                c[e] += 1
            else:
                c[e - half] -= 1
        if any(c):
            return False
    return True


def is_coset_union(A, n, M):
    """Is A a union of cosets of the order-M subgroup (n/M)Z/n, i.e. A + n/M == A?"""
    S = set(A)
    step = n // M
    return all(((a + step) % n) in S for a in A)


def max_coset_order(A, n):
    """Largest M = 2^t with A a union of cosets of the order-M subgroup."""
    M = 1
    while M * 2 <= n and is_coset_union(A, n, M * 2):
        M *= 2
    return M


# ---------------------------------------------------------------- char p
def charp_vanishes(A, n, h, p, w):
    for i in range(1, h + 1):
        s = 0
        for a in A:
            s += pow(w, (i * a) % n, p)
        if s % p:
            return False
    return True


def primitive_root(q):
    m, fac = q - 1, []
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def main():
    n = 16
    print(f"=== (1) CHAR-0 RIGIDITY, EXHAUSTIVE OVER ALL 2^{n} SUBSETS OF Z/{n} ===")
    print("predicted: solutions for parameter h are EXACTLY the unions of cosets of the")
    print("subgroup of order M = 2^{nu+1}, 2^nu <= h < 2^{nu+1}\n")
    print(f"  {'h':>3} {'M pred':>7} {'#char0 sols':>12} {'#coset-unions':>14} {'match':>6}"
          f"  {'sizes j -> count':>20}")
    allsub = []
    for j in range(n + 1):
        for A in itertools.combinations(range(n), j):
            allsub.append(A)
    for h in range(1, 9):
        nu = h.bit_length() - 1
        M = 2 ** (nu + 1)
        sols = [A for A in allsub if A and char0_vanishes(A, n, h)]
        cosets = [A for A in allsub if A and is_coset_union(A, n, M)]
        bysize = {}
        for A in sols:
            bysize[len(A)] = bysize.get(len(A), 0) + 1
        pred = {j: comb(n // M, j // M) for j in sorted(bysize)}
        ok = (sorted(sols) == sorted(cosets)) and (bysize == pred)
        print(f"  {h:>3} {M:>7} {len(sols):>12} {len(cosets):>14} {'YES' if ok else 'NO':>6}"
              f"   {dict(sorted(bysize.items()))}")
        if not ok:
            print(f"      predicted per size: {pred}")

    print("\n=== (2) THE RESIDUAL GAP: accidental solutions over F_p ===")
    print("char-p asks Ahat(i) = 0 (mod p) only.  Extra solutions = 'accidental'.")
    print("annealed prediction for the accidental count: C(n,j) / p^h\n")
    for p in (17, 97, 193, 1153):
        w = pow(primitive_root(p), (p - 1) // n, p)
        print(f"  --- p = {p}  (w of order {n})")
        print(f"     {'h':>3} {'j':>3} {'char0':>7} {'charp':>7} {'accid':>7}"
              f" {'annealed C(n,j)/p^h':>21}")
        for h in (1, 2, 3, 4, 7):
            for j in (4, 6, 8, 10, 12):
                sols_p = [A for A in allsub if len(A) == j and charp_vanishes(A, n, h, p, w)]
                sols_0 = [A for A in sols_p if char0_vanishes(A, n, h)]
                acc = len(sols_p) - len(sols_0)
                ann = comb(n, j) / p ** h
                print(f"     {h:>3} {j:>3} {len(sols_0):>7} {len(sols_p):>7} {acc:>7}"
                      f" {ann:>21.4g}")
            print()


if __name__ == "__main__":
    main()
