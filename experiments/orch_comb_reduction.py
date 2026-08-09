"""The comb reduction: char-0 fibres of S -> sum_{a in S} a on m-subsets of mu_{n'}.

The prize's coset family at j = 520192 is f_S = W - P_S, where W(Y) is monic of
degree 129 in Y = X^4096 and P_S(Y) = prod_{a in S}(Y - a) over 129 coset labels
a in mu_256.  deg_X f_S < k = 4096*128 forces the Y^129 and Y^128 coefficients to
cancel, i.e. sum_{a in S} a fixed.  So the family size is exactly

    max_sigma #{ S subset mu_256 : |S| = 129, sum_{a in S} a = sigma }

-- a harith instance at (n', m', q') = (256, 129, 1).

CHAR-0 SOLUTION.  zeta^{n'/2} = -1 and {zeta^0..zeta^{n'/2-1}} is a Z-basis, so
the sum depends only on the SINGLY OCCUPIED antipodal pairs and their signs, and
determines them.  Full and empty pairs are free.  With t singly-occupied pairs
(t = m mod 2) the fibre is C(n'/2 - t, (m-t)/2), maximised at the smallest t.
"""
from itertools import combinations
from math import comb

def brute(nn, m):
    half = nn // 2
    fib = {}
    for S in combinations(range(nn), m):
        v = [0]*half
        for j in S:
            if j < half: v[j] += 1
            else:        v[j-half] -= 1
        k = tuple(v)
        fib[k] = fib.get(k, 0) + 1
    return max(fib.values())

def formula(nn, m):
    half = nn // 2
    return max(comb(half - t, (m - t)//2)
               for t in range(m % 2, min(m, half) + 1, 2)
               if 0 <= (m - t)//2 <= half - t)

print(f"{'n_prime':>8} {'m':>3} {'brute':>8} {'formula':>8}  match")
bad = 0
for nn in (8, 16):
    for m in range(1, nn):
        b, f = brute(nn, m), formula(nn, m)
        bad += (b != f)
        print(f"{nn:>8} {m:>3} {b:>8} {f:>8}  {'YES' if b == f else 'NO'}")
print(f"\nmismatches: {bad}")

print("\nAT THE PRIZE:  n' = 256 coset labels, m = 129 cosets, j = 2^20 - 4096*129 = 520192")
from math import log2, lgamma
L2 = 0.6931471805599453
def lg2C(n,k): return (lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1))/L2
for t in (1,3,5,7):
    print(f"  t={t}: C({128-t},{(129-t)//2}) = 2^{lg2C(128-t,(129-t)//2):.2f}")
print(f"  MAXIMUM = C(127,64) = 2^{lg2C(127,64):.2f}   (EXACT char-0 optimum)")
print(f"  prize ceiling 2^128 -> falsifier needs {2**(128-lg2C(127,64)):.1f}x,")
print(f"  i.e. about {128-lg2C(127,64):.1f} bits ~ 5 independent sporadic relations.")
print(f"  annealed count of zero-sum subsets of mu_256 = 2^256/p > 1 since p < 2^256:")
print(f"  THE SAME KNIFE EDGE, ONE LEVEL DOWN.")
