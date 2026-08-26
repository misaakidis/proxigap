#!/usr/bin/env python3
"""R542 - pinning the reflection axis.

A. REFLECTION RECIPROCITY.  If B = nu/B with |B| = b then
       e_{b-i}(B) = nu^{b/2 - i} * e_i(B)     for every i.
   (7056 checks at n=16, b=4,6.)

B. THE BRACKET LAW.  Pairing i <-> b-i in the move sum makes it factor, and the
   surviving conditions involve ONLY R = T\\B and nu:
       e_{j-i}(R) + nu^{s-i} e_{j-b+i}(R) = 0   (odd i < s = b/2),
       e_{j-s}(R) = 0                            (when s is odd).
   *** The axis is PINNED BY THE UNFLIPPED PART. ***  Counting brackets:
   b=4 -> 1 equation, solvable;  b=6 -> 2, one of them nu-free;  b=8 -> 2
   equations in the single unknown nu: OVERDETERMINED.

C. MEASURED AT THE FULL HORIZON CORNER (n=16, m=8, one point per cell).  The
   kernel is empty at every support size except 0, 4 and 8; size 4 fires only
   at j=4.  Exactly the bracket prediction.

D. THE EXACT CONDITION IS A RATIO IDENTITY, not reflection-closure.  At b=4,
   j=4 the move sum is -(e_1(B) e_3(R) + e_3(B) e_1(R)), so
       invisible  <=>  rho(B) + rho(R) = 0,    rho(X) := e_3(X)/e_1(X).
   Verified 1024/1024.  Of those, 768 have B reflection-closed and 256 do NOT.

E. WHY KRONECKER STOPS THERE.  By reciprocity rho(X) = e_4(X) conj(e_1(X))/e_1(X),
   so |sigma(rho)| = 1 at every archimedean place and N(rho) = +-1 (the norm test
   is vacuous).  Kronecker needs an algebraic INTEGER.  Measured:
       B reflection-closed  <=>  e_1(B) | e_3(B) in Z[zeta]  (rho integral)
   180/180 and 60/60, zero errors.  So collisions are dihedral exactly where the
   divisibility holds.

F. SCOPE, AND THE GENERAL OBJECT.  rho = e_3/e_1 is unimodular ONLY because
   3 = m-1 at m = 4.  The general unimodular object is e_{m-1}/e_1 =
   e_m * conj(e_1)/e_1, so
       e_1 | e_{m-1}  <=>  e_1 | conj(e_1)  <=>  (e_1) is a SELF-CONJUGATE IDEAL,
   and measured at n=16 for every m = 3..8:
       (e_1(X)) self-conjugate  <=>  X reflection-closed      (0 disagreements)
   while e_1 | e_3 DIVERGES from it away from m = 4 (m=5: 128 vs 192; m=6: 256
   vs 320; m=7: 64 vs 128).  So the divisibility that governs the move frame is
   self-conjugacy, NOT the literal e_1 | e_3 of the carry frame at t = 3.
"""
"""R541: the single-cell move at the horizon -- exact change, and what it costs."""
from itertools import combinations, product
from math import comb

def mk(n):
    h = n//2
    def mul(a,b):                       # in Z[zeta_n] = Z[x]/(x^h+1)
        r=[0]*h
        for i,ai in enumerate(a):
            if ai:
                for j,bj in enumerate(b):
                    if bj:
                        k=i+j
                        if k<h: r[k]+=ai*bj
                        else:   r[k-h]-=ai*bj
        return r
    def mon(c):                          # zeta^c
        c%=n; r=[0]*h
        if c<h: r[c]=1
        else:   r[c-h]=-1
        return r
    return h,mul,mon

def esym(T,n):
    """all e_j(T) as elements of Z[zeta_n]"""
    h,mul,mon=mk(n)
    poly=[[0]*h for _ in range(len(T)+1)]; poly[0][0]=1
    for c in T:
        a=mon(c)
        for j in range(len(T),0,-1):
            t=mul(poly[j-1],a)
            poly[j]=[x+y for x,y in zip(poly[j],t)]
    return poly

