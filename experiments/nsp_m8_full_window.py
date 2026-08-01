#!/usr/bin/env python3
"""N_sp(n,8,p) over full prime windows -- TARGET.N8's actual quantity.

WHY THIS IS THE RIGHT QUANTITY.  The z = 0 fibre satisfies the banked identity
G(0,0) = Lambda_0 + sum|O|, and the enumeration at (n,m) = (32,8) showed the sporadic part
is EXACTLY ONE FREE DILATION ORBIT (size 32, trivial stabiliser) at p = 1153 and again at
p = 1217 -- while the 32 CONFIGURATIONS THEMSELVES ARE DISJOINT between the two primes.
So N_sp := (G(0,0) - Lambda_0)/n is p-dependent in membership but was 1 at both.  And
since TARGET.N8's sup is attained at z = 0 (32 at z=0 beats 25 at z != 0 after block
removal), max_z N_8(z) = Lambda_0 + n*N_sp with Lambda_0 = C(n/4,2) = O(n^2).

        THEREFORE  max_z N_8 <= poly(n)  <==>  N_sp(n,8,p) <= poly(n).

That is exactly the form the corpus already closed at m = 4 (N_sp(n,4,p) <= (n-3)/12).
This measures the m = 8 rung across complete windows.

METHOD: meet in the middle on the index set.  Hash every subset of the lower half by
(size, p_1, p_2) and look up the complement from the upper half -- 2*2^{n/2} subset
evaluations per prime, so a full window is seconds, with no C(n,8) enumeration.
Dilation is index translation mod n, so orbit sizes and stabilisers are combinatorial.
"""
import itertools, sys
from math import comb

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5)+1))
def window(n): return [p for p in range(n*n, 4*n*n+1) if p % n == 1 and isprime(p)]
def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = [pow(z, j, p) for j in range(n)]
            if len(set(xs)) == n: return xs
    raise RuntimeError

def zero_fibre(n, m, p):
    xs = mun(n, p); x2 = [(v*v) % p for v in xs]
    h = n//2
    tab = {}
    for k in range(m+1):
        for S in itertools.combinations(range(h), k):
            key = (k, sum(xs[j] for j in S) % p, sum(x2[j] for j in S) % p)
            tab.setdefault(key, []).append(S)
    out = []
    for k in range(m+1):
        for S in itertools.combinations(range(h, n), k):
            s1 = sum(xs[j] for j in S) % p; s2 = sum(x2[j] for j in S) % p
            for T in tab.get((m-k, (-s1) % p, (-s2) % p), ()):
                out.append(tuple(sorted(T+S)))
    return sorted(set(out))

def mu4_unions(n):
    st = n//4
    cos = [frozenset((a+k*st) % n for k in range(4)) for a in range(st)]
    return {tuple(sorted(a | b)) for a, b in itertools.combinations(cos, 2)}

def orbit_profile(sets, n):
    rem = set(sets); prof = []
    while rem:
        S = min(rem)
        orb = {tuple(sorted((j+t) % n for j in S)) for t in range(n)}
        prof.append(len(orb)); rem -= orb
    return sorted(prof)

if __name__ == "__main__":
    m = 8
    for n in (16, 32):
        W = window(n); L0 = comb(n//4, 2); BU = mu4_unions(n)
        print(f"\nn = {n}, m = {m}: Lambda_0 = C(n/4,2) = {L0}, full window {len(W)} primes")
        print(f"   {'p':>7} {'G(0,0)':>7} {'sporadic':>9} {'N_sp':>6} {'orbit sizes':>18}"
              f" {'all free?':>9} {'blockfree?':>11}")
        vals = []
        for p in W:
            F = zero_fibre(n, m, p)
            spor = [S for S in F if S not in BU]
            prof = orbit_profile(spor, n)
            nsp = len(spor)/n
            cos = [frozenset((a+(n//4)*k) % n for k in range(4)) for a in range(n//4)]
            bf = not any(any(c <= set(S) for c in cos) for S in spor)
            vals.append(nsp)
            print(f"   {p:>7} {len(F):>7} {len(spor):>9} {nsp:>6.2f} {str(prof):>18}"
                  f" {str(all(t == n for t in prof)):>9} {str(bf):>11}")
            sys.stdout.flush()
        print(f"   => N_sp over the full window: min {min(vals):.2f}  max {max(vals):.2f}"
              f"  mean {sum(vals)/len(vals):.3f}   (n/12 = {n/12:.2f}, (n-3)/12 = {(n-3)/12:.2f})")
