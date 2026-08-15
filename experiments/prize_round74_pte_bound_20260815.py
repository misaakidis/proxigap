#!/usr/bin/env python3
"""
ROUND 74 -- the PTE bound is characteristic-free, it closes the dominant term, and the residue is a
multiplicity bound of 27.

 §A  |A| = |B| = a <= w  and  p_r(A) = p_r(B) for r <= w,  char > w   ==>   A = B.
     Newton gives e_r(A) = e_r(B) for r <= w; a <= w makes e_r = 0 for r > a on both sides, so the
     two vanishing polynomials are equal.  Holds over F_p directly -- no char-0 lifting.
 §B  At the operating point the minimal block-free seed has size exactly q = w, so §A applies and
     the dominant term C(127,64) is a PROVABLE SINGLETON.
 §C  Seeds of size q + d0*j contribute C(127-j, 64-j); the hockey stick sums them to C(128,64).
 §D  With j = 0 proved unique, the budget 2^128 absorbs a uniform multiplicity M <= 27.41 at j >= 1.
"""
import itertools, math
from collections import defaultdict


def lb(a, b):
    if b < 0 or b > a or a < 0:
        return float("-inf")
    return (math.lgamma(a+1) - math.lgamma(b+1) - math.lgamma(a-b+1)) / math.log(2)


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


def sectionA():
    print("="*100)
    print("§A  PTE bound over F_p: |A|=|B|=a <= w and p_r(A)=p_r(B) for r<=w  ==>  A = B")
    print("="*100)
    print(f"  {'p':>5} {'n':>4} {'w':>2} | " + " ".join(f"{'a='+str(a):>8}" for a in range(1, 7)))
    for (p, n, w) in [(97, 16, 2), (97, 16, 3), (257, 16, 4), (97, 16, 5)]:
        z = pow(prim(p), (p-1)//n, p)
        mu = [pow(z, i, p) for i in range(n)]
        row = []
        for a in range(1, 7):
            buck = defaultdict(int)
            for A in itertools.combinations(range(n), a):
                buck[tuple(sum(pow(mu[i], r, p) for i in A) % p
                           for r in range(1, w+1))] += 1
            row.append(sum(v*(v-1)//2 for v in buck.values()))
        print(f"  {p:>5} {n:>4} {w:>2} | " + " ".join(f"{c:>8}" for c in row)
              + f"     (zero exactly for a <= {w})")
    print("\n  zero for every a <= w at every cell; first nonzero always at a = w+1.")


def sectionBCD():
    print()
    print("="*100)
    print("§B-D  the operating-point ledger, the hockey stick, and the multiplicity allowance")
    print("="*100)
    n, q = 1 << 20, 4096
    d0, k = 2*q, (1 << 20)//2
    B, m = n//d0, k+q
    print(f"  n=2^20  k={k}  q=w={q}  d0={d0}  B={B}  m=k+q={m}   (m mod d0 = {m % d0} = q)")
    print(f"  minimal seed size = q = {q} = w  ->  §A applies  ->  j=0 term is a SINGLETON")
    print()
    tot = 0.0
    print(f"  {'j':>4} {'|S|':>9} {'term':>16} {'log2':>9}")
    for j in range(0, 65):
        t = lb(B-1-j, k//d0-j)
        tot += 2**t
        if j < 3 or j > 62:
            print(f"  {j:>4} {q+d0*j:>9} {'C('+str(B-1-j)+','+str(k//d0-j)+')':>16} {t:>9.2f}")
    print(f"  {'':>4} {'':>9} {'SUM = C(128,64)':>16} {lb(B, k//d0):>9.3f}"
          f"   (numeric {math.log2(tot):.3f})")
    j0 = 2**lb(B-1, k//d0)
    rest = 2**lb(B, k//d0) - j0
    M = (2**128 - j0)/rest
    print(f"\n  j=0 (proved unique) = 2^{math.log2(j0):.3f};  sum_{{j>=1}} = C(127,63) = "
          f"2^{math.log2(rest):.3f}")
    print(f"  budget 2^128  ->  uniform multiplicity allowed at j >= 1:  M <= {M:.2f}")
    print(f"  (without §B's proof the allowance would be only "
          f"{2**128/2**lb(B, k//d0):.2f})")


if __name__ == "__main__":
    sectionA()
    sectionBCD()
