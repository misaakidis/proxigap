#!/usr/bin/env python3
"""THE UPWARD DIRECTION FOR GAP.MUNIFORM: L^2 gives a sup bound at EVERY m.

GAP.MUNIFORM: "Conj:SA is m=3 and C1 needs m = 4j up to Theta(n). There is NO transport
theorem in m anywhere in the corpus; monotonicity in w and complement duality m <-> n-m
both fail to move m upward."  Holder (HOLDER.IS.A.TRANSPORT...) transports DOWNWARD only.
The L^2 decomposition transports UPWARD, and it does so at every m.

THE TRANSPORT, one line.  For any m, since a max is dominated by an L^2 norm,
        max_z N_m(z)  <=  sqrt( sum_z N_m(z)^2 )
and sum_z N_m(z)^2 = #{ordered pairs (A,B) of m-subsets with equal syndrome}
                   = C(n,m)            [the diagonal A = B]
                   + (collisions),     annealed prediction C(n,m)^2 / p^2 .
So R13 AT m GIVES A SUP BOUND AT m.  This is exactly the reverse of the conic's failure:
the conic produced a sup where L^2 was needed; here L^2 is the natural object and the sup
follows from it.  At the prize (n = 2^20, p ~ n^2, m = 8) the prediction is
        max_z N_8 <= sqrt(C(n,8) + C(n,8)^2/p^2) ~ C(n,8)/p ~ n^6/8!  =  poly(n),
which is the SHAPE TARGET.N8 asks for.

FIRST, A CORRECTION I OWE.  HOLDER.IS.A.TRANSPORT... states that Exc_K = O(n^K) at ANY
single K >= 4 implies Conj:SA.  The n-exponent computation there is right, but it ASSUMED
M_K = K! n^K.  That assumption is FALSE for K >= 5: the annealed collision term is
n^{2K}/p^2 ~ n^{2K-4}, and n^{2K-4} > K! n^K once 2K-4 > K, i.e. K > 4.  So the Gaussian
law can hold only for K <= 4, the crossover is AT K = 4, and Holder is usable ONLY at
K = 4.  Redoing the exponent with the true law M_K = n^{2K-4} gives
        2(K-3)/(K-2) + (2K-4)/(K-2) = (4K-10)/(K-2)
which is 3 at K=4 but 3.33 at K=5, 3.5 at K=6, and -> 4 as K -> infinity: WORSE THAN 3,
hence useless.  Part (A) below measures the moment law to settle this.

PART (A) tests M_m / (m! n^m): should be ~1 for m <= 4 and GROW like n^{m-4}/m! after.
PART (B) tests the upward transport: is sum_z N_m(z)^2 the annealed value, and how loose
is the resulting sup bound, at m = 3..8?

BIT-GAIN ON harith: ZERO.  A transport theorem plus a correction; no bound is proved.
"""
import itertools, sys
import numpy as np
from math import comb, factorial

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5)+1))
def legal(n, k):
    out, p = [], n*n
    while len(out) < k and p <= 4*n*n:
        if p % n == 1 and isprime(p): out.append(p)
        p += 1
    return out
def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = [pow(z, j, p) for j in range(n)]
            if len(set(xs)) == n: return xs
    raise RuntimeError

def partitions(m, mx=None):
    if mx is None: mx = m
    if m == 0: yield []
    for k in range(min(m, mx), 0, -1):
        for rest in partitions(m-k, k):
            yield [k] + rest

def D_m(n, m):
    """sum over m-multisets from n symbols of (#orderings)^2, exact, by partition type."""
    tot = 0
    for lam in partitions(m):
        r = len(lam)
        if r > n: continue
        mult = {}
        for part in lam: mult[part] = mult.get(part, 0) + 1
        ways = 1
        for i in range(r): ways *= (n - i)
        for a in mult.values(): ways //= factorial(a)
        ordr = factorial(m)
        for part in lam: ordr //= factorial(part)
        tot += ways * ordr * ordr
    return tot

def moments(n, p, kmax):
    xs = np.array(mun(n, p), dtype=np.int64); x2 = (xs*xs) % p
    E = np.exp(2j*np.pi*np.arange(p)/p)
    acc = np.zeros(kmax+1); f = np.empty(p, dtype=np.complex128)
    for v in range(p):
        f[:] = 0
        np.add.at(f, xs, E[(int(v)*x2) % p])
        A2 = np.abs(np.fft.fft(f))**2
        t = np.ones_like(A2)
        for k in range(1, kmax+1):
            t = t*A2; acc[k] += t.sum()
    return [acc[k]/p**2 for k in range(1, kmax+1)]

print("="*100)
print("(A) THE MOMENT LAW: is M_m ~ m! n^m (Gaussian) or ~ n^{2m-4} (annealed collisions)?")
print("="*100)
for n in (8, 16, 32):
    p = legal(n, 1)[0]
    M = moments(n, p, 8)
    print(f"\n n={n} p={p}   (D_m exact; annealed = (n^{{2m}} - D_m)/p^2)")
    print(f"   {'m':>3} {'M_m':>18} {'m! n^m':>16} {'M/m!n^m':>9} {'D_m':>16}"
          f" {'annealed':>16} {'D+ann':>16} {'M/(D+ann)':>10}")
    for m in range(2, 9):
        dm = D_m(n, m); ann = (n**(2*m) - dm)/p**2; g = factorial(m)*n**m
        print(f"   {m:>3} {M[m-1]:>18.1f} {g:>16} {M[m-1]/g:>9.4f} {dm:>16}"
              f" {ann:>16.1f} {dm+ann:>16.1f} {M[m-1]/(dm+ann):>10.4f}")
    sys.stdout.flush()

print("\n" + "="*100)
print("(B) UPWARD TRANSPORT: max_z N_m(z) <= sqrt(sum_z N_m(z)^2), and is sum N^2 annealed?")
print("="*100)
for n in (8, 16):
    p = legal(n, 1)[0]
    xs = mun(n, p); x2 = [(v*v) % p for v in xs]
    print(f"\n n={n} p={p}")
    print(f"   {'m':>3} {'C(n,m)':>9} {'sum N^2':>10} {'annealed':>10} {'ratio':>7}"
          f" {'max_z N':>8} {'sqrt(sumN2)':>12} {'looseness':>10}")
    for m in range(3, min(9, n)):
        H = {}
        for S in itertools.combinations(range(n), m):
            k = (sum(xs[j] for j in S) % p, sum(x2[j] for j in S) % p)
            H[k] = H.get(k, 0) + 1
        cn = comb(n, m)
        s2 = sum(v*v for v in H.values())
        ann = cn + cn*cn/p**2
        mx = max(H.values())
        print(f"   {m:>3} {cn:>9} {s2:>10} {ann:>10.1f} {s2/ann:>7.3f}"
              f" {mx:>8} {s2**0.5:>12.2f} {s2**0.5/mx:>10.3f}")
    sys.stdout.flush()
print("\nIf (A) shows M_m/(m!n^m) leaving 1 after m=4, only K=4 is Holder-usable.")
print("If (B) shows sum N^2 tracking the annealed value at every m, the sup bound")
print("max_z N_m <= sqrt(C(n,m) + C(n,m)^2/p^2) holds at every m -- the UPWARD transport.")
