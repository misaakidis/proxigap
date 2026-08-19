"""THE EXACT KISSING LEDGER.

At a two-power order n every vanishing sum of n-th roots of unity is a sum of ANTIPODAL PAIRS
(the basis 1,...,zeta^{n/2-1} with zeta^{n/2} = -1).  Writing t = zeta^a and sigma(A) = sum of
logs, e_j(T) = sum_r N_r(T) zeta^r with N_r(T) = #{A subset T, |A| = j, sigma(A) = r mod n}.  So

     e_j(T) = 0   <=>   N_r(T) = N_{r+n/2}(T)  for every r        [PURE INTEGER CRITERION]

-- the j-fold product multiset of T must KISS itself antipodally.  j = 1 gives O1 exactly:
e_1(T) = 0 <=> T = -T <=> T is a union of antipodal pairs, count C(n/2, m/2).

This script (1) verifies the criterion against field arithmetic, (2) decomposes each family into
its exact dihedral species (rotations = mu_d-coset unions; vertex reflections t -> c/t with both
poles), and (3) isolates the residual.
"""
import itertools, sys
from math import comb, gcd
import numpy as np
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])

def balanced(T, n, j):
    """integer criterion: the j-fold log-sum distribution is antipodally balanced"""
    N = [0] * n
    for A in itertools.combinations(T, j):
        N[sum(A) % n] += 1
    h = n // 2
    return all(N[r] == N[r + h] for r in range(h))

print("=== (1) integer balance criterion  vs  field vanishing e_j(T) = 0  (p ~ 1e9) ===")
print(f"{'n':>4} {'m':>3} {'j':>3} | {'field |F_j|':>12} {'balanced':>9} {'agree':>6} "
      f"{'field-only (char-p / extra species)':>36}")
for n, m in [(8, 2), (8, 4), (16, 6), (16, 8), (12, 4), (12, 6), (20, 8), (24, 10)]:
    p = find_p(n, 10**9); L = domain(n, p)
    for j in range(1, m):
        F, B = set(), set()
        for T in itertools.combinations(range(n), m):
            e = [1] + [0] * m
            for a in T:
                x = L[a]
                for i in range(m, 0, -1): e[i] = (e[i] + x * e[i-1]) % p
            if e[j] == 0: F.add(T)
            if balanced(T, n, j): B.add(T)
        if not F and not B: continue
        tag = 'two-power' if n & (n-1) == 0 else f'n has odd prime'
        print(f"{n:>4} {m:>3} {j:>3} | {len(F):>12} {len(B):>9} {str(F==B):>6} "
              f"{len(F-B):>10}   ({tag}{', B-only=' + str(len(B-F)) if B-F else ''})")
    sys.stdout.flush()

print()
print("=== (2) exact dihedral species of the middle family, two-power orders ===")
def species(n, m):
    j = m // 2
    rot, refl = set(), set()
    for d in range(1, n):                                   # rotation-invariant: mu_q-coset unions
        if n % d: continue
        q = n // d
        if q == 1 or m % q: continue
        for C in itertools.combinations(range(q), m // q):   # q cosets of mu_{n/q}? no: d cosets
            pass
    # rotation-invariant sets = unions of cosets of the subgroup of order q, q | n, q | m, q > 1
    for q in [q for q in range(2, n+1) if n % q == 0 and m % q == 0]:
        sub = [ (i*(n//q)) % n for i in range(q) ]
        cosets = [tuple(sorted((s + r) % n for s in sub)) for r in range(n // q)]
        for C in itertools.combinations(cosets, m // q):
            rot.add(tuple(sorted(x for c in C for x in c)))
    for c in range(0, n, 2):                                 # vertex axes: t -> c - t has 2 fixed pts
        poles = [x for x in range(n) if (2*x - c) % n == 0]
        orbits, seen = [], set(poles)
        for x in range(n):
            if x in seen: continue
            y = (c - x) % n; seen |= {x, y}; orbits.append((x, y))
        for U in itertools.combinations(orbits, (m - 2)//2):
            refl.add(tuple(sorted(poles + [x for o in U for x in o])))
    return j, rot, refl

for n, m in [(16, 6), (16, 8), (32, 14)]:
    j, rot, refl = species(n, m)
    both = rot & refl
    p = find_p(n, 10**9); L = domain(n, p)
    fam = None
    if comb(n, m) <= 2*10**6:
        fam = set()
        for T in itertools.combinations(range(n), m):
            e = [1] + [0]*m
            for a in T:
                x = L[a]
                for i in range(m, 0, -1): e[i] = (e[i] + x*e[i-1]) % p
            if e[j] == 0: fam.add(T)
    tot = len(rot | refl)
    print(f"n = {n:>3}  m = {m:>3}  j = {j}:  rotation species {len(rot):>7} "
          f"(= C({n//2},{m//2}) = {comb(n//2, m//2)})   vertex-reflection species {len(refl):>7} "
          f"(<= {n//2}*C({(n-2)//2},{(m-2)//2}) = {n//2*comb((n-2)//2,(m-2)//2)})   overlap {len(both):>6}"
          f"   union {tot:>7}" + (f"   FAMILY {len(fam):>7}   residual {len(fam)-tot:>7} "
          f"({100*(len(fam)-tot)/len(fam):.1f}%)" if fam is not None else "   [family from the running job]"))
    sys.stdout.flush()
    if fam is not None:
        res = fam - (rot | refl)
        stab = {}
        for T in res:
            S = set(T)
            k = sum(1 for r in range(n) if {(x+r) % n for x in S} == S) + \
                sum(1 for c in range(n) if {(c-x) % n for x in S} == S)
            stab[k] = stab.get(k, 0) + 1
        print(f"     residual sets by |dihedral stabiliser|: {dict(sorted(stab.items()))}")
