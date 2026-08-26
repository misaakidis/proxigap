#!/usr/bin/env python3
r"""R541 — the move at the horizon: exact law, and the kernel is DIHEDRAL.

Four blocks, each a check of a derived statement (not a search).

A. THE MOVE LAW, over Z[zeta_n] and not just mod 2.  Since
   E_{T^d}(z) = E_{T-B}(z) * E_B(-z)  while  E_T(z) = E_{T-B}(z) * E_B(z),
       e_j(T^d) - e_j(T) = -2 * sum_{i odd} (-1)^i e_i(B) e_{j-i}(T\B).
   Checked at |B| = 1 (the single-cell move) exhaustively.

B. SINGLE MOVES ARE NEVER INVISIBLE, and why: the |B|=1 law reads
   D_j = -2 * alpha * e_{j-1}(T\alpha), so invisibility IS the horizon-corner
   statement one size and one index down.  j=1 gives e_0 = 1 (proved);
   j=2 gives e_1 of a pair-free set (proved, the antichain).

C. THE EXACT KERNEL.  Which sign-supports B leave e_j unchanged?  For (m,j) =
   (4,2),(4,3),(6,2) it is exactly {empty, global involution-when-j-even}.  At
   (6,3) there are 960 EXTRA supports of size 4.

D. THE 960 ARE THE REFLECTION STRATUM.  Derivation: B reflection-closed with
   axis nu = zeta^v gives conj(e_1(B)) = e_1(B)/nu and e_4(B) = nu^2, so the
   invisibility condition e_1(B)*ab + e_3(B) = 0 becomes e_1(B)*(ab + nu) = 0;
   e_1(B) != 0 for pair-free B by the ANTICHAIN, hence ab = -nu, i.e.
       a + b == v + h  (mod n).
   Verified NECESSARY AND SUFFICIENT, 0 errors over all 26,880 cases.

   Consequence: the kernel is the DIHEDRAL group of the two trees -- rotations
   and the global involution from the root tree, reflections (the Joukowski
   fold) from the horizon tree.  CHAIN_PAPER item 34's CM pair, confirmed from
   the move side; M4's "level-down ties" identified.
"""
from itertools import combinations

def mk(n):
    h = n // 2
    def mul(a, b):
        r = [0]*h
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < h: r[k] += ai*bj
                        else:     r[k-h] -= ai*bj
        return r
    def mon(c):
        c %= n; r = [0]*h
        if c < h: r[c] = 1
        else:     r[c-h] = -1
        return r
    return h, mul, mon

def esym(T, n):
    h, mul, mon = mk(n)
    poly = [[0]*h for _ in range(len(T)+1)]; poly[0][0] = 1
    for c in T:
        a = mon(c)
        for j in range(len(T), 0, -1):
            t = mul(poly[j-1], a)
            poly[j] = [x+y for x, y in zip(poly[j], t)]
    return poly

def pairfree(T, n):
    s = set(T); return all((c + n//2) % n not in s for c in T)

def refl_axes(S, n):
    return [v for v in range(n) if set((v-b) % n for b in S) == set(S)]

n = 16; h = n//2; _, mul, mon = mk(n)
ok = True

print("A. THE MOVE LAW   e_j(T^d)-e_j(T) = -2*alpha*e_{j-1}(T\\alpha)   (|B|=1)")
bad = tested = 0
for m in (4, 5, 6):
    for T in combinations(range(n), m):
        if not pairfree(T, n): continue
        eT = esym(T, n)
        for idx, c in enumerate(T):
            Tf = tuple(sorted(list(T[:idx]) + [(c+h) % n] + list(T[idx+1:])))
            eF = esym(Tf, n); eD = esym([x for x in T if x != c], n)
            for j in range(1, m+1):
                tested += 1
                if [a-b for a, b in zip(eF[j], eT[j])] != [-2*v for v in mul(mon(c), eD[j-1])]:
                    bad += 1
print(f"   {tested} (T, cell, j) triples, m=4,5,6 pair-free at n=16: violations = {bad}")
ok &= (bad == 0)

print("\nB. SINGLE MOVES ARE NEVER INVISIBLE")
inv = tot = 0
for m in (4, 5, 6):
    for T in combinations(range(n), m):
        if not pairfree(T, n): continue
        for c in T:
            eD = esym([x for x in T if x != c], n)
            for j in (1, 2, 3):
                tot += 1
                if not any(eD[j-1]): inv += 1
print(f"   invisible single moves at j=1,2,3 over all pair-free T: {inv} of {tot}")
ok &= (inv == 0)

print("\nC. THE EXACT KERNEL, by support size")
for m in (4, 5, 6):
    for j in (2, 3):
        tally = {}
        for T in combinations(range(n), m):
            if not pairfree(T, n): continue
            eT = esym(T, n)
            for r in range(m+1):
                for B in combinations(T, r):
                    Tf = tuple(sorted([(c+h) % n if c in B else c for c in T]))
                    if esym(Tf, n)[j] == eT[j]:
                        tally[r] = tally.get(r, 0) + 1
        print(f"   m={m}, j={j}: {dict(sorted(tally.items()))}")

print("\nD. THE EXTRA STRATUM IS THE REFLECTION STRATUM   (m=6, j=3, |B|=4)")
tp = fp = fn = tn = 0
for T in combinations(range(n), 6):
    if not pairfree(T, n): continue
    eT = esym(T, n)
    for B in combinations(T, 4):
        R = sorted(set(T) - set(B))
        Tf = tuple(sorted([(c+h) % n if c in B else c for c in T]))
        actual = (esym(Tf, n)[3] == eT[3])
        pred = any((R[0] + R[1] - v - h) % n == 0 for v in refl_axes(B, n))
        if actual and pred: tp += 1
        elif actual: fn += 1
        elif pred: fp += 1
        else: tn += 1
print(f"   criterion: B reflection-closed with axis v, AND a+b == v+h (mod n)")
print(f"   invisible & predicted {tp} | invisible not predicted {fn} | predicted not invisible {fp} | neither {tn}")
print(f"   EXACT (necessary and sufficient): {fn == 0 and fp == 0}")
ok &= (fn == 0 and fp == 0)

print(f"\nALL BLOCKS PASS: {ok}")
