#!/usr/bin/env python3
"""The sup floor of TARGET.N8 at (n,m) = (32,8): enumerate it and name its orbit.

The z = 0 fibre has 60 members, 28 block-generated (= Lambda_0 = the char-0 vanishing
8-subsets = unions of two mu_4-cosets) and 32 SPORADIC.  The banked identity
G(0,0) = Lambda_0 + sum|O| with |O| = n/d, d < d_0 = 4 leaves TWO possibilities for the
sporadic part: one orbit of 32, or two of 16.  This settles it by enumeration.

DILATION IS INDEX TRANSLATION.  mu_32 = {zeta^j}, and dilation by zeta^t sends
zeta^j -> zeta^{j+t}, so the dilation action on subsets is TRANSLATION MOD n on the index
set.  Orbits and stabilisers are therefore purely combinatorial once the subsets are known.

METHOD -- meet in the middle, so no 10.5M enumeration.  Split indices into A = 0..15 and
B = 16..31.  Hash every subset of A by (|S|, p_1, p_2) -- 2^16 = 65536 of them -- then for
every subset of B look up the complementary key.  131072 subset evaluations total.

CHECKS RUN: the 60 count, that exactly 28 are char-0 vanishing, that those 28 are exactly
the unions of two mu_4-cosets, and whether the 32 sporadic sets are THE SAME at two
different primes.
"""
import itertools
from math import comb

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5)+1))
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
    A, B = list(range(h)), list(range(h, n))
    tab = {}
    for k in range(m+1):
        for S in itertools.combinations(A, k):
            key = (k, sum(xs[j] for j in S) % p, sum(x2[j] for j in S) % p)
            tab.setdefault(key, []).append(S)
    out = []
    for k in range(m+1):
        for S in itertools.combinations(B, k):
            s1 = sum(xs[j] for j in S) % p; s2 = sum(x2[j] for j in S) % p
            for T in tab.get((m-k, (-s1) % p, (-s2) % p), ()):
                out.append(tuple(sorted(T+S)))
    return sorted(set(out))

def is_char0_vanishing(S, n):
    """p_1 = 0 over Q iff union of antipodal pairs; then p_2 = 0 iff squares likewise."""
    st = set(S); h = n//2
    if not all(((j+h) % n) in st for j in st): return False
    sq = sorted({j % h for j in st}); q = h//2
    return all(((u+q) % h) in set(sq) for u in sq)

def mu4_cosets(n):
    step = n//4
    return [frozenset((a + k*step) % n for k in range(4)) for a in range(step)]

def orbits(sets, n):
    """Dilation = translation mod n. Return list of (orbit_size, stabiliser_order, rep)."""
    remaining = set(sets); out = []
    while remaining:
        S = min(remaining)
        orb = {tuple(sorted((j+t) % n for j in S)) for t in range(n)}
        stab = sum(1 for t in range(n) if tuple(sorted((j+t) % n for j in S)) == tuple(sorted(S)))
        out.append((len(orb), stab, S))
        remaining -= orb
    return out

if __name__ == "__main__":
    n, m = 32, 8
    cos = mu4_cosets(n)
    blockunions = {tuple(sorted(a | b)) for a, b in itertools.combinations(cos, 2)}
    print(f"unions of two mu_4-cosets: {len(blockunions)}  (C(n/4,2) = {comb(n//4,2)})")
    store = {}
    for p in (1153, 1217):
        F = zero_fibre(n, m, p)
        c0 = [S for S in F if is_char0_vanishing(S, n)]
        spor = [S for S in F if not is_char0_vanishing(S, n)]
        print(f"\np = {p}:  |z=0 fibre| = {len(F)},  char-0 vanishing = {len(c0)},"
              f"  sporadic = {len(spor)}")
        print(f"   char-0 set == block unions: {set(c0) == blockunions}")
        print(f"   any sporadic contains a full mu_4-coset:"
              f" {any(any(c <= set(S) for c in cos) for S in spor)}")
        O = orbits(spor, n)
        print(f"   SPORADIC DILATION ORBITS: {len(O)} orbit(s)")
        for sz, st, rep in O:
            print(f"      size {sz:>3}  stabiliser order {st:>2}  representative {rep}")
        Ob = orbits(sorted(blockunions), n)
        print(f"   (Lambda_0 orbits for comparison: sizes {sorted(s for s,_,_ in Ob)},"
              f" {len(Ob)} orbits, total {sum(s for s,_,_ in Ob)})")
        store[p] = set(spor)
    a, b = store[1153], store[1217]
    print(f"\nSPORADIC SETS IDENTICAL AT THE TWO PRIMES: {a == b}"
          f"   |intersection| = {len(a & b)} of {len(a)} and {len(b)}")
