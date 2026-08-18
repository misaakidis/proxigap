"""ROUND 319. The all-words quantifier, as a MAX-FIBRE problem, tested exhaustively at n=16.

A codeword agrees with w on S (|S| = s > k) iff w - c vanishes on S, i.e. w = Z_S*g + c with
deg g <= n-1-s and deg c < k. Solving triangularly from the top determines g from (S, w); what
remains are  s - (n-s) ... concretely  s - k  residual conditions, the first two of which are
      e_1(S) = lambda,   e_2(S) = nu
(the x^{k+1}, x^k coefficient matches). So

      |Lambda(w)|  =  # { S : |S| = s, e_1(S) = lambda, e_2(S) = nu }

and THE ALL-WORDS QUANTIFIER IS  max over (lambda,nu) of the fibre of  S |-> (e_1(S), e_2(S)).

Claim under test: two subsets lie in the same fibre iff their signed difference is a VANISHING
SUM of n-th roots of unity mod p -- i.e. a ternary vector of the relation lattice. In
characteristic zero 281-A/B forces those to be antipodally symmetric, so the fibre is contained
in the cube of antipodal-pair swaps.
"""
from itertools import combinations
from collections import Counter
import math, sys

def order_elt(p, n):
    g = 2
    while True:
        a = pow(g, (p-1)//n, p)
        if pow(a, n//2, p) != 1: return a
        g += 1

def fibres(n, p, s):
    a = order_elt(p, n)
    pts = [pow(a, i, p) for i in range(n)]
    cnt = Counter()
    for S in combinations(range(n), s):
        e1 = sum(pts[i] for i in S) % p
        e2 = 0
        for x in range(len(S)):
            for y in range(x+1, len(S)):
                e2 += pts[S[x]]*pts[S[y]]
        cnt[(e1, e2 % p)] += 1
    return cnt, pts

def antipodal_prediction(n, s):
    """subsets that are unions of s/2 full antipodal pairs (these all have e_1 = 0)"""
    if s % 2: return 0
    from math import comb
    return comb(n//2, s//2)

if __name__ == "__main__":
    n, k = 16, 8
    from math import comb
    print(f"n={n} k={k}. rung a = s-k-... ; s = agreement.  C(16,s) subsets, fibre of (e1,e2).\n")
    print(f"{'p':>7}{'s':>4}{'C(n,s)':>9}{'avg=C/p^2':>12}{'MAX FIBRE':>11}"
          f"{'#full-pair sets':>17}{'sqrt(C)':>9}{'top fibre keys'}")
    for p in (17, 97, 1153, 12289):
        if (p-1) % n: continue
        for s in (9, 10, 11):
            cnt, pts = fibres(n, p, s)
            C = comb(n, s)
            mx = max(cnt.values())
            top = [k_ for k_, v in cnt.items() if v == mx][:2]
            print(f"{p:>7}{s:>4}{C:>9}{C/p**2:>12.4f}{mx:>11}"
                  f"{antipodal_prediction(n,s):>17}{math.sqrt(C):>9.1f}  {top}")
        print()