def pairfree(T,n): 
    s=set(T); return all((c+n//2)%n not in s for c in T)


from itertools import combinations, product
from fractions import Fraction
n = 16; h = n//2; _, mul, mon = mk(n); Z = [0]*h
def refl_axes(S): return [v for v in range(n) if set((v-b) % n for b in S) == set(S)]
def divides(a, b):
    M = [[Fraction(0)]*h for _ in range(h)]
    for k in range(h):
        col = mul(a, [1 if i == k else 0 for i in range(h)])
        for i in range(h): M[i][k] = Fraction(col[i])
    A = [M[i][:] + [Fraction(b[i])] for i in range(h)]
    r = 0
    for c in range(h):
        p = next((i for i in range(r, h) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; pv = A[r][c]; A[r] = [x/pv for x in A[r]]
        for i in range(h):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f*y for x, y in zip(A[i], A[r])]
        r += 1
    for i in range(r, h):
        if A[i][h] != 0: return False
    y = [Fraction(0)]*h; r = 0
    for c in range(h):
        if r < h and A[r][c] == 1: y[c] = A[r][h]; r += 1
    return all(x.denominator == 1 for x in y)

ok = True
print("A. reflection reciprocity  e_{b-i}(B) = nu^{b/2-i} e_i(B)")
bad = tested = 0
for b in (4, 6):
    for v in range(n):
        seen = set(); orbs = []
        for c in range(n):
            if c in seen: continue
            d = (v-c) % n; seen |= {c, d}
            if c != d: orbs.append((c, d))
        for sel in combinations(orbs, b//2):
            B = [x for o in sel for x in o]
            if len(set(B)) != b: continue
            eB = esym(B, n)
            for i in range(b+1):
                tested += 1
                if eB[b-i] != mul(mon((v*((b//2)-i)) % n), eB[i]): bad += 1
print(f"   {tested} checks, violations = {bad}"); ok &= (bad == 0)

configs = [tuple(c + (h if s else 0) for c, s in zip(range(h), sgn))
           for sgn in product((0, 1), repeat=h)]
print("\nC. kernel at the full horizon corner (m=8), by support size")
print("   j  | " + " ".join(f"b={b:<5}" for b in range(9)))
for j in range(1, 8):
    row = {}
    for T in configs:
        eT = esym(T, n)[j]
        for b in range(9):
            for B in combinations(T, b):
                Tf = tuple(sorted([(c+h) % n if c in B else c for c in T]))
                if esym(Tf, n)[j] == eT: row[b] = row.get(b, 0) + 1
    print(f"   {j}  | " + " ".join(f"{row.get(b,0):<7}" for b in range(9)))

print("\nD/E. the ratio identity, and integrality <=> reflection-closure")
tp = fn = fp = 0; a = bq = c = 0
for T in configs[:60]:
    eT = esym(T, n)[4]
    for B in combinations(T, 4):
        R = sorted(set(T)-set(B)); eB = esym(B, n); eR = esym(R, n)
        actual = (esym(tuple(sorted([(x+h) % n if x in B else x for x in T])), n)[4] == eT)
        pred = [p+q for p, q in zip(mul(eB[1], eR[3]), mul(eB[3], eR[1]))] == Z
        if actual and pred: tp += 1
        elif actual: fn += 1
        elif pred: fp += 1
        if not actual: continue
        rc = bool(refl_axes(B)); iv = divides(eB[1], eB[3])
        if rc and iv: a += 1
        elif rc != iv: bq += 1
        else: c += 1
print(f"   ratio identity exact: hits {tp}, missed {fn}, false {fp}  -> {fn==0 and fp==0}")
print(f"   reflection-closed <=> e_1|e_3 : agree {a+c}, disagree {bq}  -> {bq==0}")
ok &= (fn == 0 and fp == 0 and bq == 0)
print(f"\nALL BLOCKS PASS: {ok}")


# ---------------------------------------------------------------- block F
def conj(a):
    r = [0]*h; r[0] = a[0]
    for i in range(1, h): r[h-i] = -a[i]
    return r

print("\nF. scope: (e_1) self-conjugate  vs  reflection-closed  vs  e_1 | e_3")
print(f"   {'m':>2} {'pair-free':>10} {'self-conj':>10} {'refl-closed':>12} {'e_1|e_3':>9}  agree?")
fok = True
for m in range(3, 9):
    tot = sc = rc = e13 = 0; agree = True
    for cells in combinations(range(h), m):
        for sgn in product((0, 1), repeat=m):
            X = [c + (h if s_ else 0) for c, s_ in zip(cells, sgn)]
            e = esym(X, n); tot += 1
            s1 = divides(e[1], conj(e[1])); r1 = bool(refl_axes(X))
            sc += s1; rc += r1
            if m >= 4: e13 += divides(e[1], e[3])
            if s1 != r1: agree = False
    fok &= agree
    print(f"   {m:>2} {tot:>10} {sc:>10} {rc:>12} {(e13 if m>=4 else 0):>9}  {agree}")
print(f"   self-conjugate <=> reflection-closed at every m: {fok}")
print(f"\nALL BLOCKS PASS (incl. F): {ok and fok}")
