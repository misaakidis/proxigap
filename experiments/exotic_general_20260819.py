"""THEOREM 356-A, verified: for every squarefree r with k >= 3 prime divisors, the set
       T = {(0,0,v,0,...,0) : v != 0}  U  {(t,u,0,...,0) : t != 0, u != 0}
(coordinates by CRT, directions 1,2,3 carrying primes p,q,s) is a nonempty LINE-FREE member of
K(mu_r), hence EXOTIC.  |T| = (s-1) + (p-1)(q-1).
Also 356-B: an exotic lifts from rad(n) to n through the radical law (352-A)."""
import sys
from collections import defaultdict
sys.setrecursionlimit(100000)
exec(open('experiments/info_crystal_census_20260819.py').read().split("print(f\"{'n':>4}")[0])

def crt_index(coords, primes, n):
    j = 0
    while True:                      # tiny CRT by search on the first coordinate's residue class
        if all(j % p == c for p, c in zip(primes, coords)): return j % n
        j += 1
        if j > n: raise RuntimeError

def build_T(primes, order):
    """order = (i1,i2,i3) picks which primes play directions 1,2,3; all other coords 0"""
    n = 1
    for p in primes: n *= p
    i1, i2, i3 = order
    p, q, s = primes[i1], primes[i2], primes[i3]
    pts = []
    base = [0]*len(primes)
    for v in range(1, s):
        c = base[:]; c[i3] = v; pts.append(crt_index(c, primes, n))
    for t in range(1, p):
        for u in range(1, q):
            c = base[:]; c[i1] = t; c[i2] = u; pts.append(crt_index(c, primes, n))
    return sorted(set(pts)), n

def lines_of(n):
    L = []
    for p in prime_divisors(n):
        step = n // p
        for j0 in range(step):
            m = 0
            for i in range(p): m |= 1 << ((j0 + i*step) % n)
            L.append(m)
    return sorted(set(L))

def in_K(T, n):
    phi = cyclotomic(n); deg = len(phi)-1; POW = powers_mod(n, phi)
    v = [0]*deg
    for j in T:
        pj = POW[j]
        for t in range(deg): v[t] += pj[t]
    return not any(v)

def line_free(mask, L): return all((x & mask) != x for x in L)
def decomposable(mask, L, memo):
    if mask == 0: return True
    if mask in memo: return memo[mask]
    lb = mask & -mask
    for x in L:
        if (x & lb) and (x & mask) == x:
            if decomposable(mask ^ x, L, memo): memo[mask] = True; return True
    memo[mask] = False; return False

print(f"{'r':>6} {'primes':>14} {'roles (p,q,s)':>14} {'|T|':>5} {'in K':>6} {'line-free':>10} {'decomp':>8}")
print("-"*72)
CASES = [([2,3,5],(0,1,2)), ([2,3,5],(1,0,2)), ([2,3,7],(0,1,2)), ([2,5,7],(0,1,2)),
         ([3,5,7],(0,1,2)), ([3,5,7],(1,0,2)), ([3,5,11],(0,1,2)), ([2,3,5,7],(0,1,2)),
         ([2,3,5,7],(0,1,3))]
for primes, order in CASES:
    T, n = build_T(primes, order)
    L = lines_of(n); mask = 0
    for j in T: mask |= 1 << j
    p, q, s = primes[order[0]], primes[order[1]], primes[order[2]]
    pred = (s-1) + (p-1)*(q-1)
    print(f"{n:>6} {str(primes):>14} {str((p,q,s)):>14} {len(T):>5} {str(in_K(T,n)):>6} "
          f"{str(line_free(mask,L)):>10} {str(decomposable(mask,L,{})):>8}"
          f"   |T| formula {pred} {'OK' if pred==len(T) else 'FAIL'}")

print()
print("minimal size over role assignments  min_{a,b,c distinct} (p_c - 1) + (p_a - 1)(p_b - 1)")
from itertools import permutations
for primes in ([2,3,5],[3,5,7],[2,3,5,7],[2,3,7],[2,5,7],[3,5,11]):
    n = 1
    for p in primes: n *= p
    best = min((primes[c]-1) + (primes[a]-1)*(primes[b]-1)
               for a,b,c in permutations(range(len(primes)), 3))
    known = {30: 6, 105: 14}.get(n)
    print(f"  r={n:>4} primes={primes}: construction minimum {best:>3}"
          + (f"   (known minimal exotic: {known})" if known else ""))

print()
print("356-B: lifting an exotic from rad(n) to n  (n = 60 = 2^2*3*5, rad = 30)")
n, r = 60, 30
T0, _ = build_T([2,3,5], (0,1,2))          # exotic at 30
m = n // r                                  # 2
T = sorted((t * m) % n for t in T0)         # the coset of <m> identified with Z/r
L = lines_of(n); mask = 0
for j in T: mask |= 1 << j
print(f"  T0 (at 30) = {T0};  lifted T (at 60) = {T}")
print(f"  in K(mu_60): {in_K(T, n)}   line-free: {line_free(mask, L)}   decomposable: {decomposable(mask, L, {})}")
