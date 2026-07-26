#!/usr/bin/env python3
"""How far are mod-p collisions from the char-0 (G3) antipodal classification?

(G3) [Lam-Leung, char 0]: for n = 2^v every vanishing sum of n-th roots of unity
decomposes into ANTIPODAL PAIRS {z, -z}.  A collision (A,B) gives the 6-term signed
sum  +x1+x2+x3 -y1-y2-y3 = 0, whose vanishing pairs are exactly

    (+x_i, -y_j)  with x_i = y_j        "diagonal"   (shared element)
    (+x_i, +x_j)  with x_j = -x_i       antipodal inside A
    (-y_i, -y_j)  with y_j = -y_i       antipodal inside B

(G3) says all three pairs exist.  ghost_dichotomy.md: (G3) is a char-0 theorem and
FAILS mod p in the split case.  This measures HOW it fails: the ANTIPODAL DEFECT
= 3 - (max number of disjoint vanishing pairs).  Defect 0 = (G3) holds for that
collision; defect 3 = no vanishing pair at all.

Usage: python3 experiments/g3_antipodal_defect.py [n ...]
"""
import itertools, sys
from collections import Counter, defaultdict

def isprime(m):
    if m < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if m % q == 0: return m == q
    d, r = m-1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, m)
        if x in (1, m-1): continue
        for _ in range(r-1):
            x = x*x % m
            if x == m-1: break
        else: return False
    return True

def mu(n, p):
    for a in range(2, p):
        x = pow(a, (p-1)//n, p)
        if pow(x, n//2, p) != 1 and pow(x, n, p) == 1:
            return [pow(x, i, p) for i in range(n)]

def max_matching(A, B, p):
    """Max number of disjoint vanishing pairs among (+A, -B).  Brute force, 6 terms."""
    terms = [(+1, a) for a in A] + [(-1, b) for b in B]
    best = 0
    idx = range(6)
    def ok(i, j):
        s1, v1 = terms[i]; s2, v2 = terms[j]
        return (s1*v1 + s2*v2) % p == 0
    for pairing in [((0,1),(2,3),(4,5)), ((0,1),(2,4),(3,5)), ((0,1),(2,5),(3,4)),
                    ((0,2),(1,3),(4,5)), ((0,2),(1,4),(3,5)), ((0,2),(1,5),(3,4)),
                    ((0,3),(1,2),(4,5)), ((0,3),(1,4),(2,5)), ((0,3),(1,5),(2,4)),
                    ((0,4),(1,2),(3,5)), ((0,4),(1,3),(2,5)), ((0,4),(1,5),(2,3)),
                    ((0,5),(1,2),(3,4)), ((0,5),(1,3),(2,4)), ((0,5),(1,4),(2,3))]:
        best = max(best, sum(1 for (i,j) in pairing if ok(i,j)))
    return best

def collisions(n, p):
    U = mu(n, p)
    d = defaultdict(list)
    for t in itertools.combinations_with_replacement(U, 3):
        d[(sum(t) % p, sum(x*x for x in t) % p)].append(t)
    for v in d.values():
        if len(v) > 1:
            for A, B in itertools.combinations(v, 2):
                yield A, B

if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [16, 32, 64]
    print(f"{'n':>4} {'p':>7} {'#coll':>6}   defect distribution (0=G3 holds .. 3=no pair)"
          f"   anti-in-A  anti-in-B  shared")
    for n in ns:
        for p in [q for q in range(n*n+1, 4*n*n, n) if isprime(q)]:
            U = mu(n, p); Uset = set(U)
            rows = list(collisions(n, p))
            if not rows: continue
            dist = Counter(); antiA = antiB = shared = 0
            for A, B in rows:
                dist[3 - max_matching(A, B, p)] += 1
                if any((x+y) % p == 0 for x, y in itertools.combinations(A, 2)): antiA += 1
                if any((x+y) % p == 0 for x, y in itertools.combinations(B, 2)): antiB += 1
                if set(A) & set(B): shared += 1
            k = len(rows)
            print(f"{n:>4} {p:>7} {k:>6}   " +
                  "  ".join(f"d{i}:{dist.get(i,0):>5}" for i in range(4)) +
                  f"   {antiA:>7}  {antiB:>8}  {shared:>6}")
