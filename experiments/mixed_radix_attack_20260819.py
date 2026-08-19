"""TEST of 358-C's fenced claim: does a 3-smooth domain's larger crystal actually REALIZE as a
larger attack (list), exactly as the antipodal family does on a 2-power domain?

Setup (rung 1): L = mu_n, k = r-1, word w(x) = x^r.  A codeword c (deg < k) agrees with w on S
(|S| = r) iff the interpolant x^r - V_S(x) has degree < k = r-1, i.e. iff e_1(S) = 0.  And w - c
has degree exactly r, so agreement can never exceed r.  Hence
        |Lambda(w, agreement >= r)|  =  #{S : |S| = r, sum(S) = 0}  =  [x^r] K_n(x),
with all codewords DISTINCT.  Verified below against the actual field arithmetic."""
from itertools import combinations
from math import comb

def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d, s = x-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        y = pow(a, d, x)
        if y in (1, x-1): continue
        for _ in range(s-1):
            y = y*y % x
            if y == x-1: break
        else: return False
    return True

def find_p(n, lo=10**6):
    k = lo // n + 1
    while True:
        p = k*n + 1
        if is_prime(p): return p
        k += 1

def domain(n, p):
    g = 2
    while True:
        a = pow(g, (p-1)//n, p)
        if all(pow(a, n//q, p) != 1 for q in set(f for f in range(2, n+1) if n % f == 0 and is_prime(f))):
            return [pow(a, i, p) for i in range(n)]
        g += 1

def vanishing_coeffs(S, p):
    """coefficients of prod_{x in S}(X - x), low..high"""
    c = [1]
    for x in S:
        nc = [0]*(len(c)+1)
        for i, v in enumerate(c):
            nc[i+1] = (nc[i+1] + v) % p
            nc[i]   = (nc[i] - v*x) % p
        c = nc
    return c

print(f"{'n':>4} {'r':>3} {'k':>3} {'p':>9} {'|Lambda| measured':>18} {'[x^r] K_n':>11} "
      f"{'antipodal C(n/2,r/2)':>21} {'gain':>7}")
print("-"*88)
K6 = [1,0,3,2,3,0,1]
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: c[i+j]+=x*y
    return c
def polypow(a,k):
    r=[1]
    for _ in range(k): r=polymul(r,a)
    return r
def crystal_coeff(n, r):
    if n % 6 == 0: e = polypow(K6, n//6)
    elif n % 2 == 0 and n % 3: e = [comb(n//2, i//2) if i%2==0 else 0 for i in range(n+1)]
    elif n % 3 == 0 and n % 2: e = polypow([1,0,0,1], n//3)
    else: return None
    return e[r] if r < len(e) else 0

for (n, r) in [(12,6), (16,8), (18,8), (18,9), (18,10)]:
    k = r - 1
    p = find_p(n)
    L = domain(n, p)
    good, codewords = 0, set()
    for S in combinations(L, r):
        if sum(S) % p: continue
        c = vanishing_coeffs(S, p)                 # V_S, degree r
        # interpolant of w on S is x^r - V_S  ->  coefficients -c[0..r-1]
        poly = tuple((-c[i]) % p for i in range(r))
        assert all(poly[i] == 0 for i in range(k, r)), "degree bound violated"
        good += 1; codewords.add(poly)
    anti = comb(n//2, r//2) if r % 2 == 0 else 0
    pred = crystal_coeff(n, r)
    print(f"{n:>4} {r:>3} {k:>3} {p:>9} {len(codewords):>18} {pred:>11} {anti:>21} "
          f"{len(codewords)/anti if anti else float('inf'):>7.3f}"
          + ("  OK" if len(codewords) == good == pred else "  MISMATCH"))

print()
print("n = 24 (2^3*3), r = 12, k = 11 -- counted from the proved enumerator (2.7M subsets):")
print(f"   [x^12] K_24 = {crystal_coeff(24,12)}   antipodal C(12,6) = {comb(12,6)}   "
      f"gain {crystal_coeff(24,12)/comb(12,6):.3f}")
